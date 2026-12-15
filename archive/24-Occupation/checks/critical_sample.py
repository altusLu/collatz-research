"""Check (884), (889) finite samples with forward integers and exact powers."""
from pathlib import Path
from math import log,sqrt,pi,isqrt,exp
from collections import Counter
from functools import lru_cache
from uuid import uuid4
import re
import csv
import argparse
import subprocess

HERE=Path(__file__).resolve().parent
FILE=HERE/"critical_sample.csv"
TOP=40


def step(x):
    return (3*x+1)//2 if x&1 else x//2


def constants():
    text=(HERE/"critical_sample.cpp").read_text(encoding="utf8")
    body=text.split("constexpr U threshold[]={")[1].split("};")[0]
    terms=list(map(int,re.findall(r"(\d+)ULL",body)))
    assert len(terms)==21
    for i,t in enumerate(terms):
        assert t**128<=1<<(60*128-i)<(t+1)**128
    scale=int(re.search(r"SLOPE=(\d+)ULL",text)[1])
    # Reading j bits, first failure of the tilted multiplier is equivalent
    # to the speed test if the block began strictly above 2^16.
    for j in range(1,129):
        a=(j*scale)>>32
        assert 3**(128*a)<1<<(127*j)<3**(128*(a+1))
        assert 3**(128*a)*65537**(128*j)<1<<((127+16*128)*j)
    assert 104+104//5<=128


@lru_cache(maxsize=200000)
def speed(x):
    v=x
    n=(x-1).bit_length()
    target=x**128
    for j in range(1,n+n//5+1):
        v=step(v)
        if v**128<<j<=target:
            return False
    return True


def exact(N):
    L=isqrt(5*N)
    ans=Counter(N=N,L=L)
    for z in range(2**N+3,2**(N+1),4):
        x=[z]
        height=[0]
        while x[-1]!=1:
            height.append(height[-1]+2*(x[-1]&1)-1)
            if height[-1]<=0:
                break
            x.append(step(x[-1]))
        if height[-1]<=0:
            continue
        # First admissible time in the full path. No jumping, no dependence on the C++ shift rule.
        h=len(x)-1
        v=height[-1]
        t=h
        low=v
        for i in range(h-1,-1,-1):
            if height[i]<low:
                low=height[i]
                if speed(x[i]):
                    t=i
        r=height[t]
        assert low==0 and 0<=r<=v
        ans.update(active=1,selected=int(r<=L),late=int(r<=L<v),main=int(r<=L and v<=L),
                   at_gate=int(t==0),unresolved=int(r<=L and t<h),early=int(v<=L),
                   sum_H=h,sum_V=v,sum_r=r,sum_tau=t)
    return ans


def read(path,top=TOP,report=False,maxcheck=18):
    constants()
    with path.open(encoding="utf8",newline="") as f:
        rows=[{k:int(t) for k,t in row.items()} for row in csv.DictReader(f)]
    assert [r['N'] for r in rows]==list(range(8,top))
    for row in rows:
        N=row["N"]
        assert row['L']==isqrt(5*N)
        assert 0<=row['late']<=row["unresolved"]<=row['selected']<=row['active']<=2**(N-2)
        assert row["main"]==row["early"]==row["selected"]-row["late"]
        assert row['at_gate']<=row["selected"]
        assert row["sum_tau"]<=row["sum_H"]<3000*row['active']
        assert row["sum_r"]<=row["sum_V"]<=row["sum_H"]
        if N<=maxcheck:
            actual=exact(N)
            assert actual==Counter(row),(N,actual,row)
        if report:
            d=log(4/3)/(2*log(2))
            a=row['active']
            print(N,a,round(a/2**N*sqrt(2*pi*N/d),8),row["selected"],
                  round(row["selected"]/a,8),round(1-exp(-row["L"]**2*d/(2*N)),8),
                  round(row["late"]/row["selected"],8))
    print("Critical samples:",len(rows),"shells, all starts independently replayed in x = 3 mod 4 to 2^"+str(maxcheck+1)+".")
    return rows


def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--report",action="store_true")
    args.add_argument("--threads",type=int,default=6)
    args.add_argument("--replay",type=Path)
    opts=args.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    read(FILE,TOP,opts.report)
    if opts.replay:
        assert 1<=opts.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("critical-sample-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(opts.replay.resolve()),str(TOP),str(opts.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
