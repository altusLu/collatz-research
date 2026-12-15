"""Finite checks of the two-scale selection argument, with actual errors."""
from math import log2,ceil,floor,sqrt
import csv

def params(L,m):
    ds=L-m
    return [(t, ds+(3**t).bit_length()) for t in range(1,L)
            if L//2<=ds+(3**t).bit_length()<=L-m//2]

def odd(n,j,A):
    count=0
    for i in range(j):
        count+=n&1
        n=(3*n+A)//2 if n%2 else n//2
    return count

def tables(L):
    d=[0]*((1<<L)+1)
    b=bytearray(1+(1<<L))
    for n in range(2,1+(1<<L)):
        x=n
        if n>2:
            ev=0
            for _ in range(5000):
                if x<n:break
                ev+=1-x%2
                x=(3*x+1)//2 if x%2 else x//2
            assert x<n
            d[n]=ev+d[x]
        x=n
        for _ in range(5000):
            if x<n or x in (5,17):break
            x=(3*x-1)//2 if x%2 else x//2
        assert x<n or x in (5,17)
        b[n]=1 if x in (5,17) else b[x]
    return d,b

def check(L,m,tj,table,rate,out):
    N=1<<L;K=1<<m; J=L//2; k=m//2
    w=ceil(sqrt(L)/4)
    def data(X,depth,label):
        flag=bytearray([0])+bytearray(e>rate*label if rate else e for e in table[1:X+1])
        R=X>>depth
        p=[sum(flag[a+1::1<<depth])/R for a in range(1<<depth)]
        return flag,p,sum(flag)/X,sum(x*(1-x) for x in p)/len(p)
    bl,p,dl,B=data(N,J,L)
    bm,q,dm,C=data(K,k,m)
    lost=0; hits=0; exact=0
    maxj=tj[-1][1]
    masks=[0]*(1<<maxj)
    for t,j in tj:
        g=3**t
        assert 1<<(j-1)<g*(1<<(L-m))<=1<<j
        for a in range(1,(1<<j)+1):
            r=t-odd(a,j,1 if rate else -1)
            if r<0 or r>=w or masks[a-1]&(1<<r):continue
            for v in range(a-1,1<<maxj,1<<j):
                assert not masks[v]&(1<<r)
                masks[v]|=1<<r
            assert (1<<(L-j))%(1<<k)==0 and g%2
            # Summing over every completion also tests exact projected means.
            s=0
            for n in range(a,N+1,1<<j):
                y=(g*n+(1<<j)-1)>>j
                assert 1<=y<=K
                hits+=1
                lost+=bl[n] and not bm[y]
                s+=q[(y-1)%len(q)]
            assert s==dm*(1<<(L-j))
            exact+=1
    missed=1-hits/(w*N)
    rhs=B+missed+lost/(w*N)+2*len(tj)*C/w
    assert dl*(1-dm)<=rhs+1e-12
    out.writerow([L,m,rate or 'minus_basin',w,len(tj),exact,1-missed,lost/(w*N),dl*(1-dm),rhs])

def geometry():
    # Large-scale integer index checks only. No simulation of 2^L integers.
    with open('geometry.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['L','m','t_start','t_end','j_start','j_end','prefix_margin','suffix_margin','threshold_margin','eligible'])
        for L in [2000000,5000000,8000000,10000000]:
            for numer in [886,890,894]:
                m=numer*L//1000; ds=L-m
                t0=ds/(2-log2(3)); a=floor(t0)-ceil(10*sqrt(L)); b=ceil(t0)+ceil(10*sqrt(L))
                j0=ds+(3**a).bit_length();j1=ds+(3**b).bit_length()
                h=8*ds-j1+b
                ok=j0>=L//2 and L-j1>=m//2 and h>0
                if L>=5000000: assert ok
                assert a-j0/2 <= -2*sqrt(L) and b-j1/2>=2*sqrt(L)-1
                out.writerow([L,m,a,b,j0,j1,j0-L//2,L-j1-m//2,h,int(ok)])
if __name__=='__main__':
    d,b=tables(20)
    checks=0
    with open('transport.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['L','m','rate_or_label','w','num_t','chosen_prefixes','coverage','measured_loss','lhs','finite_rhs'])
        for L in range(10,21):
            m=89*L//100
            tj=params(L,m)
            if not tj:continue
            for table,rate in [(d,4),(d,8),(b,0)]:
                check(L,m,tj,table,rate,out)
                checks+=1
    geometry()
    print(checks,'finite inequalities checked. 12 large index windows measured.')
