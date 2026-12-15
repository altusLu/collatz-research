"""Finite checks for (514)-(539). No evidence here is used as an asymptotic bound."""
import argparse
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import subprocess
from uuid import uuid4

from occupation import ROOT, SEEDS, step, orbit_cycle
from moments import data


def labels(N, d):
    """Independent path following. No reuse of the result of a smaller source."""
    out = {}
    D = abs(d)
    primary = orbit_cycle(1,d)
    if d == 1:
        assert primary == {1,2}
    else:
        other = orbit_cycle(SEEDS[d],d)
        assert not primary.intersection(other)
        assert (min(primary),min(other)) == {-1:(1,5),5:(1,19),7237:(125,119)}[d]
    for x in range(1,2**N+1):
        if gcd(x,D) != 1:
            continue
        y = x
        seen = set()
        while y not in seen:
            seen.add(y)
            y = step(y,d)
            assert len(seen) <= 100000 and y>0
        if d == 1:
            assert y in primary
            out[x] = 1 if 5 in seen else 2
        else:
            out[x] = 1 if y in primary else 2 if y in other else 3
    return out


def stats(xlabels,N,k):
    cells = []
    for c in range(1,1+2**k):
        col = Counter(xlabels.get(x) for x in range(c,2**N+1,2**k))
        cells.append((col[1]+col[2]+col[3],col[1],col[2]))
    entries = [(m,a,b,m*m,m*a,m*b,a*a,a*b,b*b) for m,a,b in cells]
    first = [sum(col) for col in zip(*entries)]
    return first+[min(c[0] for c in cells),max(c[0] for c in cells),*cells[0]]


def tables():
    rows = [list(map(int,row.values())) for row in data("prefix.csv")]
    assert [(r[0],r[1]) for r in rows] == [(d,n) for d in SEEDS for n in range(1,30)]
    ref = {d:labels(12,d) for d in SEEDS}
    count = 0
    for d,N,k,total,a,b,P,A,B,aa,ab,bb,lo,hi,alt,x,y in rows:
        D, i = abs(d), N+1
        assert k == min(N,13*i//25+isqrt(i))
        assert total == 2**N-(2**N//D if D>1 else 0)
        assert lo == total//2**k and hi == (total+2**k-1)//2**k
        assert P == lo**2*2**k+(total-lo*2**k)*(2*lo+1)
        assert lo<=alt<=hi and x+y<=alt and x<=a and y<=b and a+b<=total
        assert lo*a<=A<=hi*a and lo*b<=B<=hi*b
        assert 0<=aa and 0<=ab and 0<=bb and aa+ab<=A and bb+ab<=B and A+B<=P
        v1,v2,cov = P*aa-A*A, P*bb-B*B, P*ab-A*B
        assert v1>=0 and v2>=0 and cov**2<=v1*v2
        if a+b == total:
            assert aa+ab==A and bb+ab==B and cov==-v1 and v1==v2
        if d==1:
            assert a+b == total
        if N<=12:
            assert [total,a,b,P,A,B,aa,ab,bb,lo,hi,alt,x,y] == stats(ref[d],N,k)
            count += 1
        if N==29:
            print(f"d={d:5d} k={k} directed={ab/P:.9f} gap={cov/P**2:.9f} variance={v1/P**2:.9f}")
    print(len(rows), "prefix rows,",count,"independently classified and paired.")


def arithmetic():
    cases = 0
    # Verify reduction by residue and the exact grids in the short-denominator case.
    for d in SEEDS:
        D = abs(d)
        for s in range(7):
            P = 3**s
            for z in {0,D//2,D-1}:
                mesh = []
                for u in range(1,P+1):
                    j = (z-u)*pow(P,-1,D)%D
                    h = u+P*j
                    assert h%D == z and 1 <= h <= D*P
                    mesh.append(h%(D*P))
                    for v in (1,2,5):
                        real = P*(D*P*v+h)
                        raw = z+D*((real-P*z)//(D*P))
                        assert raw==u+P*(j+D*v)
                    cases += 1
                assert sorted(mesh) == list(range(z,D*P,D))
            for M in range(3,9):
                for e in range(M):
                    l = M-e
                    for w in (0,1,11):
                        col = Counter(((P*t+w)//2**e)%2**l for t in range(2**M))
                        assert len(col)==2**l and set(col.values())=={2**e}
                        cases += 1
    print(cases, "residue columns and short-denominator grids.")


def choices():
    count = equal = 0
    for d in SEEDS:
        D = abs(d)
        for z in {0,D//2,D-1}:
            for l in range(1,8):
                for word in range(2**l):
                    q=138
                    init = z+D*(q*2**l+word-int(z>0))
                    x = init
                    a = 0
                    for _ in range(l):
                        a += x & 1
                        x = step(x,d)
                    assert x%D == z*3**a*pow(2,-l,D)%D
                    for i in {0,l,a}:
                        new_z=z*3**i*pow(2,-l,D)%D
                        y=new_z+D*(q*3**i+(D*word*3**i-new_z*2**l)//(D*2**l))
                        u,v,A,I=x,y,a,i
                        for j in range(13):
                            assert u%D==z*3**A*pow(2,-l-j,D)%D
                            assert v%D==z*3**I*pow(2,-l-j,D)%D
                            if A==I:
                                assert (u-v)%D==0
                                equal += 1
                            A+=u&1
                            I+=v&1
                            u,v=step(u,d),step(v,d)
                        count+=1
    print(count, "integer candidate runs,",equal,"matching exponents.")


def polynomial():
    def prod_poly(p, q):
        c=[0]*(len(p)+len(q)-1)
        for i,a in enumerate(p):
            for j,b in enumerate(q):
                c[i+j]+=a*b
        return c
    f = [1]
    for poly,count in [([-2,1],36),([-3,1],46),([-4,1],29),([-12,5],7),
                       ([144,-102,17],2),([144,-108,19],4)]:
        for _ in range(count):
            f=prod_poly(f,poly)
    assert len(f)==131
    for s in (1,2):
        g=[-3,1]
        for _ in range(2*s):
            g=prod_poly(g,f)
        N=130*s
        assert 2*N*(-g[N])<=(N+2)*g[N-1] and g[N]<0<g[N-1]
        h=prod_poly(g,[1,1])
        assert h[N]>0 and all(h[N-j]%(12**j)==0 for j in range(1,N+1))
    print("Both signs of the integral coefficient, degrees 262 and 522.")


def replay(exe):
    sub = ROOT.parents[1]/"tmp"
    sub.mkdir(exist_ok=True)
    path = sub/(uuid4().hex+".csv")
    try:
        subprocess.run([str(exe.resolve()), "29", str(path)], check=True)
        assert path.read_bytes().splitlines()==(ROOT/"prefix.csv").read_bytes().splitlines()
    finally:
        path.unlink(missing_ok=True)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--replay",type=Path)
    args=parser.parse_args()
    arithmetic()
    choices()
    polynomial()
    tables()
    if args.replay:
        replay(args.replay)


if __name__=="__main__":
    main()
