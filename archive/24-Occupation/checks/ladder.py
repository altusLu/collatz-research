"""Exact word, first-record and mod-4 checks for (699)-(730)."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd

from occupation import step
from rate import first_drop


SCORE=(75,2,2,24)
CASES=[
    (1,1,2,1,0,0,4,-1,0,0),
    (5,1,3,1,1,0,79,-1,0,0),
    (5,19,5,3,1,2,127,1,1,19),
    (5,23,5,3,0,1,32,1,1,23),
    (5,187,27,17,4,11,588,1,7,187),
    (7237,125,868,443,201,219,21227,-1,0,0),
    (7237,119,804,402,208,208,21368,1,1,523),
    (-1,1,1,1,0,0,2,1,1,1),
    (-1,5,3,2,0,1,28,1,1,5),
    (-1,17,11,7,2,2,212,1,4,17),
]


def first_one(x):
    t=0
    while x!=1:
        x=step(x,1)
        t+=1
        assert t<4096
    return t


def orbit_ring(d,v):
    s=[]
    while v not in s:
        s.append(v)
        v=step(v,d)
        assert len(s)<5000
    return s[s.index(v):]


def sign(odd,length,w):
    # Largest exponent h with 2^h <= 3^(128*odd) is computed exactly.
    assert 0<=w<=75*length
    left=pow(3,128*odd)
    right=1<<(128*length-w)
    assert left!=right
    return 1 if left>right else -1


def phases(r):
    # All prefixes of all cyclic rotations, using exact integer bit lengths.
    n=len(r)
    floor=[pow(3,128*i).bit_length()-1 for i in range(1+sum(x%2 for x in r))]
    out=[]
    for i,x in enumerate(r):
        a=w=0
        for j,y in enumerate(r[i:]+r[:i],1):
            a+=y%2
            w+=SCORE[y%4]
            if floor[a]<128*j-w:
                break
        else:
            out.append(x)
    return out


def cycles_and_matrix():
    assert max((first_one(x),x) for x in range(1,129))==(75,97)
    assert (1+F(1,3*62))**128<2
    assert (1+F(1,3*31))**64<2
    assert F(62,2**48)<F(221,10**15)
    for d,low,n,a,u,v,sc,drift,count,first in CASES:
        r=orbit_ring(d,low)
        assert min(r)==low and len(r)==n
        assert sum(x%2 for x in r)==a
        assert (r.count(low),sum(x%4==0 for x in r),sum(x%4==3 for x in r))==(1,u,v)
        assert sum(SCORE[x%4] for x in r)==sc==2*n+73*u+22*v
        if d>0:
            assert u==sum(x%2==step(x,d)%2==0 for x in r)
            assert v==sum(x%2==step(x,d)%2==1 for x in r)
        assert drift==sign(a,n,sc)
        passes=phases(r)
        assert len(passes)==count and min(passes,default=0)==first
        if d>1:
            assert all(gcd(x,d)==1 and x%3 for x in r)
    assert [min(orbit_ring(d,1)) for d in (1,5,7237,-1)]==[1,1,125,1]
    assert first_fail(523,1,SCORE,100)==(6,3,107,221)
    # Componentwise upper bounds for the four transfer entries.
    entries=[99285053,98308675,101046174,101347575]
    for i,(cap,cost) in enumerate(zip(entries,[53,126,126,104])):
        target=3**(128*(i//2))*10**(8*5120)
        assert (cap-1)**5120<<cost<target<cap**5120<<cost
    ratio=F(102437,100000)
    a,b,c,d=(F(u,2*10**8) for u in entries)
    assert max(a+b*ratio,c/ratio+d)<F(19999,20000)
    assert 2*19999**14000<20000**14000
    assert 53*1800>=18*5120 and 2026*20000*2<1000*2**18
    assert F(1,387)<F(69,100)/256
    print("10 exact rings, 804/868 phases and the two-row matrix bound passed.")


def first_fail(x,d,score,n):
    a=w=0
    for j in range(1,n+1):
        w+=score[x%4]
        a+=x%2
        x=step(x,d)
        if sign(a,j,w)<0:
            return j,a,w,x


def predecessors(x):
    yield 2*x
    if x%3==2:
        yield (2*x-1)//3


@lru_cache(None)
def total(y,n):
    if n==0:
        return 1
    return sum((1+2*(x%2))*total(x,n-1) for x in predecessors(y))


def first_up(y,n):
    # Unnormalised slope mass, a first upward crossing, and no crossing.
    q=[(y,1)]
    h=0
    for j in range(1,n+1):
        next_q=[]
        for z,A in q:
            for x in predecessors(z):
                k=A*(1+2*(x%2))
                if k>1<<j:
                    assert x<y
                    h+=k*total(x,n-j)
                else:
                    next_q.append((x,k))
        q=next_q
    assert total(y,n)==h+sum(k for x,k in q)


def ladder():
    for n in range(1,13):
        valid=Counter()
        for bits in product((0,1),repeat=n):
            k=1
            record=F(1)
            count=0
            D=0
            for j,e in enumerate(bits,1):
                D=D*2+e*k
                k*=1+2*e
                A=F(k,1<<j)
                last=A>record
                if last:
                    record=A
                    count+=1
            assert last==all(3**sum(bits[n-i:])>1<<i for i in range(1,n+1))
            if not last:
                continue
            assert 3*D<=n*k
            y=(D*pow(1<<n,-1,k))%k or k
            valid[count,y,k]+=1
        for y in range(1,129):
            first_up(y,n)
            for c in range(1,n+1):
                K=sum(valid.get((c,(y-1)%3**a+1,3**a),0) for a in range(1,n+1))
                assert 3*K<=(n+1)*(3+n)
        x=3*(1<<n)-1
        for j in range(n):
            assert x&1
            x=step(x,1)
        assert x==3**(n+1)-1
    print("Reverse first-crossing decomposition checked to 12 steps.")


def congruence_words(r,sharp):
    # Precompute the acceptable congruence classes once, expanding the
    # numerator of R over the common denominator 2^r.
    acc={0:[],1:[]}
    for end in (0,1):
        current=[(0,1,0,end)]
        for j in range(1,r+1):
            after=[]
            for D,A,w,next_bit in current:
                for e in (0,1):
                    a=A*(3 if e else 1)
                    extra=((75,2),(2,24))[e][next_bit] if sharp else 1
                    if a**128 < 1<<(128*j-w-extra):
                        after.append((2*D+e*A,a,w+extra,e))
            current=after
        for D,A,w,last in current:
            res=(D*pow(1<<r,-1,A))%A
            acc[end].append((res,A,D))
    return acc


def back_paths(y,r,sharp):
    # Independent backward tree, using actual integers modulo four.
    q=[(y,1,0)]
    for t in range(1,r+1):
        nxt=[]
        for u,a,w in q:
            for z in predecessors(u):
                m=a*(3 if z&1 else 1)
                s=w+(SCORE[z%4] if sharp else 1)
                if m**128<1<<(128*t-s):
                    nxt.append((z,m,s))
        q=nxt
    return {x for x,_,_ in q}


@lru_cache(None)
def stop(x,sharp):
    if not sharp:
        return not first_drop(x,1,128,False)
    if x<=128:
        return True
    a=w=0
    for i in range(1,(x-1).bit_length()+1):
        w+=SCORE[x%4]
        a+=x%2
        x=step(x,1)
        if sign(a,i,w)<0:
            return False
        if x<=128:
            break
    return True


def record_split(b,n,sharp):
    # Compare the suffix test and the cut at the first stopped vertex.
    paths=[(b,)]
    for _ in range(n):
        paths=[(x,)+p for p in paths for x in predecessors(p[0])]
    sources=set()
    for path in paths:
        t=next(i for i,x in enumerate(path) if stop(x,sharp))
        a=w=0
        for k,x in enumerate(path[n-1:t-1 if t else None:-1],1):
            if t==n:
                break
            a+=x%2
            w+=SCORE[x%4] if sharp else 1
            if sign(a,k,w)>0:
                break
        else:
            sources.add(path[0])
        if t==n:
            sources.add(path[0])
    assert sources==back_paths(b,n,sharp)


def weights():
    for r in range(1,12):
        normal=congruence_words(r,False)
        marked=congruence_words(r,True)
        for b in range(129,260):
            sets=[]
            for sharp,G in ((False,normal),(True,marked)):
                expected=set()
                for res,A,D in G[b%2]:
                    if b%A!=res:
                        continue
                    x,rem=divmod((b<<r)-D,A)
                    assert not rem and x>0
                    expected.add(x)
                assert expected==back_paths(b,r,sharp)
                sets.append(expected)
                if stop(b,sharp):
                    record_split(b,r,sharp)
            assert sets[1]<=sets[0]
    print("Finite reverse harmonics agree with actual predecessors and stopped records.")


if __name__=="__main__":
    cycles_and_matrix()
    ladder()
    weights()
