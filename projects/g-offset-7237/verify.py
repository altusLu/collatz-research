"""Portable verification. Python 3.10+ without -O. No repository or network required."""
import argparse
import csv
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
INDEX = 'library/files.json'


def check(ok, why):
    if not ok:
        raise ValueError(why)


def inside(rel):
    p = PurePosixPath(rel)
    check(not p.is_absolute() and '..' not in p.parts and '\\' not in rel and ':' not in rel, rel)
    dest = (HERE / p).resolve()
    check(dest.is_relative_to(HERE) and dest.is_file(), rel)
    return dest


def integrity(data):
    check(data['format'] == 'collatz-edition-1', 'Unexpected manifest')
    files = {r['path']:r for r in data['files']}
    check(len(files) == len(data['files']), 'Duplicate path')
    for name, record in files.items():
        path = inside(name)
        raw = path.read_bytes()
        check(len(raw) == record['bytes'] and sha256(raw).hexdigest() == record['sha256'], 'Changed: '+name)
        if name.endswith('.md'):
            for ref in re.findall(r'\[[^\]\n]*\]\(([^)\s]+)\)',raw.decode('utf-8-sig')):
                if ref.startswith(('https://','http://','mailto:','#')):
                    continue
                dst = (path.parent / unquote(ref.split('#')[0])).resolve()
                check(dst.is_relative_to(HERE) and dst.is_file(), f'{name} -> {ref}')
                rel = dst.relative_to(HERE).as_posix()
                check(rel == INDEX or rel in files, f'Untracked reference: {ref}')
    with inside('library/sources.csv').open(encoding='utf-8-sig',newline='') as fp:
        sources = list(csv.DictReader(fp))
    check(len(sources) == len(set(r['local'] for r in sources)), 'Duplicate source mapping')
    for r in sources:
        check(r['local'] in files, r['local'])
        check(files[r['local']]['sha256'] == r['local_sha256'], r['local'])
        if r['mode'] == 'original':
            check(r['original_sha256'] == r['local_sha256'], r['original'])
    tracks = {r['id']:r for r in data['tracks']}
    check(len(tracks) == len(data['tracks']), 'Duplicate entry')
    check(data['primary'] and all(i in tracks and tracks[i]['tier']=='main' for i in data['primary']), 'Missing primary')
    for item in tracks.values():
        check(item['local'].split('#')[0] in files, item['id'])
    if data['key'] == 'Lite':
        with inside('decisions.csv').open(encoding='utf-8-sig',newline='') as fp:
            decisions = list(csv.DictReader(fp))
        unique = {r['id'] for r in decisions}
        check(unique == {f'C{i:02d}' for i in range(1,9)} | {f'T{i:02d}' for i in range(1,574)} and len(decisions)==581, 'Ledger gap')
        low = [r for r in decisions if r['role'] in {'直接改写','换观测量','简化测量'}]
        check(len(low)==99 and not any(r['tier']=='主线' for r in low), 'Redundant criterion on main route')
        check({r['id'] for r in decisions if r['tier']=='主线'} == set(data['primary']), 'Main route mismatch')
        check({r['id'] for r in decisions if r['status']=='待证'} == {'T07','T11','T17','T18','T36'}, 'Open status changed')
        check(tracks['T95']['local'].endswith('/limits.md'), 'Equation (221)')
        check('T563' not in tracks and '## T563' not in inside(tracks['T559']['local']).read_text(encoding='utf8'), 'Overincluded section')
        print('Collatz main: 581 rows accounted for;',dict(Counter(r['tier'] for r in decisions)))
    print(f"{data['key']}: {len(files)} SHA-256 checks, {len(sources)} provenance rows, {len(tracks)} indexed items.")


def run(rel, options=()):
    script = inside(rel)
    check(script.suffix == '.py', rel)
    print('Checking',rel,flush=True)
    # Every package is checked from its own assets directory. -E ignores
    # PYTHONPATH; -s excludes the user site; -B keeps the snapshot clean.
    cmd = [sys.executable,'-E','-s','-B','-X','utf8',str(script),*options]
    proc = subprocess.run(cmd,cwd=HERE/'assets',capture_output=True,text=True,encoding='utf-8',errors='replace')
    if proc.returncode:
        print(proc.stdout,proc.stderr)
        proc.check_returncode()
    if proc.stdout:
        lines = proc.stdout.strip().splitlines()
        print('\n'.join(lines if script.name in ('topic.py','extra.py') else lines[-1:])[:2400])


def main():
    if not __debug__ or sys.version_info < (3,10):
        raise SystemExit('Use Python 3.10 or newer without -O.')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--integrity',action='store_true',help='file inventory and provenance only')
    p.add_argument('--lean',metavar='EXE',help='also check Tree.lean with Lean 4.19.0 if this edition includes it')
    args = p.parse_args()
    data = json.loads(inside(INDEX).read_text(encoding='utf8'))
    integrity(data)
    if args.integrity:
        if args.lean:
            p.error('--integrity and --lean are mutually exclusive')
        return
    exe = None
    if args.lean:
        if not data['lean']:
            p.error('This edition has no Lean source')
        candidate = shutil.which(args.lean) or args.lean
        exe = str(Path(candidate).resolve())
    for rel in data['tests']:
        run(rel, ['--lean',exe] if exe and rel.endswith('/topic.py') else [])
    print('Finite checks passed. No exhaustive C++ sweep. Analytic proofs require separate review.')


if __name__ == '__main__':
    main()
