"""Check (902), (895) and fixed-order (914) using only integer data."""
import argparse
from collections import defaultdict, Counter
import csv
from fractions import Fraction as F
from math import comb, isqrt, log
from pathlib import Path
import re
import subprocess
from uuid import uuid4

HERE=Path(__file__).resolve().parent
FILE=HERE/"center.csv"
MAX_M=102
S=2**84


def xt(m):
    return F(4,3)**m


def bound(m):
    return 4**m//3**m


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def box(r,key=""):
    w=r[key+"_weight" if key else "weight"]
    count=r[key or "count"]
    return F(w,S),F(w+count,S)


def center(r,key=""):
    m=r["m"]
    return tuple(F(4**m,comb(2*m,m))*q for q in box(r,key))


def extrapolated(data,M,k):
    assert 1<=k<=M and all(M%i==0 for i in range(1,k+1))
    lo=hi=0
    for i in range(1,k+1):
        a,b=center(data[M//i])
        if i%2:
            lo+=comb(k,i)*a
            hi+=comb(k,i)*b
        else:
            lo-=comb(k,i)*b
            hi-=comb(k,i)*a
    return lo,hi


def strip(r):
    m=r["m"]
    x=xt(m*m)
    a,b=box(r,"rise")
    c,d=box(r,"fall")
    shift=3*r["rise"]/x-9*r["fall"]/(4*x)
    return m*(shift-3*b+4*c),m*(shift-3*a+4*d)


def inverse(data,M):
    # Reverse from 4, without using the forward grouping or a logarithmic cut.
    # The stack visits each first-arrival word with <=M odds and <=M evens.
    rows=defaultdict(Counter)
    stack=[(4,0,2)]
    nodes=0
    while stack:
        y,a,u=stack.pop()
        nodes+=1
        if a==u:
            assert bound(a)<2*y<=2*bound(a)
            q=rows[a]
            q["count"]+=1
            q["weight"]+=S//y
            if y%2:
                q["odd"]+=1
                q["odd_weight"]+=S//y
            if y%3:
                q["unit"]+=1
                q["unit_weight"]+=S//y
        if u<M:
            stack.append((2*y,a,u+1))
        if a<M and y%3==2:
            stack.append(((2*y-1)//3,a+1,u))
    keys=["count","weight","odd","odd_weight","unit","unit_weight"]
    for m in range(1,M+1):
        assert all(rows[m][k]==data[m][k] for k in keys),(m,rows[m])
    return nodes


def direct(M):
    # (895) independently, never evaluating membership past its stated limit.
    row=Counter()
    for x in range(bound(M*M)+1,bound(M*M+2)+1):
        s=0
        y=x
        for _ in range(2*M*M+8*M+7):
            s+=2*(y%2)-1
            if s<=0:
                break
            y=step(y)
            if y==1:
                if s<=2*M:
                    key="rise" if x<=bound(M*M+1) else "fall"
                    row[key]+=1
                    row[key+"_weight"]+=S//x
                break
    return row


def fits(r,key,L,U):
    n=r[key or "count"]
    w=r[key+"_weight" if key else "weight"]
    assert 0<=n<=U-L and 0<=n*(S//U)<=w<=n*(S//(L+1))<2**128
    if n==0:
        return
    # The n smallest/largest allowed distinct denominators give stronger bounds.
    assert n*n*S<= (w+n)*n*(2*U-n+1)//2
    # By convexity, apply the chord through the first and last reciprocals.
    assert 2*w*(L+1)*(L+n)<=n*S*(2*L+n+1)

def read(path,mm=MAX_M,report=False):
    source=(HERE/"center.cpp").read_text(encoding="utf8")
    assert "MAX_M="+str(MAX_M) in source
    values=source.split("constexpr U boundary[]=")[1].split("};")[0]
    assert list(map(int,re.findall(r"(\d+)ULL",values)))==[bound(i) for i in range(MAX_M+1)]
    assert bound(MAX_M)<2**43
    assert (bound(MAX_M)//2**18+2)*3**18<2**64
    data={}
    with path.open(encoding="utf8",newline="") as inp:
        for r in csv.DictReader(inp):
            row={k:int(v) for k,v in r.items()}
            assert row["m"] not in data and min(row.values())>=0
            data[row["m"]]=row
    assert list(data)==list(range(1,mm+1))
    last=isqrt(mm-2)
    for m,row in data.items():
        u=bound(m)
        assert row["X_floor"]==u
        for key in ("","odd","unit"):
            fits(row,key,u//2,u)
        for key in ("odd","unit"):
            assert row[key]<=row["count"] and row[key+"_weight"]<=row["weight"]
        if m<=last:
            fits(row,"rise",bound(m*m),bound(m*m+1))
            fits(row,"fall",bound(m*m+1),bound(m*m+2))
            a,b=strip(row)
            assert 0<=a<=b
            if m<=6:
                check=direct(m)
                assert all(row[k]==check[k] for k in ("rise","rise_weight","fall","fall_weight"))
            if report:
                print("J",m,row["rise"],row["fall"],f"{float(a):.13f}",f"{float(b-a):.3g}")
        else:
            assert not any(row[k] for k in ("rise","rise_weight","fall","fall_weight"))
        a,b=center(row)
        if report and (m%4==0 or m>=mm-4) and a:
            d=log(4/3)/2
            print("C",m,row["count"],f"{float(a):.13f}",f"{float(b-a):.3g}",
                  f"{m*(d-float(a)):.8f}",
                  *(f"{float(center(row,key)[0]/a):.8f}" for key in ("odd","unit")))
    if report:
        for m in range(48,mm+1,6):
            line=[f"A({m})"]
            for k in range(1,5):
                if (k<=3 or m%4==0):
                    a,b=extrapolated(data,m,k)
                    line.append(f"{float(a):.12f} [{float(b-a):.3g}]")
            print(" ".join(line))
    depth=min(mm,34)
    nodes=inverse(data,depth)
    print("Forward centers to",mm,"vs",nodes,"inverse nodes through row",depth,
          "and direct strips to",min(last,6))
    return data


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--threads",type=int,default=6)
    parser.add_argument("--report",action="store_true")
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    read(FILE,MAX_M,args.report)
    if args.replay:
        assert 1<=args.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("center-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(args.replay.resolve()),str(MAX_M),str(args.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
