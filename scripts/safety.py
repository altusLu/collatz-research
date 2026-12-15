"""Offline publication gate. Read an explicit worktree list, index or commit.

This is a focused disclosure check, not a general purpose malware detector.
It never prints matched content. PDF inspection needs pypdf.
"""
import argparse
import base64
from collections import Counter
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from check import ROOT, paths, require

DOMAINS = set("""
arxiv.org cs.uwaterloo.ca doi.org docs.github.com github.com hexagonmath.org
kokunoyumeto.github.io leanprover-community.github.io link.springer.com math.mit.edu
mathcommunity.github.io mathworld.wolfram.com monks.scranton.edu opencollective.com
pcbarina.fit.vutbr.cz pub.math.leidenuniv.nl registry.npmjs.org rstation.ai
web.math.princeton.edu webspace.science.uu.nl www.anthropic.com www.math.ru.nl
www.math.univ-paris13.fr www.math.uwaterloo.ca www.preprints.org www.proofatlas.ai
www.stat.berkeley.edu www.w3.org zenodo.org
""".split())
TEX = set('lambda ell exists psi delta mathbb gcd mathcal nu quad tau sigma omega text'.split())
PATTERNS = {
    'account': r'[\w.%+-]{1,128}@[\w.-]{1,190}\.[a-z]{2,}\b',
    'device path': r'(?<!\w)/(?:home|users|root|volumes|mnt|private/var|var/folders|opt|workspace|appdata)/|file:/{2,}|%[u]serprofile%|\\(?:users|appdata|documents and settings)\\',
    'private reference': r'chatgpt\.com/(?:share|c)/|claude\.ai/(?:chat|share)/|gemini\.google\.com/|sandbox[:]/|plugin[:]//|[\\/]\.(?:ssh|aws|codex|gemini|gnupg)[\\/]',
    'unique identifier': r'\b[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\b',
    'private host': r'\blocalhost[:/]|(?<![\d.])(?:127\.0\.0|192\.168\.\d{1,3}|10\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2[0-9]|3[01])\.\d{1,3})\.\d{1,3}(?![\d.])',
    'credentials': r'-----BEGIN [^-\n]*PRIVATE KEY|(?:github_pat_|gh[psoru]_|sk-(?:proj-)?|xox[baprs]-)[a-z0-9_-]{18,}|AKIA[A-Z0-9]{16}|AIza[\w-]{35}|(?:api[_-]?key|authorization|access[_-]?token|client[_-]?secret|password|passwd|cookie)["\x27\s]*[:=]\s*["\x27]?[a-z0-9+./_-]{8,}',
    'signed URL': r'https?://[^/\s]+\x40|[?&](?:x-amz-signature|sig|access_token|token|secret|password|auth|key)=[^&\s]{4,}',
    'contact': r'(?:手机号|联系电话|身份证号|通讯地址|phone number|contact number)[：\s:=+0-9-]*\d{6}',
}
CHECKS = [(tag, re.compile(pattern, re.I)) for tag, pattern in PATTERNS.items()]
DRIVE = re.compile(r'(?<![\w/])([a-zA-Z]:[\\/]+)([a-zA-Z0-9.-]+)')
WEB = re.compile(r'https?://([a-z0-9][.a-z0-9-]*[a-z0-9])(?=[:/?#\s"<>])', re.I)
SENSITIVE = {x.casefold() for x in (os.environ.get('COMPUTERNAME'), os.environ.get('USERNAME'),
             Path.home().name, str(ROOT), str(Path.home())) if x and len(x) >= 5
             and x.lower() not in ('users', 'runner', 'admin', 'local', 'public', 'guest')}
PDF_DENY = set("""/AA /OpenAction /EmbeddedFiles /EmbeddedFile /JS /JavaScript /RichMedia /Metadata
/AcroForm /ID /XFA /Launch /Filespec /GoToR /SubmitForm /ImportData /Sound /Movie /3D
/AdditionalActions /Rendition /FileAttachment /GoToE /Collection /Encrypt /Prev""".split())


def git(*args, data=None):
    return subprocess.run(['git', '--no-replace-objects', *args], cwd=ROOT, input=data,
                          check=True, stdout=subprocess.PIPE).stdout


def tree(ref):
    staged = ref is None
    listing = git('ls-files', '--stage', '-z') if staged else git('ls-tree', '-rz', ref)
    by_name = {}
    for entry in listing.split(b'\0')[:-1]:
        info, raw = entry.split(b'\t', 1)
        mode, x, y = info.split()
        require(mode in (b'100644', b'100755') and (y == b'0' if staged else x == b'blob'),
                'Unsupported Git entry, symlink or unmerged path')
        oid = x if staged else y
        name = raw.decode('utf8')
        require(name not in by_name and (mode != b'100755' or name.endswith('.sh')), 'Unexpected file mode')
        by_name[name] = oid
    require(len({p.casefold() for p in by_name}) == len(by_name), 'Case collision')
    keys = sorted(set(by_name.values()))
    stream = io.BytesIO(git('cat-file', '--batch', data=b'\n'.join(keys)+b'\n'))
    blobs = {}
    for oid in keys:
        obj, kind, size = stream.readline().split()
        require(obj == oid and kind == b'blob', 'Missing Git blob')
        b = stream.read(int(size))
        require(len(b) == int(size) and stream.read(1) == b'\n', 'Truncated Git blob')
        blobs[oid] = b
    return {k:blobs[v] for k,v in by_name.items()}


def check_pdf(raw, label):
    from pypdf import PdfReader
    from pypdf.generic import IndirectObject
    doc = PdfReader(io.BytesIO(raw), strict=True)
    require(not (doc.is_encrypted or doc.metadata or doc.xmp_metadata or doc.attachments),
            'Metadata or attachment in '+label)
    seen, strings = set(), []
    def inspect(obj):
        if isinstance(obj, IndirectObject):
            if (obj.idnum, obj.generation) in seen:
                return
            seen.add((obj.idnum, obj.generation))
            inspect(obj.get_object())
        elif isinstance(obj, dict):
            require(not PDF_DENY.intersection(obj), 'Unexpected PDF feature in '+label)
            if '/URI' in obj:
                u = urlsplit(str(obj['/URI']))
                require(obj.get('/S') == '/URI' and u.scheme in ('https', 'http') and
                        u.hostname in DOMAINS and not (u.username or u.password or u.query or u.port),
                        'PDF link rejected in '+label)
            for value in obj.values():
                inspect(value)
        elif isinstance(obj, list):
            for v in obj:
                inspect(v)
        elif isinstance(obj, str):
            strings.append(str(obj))
    inspect(doc.trailer)
    for pg in doc.pages:
        require(not pg.images, 'New PDF image needs visual review: '+label)
        for annot in pg.get('/Annots', []):
            a = annot.get_object()
            require(a['/Subtype']=='/Link' and a['/A']['/S']=='/URI', 'Non-reference annotation in '+label)
        strings.append(pg.extract_text() or '')
    require(raw.count(b'%%EOF')==1, 'Multiple PDF revisions in '+label)
    return '\n'.join(strings), len(doc.pages)


def check_text(label, raw):
    unc = raw.replace(r'\\', '\\') if label.endswith(('.html', '.json')) else raw
    require(not re.search(r'(?<![\\\w])\\\\[a-zA-Z0-9_.-]{2,80}\\[\w.$-]+', unc),
            'Network share in '+label)
    data = html.unescape(unquote(raw)).replace(r'\\', '\\').replace(r'\/', '/')
    for tag, needle in CHECKS:
        require(not needle.search(data), tag+' in '+label)
    folded = data.casefold()
    require(not any(x in folded for x in SENSITIVE), 'Local identifier in '+label)
    for token in DRIVE.finditer(data):
        require(token[1][2:] == '\\' and token[2] in TEX, 'Unexpected drive path in '+label)
    hosts = {x.casefold() for x in WEB.findall(data)}
    require(hosts <= DOMAINS, 'Unreviewed domain in '+label)
    if label.endswith('.csv'):
        require(not re.search(r'(?m)(?:^|,)"?[ \t]*[=+@-](?!\d)(?:\w+\(|https?:|[a-z0-9]+\|)', data, re.I),
                'Review active cell in '+label)
    if label.endswith('.html') and not label.startswith('scripts/'):
        require('Content-Security-Policy' in raw and "default-src 'none'" in raw, 'Missing offline policy in '+label)
        programs = re.findall(r'<script>(.*?)</script>', raw, re.S)
        for body in programs:
            h = base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
            require("script-src 'sha256-"+h+"'" in raw, 'Wrong script digest in '+label)
        require(len(programs)<=1 and not re.search(r'<(?:iframe|embed|object|form)\b|<script[^>]*\bsrc=|(?:^|[\s<])on(?:error|load|click)\s*=|\b(?:fetch|XMLHttpRequest|WebSocket|sendBeacon)\s*\(', raw, re.I),
                'Review browser behavior in '+label)
    return hosts


def main():
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument('--staged', action='store_true')
    mode.add_argument('--commit', help='check a specific reachable Git tree, e.g. HEAD')
    args = p.parse_args()
    objects = None
    if args.staged:
        objects = tree(None)
    if args.commit:
        ref = git('rev-parse', '--verify', '--end-of-options', args.commit+'^{commit}').strip().decode('ascii')
        objects = tree(ref)
    def read(rel):
        if objects is not None:
            return objects[rel]
        f = ROOT/rel
        require(f.resolve().is_relative_to(ROOT) and not f.is_symlink(), 'Unexpected path')
        return f.read_bytes()
    names, expected = paths(read)
    if objects is not None:
        require(set(objects) == names, 'Git and release list differ by '+str(len(set(objects)^names))+' entries')
    unique, hosts, counts = {}, set(), Counter()
    overall = hashlib.sha256()
    for name in sorted(names):
        check_text('path', name)
        data = read(name)
        digest = hashlib.sha256(data).hexdigest()
        overall.update((digest+'  '+name+'\n').encode())
        if name in expected:
            require(digest == expected[name], 'Changed asset: '+name)
        require(len(data) < 50*1024*1024 and len(data) > 0, 'Unexpected file size: '+name)
        counts['bytes'] += len(data)
        if name.endswith('.pdf') and not data.startswith(b'%PDF-'):
            raise ValueError('Invalid PDF magic')
        if digest in unique:
            continue
        unique[digest] = name
        if name.endswith('.pdf'):
            text, pages = check_pdf(data, name)
            counts['pdf_pages'] += pages
        else:
            text = data.decode('utf-8-sig')
            require('\0' not in text, 'Binary outside PDF list: '+name)
        hosts |= check_text(name, text)
    print('Approved paths', len(names), 'unique payloads', len(unique), 'domains', len(hosts), dict(counts))
    print('File-set SHA-256', overall.hexdigest())


if __name__ == '__main__':
    main()
