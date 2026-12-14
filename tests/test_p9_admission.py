"""Independent P9 admission contracts. Real HTTP loopback; synthetic identities only."""
import base64,contextlib,copy,hashlib,http.client,io,json,os,sys,tempfile,types,unittest,urllib.request
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
TOOLS=ROOT/'outils/qualification_artifacts'
sys.path.insert(0,str(TOOLS))
import collect,http_double,cloud_harness,validate_workflow

class CloudRedirect(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='p9-admission-');self.addCleanup(self.tmp.cleanup);self.case=Path(self.tmp.name)
 def exercise(self,mod,status=302):
  routes,i,_,anchor=http_double.fixture()
  direct={http_double.ART:routes[http_double.ART],http_double.RUN:routes[http_double.RUN]}
  result={};unexpected=None
  with http_double.Server({'/sink':(200,{},routes[http_double.ART][2])}) as sink:
   redirect={http_double.ART:(status,{'Location':'https://other.invalid/sink'},b''),http_double.RUN:routes[http_double.RUN]}
   with http_double.Server(redirect) as api:
    def https_open(handler,req):
     port=api.server.server_port if req.host=='api.github.com' else sink.server.server_port
     return handler.do_open(lambda host,**kw:http.client.HTTPConnection('127.0.0.1',port,timeout=kw.get('timeout',5)),req)
    env={'P9_MODE':'github','P9_REPO':i['repository'],'P9_SHA':i['base_sha'],'P9_RUN':'123','P9_ATTEMPT':'1','GITHUB_EVENT_NAME':'workflow_dispatch','P9_ACK':'QUALIFY_SYNTHETIC_ONLY','GITHUB_SHA':i['base_sha'],'P9_EXPECTED_SHA':i['base_sha'],'GITHUB_REPOSITORY':i['repository'],'GITHUB_RUN_ID':'123','GITHUB_RUN_ATTEMPT':'1','P9_UPLOAD_OUTCOME':'success','P9_ARTIFACT_ID':'789','P9_ARTIFACT_DIGEST':anchor['github_artifact']['artifact_digest'],'GH_TOKEN':http_double.TOKEN}
    dest=self.case/('request-'+str(status));dest.mkdir()
    with patch.dict(os.environ,env),patch.object(urllib.request.HTTPSHandler,'https_open',https_open):
     try:mod.cloud_check(dest)
     except Exception as e:unexpected=type(e).__name__
    result={'sink_requests':len(sink.requests),'authorization_leaked':any(x['auth'] for x in sink.requests),'api_authorized':api.requests[0]['auth']=='Bearer '+http_double.TOKEN,'refusal_type':unexpected}
  return result
 def test_cloud_api_redirect_never_forwards_authorization(self):
  result=self.exercise(cloud_harness)
  self.assertTrue(result['api_authorized'])
  self.assertFalse(result['authorization_leaked'],result)
  self.assertEqual(result['sink_requests'],0,result)
  self.assertEqual(result['refusal_type'],'HTTPError',result)

 def test_embedded_producer_and_consumer_refuse_redirect(self):
  workflow=json.loads((ROOT/'.github/workflows/qualification-artifacts.yml').read_bytes())
  for role in ('producer','consumer'):
   with self.subTest(role=role):
    row=validate_workflow.bootstrap_files(workflow['jobs'][role]['steps'][0]['run'])['cloud_harness.py']
    raw=base64.b64decode(row['b64'],validate=True)
    self.assertEqual(hashlib.sha256(raw).hexdigest(),row['sha256'])
    mod=types.ModuleType('cloud_'+role);mod.__file__=str(TOOLS/'cloud_harness.py')
    exec(compile(raw,'embedded-'+role,'exec'),mod.__dict__)
    # Separate output for each exact embedded implementation.
    self.case=self.case/role;self.case.mkdir()
    result=self.exercise(mod)
    self.assertEqual(result,{'sink_requests':0,'authorization_leaked':False,'api_authorized':True,'refusal_type':'HTTPError'})

 def test_all_redirect_statuses_fail_closed(self):
  for status in (301,303,307,308):
   with self.subTest(status=status):
    result=self.exercise(cloud_harness,status)
    self.assertEqual(result['sink_requests'],0,result)
    self.assertEqual(result['refusal_type'],'HTTPError',result)

 def test_cloud_direct_metadata_positive_control(self):
  routes,i,_,anchor=http_double.fixture()
  with http_double.Server(routes) as server:
   def https_open(handler,req):
    return handler.do_open(lambda host,**kw:http.client.HTTPConnection('127.0.0.1',server.server.server_port,timeout=kw.get('timeout',5)),req)
   env={'P9_MODE':'github','P9_REPO':i['repository'],'P9_SHA':i['base_sha'],'P9_RUN':'123','P9_ATTEMPT':'1','GITHUB_EVENT_NAME':'workflow_dispatch','P9_ACK':'QUALIFY_SYNTHETIC_ONLY','GITHUB_SHA':i['base_sha'],'P9_EXPECTED_SHA':i['base_sha'],'GITHUB_REPOSITORY':i['repository'],'GITHUB_RUN_ID':'123','GITHUB_RUN_ATTEMPT':'1','P9_UPLOAD_OUTCOME':'success','P9_ARTIFACT_ID':'789','P9_ARTIFACT_DIGEST':anchor['github_artifact']['artifact_digest'],'GH_TOKEN':http_double.TOKEN}
   with patch.dict(os.environ,env),patch.object(urllib.request.HTTPSHandler,'https_open',https_open):
    result=cloud_harness.cloud_check(self.case)
   self.assertEqual(result['artifact_id'],'789')
   self.assertEqual([x['path'] for x in server.requests],[http_double.ART,http_double.RUN])
   self.assertTrue(all(x['auth']=='Bearer '+http_double.TOKEN for x in server.requests))

class CollectorAdmission(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='p9-selection-');self.addCleanup(self.tmp.cleanup);self.case=Path(self.tmp.name)
  self.routes,self.identity,self.archive,self.anchor=http_double.fixture()
 def change(self,key,fn):
  obj=json.loads(self.routes[key][2]);fn(obj);self.routes[key]=(200,{},http_double.encoded(obj))
 def change_anchor(self,fn):
  key='/log?sig=SYNTHETIC-SIGNATURE';stamp=self.routes[key][2].split(b' ',1)[0]
  fn(self.anchor);self.routes[key]=(200,{},stamp+b' P9_ANCHOR_JSON='+http_double.encoded(self.anchor))
 def acquire(self):
  with http_double.Server(self.routes) as server:
   result=collect.acquire(out=self.case/'capture',run='123',attempt='1',sha=http_double.SHA,token=http_double.TOKEN,connect=server.connect)
   requests=copy.deepcopy(server.requests)
  for p in (self.case/'capture').rglob('*'):
   if p.is_file():
    self.assertNotIn(http_double.TOKEN.encode(),p.read_bytes(),p.name)
    self.assertNotIn(b'SYNTHETIC-SIGNATURE',p.read_bytes(),p.name)
  return result,requests
 def refused(self,reason,forbidden=http_double.ART+'/zip'):
  result,requests=self.acquire()
  self.assertFalse(result['acquired'],result);self.assertEqual(result['refusal'],reason,result)
  self.assertFalse(result['activation']);self.assertFalse(result['github_transfer_qualified'])
  self.assertNotIn(forbidden,[r['path'] for r in requests])
  return result,requests
 def test_selects_exact_producer_among_decoys_without_latest(self):
  key=http_double.RUN+'/jobs?per_page=100&page=1'
  def mutate(obj):
   decoy=dict(obj['jobs'][0],id=888,name='consumer');obj['jobs'].insert(0,decoy);obj['total_count']=2
  self.change(key,mutate)
  result,req=self.acquire();self.assertTrue(result['acquired'],result)
  self.assertEqual(result['producer_job_id'],456);self.assertEqual(result['artifact_id'],'789')
  self.assertEqual([x['path'] for x in req],[http_double.RUN,key,http_double.LOG,'/log?sig=SYNTHETIC-SIGNATURE',http_double.ART,http_double.ART+'/zip','/archive?sig=SYNTHETIC-SIGNATURE'])
  self.assertTrue(all(x['auth']=='Bearer '+http_double.TOKEN for x in req if x['path'].startswith(http_double.PREFIX)))
  self.assertTrue(all(x['auth'] is None for x in req if not x['path'].startswith(http_double.PREFIX)))
 def test_partial_job_listing_refused_not_guessed(self):
  self.change(http_double.RUN+'/jobs?per_page=100&page=1',lambda o:o.update(total_count=101))
  self.refused('incomplete-jobs-list',http_double.LOG)
 def test_duplicate_producer_names_refused(self):
  def mutate(o):o['jobs'].append(dict(o['jobs'][0],id=457));o['total_count']=2
  self.change(http_double.RUN+'/jobs?per_page=100&page=1',mutate)
  self.refused('unique-producer-required',http_double.LOG)
 def test_wrong_job_attempt_refused(self):
  self.change(http_double.RUN+'/jobs?per_page=100&page=1',lambda o:o['jobs'][0].update(run_attempt=2))
  self.refused('producer-identity',http_double.LOG)
 def test_failed_producer_refused_despite_successful_run(self):
  self.change(http_double.RUN+'/jobs?per_page=100&page=1',lambda o:o['jobs'][0].update(conclusion='failure'))
  self.refused('producer-not-successful',http_double.LOG)
 def test_missing_producer_refused(self):
  self.change(http_double.RUN+'/jobs?per_page=100&page=1',lambda o:o['jobs'][0].update(name='consumer'))
  self.refused('unique-producer-required',http_double.LOG)
 def test_anchor_timestamp_outside_job_refused(self):
  key='/log?sig=SYNTHETIC-SIGNATURE';body=self.routes[key][2].split(b' ',1)[1]
  self.routes[key]=(200,{},b'2000-01-01T00:00:00Z '+body)
  self.refused('anchor-outside-producer')
 def test_anchor_wrong_attempt_refused_before_artifact(self):
  self.change_anchor(lambda o:o['identity'].update(attempt='2'))
  self.refused('anchor-identity',http_double.ART)
 def test_receipt_identity_resigned_locally_still_refused(self):
  def mutate(o):
   trust=json.loads(base64.b64decode(o['receipt_b64']));trust['identity']['attempt']='2';raw=http_double.encoded(trust)
   o.update(receipt_b64=base64.b64encode(raw).decode(),receipt_sha256=hashlib.sha256(raw).hexdigest())
  self.change_anchor(mutate);self.refused('anchor-receipt-identity',http_double.ART)
 def test_unframed_log_decoy_does_not_override_exact_anchor(self):
  key='/log?sig=SYNTHETIC-SIGNATURE';body=self.routes[key][2]
  self.routes[key]=(200,{},b'echo P9_ANCHOR_JSON={bad}\n'+body)
  result,_=self.acquire();self.assertTrue(result['acquired'],result)
 def test_malformed_run_refused_before_credentials_or_network(self):
  called=[]
  result=collect.acquire(out=self.case/'capture',run='123/../456',attempt='1',sha=http_double.SHA,token_provider=lambda *a:called.append('credential'),connect=lambda *a:called.append('network'))
  self.assertFalse(result['acquired']);self.assertEqual(called,[])
 def test_api_redirect_refused_before_storage(self):
  self.routes[http_double.RUN]=(302,{'Location':'https://p9.blob.core.windows.net/context?sig=SYNTHETIC-SIGNATURE'},b'')
  result,requests=self.refused('unexpected-api-redirect');self.assertEqual(len(requests),1)
 def test_two_storage_hops_do_not_restore_authorization(self):
  key='/log?sig=SYNTHETIC-SIGNATURE';body=self.routes[key][2]
  self.routes[key]=(307,{'Location':'https://p9.blob.core.windows.net/log2?sig=SYNTHETIC-SIGNATURE'},b'')
  self.routes['/log2?sig=SYNTHETIC-SIGNATURE']=(200,{},body)
  result,requests=self.acquire();self.assertTrue(result['acquired'],result)
  self.assertTrue(all(x['auth'] is None for x in requests if not x['path'].startswith(http_double.PREFIX)))
 def test_storage_origin_change_refused(self):
  self.routes['/log?sig=SYNTHETIC-SIGNATURE']=(302,{'Location':'https://other.blob.core.windows.net/log?sig=SYNTHETIC-SIGNATURE'},b'')
  self.refused('storage-origin-changed')
 def test_redirect_loop_is_bounded(self):
  self.routes['/log?sig=SYNTHETIC-SIGNATURE']=self.routes[http_double.LOG]
  result,requests=self.refused('redirect-limit');self.assertEqual(len(requests),5)
 def test_credential_echo_response_is_not_persisted(self):
  self.routes['/log?sig=SYNTHETIC-SIGNATURE']=(200,{},http_double.TOKEN.encode())
  self.refused('credential-in-response-withheld');self.assertFalse((self.case/'capture/producer.log').exists())
 def test_signature_echo_response_is_not_persisted(self):
  self.routes['/log?sig=SYNTHETIC-SIGNATURE']=(200,{},b'SYNTHETIC-SIGNATURE')
  self.refused('credential-in-response-withheld');self.assertFalse((self.case/'capture/producer.log').exists())
 def test_cli_business_refusal_is_nonzero(self):
  self.change(http_double.RUN,lambda o:o.update(run_attempt=2))
  args=['collect.py','--run','123','--attempt','1','--sha',http_double.SHA,'--out',str(self.case/'capture')]
  with http_double.Server(self.routes) as server:
   with patch.object(sys,'argv',args),patch.object(collect.subprocess,'run',return_value=types.SimpleNamespace(returncode=0,stdout=http_double.TOKEN.encode())),patch.object(collect.http.client,'HTTPSConnection',side_effect=lambda *a,**kw:http.client.HTTPConnection('127.0.0.1',server.server.server_port,timeout=kw['timeout'])),contextlib.redirect_stdout(io.StringIO()) as output:
    self.assertEqual(collect.main(),1)
  self.assertEqual(json.loads(output.getvalue())['refusal'],'run-identity')

# Table-driven independent negative contracts; every generated name is counted once.
def run_case(changes,reason):
 def test(self):
  self.change(http_double.RUN,lambda o:o.update(changes));self.refused(reason,http_double.LOG)
 return test
for name,changes,reason in [
 ('wrong_run_id',{'id':124},'run-identity'),('wrong_run_attempt',{'run_attempt':2},'run-identity'),
 ('wrong_commit',{'head_sha':'2'*40},'run-identity'),('wrong_repository',{'repository':{'id':43,'full_name':'other/repository'}},'run-identity'),
 ('wrong_workflow',{'path':'.github/workflows/maj.yml'},'qualification-workflow-required'),
 ('nonmanual_event',{'event':'push'},'qualification-workflow-required'),
 ('incomplete_run',{'status':'in_progress'},'run-not-completed-successfully'),
 ('failed_run',{'conclusion':'failure'},'run-not-completed-successfully')]:
 setattr(CollectorAdmission,'test_'+name+'_refused',run_case(changes,reason))

def artifact_case(changes):
 def test(self):
  self.change(http_double.ART,lambda o:o.update(changes));self.refused('validation-or-transport-ValueError')
 return test
for name,changes in [
 ('wrong_id',{'id':790}),('other_attempt',{'name':'p9-synthetic-123-2'}),('expired',{'expired':True}),
 ('missing_digest',{'digest':None}),('stale_creation',{'created_at':'2000-01-01T00:00:00Z'}),
 ('foreign_run',{'workflow_run':{'id':124,'head_sha':http_double.SHA,'repository_id':42}}),
 ('foreign_repository',{'workflow_run':{'id':123,'head_sha':http_double.SHA,'repository_id':43}}),
 ('foreign_sha',{'workflow_run':{'id':123,'head_sha':'2'*40,'repository_id':42}})]:
 setattr(CollectorAdmission,'test_artifact_'+name+'_refused',artifact_case(changes))

def unsafe_redirect_case(url):
 def test(self):
  self.routes[http_double.LOG]=(302,{'Location':url},b'')
  result,requests=self.acquire();self.assertFalse(result['acquired'],result)
  self.assertEqual(len(requests),3);self.assertTrue(all(x['auth']=='Bearer '+http_double.TOKEN for x in requests))
 return test
for name,url in [
 ('http','http://p9.blob.core.windows.net/log?sig=fake'),
 ('evil_host','https://p9.blob.core.windows.net.evil.invalid/log?sig=fake'),
 ('userinfo','https://user@p9.blob.core.windows.net/log?sig=fake'),
 ('fragment','https://p9.blob.core.windows.net/log?sig=fake#fragment'),
 ('credential','https://p9.blob.core.windows.net/log?sig='+http_double.TOKEN)]:
 setattr(CollectorAdmission,'test_redirect_'+name+'_refused',unsafe_redirect_case(url))

if __name__=='__main__':unittest.main()
