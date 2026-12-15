"""Check all first-hit layer intervals, gate partitions, and the old moment certificate."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import re
import subprocess

from occupation import step
from rate import first_drop
from cycles import ln_interval

HERE=Path(__file__).resolve().parent
SCALE=1<<96
DEPTH=76
FIELDS=["unit","time","gate","count","high","low"]


def constants():
    src=(HERE/"filtered.cpp").read_text(encoding="ascii")
    caps=[int(x) for x in re.findall(r"(\d+)ULL",src)]
    assert len(caps)==DEPTH
    for t,c in enumerate(caps,1):
        assert c**128<<t < 1<<(128*64) < (c+1)**128<<t
    assert 64+64//5>=DEPTH
    assert (1+DEPTH)*SCALE < 1<<128
    assert ((1<<76)*((1<<32)+1))<(1<<128)


def low_data(limit):
    # Grow the exact first-hit sets. Classify paths forwards using the tested
    # rate comparison and compare *bucket by bucket* with the reverse recursion.
    sets=[1]
    n=Counter()
    frac=Counter()
    last=[{},{}]
    for j in range(1,limit+1):
        values=[]
        for y in sets:
            values.append(2*y)
            if y%3==2 and y>2:
                values.append((2*y-1)//3)
        assert len(set(values))==len(values)
        current=[{},{}]
        for x in values:
            y=step(x,1)
            stop=not first_drop(x,1,128,False)
            for unit in range(2):
                g=j if stop and (not unit or x%3) else last[unit].get(y,0)
                current[unit][x]=g
                n[unit,j,g]+=1
                frac[unit,j,g]+=SCALE//x
        last=current
        sets=values
    return {p:(v,frac[p]) for p,v in n.items()}


def interval(pair):
    count,z=pair
    return F(z,SCALE),F(z+count,SCALE)


def load(path):
    with path.open(encoding="ascii",newline="") as f:
        records=list(csv.reader(f))
    assert records[0]==FIELDS
    data={}
    for row in records[1:]:
        u,j,k,count,hi,lo=map(int,row)
        assert 0<=u<=1 and 1<=j<=DEPTH and 0<=k<=j and 0<count<1<<64
        assert 0<=lo<1<<64 and 0<=hi<1<<64 and (u,j,k) not in data
        z=(hi<<64)+lo
        assert count*(SCALE>>j)<=z<=count*SCALE
        data[u,j,k]=(count,z)
    assert list(data)==sorted(data)
    return data


def cumulative(data,unit,N,M=0):
    j=N+M
    amt=v=0
    for k in range(N+1):
        a,b=data.get((unit,j,k),(0,0))
        amt+=a
        v+=b
    return amt,v


def fixed(x,digits=18,upper=False):
    scale=10**digits
    y=-((-x*scale)//1) if upper else (x*scale)//1
    return f"{y//scale}.{y%scale:0{digits}d}"


def check(data,limit):
    old=list(csv.DictReader((HERE/"first.csv").read_text(encoding="ascii").splitlines()))
    assert len(old)==62 and limit>=1
    assert low_data(limit)=={k:v for k,v in data.items() if k[1]<=limit}
    d,e=ln_interval(F(4,3))
    d,e=d/2,e/2
    prev=1
    for j in range(1,DEPTH+1):
        total=cumulative(data,0,j)
        assert total==cumulative(data,1,j)
        assert prev<=total[0]<=prev*2
        prev=total[0]
        lo,hi=interval(total)
        assert hi-lo<F(1,10**19)
        if j<=len(old):
            r=old[j-1]
            assert j==int(r["n"]) and int(r["count"])==total[0]
            assert max(lo,F(r["strong_lo"]))<=min(hi,F(r["strong_hi"]))
            assert (r["compared_to_d0"]=="above")==bool(lo>e)
            assert (r["compared_to_d0"]=="below")==bool(hi<d)
        for k in range(j+1):
            a,b=cumulative(data,0,k,j-k)
            c,f=cumulative(data,1,k,j-k)
            assert a<=c and b<=f and f<=total[1]
    assert len(data)==2941
    assert sum(v[0] for k,v in data.items() if k[0]==0)==8401412889
    full=cumulative(data,0,76)
    sub=cumulative(data,0,68,8)
    last=cumulative(data,0,60,16)
    x,y=interval(full)
    assert full[0]==2100349800 and full[0]-sub[0]==7993
    assert x-interval(sub)[1]>F(810685,10**8)
    assert x-interval(last)[1]>y*F(42,100)
    assert interval(sub)[0]-e>F(658,100000)
    assert (fixed(x),fixed(y,upper=True))==("0.158537011645838429","0.158537011645838430")
    print("All layers, both gate rules, first",limit,"recounted, 62 older intervals compared.")
    for n,m in [(62,0),(64,0),(68,0),(72,0),(76,0),(68,8),(60,16),(48,28),(36,40)]:
        parts=[]
        for u in (0,1):
            count,z=cumulative(data,u,n,m)
            a,b=interval((count,z))
            parts.append((count,fixed(a),fixed(b,upper=True)))
        print("N",n,"M",m,*parts)


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    ap=argparse.ArgumentParser()
    ap.add_argument("--replay",type=Path)
    ap.add_argument("--input",type=Path,default=HERE/"filtered.csv")
    ap.add_argument("--full",action="store_true")
    args=ap.parse_args()
    constants()
    check(load(args.input),42 if args.full else 31)
    if args.replay:
        temp=HERE.parents[1]/"tmp"
        temp.mkdir(exist_ok=True)
        dest=temp/("filt-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(args.replay.resolve()),str(DEPTH),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==args.input.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
