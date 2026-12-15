"""Exact checks for the rate gates, reverse slope profile, and arithmetic modulo 81."""
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from math import isqrt

import argparse
import csv

from cycles import ln_interval
from occupation import step
from stopped import band

HERE = Path(__file__).resolve().parent
PARAMETERS = (128, 65536)
OFFSETS = (1, -1, 5, 7237)
DEPTH = 1536
H = 4
MOD = 3**H
SCALE = 1<<96
FIELDS = ("q", "residue", "length", "surviving_with_four_ones", "all_surviving",
          "joint_lo_1e16", "joint_hi_1e16")


def constants():
    a,b = ln_interval(2)
    c,d = ln_interval(3)
    assert F(95007,100000)+F(1,256) < F(954,1000)
    assert 1-F(95007,100000)+F(3603,500000)-F(9,5*65536) > F(571,10000)
    assert F(4,3)**8 < F(97,100)**8*F(5,3)**5
    assert F(127,128)*a/d > F(5,8)
    assert 7237%27==1 and 7237%81==28 and pow(7237,-1,81)==55
    for q in PARAMETERS:
        assert q&(q-1)==0
        assert (q-1)*a/(q*d)>F(5,8)
        assert ((q-1)*b/(q*c)) < F(2,3)
        for j in range(2,DEPTH+1):
            assert 2*((j+q-1)//q)<=j


@lru_cache(None)
def cuts(q):
    a,b = ln_interval(2)
    c,d = ln_interval(3)
    low,high = (q-1)*a/(q*d),(q-1)*b/(q*c)
    arr=[0]
    for j in range(1,DEPTH+1):
        x=j*low
        y=j*high
        k=x.numerator//x.denominator
        assert k<x<=y<k+1
        arr.append(k)
    return arr


def suffixes(limit,depth,h):
    # Backwards count of surviving completions after the h-th one at step j.
    # Depth j only uses the next row, not a triangular array.
    result=[0]*(depth+1)
    row=[1]*(limit[depth]+1)
    for j in range(depth,0,-1):
        if h<=limit[j]:
            result[j]=row[h]
        row.append(0)
        row=[row[a]+row[a+1] for a in range(limit[j-1]+1)]
    return row[0],result


def distribution(q,depth,h):
    limit=cuts(q)
    total,ends=suffixes(limit,depth,h)
    m=3**h
    out=[0]*m
    # Only propagate the residue until h ones. Then use completion counts.
    partial=Counter({(0,0):1})
    for j in range(1,depth+1):
        digit=pow(2,-j,m)
        nxt=partial.copy()
        for (a,u),v in partial.items():
            if a>=limit[j]:
                continue
            z=(u+3**a*digit)%m
            if a+1==h:
                out[z]+=v*ends[j]
            else:
                nxt[a+1,z]+=v
        partial=nxt
    left=sum(partial.values())
    assert sum(out)+left==total
    return out,left,total


def direct(q,depth,h):
    # Independent enumeration of all 2^depth words, reverse in the real coordinate.
    m=3**h
    out=[0]*m
    total=0
    for word in range(1<<depth):
        a=0
        z=0
        for j in range(1,depth+1):
            if word>>(j-1)&1:
                z=(z+pow(3,a,m)*pow(2,-j,m))%m
                a+=1
            if a>cuts(q)[j]:
                break
        else:
            total+=1
            if a>=h:
                out[z]+=1
    return out,total-sum(out),total


def rows(q):
    for h in (1,2,3,4):
        assert distribution(q,12,h)==direct(q,12,h)
    out,left,total=distribution(q,DEPTH,H)
    # Probability of violating a prefix bound after DEPTH, summed over all later j.
    tail=F(97,100)**(DEPTH+1)*F(100,3)
    missing=F(left,1<<DEPTH)
    assert tail+missing<F(1,10**18)
    mark=10**16
    lower=[]
    upper=[]
    for v in out:
        p=F(v,1<<DEPTH)
        lower.append(max(0,((p-tail)*mark)//1))
        upper.append(-((-(p+missing)*mark)//1))
    assert all(0<=l<=u<=l+2 for l,u in zip(lower,upper))
    assert all((v>0)==(i%3!=0) for i,v in enumerate(out))
    assert F(lower[47]-upper[74],mark)>F(63,10000)
    assert F(lower[1]-upper[55],mark)>F(3,1000)
    assert F(lower[28]-upper[55],mark)>F(6,1000)
    assert 2*lower[47] > 4*upper[74]
    assert sum(lower[1::3])-sum(upper[2::3])>33*10**13
    assert sum(2*z for z in lower[2::3])>sum(upper[1::3])
    # At each lower resolution the same rotation acts trivially on the labels.
    for i in range(27):
        assert sum(out[i::27])==sum(out[(55*i)%27::27])
    print("q",q,"total, classes 1,55,28,47,74",format(total/(1<<DEPTH),".15f"),
          *[format(out[i]/(1<<DEPTH),".15f") for i in (1,55,28,47,74)])
    return [(q,u,DEPTH,v,total,lower[u],upper[u]) for u,v in enumerate(out)]


@lru_cache(None)
def factors(q):
    # Bound 2^(j/q) on a dyadic grid by repeated directed square roots.
    l=u=2*SCALE
    k=q
    while k>1:
        l=isqrt(SCALE*l)
        u=isqrt(SCALE*u)+1
        k//=2
    lo=hi=SCALE
    bounds=[(lo,hi)]
    for j in range(1,4097):
        lo=lo*l//SCALE
        hi=(hi*u+SCALE-1)//SCALE
        bounds.append((lo,hi))
    return bounds


def descends(x,y,j,q):
    if y>=x:
        return False
    lo,hi=factors(q)[j]
    target=SCALE*x
    if y*hi<=target:
        return True
    if y*lo>target:
        return False
    return y**q<<j <= x**q


def length(m,short):
    if not m:
        return 0
    return max(1,m-isqrt(m)) if short else m+m//5


@lru_cache(maxsize=250000)
def first_drop(x,d,q,short):
    y=x
    for j in range(1,length(band(x),short)+1):
        y=step(y,d)
        if descends(x,y,j,q):
            return j
    return 0


def check_paths(d,q,short,k):
    counts=Counter()
    for x in range(1,(1<<k)+1):
        v=[x]
        while True:
            t=first_drop(v[-1],d,q,short)
            if not t:
                break
            source=v[-1]
            for j in range(1,t+1):
                v.append(step(v[-1],d))
                if j<t:
                    assert 0<first_drop(v[-1],d,q,short)<=t-j
            assert descends(source,v[-1],t,q)
            assert len(v)<4096
        b=v[-1]
        assert b%2 and b<=x
        if len(v)==1:
            counts[band(b)]+=1
        for j,u in enumerate(reversed(v[0:-1]),1):
            assert descends(u,b,j,q)
        if x<=128 and q==128:
            y=x
            for j in range(1,12):
                y=step(y,d)
                assert descends(x,y,j,q)==((y**q<<j)<=x**q)
    assert sum(counts.values())>0
    return sum(counts.values())


def high_checks(d,q,r):
    # For each of 81 residue classes take an actual large gate, by CRT.
    # Compare all surviving inverse paths with the reduced slope constraint.
    m=68
    steps=length(m,False)
    s=0
    while 3**s<1<<steps:
        s+=1
    two=1<<s
    for u in range(MOD):
        start=(1<<(m-1))//two+1
        b=two*(start+((u+d)*pow(two,-1,MOD)-start)%MOD)-d
        assert b%MOD==u and band(b)==m and not first_drop(b,d,q,False)
        assert not first_drop(b,d,q,True)
        if d!=1:
            reduced=b*pow(d,-1,3**r)%(3**r)
            assert (reduced*d-b)%3**r==0
        else:
            reduced=b
        words=[(b,0,0)]
        for j in range(1,r+1):
            nxt=[]
            for x,a,z in words:
                for bit in (0,1):
                    v=(z+bit*(3**a)*pow(2,-j,3**r))%(3**r)
                    if (reduced-v)%3**(a+bit):
                        assert bit and (2*x-d)%3
                        continue
                    y=(2*x-d)//3 if bit else 2*x
                    assert step(y,d)==x and y>0
                    used=a+bit
                    for short in (False,True):
                        assert (first_drop(y,d,q,short)>0)==(used<=cuts(q)[j])
                    if used<=cuts(q)[j]:
                        assert descends(y,b,j,q)
                        nxt.append((y,used,v))
            words=nxt
        num=sum(3**a for x,a,z in words)
        assert num>0
        for x,a,z in words:
            assert abs((1<<r)*b-3**a*x)<=abs(d)*r*(1<<r)


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",type=Path)
    parser.add_argument("--full",action="store_true")
    opts=parser.parse_args()
    constants()
    data=[]
    for q in PARAMETERS:
        data.extend(rows(q))
        for d in OFFSETS:
            high_checks(d,q,12)
            counts=[check_paths(d,q,m,15 if opts.full else 11) for m in (False,True)]
            print("q",q,"offset",d,"gate counts",counts,flush=True)
    if opts.write:
        with opts.write.open("x",encoding="ascii",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(FIELDS)
            w.writerows(data)
    else:
        with (HERE/"rate81.csv").open(encoding="ascii",newline="") as f:
            actual=list(csv.reader(f))
        assert actual[0]==list(FIELDS) and [tuple(map(int,r)) for r in actual[1:]]==data
    print(len(data),"arithmetic cells and 648 CRT targets checked.")


if __name__=="__main__":
    main()
