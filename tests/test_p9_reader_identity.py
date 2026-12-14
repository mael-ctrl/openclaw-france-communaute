"""P9 IA: offline admission must bind the exact qualification workflow.
Fixtures are synthetic, not captured GitHub runs or authentic anchors.
"""
import json,subprocess,sys,tempfile,unittest
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TOOLS=ROOT/'outils/qualification_artifacts'
sys.path.insert(0,str(TOOLS))
import after_run,http_double

class ReaderWorkflowIdentity(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='p9-reader-identity-');self.addCleanup(self.tmp.cleanup)
  self.case=Path(self.tmp.name)
  routes,self.identity,archive,self.anchor=http_double.fixture()
  self.run=json.loads(routes[http_double.RUN][2]);self.artifact=json.loads(routes[http_double.ART][2])
  self.archive=self.case/'artifact.zip';self.archive.write_bytes(archive)
  self.out=self.case/'restoration';self.observed=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
 def verify(self):
  return after_run.verify(self.anchor,self.artifact,self.run,self.archive,self.out,self.identity,self.observed)
 def refused(self):
  with self.assertRaisesRegex(ValueError,'^qualification-workflow-required$'):self.verify()
  self.assertFalse(self.out.exists(),'refusal must precede output creation')
 def test_exact_workflow_restores_expected_bytes(self):
  result=self.verify()
  self.assertTrue(result['archive_and_packet_exact'])
  self.assertFalse(result['activation']);self.assertFalse(result['retention_observed'])
  self.assertEqual((self.out/'restored/sample.txt').read_bytes(),b'synthetic evidence only\n')
 def test_foreign_manual_workflow_refused_before_output(self):
  # Only this field changes: every identity, digest and payload remains valid.
  self.run['path']='.github/workflows/maj.yml'
  self.refused()
 def test_missing_workflow_refused_before_output(self):
  del self.run['path'];self.refused()
 def test_workflow_prefix_lookalike_refused_before_output(self):
  self.run['path']='.github/workflows/qualification-artifacts.yml.evil';self.refused()
 def test_foreign_workflow_cli_nonzero_without_restoration(self):
  self.run['path']='.github/workflows/maj.yml'
  args=[sys.executable,'-B',str(TOOLS/'after_run.py')]
  for key,obj in [('run',self.run),('artifact',self.artifact),('anchor',self.anchor)]:
   path=self.case/(key+'.json');path.write_text(json.dumps(obj));args+=['--'+key,str(path)]
  args+=['--archive',str(self.archive),'--out',str(self.out),'--expected-run',self.identity['run_id'],'--expected-attempt',self.identity['attempt'],'--expected-sha',self.identity['base_sha']]
  p=subprocess.run(args,cwd=self.case,capture_output=True,text=True,timeout=10)
  self.assertNotEqual(p.returncode,0,{'stdout':p.stdout,'stderr':p.stderr})
  self.assertIn('qualification-workflow-required',p.stderr)
  self.assertFalse(self.out.exists())

if __name__=='__main__':unittest.main()
