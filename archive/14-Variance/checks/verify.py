"""Exact independent checks of the signed window bounds and counts."""
import argparse
import csv
from fractions import Fraction
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as fp:
        return [{k:int(v) for k, v in row.items()} for row in csv.DictReader(fp)]


def step(x, sign):
    return (3*x+sign)//2 if x % 2 else x//2


def basin(x, sign):
    seen = set()
    while x != 1:
        if sign < 0 and x in (5, 17):
            return -x
        assert x not in seen and len(seen)<10000
        seen.add(x)
        x = step(x, sign)
    return len(seen)


def constants():
    # 5 log2(3+1/x)-8 <= 0 above 31. The entire low-region loss is <3.
    assert 97**5 < 256 * 32**5
    product = Fraction(1)
    for x in range(3, 32, 2):
        assert 0 < basin(x, 1) < 1000
        product *= max(1, Fraction((3*x+1)**5, 256*x**5))
    assert 4 < product < 8
    for target, p in ((1,1), (5,3), (17,11)):
        y = target
        path = []
        for _ in range(p):
            path.append(y)
            y = step(y, -1)
        assert y == target and len(set(path))==p
        if target!=1:
            assert 1 not in path
    print('Low positive deficit in (2,3) after multiplication by 4. Three negative cycles checked.')


def regenerate(sign, i, rows, scores, gap):
    M, P, R = (rows[0][name] for name in ('M', 'P', 'R'))
    b = scores[0]['start']
    times = [r['T'] for r in rows]
    n = max(times)
    K = []
    costs = 0
    pair_counts={t:{'odd_inputs':0,'large_gap':0,'both':0} for t in (5*i,12*i)}
    report = [dict(hit=0, zero=0, eligible=0, end_le2=0, variance_cap=0,
                   alarm=0, alarm_within=0, missed=0, false_alarm=0) for _ in times]
    actual = [{name:0 for name in ('within','mixed','minority','late_fast','basin_fast',
                                   'basin_late','v5','v17','permanent','mixed_permanent')}
              for _ in times]
    for c in range(1, P+1):
        clocks = []
        cell={t:[] for t in pair_counts}
        eligible = [0]*len(times)
        alarms = [0]*len(times)
        for x in range(c, M+1, P):
            clock = basin(x, sign)
            K.append(clock)
            clocks.append(clock)
            y = x
            for _ in range(b):
                y = step(y, sign)
            cost = 4*(y%2)+5*(y-1).bit_length()-(3 if sign>0 else 4)
            if sign>0 and y<=2:
                cost=0
            costs+=cost
            r = u = odd = 0
            for j in range(b, n):
                odd+=y%2
                r += y%4 == (-sign)%4
                u += y%4 == 0
                y=step(y, sign)
                if j+1 not in times:
                    continue
                if j+1 in cell:
                    cell[j+1].append((odd,clock<0 or clock>j+1))
                    pair_counts[j+1]['odd_inputs']+=odd
                for idx, t in enumerate(times):
                    if t!=j+1:
                        continue
                    z=report[idx]
                    z['hit']+=r
                    z['zero']+=u
                    z['end_le2']+=y<=2
                    flag = 8*(r-u)>=t-b
                    slow = clock<0 or clock>t
                    alarms[idx]+=flag
                    z['alarm']+=flag
                    z['missed']+=slow and not flag
                    z['false_alarm']+=flag and not slow
                    value=4*(r-u)+cost
                    if sign>0:
                        assert value>=max(0,min(t,clock-1)-b)
                    else:
                        assert value>=t-b
                    eligible[idx]+=value>=t-b
        for t, entries in cell.items():
            for a,xlate in entries:
                for z,ylate in entries:
                    if 8*abs(a-z)>=t-b:
                        pair_counts[t]['large_gap']+=1
                        pair_counts[t]['both']+=xlate!=ylate
        for j, t in enumerate(times):
            fast=sum(0<=v<=t for v in clocks)
            late=sum(v>t for v in clocks)
            b5=clocks.count(-5)
            b17=clocks.count(-17)
            other=b5+b17
            F=actual[j]
            F['mixed']+=0<fast<R
            F['minority']+=min(fast,R-fast)
            F['within']+=fast*(R-fast)
            F['late_fast']+=late*fast
            F['basin_fast']+=other*fast
            F['basin_late']+=other*late
            F['v5']+=b5*(fast+late)
            F['v17']+=b17*(fast+late)
            F['permanent']+=other*(fast+late)
            F['mixed_permanent']+=0<other<R
            count=eligible[j]
            report[j]['eligible']+=count
            clipped=min(count,R//2)
            report[j]['variance_cap']+=clipped*(R-clipped)
            report[j]['alarm_within']+=alarms[j]*(R-alarms[j])
    for w, z, f, a in zip(rows, scores, actual, report):
        assert all(w[key]==v for key, v in f.items())
        assert all(z[key]==v for key, v in a.items())
        assert costs==z['cost']
        assert K.count(-5)==w['b5'] and K.count(-17)==w['b17']
        assert sum(d>w['T'] for d in K)==w['finite_late']
        assert sum(d for d in K if d>=0)==w['finite_sum']
        assert sum(d*d for d in K if d>=0)==w['finite_squares']
        assert max(K)==w['max_K']
    for t, counts in pair_counts.items():
        assert all(gap[sign,i,t][k]==v for k,v in counts.items())


def verify(opt):
    constants()
    earlier = {(r['sign'],r['i']):r for r in read(HERE.parents[1]/'13-Branching/checks/lower.csv')}
    W, Z = (read(HERE/(key+'.csv')) for key in ('windows','residues'))
    G=read(HERE/'gap.csv')
    gap={(r['sign'], r['i'], r['T']):r for r in G}
    assert len(G)==len(gap)==76
    for path, data in ((opt.windows, W), (opt.residues, Z), (opt.gap,G)):
        if path:
            assert read(path)==data
    keys=[(s,i,r) for s in (1,-1) for i in range(10,31) for r in range(4)]
    for group in (W, Z):
        assert [(r['sign'],r['i'],r['rule']) for r in group]==keys
    for w, z in zip(W, Z):
        s,i,k,M,P,R=(w[name] for name in ('sign','i','k','M','P','R'))
        assert k==13*i//25+isqrt(i) and P==2**k and R*P==M==2**(i-1)==z['M']
        t=w['T']
        assert t==z['T']==(5*i,8*i,12*i,i*i)[w['rule']]
        b=z['start']
        assert 4**b <= 4**i * 3**b and 4**(b+1)>4**i * 3**(b+1)
        assert w['den']==M*R
        assert 0<=w['within']<=w['den']//4
        assert w['within']==w['late_fast']+w['basin_fast']
        assert w['permanent']==w['basin_fast']+w['basin_late']==w['v5']+w['v17']
        assert 0<=w['mixed_permanent']<=P
        assert w['minority']*R<=2*w['within']<=2*w['minority']*R
        assert w['finite_late']+w['b5']+w['b17']<=M
        assert (w['finite_late']==0)==(w['max_K']<=t)
        assert 1<=w['first_max']<=M and basin(w['first_max'],s)==w['max_K']
        if i<=28 and w['rule']==0:
            old=earlier[s,i]
            assert old['raw_within']==w['within']
            assert old['lower_slow']-old['changed']==w['finite_late']+w['b5']+w['b17']
        assert z['budget']==4*(z['hit']-z['zero'])+z['cost']
        assert 0<=z['eligible']<=M and z['budget']>=z['eligible']*(t-b)
        assert w['within']<=z['variance_cap']<=w['den']//4
        assert z['slow']==w['finite_late']+w['b5']+w['b17']
        assert z['raw_within']==w['within']
        if i<=28 and w['rule'] in (0,2):
            g=gap[s,i,t]
            assert (g['start'],g['den'],g['h'],g['cut'])==(b,w['den'],t-b,(t-b+7)//8)
            assert g['split']==2*w['within']==g['both']+g['split_small']
            assert 0<=g['both']<=g['large_gap']==g['same_large']+g['both']<=g['den']
            assert g['split_small']>=0 and g['same_large']+g['split']<=g['den']
            assert 0<=g['odd_inputs']<=M*(t-b)
            assert abs(2*g['odd_inputs']-M*(t-b)-z['hit']+z['zero'])<=M
        assert z['slow']-z['missed']==z['alarm']-z['false_alarm']
        assert abs(z['alarm_within']-w['within'])<=(z['missed']+z['false_alarm'])*R
        assert min(z['alarm_within'],z['alarm'],z['missed'],z['false_alarm'])>=0
        assert z['alarm_within']<=w['den']//4
        if s>0:
            assert z['eligible']>=w['finite_late'] and not (w['b5']+w['b17'])
            assert z['missed']*(t-b)<=2*z['cost']
        else:
            assert z['eligible']==M and z['variance_cap']==w['den']//4
            assert (M-z['alarm'])*(t-b)<=2*z['cost']
    for j in range(0,len(W),4):
        w=W[j]
        assert all(r['permanent']==w['permanent'] for r in W[j:j+4])
        if w['i']<=opt.direct:
            regenerate(w['sign'], w['i'], W[j:j+4], Z[j:j+4], gap)
    print('168 window rows and 76 pair rows verified. Literal paths and pairs for both signs through i =',opt.direct)


if __name__=='__main__':
    if not __debug__:
        sys.exit('Run without -O to enable the checks.')
    p=argparse.ArgumentParser()
    p.add_argument('--direct',type=int,default=15,choices=range(10,29))
    p.add_argument('--windows',type=Path)
    p.add_argument('--residues',type=Path)
    p.add_argument('--gap',type=Path)
    verify(p.parse_args())
