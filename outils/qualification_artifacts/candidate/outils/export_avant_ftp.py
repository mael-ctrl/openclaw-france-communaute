#!/usr/bin/env python3
"""Capture sélective avant FTP. Préparation locale, jamais sauvegarde durable.
Réemploi exact de sauvegarde_cloud.py; ni Git, ni réseau, ni écriture producteur.
"""
import argparse
import json
from pathlib import Path
import tarfile
from types import SimpleNamespace
import sauvegarde_cloud as legacy

REQUIRED = {'data/'+n for n in ('journal.jsonl','etat.json','breves.json','stats.json','sources.json')}

def need(ok, reason):
    if not ok:
        raise ValueError(reason)

def census(a):
    source=Path(a.source)
    names=legacy.inventory(source)
    need(REQUIRED <= set(names), 'required-data-missing')
    need(1 <= a.max_files <= legacy.MAX_FILES and len(names) <= a.max_files, 'file-budget')
    need(1 <= a.max_bytes <= legacy.MAX_BYTES, 'byte-budget')
    files=[]; stamps=[]; total=0
    for name in names:
        data,stamp=legacy.read_regular(source,name)
        total+=len(data)
        need(total <= a.max_bytes, 'byte-budget')
        files.append({'path':name,'size':len(data),'sha256':legacy.digest(data)})
        stamps.append(stamp)
    need(legacy.inventory(source)==names, 'inventory-changed')
    return files,stamps

def capture(a):
    # Extension de vocabulaire uniquement: ne pas fabriquer un succès de job
    # alors que la capture précède FTP. Le format v1 et les octets sont inchangés.
    legacy.OUTCOMES.add('in_progress')
    before = a.phase == 'before'
    need((before and a.pipeline_code is None) or (not before and a.pipeline_code is not None), 'phase-code')
    outcome = 'in_progress' if before else ('success' if a.pipeline_code == 0 else 'failure')
    target=Path(a.out)
    need(target.is_absolute() and not target.exists() and target.parent.is_dir(), 'new-absolute-output')
    need(not target.resolve().is_relative_to(Path(a.source).resolve()), 'output-inside-producer')
    for p in (target,*target.parents):need(not p.is_symlink(),'symlink-output')
    need(a.pipeline_code is None or 0 <= a.pipeline_code <= 255, 'pipeline-code-range')
    initial = census(a)
    out = legacy.fresh_directory(a.out)
    result = legacy.pack(SimpleNamespace(source=a.source, out=out/'bundle',
        base_sha=a.base_sha, pipeline_outcome=outcome, job_status=outcome,
        phase=a.phase, run_id=a.run_id, attempt=a.attempt, max_bytes=a.max_bytes))
    m = json.loads((out/'bundle/metadata.json').read_bytes())
    need(census(a)==initial and m['files']==initial[0], 'state-changed-during-capture')
    legacy.verify(SimpleNamespace(bundle=out/'bundle',expected_sha256=result['receipt_sha256'],extract=None))
    anchor = {'format':'pre-ftp-export/1', 'stage':'prepared-before-ftp' if before else 'finalization-attempt',
        'base_sha':a.base_sha,'run_id':a.run_id,'attempt':a.attempt,'phase':a.phase,
        'pipeline_outcome':outcome,'pipeline_code':a.pipeline_code,
        'receipt_sha256':result['receipt_sha256'],'files':m['files'],
        'absent_optional':m['absent_optional'], 'github_upload_executed':False,
        'durable_backup_proven':False,'automatic_resume_allowed':False,
        'consistency':'best-effort-quiescent-not-atomic',
        'provenance':'local-declaration-not-github-attestation'}
    raw=legacy.encoded(anchor)
    with (out/'anchor.json').open('xb') as f:f.write(raw)
    return {'anchor_sha256':legacy.digest(raw),'file_count':len(m['files']),
            'stage':anchor['stage'],'github_upload_executed':False}

def recover(a):
    anchor_path=Path(a.anchor)
    raw,_=legacy.read_regular(anchor_path.parent,anchor_path.name,2*1024*1024)
    need(legacy.digest(raw)==a.expected_anchor,'anchor-hash')
    anchor=json.loads(raw)
    need(anchor['format']=='pre-ftp-export/1','anchor-format')
    verified=legacy.verify(SimpleNamespace(bundle=a.bundle,expected_sha256=anchor['receipt_sha256'],extract=None))
    mraw,_=legacy.read_regular(Path(a.bundle),'metadata.json',2*1024*1024)
    m=json.loads(mraw)
    need(m['files']==anchor['files'],'inventory-mismatch')
    for key in ('base_sha','run_id','attempt','phase','pipeline_outcome'):
        need(m[key]==anchor[key],'identity-mismatch')
    result=legacy.verify(SimpleNamespace(bundle=a.bundle,expected_sha256=anchor['receipt_sha256'],extract=a.out))
    return {**result,'recovery':'local-quarantine-only','automatic_resume_allowed':False,'durable_backup_proven':False}

def add_arguments(parser):
    parser.add_argument('--export-avant-ftp',help='sortie neuve hors dépôt; désactivé par défaut')
    for key in ('base-sha','run-id','attempt'):
        parser.add_argument('--export-'+key)
    for key in ('max-bytes','max-files'):
        parser.add_argument('--export-'+key,type=int)

def options(args, source):
    values=[args.export_avant_ftp,args.export_base_sha,args.export_run_id,args.export_attempt,args.export_max_bytes,args.export_max_files]
    if all(v is None for v in values):return None
    need(all(v is not None for v in values), 'export-options-required-together')
    need(not args.essai and not args.sans_deploiement, 'export-requires-deployment-mode')
    need(legacy.re.fullmatch('[0-9a-f]{40}',args.export_base_sha) is not None, 'base-sha')
    need(legacy.re.fullmatch('[1-9][0-9]*',args.export_run_id) is not None, 'run-id')
    need(legacy.re.fullmatch('[1-9][0-9]*',args.export_attempt) is not None, 'attempt')
    need(1 <= args.export_max_bytes <= legacy.MAX_BYTES and 1 <= args.export_max_files <= legacy.MAX_FILES, 'export-budget')
    out=Path(args.export_avant_ftp)
    need(out.is_absolute() and not out.exists() and out.parent.is_dir(), 'new-absolute-output')
    need(not out.resolve().is_relative_to(Path(source).resolve()), 'output-inside-producer')
    for p in (out,*out.parents):need(not p.is_symlink(),'symlink-output')
    return SimpleNamespace(source=source,out=out,base_sha=args.export_base_sha,run_id=args.export_run_id,attempt=args.export_attempt,max_bytes=args.export_max_bytes,max_files=args.export_max_files,phase='before',pipeline_code=None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    c=sub.add_parser('capture')
    for name in ('source','out','base-sha','run-id','attempt'):c.add_argument('--'+name,required=True)
    c.add_argument('--max-bytes',required=True,type=int)
    c.add_argument('--max-files',required=True,type=int)
    c.add_argument('--phase',required=True,choices=('before','after'))
    c.add_argument('--pipeline-code',type=int)
    r=sub.add_parser('recover')
    for name in ('bundle','anchor','expected-anchor','out'):r.add_argument('--'+name,required=True)
    a=p.parse_args()
    try:
        result=capture(a) if a.command=='capture' else recover(a)
    except (OSError,ValueError,KeyError,TypeError,tarfile.TarError) as exc:
        previous=getattr(a,'pipeline_code',None)
        status=previous if type(previous) is int and 1 <= previous <= 255 else 1
        p.exit(status,'export refusé: '+type(exc).__name__+'\n')
    print(json.dumps(result,sort_keys=True))
    if a.command=='capture' and a.phase=='after':return a.pipeline_code
    return 0
if __name__=='__main__':raise SystemExit(main())
