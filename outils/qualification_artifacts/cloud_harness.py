#!/usr/bin/env python3
"""Qualification only. Reuses sealed portable reader/exporter; no deployment."""
import base64,hashlib,importlib.util,json,os,re,shutil,sys
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'candidate/outils'))
import portable_phase as portable
need=portable.need
REPO='mael-ctrl/openclaw-france-communaute'
BASE='acda1b56c11967fcc1b1a0946bf26005493f165a'
def digest(raw):return hashlib.sha256(raw).hexdigest()
def encoded(value):return (json.dumps(value,sort_keys=True,separators=(',',':'))+'\n').encode()
def identity():
 value={'repository':os.environ['P9_REPO'],'base_sha':os.environ['P9_SHA'],'run_id':os.environ['P9_RUN'],'attempt':os.environ['P9_ATTEMPT'],'target':'disk-simulated-only'}
 portable.valid_identity(value)
 if os.environ.get('P9_MODE')=='github':
  need(os.environ.get('GITHUB_EVENT_NAME')=='workflow_dispatch','manual-only')
  need(os.environ.get('P9_ACK')=='QUALIFY_SYNTHETIC_ONLY','acknowledgement')
  need(value['base_sha']==os.environ.get('GITHUB_SHA')==os.environ.get('P9_EXPECTED_SHA'),'exact-workflow-sha')
  need(value['repository']==os.environ.get('GITHUB_REPOSITORY') and value['run_id']==os.environ.get('GITHUB_RUN_ID') and value['attempt']==os.environ.get('GITHUB_RUN_ATTEMPT'),'github-context')
 else:need(os.environ.get('P9_MODE')=='local-synthetic','explicit-mode')
 return value

def produce(out):
 i=identity();root=out/'producer';root.mkdir();work=root/'workspace';work.mkdir()
 for part in ('engine','outils'):shutil.copytree(R/'candidate'/part,work/part)
 shutil.copyfile(R/'fixtures/fixture.py',work/'fixture.py')
 (work/'config.json').write_bytes(encoded({'identity':i,'url_site':'https://example.invalid','scenario':{},'simulation':{'producers':True,'FTP':True,'announcements':True},'dependencies':'Python stdlib; synthetic micro-site only'}))
 (work/'data').mkdir()
 for name,value in {'journal.jsonl':'','etat.json':'{}','breves.json':'[]','stats.json':'{}','sources.json':'[]'}.items():(work/'data'/name).write_text(value)
 spec=importlib.util.spec_from_file_location('fixture',work/'fixture.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f)
 need(f.prepare()==0,'preparation-failure')
 events=[json.loads(x)['event'] for x in (root/'events.jsonl').read_text().splitlines()]
 need('ftp-SIMULATED' not in events and 'social' not in events,'unexpected-side-effect')
 (out/'inbox').mkdir();(out/'external').mkdir()
 packet=out/'inbox/capsule.tar';receipt=out/'external/receipt.json'
 trust=portable.pack(root,packet,receipt,i)
 anchor={'schema':'p9-job-output/1','synthetic_payload':True,'identity':i,'common_base':BASE,'receipt_b64':base64.b64encode(receipt.read_bytes()).decode(),'receipt_sha256':digest(receipt.read_bytes()),'packet_sha256':trust['packet_sha256'],'producer_pid':os.getpid(),'producer_home':os.environ['HOME'],'provenance':'local-synthetic-channel' if os.environ['P9_MODE']=='local-synthetic' else 'github-needs-producer-output'}
 (out/'external/job-output.json').write_bytes(encoded(anchor))
 (out/'producer-proof.json').write_bytes(encoded({'pid':os.getpid(),'files':trust['files'],'identity':i,'events':events,'packet_bytes':packet.stat().st_size}))
 if os.environ.get('GITHUB_OUTPUT'):
  with open(os.environ['GITHUB_OUTPUT'],'a') as h:
   for k in ('receipt_b64','receipt_sha256','packet_sha256'):h.write(k+'='+anchor[k]+'\n')
 return anchor

def load_anchor(out):
 if os.environ['P9_MODE']=='local-synthetic':return json.loads((out/'external/job-output.json').read_text())
 return {'schema':'p9-job-output/1','synthetic_payload':True,'identity':identity(),'receipt_b64':os.environ['P9_RECEIPT_B64'],'receipt_sha256':os.environ['P9_RECEIPT_SHA256'],'packet_sha256':os.environ['P9_PACKET_SHA256'],'provenance':'github-needs-producer-output'}

def consume(out):
 i=identity();anchor=load_anchor(out)
 need(anchor['identity']==i,'stale-receipt-identity')
 raw=base64.b64decode(anchor['receipt_b64'],validate=True)
 need(digest(raw)==anchor['receipt_sha256'],'job-output-receipt-digest')
 trust=portable.strict_json(raw);need(trust['identity']==i,'stale-receipt-identity')
 need(trust['packet_sha256']==anchor['packet_sha256'],'job-output-packet-digest')
 external=out/'consumer-external';external.mkdir();receipt=external/'receipt.json';receipt.write_bytes(raw)
 (external/'channel.json').write_bytes(encoded(anchor))
 packet=out/'inbox/capsule.tar';dest=out/'restored'
 manifest=portable.restore(packet,receipt,dest,i)
 need(portable.inventory(dest)==trust['files'],'restored-bytes')
 proof={'pid':os.getpid(),'home':os.environ['HOME'],'all_bytes_exact':True,'restored_files':len(manifest['files']),'packet_sha256':digest(packet.read_bytes()),'cloud_qualified':False,'activation':False,'scope':'package restoration only; no FTP or restored code execution'}
 (out/'consumer-proof.json').write_bytes(encoded(proof));return proof

def validate_upload(outcome,artifact_id,artifact_digest):
 need(outcome=='success','upload-not-successful')
 need(isinstance(artifact_id,str) and re.fullmatch('[1-9][0-9]*',artifact_id) is not None,'missing-or-invalid-artifact-id')
 need(isinstance(artifact_digest,str) and re.fullmatch('[0-9a-f]{64}',artifact_digest) is not None,'missing-or-invalid-artifact-digest')
 return artifact_id,artifact_digest

def timestamp(value):
 from datetime import datetime
 need(isinstance(value,str) and value.endswith('Z'),'missing-or-invalid-api-timestamp')
 return datetime.fromisoformat(value[:-1]+'+00:00')

def validate_metadata(artifact,run,i,artifact_id,artifact_digest,now):
 from datetime import timedelta
 validate_upload('success',artifact_id,artifact_digest)
 portable.valid_identity(i)
 need(type(artifact['id']) is int and str(artifact['id'])==artifact_id,'artifact-id-mismatch')
 need(artifact['name']==f"p9-synthetic-{i['run_id']}-{i['attempt']}",'artifact-attempt-name')
 need(artifact['digest']=='sha256:'+artifact_digest,'artifact-api-digest-missing-or-mismatch')
 need(artifact['expired'] is False,'artifact-expired')
 wr=artifact['workflow_run'];repo=run['repository']
 need(str(wr['id'])==str(run['id'])==i['run_id'],'artifact-run')
 need(wr['head_sha']==run['head_sha']==i['base_sha'],'artifact-sha')
 need(wr['repository_id']==repo['id'] and repo['full_name']==i['repository'],'artifact-repository')
 need(str(run['run_attempt'])==i['attempt'] and run['event']=='workflow_dispatch','run-attempt-event')
 start=timestamp(run['run_started_at']);created=timestamp(artifact['created_at']);expiry=timestamp(artifact['expires_at']);observed=timestamp(now)
 need(start<=created<=observed<expiry,'stale-artifact-or-expired')
 need(created<expiry<=created+timedelta(days=2),'retention-outside-one-day-qualification-bound')
 return {'artifact_id':artifact_id,'artifact_digest':artifact_digest,'expires_at':artifact['expires_at'],'observed_at':now,'retention_observed':False,'attempt_binding':'attempt API + unique artifact name + created_at; artifact API has no run_attempt'}

def cloud_check(out):
 from datetime import datetime,timezone
 import urllib.request,urllib.error
 i=identity();aid,sha=validate_upload(os.environ.get('P9_UPLOAD_OUTCOME'),os.environ.get('P9_ARTIFACT_ID'),os.environ.get('P9_ARTIFACT_DIGEST'))
 need(os.environ.get('P9_MODE')=='github','no-local-cloud-response')
 proofs=out/'api';proofs.mkdir(exist_ok=True)
 # Metadata endpoints have no legitimate storage redirect. Never let urllib
 # forward the API Authorization header to a Location supplied by a response.
 class NoRedirect(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,req,fp,code,msg,headers,newurl):return None
 opener=urllib.request.build_opener(NoRedirect())
 def get(path,label):
  req=urllib.request.Request('https://api.github.com/'+path,headers={'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','Authorization':'Bearer '+os.environ['GH_TOKEN']},method='GET')
  try:
   with opener.open(req,timeout=30) as response:raw=response.read(1_000_001)
   need(len(raw)<=1_000_000,'api-response-budget');value=json.loads(raw)
  except urllib.error.HTTPError as e:
   (proofs/(label+'-refusal.json')).write_bytes(encoded({'status':e.code,'verification':'not-acquired','endpoint':path}));raise
  (proofs/(label+'.json')).write_bytes(encoded(value));return value
 a=get(f"repos/{i['repository']}/actions/artifacts/{aid}",'artifact')
 run=get(f"repos/{i['repository']}/actions/runs/{i['run_id']}/attempts/{i['attempt']}",'run-attempt')
 result=validate_metadata(a,run,i,aid,sha,datetime.now(timezone.utc).isoformat().replace('+00:00','Z'))
 (proofs/'verified.json').write_bytes(encoded(result))
 if os.environ.get('GITHUB_OUTPUT'):
  with open(os.environ['GITHUB_OUTPUT'],'a') as h:h.write('expires_at='+result['expires_at']+'\n')
 return result

def main():
 role,out=sys.argv[1:];out=Path(out).absolute()
 result={'produce':produce,'consume':consume,'cloud-check':cloud_check}[role](out)
 print(json.dumps({k:v for k,v in result.items() if k!='receipt_b64'},sort_keys=True))
if __name__=='__main__':main()
