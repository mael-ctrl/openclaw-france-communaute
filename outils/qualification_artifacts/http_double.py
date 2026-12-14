"""Synthetic HTTP path only; no GitHub transfer qualification."""
import base64,copy,hashlib,http.client,io,json,os,socket,tarfile,threading,time,unittest,zipfile
from datetime import datetime,timezone,timedelta
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
try:
 import collect
except ModuleNotFoundError:
 collect=None
R=Path(__file__).resolve().parent
REPO='mael-ctrl/openclaw-france-communaute';SHA='79f75fadb46eb333ce0c4d2cf7c59ecba1214de5';TOKEN='test-credential-not-real-abcdefgh'
API='https://api.github.com';PREFIX='/repos/'+REPO+'/actions';RUN=PREFIX+'/runs/123/attempts/1';ART=PREFIX+'/artifacts/789';LOG=PREFIX+'/jobs/456/logs'
def encoded(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def fixture():
 now=datetime.now(timezone.utc);ts=lambda d:d.isoformat().replace('+00:00','Z')
 identity={'repository':REPO,'base_sha':SHA,'run_id':'123','attempt':'1','target':'disk-simulated-only'}
 payload=b'synthetic evidence only\n';files=[{'path':'sample.txt','size':len(payload),'sha256':sha(payload)}]
 manifest=encoded({'format':'portable-phase/1','identity':identity,'files':files});stream=io.BytesIO()
 with tarfile.open(fileobj=stream,mode='w',format=tarfile.USTAR_FORMAT) as t:
  for n,b in [('manifest.json',manifest),('sample.txt',payload)]:
   info=tarfile.TarInfo(n);info.size=len(b);t.addfile(info,io.BytesIO(b))
 packet=stream.getvalue();receipt=encoded({'format':'portable-trust/1','identity':identity,'packet_sha256':sha(packet),'manifest_sha256':sha(manifest),'files':files})
 stream=io.BytesIO()
 with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_STORED) as z:z.writestr('capsule.tar',packet)
 archive=stream.getvalue();expiry=ts(now+timedelta(hours=23))
 run={'id':123,'run_attempt':1,'head_sha':SHA,'repository':{'id':42,'full_name':REPO},'event':'workflow_dispatch','path':'.github/workflows/qualification-artifacts.yml','status':'completed','conclusion':'success','run_started_at':ts(now-timedelta(minutes=2)),'updated_at':ts(now-timedelta(seconds=10))}
 job={'id':456,'run_id':123,'run_attempt':1,'head_sha':SHA,'name':'producer','status':'completed','conclusion':'success','started_at':run['run_started_at'],'completed_at':run['updated_at']}
 artifact={'id':789,'name':'p9-synthetic-123-1','digest':'sha256:'+sha(archive),'expired':False,'created_at':ts(now-timedelta(minutes=1)),'expires_at':expiry,'workflow_run':{'id':123,'head_sha':SHA,'repository_id':42},'size_in_bytes':len(archive),'archive_download_url':API+ART+'/zip'}
 anchor={'schema':'p9-job-output/1','synthetic_payload':True,'identity':identity,'receipt_b64':base64.b64encode(receipt).decode(),'receipt_sha256':sha(receipt),'packet_sha256':sha(packet),'github_artifact':{'artifact_id':'789','artifact_digest':sha(archive),'expires_at':expiry}}
 log=ts(now-timedelta(seconds=20)).encode()+b' P9_ANCHOR_JSON='+encoded(anchor)
 routes={RUN:(200,{},encoded(run)),RUN+'/jobs?per_page=100&page=1':(200,{},encoded({'total_count':1,'jobs':[job]})),LOG:(302,{'Location':'https://p9.blob.core.windows.net/log?sig=SYNTHETIC-SIGNATURE'},b''),'/log?sig=SYNTHETIC-SIGNATURE':(200,{},log),ART:(200,{},encoded(artifact)),ART+'/zip':(302,{'Location':'https://p9.blob.core.windows.net/archive?sig=SYNTHETIC-SIGNATURE'},b''),'/archive?sig=SYNTHETIC-SIGNATURE':(200,{},archive)}
 return routes,identity,archive,anchor
class Server:
 def __init__(self,routes,hook=None):
  self.routes=routes;self.requests=[];self.hook=hook;owner=self
  class H(BaseHTTPRequestHandler):
   def log_message(self,*a):pass
   def do_GET(self):
    owner.requests.append({'method':'GET','path':self.path,'auth':self.headers.get('Authorization'),'host':self.headers.get('Host')})
    if owner.hook:owner.hook(self.path)
    status,headers,body=owner.routes.get(self.path,(404,{},b'not found'))
    self.send_response(status)
    for k,v in headers.items():self.send_header(k,v)
    if 'Content-Length' not in headers:self.send_header('Content-Length',str(len(body)))
    self.end_headers()
    try:self.wfile.write(body)
    except (BrokenPipeError,ConnectionResetError):pass
  self.server=ThreadingHTTPServer(('127.0.0.1',0),H);self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
 def __enter__(self):self.thread.start();return self
 def __exit__(self,*a):self.server.shutdown();self.server.server_close();self.thread.join()
 def connect(self,parsed,timeout):
  return http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=timeout)
