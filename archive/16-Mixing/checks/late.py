"""Reuse only the XV generator and integer stepping for the +5 control."""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
import csv
import sys
import argparse

BASE=Path(__file__).resolve().parent
sys.path.append(str(BASE.parents[1]/"15-Tails"/"checks"))
from large import draw, table, BLOCK, MASK, advance, pars, SIZES
from verify import T, PERIODS


def roots(d):
    cyc={}
    for a,(p,_) in PERIODS[d].items():
        y=a
        for _ in range(p):
            cyc[y]=a
            y=T(d,y)
        assert y==a
    return cyc


def witness(x,b,i,check,cyc):
    lookup=table(5)
    start=x
    for _ in range(b//BLOCK):
        mul,lo,_=lookup[x&MASK]
        x=mul*(x>>BLOCK)+lo
    x=advance(x,b%BLOCK,5)[0]
    z=x
    h=5*i-b
    count=0
    for _ in range(h//BLOCK):
        mul,lo,a=lookup[x&MASK]
        count+=a
        x=mul*(x>>BLOCK)+lo
    x,tail=advance(x,h%BLOCK,5)
    count+=tail
    end=x
    for _ in range((7*i)//BLOCK):
        if x in cyc:
            break
        mul,lo,_=lookup[x&MASK]
        x=mul*(x>>BLOCK)+lo
    x=advance(x,(7*i)%BLOCK,5)[0]
    root=cyc.get(x,0)
    if check:
        v=start
        for _ in range(b): v=T(5,v)
        assert v==z
        a=0
        for _ in range(h):
            a+=v%2
            v=T(5,v)
        assert v==end and a==count
        for _ in range(7*i): v=T(5,v)
        assert cyc.get(v,0)==root
    return count,root


def batch(task):
    L,i,n=task
    k,b,h=pars(i)
    cut=(h+7)//8
    cyc=roots(5)
    out=[Counter() for _ in range(7)]
    for j in range(n):
        x,y=draw(i,k,j)
        a,u=witness(x,b,i,j<2,cyc)
        v,z=witness(y,b,i,j<2,cyc)
        gap=abs(a-v)>=cut
        groups=[0]
        if x%5 and y%5:
            groups.append(1)
            if x%5==y%5:groups.extend((2,x%5+2))
        for f in groups:
            r=out[f]
            r['pairs']+=1
            r['gap']+=gap
            r['sq']+=(a-v)**2
            if not u*z:
                r['unknown']+=1
            elif u==z:
                r['same']+=1
                r['same_gap']+=gap
            elif (u==1 and z==187) or (u==187 and z==1):
                r['one_187']+=1
                r['one_187_gap']+=gap
    for key in out[2]:
        assert out[2][key]==sum(g[key] for g in out[3:])
    return [dict(L=L,i=i,k=k,b=b,h=h,cut=cut,filter=f,
                 **{k:c[k] for k in 'pairs gap sq unknown same same_gap one_187 one_187_gap'.split()})
            for f,c in enumerate(out)]


def main():
    if not __debug__:raise RuntimeError('assertions required')
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--workers',type=int,default=3)
    args=parser.parse_args()
    jobs=[(L,i,n) for L,n in SIZES for i in (L,89*L//100)]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        rows=[r for data in pool.map(batch,jobs) for r in data]
    path=BASE/'late.csv'
    if args.write:
        with path.open('w',encoding='ascii',newline='') as o:
            w=csv.DictWriter(o,fieldnames=rows[0],lineterminator='\n')
            w.writeheader();w.writerows(rows)
    with path.open(encoding='ascii',newline='') as f:
        assert list(csv.DictReader(f))==[{k:str(v) for k,v in r.items()} for r in rows]
    print('OK rows',len(rows),'all pairs',sum(r['pairs'] for r in rows if not r['filter']),
          'unknown',sum(r['unknown'] for r in rows if not r['filter']))


if __name__=='__main__':
    main()
