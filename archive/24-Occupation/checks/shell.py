"""Enclose the equal-time statistics in (924), (932), (936), (941)."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
from pathlib import Path
import re
import subprocess
from uuid import uuid4

HERE=Path(__file__).resolve().parent
S=2**62
CUT=2**18
MOD=262139
MAX_M=9
FILE=HERE/"shell.csv"


def bounds(m):
    x=F(4,3)**(m*m)
    return tuple(int(k*x) for k in (1,2,3,9))+(int(S/x),)


def constants():
    src=(HERE/"shell.cpp").read_text(encoding="utf8")
    assert "MOD="+str(MOD)+"u" in src and "CUT=1u<<18" in src
    assert "MAX_M="+str(MAX_M) in src and "SCALE=U(1)<<62" in src
    data=src.split("static Interval ranges[]={")[1].split("};")[0]
    assert [int(a) for a in re.findall(r"(\d+)ULL",data)]==[
        v for m in range(1,MAX_M+1) for v in bounds(m)]
    assert (bounds(MAX_M)[3]//2**18+2)*3**18<2**64
    assert 9*S//5<2**64
    for m in range(1,MAX_M+1):
        x=F(4,3)**(m*m)
        a,b,c,d,f=bounds(m)
        # W(v)/v <= 1/3.  All counters fit uint64 even before final checks.
        assert (d-a)*(S/(3*x)+3)<2**64
        assert c>=4 and b-a>=1 and 0<f<S


def walk(x,n):
    for _ in range(n):
        x=(3*x+1)//2 if x%2 else x//2
    return x


def single(x,m):
    a,b,c,d,f=bounds(m)
    assert a<x<=d
    scale=F(4,3)**(m*m)
    v=x/scale
    raw=((v-1)/2 if v<=3 else (9-v)/6)/x
    w=(f-S//x)//2 if x<=c else max(0,(9*(S//x)-f)//6)
    assert abs(raw*S-w)<3
    return w


def direct(m):
    a,b,c,d,f=bounds(m)
    out=Counter(m=m,count=d-a)
    buckets={k:Counter() for k in "iwq"}
    for x in range(a+1,d+1):
        y=walk(x,2*m*m)
        z=walk(y,m//2)
        w=single(x,m)
        if y%2:
            out["odd"]+=w
        if y%4==3:
            out["three"]+=w
        if y%4==0:
            out["zero"]+=w
        for k,p,v in (("i",y,int(x<=b)),("w",y,w),("q",z,w)):
            buckets[k][p if p<CUT else CUT+p%MOD]+=v
    for k,h in buckets.items():
        out[k+"_sum"]=sum(h.values())
        out[k+"_one"]=h[1]
        out[k+"_two"]=h[2]
        out[k+"_tail"]=sum(v for z,v in h.items() if z>=CUT)
        out[k+"_low2"]=sum(v*v for z,v in h.items() if 3<=z<CUT)
        out[k+"_hash2"]=sum(v*v for z,v in h.items() if z>=CUT)
    return out


def intervals(r):
    m=r["m"]
    x=F(4,3)**(m*m)
    err=F(3*r["count"],S)
    def around(v):
        return F(v,S)-err,F(v,S)+err
    ans={"B":around(2*r["odd"]-r["w_sum"]),"D":around(r["three"]-r["zero"]),
         "odd":around(r["odd"]),"main":around(r["w_one"]+r["w_two"])}
    ans["i"]=(F(r["i_low2"]+r["i_tail"],1)/x**2,
              F(r["i_low2"]+r["i_hash2"],1)/x**2)
    for k in "wq":
        lo=F(r[k+"_low2"],S*S)
        hi=lo+F(r[k+"_hash2"],S*S)
        error=err*(2*F(r[k+"_sum"],S)+err)
        ans[k]=max(0,lo-error),hi+error
    return ans


def read(path,M=MAX_M,report=False):
    constants()
    with path.open(encoding="utf8",newline="") as f:
        rows=[{k:int(v) for k,v in r.items()} for r in csv.DictReader(f)]
    assert [r["m"] for r in rows]==list(range(1,M+1))
    for row in rows:
        m=row["m"]
        a,b,c,d,f=bounds(m)
        assert row["count"]==d-a and row["i_sum"]==b-a
        assert row["w_sum"]==row["q_sum"] and min(row.values())>=0
        assert row["three"]<=row["odd"]<=row["w_sum"]-row["zero"]
        for k in "iwq":
            tot,one,two,tail,lo,up=(row[k+"_"+v] for v in ("sum","one","two","tail","low2","hash2"))
            assert tot<2*S and 0<=one+two+tail<=tot
            mass=tot-one-two-tail
            assert mass**2<=(CUT-3)*lo and lo<=mass**2
            assert tail**2<=MOD*up and up<=tail**2
            if k=="i":
                assert lo>=mass and up>=tail
        assert row["w_one"]+row["w_two"]<=row["q_one"]+row["q_two"]
        if m<=6:
            assert direct(m)==Counter(row)
        band=intervals(row)
        assert all(lo<=hi for lo,hi in band.values())
        if report:
            print(m,row["count"]," ".join(
                f"{k} [{float(lo):.10f},{float(hi):.10f}]" for k,(lo,hi) in band.items()))
    print("Unfiltered census to",M,"incl. Python step-by-step to",min(M,6))
    return rows


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay",type=Path)
    p.add_argument("--report",action="store_true")
    p.add_argument("--threads",type=int,default=6)
    a=p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    read(FILE,MAX_M,a.report)
    if a.replay:
        assert 1<=a.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("shell-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(a.replay.resolve()),str(MAX_M),str(a.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
