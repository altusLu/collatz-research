"""Build or verify the self-contained historical catalogue and its snapshot hashes."""
import argparse
import base64
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT/'archive'


def protect(rel, value, write):
    f = ARCHIVE/rel
    if f.is_symlink() or not f.resolve().is_relative_to(ARCHIVE):
        raise ValueError(rel)
    if f.is_file() and f.read_bytes() == value:
        return
    if not write:
        raise ValueError('Outdated archive output '+rel)
    f.write_bytes(value)


def csp(page):
    scripts = re.findall(r'<script>(.*?)</script>', page, re.S)
    if len(scripts) != 1:
        raise ValueError('Expected one inline program')
    return base64.b64encode(sha256(scripts[0].encode()).digest()).decode('ascii')


def main(write):
    items = json.loads((ARCHIVE/'tracks.json').read_bytes())
    ids = {f'C{i:02d}' for i in range(1, 9)} | {f'T{i:02d}' for i in range(1, 574)}
    if {r['id'] for r in items} != ids or len(items) != len(ids):
        raise ValueError('Unexpected ledger')
    for r in items:
        p = unquote(r['path'].split('#')[0])
        f = ARCHIVE/p
        if (not re.fullmatch(r'[\w./-]+\.(?:md|pdf)', p) or not f.resolve().is_relative_to(ARCHIVE)
                or not f.is_file()):
            raise ValueError(p)
    template = Path(__file__).with_name('catalog.html').read_text('utf8')
    payload = json.dumps(items, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    page = template.replace('@@DATA@@', payload)
    protect('index.html', page.replace('@@HASH@@', csp(page)).encode(), write)
    # Archive membership is explicit. Refresh only the entries already listed.
    listed = (ARCHIVE/'files.sha256').read_text('utf8').splitlines()
    paths = [line.split('  ', 1)[1] for line in listed]
    if len(paths) != len(set(paths)) or not paths:
        raise ValueError('Duplicate or missing archive paths')
    rows = []
    for rel in sorted(paths):
        f = ARCHIVE/rel
        if ('..' in Path(rel).parts or ':' in rel or '\\' in rel or f.is_symlink()
                or not f.resolve().is_relative_to(ARCHIVE)):
            raise ValueError(rel)
        rows.append(sha256(f.read_bytes()).hexdigest()+'  '+rel+'\n')
    protect('files.sha256', ''.join(rows).encode(), write)
    print('Archive:', len(items), 'entries,', len(rows), 'file hashes')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write', action='store_true')
    main(p.parse_args().write)
