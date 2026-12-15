"""Exact shortcut arithmetic. No floating point in paths or time comparisons."""
from math import isqrt
from functools import lru_cache

def T(x):
    return (3*x+1)//2 if x&1 else x//2


B=12
JUMPS=[]
for bits in range(B+1):
    row=[]
    for r in range(1<<bits):
        z,a=r,0
        for _ in range(bits):
            a+=z&1
            z=T(z)
        row.append((3**a,z,a))
    JUMPS.append(row)
BLOCK=JUMPS[B]
MASK=(1<<B)-1


def prefix(x,k):
    a=0
    while k>=B:
        m,c,b=BLOCK[x&MASK]
        a+=b
        x=(x>>B)*m+c
        k-=B
    m,c,b=JUMPS[k][x&((1<<k)-1)]
    return (x>>k)*m+c,a+b


@lru_cache(None)
def short(x):
    assert 1<=x<=MASK
    k=0
    points=[]
    while x!=1:
        if k and k%B==0:
            points.append(x)
        x=T(x)
        k+=1
        if k>10000:
            raise ArithmeticError('small clock cap')
    if k and k%B==0:
        points.append(x)
    return k,tuple(points)


def track(x):
    # x >= 2^B cannot reach 1 in fewer than B steps.
    marks=[x]
    for _ in range(10000):
        if x<=MASK:
            r,small=short(x)
            length=B*(len(marks)-1)+r
            marks.extend(small)
            return length,marks
        m,c,_=BLOCK[x&MASK]
        x=(x>>B)*m+c
        marks.append(x)
    raise ArithmeticError('Unresolved trajectory: no observations discarded')


def point(marks,i):
    q,r=divmod(i,B)
    z=marks[q]
    if not r:
        return z
    m,c,_=JUMPS[r][z&((1<<r)-1)]
    return (z>>r)*m+c


def meet(a,b):
    """Relative first asynchronous window, saved steps, first synchronized time or -1."""
    (u,A),(v,C)=(a,b) if a[0]<=b[0] else (b,a)
    d=v-u
    if u:
        lo,hi=-1,u
        while lo+1<hi:
            i=(lo+hi)//2
            if point(A,i)==point(C,i+d):
                hi=i
            else:
                lo=i
        tau=hi+d
    else:
        tau=0 if v==0 else max(1,v-1)
    sync=tau if not d else (-1 if d&1 else v-1)
    return tau,v-tau,sync


def beta_floor(L):
    # t <= 2L/log2(4/3) iff 4^t <= 4^L 3^t.
    lo,hi=0,5*L+1
    while lo+1<hi:
        mid=(lo+hi)//2
        if 4**mid <= (3**mid)<<(2*L):
            lo=mid
        else:
            hi=mid
    return lo


def config(L):
    s=isqrt(L)
    k=13*L//25+s
    return k,1<<k,1<<(L-k),3**s,beta_floor(L)


def match_count(rng,k,a,inv):
    # Each set of a odd positions defines one residue.
    pos=sorted(rng.sample(range(k),a))
    r=-sum(inv[i]<<p for i,p in enumerate(pos))
    return 1+((r-1)&((1<<k)-1))
