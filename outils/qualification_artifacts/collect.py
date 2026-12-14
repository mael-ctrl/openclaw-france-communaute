#!/usr/bin/env python3
"""Independent read-only acquisition BEFORE the unchanged offline after_run reader.
No latest, upload, checkout, dispatch, extraction, or activation. GET only.
"""
import argparse,base64,hashlib,http.client,json,os,re,signal,ssl,subprocess,sys,time
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from cloud_harness import REPO,validate_metadata,timestamp
from portable_phase import strict_json,valid_identity,safe_absolute
API='https://api.github.com'
PREFIX='/repos/'+REPO+'/actions'
WORKFLOW='.github/workflows/qualification-artifacts.yml'
MAX_API=1_000_000;MAX_LOG=4_000_000;MAX_ZIP=2_100_000
GH_ENV={'HOME':str(Path.home()),'GH_CONFIG_DIR':os.environ.get('GH_CONFIG_DIR',str(Path.home()/'.config/gh')),'PATH':os.environ.get('PATH','/usr/bin:/bin'),'GH_PROMPT_DISABLED':'1'}
if os.environ.get('SSL_CERT_FILE'):GH_ENV['SSL_CERT_FILE']=os.environ['SSL_CERT_FILE']
def utc():return datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
def encoded(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
class Refused(Exception):pass
def require(ok,reason):
 if not ok:raise Refused(reason)
def https_connect(parsed,timeout):
 cafile=os.environ.get('SSL_CERT_FILE')
 if not cafile and sys.platform=='darwin' and Path('/etc/ssl/cert.pem').is_file():cafile='/etc/ssl/cert.pem'
 return http.client.HTTPSConnection(parsed.hostname,443,timeout=timeout,context=ssl.create_default_context(cafile=cafile))

def storage_redirect(url,previous=None):
 require(isinstance(url,str) and 0<len(url)<=8192 and url.isascii() and not re.search(r'[\x00-\x20\x7f\\]',url),'unsafe-redirect-url')
 p=urlsplit(url)
 require(p.scheme=='https' and not p.username and not p.password and not p.fragment and p.port in (None,443),'unsafe-redirect-origin')
 host=p.hostname or ''
 require(re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)*',host) and (host.endswith('.blob.core.windows.net') or host.endswith('.actions.githubusercontent.com')),'unapproved-storage-origin')
 require(p.netloc in (host,host+':443') and p.query and p.path.startswith('/'),'unsigned-or-ambiguous-storage-url')
 if previous:require(host==previous.hostname,'storage-origin-changed')
 return p

class Session:
 def __init__(self,out,token,seconds,max_bytes,connect):
  self.out=out;self.token=token;self.deadline=time.monotonic()+seconds;self.max_bytes=max_bytes;self.bytes=0;self.events=[];self.connect=connect;self.secrets=[]
 def remaining(self):
  left=self.deadline-time.monotonic();require(left>0,'duration-budget');return min(left,15)
 def save(self,name,raw):
  secrets=self.secrets+([self.token.encode()] if self.token else [])
  require(not any(x in raw for x in secrets),'credential-in-response-withheld')
  with (self.out/name).open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
 def event(self,data):
  self.events.append(data)
  with (self.out/'http.jsonl').open('ab') as f:f.write(encoded(data));f.flush()
 def get(self,path,name,cap,download=False):
  url=API+path
  for hop in range(3):
   p=urlsplit(url)
   headers={'User-Agent':'p9-after-run-readonly/1','Accept-Encoding':'identity'}
   if hop==0:headers.update({'Authorization':'Bearer '+self.token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'})
   record={'endpoint':path if hop==0 else '[signed-storage-url-omitted]','origin':p.scheme+'://'+p.netloc,'hop':hop,'started_at':utc(),'authorization_sent':hop==0,'method':'GET'}
   self.event(dict(record,phase='request'))
   c=self.connect(p,self.remaining())
   try:
    c.request('GET',p.path+('?' +p.query if p.query else ''),headers=headers)
    response=c.getresponse();record['status']=response.status;self.event(record)
    if response.status in (301,302,303,307,308):
     require(download,'unexpected-api-redirect');target=response.getheader('Location')
     require(isinstance(target,str) and self.token not in target,'credential-in-redirect-withheld')
     target_parts=storage_redirect(target,p if hop else None)
     self.secrets.append(target.encode())
     for key,values in parse_qs(target_parts.query).items():
      if key.lower() in ('sig','signature','token'):
       self.secrets.extend(v.encode() for v in values if v)
     url=target;continue
    require(response.getheader('Content-Encoding') in (None,'identity'),'unexpected-content-encoding')
    length=response.getheader('Content-Length')
    require(length is None or re.fullmatch('[0-9]+',length),'invalid-content-length')
    if length is not None:require(int(length)<=cap and int(length)<=self.max_bytes-self.bytes,'byte-budget')
    chunks=[];size=0
    while True:
     self.remaining()
     if c.sock:c.sock.settimeout(self.remaining())
     chunk=response.read1(min(65536,cap-size+1,self.max_bytes-self.bytes+1))
     if not chunk:break
     size+=len(chunk);self.bytes+=len(chunk)
     require(size<=cap and self.bytes<=self.max_bytes,'byte-budget');chunks.append(chunk)
    raw=b''.join(chunks);self.save(name,raw)
    require(length is None or size==int(length),'truncated-content-length')
    require(response.status==200,'http-status-'+str(response.status))
    return raw
   finally:c.close()
  raise Refused('redirect-limit')
 def api(self,path,name):return strict_json(self.get(path,name,MAX_API))

def acquire(*,out,run,attempt,sha,token=None,token_provider=None,connect=https_connect,seconds=60,max_bytes=12_000_000,hard_deadline=False):
 out=safe_absolute(out)
 require(out.parent.is_dir() and not out.is_relative_to(R),'fresh-output-outside-tool-required')
 require(not out.exists(),'fresh-output-required')
 os.umask(0o077);out.mkdir(mode=0o700)
 s=Session(out,token,seconds,max_bytes,connect)
 result={'acquired':False,'activation':False,'github_transfer_qualified':False,'retention_observed':False,'started_at':utc(),'repository':REPO}
 old_handler=None;armed=False
 def expired(signum,frame):raise Refused('duration-budget')
 try:
  identity={'repository':REPO,'base_sha':sha,'run_id':run,'attempt':attempt,'target':'disk-simulated-only'};valid_identity(identity)
  require(0<seconds<=120 and 0<max_bytes<=24_000_000,'invalid-budget')
  if hard_deadline:
   require(signal.getitimer(signal.ITIMER_REAL)==(0.0,0.0),'existing-process-timer')
   old_handler=signal.signal(signal.SIGALRM,expired);armed=True
   signal.setitimer(signal.ITIMER_REAL,max(.001,s.deadline-time.monotonic()))
  result['identity']=identity
  if token is None and token_provider:token=token_provider(s.remaining())
  s.token=token
  require(isinstance(token,str) and len(token)>=8 and not re.search(r'\s',token),'credential-unavailable')
  rp=PREFIX+'/runs/'+run+'/attempts/'+attempt
  context=s.api(rp,'run-attempt.json')
  require(all(type(context[k]) is int for k in ('id','run_attempt')) and type(context['repository']['id']) is int,'run-integer-identity')
  require(context['id']==int(run) and context['run_attempt']==int(attempt) and context['head_sha']==sha and context['repository']['full_name']==REPO,'run-identity')
  require(context['path']==WORKFLOW and context['event']=='workflow_dispatch','qualification-workflow-required')
  require(context['status']=='completed' and context['conclusion']=='success','run-not-completed-successfully')
  require(timestamp(context['updated_at'])<=timestamp(utc()),'capture-before-completion')
  jobs=s.api(rp+'/jobs?per_page=100&page=1','jobs.json')
  require(jobs['total_count']==len(jobs['jobs'])<=100,'incomplete-jobs-list')
  producers=[j for j in jobs['jobs'] if j['name']=='producer'];require(len(producers)==1,'unique-producer-required');job=producers[0]
  require(type(job['id']) is int and job['id']>0 and job['run_id']==int(run) and job['run_attempt']==int(attempt) and job['head_sha']==sha,'producer-identity')
  require(job['status']=='completed' and job['conclusion']=='success','producer-not-successful')
  log=s.get(PREFIX+'/jobs/'+str(job['id'])+'/logs','producer.log',MAX_LOG,download=True).decode('utf-8')
  matches=[]
  for line in log.splitlines():
   match=re.fullmatch(r'([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]+)?Z) P9_ANCHOR_JSON=(.*)',line)
   if match:
    if match[1]:require(timestamp(job['started_at'])<=timestamp(match[1])<=timestamp(job['completed_at']),'anchor-outside-producer')
    matches.append(match[2])
  require(len(matches)==1,'one-exact-anchor-required')
  anchor=strict_json(matches[0]);require(anchor['identity']==identity,'anchor-identity')
  s.save('anchor.json',matches[0].encode()+b'\n')
  require(anchor['schema']=='p9-job-output/1' and anchor['synthetic_payload'] is True,'anchor-schema')
  require(isinstance(anchor['receipt_b64'],str) and len(anchor['receipt_b64'])<=172_000,'receipt-budget')
  receipt=base64.b64decode(anchor['receipt_b64'],validate=True)
  require(len(receipt)<=128_000 and hashlib.sha256(receipt).hexdigest()==anchor['receipt_sha256'],'anchor-receipt-digest')
  trust=strict_json(receipt)
  require(trust['format']=='portable-trust/1' and trust['identity']==identity and trust['packet_sha256']==anchor['packet_sha256'],'anchor-receipt-identity')
  declared=anchor['github_artifact'];aid=declared['artifact_id']
  require(isinstance(aid,str) and re.fullmatch('[1-9][0-9]*',aid),'artifact-id-format')
  artifact=s.api(PREFIX+'/artifacts/'+aid,'artifact.json')
  validate_metadata(artifact,context,identity,aid,declared['artifact_digest'],utc())
  require(artifact['expires_at']==declared['expires_at'],'expiration-changed')
  require(type(artifact['size_in_bytes']) is int and 0<artifact['size_in_bytes']<=MAX_ZIP,'artifact-size-budget')
  archive=s.get(PREFIX+'/artifacts/'+aid+'/zip','artifact.zip',MAX_ZIP,download=True)
  require(hashlib.sha256(archive).hexdigest()==declared['artifact_digest'],'raw-zip-digest-mismatch')
  require(len(archive)==artifact['size_in_bytes'],'raw-zip-size-mismatch')
  validate_metadata(artifact,context,identity,aid,declared['artifact_digest'],utc())
  s.remaining()
  result.update(acquired=True,identity=identity,producer_job_id=job['id'],artifact_id=aid,archive_bytes=len(archive),anchor_before_archive=True)
 except Exception as e:
  # Never persist arbitrary exception text (could contain token or signed URL).
  result['refusal']=str(e) if isinstance(e,Refused) else 'validation-or-transport-'+type(e).__name__
 finally:
  if armed:signal.setitimer(signal.ITIMER_REAL,0);signal.signal(signal.SIGALRM,old_handler)
 result.update(finished_at=utc(),received_bytes=s.bytes)
 s.save('result.json',encoded(result));return result

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for key in ('run','attempt','sha','out'):ap.add_argument('--'+key,required=True)
 ap.add_argument('--max-bytes',type=int,default=12_000_000);ap.add_argument('--seconds',type=float,default=60)
 a=ap.parse_args()
 # Token is resolved in memory only, after validating identity/output/budgets.
 def credential(timeout):
  p=subprocess.run(['gh','auth','token','--hostname','github.com'],env=GH_ENV,cwd=R,capture_output=True,timeout=min(timeout,10))
  return p.stdout.decode().strip() if p.returncode==0 else ''
 try:
  result=acquire(out=Path(a.out),run=a.run,attempt=a.attempt,sha=a.sha,token_provider=credential,seconds=a.seconds,max_bytes=a.max_bytes,hard_deadline=True)
 except Exception:
  print('Acquisition refused before completion; no credential printed.',file=sys.stderr);return 2
 print(json.dumps(result,indent=2));return 0 if result['acquired'] else 1
if __name__=='__main__':raise SystemExit(main())
