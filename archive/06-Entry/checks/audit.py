"""Independent small-scale audit. Run in this directory after experiment.cpp."""
from collections import Counter
from math import log2,log,fsum,isqrt
from fractions import Fraction as F
import csv
def read(path):
    with open(path+'.csv') as f:return list(csv.DictReader(f))
def close(x,y):
    assert abs(float(x)-float(y))<2e-10,(x,y)
def H(xs):
    n=len(xs)
    return sum((a/n)*log2(n/a) for a in Counter(xs).values())
def cond(x,y):
    return H(list(zip(x,y)))-H(y)
def path(n):
    odd=[];k=0
    while n!=1:
        assert k<10000
        if n%2:
            odd.append(n)
            n=3*n+1
        n//=2
        k+=1
    return odd+[1],k
def sequence(n):
    return path(n)[0]
def mem(a,r,d):
    j=next(i for i,x in enumerate(a) if x in r)
    return tuple(a[max(j-d,0):j+1])
L=14
N=2**L
paths=[path(n) for n in range(1,N+1)]
suc=[k<=8*L for a,k in paths]
g=[5 in a for a,k in paths]
g1=[u for u,v in zip(g,suc) if v]
for root in (1,85,27,837799):
    ray=set(sequence(root))
    for d in (0,1,2,4,8,16):
        ls=[mem(a,ray,d) for a,k in paths]
        f=next(r for r in read("entropy") if (int(r["root"]),int(r["L"]),int(r["d"]))==(root,L,d))
        assert int(f['labels'])==len(set(ls))==len(set(a[0] for a in ls))
        assert sum(g)==int(f['hit5_count']) and max(k for a,k in paths)==int(f['max_shortcut_to_1'])
        close(H(ls),f['H'])
        close(19*log2(fsum((n/N)**(18/19) for n in Counter(ls).values())),f['renyi18_19'])
        if root==1 and d==2:
            for r in read('predict'):
                if int(r['L'])!=L:continue
                k,b,s=map(int,(r["k"],r["b"],r["s"]))
                us=[n%(2**k) for n in range(1,N+1)]
                vs=[n%(2**(k+b)*3**s) for n in range(1,N+1)]
                close(cond(ls,us),r["H_base"])
                close(cond(ls,vs),r["H_extended"])
                close(cond(ls,list(zip(vs,g))),r["H_ext_given_gate"])
                ok=[l for l,o in zip(ls,suc) if o]
                vv=[u for u,o in zip(vs,suc) if o]
                close(len(ok)/N,r['success_fraction'])
                close(len(ok)/N*cond(ok,list(zip(vv,g1))),r['H_success_weighted'])
    print('histories checked for',root,'all',N,'starts')
for r in read("timeouts"):
    i,k,b,s=map(int,(r["L"],r["k"],r["b"],r["s"]))
    t=next(u for u in read("predict") if all(u[key]==r[key] for key in ("L","k","b","s")))
    close(1-float(t["success_fraction"]),r["timeout_fraction"])
    if i!=L:continue
    vs=[n%(2**(k+b)*3**s) for n in range(1,N+1)]
    timed_g=[u and v for u,v in zip(g,suc)]
    assert N-sum(suc)==int(r["timeouts"])
    close(cond(suc,vs),r["J"])
    close(cond(suc,list(zip(vs,g))),r["J_given_full_gate"])
    close(cond(suc,list(zip(vs,timed_g))),r["J_given_timed_gate"])
print("timeout results checked independently at L=14")
for r in read('branches'):close(r['entry_parent_entropy'],r['sum_branch_bits'])
for x,t in [(113,85),(1813,85),(13,5),(53,5),(853,5)]:
    assert x%3 and sequence(x)==[x,t,1]
# 15-step test for the visit-to-5 indicator on all positive orbits.
vals=[]
for n in range(1,128):
    a,_=path(n)
    if 5 not in a:
        p=F(1)
        for x in a[:-1]:p*=F(3*x+1,3*x)
        vals.append(p)
assert len(vals)==13 and max(vals)==F(64,63)
assert F(15,3*128)+max(vals)-1<F(3,50)<F(1,16)
print("gate proof and five terminal labels checked")
# Input for the exponents via rigorous bounds on logs by a rational series.
def ln_bounds(a):
    t=(a-1)/(a+1)
    v=sum(2*t**(2*i+1)/(2*i+1) for i in range(42))
    b=2*abs(t)**85/(85*(1-t*t))
    return v-b,v+b
l2,h2=ln_bounds(F(2));l3,h3=ln_bounds(F(3))
al,ah=l2/h3,h2/l3
assert F(1,2)<al<ah<1
# h2 decreases above one half
hupper=(-al*ln_bounds(al)[0]-(1-al)*ln_bounds(1-al)[0])/l2
glow=1-hupper+F(1,351)
assert glow>F(5289,100000)
assert 1-glow<F(592,625)<F(9473,10000)<F(18,19)
assert (F(1046,100)*h2-1)*h2*F(2,5)<l2+l3
print("g >",float(glow)-1e-14,"and fast-clock bound checked")
# 52% and second-scale margins.
lo,hi=h3/l2,l3/h2
assert 2*F(11,100)/(2-hi)>F(53,100)
assert 2*F(11,100)/(2-lo)<F(531,1000)
assert 1-F(531,1000)>F(89,100)*F(52,100)
for r in read("predict"):
    if int(r['s'])==1:
        print('success-conditioned entropy',r['L'],float(r['H_success_weighted'])/float(r['success_fraction']))
