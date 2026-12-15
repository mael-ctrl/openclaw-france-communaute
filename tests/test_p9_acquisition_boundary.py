"""Synthetic adversarial captures only; no real service or credential used."""
import base64, json, os, subprocess, sys, tempfile, unittest
from datetime import datetime, timezone
from unittest.mock import patch
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TOOLS=ROOT/'outils/qualification_artifacts'
sys.path.insert(0,str(TOOLS))
import after_run, collect, http_double

class AcquisitionBoundary(unittest.TestCase):
 def setUp(self):
  if os.environ.get('CASE_OUT'):
   self.case=Path(os.environ['CASE_OUT'])/self._testMethodName;self.case.mkdir()
  else:
   temporary=tempfile.TemporaryDirectory(prefix='p9-acquisition-');self.addCleanup(temporary.cleanup);self.case=Path(temporary.name)
  self.routes,self.identity,self.archive,self.anchor=http_double.fixture()
  self.run=json.loads(self.routes[http_double.RUN][2]);self.artifact=json.loads(self.routes[http_double.ART][2])
  self.out=self.case/'restoration'
 def cli(self, raw_overrides=None):
  raw_overrides=raw_overrides or {};cmd=[sys.executable,str(TOOLS/'after_run.py')]
  for key,obj in [('run',self.run),('artifact',self.artifact),('anchor',self.anchor)]:
   p=self.case/(key+'.json');p.write_bytes(raw_overrides.get(key,http_double.encoded(obj)));cmd+=['--'+key,str(p)]
  archive=self.case/'artifact.zip';archive.write_bytes(self.archive)
  cmd+=['--archive',str(archive),'--out',str(self.out),'--expected-run',self.identity['run_id'],'--expected-attempt',self.identity['attempt'],'--expected-sha',self.identity['base_sha']]
  p=subprocess.run(cmd,cwd=self.case,capture_output=True,text=True,timeout=10)
  (self.case/'cli-result.json').write_text(json.dumps({'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'output_exists':self.out.exists(),'restored_exists':(self.out/'restored').exists(),'synthetic':True},indent=2)+'\n')
  return p
 def test_duplicate_run_identity_cli_refused_before_restoration(self):
  # A conflicting first value, followed by the expected value: ordinary json.loads
  # silently chooses the latter; acquisition uses strict_json for the same bytes.
  raw=http_double.encoded(self.run).replace(b'"id":123',b'"id":999,"id":123',1)
  self.assertNotEqual(raw,http_double.encoded(self.run))
  with self.assertRaisesRegex(ValueError,'duplicate-json-key'):collect.strict_json(raw)
  p=self.cli({'run':raw})
  self.assertNotEqual(p.returncode,0,'ambiguous run capture admitted: '+p.stdout)
  self.assertIn('duplicate-json-key',p.stderr)
  self.assertFalse(self.out.exists(),'refusal must precede any restoration output')

 def duplicate_cli_refused(self,key,raw):
  p=self.cli({key:raw})
  self.assertNotEqual(p.returncode,0,'ambiguous capture admitted: '+p.stdout)
  self.assertIn('duplicate-json-key',p.stderr);self.assertFalse(self.out.exists())
 def test_duplicate_artifact_id_cli_refused_before_restoration(self):
  raw=http_double.encoded(self.artifact).replace(b'"id":789',b'"id":999,"id":789',1)
  self.assertNotEqual(raw,http_double.encoded(self.artifact));self.duplicate_cli_refused('artifact',raw)
 def test_duplicate_anchor_receipt_digest_cli_refused_before_restoration(self):
  raw=http_double.encoded(self.anchor).replace(b'"receipt_sha256":',b'"receipt_sha256":"'+b'0'*64+b'","receipt_sha256":',1)
  self.assertNotEqual(raw,http_double.encoded(self.anchor));self.duplicate_cli_refused('anchor',raw)
 def test_duplicate_nested_anchor_attempt_cli_refused_before_restoration(self):
  raw=http_double.encoded(self.anchor).replace(b'"attempt":"1"',b'"attempt":"2","attempt":"1"',1)
  self.assertNotEqual(raw,http_double.encoded(self.anchor));self.duplicate_cli_refused('anchor',raw)
 def test_unambiguous_cli_restores_exact_bytes(self):
  p=self.cli();self.assertEqual(p.returncode,0,p.stderr)
  self.assertEqual((self.out/'restored/sample.txt').read_bytes(),b'synthetic evidence only\n')
  self.assertFalse(json.loads(p.stdout)['activation'])
 def acquire(self,hook=None):
  with http_double.Server(self.routes,hook) as server:
   result=collect.acquire(out=self.case/'capture',run=self.identity['run_id'],attempt=self.identity['attempt'],sha=self.identity['base_sha'],token=http_double.TOKEN,connect=server.connect)
   paths=[r['path'] for r in server.requests]
  (self.case/'observed.json').write_text(json.dumps({'synthetic':True,'result':result,'requested_paths':paths},indent=2)+'\n')
  self.assertFalse(result['activation']);self.assertFalse(result['github_transfer_qualified'])
  return result,paths
 def set_anchor_route(self,raw=None):
  key='/log?sig=SYNTHETIC-SIGNATURE';stamp=self.routes[key][2].split(b' ',1)[0]
  self.routes[key]=(200,{},stamp+b' P9_ANCHOR_JSON='+(raw if raw is not None else http_double.encoded(self.anchor)))
 def test_collector_duplicate_run_id_refused_before_jobs(self):
  raw=http_double.encoded(self.run).replace(b'"id":123',b'"id":999,"id":123',1)
  self.routes[http_double.RUN]=(200,{},raw)
  r,paths=self.acquire();self.assertFalse(r['acquired']);self.assertEqual(paths,[http_double.RUN])
 def test_collector_duplicate_anchor_digest_refused_before_artifact(self):
  raw=http_double.encoded(self.anchor).replace(b'"receipt_sha256":',b'"receipt_sha256":"'+b'0'*64+b'","receipt_sha256":',1)
  self.set_anchor_route(raw);r,paths=self.acquire()
  self.assertFalse(r['acquired']);self.assertNotIn(http_double.ART,paths)
 def test_collector_expiry_at_observation_refused_before_zip(self):
  observed=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
  self.artifact['expires_at']=observed;self.anchor['github_artifact']['expires_at']=observed
  self.routes[http_double.ART]=(200,{},http_double.encoded(self.artifact));self.set_anchor_route()
  with patch.object(collect,'utc',return_value=observed):r,paths=self.acquire()
  self.assertFalse(r['acquired']);self.assertNotIn(http_double.ART+'/zip',paths)
 def test_collector_expiry_during_zip_refuses_acquired_even_with_raw_zip(self):
  clock=[datetime.now(timezone.utc).isoformat().replace('+00:00','Z')]
  def hook(path):
   if path=='/archive?sig=SYNTHETIC-SIGNATURE':clock[0]=self.artifact['expires_at']
  with patch.object(collect,'utc',side_effect=lambda:clock[0]):r,paths=self.acquire(hook)
  self.assertIn(http_double.ART+'/zip',paths);self.assertFalse(r['acquired'])
  self.assertEqual((self.case/'capture/artifact.zip').read_bytes(),self.archive)
  self.assertFalse((self.case/'capture/restored').exists())
 def verify(self,observed=None):
  p=self.case/'artifact.zip';p.write_bytes(self.archive)
  return after_run.verify(self.anchor,self.artifact,self.run,p,self.out,self.identity,observed or datetime.now(timezone.utc).isoformat().replace('+00:00','Z'))
 def test_reader_exact_expiry_refused_before_output(self):
  with self.assertRaisesRegex(ValueError,'stale-artifact-or-expired'):self.verify(self.artifact['expires_at'])
  self.assertFalse(self.out.exists())
 def test_reader_receipt_digest_tamper_refused_before_output(self):
  self.anchor['receipt_sha256']='0'*64
  with self.assertRaisesRegex(ValueError,'external-receipt-digest'):self.verify()
  self.assertFalse(self.out.exists())
 def test_reader_manifest_digest_tamper_refused_before_extraction(self):
  trust=json.loads(base64.b64decode(self.anchor['receipt_b64']));trust['manifest_sha256']='0'*64
  raw=http_double.encoded(trust);self.anchor.update(receipt_b64=base64.b64encode(raw).decode(),receipt_sha256=http_double.sha(raw))
  with self.assertRaisesRegex(ValueError,'manifest-digest'):self.verify()
  # The existing reader may retain its quarantine envelope, but no extraction.
  self.assertFalse((self.out/'restored').exists());self.assertFalse((self.out/'result.json').exists())
  (self.case/'observed.json').write_text(json.dumps({'synthetic':True,'output_envelope_exists':self.out.exists(),'restored_exists':False,'admission_result_exists':False},indent=2)+'\n')
 def test_reader_duplicate_receipt_json_resealed_refused_before_output(self):
  raw=base64.b64decode(self.anchor['receipt_b64']).replace(b'"format":"portable-trust/1"',b'"format":"other","format":"portable-trust/1"',1)
  self.anchor.update(receipt_b64=base64.b64encode(raw).decode(),receipt_sha256=http_double.sha(raw))
  with self.assertRaisesRegex(ValueError,'duplicate-json-key'):self.verify()
  self.assertFalse(self.out.exists())
 def test_reader_corrupt_zip_refused_before_output(self):
  self.archive=self.archive[:-1]+bytes([self.archive[-1]^1])
  with self.assertRaisesRegex(ValueError,'archive-vs-api-and-channel-digest'):self.verify()
  self.assertFalse(self.out.exists())

if __name__=='__main__':unittest.main()
