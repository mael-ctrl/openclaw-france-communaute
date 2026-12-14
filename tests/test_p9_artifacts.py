"""Contrats P9 portables, IA; transports et identifiants exclusivement fictifs."""
import json,os,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
TOOLS=ROOT/'outils/qualification_artifacts'
sys.path.insert(0,str(TOOLS))
import collect,http_double

class PortableHandoff(unittest.TestCase):
 def setUp(self):
  import tempfile
  if os.environ.get('TEST_OUT'):
   self.case=Path(os.environ['TEST_OUT'])/self._testMethodName;self.case.mkdir()
  else:
   self.temporary=tempfile.TemporaryDirectory(prefix='p9-');self.addCleanup(self.temporary.cleanup);self.case=Path(self.temporary.name)
 def test_collector_writes_outside_installed_code(self):
  routes,identity,archive,anchor=http_double.fixture()
  with http_double.Server(routes) as server:
   try:result=collect.acquire(out=self.case/'capture',run=identity['run_id'],attempt=identity['attempt'],sha=identity['base_sha'],token=http_double.TOKEN,connect=server.connect)
   except collect.Refused as e:self.fail('portable destination refused: '+str(e))
  self.assertTrue(result['acquired'],result)
  self.assertEqual((self.case/'capture/artifact.zip').read_bytes(),archive)
  self.assertFalse(result['activation']);self.assertFalse(result['github_transfer_qualified'])

 def test_reader_cli_writes_outside_installed_code(self):
  import subprocess
  routes,i,archive,anchor=http_double.fixture();capture=self.case/'capture'
  with http_double.Server(routes) as server:
   result=collect.acquire(out=capture,run=i['run_id'],attempt=i['attempt'],sha=i['base_sha'],token=http_double.TOKEN,connect=server.connect)
  self.assertTrue(result['acquired'])
  args=[sys.executable,'-B',str(TOOLS/'after_run.py')]
  for key,name in [('anchor','anchor.json'),('artifact','artifact.json'),('run','run-attempt.json'),('archive','artifact.zip')]:args.extend(['--'+key,str(capture/name)])
  args.extend(['--expected-sha',i['base_sha'],'--expected-run',i['run_id'],'--expected-attempt',i['attempt'],'--out',str(self.case/'readback')])
  p=subprocess.run(args,capture_output=True,text=True,cwd=self.case)
  self.assertEqual(p.returncode,0,p.stderr)
  self.assertTrue(json.loads(p.stdout)['archive_and_packet_exact'])
  self.assertFalse(json.loads(p.stdout)['activation'])

 def test_cli_uses_current_home_not_author_home(self):
  import contextlib,io
  from types import SimpleNamespace
  from unittest.mock import patch
  routes,i,_,_=http_double.fixture()
  args=['collect.py','--run',i['run_id'],'--attempt',i['attempt'],'--sha',i['base_sha'],'--out',str(self.case/'capture')]
  with http_double.Server(routes) as server:
   def conn(host,port,**kw):return http_double.http.client.HTTPConnection('127.0.0.1',server.server.server_port,timeout=kw['timeout'])
   with patch('sys.argv',args),patch('collect.subprocess.run',return_value=SimpleNamespace(returncode=0,stdout=http_double.TOKEN.encode())) as gh,patch('collect.http.client.HTTPSConnection',side_effect=conn),contextlib.redirect_stdout(io.StringIO()):
    self.assertEqual(collect.main(),0)
   used=gh.call_args.kwargs['env']
   self.assertEqual(used['HOME'],os.environ['HOME'])
   self.assertEqual(used['GH_CONFIG_DIR'],str(Path(os.environ['HOME'])/'.config/gh'))
   self.assertNotIn('GH_TOKEN',used);self.assertNotIn('HTTP_PROXY',used)

 def test_validator_cli_discovers_installed_workflow(self):
  import subprocess
  p=subprocess.run([sys.executable,'-B',str(TOOLS/'validate_workflow.py')],capture_output=True,text=True,cwd=self.case)
  self.assertEqual(p.returncode,0,p.stderr)
  self.assertTrue(json.loads(p.stdout)['valid'])

 def test_tree_guard_rejects_path_leak_and_history_dependency(self):
  import importlib.util,shutil
  self.assertIsNotNone(importlib.util.find_spec('delivery_guard'),'missing portable dependency guard')
  import delivery_guard as g
  g.validate_tree(TOOLS)
  for n,bad in enumerate([b'/'+b'Users/'+b'author/private/file',b'../'+b'crabe-'+b'chantiers/archive/module.py',b'from source_'+b'reader import after_run']):
   copy=self.case/str(n);copy.mkdir();(copy/'leak.py').write_bytes(bad)
   with self.assertRaises(ValueError):g.validate_tree(copy)
  link=self.case/'linked';link.mkdir();(link/'module.py').symlink_to(TOOLS/'collect.py')
  with self.assertRaises(ValueError):g.validate_tree(link)

 def test_patch_guard_rejects_outside_allowlist(self):
  import delivery_guard as g
  self.assertTrue(callable(getattr(g,'validate_addition_patch',None)),'missing addition-only guard')
  good='diff --git a/docs/p9.md b/docs/p9.md\nnew file mode 100644\n--- /dev/null\n+++ b/docs/p9.md\n@@ -0,0 +1 @@\n+hello\n'
  self.assertEqual(g.validate_addition_patch(good,['docs/p9.md']),['docs/p9.md'])
  literal=good.replace('+hello\n','+a string containing diff --git is not a header\n')
  self.assertEqual(g.validate_addition_patch(literal,['docs/p9.md']),['docs/p9.md'])
  for bad in [good.replace('docs/p9.md','engine/run.py'),good.replace('--- /dev/null','--- a/docs/p9.md'),good.replace('100644','120000'),good.replace('docs/p9.md','../escape'),good+good]:
   with self.assertRaises(ValueError):g.validate_addition_patch(bad,['docs/p9.md'])

 def test_workflow_rejects_appended_remote_invocation(self):
  import validate_workflow as v
  w=json.loads((ROOT/'.github/workflows/qualification-artifacts.yml').read_bytes())
  w['jobs']['producer']['steps'][1]['run']+='\ngh workflow run maj.yml'
  bad=self.case/'bad.yml';bad.write_text(json.dumps(w))
  with self.assertRaises(AssertionError):v.validate(bad)

 def test_discovery_works_without_private_test_environment(self):
  import subprocess
  env=dict(os.environ);env.pop('TEST_OUT',None)
  p=subprocess.run([sys.executable,'-B','-m','unittest','test_p9_artifacts.PortableHandoff.test_collector_writes_outside_installed_code'],cwd=ROOT/'tests',env=env,capture_output=True,text=True)
  self.assertEqual(p.returncode,0,p.stderr)

if __name__=='__main__':unittest.main()
