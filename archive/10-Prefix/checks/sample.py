"""Reproduce the large-integer study. Python stdlib, recorded with CPython 3.13.2."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import csv
from pathlib import Path
import random
from common import prefix,track,meet,match_count,config

BASE=Path(__file__).resolve().parent
SCALES=(24,32,48,64,96,128,192,256,512,1024)
TRIALS=32768
ARMS=('independent','count','prefix','split','mixed','flip')
EVENTS=('met4','met_beta','both_beta','extra_beta','met6','miss8','synced8','save_L','save2','same_clock')
PAIRS=(('prefix','independent'),('count','independent'),('prefix','count'),
       ('split','prefix'),('mixed','prefix'),('flip','prefix'))
SEED=202612130010


def study(args):
    L,n=args
    rng=random.Random(SEED+L)
    bits=rng.getrandbits
    k,B,m,P,t=config(L)
    assert m>=2
    inv=[pow(3,-j,B) for j in range(1,k+1)]
    bucket={arm:Counter() for arm in ARMS}
    hist={(arm,key):Counter() for arm in ARMS for key in ('tau','saved')}
    diff={pair:Counter() for pair in PAIRS}
    for _ in range(n):
        x=1+bits(L)
        u,r=divmod(x-1,B)
        r+=1
        start,a=prefix(x,k)
        tx=track(start)
        v=bits(L-k)
        low=1+bits(k)
        same=match_count(rng,k,a,inv)
        w=u%P
        size=(m-1-w)//P+1
        ys=(B*v+low,B*v+same,B*v+r,B*((v&~1)+(1-(u&1)))+r,
            B*(w+P*rng.randrange(size))+r,B*(u^1)+r)
        ev={}
        for arm,y in zip(ARMS,ys):
            z,b=prefix(y,k)
            assert 1<=y<=1<<L
            if arm!='independent':
                assert b==a
            if arm in ('prefix','split','mixed','flip'):
                assert z-start==3**a*((y-x)//B) and (x-y)%B==0
            ty=track(z)
            tau,save,sync=meet(tx,ty)
            last=k+max(tx[0],ty[0])
            tau+=k
            assert 0<=save==last-tau and tau<=last
            e=(tau<=4*L,tau<=t,last<=t,tau<=t<last,tau<=6*L,
               tau>8*L,0<=sync<=8*L-k,save>=L,save>=2,tx[0]==ty[0])
            ev[arm]=e
            c=bucket[arm]
            c['diagonal']+=x==y
            c['max_clock']=max(c['max_clock'],last)
            for event,yes in zip(EVENTS,e):
                c[event]+=yes
                c['d_'+event]+=yes and x!=y
            hist[arm,'tau'][tau]+=1
            hist[arm,'saved'][save]+=1
        for pair in PAIRS:
            s1,s2=pair
            for event,p,q in zip(EVENTS,ev[s1],ev[s2]):
                if p!=q:
                    diff[pair][event]+=1
    totals=[]
    for arm,c in bucket.items():
        row=dict(L=L,k=k,cut=t,arm=arm,n=n,diagonal=c['diagonal'],max_clock=c['max_clock'])
        for event in EVENTS:
            row[event]=c[event]
            row['d_'+event]=c['d_'+event]
        assert c['met_beta']==c['both_beta']+c['extra_beta']
        for key in ('tau','saved'):
            h=hist[arm,key]
            for pct in (10,50,90):
                accum=0
                for i in sorted(h):
                    accum+=h[i]
                    if 100*accum>=pct*n:
                        row[key+'_p'+str(pct)]=i
                        break
        totals.append(row)
    paired=[]
    for (left,right),c in diff.items():
        for event in EVENTS:
            delta=bucket[left][event]-bucket[right][event]
            assert (delta+c[event])%2==0 and abs(delta)<=c[event]
            paired.append(dict(L=L,left=left,right=right,event=event,n=n,
                               left_only=(c[event]+delta)//2,right_only=(c[event]-delta)//2))
    freq=[dict(L=L,arm=arm,stat=key,value=i,count=h[i])
          for (arm,key),h in hist.items() for i in sorted(h)]
    print(f'L={L}, k={k}, {n} x {len(ARMS)} complete',flush=True)
    return totals,paired,freq


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--write',action='store_true')
    p.add_argument('--quick',action='store_true')
    a=p.parse_args()
    if a.quick and a.write:
        p.error('Cannot archive the smoke test')
    tasks=[(L,128 if a.quick else TRIALS) for L in SCALES]
    if a.jobs==1:
        results=list(map(study,tasks))
    else:
        with ProcessPoolExecutor(a.jobs) as pool:
            results=list(pool.map(study,tasks))
    if a.quick:
        return
    for i,name in enumerate(('sample.csv','paired.csv','hist.csv')):
        rows=[row for result in results for row in result[i]]
        path=BASE/name
        if a.write:
            with path.open('w',encoding='ascii',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
        with path.open(encoding='ascii',newline='') as f:
            for r,s in zip(csv.DictReader(f),rows,strict=True):
                assert r=={k:str(v) for k,v in s.items()}
        print(name,len(rows),'rows OK')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O')
    main()
