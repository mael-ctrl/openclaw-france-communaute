"""Raccord des vrais scripts livrés, doubles explicites et recettes négatives."""
import base64,copy,hashlib,io,json,os,shutil,subprocess,sys,unittest,zipfile
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];TOOLS=ROOT/'outils/qualification_artifacts';sys.path.insert(0,str(TOOLS))
import collect,http_double,after_run,validate_workflow as v

class Wiring(unittest.TestCase):
 def setUp(self):
  import tempfile
  if os.environ.get('TEST_OUT'):
   self.case=Path(os.environ['TEST_OUT'])/self._testMethodName;self.case.mkdir()
  else:
   self.temporary=tempfile.TemporaryDirectory(prefix='p9-');self.addCleanup(self.temporary.cleanup);self.case=Path(self.temporary.name)
 def shell(self,script,env,label):
  p=subprocess.run(['/bin/bash','-euo','pipefail','-c',script],env=env,cwd=self.case,capture_output=True,text=True,timeout=20)
  (self.case/(label+'.json')).write_text(json.dumps({'code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},indent=2));return p
 def test_real_workflow_producer_consumer_collector_reader(self):
  path=ROOT/'.github/workflows/qualification-artifacts.yml';v.validate(path)
  w=json.loads(path.read_bytes());material=self.case/'materialized';v.exercise_bootstraps(path,material)
  ptool=material/'tool-producer';pwork=material/'work-producer';ctool=material/'tool-consumer';cwork=material/'work-consumer'
  routes,identity,_,_=http_double.fixture()
  phome=self.case/'producer-home';phome.mkdir();chome=self.case/'consumer-home';chome.mkdir()
  env=dict(os.environ,P9_MODE='local-synthetic',P9_REPO=identity['repository'],P9_SHA=identity['base_sha'],P9_RUN=identity['run_id'],P9_ATTEMPT=identity['attempt'],P9_SCENARIO='none',HOME=str(phome),TOOL_ROOT=str(ptool),WORK_ROOT=str(pwork))
  p=self.shell(w['jobs']['producer']['steps'][1]['run'],env,'producer-process');self.assertEqual(p.returncode,0,p.stderr)
  packet=(pwork/'inbox/capsule.tar').read_bytes();anchor=json.loads((pwork/'external/job-output.json').read_bytes())
  stream=io.BytesIO()
  with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_STORED) as z:z.writestr('capsule.tar',packet)
  archive=stream.getvalue();digest=hashlib.sha256(archive).hexdigest()
  artifact=json.loads(routes[http_double.ART][2]);artifact.update(digest='sha256:'+digest,size_in_bytes=len(archive))
  metadata={'artifact_id':'789','artifact_digest':digest,'expires_at':artifact['expires_at']}
  (pwork/'api').mkdir();(pwork/'api/verified.json').write_text(json.dumps(metadata));env['GITHUB_STEP_SUMMARY']=str(self.case/'synthetic-summary.md')
  p=self.shell(w['jobs']['producer']['steps'][5]['run'],env,'anchor-process');self.assertEqual(p.returncode,0,p.stderr)
  anchor=json.loads((pwork/'external/verified-channel-anchor.json').read_bytes())
  stamp=routes['/log?sig=SYNTHETIC-SIGNATURE'][2].split(b' ',1)[0]
  routes['/log?sig=SYNTHETIC-SIGNATURE']=(200,{},stamp+b' '+p.stdout.encode())
  routes[http_double.ART]=(200,{},http_double.encoded(artifact));routes['/archive?sig=SYNTHETIC-SIGNATURE']=(200,{},archive)
  (cwork/'inbox').mkdir();(cwork/'inbox/capsule.tar').write_bytes(packet)
  (cwork/'external').mkdir();(cwork/'external/job-output.json').write_text(json.dumps(anchor))
  producer_proof=json.loads((pwork/'producer-proof.json').read_bytes())
  denials=[]
  try:
   for path in (ptool,pwork):path.chmod(0)
   for path in (ptool/'cloud_harness.py',pwork/'inbox/capsule.tar'):
    with self.assertRaises(PermissionError):path.read_bytes()
    denials.append(str(path))
   env.update(HOME=str(chome),TOOL_ROOT=str(ctool),WORK_ROOT=str(cwork))
   p=self.shell(w['jobs']['consumer']['steps'][4]['run'],env,'consumer-process');self.assertEqual(p.returncode,0,p.stderr)
   consumer=json.loads((cwork/'consumer-proof.json').read_bytes())
   self.assertTrue(consumer['all_bytes_exact']);self.assertNotEqual(producer_proof['pid'],consumer['pid']);self.assertNotEqual(str(phome),consumer['home'])
   capture=self.case/'after-run'
   def hook(path):
    if path==http_double.ART+'/zip':self.assertTrue((capture/'anchor.json').is_file())
   with http_double.Server(routes,hook) as server:
    acquired=collect.acquire(out=capture,run=identity['run_id'],attempt=identity['attempt'],sha=identity['base_sha'],token=http_double.TOKEN,connect=server.connect)
    self.assertTrue(acquired['acquired'],acquired)
    self.assertTrue(all(req['auth'] is None for req in server.requests if not req['path'].startswith(http_double.PREFIX)))
   proof=after_run.verify(*[json.loads((capture/n).read_bytes()) for n in ('anchor.json','artifact.json','run-attempt.json')],capture/'artifact.zip',self.case/'readback',identity,datetime.now(timezone.utc).isoformat().replace('+00:00','Z'))
   self.assertEqual(proof['file_count'],consumer['restored_files'])
   actual={x.relative_to(self.case/'readback/restored').as_posix():hashlib.sha256(x.read_bytes()).hexdigest() for x in (self.case/'readback/restored').rglob('*') if x.is_file()}
   self.assertEqual(actual,{x['path']:x['sha256'] for x in producer_proof['files']})
   (self.case/'wiring.json').write_text(json.dumps({'transport':'file copy + loopback HTTP doubles; no GitHub transfer','activation':False,'github_transfer_qualified':False,'producer_read_denials':denials,'producer_pid':producer_proof['pid'],'consumer_pid':consumer['pid'],'restored_files':len(actual),'packet_sha256':hashlib.sha256(packet).hexdigest(),'zip_sha256':digest},indent=2))
  finally:
   for path in (ptool,pwork):path.chmod(0o700)
 def test_no_provenance_no_acquisition(self):
  touched=[]
  result=collect.acquire(out=self.case/'no-credential',run='123',attempt='1',sha=http_double.SHA,token='',connect=lambda *a:touched.append(True))
  self.assertFalse(result['acquired']);self.assertEqual(touched,[])
  routes,_,_,_=http_double.fixture();routes['/log?sig=SYNTHETIC-SIGNATURE']=(200,{},b'no authenticated anchor\n')
  with http_double.Server(routes) as s:
   r=collect.acquire(out=self.case/'no-anchor',run='123',attempt='1',sha=http_double.SHA,token=http_double.TOKEN,connect=s.connect)
   self.assertFalse(r['acquired']);self.assertNotIn(http_double.ART+'/zip',[x['path'] for x in s.requests])
 def test_corrupt_archive_and_receipt_are_refused(self):
  routes,i,archive,anchor=http_double.fixture();artifact=json.loads(routes[http_double.ART][2]);run=json.loads(routes[http_double.RUN][2]);now=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
  for n in (0,1):
   bad=copy.deepcopy(anchor);body=archive
   if n==0:body=archive[:-1]+bytes([archive[-1]^1])
   else:bad['receipt_sha256']='0'*64
   path=self.case/(str(n)+'.zip');path.write_bytes(body)
   with self.assertRaises(ValueError):after_run.verify(bad,artifact,run,path,self.case/('refused-'+str(n)),i,now)
 def test_collector_rejects_bad_digest_and_duplicate_anchor(self):
  for n in (0,1):
   routes,i,archive,anchor=http_double.fixture()
   if n==0:routes['/archive?sig=SYNTHETIC-SIGNATURE']=(200,{},b'corrupt')
   else:
    key='/log?sig=SYNTHETIC-SIGNATURE';routes[key]=(200,{},routes[key][2]*2)
   with http_double.Server(routes) as s:
    r=collect.acquire(out=self.case/str(n),run='123',attempt='1',sha=http_double.SHA,token=http_double.TOKEN,connect=s.connect)
    self.assertFalse(r['acquired']);self.assertFalse(r['github_transfer_qualified'])
 def test_existing_linked_and_tool_outputs_refused(self):
  existing=self.case/'existing';existing.mkdir();(existing/'keep').write_bytes(b'keep')
  link=self.case/'link';link.symlink_to(existing,target_is_directory=True)
  for path in (existing,link/'nested',TOOLS/'forbidden-output'):
   with self.assertRaises((ValueError,collect.Refused)):collect.acquire(out=path,run='123',attempt='1',sha=http_double.SHA,token=http_double.TOKEN)
  self.assertEqual((existing/'keep').read_bytes(),b'keep')
 def test_workflow_contracts_and_failed_producer_propagate(self):
  path=ROOT/'.github/workflows/qualification-artifacts.yml';w=json.loads(path.read_bytes());v.validate(path)
  self.assertEqual(set(w['on']),{'workflow_dispatch'});self.assertEqual(w['permissions'],{})
  for job in w['jobs'].values():self.assertEqual(job['permissions'],{'actions':'read'})
  p=self.shell(w['jobs']['consumer']['steps'][1]['run'],dict(os.environ,PRODUCER_RESULT='failure'),'failed-producer');self.assertNotEqual(p.returncode,0)
  for key,mutate in [('trigger',lambda x:x['on'].update(push={})),('retention',lambda x:x['jobs']['producer']['steps'][3]['with'].update({'retention-days':0})),('unpinned',lambda x:x['jobs']['producer']['steps'][3].update(uses='actions/upload-artifact@main')),('digest',lambda x:x['jobs']['consumer']['steps'][2]['with'].update({'digest-mismatch':'warn'})),('permission',lambda x:x['jobs']['producer']['permissions'].update(contents='write'))]:
   bad=copy.deepcopy(w);mutate(bad);p=self.case/(key+'.yml');p.write_text(json.dumps(bad))
   with self.assertRaises(AssertionError):v.validate(p)
