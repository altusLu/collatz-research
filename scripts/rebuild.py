"""Refresh the self-contained readers and file inventories from listed sources.

Only use reviewed inputs. The default checks for reproducibility and does not
write files. --write updates index.html and library/files.json in each project.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
RENDERER = ROOT/'scripts/reader/render.cjs'
INDEX = 'library/files.json'


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode('utf8')


def row(name, b):
    return dict(path=name, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def render(root, write):
    meta = json.loads((root/INDEX).read_bytes())
    if meta['name'] != root.name:
        raise ValueError(root.name)
    assets = {}
    for rec in meta.pop('files'):
        name = rec['path']
        if name == 'index.html':
            continue
        p = root/name
        if (name in assets or name == INDEX or '..' in PurePosixPath(name).parts or
                ':' in name or '\\' in name or name.startswith('/') or p.is_symlink()
                or not p.resolve().is_relative_to(root)):
            raise ValueError(name)
        assets[name] = p.read_bytes()
    meta.pop('reader', None)
    docs = {k: v.decode('utf-8-sig') for k, v in assets.items() if k.endswith('.md')}
    archive = {}
    if 'decisions.csv' in assets:
        reader = csv.DictReader(io.StringIO(assets['decisions.csv'].decode('utf-8-sig')))
        archive = {r['id']: r for r in reader if r['tier'] == '仅存索引'}
    raw = encode(dict(meta=dict(meta, archive=archive), docs=docs))
    binary = subprocess.run(['node', str(RENDERER)], input=raw, stdout=subprocess.PIPE, check=True).stdout
    html = binary.decode('utf8')
    payload = json.loads(html.split('<script id="data" type="application/json">', 1)[1].split('</script>', 1)[0])
    if len(payload['pages']) != len(docs):
        raise ValueError('Missing pages')
    for page in payload['pages']:
        for href in re.findall(r'href="([^"]+)"', page['html']):
            if href.startswith(('http://', 'https://', '#')):
                continue
            rel = unquote(href.split('#')[0])
            if rel not in assets and rel != INDEX:
                raise ValueError((page['file'], rel))
    meta['reader'] = {k: payload[k] for k in ('formulas', 'blocks', 'tags')}
    meta['reader']['pages'] = len(docs)
    assets['index.html'] = binary
    meta['files'] = [row(k, v) for k, v in sorted(assets.items())]
    for name, data in [('index.html', binary), (INDEX, encode(meta))]:
        p = root/name
        if p.is_symlink() or not p.resolve().is_relative_to(root):
            raise ValueError(name)
        if p.is_file() and p.read_bytes() == data:
            continue
        if not write:
            raise ValueError('Stale file: '+str(p.relative_to(ROOT)))
        p.write_bytes(data)
    print(root.name, meta['reader'], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    for manifest in sorted((ROOT/'projects').glob('*/library/files.json')):
        render(manifest.parents[1], args.write)
