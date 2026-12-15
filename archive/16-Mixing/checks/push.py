"""Exact prefix and first-passage audits; no random inputs."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
from verify import T, PERIODS

BASE=Path(__file__).resolve().parent


def check_passages():
    # At N=13 use ALL powers 2^m, including small thresholds. Test (54)
    # only when t<=Y/4. Test (53) atomwise for every cutoff in the grid.
    N,k=13,6
    M,P=1<<N,1<<k
    intervals=atoms=passed=0
    for d in PERIODS:
        for m in range(3,N+1):
            Y=1<<m
            grid=[t for t in (1,2,4,8,16,32,64,128) if 4*t<=Y]
            visits=defaultdict(Counter)
            for x in range(1,M+1):
                z=x
                a=t=0
                while z>Y and t<grid[-1]:
                    a+=z%2; t+=1
                    z=T(d,z)
                if z>Y:
                    continue
                assert t==0 or 2*z>Y
                assert (Y-2*t)*z*(1<<t)<=x*Y*3**a<=(Y+t)*z*(1<<t)
                intervals+=1
                visits[(x%P,z)][t]+=1
            for time in grid:
                whole=Counter()
                for (c,z),dist in visits.items():
                    n=sum(cn for t,cn in dist.items() if t<=time)
                    if not n:continue
                    whole[z]+=n
                    assert 2*Y*n<=(time+1)*(time+2)*Y+9*time*(time+1)*(M//P)
                    atoms+=1
                for z,n in whole.items():
                    assert 2*Y*n<=(time+1)*(time+2)*Y+9*time*(time+1)*M
                    passed+=1
    return intervals,atoms,passed


def check_last_segment():
    # Finite two-level version of section 5. Retain exactly the listed
    # hypotheses, without invoking asymptotic exceptional-set estimates.
    N,k,q,u=16,6,4,40
    M,P=1<<N,1<<k
    S=(10*N)//(1<<q)+u
    assert 10*N%(1<<q)==0
    good=atoms=0
    saw=set()
    for d in PERIODS:
        for m in (8,9,10):
            Y=1<<m
            H=Y<<q
            assert 4*S<=Y<=M//P
            counts=Counter()
            for x in range(H+1,M+1):
                t=a=0
                z=x
                while z>H and t<10*N:
                    a+=z%2; t+=1
                    z=T(d,z)
                if z>H:continue
                assert 2*z>H
                v=z
                bits=[]
                for _ in range(u):
                    bits.append(v%2)
                    v=T(d,v)
                if sum(bits[:q])<2 or 20*sum(bits)>11*u:continue
                start=t
                last=y=None
                while z>Y and t-start<u:
                    if z%2:
                        a+=1
                        last,y=t,z
                    t+=1
                    z=T(d,z)
                assert z<=Y<2*z and q<=t-start<=u
                b=t-last
                assert 2<=b<=u and y>Y and y%3 and (z<<b)==3*y+d
                assert (z-(-1)**b*d)%3==0 and ((z<<b)-d)%9!=0
                assert (Y-2*S)*(z<<t)<=x*Y*3**a<=(Y+S)*(z<<t)
                counts[x%P,t,z]+=1
                if b==2:saw.add((d,m))
                good+=1
            # B=M/H. Count grid points for ALL t reached in this finite run.
            limit=1
            while 3**limit*H<=4*M:limit+=1
            for num in counts.values():
                assert num*Y <= limit*Y+9*S*(M//P)
                atoms+=1
    assert len(saw)==9
    return good,atoms


def covariance_check():
    # Sum of all signed conditional covariances and its alternating version.
    # Gram matrix computed explicitly, without the cycle table.
    checks=0
    for d in PERIODS:
        j,k,h=11,8,36
        P,M=2**k,2**(j-1)
        for unit_only in ((False,True) if d==5 else (False,)):
            normal=alt=0
            gram=[[0]*h for _ in range(h)]
            for c in range(1,P+1):
                words=[]
                for x in range(c,M+1,P):
                    if unit_only and not x%5:continue
                    w=[]
                    for _ in range(h):
                        w.append(x&1)
                        x=T(d,x)
                    words.append(w)
                cols=list(zip(*words))
                for a,col in enumerate(cols):
                    for b,other in enumerate(cols):
                        gram[a][b]+=len(words)*sum(x*y for x,y in zip(col,other))-sum(col)*sum(other)
                for u in words:
                    for v in words:
                        diff=[x-y for x,y in zip(u,v)]
                        normal+=sum(diff)**2
                        alt+=(sum(diff[::2])-sum(diff[1::2]))**2
            assert normal==2*sum(map(sum,gram))
            assert alt==2*sum((-1)**(a+b)*gram[a][b] for a in range(h) for b in range(h))
            assert all(gram[a][b]==0 for a in range(k) for b in range(h))
            if not unit_only:
                for a in range(k,j-1):
                    for b in range(k,j-1):
                        assert gram[a][b]==int(a==b)*M*(M//P)//4
            checks+=1
    return checks


def forward(d,j):
    n=j-1
    M=1<<n
    pop=Counter(range(1,M+1))
    t=2*j*j
    total=[0,0]; a=[0,0]; start=[M//2,0]
    for u in range(t+1):
        cells=[[0]*4 for _ in range(2)]
        nxt=Counter()
        for y,w in pop.items():
            cells[0][y%4]+=w
            if d==5 and y%5: cells[1][y%4]+=w
            nxt[T(d,y)]+=w
        for f in range(2 if d==5 else 1):
            b=cells[f]
            if not u: start[f]=b[1]+b[3]
            assert sum(b)==(M if not f else M-M//5)
            if u<n-1 and not f:
                assert b==[M//4]*4
            if u==t:
                assert total[f]==2*a[f]-sum(b)*t-start[f]+b[1]+b[3]
                continue
            delta=b[-d%4]-b[0]
            total[f]+=delta
            a[f]+=b[1]+b[3]
            yield dict(bias=d,j=j,filter=f,step=u,c0=b[0],c1=b[1],c2=b[2],c3=b[3],
                       delta=delta,cumulative=total[f])
        pop=nxt


def carry_checks(rows):
    checks=0
    for j in (12,16,20):
        n=j-1
        M=1<<n
        delta=Counter()
        for x in range(1,M+1):
            y=x
            for _ in range(n):
                y=T(1,y)
            for d in (1,-1,5):
                q=(d*x-1)//M
                delta[d]+=((y-q)&1)
                if j==12:
                    u=d*x-M*q
                    a=0
                    v=x
                    for _ in range(n):
                        assert u%2==v%2
                        a+=v%2
                        v,u=T(1,v),T(d,u)
                    assert u==d*y-(3**a)*q
                checks+=1
        assert delta[-1]+delta[1]==M+1
        for row in rows:
            if row['j']==j and row['step']==n-1 and row['filter']==0:
                assert row['delta']==delta[row['bias']]-M//2
    return checks


def main():
    if not __debug__:raise RuntimeError('assertions required')
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    write=parser.parse_args().write
    print('passages, prefix atoms, full atoms',check_passages())
    print('two-level passages, time and endpoint atoms',check_last_segment())
    print('direct time covariance matrices',covariance_check())
    rows=[row for d in PERIODS for j in (12,16,20) for row in forward(d,j)]
    print('first omitted bit',carry_checks(rows))
    path=BASE/'push.csv'
    if write:
        with path.open('w',encoding='ascii',newline='') as out:
            data=csv.DictWriter(out,fieldnames=rows[0],lineterminator='\n')
            data.writeheader()
            data.writerows(rows)
    with path.open(encoding='ascii',newline='') as f:
        assert list(csv.DictReader(f))==[{k:str(v) for k,v in d.items()} for d in rows]
    with (BASE/'waves.csv').open(encoding='ascii') as f:
        waves={(int(r['bias']),int(r['r']),int(r['filter'])):int(r['score']) for r in csv.DictReader(f)
               if r['r']==r['j']}
    for row in rows:
        if row['step']==2*row['j']**2-1:
            assert row['cumulative']==waves[row['bias'],row['j'],row['filter']]
    print('OK push rows',len(rows))


if __name__=='__main__':
    main()
