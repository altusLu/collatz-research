"""Reconstruct odd counts from first hits. Check dyadic totals and independent tables."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, comb
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess

from equal import ntime, step
from finite import decimal, result, sqrt_up
from negative import clock

HERE=Path(__file__).resolve().parent
FILE=HERE/"histogram.csv"
TOP=42


def records(path):
    with path.open(encoding="ascii",newline="") as inp:
        for row in csv.DictReader(inp):
            yield {k:int(v) for k,v in row.items()}


def direct(x):
    h=a=0
    while x!=1:
        a+=x%2
        x=step(x)
        h+=1
        assert h<=2331
    return h,a


def inspect(path,bits):
    # For fixed (shell,h), the necessary interval in powers of 3 has ratio <3.
    # Compute it without evaluating any orbit, then check both extreme witnesses.
    data={}
    p3=[3**a for a in range(2333)]
    from bisect import bisect_right
    for r in records(path):
        l,h,c,x,y=(r[k] for k in ("shell","h","count","least","greatest"))
        assert 1<=l<=bits and 0<=h<=min(2331,l*l+45)
        assert 2**(l-1)<=x<=y<2**l and 1<=c<=y-x+1
        assert (x==y)==(c==1)
        assert (l,h) not in data
        a=bisect_right(p3,2**h//2**(l-1))-1
        assert 0<=a<=h and 81*2**h<121*x*p3[a] and y*p3[a]<=2**h
        if a:
            assert 121*(2**l-1)*p3[a-1]<=81*2**h
        assert c<=comb(h,a) and direct(x)==direct(y)==(h,a)
        data[l,h]=(c,x,y,a)
    assert list(data)==sorted(data)
    # Every point of shell l supplies an even point in shell l+1.
    # This checks the full histogram, including h=0 and the two extremal witnesses.
    for (l,h),(n,x,y,a) in data.items():
        if l==bits:
            continue
        m,u,v,b=data[l+1,h+1]
        assert b==a and m>=n and u<=2*x and v>=2*y
        if m==n:
            assert (u,v)==(2*x,2*y)
        else:
            assert u==2*x or u%2
            assert v==2*y or v%2
    # Per-shell reconstruction and comparison with plain iteration.
    small=min(bits,18)
    true={}
    for x in range(1,2**small):
        h,a=direct(x)
        key=x.bit_length(),h
        n,y,_,k=true.get(key,(0,x,x,a))
        assert a==k
        true[key]=(n+1,y,x,a)
    assert true=={k:r for k,r in data.items() if k[0]<=small}
    return data


def analyze(path,bits,report=False,pilot=False,write=False):
    assert 1<=bits<=TOP
    data=inspect(path,bits)
    rows=[]
    eq={r["bits"]:r for r in records(HERE/"equal.csv")}
    neg={k:Counter() for k in range(1,bits+1)}
    for r in records(HERE/"negative.csv"):
        if r["bits"]<=bits:
            neg[r["bits"]][r["h"],r["odd"]]=r["count"]
    levels=Counter()
    for r in records(HERE/"levels.csv"):
        levels[r["n"]]+=r["count"]
    center={}
    if not pilot or (HERE/"center.csv").exists():
        center={r["m"]:r for r in records(HERE/"center.csv")}
    base=Counter()
    lo={}
    for l in range(1,bits+1):
        R=2**l
        for (j,h),(cnt,first,_,a) in data.items():
            if j!=l:
                continue
            base[h,a]+=cnt
            lo.setdefault(h,first)
        assert sum(base.values())==R-1
        # Add just the last endpoint, visited at h=l with no odd inputs.
        allx=base.copy()
        allx[l,0]+=1
        by_h=Counter()
        for (h,a),cnt in allx.items():
            by_h[h]+=cnt
        assert sum(by_h.values())==R
        assert all(by_h[h]==levels[h] for h in range(l+1))
        highest=max(by_h)
        sum_h=sum(h*t for h,t in by_h.items())
        if l==24:
            assert (highest,lo.get(highest,R),sum_h)==(441,15733191,1800259677)
        if l==26:
            assert highest==592
        N,r,q=clock(l)
        assert N==ntime(l)
        if l in eq:
            row=eq[l]
            assert row["n"]==N
            assert row["x1"]==sum(by_h[h] for h in range(N,-1,-2))
            assert row["x2"]==sum(by_h[h] for h in range(N+1,-1,-2))
            assert row["x4"]==by_h[N+2] and row["x8"]==by_h[N+3]
            assert by_h[N+4]>=row["x5"]
        observed=Counter({(h,a):v for (h,a),v in allx.items() if h<=N and h-2*a>=q})
        assert observed==neg[l],(l,observed,neg[l])
        n=isqrt(R)
        k=5*l
        tail=R-by_h[0]-by_h[1]
        squares=0
        for j in range(1,min(n,highest)+1):
            tail-=by_h[j+1]
            assert tail>=0
            squares+=tail*tail
        assert tail==sum(c for h,c in by_h.items() if h>n+1)
        square=F(squares,n*R*R)
        d=sqrt_up(square)
        missed=sum(t for h,t in by_h.items() if h>k+1)
        late=sum(t for h,t in by_h.items() if h>k)
        # For h>k the supercritical score follows from the multiplicative lower bound.
        assert 4**(25*k)>2**(50*l)*3**(25*k+l)
        score=late+sum(t for (h,a),t in allx.items() if h<=k and 25*(2*a-h+(k-h)%2)>l)
        assert missed<=late<=score<=R
        first_s=sum((2*a-h)*c for (h,a),c in allx.items())
        sum_s=""
        if n>=highest:
            sum_s=first_s+sum(t for h,t in by_h.items() if (n-h)%2)
        if l<=16:
            true=0
            for x in range(1,R+1):
                y=x
                s=0
                for _ in range(k):
                    s+=2*(y%2)-1
                    y=step(y)
                true+=25*s>l
            assert true==score
        rows.append(dict(bits=l,R=R,n=n,highest=highest,least=lo.get(highest,R),
                         sum_H=sum_h,sum_SH=first_s,sum_Sn=sum_s,k=k,missed=missed,
                         above=score,square_num=squares,square_den=n*R*R,
                         d_upper=decimal(d,True),rho_upper=decimal(F(missed,R),True),
                         above_upper=decimal(F(score,R),True)))
        if report and (l%4==0 or l>=bits-3):
            print(l,highest,lo.get(highest,R),sum_h,first_s,sum_s,missed,score,squares,
                  rows[-1]["d_upper"],rows[-1]["rho_upper"],rows[-1]["above_upper"])
    cross=0
    for m,row in center.items():
        if 4**m//3**m<=2**bits:
            assert allx[2*m,m]==row["count"]
            cross+=1
    if not pilot:
        assert len(center)==102 and cross==101 and len(eq)==40
        result("square_rows.csv",rows,write)
    print("Checked",len(data),"dyadic cells,",bits,"bits including endpoint,",
          min(len(eq),bits),"critical times,",cross,"center counts, all negative tails.")
    return rows


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--report",action="store_true")
    p.add_argument("--write",action="store_true")
    p.add_argument("--threads",type=int,default=6)
    p.add_argument("--replay",type=Path)
    p.add_argument("--pilot",type=Path)
    a=p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    if a.pilot:
        assert not a.write and not a.replay
        analyze(a.pilot,max(r["shell"] for r in records(a.pilot)),a.report,True)
        return
    analyze(FILE,TOP,a.report,False,a.write)
    if a.replay:
        assert 1<=a.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("histogram-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(a.replay.resolve()),str(TOP),str(a.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
