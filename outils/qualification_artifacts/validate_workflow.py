#!/usr/bin/env python3
"""Static JSON-as-YAML 1.2 + pinned action contracts + real Bash syntax checks."""
import ast,base64,hashlib,json,os,re,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parent

def contract(name,section):
 text=(R/'contracts'/name/'action.yml').read_text()
 block=text.split(section+':\n',1)[1].split('\n'+('outputs:' if section=='inputs' else 'runs:'),1)[0]
 return set(re.findall(r'^  ([a-z][a-z0-9-]*):',block,re.M))
def bootstrap_files(script):
 code=script.split("<<'PY'\n",1)[1].rsplit('\nPY',1)[0]
 node=next(n for n in ast.parse(code).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='files')
 return ast.literal_eval(node.value)
def validate(path):
 raw=Path(path).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==(R/'contracts/workflow.sha256').read_text().strip(),'unreviewed-workflow-bytes'
 w=json.loads(raw);assert set(w['on'])=={'workflow_dispatch'}
 assert w['permissions']=={} and set(w['jobs'])=={'producer','consumer'}
 assert w['jobs']['consumer']['needs']=='producer' and w['jobs']['consumer']['if']=='${{ always() }}'
 assert set(w['on']['workflow_dispatch']['inputs'])=={'acknowledgement','expected_sha','scenario'}
 checked=[]
 for role,job in w['jobs'].items():
  assert job['permissions']=={'actions':'read'} and job['runs-on']=='ubuntu-24.04' and job['timeout-minutes']==10
  assert not job.get('container')
  assert job['env']=={'TOOL_ROOT':'${{ github.workspace }}/p9-bootstrap-'+role,'WORK_ROOT':'${{ github.workspace }}/p9-'+role},'unavailable-job-env-context-or-path'
  ids=[s['id'] for s in job['steps']];assert len(ids)==len(set(ids))
  for step in job['steps']:
   assert not step.get('continue-on-error',False)
   if 'uses' in step:
    match=re.fullmatch(r'actions/(upload-artifact|download-artifact)@([0-9a-f]{40})',step['uses']);assert match,'unexpected action/checkout'
    action,sha=match.groups();pin=json.loads((R/'contracts'/action/'sources.json').read_text())['sha'];assert sha==pin
    args=step['with'];assert set(args)<=contract(action,'inputs')
    if action=='upload-artifact':
     assert args['retention-days']==1 and args['if-no-files-found']=='error' and args['overwrite'] is False and args['archive'] is True and args['include-hidden-files'] is False
    else:
     assert 'name' not in args and 'pattern' not in args and args['artifact-ids']=='${{ needs.producer.outputs.artifact_id }}'
     assert args['digest-mismatch']=='error' and args['skip-decompress'] is False and args['run-id']=='${{ github.run_id }}' and args['repository']=='${{ github.repository }}' and args['github-token']=='${{ github.token }}'
    checked.append({'job':role,'step':step['id'],'uses':step['uses'],'inputs':sorted(args)})
   if 'run' in step:
    assert '${{' not in step['run'],'expression injection in shell'
    p=subprocess.run(['/bin/bash','-n'],input=step['run'],capture_output=True,text=True);assert p.returncode==0,p.stderr
  b=bootstrap_files(job['steps'][0]['run'])
  for name,item in b.items():
   raw=base64.b64decode(item['b64'],validate=True);assert hashlib.sha256(raw).hexdigest()==item['sha256'] and raw==(R/name).read_bytes(),name
  if role=='consumer':assert set(b)=={'cloud_harness.py','candidate/outils/portable_phase.py','candidate/outils/sauvegarde_cloud.py'}
 assert w['jobs']['producer']['steps'][3]['with']['path']=='${{ env.WORK_ROOT }}/inbox/capsule.tar'
 assert 'test "$PRODUCER_RESULT" = success' in w['jobs']['consumer']['steps'][1]['run']
 text=json.dumps(w)
 for out in re.findall(r'steps\.(?:packet|receipt|evidence)\.outputs\.([a-z-]+)',text):assert out in contract('upload-artifact','outputs'),out
 for key in ('receipt_b64','receipt_sha256','packet_sha256','artifact_id','artifact_digest','upload_outcome','expires_at'):assert key in w['jobs']['producer']['outputs']
 return {'valid':True,'syntax':'JSON subset of YAML 1.2','action_contracts':checked,'service_validation':False,'upstream_executed':False}

def exercise_bootstraps(path,out):
 w=json.loads(Path(path).read_text());out.mkdir();results={}
 for role in ('producer','consumer'):
  tool=out/('tool-'+role);work=out/('work-'+role);script=w['jobs'][role]['steps'][0]['run']
  env=dict(os.environ,TOOL_ROOT=str(tool),WORK_ROOT=str(work))
  # Use already available interpreter; runner's python3 resolution remains a Linux qualification.
  script=script.replace("python3 - <<'PY'",'"'+sys.executable+'" -B - <<\'PY\'')
  p=subprocess.run(['/bin/bash','-euo','pipefail','-c',script],env=env,capture_output=True,text=True);assert p.returncode==0,p.stderr
  rows=bootstrap_files(w['jobs'][role]['steps'][0]['run'])
  assert {x.relative_to(tool).as_posix() for x in tool.rglob('*') if x.is_file()}==set(rows)
  for name in rows:assert (tool/name).read_bytes()==(R/name).read_bytes()
  results[role]={'file_count':len(rows),'bytes_exact':True}
 report={'exact':True,'consumer_has_engine':(out/'tool-consumer/candidate/engine').exists(),'consumer_has_fixture':(out/'tool-consumer/fixtures').exists(),'materializations':results}
 (out/'result.json').write_text(json.dumps(report,indent=2));return report
if __name__=='__main__':print(json.dumps(validate(R.parents[1]/'.github/workflows/qualification-artifacts.yml'),indent=2))
