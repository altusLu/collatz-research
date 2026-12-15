"""Exact finite checks for the balanced contraction, compression and signed potential."""
from collections import Counter
from math import log, log2
import sys


def step(x):
    return (3*x+1)//2 if x&1 else x//2


def score(x):
    return (-1,0,0,1)[x%4]


def cutoff(x):
    # Largest k with 3*4^k <= (6*x-2)*3^k.
    u,v,k=3,6*x-2,0
    while 4*u<=3*v:
        u*=4
        v*=3
        k+=1
    return 2*k


def member(x):
    s=0
    for _ in range(cutoff(x)):
        s+=2*(x%2)-1
        if s<=0:
            return False
        x=step(x)
    return True


def word_check(m=8):
    counts=Counter()
    for x in range(1,2**(2*m)+1):
        s,y,irred=0,x,True
        for i in range(1,2*m+1):
            s+=2*(y%2)-1
            y=step(y)
            if s<0:
                break
            if s:
                continue
            k=i//2
            q,r=4**k,3**k
            assert q*(y-1)<=r*(x-1)
            if irred:
                assert 6*q*y<=3*q+(6*x-2)*r
                assert 3*q<=(6*x-2)*r
            if i==2*m:
                counts[irred]+=1
            irred=False
    from math import comb
    assert counts[True]==comb(2*m-2,m-1)//m
    assert sum(counts.values())==comb(2*m,m)//(m+1)


def verify(s=16):
    limit=1<<s
    found,edges,changes=set(),{},Counter()
    # Use the full forward trajectory as a reference, independent of (752).
    for start in range(1,limit+1):
        z=[start]
        h=[0]
        while z[-1]!=1:
            h.append(h[-1]+2*(z[-1]&1)-1)
            z.append(step(z[-1]))
            assert len(z)<5000
        end=len(z)-1
        low=h[-1]
        positive=[]
        gs=[0]*len(h)
        for i in range(end-1,-1,-1):
            if low>h[i]:
                positive.append(i)
            low=min(low,h[i])
            gs[i]=h[i]-low
            a,b=z[i],z[i+1]
            assert gs[i]==max(0,gs[i+1]-2*(a%2)+1)
            assert score(a)+gs[i]+a%2-gs[i+1]-b%2==int(bool(positive) and positive[-1]==i)
        positive.reverse()
        active=set(positive)
        ok=0 in active
        assert member(start)==ok
        assert (1<<gs[0])<=start
        assert len(positive)==h[-1]-min(h)
        assert h[-1]==len(positive)-gs[0]
        assert sum(map(score,z[:-1]))+gs[0]+start%2-1==len(positive)
        psi=positive[0] if positive else end
        assert z[psi]<=start and 4**psi<=(4*start)**2*3**psi
        assert h[psi]==low
        # The upper estimate in (757) is checked again with integer powers.
        v=len(positive)
        # (4/3)^H >= 3^V (4/3)^log2(x); equality possible for powers of 2.
        shift=end-log(3)/log(4/3)*v
        assert log2(start)-1e-11<=shift<=(log2(start)+1)/(1-log2(3)/2)+1e-11
        assert 4**end<=4*start*start*3**(end+v)
        for l in {0,v//2,v,max(0,v-1),v+1}:
            n=8*(s+l+2)
            first=min(h[:n+1])
            last=min(h[n:n+2]) if n<end else h[end]
            assert (last-first>l)==(v>l)
        if not ok:
            continue
        found.add(start)
        assert start%4==3 and start>=27
        j=positive[1] if len(positive)>=2 else end
        assert j%2==1 and h[j]==1 and min(h[1:j+1])==1
        k=(j-1)//2
        y=z[j]
        edges[start]=(y,k)
        if y==1:
            changes['end']+=1
            continue
        assert y%4==3
        u,v=(start+1)//4,(y+1)//4
        den=2*4**k
        err=v*den-3**(k+1)*u
        assert 0<=err<den
        if k:
            assert den<=8*err and err<=4**k-3**k
        if k==0:
            assert u%2==0 and 2*v==3*u
        elif k==1:
            assert u%8==7 and 8*v==9*u+1
        else:
            assert v<u
        changes[min(2,k)]+=1
    assert 27 in found and edges[55]==(47,2)
    assert changes['end'] and changes[0] and changes[1] and changes[2]
    assert member(27) and not member(1) and not member(2)
    assert [step(1),step(2)]==[2,1]
    parents=set()
    for x,(y,k) in edges.items():
        if y>1 and k<2:
            assert y not in parents
            parents.add(y)
    print("Critical compression through",limit,"starts.",len(found),"active.",dict(changes))


if __name__=="__main__":
    if not __debug__:
        sys.exit("Run without -O.")
    word_check()
    verify()
