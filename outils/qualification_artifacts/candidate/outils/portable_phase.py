#!/usr/bin/env python3
"""Bounded local capsule extension; no remote persistence or automatic activation.
Only restore() is an admission interface. Receipt MUST be independently trusted.
"""
import io,json,os,re,stat,tarfile
from pathlib import Path
import sauvegarde_cloud as legacy

MAX_BYTES=2_000_000
MAX_FILES=128
need=lambda ok,reason: None if ok else (_ for _ in ()).throw(ValueError(reason))

def safe_names(names):
    seen={};leaves=set(names)
    need(len(leaves)==len(names),'duplicate')
    for name in names:
        need(isinstance(name,str) and len(name)<=100 and re.fullmatch(r'[A-Za-z0-9_./-]+',name) is not None,'nonportable-name')
        parts=name.split('/');need(all(p not in ('','.','..') for p in parts),'traversal-or-absolute')
        for i in range(1,len(parts)+1):
            prefix='/'.join(parts[:i]);key=prefix.lower()
            need(key not in seen or seen[key]==prefix,'case-ambiguity');seen[key]=prefix
            if i<len(parts):need(prefix not in leaves,'file-directory-ambiguity')

def strict_json(raw):
    def pairs(items):
        result={}
        for k,v in items:
            need(k not in result,'duplicate-json-key');result[k]=v
        return result
    return json.loads(raw,object_pairs_hook=pairs)

def safe_absolute(path):
    path=Path(path);need(path.is_absolute() and '..' not in path.parts,'absolute-path')
    need(all(not p.is_symlink() for p in (path,*path.parents)),'symlink-path')
    return path

def inventory(root):
    root=safe_absolute(root);rows=[];total=0;entries=0
    def fail(e):raise e
    for directory,dirs,files in os.walk(root,followlinks=False,onerror=fail):
        entries+=len(dirs)+len(files);need(entries<=256,'entry-budget')
        for name in dirs:need(stat.S_ISDIR((Path(directory)/name).lstat().st_mode),'non-directory')
        for name in files:
            rel=(Path(directory)/name).relative_to(root).as_posix()
            raw,_=legacy.read_regular(root,rel,MAX_BYTES);total+=len(raw)
            need(total<=MAX_BYTES and len(rows)<MAX_FILES,'payload-budget')
            rows.append({'path':rel,'size':len(raw),'sha256':legacy.digest(raw)})
    safe_names([r['path'] for r in rows])
    return sorted(rows,key=lambda x:x['path'])

def valid_identity(identity):
    need(type(identity) is dict and set(identity)=={'repository','base_sha','run_id','attempt','target'},'identity-schema')
    need(identity['repository']=='mael-ctrl/openclaw-france-communaute' and identity['target']=='disk-simulated-only','identity-scope')
    for key,pattern in [('base_sha','[0-9a-f]{40}'),('run_id','[1-9][0-9]*'),('attempt','[1-9][0-9]*')]:
        need(isinstance(identity[key],str) and re.fullmatch(pattern,identity[key]) is not None,'identity-format')

def pack(root,packet,receipt,identity):
    valid_identity(identity)
    root=safe_absolute(root);packet=safe_absolute(packet);receipt=safe_absolute(receipt)
    need(not packet.is_relative_to(root) and not receipt.is_relative_to(root) and packet!=receipt,'external-output')
    rows=inventory(root);need(rows,'empty')
    manifest={'format':'portable-phase/1','identity':identity,'files':rows}
    raw=legacy.encoded(manifest)
    with tarfile.open(packet,'x',format=tarfile.USTAR_FORMAT) as tar:
        for name,data in [('manifest.json',raw)]+[(r['path'],legacy.read_regular(root,r['path'],MAX_BYTES)[0]) for r in rows]:
            info=tarfile.TarInfo(name);info.size=len(data);info.mode=0o600;tar.addfile(info,io.BytesIO(data))
    need(inventory(root)==rows,'changing-source')
    body=packet.read_bytes();need(len(body)<=MAX_BYTES,'packet-budget')
    trust={'format':'portable-trust/1','identity':identity,'packet_sha256':legacy.digest(body),'manifest_sha256':legacy.digest(raw),'files':rows,'provenance':'local-external-receipt-not-GitHub-attestation'}
    with receipt.open('xb') as f:f.write(legacy.encoded(trust));f.flush();os.fsync(f.fileno())
    return trust

def verify(packet,receipt,identity):
    valid_identity(identity)
    packet=safe_absolute(packet);receipt=safe_absolute(receipt)
    trust=strict_json(legacy.read_regular(receipt.parent,receipt.name,128_000)[0])
    need(trust['format']=='portable-trust/1' and trust['identity']==identity,'external-identity')
    body=legacy.read_regular(packet.parent,packet.name,MAX_BYTES)[0]
    need(legacy.digest(body)==trust['packet_sha256'],'external-packet-digest')
    files={};total=0
    with tarfile.open(fileobj=io.BytesIO(body),mode='r:') as tar:
        for m in tar:
            need(m.isfile() and not m.pax_headers,'regular-only')
            need(m.offset_data==m.offset+512 and body[m.offset+156:m.offset+157] in (b'0',b'\0'),'no-extended-headers')
            need(m.name not in files and len(files)<=MAX_FILES,'duplicate-or-count')
            need(0<=m.size<=MAX_BYTES,'member-budget')
            total+=m.size;need(total<=MAX_BYTES,'total-budget')
            safe_names([*files,m.name])
            files[m.name]=tar.extractfile(m).read()
        need(len(body)-tar.offset>=1024 and len(body)%512==0 and not any(body[tar.offset:]),'ambiguous-trailing-data')
    raw=files.pop('manifest.json')
    need(legacy.digest(raw)==trust['manifest_sha256'],'manifest-digest')
    manifest=strict_json(raw)
    need(manifest['format']=='portable-phase/1' and manifest['identity']==identity,'manifest-identity')
    need(manifest['files']==trust['files'],'external-inventory')
    need(0<len(manifest['files'])<=MAX_FILES,'inventory-count')
    safe_names([r['path'] for r in manifest['files']])
    expected={r['path']:r for r in manifest['files']}
    need(len(expected)==len(manifest['files']) and set(files)==set(expected),'omission-or-extra')
    for name,data in files.items():
        need(type(expected[name]['size']) is int,'integer-size')
        need(len(data)==expected[name]['size'] and legacy.digest(data)==expected[name]['sha256'],'member-integrity')
    return manifest,files

def restore(packet,receipt,dest,identity):
    manifest,files=verify(packet,receipt,identity)
    dest=Path(dest);need(dest.is_absolute() and '..' not in dest.parts,'absolute-new-destination')
    need(all(not p.is_symlink() for p in (dest,*dest.parents)),'destination-symlink')
    dest.mkdir(mode=0o700)
    for name,data in files.items():
        path=dest/name;path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
        with path.open('xb') as f:f.write(data)
    need(inventory(dest)==manifest['files'],'restoration-mismatch')
    return manifest

def verify_relocation(a,phase,relocation):
    root,packet,receipt,identity=relocation
    root=safe_absolute(root)
    manifest,files=verify(packet,receipt,identity)
    need(inventory(root)==manifest['files'],'restored-closure-changed-or-consumed')
    need(a.source==root/'workspace' and a.site==root/'workspace/_site' and a.out==root/'prepared' and a.anchor==root/'phase-anchor.json','relocation-layout')
    need(identity['base_sha']==a.base_sha==phase['base_sha'],'relocation-base')
    need(identity['target']=='disk-simulated-only','unqualified-target')
    config=strict_json(files['workspace/config.json'])
    need(config['identity']==identity,'configuration-identity')
    anchor=strict_json(files['prepared/anchor.json'])
    need(anchor['run_id']==identity['run_id'] and anchor['attempt']==identity['attempt'],'run-identity')
    required={'workspace/engine/run.py','workspace/fixture.py','workspace/config.json','workspace/outils/phases_ftp.py','workspace/outils/portable_phase.py','workspace/outils/export_avant_ftp.py','workspace/outils/sauvegarde_cloud.py','workspace/outils/verifier_liens_hors_ligne.py','phase-anchor.json','prepared/phase.json','prepared/anchor.json','prepared/bundle/state.tar','prepared/bundle/metadata.json','prepared/bundle/receipt.json'}
    need(required<=set(files),'runtime-closure-missing')
    need(strict_json(files['prepared/phase.json'])==phase,'relocation-phase')
    # No phase/source path, seal, receipt or timestamp is rewritten here.
    return manifest

def resume_restored(root,packet,receipt,identity):
    from types import SimpleNamespace
    import phases_ftp
    root=safe_absolute(root)
    a=SimpleNamespace(source=root/'workspace',site=root/'workspace/_site',out=root/'prepared',anchor=root/'phase-anchor.json',base_sha=identity['base_sha'])
    return phases_ftp.resume(a,relocation=(root,packet,receipt,identity))
