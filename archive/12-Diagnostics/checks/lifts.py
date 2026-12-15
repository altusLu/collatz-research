"""Reverse recurrence for prefix multiplicities. Check the signed reflection and
explicit uncovered representatives without using native clocks."""
import csv
from collections import Counter
from math import comb,isqrt
from pathlib import Path
import argparse

HERE=Path(__file__).resolve().parent

def table(path):
    with path.open(encoding='utf-8-sig',newline='') as fp:
        return [{k:int(v) for k,v in r.items()} for r in csv.DictReader(fp)]


def step(z,sign=1):
    return (3*z+sign)//2 if z%2 else z//2


def walk(z,b):
    path=[z]
    for _ in range(b):
        path.append(step(path[-1]))
    return path


def image(r,k,sign):
    a=0
    for _ in range(k):
        a+=r%2
        r=step(r,sign)
    return a,r


def direct_units(L,k,P,R):
    # Evaluate the existential coverage definition for every unit c, including
    # those with no binary prefix. All paths are truncated at a finite window.
    out=[0,0,0]
    for c in range(1,P):
        if not c%3:
            continue
        union=set()
        for t in range(R,2*R):
            seq=walk(c+t*P,5*L-k)
            if 1 in seq:
                union.update(seq[:seq.index(1)+1])
        out[0]+=not union
        for t in range(R):
            out[c%3]+=union.isdisjoint(walk(c+t*P,8*L-k))
    return out


def back(k,s,sign):
    # Last input even: its residue is 2*c. Last input odd: it is (2*c-sign)/3.
    # Each admissible previous residue admits exactly one lift with that parity.
    old=[Counter({1:1})]+[Counter() for _ in range(s)]
    for depth in range(1,k+1):
        new=[Counter({1:1})]+[Counter() for _ in range(s)]
        for a in range(1,min(s,depth)+1):
            p=3**a
            for c in range(1,p):
                if c%3==0: continue
                n=old[a][2*c%p]
                if (2*c-sign)%3==0:
                    x=(2*c-sign)//3
                    n+=old[a-1][(x-1)%(p//3)+1]
                if n:
                    new[a][c]=n
        old=new
    return old[s]


def verify(replay=None):
    rows=table(HERE/'progressions.csv')
    if replay:
        assert table(replay)==rows
    assert [r['L'] for r in rows]==list(range(10,37))
    old={(r['L'],r['odd']):r for r in table(HERE/'counts.csv') if r['sign']==1}
    memo={}
    for r in rows:
        L,k,s,P,R=(r[f] for f in ('L','k','odd','P','R'))
        assert k==13*L//25+isqrt(L) and P==3**s and R==2**(L-k-1)
        assert s==min(a for a in range(1,k+1) if k<=4*a<=3*k and (k-2*a)**2<=4*a)
        if (k,s) not in memo:
            pos=back(k,s,1)
            neg=back(k,s,-1)
            assert pos==Counter({P-c:w for c,w in neg.items()})
            if k<=16:
                for sign,d in ((1,pos),(-1,neg)):
                    assert d==Counter(c for x in range(1,2**k+1)
                                       for h,c in [image(x,k,sign)] if h==s)
            memo[k,s]=pos
        pos=memo[k,s]
        assert sum(pos.values())==r['classes']==comb(k,s)
        assert len(pos)==r['states'] and r['clock_cap']==2*P*R
        assert r['uncovered']==r['ontime_no_fast']+r['late_missed']
        assert 0<=r['late_missed']<=r['late']<=R*r['classes']
        units=r['unit_miss1']+r['unit_miss2']
        if L<=21:
            assert direct_units(L,k,P,R)==[r[n] for n in ('empty_units','unit_miss1','unit_miss2')]
        realized=units-r['unrealized_misses']
        assert 0<=r['unrealized_misses']<=(2*P//3-len(pos))*R
        assert r['bad_states']<=realized<=R*r['bad_states']
        assert realized*min(pos.values())<=r['uncovered']<=realized*max(pos.values())
        if L<=28:
            h=old[L,s]
            for name in ('classes','fast','late','empty_classes','ontime_no_fast'):
                assert h[name]==r[name]
            assert h['late']-h['covered_late']==r['late_missed']
        c,q=r['first_c'],r['first_q']
        assert bool(c)==bool(r['uncovered'])
        if c:
            assert c in pos and q<R
            v=c+q*P
            lower=set(walk(v,8*L-k))
            good=0
            for t in range(R,2*R):
                upper=walk(c+t*P,5*L-k)
                if 1 in upper:
                    good+=1
                    assert lower.isdisjoint(upper)
            if L==36:
                assert v==39543182 and good==1632
                assert walk(v,333).index(1)==333 and walk(v,264)[-1]==7082599
                x=29120+(q<<k)
                assert x==33705456064 and image(x,k,1)==(s,v)
                assert walk(x,357).index(1)==357
        if L in (27,28,29,36):
            print(L,'uncovered',r['uncovered'],'/',R*r['classes'],'unit',units,'/',2*P*R//3)
    print('27 scales. Signed prefix weights and all recorded failure examples checked.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay',type=Path)
    verify(parser.parse_args().replay)
