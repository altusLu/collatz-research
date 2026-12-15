"""Independent small-scale tests, run from this directory after all data files exist."""
import math,csv
from collections import Counter
from fractions import Fraction as F
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def close(a,b):
    assert abs(float(a)-float(b))<2e-10,(a,b)
def ent(keys,events):
    N=len(events)
    total=Counter(keys)
    pos=Counter(k for k,b in zip(keys,events) if b)
    return sum(-n/N*math.log2(n/t) for k,t in total.items() for n in (pos[k],t-pos[k]) if n)
# Directly scan the actual trajectory. For a cycle it suffices to retain one lap of
# its infinite repetition, as justified in the loop below.
def visit(n,sign):
    x=n; seen={};route=[]
    while x not in seen:
        seen[x]=len(route);route.append(x)
        assert len(route)<2000
        x=(3*x+sign)//2 if x&1 else x//2
    cycle=route[seen[x]:]
    assert len(cycle)<=14
    cost=lambda x:sign*math.log1p(sign/(3*x)) if x%2 and x!=1 else 0.
    # Nonnegative costs. A single lap contains the whole cycle, so appending
    # repeated terms cannot increase the maximum once the full lap fits.
    if len(cycle)>1:
        assert (sign, min(cycle)) in [(1,1),(-1,5),(-1,17)]
    # Every short window contained in the transient + first lap has no duplicates.
    # For starts in the cycle itself a whole first lap already attains its supremum.
    c=[cost(t) for t in route]
    obs=[]
    for d in [14,15]:
        val=math.fsum(c[:d]);top=val
        for i in range(d,len(c)):
            val+=c[i]-c[i-d];top=max(val,top)
        assert abs(top-.06)>1e-9
        obs.append(top>.06)
    if sign==1:
        assert obs[0]==obs[1]==(5 in seen)
    else:
        assert obs[0]==any(t in seen for t in (3,5,17))
        assert obs[1]-obs[0]==(85 in seen)
    if 1 in seen:
        stop=min(seen.get(2,len(route)),seen[1]) if sign==1 else seen[1]
        D=sum(t%2==0 for t in route[:stop])
    else:D=10**9
    return 5 in seen,obs[0],obs[1],D,math.fsum(c)>.06
tab=read('short');info=read('information');gates=read('gates')
for sign in (1,-1):
    data=[visit(n,sign) for n in range(1,2**14+1)]
    for L in range(10,15):
        N=1<<L
        hit,old,new,D,gate=map(list,zip(*data[:N]))
        v=next(i for i in tab if int(i['L'])==L)
        k,s,mod=map(int,(v['k'],v['s'],v['modulus']))
        assert 2**k*3**s==mod
        r=[n%mod for n in range(1,N+1)]
        if sign==-1:
            assert sum(old)==int(v['n14']) and sum(new)==int(v['n15'])
            close(ent(list(zip(r,old)),new),v['H_G15_given_G14_and_mod'])
            close(ent(list(zip(r,new)),old),v['H_G14_given_G15_and_mod'])
        w=next(i for i in gates if (int(i['sign']),int(i['L']),int(i['s']))==(sign,L,s))
        assert sum(gate)==int(w['n_gate']) and sum(hit)==int(w['n_hit5'])
        close(ent(list(zip(r,gate)),hit),w['H_hit5_given_gate_and_modulus'])
        for label,b in [('timeout8',[x>8*L for x in D]),('timeout2.5',[x>5*L//2 for x in D]),('hit5',hit)]:
            j=next(i for i in info if (int(i['sign']),int(i['L']),int(i['s']),i['label'])==(sign,L,s,label))
            close(ent(r,b),j['H_mixed'])
            close(ent([x%2**k for x in r],b)-ent(r,b),j['I_bits'])
    print('direct orbit, 14/15-window and entropy checks OK',sign,len(data))
# True masses, without grid rounding. Each word has an interval of eligible
# threshold layers since the trajectory is increasing in its initial real value.
c={int(v['k']):F(int(v['survival_ceiling_units']),1<<62) for v in read('grid')}
front=[(1,0,2,512)]
for k in range(1,20):
    nxt=[]
    for g,b,r,n in front:
        # virtual image after k steps equals (g*(7/2-3*i/1024)+b)/2**k
        for odd in (0,1):
            if odd: G,B,R=3*g,3*b+2**(k-1),2
            else: G,B,R=g,b,3-r
            h=(3584*G+1024*B-(2048 if R==1 else 3584)*2**k)
            cnt=min(n,max(0,(h+3*G-1)//(3*G)))
            if cnt:nxt.append((G,B,R,cnt))
    front=nxt
    exact=F(sum(n for _,_,_,n in front),512*(2**k))
    assert exact<=c[k],(k,exact,c[k])
print('unrounded survival <= grid ceiling for k=1..19')
# Complete-block Chinese remainder check with nontrivial integer/fractional shifts.
trials=0
for kmax in range(1,6):
  for k in range(1,kmax+1):
    for r in range(5):
      for s in (1,2,3):
        for j in set([2*r,math.ceil(r*math.log2(3))]):
          for a in (0,1,2**kmax*3**r-1):
            for frac in (1,4,7):
              yy=[((8*(a+h*2**kmax*3**r)+frac)*2**j+8*3**r-1)//(8*3**r) for h in range(3**s)]
              assert len({v%2**k for v in yy})==1
              assert len({v%3**s for v in yy})==3**s
              trials+=1
print('CRT block tests',trials)
