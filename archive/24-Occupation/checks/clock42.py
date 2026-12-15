"""Independently count two 42-bit blocks and check the logarithmic time bounds."""
from array import array
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import re
import subprocess

from occupation import step
from stopped import band
from clock48 import BASE, counts

HERE=Path(__file__).resolve().parent
P=42
B=26
S=1<<(P-B)
J=12
LAST=792
START=694
SHIFTED=START+16*(43-24)+7*LAST//8


def constants():
    src=(HERE/"clock42.cpp").read_text(encoding="ascii")
    need=list(map(int,re.search(r"need\[\] = \{([0-9,]+)\}",src)[1].split(",")))
    assert len(need)==P+1 and need[0]==0
    for j in range(1,P+1):
        for a in range(j+1):
            assert (a>=need[j])==(3**(16*a)>2**(15*j))
            if a<need[j]:
                assert (F(3**a,2**j)+(F(3,2)**a-1)/BASE)**16*2**j<=1
    for b in range(24,28):
        assert 3**b*(2**(P-b+1)+1)<2**64
        assert 3**(P-b)<2**32 and 3**P*3<2**128
    assert ((1<<53)>>J)*3**J+3**J<1<<64
    assert LAST%8==0 and SHIFTED==1691
    # Extra bit slopes and dyadic bounds.
    assert 441+P<=START and 592<=START
    assert 441+LAST<=SHIFTED
    for k in range(20,49):
        if k<=24:
            bound=441
        elif k<=26:
            bound=592
        elif k<=43:
            bound=START+16*(k-24)
        else:
            bound=SHIFTED+128*(k-43)
        assert bound<=k*k+45 and bound<=2331
    # 2^19 suffices to cover the smaller, exceptional range.
    n=1<<19
    t=array("H",[0])*(n+1)
    peak=0
    for x in range(2,n+1):
        y=x
        h=0
        while y>=x:
            y=step(y,1)
            h+=1
            assert h<=512
        t[x]=h+t[y]
        peak=max(peak,t[x]-band(x)**2)
        if x<27:
            request=256+t[x]-band(x)**2
            assert request<=0 or request**10000 <= (x**571<<80000)
    assert peak==45 and t[27]==70
    assert (256+45)**10000 < 27**571<<80000
    with (HERE/"clock48.csv").open("r",encoding="ascii") as f:
        all48=list(csv.DictReader(f))
    late=Counter()
    for r in all48:
        if r["type"]=="bin" and 48+12*int(r["a"])>LAST and int(r["b"]):
            late[int(r["index"]),48+12*int(r["a"])]+=int(r["b"])
    assert late=={(21,900):1,(22,900):1}
    hits=[]
    for r in all48:
        if r["type"]=="group" and int(r["index"]) in (21,22):
            assert 48+12*int(r["g"])==900
            x=int(r["h"])
            y=x
            h=0
            while y!=1:
                h+=1
                y=step(y,1)
                assert h<1200
            assert (1<<43)<x<=1<<48 and h<=SHIFTED
            hits.append((x,h))
    assert hits==[(209594185584127,1116),(104797092792063,1115)]
    print("Two late cases",hits,"dyadic maximum bound",SHIFTED+640)
    return need


def small_heights():
    # Use 12-step shifts with exact terminal correction; no uint width limit.
    # The single-step C++ base checks every x <= 2^26, including the first hit.
    table=[]
    for z in range(1<<12):
        t=z
        a=1
        for j in range(12):
            if t%2:
                a*=3
            t=step(t,1)
        table.append((a,t))
    h=array("H",[0])*(BASE+1)
    for x in range(2,BASE+1):
        t=x
        k=0
        while t>=x:
            t=step(t,1)
            k+=1
        h[x]=k+h[t]
    assert max(h)==441
    best=first=0
    for x in range(BASE+1,(1<<26)+1):
        t=x
        k=0
        while t>BASE:
            a,z=table[t&4095]
            t=(t>>12)*a+z
            k+=12
            assert t>1 and k<=610
        if k+h[t]>best:
            best=k+h[t]
            first=x
    assert best==592
    print("Independent 2^26 check",best,"first at",first)


def split(need):
    # Generate low words by recursive lifts, independent of the C++ forward scan.
    # For each a, count y mod S and low representative mod 9.
    prefix=counts(need,0,0,B)
    mult={a:array("I",[0])*(9*S) for a in prefix}
    tiny={a:Counter() for a in prefix}
    powers=[3**k for k in range(B+1)]
    def lift(j,x,y,a):
        if j==B:
            at=9*(y%S)+x%9
            mult[a][at]+=1
            if x<=BASE:
                tiny[a][at]+=1
            return
        for b in (0,1):
            z=y+b*powers[a]
            h=a+(z&1)
            if h>=need[j+1]:
                lift(j+1,x+(b<<j),step(z,1),h)
    lift(0,1,1,0)
    groups={}
    for a in prefix:
        weight=mult[a]
        assert sum(weight)==prefix[a]
        survives=bytearray(S)
        for u in range(S):
            t=u
            h=a
            for j in range(B+1,P+1):
                h+=t&1
                if h<need[j]:
                    break
                t=step(t,1)
            else:
                survives[u]=1
        v=sum(survives)
        assert v==sum(counts(need,B,a,P).values())
        low=sum(n for i,n in tiny[a].items() if survives[i//9])
        earlier=[0,0]
        for layer in (0,1):
            earlier[layer]=-sum(n for i,n in tiny[a].items()
                                if not layer and survives[i//9]
                                and (i%3==2 or i%9==4))
        seen=0
        # Slide along the cycle y -> y+9*3^a. Do not use an inverse or rotation.
        delta=9*3**a%S
        for r in range(9):
            allowed=[]
            for layer in (0,1):
                allowed.append([c for c in range(9)
                                if (c+(r+layer*S)*(1<<B))%9 in (2,4,5,8)])
            g=range(r,S,9)
            val=sum(survives[(u*3**a)%S] for u in g)
            i0=r*3**a%S
            i1=(r+9*len(g))*3**a%S
            y=0
            for _ in range(S):
                addr=9*y
                if val:
                    seen+=val*sum(weight[addr:addr+9])
                    for layer in (0,1):
                        earlier[layer]+=val*sum(weight[addr+c] for c in allowed[layer])
                val+=survives[(y+i1)%S]-survives[(y+i0)%S]
                y=(y+delta)%S
            assert y==0
        assert seen==prefix[a]*v
        groups[a]=(prefix[a],v,low,earlier)
    print("Independent prefix lifts and mod-9 moving sums checked.")
    return groups


def check_rows(path,layer,need,groups):
    with path.open(encoding="ascii",newline="") as f:
        data=[tuple(map(int,r)) for r in list(csv.reader(f))[1:]]
    prefix=counts(need,0,0,B)
    assert [r[1] for r in data]==list(prefix)
    all_words=all_visits=peak=0
    for b,a,n,m,low,earlier,fast,direct,fall,wide,pay,x,t,y in data:
        assert b==B and n==prefix[a] and m==sum(counts(need,B,a,P).values())
        assert 0<=low<=n and earlier>=0 and min(fast,direct,fall)>0
        assert n*m==low+earlier+fast+direct+fall
        assert 0<=wide<100*(fall+direct+fast)
        if groups is not None:
            u,v,w,s=groups[a]
            assert (n,m,low,earlier)==(u,v,0 if layer else w,s[layer])
        assert max(BASE,layer<<P)<x<=((layer+1)<<P)
        assert x%9 not in (2,4,5,8) and 0<pay<=START
        high=(x-1)>>B
        credit=16*(max(24,high.bit_length()+B-1)-24) if high else 0
        assert t>=P and (t-P)%J==0 and t+441>473+credit
        z=x
        h=0
        for i in range(1,t+1):
            h+=z&1
            z=step(z,1)
            if i<=P:
                assert h>=need[i]
            if i==B:
                assert h==a
            if i>=P and (i-P)%J==0 and i<t:
                assert z>BASE and z>x>>((i+15)//16)
        assert z==y<=BASE
        steps=t
        while z!=1:
            steps+=1
            z=step(z,1)
            assert steps<1700
        assert steps==pay+credit
        peak=max(peak,pay)
        all_words+=n*m
        all_visits+=fast+direct+fall
    assert all_words==sum(counts(need,0,0,P).values())==66952884500
    assert all_visits==[37195903238,37196053694][layer]
    assert peak==[694,687][layer]
    print("Block",layer,"prefix survivors",all_words,"traced",all_visits,"max surcharge",peak)


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--full-base",action="store_true")
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--threads",type=int,default=6)
    opt=parser.parse_args()
    need=constants()
    if opt.full_base:
        small_heights()
    groups=split(need) if opt.full or opt.replay else None
    for layer in (0,1):
        file=HERE/("clock4"+str(2+layer)+".csv")
        check_rows(file,layer,need,groups)
        if opt.replay:
            assert 1<=opt.threads<=16
            temp=HERE.parents[1]/"tmp"
            temp.mkdir(exist_ok=True)
            dest=temp/("qclock-"+uuid4().hex+".csv")
            try:
                subprocess.run([str(opt.replay.resolve()),"26",str(opt.threads),str(dest),
                                str(layer)],check=True)
                assert dest.read_bytes().splitlines()==file.read_bytes().splitlines()
            finally:
                dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
