"""Verify first-hit generations. Small exact replay, aggregate cross-checks, optional depth 96 replay."""
import argparse
from collections import Counter,defaultdict
import csv
from fractions import Fraction as F
from pathlib import Path
import subprocess
from uuid import uuid4

HERE=Path(__file__).resolve().parent
FILE=HERE/"levels.csv"
SCALE=2**96
MAX_N=96


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def low_layers(rows,n):
    layer=[1]
    for j in range(n+1):
        sums=defaultdict(Counter)
        for x in layer:
            y=x
            s=a=g=0
            while y!=1:
                a+=y%2
                s+=2*(y%2)-1
                g=max(g,-s)
                y=step(y)
            v=s+g
            assert 2*a-s==j and 3**a*x<=2**j
            w=SCALE//x
            sums[v].update(count=1,g_sum=g,floor_sum=w,floor_g_sum=g*w,
                           slope_sum=3**a,slope_g_sum=g*3**a)
        assert set(sums)==set(rows[j])
        for v,t in sums.items():
            assert all(rows[j][v][key]==z for key,z in t.items())
        layer=[u for y in layer for u in (2*y,(2*y-1)//3) if u>1 and step(u)==y]


def enclosure(layer,h):
    v=err=count=0
    for k,t in layer.items():
        if k<=h:
            count+=t["count"]
            v+=t["floor_sum"]
            err+=t["count"]
            if k==h:
                v+=t["floor_g_sum"]
                err+=t["g_sum"]
    return F(v,SCALE),F(v+err,SCALE),count


def read(path,depth=MAX_N,report=False):
    data=defaultdict(dict)
    with path.open(encoding="utf8",newline="") as f:
        for row in csv.DictReader(f):
            r={k:int(v) for k,v in row.items()}
            n,v=r["n"],r["v"]
            assert 0<=v<=n<=depth and v not in data[n]
            assert all(x>=0 for x in r.values())
            assert 0<r["count"] and r["g_sum"]<=n*r["count"]
            assert r["floor_sum"]>0 and r["floor_g_sum"]<=n*r["floor_sum"]
            assert r["slope_sum"]>0 and r["slope_g_sum"]<=n*r["slope_sum"]
            assert (r["g_sum"]==0)==(r["floor_g_sum"]==0)==(r["slope_g_sum"]==0)
            for g in ("","g_"):
                c=r[g+"sum"] if g else r["count"]
                lhs=r["slope_"+g+"sum"]<<(96-n)
                rhs=r["floor_"+g+"sum"]
                assert lhs<=rhs and 81*rhs<=121*lhs
                assert rhs<2**112 and c<2**64
            data[n][v]=r
    assert list(data)==list(range(depth+1))
    low_layers(data,min(40,depth))
    if depth==96:
        assert sum(len(v) for v in data.values())==581
        assert sum(r["count"] for v in data.values() for r in v.values())==2649285430448
        assert max(max(v) for v in data.values())==13
        assert [j for j,v in data.items() if 13 in v]==list(range(91,97))
        for j in range(91,97):
            r=data[j][13]
            x=327<<(j-91)
            assert r["count"]==1 and r["floor_sum"]==SCALE//x
            h=s=lo=a=0
            while x!=1:
                a+=x%2
                s+=2*(x%2)-1
                lo=min(lo,s)
                x=step(x)
                h+=1
            assert h==j and s-lo==13 and -lo==r["g_sum"] and 3**a==r["slope_sum"]
    with (HERE/"first.csv").open(encoding="utf8",newline="") as a, (HERE/"moments.csv").open(encoding="utf8",newline="") as b:
        for r,m in zip(csv.DictReader(a),csv.DictReader(b),strict=True):
            j=int(r["n"])
            if j>depth:
                continue
            total,count,slopes=(sum(t[key] for t in data[j].values())
                                for key in ("floor_sum","count","slope_sum"))
            assert count==int(r["count"])==int(m["count"])
            assert slopes==int(m["m0_hex"],16)
            assert F(total,SCALE)>=F(r["strong_lo"])
            assert F(total+count,SCALE)<=F(r["strong_hi"])+F(1,10**25)
    for j,row in data.items():
        tot=sum(t["count"] for t in row.values())
        assert tot<=2**j
        if j:
            assert prev<=tot<=2*prev
        prev=tot
        if j%4==0:
            lo,hi,c=enclosure(row,j//4)
            if report:
                print(j,tot,max(row),c,f"{float(lo):.13f}",f"{float(hi-lo):.3g}")
    if report:
        print("At last depth")
        for h in range(depth//4+1):
            lo,hi,c=enclosure(data[depth],h)
            print(h,c,f"{float(lo):.13f}",f"{float(hi-lo):.3g}")
    print(len(data),"layers,",sum(map(len,data.values())),"generation cells,",prev,"final hits.")
    return data


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--threads",type=int,default=6)
    parser.add_argument("--report",action="store_true")
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    read(FILE,MAX_N,args.report)
    if args.replay:
        assert 1<=args.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("levels-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(args.replay.resolve()),str(MAX_N),str(args.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
