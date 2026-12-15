"""Finish the high-path estimate with directed integer rounding, no float comparisons."""
from fractions import Fraction as F
import csv
from math import log
D=10**30
W=1<<62
panels=128
with open('grid.csv') as f:
    c={int(t['k']):int(t['survival_ceiling_units']) for t in csv.DictReader(f)}
assert set(c)==set(range(1,716)) and c[1]==W//2

def up(a,b):
    assert a>=0 and b>0
    return (a*D+b-1)//b
def roundF(r):
    return up(r.numerator,r.denominator)
def show(n):
    return str(n//D)+'.'+str(n%D).zfill(30)

def panels_bound(first,K):
    total=0
    with open(f'panels_{first}.csv','w',newline='') as file:
        out=csv.writer(file)
        out.writerow(['exponent','block_ceiling','cumulative_ceiling'])
        for m in range(first,K,2):
            x=1<<m
            step=3*(x//panels)
            old=0
            block=0
            for i in range(1,panels+1):
                # Truncate at k=m-7,...,m. A length 3*2**k covers
                # exactly one start for each k-bit word and signed residue 2.
                U=min(((i+(1<<h)-1)>>h)*(1<<(m-7+h))*c[m-7+h] for h in range(8))
                # Cost <= 3/(2*x-7) times threshold fraction.
                assert U>=old
                block+=up(3*(U-old),W*(2*(x+(i-1)*step)-7))
                old=U
            total+=block
            out.writerow([m,show(block),show(total)])
        assert m+2==K
    return total

b=F(977,500)
beta=b/2
assert 3**39 < b**64
assert F(64,25)**64/F(39,25)**39 < b**64
def complete(first,K):
    assert K<=715
    Y=1<<first
    tail=F(3,2)/(1-F(7,2*Y))*(6*beta**(K+1)/(1-beta)+F(2*(K+2),1<<K))
    end=F(7,Y-7)+F(K,3*Y-1)
    p=panels_bound(first,K)
    tot=p+roundF(tail)+roundF(end)
    print('floor 2^', first, 'depth', K)
    print('panels',show(p))
    print('tail  ',show(roundF(tail)))
    print('end   ',show(roundF(end)))
    print('total ',show(tot))
    return F(tot,D)

u71=complete(71,715)
u64=complete(64,714)
assert u71<F(24159,10**6) and u64<F(33409,10**6)

# Trivial sharp witness gaps checked using ln(1+t)>=t/(1+t).
for a,d in [(16,15),(9,8),(2187,2048)]:
    assert F(a-d,a)>F(6,100)
    print(a,d,log(a/d))

# Exact low-start census. The odd count, shortcut length, hit5 flag and
# normalized residue all refer to the first hit of 1.
def low_check(cap):
    results=[None,(0,0,False)]
    mx=F(1);witness=1; count=1
    for n in range(2,cap):
        x=n
        k=h=0
        hit=False
        while x>=n:
            assert k<10000
            hit |= x==5
            h+=x%2
            k+=1
            x=(3*x+1)//2 if x%2 else x//2
        t,s,v=results[x]
        k+=t; h+=s; hit|=v
        results.append((k,h,hit))
        if not hit:
            count+=1
            f=F(1<<k,n*3**h)
            if f>mx:
                mx=f;witness=n
    dur,w=max((k,n) for n,(k,h,f) in enumerate(results[1:],1))
    print('maximum shortcut first passage <2^20',dur,'witness',w)
    assert dur<1000
    print('no-5 low starts',count,'maximum product',mx,'first maximum',witness)
    assert mx==F(64,63) and witness==21
    return mx
mx=low_check(1<<20)
gate=F(3,50)
K=1<<17
window=F(K,3*(1<<20))+(mx-1)
print("unconditional finite-window ceiling without 5",window,float(window))
assert window<gate
# Check minus trajectories from 85, 5 and 17. 2(t-1)/(t+1) <= ln t for t>=1.
for start in [85,5,17]:
    x=start
    path=[]
    while x!=1 and x not in path:
        assert len(path)<1000
        path.append(x)
        x=(3*x-1)//2 if x%2 else x//2
    assert x==(1 if start==85 else start)
    ratio=F(3**sum(t%2 for t in path)*start,(1<<len(path))*x)
    assert 2*(ratio-1)/(ratio+1)>gate
    print('minus',start,ratio,path,'next',x)
assert F(1,16)>gate

# CONDITIONAL. Ordinary total first-hit time <=2456 below 2^64,
# using the reported delay record (see report). NOT verified by this program.
assert 6**1000 > 2**2456
bound=u64+F(1000,3*(1<<20))+(mx-1)
assert bound<F(1,20)
print('conditional log ceiling without 5',show(roundF(bound)))
