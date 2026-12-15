"""Reproducible large-integer diagnostic. Randomize starts only."""
import argparse
import csv
import hashlib
import math
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

PATH = Path(__file__).with_name("large.csv")
SIZES = ((128,8192), (512,8192), (1024,4096), (2048,4096), (4096,2048),
         (8192,1024), (16384,512))
BLOCK = 12
MASK = (1 << BLOCK)-1


def draw(i, k, j):
    # Three disjoint bit fields. An identical pair is legal.
    width = i-1-k
    data = hashlib.shake_256(f"collatz-15-t36/{i}/{j}".encode("ascii"))
    bits = int.from_bytes(data.digest((k+2*width+7)//8), "little")
    c = 1 + (bits & ((1 << k)-1))
    a = (bits >> k) & ((1 << width)-1)
    b = (bits >> (k+width)) & ((1 << width)-1)
    return c+(a<<k), c+(b<<k)


def advance(x, steps, sign):
    odd = 0
    for _ in range(steps):
        if x & 1:
            x = 3*x+sign
            odd += 1
        x >>= 1
    return x, odd


@lru_cache(None)
def table(sign):
    def block(x):
        z, a = advance(x, BLOCK, sign)
        return 3**a, z, a
    return [block(x) for x in range(MASK+1)]


@lru_cache(None)
def cycle(sign):
    result = {}
    for root in ((1,) if sign == 1 else (1,5,17)):
        x = root
        while x not in result:
            result[x] = root
            x = advance(x,1,sign)[0]
        assert x == root
    return result


def observe(x, i, b, sign):
    lookup = table(sign)
    for _ in range(b//BLOCK):
        mult, low, _ = lookup[x & MASK]
        x = (x >> BLOCK)*mult + low
    x = advance(x, b % BLOCK, sign)[0]
    z = x
    h = 5*i-b
    count = 0
    # Retain the input of the last step for the positive clock test.
    for _ in range((h-1)//BLOCK):
        mult, low, a = lookup[x & MASK]
        x = (x >> BLOCK)*mult + low
        count += a
    x, a = advance(x, (h-1) % BLOCK, sign)
    count += a + (x & 1)
    w = advance(x,1,sign)[0]
    late = x > 2 if sign == 1 else w != 1
    # A cycle at 12i is a certificate. Otherwise retain an unknown label.
    x = w
    roots = cycle(sign)
    for _ in range((7*i)//BLOCK):
        if x in roots:
            break
        mult, low, _ = lookup[x & MASK]
        x = (x >> BLOCK)*mult + low
    x = advance(x,(7*i)%BLOCK,sign)[0]
    return count, late, roots.get(x,0), z, w


def scalar(x,i,b,sign):
    z,_ = advance(x,b,sign)
    w,n = advance(z,5*i-b,sign)
    p,_ = advance(x,5*i-1,sign)
    u,_ = advance(w,7*i,sign)
    return n, (p>2 if sign==1 else w!=1), cycle(sign).get(u,0), z, w


def pars(i):
    b = math.floor(2*i/(2-math.log2(3)))
    assert (3**b << (2*i)) >= 4**b and (3**(b+1) << (2*i)) < 4**(b+1)
    return 13*i//25+math.isqrt(i), b, 5*i-b


def audit():
    for sign in (1,-1):
        for j,(mult,low,n) in enumerate(table(sign)):
            for q in (1, 2**127+3):
                assert ((q*mult+low), n) == advance((q<<BLOCK)+j,BLOCK,sign)
        for L,_ in SIZES:
            for i in (L,89*L//100):
                k,b,h = pars(i)
                for r in (0,1):
                    v,w = draw(i,k,r)
                    assert 1 <= min(v,w) <= max(v,w) <= 2**(i-1)
                    assert (v-w)%(2**k)==0
                    for x in (v,w):
                        assert observe(x,i,b,sign)==scalar(x,i,b,sign)
    # The two smaller scales in project.csv have no gaps at i=1024.
    # This exact pair at the original scale is a counterexample to
    # deleting the asymptotic remainder from the transfer inequality.
    i = 1024
    k,b,h = pars(i)
    v,w = draw(i,k,247)
    assert (k,b,h)==(564,4934,186) and (v-w)%(1<<k)==0
    assert scalar(v,i,b,1)[:3]==(106,True,1)
    assert scalar(w,i,b,1)[:3]==(80,False,1)
    assert 106-80 >= (h+7)//8


FIELDS = ('L i sign k b h cut pairs sum_abs sum_sq split gap split_gap '
          'same_pairs other_pairs unknown_pairs same_gap other_gap unknown_gap '
          'gap_1_5 gap_1_17 gap_5_17 max_z_bits max_w_bits').split()


def simulate(task):
    L,i,n,sign = task
    k,b,h = pars(i)
    cut = (h+7)//8
    d = dict.fromkeys(FIELDS,0)
    d.update(L=L,i=i,sign=sign,k=k,b=b,h=h,cut=cut,pairs=n)
    for j in range(n):
        u,v = draw(i,k,j)
        a,s,r,z,w = observe(u,i,b,sign)
        aa,ss,rr,zz,ww = observe(v,i,b,sign)
        d['max_z_bits'] = max(d['max_z_bits'],z.bit_length(),zz.bit_length())
        d['max_w_bits'] = max(d['max_w_bits'],w.bit_length(),ww.bit_length())
        delta = abs(a-aa)
        d['sum_abs'] += delta
        d['sum_sq'] += delta*delta
        d['split'] += s != ss
        kind = 'unknown' if not r*rr else ('same' if r==rr else 'other')
        d[kind+'_pairs'] += 1
        if delta >= cut:
            d['gap'] += 1
            d['split_gap'] += s != ss
            d[kind+'_gap'] += 1
            if kind == 'other':
                d[f"gap_{min(r,rr)}_{max(r,rr)}"] += 1
    return d


def tasks():
    return [(L,i,n,sign) for L,n in SIZES for i in (L,89*L//100) for sign in (1,-1)]


def check(data):
    assert len(data) == len(tasks())
    for d,(L,i,n,sign) in zip(data,tasks()):
        k,b,h = pars(i)
        assert tuple(d[key] for key in FIELDS[:8]) == (L,i,sign,k,b,h,(h+7)//8,n)
        assert d['same_pairs']+d['other_pairs']+d['unknown_pairs']==n
        assert d['same_gap']+d['other_gap']+d['unknown_gap']==d['gap']
        assert d['gap_1_5']+d['gap_1_17']+d['gap_5_17']==d['other_gap']
        assert 0<=d['split_gap']<=min(d['gap'],d['split'])<=n
        assert d['gap']*d['cut']**2<=d['sum_sq']<=h*d['sum_abs']<=h*h*n
        assert d['sum_abs']**2 <= n*d['sum_sq']
        for kind in ('same','other','unknown'):
            assert 0<=d[kind+'_gap']<=d[kind+'_pairs']
        if sign==1:
            assert d['other_pairs']==0


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    arg = argparse.ArgumentParser()
    arg.add_argument('--write', action='store_true')
    arg.add_argument('--full', action='store_true')
    arg.add_argument('--workers', type=int, default=4)
    args = arg.parse_args()
    audit()
    if not args.write:
        with PATH.open(encoding='ascii',newline='') as f:
            stored = [{k:int(v) for k,v in r.items()} for r in csv.DictReader(f)]
        check(stored)
    if args.write or args.full:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            data = list(pool.map(simulate, tasks()))
        check(data)
        if args.write:
            with PATH.open('w', encoding='ascii',newline='') as f:
                out = csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n')
                out.writeheader()
                out.writerows(data)
        else:
            assert data == stored
    print('OK signed rows',len(tasks()),'signed pairs', sum(t[2] for t in tasks()),
          'scalar trajectories',8*2*len(SIZES)+2, 'recomputed',args.write or args.full)


if __name__ == '__main__':
    main()
