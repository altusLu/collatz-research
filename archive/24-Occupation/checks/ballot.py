"""Exact integer checks for the ballot estimates, residue carry, and inverse-power envelope."""
from fractions import Fraction as F
from math import comb
from itertools import product

from cycles import ln_interval
from occupation import step

K=1024
G=7
SCALE=1<<112
BASE=1<<48


def counts(q):
    a,b=ln_interval(2)
    c,d=ln_interval(3)
    low=F(q-1,q)*a/d
    high=F(q-1,q)*b/c
    assert low>F(5,8)
    assert F(4,3)**8*F(3,5)**5<F(97,100)**8
    N=[1]
    cut=[0]
    row=[1]
    for j in range(1,K+2):
        u=j*low
        k=u.numerator//u.denominator+1
        assert k-1<u<=j*high<k
        cut.append(k)
        row=[0]*k+[row[i-1]+(row[i] if i<j else 0) for i in range(k,j+1)]
        N.append(sum(row))
        assert N[-2]<=N[-1]<=2*N[-2]
        assert N[j]*100**j<=194**j
    # The recurrence is independent of the path-by-path dynamic program.
    C=[0]
    for j in range(1,161):
        C.append(sum(comb(j,i) for i in range(cut[j],j+1)))
        assert j*N[j]==sum(C[t]*N[j-t] for t in range(1,j+1))
    return N,cut


def envelope(v,N):
    i,r=divmod(v,3)
    n=r
    while i:
        bit=i&-i
        k=bit.bit_length()-1
        n=min(2*N[k+1],2*N[k]+n)
        i-=bit
    return n


def upper(N,R=BASE):
    # Round upwards separately on each of the integration subintervals.
    total=0
    v=0
    for j in range(-1,K):
        count=1 if j<0 else 1<<min(G,j)
        length=3<<max(0,j-G)
        for i in range(count):
            old=v
            v+=length
            n=envelope(v,N)
            den=(R+old)*(R+v)
            total+=(n*length*SCALE+den-1)//den
        assert v==3<<(j+1)
    return F(total,SCALE)+F(4,3)*F(97,100)**(K+1)*F(100,3)


def carry_and_extensions(cut,N):
    # Run all four systems on the same lengths, keeping the true post-boundary bits.
    for n in range(1,14):
        for d in (1,-1,5,7237):
            seen=set()
            passed=0
            for x in range(1,2**n+1):
                y=x
                a=B=w=0
                good=True
                for i in range(n):
                    e=y&1
                    w=2*w+e
                    if e:
                        B=3*B+(1<<i)
                        a+=1
                    y=step(y,d)
                    good &= a>=cut[i+1]
                assert w not in seen
                seen.add(w)
                assert (1<<n)*y==3**a*x+d*B
                if not good:
                    continue
                passed+=1
                Q=3**a
                h=4
                L=Q*3**h
                U=(d*B*pow(1<<n,-1,L))%L
                top,r=divmod(U,Q)
                delta=(d*B-r*(1<<n))//(Q<<n)+1
                assert y==r+delta*Q
                assert (x-((delta-top)<<n))%3**h==0
                if d==1:
                    assert delta==int((r<<n)<=B)
                for t in range(4):
                    z=y
                    b=(r+delta*Q)%(1<<t)
                    for _ in range(t):
                        assert z%2==b%2
                        b=step(b,d)
                        z=step(z,d)
            assert passed==N[n]
        assert len(seen)==1<<n
    for n in range(1,12):
        passed=0
        for bits in product((0,1),repeat=n):
            for j in range(1,n+1):
                if sum(bits[:j])<cut[j]:
                    break
            else:
                passed+=1
        assert passed==N[n]


def test_envelope(N,cut):
    # Check all translated short intervals against the recursively constructed majorant.
    limit=1<<11
    arr=[0]
    for x in range(1,limit+1):
        y=x
        a=0
        for j in range(1,12):
            a+=y%2
            if a<cut[j]:
                break
            y=step(y,1)
        else:
            arr.append(arr[-1]+int(x%3!=0))
            continue
        arr.append(arr[-1])
    previous=0
    for k in range(1,limit+1):
        count=envelope(k,N)
        assert previous<=count<=previous+1
        assert all(arr[i]-arr[i-k]<=count for i in range(k,limit+1))
        previous=count


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    for q,n48,bound in [(128,1088406634530,40389),(65536,995657382851,33809)]:
        N,cut=counts(q)
        assert N[48]==n48
        M=upper(N)
        assert M<F(bound,10**6)
        carry_and_extensions(cut,N)
        test_envelope(N,cut)
        print("q",q,"N_48",N[48],"reciprocal upper (ceil 1e-9)",
              (M.numerator*10**9+M.denominator-1)//M.denominator)


if __name__=="__main__":
    main()
