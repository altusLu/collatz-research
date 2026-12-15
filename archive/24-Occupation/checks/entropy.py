"""Audit the finite same-prefix moving-window counts with Python integer paths."""
from collections import Counter, defaultdict
from decimal import Decimal as D, localcontext
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import math
import subprocess

from occupation import walk

HERE=Path(__file__).resolve().parent
FILE=HERE/"entropy.csv"
MAX_N=26
FIELDS="offset,N,k,clock,t,D,T0,size,hit,count,minimum_N,minimum_cube,H_above_t3,full_loss,no_witness,loss_q32,anchor,threshold,beyond"
SCALE=1<<32


def setup(n):
    k=13*(n+1)//25+math.isqrt(n+1)
    width=1
    while width**5<n**3:
        width+=1
    with localcontext() as ctx:
        ctx.prec=70
        beta=1/(1-D(3).ln()/D(4).ln())
        sig=beta.sqrt()*beta*D(3).ln()/D(4).ln()
        times=[beta*n+sig*(D(n)*v).sqrt() for v in
               [D(0),D(n+3).ln().ln(),D(n).ln()]]
        assert all(D('1e-30')<t-int(t)<1-D('1e-30') for t in times)
        T0=int(beta*n)+2*width+1
        return k,width,T0,list(map(int,times))


def reference(d,n,k):
    _,w,t0,times=setup(n)
    out=defaultdict(lambda:[0]*10)
    stop=max(t0,times[-1]+w)
    for c in range(1,2**k+1):
        sample=[x for x in range(c,2**n+1,2**k) if d<=1 or x%d]
        paths=[walk(x,d,stop) for x in sample]
        size=len(paths)
        targets=Counter(next((y for y in path[:t0+1] if y<=85 and y%2),0) for path in paths)
        little=min(targets[53],targets[85])
        for i,t in enumerate(times):
            visits=Counter()
            for path in paths:
                visits.update(set(path[t-w:t+w+1]))
            anchor=sum(path[t]<=2 for path in paths)
            for path in paths:
                hit=visits[path[t]]
                z=min(path[:t+1])
                late=1 not in path[:t+4]
                r=out[i,size,hit]
                r[0]+=1
                r[1]+=z<=n
                r[2]+=z<=n**3
                r[3]+=late
                if d==1:
                    assert not late or hit+little<=size
                    assert path[t+w]<=2 or size-hit>=anchor
                    r[7]+=path[t]<=2
                    r[8]+=size-hit>=anchor
                    r[9]+=path[t+w]>2
                    r[4]+=size-hit>=little
                    r[5]+=not little
                    r[6]+=SCALE if little==0 else min(SCALE,(size-hit)*SCALE//little)
    return dict(out)


def read(full=False,report=False):
    groups=defaultdict(dict)
    with FILE.open(encoding="ascii",newline="") as f:
        rows=csv.reader(f)
        assert next(rows)==FIELDS.split(',')
        for row in rows:
            d,n,k,i,t,w,t0,size,hit,*v=map(int,row)
            plan=setup_data[n]
            assert t==plan[3][i] and (w,t0)==plan[1:3]
            assert (i,size,hit) not in groups[d,n,k]
            assert 1<=hit<=size and v[0]>=v[2]>=v[1]>=0
            assert 0<=v[3]<=v[0] and 0<=v[5]<=v[4]<=v[0]
            assert v[4]*SCALE<=v[6]<=v[0]*SCALE
            if d==1:
                assert 0<=v[9]<=v[8]<=v[0] and 0<=v[7]<=v[0]-v[9]
                assert v[3]<=v[4] and (hit<size or v[5]==v[4])
            else:
                assert not any(v[4:])
            groups[d,n,k][i,size,hit]=v
    expected={(d,n,setup_data[n][0]) for n in setup_data for d in (1,-1,5,7237)}
    expected.update({(1,n,n//3) for n in (16,20)})
    assert set(groups)==expected
    for (d,n,k),hist in groups.items():
        total=2**n-(2**n//d if d>1 else 0)
        base,extra=divmod(total,2**k)
        if n<=14 or (full and n<=16):
            assert hist==reference(d,n,k)
        for i in range(3):
            pop=Counter()
            for (idx,size,hit),v in hist.items():
                if idx==i:
                    pop[size]+=v[0]
            assert pop==Counter({base:base*(2**k-extra),base+1:(base+1)*extra})
        def avg(i,col,log=False):
            return math.fsum(v[col]*(math.log(size/hit) if log else 1)
                             for (j,size,hit),v in hist.items() if j==i)/total
        assert avg(0,0,True)>=avg(1,0,True)>=avg(2,0,True)
        assert avg(0,1)<=avg(1,1)<=avg(2,1)
        assert avg(0,3)>=avg(1,3)>=avg(2,3)
        if d==1:
            assert avg(0,7)<=avg(1,7)<=avg(2,7)
            assert avg(0,8)>=avg(1,8)>=avg(2,8)
            assert avg(0,9)>=avg(1,9)>=avg(2,9)
            assert avg(0,5)==avg(1,5)==avg(2,5)
            assert avg(0,6)>=avg(1,6)>=avg(2,6)
        if d==1 and n==26:
            def sums(column):
                return tuple(sum(v[column] for (j,_,_),v in hist.items() if j==idx) for idx in range(3))
            assert sums(7)==(41721770,61184186,65242154)
            assert sums(8)==(29621684,5852507,1823372)
            assert sums(9)==(20889034,4468186,1350611)
            assert sums(5)==(33872512,)*3
            lo=sums(6)[1]
            assert 94942234*total*SCALE < lo*10**8 < (lo+total)*10**8 < 94942235*total*SCALE
        if report or n==26:
            v=[avg(0,0,True),avg(0,1,True),avg(0,2,True),
               avg(1,0,True),avg(2,0,True),avg(1,3),avg(1,6)/SCALE,avg(1,5),
               *[avg(i,col) for i in range(3) for col in (7,8,9)]]
            print(d,n,k,total,*("%.9g"%z for z in v))
    print("Verified",len(groups),"tasks and",sum(map(len,groups.values())),"histogram rows.")


setup_data={n:setup(n) for n in range(10,MAX_N+1,2)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--threads",type=int,default=6)
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--report",action="store_true")
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Do not use -O.")
    read(args.full,args.report)
    if args.replay:
        assert 1<=args.threads<=16
        temp=HERE.parents[1]/"tmp"
        temp.mkdir(exist_ok=True)
        out=temp/("entropy-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(args.replay.resolve()),str(MAX_N),str(args.threads),str(out)],check=True)
            assert out.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            out.unlink(missing_ok=True)


if __name__=="__main__":
    main()
