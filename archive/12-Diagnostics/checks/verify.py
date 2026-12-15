"""Compare both signs with XI, direct windows, and independent sampling baselines."""
from collections import defaultdict
from fractions import Fraction as Q
from io import StringIO
from math import isqrt,comb
from pathlib import Path
import argparse
import csv

HERE=Path(__file__).resolve().parent
OLD=HERE.parents[1]/'11-Foundations/checks/band.csv'

def read(file):
    with file.open(encoding='utf-8-sig',newline='') as fp:
        return [{k:int(v) for k,v in row.items()} for row in csv.DictReader(fp)]


def path(x,s):
    seen={}
    while x not in seen:
        assert len(seen)<10000
        seen[x]=len(seen)
        x=(3*x+s)//2 if x%2 else x//2
    z=list(seen)
    cyc=frozenset(z[seen[x]:])
    if 1 in seen:
        assert cyc==({1,2} if s==1 else {1})
        return z[:seen[1]+1],1
    assert s==-1 and cyc in ({5,7,10},{17,25,37,55,82,41,61,91,136,68,34})
    return z,min(cyc)


def direct(row,bycount):
    s,L,k,R=(row[key] for key in ('sign','L','k','R'))
    a,b=5*L,8*L
    half=1<<(L-1)
    counters=dict.fromkeys(list(row)[4:],0)
    groups=[[0]*9 for _ in range(k+1)]
    for r in range(1,2**k+1):
        fast,slow=[],[]
        h=0
        z=r
        for _ in range(k):
            h+=z%2
            z=(3*z+s)//2 if z%2 else z//2
        for v in range(r,half+1,2**k):
            # Detect cycles without a lower-start clock cache or basin sentinels.
            u,root=path(v+half,s)
            if root==1 and len(u)-1<=a:
                assert len(u)-1>k
                fast.append(u)
            t,root=path(v,s)
            if root==1 and len(t)-1<=b:
                continue
            key='late_finite_lower' if root==1 else f'basin{root}_lower'
            counters[key]+=1
            slow.append((t,root))
        counters['fast_upper']+=len(fast)
        for j,val in enumerate((1,len(fast),len(slow),len(fast)*len(slow),int(not fast),
                                (R-len(slow)) if not fast else 0,0,0,
                                sum(root!=1 for _,root in slow))):
            groups[h][j]+=val
        seen=set()
        for u in fast:
            loc={val:j for j,val in enumerate(u) if j>=k}
            for vi,(v,root) in enumerate(slow):
                if root!=1:
                    counters[f'w_basin{root}']+=1
                    assert not set(u).intersection(v)
                    continue
                counters['w_finite']+=1
                # Scan forward to the first common state rather than align clocks.
                hits=[j for j in range(k,b+1) if v[j] in loc]
                if not hits:
                    counters['lag_miss' if len(v)-len(u)>b-k else 'other_finite_miss']+=1
                    continue
                j=hits[0]
                seen.add(vi)
                groups[h][6]+=1
                assert loc[v[j]]<j and hits==list(range(j,b+1))
                counters['met']+=1
                counters['at_k']+=loc[v[j]]==k
                counters['first_is_end']+=j==b
                for name,p in [('first',j),('end',b)]:
                    small,near=v[p]<=100,len(v)-1-p<=20
                    counters[name+'_le100']+=small
                    counters[name+'_Kle20']+=near
                    counters[name+'_both']+=small and near
        groups[h][7]+=len(seen)
    assert all(row[key]==v for key,v in counters.items()),(s,L,counters)
    assert groups==[list(g.values())[3:] for g in bycount]
    return R*half


def ratios():
    old={r['L']:r for r in read(OLD)}
    groups=defaultdict(list)
    for g in read(HERE/'counts.csv'):
        groups[g['sign'],g['L']].append(g)
    raw=read(HERE/'meeting.csv')
    assert [(r['sign'],r['L']) for r in raw]==[(s,L) for s in (1,-1) for L in range(10,29)]
    assert set(groups)=={(r['sign'],r['L']) for r in raw}
    rows=[]
    slices=[]
    pairs=0
    for o in raw:
        s,L,k,R=(o[z] for z in ('sign','L','k','R'))
        B=1<<k
        assert k==13*L//25+isqrt(L) and B*R==1<<(L-1)
        den=B*R**2
        assert all(v>=0 for name,v in o.items() if name!='sign')
        f=o['fast_upper']
        slow=o['late_finite_lower']+o['basin5_lower']+o['basin17_lower']
        w=o['w_finite']+o['w_basin5']+o['w_basin17']
        j=o['met']
        h=w-j
        assert w<=R*min(f,slow) and max(f,slow)<=B*R
        assert o['w_finite']==j+o['lag_miss']+o['other_finite_miss']
        assert o['at_k']<=j and o['first_is_end']<=j
        for stem in ('first','end'):
            x,y,z=(o[stem+'_'+name] for name in ('le100','Kle20','both'))
            assert max(0,x+y-j)<=z<=min(x,y)<=max(x,y)<=j
        assert o['first_Kle20']<=o['end_Kle20']
        if s==1:
            hist=old[L]
            assert (f,slow,w,h)==tuple(hist[name] for name in ('fast5_upper','late_lower','band5','miss5_8'))
            assert o['w_finite']==w and o['late_finite_lower']==slow
        g=groups[s,L]
        assert [r['odd'] for r in g]==list(range(k+1))
        for r in g:
            assert r['classes']==comb(k,r['odd'])
            assert 0<=r['w']<=R*min(r['fast'],r['late'])
            assert max(r['fast'],r['late'])<=r['classes']*R
            assert 0<=r['covered_late']<=r['met']<=min(r['covered_late']*R,r['w'])
            assert r['classes']-r['empty_classes']<=r['fast']<=(r['classes']-r['empty_classes'])*R
            assert 0<=r['ontime_no_fast']<=r['empty_classes']*R
            count=r['classes']*R
            absent=r['empty_classes']*R
            unseen=r['ontime_no_fast']+r['late']-r['covered_late']
            assert max(absent,r['other_cycles'])<=unseen<=count
            if (k-2*r['odd'])**2<=4*r['odd'] and 4*r['odd']>=k and 4*r['odd']<=3*k:
                slices.append(dict(sign=s,L=L,k=k,odd=r['odd'],size=count,
                                   no_fast=absent,all_missed=unseen-absent,
                                   uncovered=unseen,rate=Q(unseen,count),
                                   fast=Q(r['fast'],count),late=Q(r['late'],count),
                                   H_word=Q(r['w']-r['met'],count*R),
                                   permanent=Q(r['other_cycles'],count)))
        assert sum(r['met'] for r in g)==j
        assert sum(r['other_cycles'] for r in g)==o['basin5_lower']+o['basin17_lower']
        assert sum(4*r['classes'] for r in g if (k-2*r['odd'])**2<=4*r['odd']
                   and k<=4*r['odd']<=3*k)>=B
        assert [sum(r[name] for r in g) for name in ('fast','late','w')]==[f,slow,w]
        if L<=16:
            pairs+=direct(o,g)
        # Re-sample independently after conditioning only on odd count.
        wa=sum(Q(r['fast']*r['late'],r['classes']*den) for r in g)
        ind=Q(f*slow,(B*R)**2)
        W,H=Q(w,den),Q(h,den)
        row=dict(sign=s,L=L,pairs=den,W=W,H=H,H_over_W=Q(h,w),
                 finite_miss_rate=Q(o['w_finite']-j,o['w_finite']) if o['w_finite'] else '',
                 other_cycles_in_H=Q(w-o['w_finite'],h) if h else '',
                 independent=ind,count_only=wa,count_effect=ind-wa,order_effect=wa-W,
                 reduction=1-W/ind)
        for key in ('first_le100','first_Kle20','first_both','end_le100','end_Kle20',
                    'end_both','first_is_end','at_k'):
            row[key]=Q(o[key],j) if j else ''
        rows.append(row)
        if L in (16,20,24,28):
            print(s,L,*[f'{float(row[n]):.7f}' for n in
                ('W','H','H_over_W','independent','count_only','first_le100','first_Kle20',
                 'end_le100','end_Kle20','other_cycles_in_H')])
    print('Direct pair universe',pairs,'rows',len(raw),'count strata',sum(map(len,groups.values())))
    for table,name in ((rows,'ratios.csv'),(slices,'slices.csv')):
        fp=StringIO()
        writer=csv.DictWriter(fp,fieldnames=list(table[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(table)
        yield name,fp.getvalue()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='write ratios.csv and slices.csv')
    parser.add_argument('--replay',type=Path,help='directory containing replayed meeting.csv and counts.csv')
    args=parser.parse_args()
    if args.replay:
        for name in ('meeting.csv','counts.csv'):
            assert read(HERE/name)==read(args.replay/name)
    for name,out in ratios():
        target=HERE/name
        if args.write:
            target.write_bytes(out.encode('ascii'))
        assert target.read_text(encoding='ascii')==out
    print('XII checks passed.')
