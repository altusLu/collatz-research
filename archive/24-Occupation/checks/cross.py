"""Exact gate partition and cross moments, plus reproducible finite trajectories."""
from collections import Counter
from fractions import Fraction as F
from hashlib import shake_256
from itertools import product
from math import lcm
from pathlib import Path
import argparse
import csv

from occupation import orbit_cycle, step, walk

HERE = Path(__file__).resolve().parent
SCALE = 1 << 40
OFFSETS = (1, -1, 5, 7237)
FIELDS = ("d", "n", "R", "m", "active_left", "active_right", "terms_left",
          "last_main", "sum_left", "sum_right", "cross_scaled", "denominator")


def root_up(x, b):
    lo, hi = 0, 1 << ((x.bit_length()+b-1)//b)
    while lo+1 < hi:
        t = (lo+hi)//2
        if t**b >= x:
            hi = t
        else:
            lo = t
    assert (hi-1)**b < x <= hi**b
    return hi


def base(x, R):
    assert R < 2*x <= 3*R
    p = R*(2*x-R if x <= R else 3*R-2*x)
    q = 4*x*x
    assert 0 <= p <= q
    return p, q


def partition():
    # Every source reaching the lower interval for the first time at i
    # is in [1, 2^i Y]. Check the disjoint decomposition over all delays.
    tested = 0
    for Y in (1, 2, 5, 9, 12, 31):
        n = 9
        by_gate = Counter()
        actual = Counter()
        for x in range(1, (Y << n)+1):
            w = walk(x, 1, n)
            i = next((j for j, y in enumerate(w) if y <= Y), None)
            if i is not None and 2*w[i]>Y:
                by_gate[i,w[i]] += F(1,x)
                actual[w[n]] += F(1,x)
        from_gate = Counter()
        for y in range(Y//2+1,Y+1):
            for i in range(n+1):
                mass = by_gate[i,y]
                assert mass >= F(1,y<<i)
                if not y%3:
                    assert mass == F(1,y<<i)
                from_gate[walk(y,1,n-i)[-1]] += mass
                tested += 1
        assert from_gate == actual
    return tested


def frequencies(x, d, n, omit):
    vals = []
    seen = {}
    while x not in omit and len(vals)<n and x not in seen:
        seen[x] = len(vals)
        vals.append(x)
        x = step(x,d)
    if x in omit or len(vals)==n:
        for z in vals:
            yield z, 1
        return
    t = seen[x]
    cycles, rest = divmod(n-t,len(vals)-t)
    for pos,z in enumerate(vals):
        yield z, 1 if pos<t else cycles+int(pos<t+rest)


def small():
    count = 0
    for d in OFFSETS:
        omit = orbit_cycle(1,d)
        for R,n in ((3,9),(4,31),(5,111)):
            interval = range(R//2+1,R//2+R+1)
            scale = lcm(*(base(x,R)[1] for x in interval))
            vecs, table = [], Counter()
            for x in interval:
                p,q = base(x,R)
                b = p*(scale//q) if d<=1 or x%d else 0
                v = dict(frequencies(x,d,n,omit))
                assert v == Counter(y for y in walk(x,d,n-1) if y not in omit)
                row = {y:b*t for y,t in v.items()}
                vecs.append(row)
                table.update(row)
            # Cross-check the actual shortcut frame and the two sample moments.
            H = [[sum(m*w.get(y,0) for y,m in v.items()) for w in vecs] for v in vecs]
            Z = F(sum(t*t for t in table.values()), R**2)
            assert Z == F(sum(map(sum,H)),R**2)
            EH2 = F(sum(x*x for row in H for x in row),R**2)
            ED2 = F(sum(sum(row)**2 for row in H),R**3)
            for m in (1,2):
                total = sq = 0
                for seq in product(range(R),repeat=2*m):
                    h = sum(H[i][j] for i in seq[:m] for j in seq[m:])
                    total += h
                    sq += h*h
                    count += 1
                assert F(total,m*m*R**(2*m)) == Z
                assert F(sq,m**4*R**(2*m))-Z**2 == (
                    EH2-Z**2+2*(m-1)*(ED2-Z**2))/m**2
                assert F(sum(H[i][i] for i in range(R)),R)>=Z
    # Compare compressed and literal traversal through the nonprincipal rings.
    for d,start in [(-1,5),(5,19),(7237,119)]:
        o = orbit_cycle(1,d)
        for n in (1,22,804,1617,5070):
            assert dict(frequencies(start,d,n,o)) == Counter(walk(start,d,n-1))
    return count


def panel(R, n, m, side):
    # Fixed reproducible inputs for the table. No assertion of independence.
    bits = (R-1).bit_length()
    used = (bits+7)//8
    seq = []
    for j in range(20*m):
        digest = shake_256(f'XXIV.cross.v1.{n}.{side}.{j}'.encode("ascii")).digest(used)
        u = int.from_bytes(digest,"little") & ((1<<bits)-1)
        if u<R:
            seq.append(R//2+1+u)
            if len(seq)==m:
                return seq
    raise AssertionError("rejection cap exceeded")


def trial(d,n):
    R = root_up(n**417,50)
    m = root_up(n**10,21)*(n-1).bit_length()
    omit = orbit_cycle(1,d)
    table = Counter()
    score = last = 0
    active, weights = [], []
    for side in (0,1):
        a = s = 0
        for x in panel(R,n,m,side):
            if d>1 and not x%d:
                continue
            p,q = base(x,R)
            b = SCALE*p//q
            s += b
            length = 0
            for z,count in frequencies(x,d,n,omit):
                if side == 0:
                    table[z] += b*count
                else:
                    score += table.get(z,0)*b*count
                length += count
            assert 0<=length<=n
            a += length == n
            if length<n:
                last = max(last,length)
        active.append(a)
        weights.append(s)
    den = n*m*m*SCALE**2
    assert 0<=score<=n*den
    return (d,n,R,m,*active,len(table),last,*weights,score,den)


def validate(r):
    d,n,R,m,left,right,terms,last,a,b,num,den = r
    assert (R-1)**50<n**417<=R**50
    assert m == root_up(n**10,21)*(n-1).bit_length()
    assert 0<=min(left,right)<=max(left,right)<=m
    assert 0<=terms<=m*n and 0<=last<n
    assert 0<=min(a,b)<=max(a,b)<=m*SCALE
    assert 0<=num<=n*n*a*b and den==n*m*m*SCALE**2
    if d==1 and n>=2048:
        assert left == right == 0


def main():
    if not __debug__:
        raise RuntimeError("Do not use -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",type=Path)
    parser.add_argument("--full",action="store_true")
    opts = parser.parse_args()
    assert 834*(114200+5706)>100*1000000 and 5706*10<57100
    assert 3*584*571>100*10000
    print(partition(),"gate cells and",small(),"sample pairs checked.",flush=True)
    keys = [(d,1<<k) for k in range(6,15) for d in OFFSETS]
    if opts.write:
        with opts.write.open("x",encoding="ascii",newline="") as f:
            w = csv.writer(f,lineterminator="\n")
            w.writerow(FIELDS)
            for d,n in keys:
                row = trial(d,n)
                validate(row)
                w.writerow(row)
                print(d,n,row[3:8],row[-2]/row[-1],flush=True)
        return
    with (HERE/"cross.csv").open("r",encoding="ascii",newline="") as f:
        rows = list(csv.reader(f))
    assert tuple(rows[0])==FIELDS and len(rows)==len(keys)+1
    for (d,n),line in zip(keys, rows[1:]):
        r = tuple(map(int,line))
        assert len(r)==len(FIELDS) and r[:2]==(d,n)
        validate(r)
        if opts.full or n<=256:
            assert r == trial(d,n)
    print("Cross samples replayed through",16384 if opts.full else 256)


if __name__=="__main__":
    main()
