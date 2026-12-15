"""Exact negative-tail records, complete-word benchmarks and cross-checks."""
import argparse
import csv
import re
import subprocess
from collections import Counter
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
from uuid import uuid4

from equal import ntime, step
from finite import decimal, multiplicity, result

HERE=Path(__file__).resolve().parent
FILE=HERE/"negative.csv"
L=63
DEPTH=51


def clock(l):
    n=ntime(l)
    q=n.bit_length()-1
    r=isqrt(n*q-1)+1
    b=r+((n-r)%2)
    assert n%2==b%2 and (r-1)**2<n*q<=r*r
    return n,r,b


def tail(n,b):
    assert n>=b and not (n-b)%2
    return sum(comb(n,j) for j in range((n-b)//2+1))


def queries(l):
    n,r,b=clock(l)
    yield (l,n,r,0,0)
    yield (l,n,r,1,0)
    # Re-index h-2a=g before checking the two caps in the C++ program.
    all_rows=set()
    for g in range(b,n+1):
        for a in range((n-g)//2+1):
            h=g+2*a
            if h>=2 and a<=h-2 and (81<<g)*4**a<121*3**a*(1<<l):
                assert g<=l
                all_rows.add((l,n,r,h,a))
    yield from sorted(all_rows)


def constants():
    src=(HERE/"negative.cpp").read_text(encoding="utf8")
    assert "CAP=63, TRITS=16, SHORT=44, HMAX=111, AMAX=30" in src
    times=src.split("constexpr int times[]={")[1].split("};")[0]
    assert list(map(int,re.findall(r"\d+",times)))==[ntime(i) for i in range(L+1)]
    assert multiplicity(44,3)[-1]==2683744<2**32
    assert 3**30<2**64 and 3**32+3**16<2**64 and (121*3**30)<<L<2**128
    assert 4<<109<2**128
    for a in range(1,17):
        m=3**a
        for x in (2**63,2**64,2**95-7,2**111):
            assert (((x>>64)%m)*((2**64-m)%m)%m+(x%2**64)%m)%m==x%m
    for d in range(10):
        table=Counter()
        for x in range(1,2**(d+2)+1):
            a=0
            y=x
            for _ in range(d):
                a+=y%2
                y=step(y)
            t=(x-1)//2**d
            assert 0<y-t*3**a<=3**a
            table[t,a,y-t*3**a]+=1
        for t,a,y in table:
            assert table[t,a,y]==table[0,a,y]


def reverse():
    out=Counter()
    seen=Counter({0:1,1:1})
    stack=[(4,2,0)]
    while stack:
        x,h,a=stack.pop()
        seen[h]+=1
        out[h,a,(x-1).bit_length()]+=1
        assert 81*2**h<121*x*3**a and x*3**a<=2**h
        if h<DEPTH:
            stack.append((2*x,h+1,a))
            if x%3==2:
                stack.append(((2*x-1)//3,h+1,a+1))
    old=Counter()
    with (HERE/"levels.csv").open(encoding="ascii",newline="") as f:
        for row in csv.DictReader(f):
            h=int(row["n"])
            if h<=DEPTH:
                old[h]+=int(row["count"])
    assert old==seen
    return out,sum(seen.values())-2


def direct():
    # Independent forward count at every dyadic bound, plus the hit-score
    # identity at many nonempty, less extreme thresholds.
    for l in range(1,17):
        n,r,b=clock(l)
        exact=Counter()
        tree=Counter()
        for x in range(1,2**l+1):
            a=0
            y=x
            h=g=None
            for t in range(n):
                if y==1 and h is None:
                    h=t
                    g=t-2*a
                a+=y%2
                y=step(y)
            f=n-2*a
            if h is None and y==1:
                h=n
                g=n-2*a
            if h is not None:
                assert f==g-(n-h)%2
                tree[g-(n-g)%2]+=1
            else:
                assert f<=0
            exact[f]+=1
        for z in range(1,l+1):
            if z%2==n%2:
                assert sum(v for g,v in exact.items() if g>=z)==sum(v for g,v in tree.items() if g>=z)
        assert sum(v for g,v in exact.items() if g>=b)==0


def read(path,write,report):
    constants()
    direct()
    inv,nodes=reverse()
    with path.open(encoding="ascii",newline="") as f:
        rows=csv.reader(f)
        assert next(rows)==["bits","n","r","h","odd","count"]
        data=[tuple(map(int,row)) for row in rows]
    assert [r[:-1] for r in data]==[k for l in range(1,L+1) for k in queries(l)]
    assert max(r[3] for r in data)==111 and max(r[4] for r in data)==30
    assert len(data)==2741
    counts=Counter()
    last=Counter()
    on_tree=0
    for l,n,r,h,a,cnt in data:
        assert 0<=cnt<=comb(h,a)
        if h<2:
            assert cnt==0
            continue
        if h<=DEPTH:
            assert cnt==sum(inv[h,a,t] for t in range(l+1)),(l,h,a,cnt)
            on_tree+=1
        if a==0:
            assert cnt==int(h<=l)
        counts[l]+=cnt
        if cnt:
            last[l]=max(h,last[l])
    out=[]
    for l in range(1,L+1):
        n,r,b=clock(l)
        cnt=counts[l]
        assert 0<=cnt<=2**l and (cnt>0)==(l>=b)
        w=tail(n,b)
        R=F(cnt*2**(n-l),w)
        row=dict(bits=l,n=n,r=r,parity_cut=b,events=cnt,full_words=w,
                 max_h=last[l],ratio_lower=decimal(R),ratio_upper=decimal(R,True))
        if l<b:
            row.update(h_low="",h_high="",shifted_words="",shifted_lower="",shifted_upper="")
        else:
            a=0
            while 4**(a+1)<=3**(a+1)*2**(l-b):
                a+=1
            m=b+2*a
            t=m
            while 81*2**(t+2)<121*3**((t+2-b)//2)*2**l:
                t+=2
            assert t<=n and t-m in (2,4) and m>=l
            assert max(h for L0,_,_,h,a,_ in data if L0==l)==t
            s=tail(t,b)
            V=F(cnt*2**(t-l),s)
            row.update(h_low=m,h_high=t,shifted_words=s,shifted_lower=decimal(V),
                       shifted_upper=decimal(V,True))
            if report:
                print(l,n,b,m,t,cnt,decimal(R),decimal(V))
        out.append(row)
    result("ratios.csv",out,write)
    print("Checked",len(data),"records,",nodes,"inverse nodes,",on_tree,
          "non-base rows through",DEPTH,"and forward to 16 bits.")
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--report",action="store_true")
    p.add_argument("--write",action="store_true")
    p.add_argument("--threads",type=int,default=6)
    p.add_argument("--replay",type=Path)
    a=p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    read(FILE,a.write,a.report)
    if a.replay:
        assert 1<=a.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("negative-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(a.replay.resolve()),str(L),str(a.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
