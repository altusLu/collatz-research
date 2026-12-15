"""Package only the portable files explicitly named by each verified library."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import zipfile

from check import ROOT, STUDIES, require


def bundle(name, dest):
    base = ROOT/'projects'/name
    subprocess.run([sys.executable, '-B', '-X', 'utf8', 'verify.py', '--integrity'], cwd=base, check=True)
    idx = 'library/files.json'
    data = (base/idx).read_bytes()
    expected = {rec['path']:rec['sha256'] for rec in json.loads(data)['files']}
    expected[idx] = hashlib.sha256(data).hexdigest()
    with zipfile.ZipFile(dest, mode='x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for key, digest in sorted(expected.items()):
            f = base/key
            require(not f.is_symlink() and f.resolve().is_relative_to(base), key)
            raw = f.read_bytes()
            require(hashlib.sha256(raw).hexdigest() == digest, key)
            zi = zipfile.ZipInfo(name+'/'+key, (2026,12,15,0,0,0))
            zi.create_system = 3
            zi.external_attr = 0o100644 << 16
            z.writestr(zi, raw, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(dest) as z:
        require(set(z.namelist()) == {name+'/'+k for k in expected}, name)
        for key, digest in expected.items():
            require(hashlib.sha256(z.read(name+'/'+key)).hexdigest() == digest, key)
    return hashlib.sha256(dest.read_bytes()).hexdigest()


if __name__ == '__main__':
    out = ROOT/'local/downloads'
    require(out.resolve().is_relative_to(ROOT), 'Unsafe destination')
    out.mkdir(parents=True, exist_ok=True)
    require(not any((out/f).exists() for f in ['SHA256SUMS.txt']+[n+'.zip' for n in STUDIES]),
            'Existing bundles found. Preserve or move them before rebuilding.')
    hashes = []
    for name in STUDIES:
        target = out/(name+'.zip')
        hashes.append(bundle(name, target)+'  '+target.name+'\n')
    with (out/'SHA256SUMS.txt').open('xb') as fp:
        fp.write(''.join(hashes).encode('ascii'))
    print('Verified nine separate ZIP files in local/downloads.')
