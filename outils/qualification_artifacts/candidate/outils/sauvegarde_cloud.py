#!/usr/bin/env python3
"""Paquet d'état indépendant : aucune fusion, commande Git ou réparation de sceau."""
import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import tarfile
import re
import os
import stat

MAX_BYTES = 64 * 1024 * 1024
MAX_FILE = 32 * 1024 * 1024
MAX_FILES = 5000
OUTCOMES = {'success', 'failure', 'cancelled', 'skipped', 'not_started'}
SECRET = re.compile(rb'(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16}|["\x27](?:password|mot_de_passe|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|authorization|cookie)["\x27]\s*:\s*["\x27][^"\x27]+)', re.I)

ROOT_FILES = frozenset('breves.json deploy_etat.json etat.json journal.jsonl publications.jsonl social_etat.json sources.json stats.json trafic.json'.split())


def selected(name):
    parts = name.split('/')
    if len(parts) == 2 and parts[0] == 'data':
        return parts[1] in ROOT_FILES
    if len(parts) != 3 or parts[0] != 'data':
        return False
    if parts[1] == 'articles':
        return re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*\.json', parts[2]) is not None
    if parts[1] == 'preuves':
        return re.fullmatch(r'manifeste-\d{4}-\d{2}-\d{2}\.json', parts[2]) is not None
    return False


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()


def fingerprint(st):
    return (st.st_dev, st.st_ino, st.st_mode, st.st_nlink, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def read_regular(root, name, limit=MAX_FILE):
    """Open every component with NOFOLLOW; never read devices, links or FIFOs."""
    parts = name.split('/')
    if any(p in ('', '.', '..') for p in parts):
        raise ValueError('unsafe path')
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for part in parts[:-1]:
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        child = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        with os.fdopen(child, 'rb') as handle:
            before = os.fstat(handle.fileno())
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size > limit:
                raise ValueError('unsafe file or size')
            data = handle.read(limit + 1)
            after = os.fstat(handle.fileno())
        if len(data) > limit or fingerprint(before) != fingerprint(after):
            raise ValueError('file changed or oversized')
        return data, fingerprint(after)
    finally:
        os.close(fd)


def inventory(source):
    names = []
    for relative in ('data', 'data/articles', 'data/preuves'):
        directory = source/relative
        if relative != 'data' and not directory.exists() and not directory.is_symlink():
            continue
        if not stat.S_ISDIR(directory.lstat().st_mode):
            raise ValueError('unsafe state directory')
        for path in directory.iterdir():
            name = path.relative_to(source).as_posix()
            if selected(name):
                names.append(name)
    if 'data/journal.jsonl' not in names or len(names) > MAX_FILES:
        raise ValueError('journal missing or too many files')
    return sorted(names)


def fresh_directory(path):
    path = Path(os.path.abspath(path))
    for parent in (path.parent, *path.parents):
        if parent.is_symlink():
            raise ValueError('symlink output parent')
    path.mkdir(mode=0o700)
    return path


def pack_checkpoint(args):
    """Opt-in : cœur v1 + checkpoint v3 séparé, enveloppe existante inchangée."""
    import tempfile
    from types import SimpleNamespace
    import recuperation_hors_ligne as recovery
    with tempfile.TemporaryDirectory(prefix='.checkpoint-export-', dir=Path(args.out).parent) as tmp:
        core_args = SimpleNamespace(**vars(args))
        core_args.checkpoint = None
        core_args.identity = None
        core_args.out = str(Path(tmp) / 'state')
        result = pack(core_args)
        return recovery.prepare(SimpleNamespace(bundle=core_args.out,
            receipt_sha256=result['receipt_sha256'], identity=args.identity,
            checkpoint=args.checkpoint, out=args.out, max_bytes=args.max_bytes))


def pack(args):
    if (getattr(args, 'checkpoint', None) is None) != (getattr(args, 'identity', None) is None):
        raise ValueError('checkpoint and identity must be explicit together')
    if getattr(args, 'checkpoint', None) is not None:
        if not args.checkpoint:
            raise ValueError('empty explicit checkpoint')
        return pack_checkpoint(args)
    if not re.fullmatch('[0-9a-f]{40}', args.base_sha):
        raise ValueError('invalid base sha')
    if args.pipeline_outcome not in OUTCOMES or args.job_status not in OUTCOMES - {'not_started', 'skipped'}:
        raise ValueError('invalid observed status')
    if args.phase not in ('before', 'after') or not re.fullmatch('[0-9]+', args.run_id) or not re.fullmatch('[1-9][0-9]*', args.attempt):
        raise ValueError('invalid run metadata')
    if not 1 <= args.max_bytes <= MAX_BYTES:
        raise ValueError('invalid budget')
    source = Path(args.source).resolve(strict=True)
    out = Path(args.out)
    if out.resolve().is_relative_to(source):
        raise ValueError('output inside source')
    names = inventory(source)
    payload, fingerprints, files = {}, {}, []
    total = 0
    for name in names:
        data, stamp = read_regular(source, name)
        if SECRET.search(data):
            raise ValueError('potential credential in state; do not redact evidence')
        total += len(data)
        if total > args.max_bytes:
            raise ValueError('size budget exceeded')
        payload[name], fingerprints[name] = data, stamp
        files.append({'path': name, 'size': len(data), 'sha256': digest(data)})
    # This detects changes across both reads, not a transactional/global snapshot.
    if inventory(source) != names:
        raise ValueError('inventory changed')
    for name in names:
        data, stamp = read_regular(source, name)
        if stamp != fingerprints[name] or data != payload[name]:
            raise ValueError('state changed')
    out = fresh_directory(out)
    with tarfile.open(out/'state.tar', 'x', format=tarfile.GNU_FORMAT) as archive:
        for name, data in payload.items():
            member = tarfile.TarInfo(name)
            member.size, member.mode = len(data), 0o600
            archive.addfile(member, io.BytesIO(data))
    metadata = {'version': 1, 'base_sha': args.base_sha,
                'pipeline_outcome': args.pipeline_outcome, 'job_status_observed': args.job_status,
                'observed_at_utc': datetime.now(timezone.utc).isoformat(),
                'run_id': args.run_id, 'attempt': args.attempt, 'phase': args.phase,
                'consistency': 'best-effort-quiescent-not-atomic', 'merged': False,
                'absent_optional': sorted('data/' + n for n in ROOT_FILES if 'data/' + n not in payload),
                'files': files}
    (out/'metadata.json').write_bytes(encoded(metadata))
    receipt = {name: digest((out/name).read_bytes()) for name in ('state.tar', 'metadata.json')}
    receipt_data = encoded(receipt)
    (out/'receipt.json').write_bytes(receipt_data)  # completion marker, written last
    return {'receipt_sha256': digest(receipt_data), 'file_count': len(files)}


def verify(args):
    bundle = Path(args.bundle).resolve(strict=True)
    if not re.fullmatch('[0-9a-f]{64}', args.expected_sha256):
        raise ValueError('invalid expected hash')
    if {p.name for p in bundle.iterdir()} != {'receipt.json', 'metadata.json', 'state.tar'}:
        raise ValueError('unexpected bundle files')
    raw, _ = read_regular(bundle, 'receipt.json', 4096)
    if digest(raw) != args.expected_sha256:
        raise ValueError('receipt hash mismatch')
    receipt = json.loads(raw)
    if set(receipt) != {'state.tar', 'metadata.json'}:
        raise ValueError('receipt schema')
    blobs = {}
    for name, limit in (('state.tar', MAX_BYTES + MAX_FILES * 2048), ('metadata.json', 2 * 1024 * 1024)):
        blobs[name], _ = read_regular(bundle, name, limit)
        if digest(blobs[name]) != receipt[name]:
            raise ValueError('bundle hash mismatch')
    metadata = json.loads(blobs['metadata.json'])
    entries = metadata['files']
    if not isinstance(entries, list) or not 1 <= len(entries) <= MAX_FILES:
        raise ValueError('invalid file inventory')
    expected = {}
    for entry in entries:
        name = entry['path']
        if not selected(name) or name in expected or not isinstance(entry['size'], int) or not 0 <= entry['size'] <= MAX_FILE:
            raise ValueError('unsafe inventory')
        expected[name] = entry
    payload, total = {}, 0
    with tarfile.open(fileobj=io.BytesIO(blobs['state.tar']), mode='r:') as archive:
        for member in archive:
            if not member.isfile() or member.name not in expected or member.name in payload or member.pax_headers:
                raise ValueError('unsafe or duplicate member')
            if member.size != expected[member.name]['size']:
                raise ValueError('member size mismatch')
            total += member.size
            if total > MAX_BYTES:
                raise ValueError('archive exceeds budget')
            data = archive.extractfile(member).read()
            if digest(data) != expected[member.name]['sha256']:
                raise ValueError('member hash mismatch')
            payload[member.name] = data
    if set(payload) != set(expected):
        raise ValueError('missing member')
    if args.extract:
        out = fresh_directory(args.extract)
        for name, data in payload.items():
            path = out/name
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with path.open('xb') as target:
                os.chmod(path, 0o600)
                target.write(data)
    return {'verified': True, 'file_count': len(payload)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('pack')
    p.add_argument('--max-bytes', type=int, default=MAX_BYTES)
    p.add_argument('--checkpoint', help='checkpoint v3 explicite; enveloppe de récupération, jamais cache final')
    p.add_argument('--identity', help='identité explicite requise avec --checkpoint')
    for flag in ('source', 'out', 'base-sha', 'pipeline-outcome', 'job-status', 'phase', 'run-id', 'attempt'):
        p.add_argument('--' + flag, required=True)
    v = sub.add_parser('verify')
    v.add_argument('--bundle', required=True)
    v.add_argument('--expected-sha256', required=True)
    v.add_argument('--extract')
    args = parser.parse_args()
    try:
        result = pack(args) if args.command == 'pack' else verify(args)
    except (OSError, ValueError, KeyError, tarfile.TarError) as exc:
        # Never print file bytes or environment contents.
        parser.exit(1, f'sauvegarde refusée: {type(exc).__name__}\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
