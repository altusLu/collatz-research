"""Check all nine portable projects, provenance tables, archive and internal links."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote

import catalog

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ('collatz-main', 'a-inverse-moments', 'b-primitive-sieve', 'c-ternary-carry',
           'd-first-entry', 'e-occupation-energy', 'f-prefix-labels', 'g-offset-7237',
           'h-real-correction')
ROOT_FILES = {'.gitattributes', '.gitignore', 'index.html', 'README.md', 'SECURITY.md'}
SUPPORT = {'scripts/'+x for x in (
    'README.md', 'check.py', 'catalog.py', 'catalog.html', 'rebuild.py',
    'safety.py', 'bundle.py', 'reader/package.json', 'reader/package-lock.json',
    'reader/reader.html', 'reader/reader.css', 'reader/reader.js', 'reader/render.cjs')}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def paths(read):
    """Membership is from manifests and a short list of entry points."""
    allowed = ROOT_FILES | SUPPORT | {'archive/files.sha256'}
    hashes = {}
    for line in read('archive/files.sha256').decode('ascii').splitlines():
        digest, name = line.split('  ', 1)
        hashes['archive/'+name] = digest
    for study in STUDIES:
        prefix = 'projects/'+study+'/'
        index = prefix+'library/files.json'
        allowed.add(index)
        meta = json.loads(read(index))
        require(meta['name'] == study, 'Wrong project identity')
        for entry in meta['files']:
            hashes[prefix+entry['path']] = entry['sha256']
    for name in allowed | set(hashes):
        require(PurePosixPath(name).as_posix() == name and not name.startswith('/')
                and not set(name.split('/')) & {'', '..', '.git', 'tmp', 'local', 'node_modules'}
                and not re.search(r'[:\\\x00-\x1f]', name), 'Invalid project path')
    return allowed | set(hashes), hashes


def check_links(allowed):
    n = 0
    for name in sorted(allowed):
        if name.startswith('scripts/') and name.endswith('html'):
            continue
        if name.endswith('.md'):
            refs = re.findall(r'\[[^\]\n]*\]\(([^)\s]+)\)', (ROOT/name).read_text('utf-8-sig'))
        elif name.endswith('.html'):
            raw = (ROOT/name).read_text('utf8')
            markup = re.sub(r'<script\b[^>]*>.*?</script>', '', raw, flags=re.I | re.S)
            refs = re.findall(r'\bhref="([^"]+)"', markup)
            if name.startswith('projects/'):
                payload = json.loads(raw.split('<script id="data" type="application/json">')[1].split('</script>')[0])
                for page in payload['pages']:
                    refs.extend(re.findall(r'\bhref="([^"]+)"', page['html']))
        else:
            continue
        for dst in refs:
            if dst.startswith(('https://', 'http://', '#')):
                continue
            goal = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(dst.split('#')[0])))
            require(goal in allowed, f'Broken reference in {name} to {goal}')
            n += 1
    print('Local references checked:', n, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--integrity', action='store_true', help='skip the mathematical test programs')
    parser.add_argument('--lean', help='Lean 4.19.0 executable for the four applicable projects')
    args = parser.parse_args()
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit('Use Python 3.10+ without -O')
    if args.lean and args.integrity:
        parser.error('Remove --integrity to run Lean')
    catalog.main(False)
    allowed, _ = paths(lambda name: (ROOT/name).read_bytes())
    for name in sorted(allowed):
        f = ROOT/name
        require(f.is_file() and not f.is_symlink() and f.resolve().is_relative_to(ROOT), 'Missing or unsafe: '+name)
    check_links(allowed)
    ledger = {r['id']:r for r in json.loads((ROOT/'archive/tracks.json').read_bytes())}
    with (ROOT/'projects/collatz-main/decisions.csv').open(encoding='utf-8-sig',newline='') as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == len(ledger), 'Incomplete decisions')
    for row in rows:
        r = ledger[row['id']]
        require(all(row[k] == r[k] for k in ('status', 'path', 'claim', 'needs', 'limit')), row['id'])
    print('Main-project decisions:', dict(Counter(r['tier'] for r in rows)), flush=True)
    for name in STUDIES:
        folder = ROOT/'projects'/name
        data = json.loads((folder/'library/files.json').read_bytes())
        require(all(i['id'] in ledger for i in data['tracks']), name)
        cmd = [sys.executable, '-B', '-E', '-s', '-X', 'utf8', 'verify.py']
        if args.integrity:
            cmd.append('--integrity')
        if args.lean and data['lean']:
            cmd.extend(['--lean', str(Path(shutil.which(args.lean) or args.lean).resolve())])
        subprocess.run(cmd, check=True, cwd=folder)
    print('All nine projects verified. Historical statuses are not proof certificates.')


if __name__ == '__main__':
    main()
