"""Audits use direct paths on small inputs and on an independent large-bit sample."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import csv
import random
from common import prefix,track,point,meet,beta_floor,config,match_count

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[1]


def rows(file):
    with (BASE/file).open(encoding='ascii',newline='') as f:
        for r in csv.DictReader(f):
            yield {k:int(v) if v.lstrip('-').isdigit() else v for k,v in r.items()}


def path(x):
    v=[x]
    while v[-1]!=1:
        z=v[-1]
        v.append((z*3+1 if z%2 else z)//2)
        if len(v)>100000:
            raise ArithmeticError('path cap')
    v.extend([2,1])
    return v


def direct(x,k):
    v=path(x)
    if k+1>len(v):
        v.extend([2,1]*(1+k//2))
    a=sum(z%2 for z in v[:k])
    u,b=prefix(x,k)
    assert u==v[k] and a==b
    q=path(u)
    data=track(u)
    assert data[0]==len(q)-3
    assert all(point(data[1],i)==z for i,z in enumerate(q[:-2]))
    return data,q


def pair_check(p,q):
    a,x=p
    b,y=q
    # Independent matching by first-visit dictionary including both phases of the cycle.
    loc={z:i for i,z in reversed(list(enumerate(x)))}
    time=min(max(loc[z],i) for i,z in enumerate(y) if z in loc)
    expected=max(len(x),len(y))-3-time
    def element(v,i):
        return v[i] if i<len(v) else 2-(i-len(v))%2
    sync=next((i for i in range(max(len(x),len(y))) if element(x,i)==element(y,i)),-1)
    assert (time,expected,sync)==meet(a,b)


def audit_paths():
    for k in (0,1,4,8):
        pool=[direct(x,k) for x in range(1,257)]
        for p in pool:
            for q in pool:
                pair_check(p,q)
    rng=random.Random(202612130012)
    for L in (24,64,128,256,512,1024):
        k,B,m,P,t=config(L)
        inv=[pow(3,-i,B) for i in range(1,k+1)]
        for rep in range(48):
            x=1+rng.getrandbits(L)
            a=prefix(x,k)[1]
            y=(x-1)^(1<<k)
            if rep%3==1:
                y=(x-1)^(1<<(L-1))^(rng.getrandbits(L-1-k)<<k)
            if rep%3==2:
                y=match_count(rng,k,a,inv)-1+(rng.getrandbits(L-k)<<k)
            y+=1
            assert prefix(y,k)[1]==a
            pair_check(direct(x,k),direct(y,k))
    print('Direct path intersections: 262144 small + 288 large pairs OK')


def census():
    by=defaultdict(list)
    for r in rows('groups.csv'):
        by[r['L'],r['k'],r['t']].append(r)
    target={(L,k,t) for L in range(10,29,2) for k in (L//4,L*13//25,config(L)[0],3*L//4)
            for t in (beta_floor(L),8*L)}
    assert set(by)==target
    with (ROOT/'08-Coalescence/checks/summary.csv').open(encoding='utf8') as f:
        slow={int(r['L']):int(r['slow']) for r in csv.DictReader(f)}
    out=[]
    for (L,k,t),rs in sorted(by.items()):
        N,B=1<<L,1<<k
        m=N//B
        assert [v['a'] for v in rs]==list(range(k+1))
        if L<=14:
            hits=[0]*B
            for x in range(1,N+1):
                hits[x%B]+=len(path(x))-3<=t
            table=defaultdict(lambda:[0,0,0])
            for i in range(B):
                z,a=i,0
                for _ in range(k):
                    a+=z%2
                    z=(3*z+1 if z%2 else z)//2
                group=table[a]
                group[0]+=hits[i]
                group[1]+=hits[i]**2
                group[2]+=sum(len(path(x))-3<=t for x in range(i or 2*B,N+1,2*B))*sum(
                    len(path(x))-3<=t for x in range(i+B,N+1,2*B))
        total=0
        by_count=by_prefix=split=null=F()
        for v in rs:
            a,n,s,sq,prod=[v[key] for key in ('a','classes','hit','square','split_product')]
            if L<=14:
                assert table[a]==[s,sq,prod]
            assert n==comb(k,a) and 0<=s<=m*n and s*s<=n*sq<=m*s*n
            assert 0<=4*prod<=sq
            total+=s
            by_count+=F(s*s,N*n*m)
            by_prefix+=F(sq,N*m)
            split+=F(4*prod,N*m)
            rate=F(s,n*m)
            null+=F(n,B)*rate*(1-rate)*F(n-1,n*m-1)
        p=F(total,N)
        if t==8*L:
            assert total==N-slow[L]
        assert p*p<=by_count<=by_prefix<=p and 0<=split<=by_prefix
        vals=dict(p=p,independent_both=p*p,count_both=by_count,prefix_both=by_prefix,
                  split_both=split,prefix_distinct_both=(m*by_prefix-p)/(m-1),
                  count_gain=by_count-p*p,order_gain=by_prefix-by_count,shuffle_order=null,
                  order_minus_shuffle=by_prefix-by_count-null)
        out.append(dict(L=L,k=k,t=t,m=m,**{key:format(float(v),'.15g') for key,v in vals.items()}))
    print('Exact full-population checks:',len(out),'rows. Cross-checks with VIII and L<=14 direct counts OK')
    return out


def samples():
    lookup={(v['L'],v['arm']):v for v in rows('sample.csv')}
    hist=defaultdict(Counter)
    for v in rows('hist.csv'):
        h=hist[v['L'],v['arm'],v['stat']]
        assert v['value'] not in h and v['count']>0
        h[v['value']]=v['count']
    assert len(lookup)==60 and len(hist)==120
    for (L,arm),v in lookup.items():
        n=v['n']
        assert n==32768 and v['k']==config(L)[0] and v['cut']==beta_floor(L)
        assert 0<=v['diagonal']<=n and v['met_beta']==v['both_beta']+v['extra_beta']
        assert v['d_met_beta']==v['d_both_beta']+v['d_extra_beta']
        assert v['miss8']==v['d_miss8']
        if arm in ('split','flip'):
            assert v['diagonal']==0
        for key in ('tau','saved'):
            h=hist[L,arm,key]
            assert sum(h.values())==n
            for pct in (10,50,90):
                q=v[key+'_p'+str(pct)]
                assert 100*sum(c for i,c in h.items() if i<q)<n*pct<=100*sum(c for i,c in h.items() if i<=q)
        for name,limit in [('met4',4*L),('met6',6*L),('met_beta',v['cut']),('miss8',8*L)]:
            count=sum(c for i,c in hist[L,arm,'tau'].items() if i<=limit)
            assert v[name]==(n-count if name=='miss8' else count)
        assert v['save_L']==sum(c for i,c in hist[L,arm,'saved'].items() if i>=L)
    contrasts=list(rows('paired.csv'))
    assert len(contrasts)==600
    for v in contrasts:
        L,key=v['L'],v['event']
        a,b=lookup[L,v['left']][key],lookup[L,v['right']][key]
        assert 0<=a-v['left_only']==b-v['right_only']<=min(a,b)
        assert a+v['right_only']<=v['n']
    gaps=list(rows('gaps.csv'))
    assert len(gaps)==40
    top={v['L']:v for v in gaps if v['j']==v['L']-1}
    assert set(top)=={i for L,arm in lookup for i in (L,L*89//100)}
    for v in gaps:
        assert 0<=v['balanced4']<=v['sync4_at_first']<=v['met4']<=v['met_beta']<=v['n']-v['miss8']
        assert v['miss8']<=v['miss6']<=v['n']-v['met_beta']
        assert 0<=v['cross8']<=v['miss8'] and 0<=v['cross6']<=v['miss6']
    print('Sample histograms, paired contrasts and gap counts OK')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    a=p.parse_args()
    out=census()
    file=BASE/'variance.csv'
    if a.write:
        with file.open('w',encoding='ascii',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(out[0]))
            w.writeheader()
            w.writerows(out)
    with file.open(encoding='ascii',newline='') as f:
        for v,r in zip(csv.DictReader(f),out,strict=True):
            assert v=={k:str(x) for k,x in r.items()}
    samples()
    audit_paths()


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O')
    main()
