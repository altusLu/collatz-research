"""Exact rational and modular checks for the symmetry comparison. Python 3.9+."""
from fractions import Fraction
from functools import lru_cache
from math import log2
import csv

def step(x, A):
    return (3*x+A)//2 if x%2 else x//2

def back(z,x,A):
    return 2*z if x%2 else (2*z-A)/3

def compute(A):
    cache = {}
    def omega(n):
        word,seen = [],{}
        x=n
        while x not in seen and x not in cache:
            assert len(word)<50000
            seen[x]=len(word)
            word.append(x)
            x=step(x,A)
        if x in cache:
            z,root=cache[x]
        else:
            cycle=word[seen[x]:]
            # On the complementary word the affine map is (a*y+b)/2**p.
            root=min(cycle)
            a,b=1,0
            for i,u in enumerate(cycle):
                if u%2==0:
                    a,b=3*a,3*b+(A<<i)
            z=Fraction(b,(1<<len(cycle))-a)
            cache[x]=(z,root)
        for u in reversed(word):
            z=back(z,u,A)
            assert z.denominator%2 and z.numerator%2==1-u%2
            if u in cache: assert cache[u]==(z,root)
            cache[u]=z,root
        return cache[n]
    return omega

@lru_cache(maxsize=None)
def invpow(k,b):
    return pow(pow(2,k,b),-1,b)

def height(y,k):
    a,b=y.numerator,y.denominator
    if b==1 and abs(a).bit_length()<k: return abs(a)
    t=(-a*invpow(k,b))%b
    z=(a+(t<<k))//b % (1<<k)
    assert (z*b-a)%(1<<k)==0
    return min(z,(1<<k)-z)

def D_small(n):
    d=0
    for _ in range(50000):
        if n<=2:return d
        d+=n%2==0
        n=step(n,1)
    raise RuntimeError("time limit in the finite check")

def prefix_word(n,A,j):
    r=0
    for i in range(j):
        r|=(n%2)<<i
        n=step(n,A)
    return r

def main():
    omega11=compute(11)
    with open('small_odd.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['u','cycle_min','numerator','denominator','size'])
        for u in range(-1,34,2):
            z,c=omega11(u)
            C=abs(z.numerator)+z.denominator
            assert C<(1<<25)
            assert (z.denominator==1)==(u==11)
            if u==11: assert z==22
            out.writerow([u,c,z.numerator,z.denominator,C])
    with open('prefix.csv') as f:
        expected={(int(r['A']),int(r['L'])):r for r in csv.DictReader(f)}
    total=0
    with open('height.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['A','L','n_high','B','opposite_disagreement','max_U_low','min_U_high'])
        for A in [1,11,-1]:
            omega=omega11 if A==11 else compute(A)
            for L in range(10,min(16,max(k[1] for k in expected))+1):
                d,k=8*L,1024*L*L
                q=1<<(L//2)
                count=[0]*q
                mx,mn=None,None
                for n in range(1,(1<<L)+1):
                    z,c=omega(n)
                    assert (c==1 or c==5 or c==17) if A==-1 else True
                    if A==-1:
                        b=z.denominator
                        while b%3==0:b//=3
                        high=b!=1
                        assert high==(c!=1)
                    else:
                        h=height(z*3**d,k)
                        high=h>1<<(k//8)
                        assert high==(n%A!=0 or D_small(n//A)>d)
                        U=log2(h+1)/k
                        if high:mn=min(1 if mn is None else mn,U)
                        else:
                            assert h<=1<<(40*L+6)
                            mx=max(0 if mx is None else mx,U)
                    count[prefix_word(n,A,L//2)]+=int(high)
                R=(1<<L)//q
                B=sum(x*(R-x) for x in count)/(R*R*q)
                opposite=2*sum(x*(R-count[-i-1]) for i,x in enumerate(count))/(R*R*q)
                row=expected[A,L]
                assert int(row['high_count'])==sum(count)
                assert abs(B-float(row['B']))<1e-12
                assert abs(opposite-float(row['opposite_disagreement']))<1e-12
                out.writerow([A,L,sum(count),B,opposite,mx,mn])
                total+=1<<L
    print('18 exceptional odd numbers checked. Total (A,L,n) cases =',total)
if __name__=='__main__': main()
