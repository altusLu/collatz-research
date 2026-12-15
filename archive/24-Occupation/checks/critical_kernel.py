"""Check the integer filters, trit identity and first-hit moment recurrences with finite words."""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import sys


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def trits(r,marks=()):
    # Marks are one-based and read from the target in reverse order.
    assert all(1<=i<=r for i in marks)
    # The highest-trit equality in (841), using signed inputs in a full
    # period separately from an enumeration of the binary words.
    for L in sorted({0,1,r//2,r}):
        signed=Counter()
        for b in range(1,3*2**r+1):
            z=b
            walk=[0]
            a=0
            for _ in range(r):
                a+=z%2
                walk.append(2*a-len(walk))
                z=step(z)
            if walk[-1]-min(walk)<=L:
                sign=1
                for i in marks:
                    sign*=walk[r-i+1]-walk[r-i]
                signed[(a,z%3**(a+1))]+=(3*(b%3==2)-1)*sign
        masses=Counter()
        for word in product((0,1),repeat=r):
            a=B=0
            for j,e in enumerate(word,1):
                B=2*B+e*3**a
                a+=e
                if 2*a-j>L:
                    break
            else:
                mod=3**(a+1)
                sign=1
                for i in marks:
                    sign*=2*word[i-1]-1
                masses[a,B*pow(2,-r,mod)%mod]+=sign
        raw=Counter()
        all_trits=Counter()
        for (a,z),v in masses.items():
            p=3**a
            shift=2*p*pow(2,-r,3*p)
            raw[a,(z+shift)%(3*p)]+=3*v
            for t in range(3):
                raw[a,(z+t*p)%(3*p)]-=v
                all_trits[a,(z+t*p)%(3*p)]-=v
            all_trits[a,z]+=3*v
        assert raw==signed
        assert sum(map(abs,all_trits.values()))==sum(map(abs,raw.values()))


def reflection(n=42):
    for u in range(9):
        v=Counter({u:1})
        for j in range(n+1):
            def p(k):
                return comb(j,(j+k)//2) if abs(k)<=j and (j+k)%2==0 else 0
            assert sum(v.values())==sum(p(k) for k in range(-u,u+2))
            for t in range(j+u+3):
                assert v[t]==p(t-u)-p(t+u+2)
            assert sum((t+1)*w for t,w in v.items())==(u+1)*2**j
            v=Counter({t:v[t-1]+v[t+1] for t in range(j+u+2)})


def hit(b,n):
    # Enumerate without a walk constraint. State consists of the integer,
    # sum, highest reverse prefix, and first index attaining it.
    rows=[[(b,0,0,0)]]
    for j in range(1,n+1):
        out=[]
        for x,s,v,k in rows[-1]:
            if 2*x!=b:
                out.append((2*x,s-1,v,k))
            if x%3==2 and (2*x-1)//3!=b:
                out.append(((2*x-1)//3,s+1,max(v,s+1),j if s>=v else k))
        rows.append(out)
    return rows


def check_layers(n,mod=None):
    groups=hit(1,n)
    cnt=Counter()
    safe=defaultdict(dict)
    cache={}
    def inv(x):
        return pow(x,-1,mod) if mod else F(1,x)
    def same(v,w):
        return (v-w)%mod==0 if mod else v==w
    def total(y,r):
        if (y,r) not in cache:
            cache[y,r]=sum(inv(x) for x,_,v,_ in hit(y,r)[-1] if v==0)
        return cache[y,r]
    for i,row in enumerate(groups):
        mass=Counter()
        signed=Counter()
        for x,s,v,k in row:
            cnt[i,v]+=1
            if v and k==i:
                safe[v][x]=i
            a=inv(x)
            mass[v]+=a
            signed[v]+=a*s
        old=0
        for h in range(max(mass)+2):
            val=sum((h+1)*mass[j]-signed[j] for j in range(h+1))
            above=sum(mass[j] for j in range(h+1))+h*mass[h]-signed[h]
            assert same(val-old,above)
            old=val
            if h>0:
                alt=sum(total(y,i-j) for y,j in safe[h].items())
                assert same(alt,mass[h])
    return cnt


def mini_filter(n=14):
    # Short surrogate for the length constants in (863). The full values
    # are tested separately by exact inequalities, not by extrapolation.
    cap=lambda j:max(3,(j+3)//4)
    def bad(w):
        n=len(w)
        A=[0]
        for t in w:
            A.append(A[-1]+t)
        def fails(l):
            return 3**(16*(A[n]-A[n-l]))>=2**(15*l)
        return [l for l in range(cap(n),n+1) if fails(l)] or ([n] if fails(n) else [])
    good=[()]
    for j in range(1,n+1):
        tmp=[]
        for w in good:
            for e in (0,1):
                v=w+(e,)
                fail=bad(v)
                if fail:
                    assert fail[0]<2*cap(j)
                else:
                    tmp.append(v)
                    for pad in (1,5):
                        assert not bad((0,)*pad+v)
        good=tmp
    assert good
    # theta^32 = 2 * (2+sqrt(3))^16 / 4^16.
    assert 2*((2+F(17321,10000))/4)**16<F(99,100)**32
    assert 17321**2>3*10**8
    assert 64*F(99,100)**2048*(2048*100+9900)<F(1,50)
    assert 25**16<2*24**16
    assert 3**5<2**8
    assert 16384+2047<=16383+16383//5


if __name__=="__main__":
    if not __debug__:
        sys.exit("Run without -O.")
    for r in range(1,12):
        trits(r)
        if r<=9:
            for i in range(1,r+1):
                trits(r,(i,))
            if r>=2:
                trits(r,(1,r))
    reflection()
    mini_filter()
    check_layers(22)
    layers=check_layers(47,2**61-1)
    assert any(h>0 for j,h in layers)
    print("Signed trits to 11, every single mark and paired ends to 9, reflection to 42, first-hit identities to 47 and local slope tests passed.")
