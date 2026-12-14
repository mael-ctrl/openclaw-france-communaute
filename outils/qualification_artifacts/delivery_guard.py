"""Contrôles structurels fermés de la remise, pas analyse générale de code hostile."""
import base64,json,re
from pathlib import Path

def validate_tree(root):
 root=Path(root);rows=[]
 banned=(b'crabe-'+b'chantiers',b'/'+b'Users/',b'/'+b'home/',b'source_'+b'reader')
 def check(raw,name):
  if any(s in raw for s in banned):raise ValueError('path-leak-or-history-dependency: '+name)
 for p in sorted(root.rglob('*')):
  if p.is_symlink():raise ValueError('linked-source')
  if not p.is_file():continue
  name=p.relative_to(root).as_posix();check(p.read_bytes(),name);rows.append(name)
  if name=='.github/workflows/qualification-artifacts.yml':
   from validate_workflow import bootstrap_files
   w=json.loads(p.read_bytes())
   for job in w['jobs'].values():
    for key,item in bootstrap_files(job['steps'][0]['run']).items():check(base64.b64decode(item['b64'],validate=True),key)
 return rows

def validate_addition_patch(text,allowlist):
 # Narrow format emitted by the delivery generator; not a general patch parser.
 sections=re.split(r'^diff --git ',text,flags=re.M)
 if sections[0] or len(sections)<2:raise ValueError('invalid-patch-envelope')
 paths=[]
 for section in sections[1:]:
  lines=section.splitlines();m=re.fullmatch(r'a/([A-Za-z0-9_./-]+) b/\1',lines[0])
  if not m:raise ValueError('patch-path')
  name=m[1]
  if name.startswith('/') or '..' in Path(name).parts or name not in allowlist or name in paths:raise ValueError('patch-outside-allowlist')
  if len(lines)<6 or lines[1]!='new file mode 100644' or lines[2]!='--- /dev/null' or lines[3]!='+++ b/'+name:raise ValueError('not-regular-addition')
  h=re.fullmatch(r'@@ -0,0 \+1(?:,([0-9]+))? @@',lines[4])
  if not h or len(lines[5:])!=int(h[1] or 1) or not all(s.startswith('+') for s in lines[5:]):raise ValueError('non-addition-hunk')
  paths.append(name)
 if set(paths)!=set(allowlist):raise ValueError('incomplete-addition-set')
 return paths
