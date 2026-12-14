#!/usr/bin/env python3
"""Experimental same-workspace phase boundary, disabled unless explicitly selected.
No Git attestation, upload or inter-runner restoration. Exporter from 2 December unchanged.
"""
import json,os,re,stat
from pathlib import Path
from types import SimpleNamespace
import export_avant_ftp as export
legacy=export.legacy
need=export.need

def add_arguments(p):
    g=p.add_mutually_exclusive_group()
    g.add_argument('--phase-prepare');g.add_argument('--phase-resume')
    for key in ('sha','anchor','run-id','attempt'):p.add_argument('--phase-'+key)
    for key in ('max-bytes','max-files','site-max-bytes'):p.add_argument('--phase-'+key,type=int)

def safe_path(path):
    p=Path(path)
    need(p.is_absolute() and '..' not in p.parts,'absolute-path')
    for part in (p,*p.parents):need(not part.is_symlink(),'symlink-path')
    return p

def options(args,source,site):
    values={k:v for k,v in vars(args).items() if k.startswith('phase_')}
    if all(v is None for v in values.values()):return None
    need(bool(args.phase_prepare) != bool(args.phase_resume),'phase-required')
    need(not args.essai and not args.sans_deploiement,'deployment-required')
    need(all(v is None for k,v in vars(args).items() if k.startswith('export_')),'mixed-export-options')
    need(isinstance(args.phase_sha,str) and re.fullmatch('[0-9a-f]{40}',args.phase_sha),'sha-format')
    source=safe_path(source);site=safe_path(site);out=safe_path(args.phase_prepare or args.phase_resume)
    anchor=safe_path(args.phase_anchor or '')
    need(not out.is_relative_to(source) and not source.is_relative_to(out),'state-outside-source')
    need(not anchor.is_relative_to(source) and not anchor.is_relative_to(out),'external-anchor')
    need(out.parent.is_dir() and anchor.parent.is_dir(),'existing-parents')
    mode='prepare' if args.phase_prepare else 'resume'
    if mode=='prepare':
        need(not out.exists() and not anchor.exists(),'fresh-output-anchor')
        need(isinstance(args.phase_run_id,str) and re.fullmatch('[1-9][0-9]*',args.phase_run_id),'run-id')
        need(isinstance(args.phase_attempt,str) and re.fullmatch('[1-9][0-9]*',args.phase_attempt),'attempt')
        for value,ceiling in [(args.phase_max_bytes,legacy.MAX_BYTES),(args.phase_max_files,legacy.MAX_FILES),(args.phase_site_max_bytes,64*1024*1024)]:need(type(value) is int and 1<=value<=ceiling,'explicit-budget')
    else:
        need(all(v is None for v in (args.phase_run_id,args.phase_attempt,args.phase_max_bytes,args.phase_max_files,args.phase_site_max_bytes)),'resume-identity-from-anchor')
    return SimpleNamespace(mode=mode,source=source,site=site,out=out,anchor=anchor,base_sha=args.phase_sha,run_id=args.phase_run_id,attempt=args.phase_attempt,max_bytes=args.phase_max_bytes,max_files=args.phase_max_files,site_max_bytes=args.phase_site_max_bytes,phase='before',pipeline_code=None)

def build_inventory(a):
    need(a.site.is_dir() and not a.site.is_symlink(),'site-missing')
    rows=[];total=0;entries=0
    def scan_error(exc):raise exc
    for root,dirs,files in os.walk(a.site,followlinks=False,onerror=scan_error):
        entries+=len(dirs)+len(files);need(entries<=10000,'site-entry-budget')
        for name in dirs:need(stat.S_ISDIR((Path(root)/name).lstat().st_mode),'site-directory')
        for name in sorted(files):
            relative=(Path(root)/name).relative_to(a.site).as_posix()
            raw,_=legacy.read_regular(a.site,relative)
            total+=len(raw);need(total<=a.site_max_bytes,'site-byte-budget')
            rows.append({'path':relative,'size':len(raw),'sha256':legacy.digest(raw)})
    need(rows,'empty-site')
    return sorted(rows,key=lambda x:x['path'])

def durable_new(path,raw):
    with path.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    fd=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)

def prepare(a,context):
    build=build_inventory(a)
    receipt=export.capture(a)
    need(build_inventory(a)==build,'build-mutated-during-export')
    phase={'format':'pipeline-phase/1','status':'prepared','base_sha':a.base_sha,
           'source':str(a.source),'site':str(a.site),'context':context,
           'site_max_bytes':a.site_max_bytes,'build':build,
           'export_anchor_sha256':receipt['anchor_sha256'],
           'runtime_sha256':legacy.digest((Path(__file__).parents[1]/'engine/run.py').read_bytes())}
    raw=legacy.encoded(phase)
    durable_new(a.out/'phase.json',raw)
    durable_new(a.anchor,legacy.encoded({'format':'phase-trust/1','phase_sha256':legacy.digest(raw),'base_sha':a.base_sha,'provenance':'local-external-anchor-not-GitHub-attestation'}))
    return receipt


def read_json(root,name,limit=2*1024*1024):
    raw,_=legacy.read_regular(root,name,limit)
    return json.loads(raw),raw


def resume(a, relocation=None):
    trust,_=read_json(a.anchor.parent,a.anchor.name,4096)
    phase,raw=read_json(a.out,'phase.json')
    need(trust['format']=='phase-trust/1' and legacy.digest(raw)==trust['phase_sha256'],'external-anchor-mismatch')
    need(phase['format']=='pipeline-phase/1' and phase['status']=='prepared','phase-status')
    need(phase['base_sha']==trust['base_sha']==a.base_sha,'base-sha-mismatch')
    if relocation is None:
        need(phase['source']==str(a.source) and phase['site']==str(a.site),'same-workspace-required')
    else:
        # New admission path only: original phase/anchors remain byte-identical.
        import portable_phase
        portable_phase.verify_relocation(a, phase, relocation)
    need(phase['runtime_sha256']==legacy.digest((Path(__file__).parents[1]/'engine/run.py').read_bytes()),'runtime-changed')
    anchor,raw=read_json(a.out,'anchor.json')
    need(legacy.digest(raw)==phase['export_anchor_sha256'],'export-anchor-mismatch')
    need(anchor['format']=='pre-ftp-export/1' and anchor['stage']=='prepared-before-ftp' and anchor['pipeline_outcome']=='in_progress' and anchor['pipeline_code'] is None,'export-not-prepared')
    need(anchor['base_sha']==a.base_sha,'export-base-sha')
    legacy.verify(SimpleNamespace(bundle=a.out/'bundle',expected_sha256=anchor['receipt_sha256'],extract=None))
    metadata,_=read_json(a.out/'bundle','metadata.json')
    for key in ('base_sha','run_id','attempt','phase','pipeline_outcome','files'):
        need(metadata[key]==anchor[key],'export-identity-mismatch')
    need({p.name for p in a.out.iterdir()}=={'bundle','anchor.json','phase.json'},'incomplete-or-consumed-phase')
    a.site_max_bytes=phase['site_max_bytes']
    need(type(a.site_max_bytes) is int and 1<=a.site_max_bytes<=64*1024*1024,'site-budget')
    a.max_bytes=legacy.MAX_BYTES;a.max_files=legacy.MAX_FILES
    initial=export.census(a)
    need(initial[0]==anchor['files'],'live-data-changed')
    need(build_inventory(a)==phase['build'],'live-build-changed')
    need(export.census(a)==initial,'live-data-changing')
    # Claim before any FTP or announcement. Interrupted/failed claims stay closed;
    # no automatic retry and no exactly-once guarantee after manual rollback.
    durable_new(a.out/'consumed.json',legacy.encoded({'status':'attempted','base_sha':a.base_sha}))
    return phase['context']
