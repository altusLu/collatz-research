"""Offline elementary checks. Existing data are read-only. No third-party packages."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import argparse
import csv
import json
import subprocess
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def rows(name):
    with (ROOT/name).open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)


def T(x,A=1):
    return (3*x+A)//2 if x&1 else x//2


def odd_word(x,j,A=1):
    word=0
    for i in range(j):
        word|=(x&1)<<i
        x=T(x,A)
    return word


def complement(x,k,A):
    # Invert the finite affine numerator, without inspecting any terminal cycle.
    a,b=1,0
    for i in range(k):
        if not x&1:
            a,b=3*a,3*b+(A<<i)
        x=T(x,A)
    return -b*pow(a,-1,1<<k)%(1<<k)


def path(x,A):
    seen={}
    while x not in seen:
        assert len(seen)<5000
        seen[x]=len(seen)
        x=T(x,A)
    vals=list(seen)
    return vals,seen[x]


def check_rational(x,A,z):
    # Given the initial rational, prove the infinite parity assertion by closure.
    vals,cut=path(x,A)
    for i,u in enumerate(vals):
        if i==cut:
            anchor=z
        assert z.denominator&1 and (u-z.numerator)&1
        z=z/2 if u&1 else (3*z+A)/2
    assert anchor==z
    return min(vals[cut:])


def omega(x,A):
    vals,cut=path(x,A)
    # Compose the inverse maps on the loop. Solve y = p*y+q.
    p,q=F(1),F(0)
    for u in reversed(vals[cut:]):
        if u&1:
            p,q=2*p,2*q
        else:
            p,q=2*p/3,(2*q-A)/3
    z=q/(1-p)
    for u in reversed(vals[:cut]):
        z=2*z if u&1 else (2*z-A)/3
    root=check_rational(x,A,z)
    assert (root==A)==(x%A==0)
    d=sum(1 for u in vals[:cut] if u%2==0) if root==A else None
    return z,d


def height_and_product():
    count=0
    for k in range(1,13):
        m=1<<k
        lookup={odd_word(x,k):x for x in range(1,m+1)}
        assert len(lookup)==m
        for key,r in lookup.items():
            s=lookup[key^(m-1)]%m
            assert complement(r,k,1)==s
            for x in (r,r+m):
                for y in (s-m,s,s+m):
                    if (x,y) in ((1,2),(2,1)):
                        continue
                    assert 16*(k+1)*x*max(1,abs(y))*3**k>=4**k
                    count+=1
    assert omega(4,1)==(F(1,3),1)
    assert 3**5<2**8 and 11**2<2**7 and 6**4>2*5**4
    # Verify the constant bounds at L=4 and the positive derivative there.
    assert 1376*16>100*(35*4+33) and 2*1376*4>3500
    assert 2*11*(2+11)<=2**9
    cases=direct=0
    small=[]
    for L in range(1,11):
        k=512*L*L
        cap=8*L
        maximum=0
        for A in (1,11):
            for x in range(1,(1<<L)+1):
                z,D=omega(x,A)
                a,b=z.numerator,z.denominator
                if L<=3:
                    y=x
                    left=cap
                    for j in range(1,1000):
                        left-=y%2==0
                        y=T(y,A)
                        if not left: break
                    assert not left
                    maximum=max(maximum,j)
                if L<=4:
                    r=complement(x,k,A)
                    assert (b*r-a)%(1<<k)==0
                for d in range(cap+1):
                    v=a*3**d
                    low=D is not None and D<=d
                    assert (v%b==0)==low
                    if low:
                        assert abs(v)//b<=A<<(5*d+2) and (A<<(5*d+2)).bit_length()<=k//8
                    else:
                        # A nonzero multiple b*w-v of 2^k forces |w|>2^(k/8).
                        assert max(abs(v).bit_length(),b.bit_length()+k//8)<k
                    if L<=4:
                        c=3**d*r%(1<<k)
                        H=min(c,(1<<k)-c)
                        assert (H<=1<<(k//8))==low
                        direct+=1
                    cases+=1
        if L<=3: small.append(maximum)
    assert small==[16,41,58]
    return {'C01':dict(word_depths=[1,12],example='Omega(4)=1/3'),
            'C02':dict(signed_product_cases=count),
            'C03':dict(k='512 L^2',L=[1,10],offsets=[1,11],all_d_cases=cases,
                       direct_word_cases=direct,max_j_small=small)}


# Positive closed intervals [lo/SCALE,hi/SCALE] with directed rounding.
SCALE=10**28


class Interval:
    def __init__(self,a,b=None):
        if b is not None:
            self.lo,self.hi=a,b
        else:
            f=F(a)*SCALE
            self.lo=f.numerator//f.denominator
            self.hi=-(-f.numerator//f.denominator)
        assert self.hi>=self.lo>=0

    def __add__(self,other):
        return Interval(self.lo+other.lo,self.hi+other.hi)

    def __mul__(self,other):
        return Interval(self.lo*other.lo//SCALE,-(-self.hi*other.hi//SCALE))

    def sqrt(self):
        a,b=self.lo*SCALE,self.hi*SCALE
        return Interval(isqrt(a),isqrt(b-1)+1 if b else 0)

    def check_archived(self,value):
        x=F(value)*SCALE
        assert self.lo-SCALE//10**12<=x<=self.hi+SCALE//10**12


def D1(n):
    d=0
    for _ in range(5000):
        if n<3:
            return d
        d+=n%2==0
        n=T(n)
    raise ValueError('unresolved D')


@lru_cache(None)
def weights(J):
    I=Interval
    K=I(F(1,2)).sqrt()
    rho=(I(2).sqrt()+I(6).sqrt())*I(F(1,4))
    q=I(F(3,4)).sqrt()
    assert rho.hi<I('0.966').lo and q.hi<I('0.8661').lo and K.hi<I('0.7072').lo
    assert 1+F('0.7072')/F('0.034')*(1+1/(4*F('0.1339')))<61
    coeff=[(I(1),I(1),I(1))]
    for _ in range(J):
        a,b,c=coeff[-1]
        coeff.append((rho*a+I(F(1,4))*b,q*b,c+K*a))
    W=[]
    for j in range(J+1):
        a,b,c=coeff[J-j]
        layer=[]
        for word in range(1<<j):
            x=y=F()
            for i in range(j):
                if (word>>i)&1:
                    x,y=(3*x+1)/2,y/2
                else:
                    x,y=x/2,(3*y+1)/2
            S=I(x).sqrt()+I(y).sqrt()
            P=I(x*y).sqrt()
            layer.append(c+a*S+b*P)
        W.append(layer)
    for j in range(1,J):
        for w,v in enumerate(W[j]):
            assert W[j+1][w].hi+W[j+1][w+(1<<j)].hi<2*v.lo
    # At j=0 both children have exactly S=K and P=0. Use equality algebraically.
    return W


def potential():
    summaries={(int(r['L']),F(r['rate'])):r for r in rows('03-Joint/checks/summary.csv')}
    energy={(int(r['L']),F(r['rate']),int(r['j'])):r for r in rows('03-Joint/checks/energy.csv')}
    ref={(int(r['A']),int(r['L'])):r for r in rows('04-Symmetry/checks/prefix.csv')}
    nodes=roots=pure=positive=controls=0
    neg_cycles=((1,),(5,7,10),(17,25,37,55,82,41,61,91,136,68,34))
    for cyc in neg_cycles:
        assert all(T(x,-1)==y for x,y in zip(cyc,cyc[1:]+cyc[:1]))
    neg={x:int(cyc[0]!=1) for cyc in neg_cycles for x in cyc}
    def negative(x):
        for _ in range(5000):
            if x in neg:
                return neg[x]
            x=T(x,-1)
        raise ValueError('unresolved signed control')
    D=[0]+[D1(x) for x in range(1,(1<<16)+1)]
    for L in range(10,17):
        J=L//2
        n=1<<L
        B=1<<J
        m=n//B
        W=weights(J)
        words={A:[odd_word(r,J,A) for r in range(B)] for A in (1,11,-1)}
        for r in words.values():
            assert sorted(r)==list(range(B))
        for rate in (F(5,2),3,4,8):
            total=[0]*B
            cut=int(rate*L)
            for x in range(1,n+1):
                total[words[1][x%B]]+=D[x]>cut
            row=summaries[L,rate]
            assert int(row['count'])==sum(total) and int(row['cutoff'])==cut
            for j in range(J,-1,-1):
                size=n>>j
                p=[F(v,size) for v in total]
                var=[v*(1-v) for v in p]
                psi=[(w*Interval(v)).sqrt() for w,v in zip(W[j],var)]
                log=energy[L,rate,j]
                q=sum(psi,Interval(0))*Interval(F(1,1<<j))
                q.check_archived(log['mean_psi'])
                Interval(sum(var)/(1<<j)).check_archived(log['mean_conditional_variance'])
                if j==J:
                    q.check_archived(row['Q'])
                    Interval(sum(var)/B).check_archived(row['B'])
                else:
                    for i,v in enumerate(var):
                        left,right=i,i+(1<<j)
                        e=(child_p[left]-child_p[right])**2/4
                        assert (child_v[left]+child_v[right])/2==v-e
                        # Multiply the three-term identity by four and cancel the
                        # same mixed square root on each side. Check both endpoints.
                        v0,v1=child_v[left],child_v[right]
                        for end in ('lo','hi'):
                            w=getattr(W[j][i],end)
                            w0,w1=(getattr(W[j+1][a],end) for a in (left,right))
                            assert (4*w*v-w0*v0-w1*v1 ==
                                    4*w*e+2*(v-e)*(2*w-w0-w1)+w0*v1+w1*v0)
                        if not v:
                            assert child_psi[left].hi==child_psi[right].hi==0
                            pure+=1
                        elif j==0 and not e:
                            assert child_p[left]==child_p[right]
                            roots+=1
                        else:
                            assert child_psi[left].hi+child_psi[right].hi<2*psi[i].lo
                            positive+=1
                        nodes+=1
                child_p,child_v,child_psi=p,var,psi
                if j:
                    half=1<<(j-1)
                    total=[a+b for a,b in zip(total[:half],total[half:])]
        for A in (1,11,-1):
            cnt=[0]*B
            for x in range(1,n+1):
                bit=negative(x) if A==-1 else (x%A!=0 or D[x//A]>8*L)
                cnt[words[A][x%B]]+=bit
                controls+=1
            within=sum(2*a*(m-a) for a in cnt)
            opp=sum(2*a*(m-b) for a,b in zip(cnt,reversed(cnt)))
            diff=sum((a-b)**2 for a,b in zip(cnt,reversed(cnt)))
            assert opp==within+diff
            row=ref[A,L]
            assert sum(cnt)==int(row['high_count'])
            for key,value in [('within_disagreement',within),('opposite_disagreement',opp),
                              ('odd_component_sq',diff)]:
                Interval(F(value,m*n)).check_archived(row[key])
    assert nodes==pure+roots+positive
    special=list(rows('04-Symmetry/checks/small_odd.csv'))
    assert [int(v['u']) for v in special]==list(range(-1,34,2))
    for row in special:
        u=int(row['u'])
        z=F(int(row['numerator']),int(row['denominator']))
        assert check_rational(u,11,z)==int(row['cycle_min'])
        assert abs(z.numerator)+z.denominator==int(row['size'])<2**25
        assert (z.denominator==1)==(u==11)
    assert check_rational(1,1,F(2))==check_rational(3,1,F(-4,9))==1
    return {'C04':dict(L=[10,16],nodes=nodes,pure=pure,strict=positive,root_equal=roots,
                       rounding_scale=str(SCALE),historical_abs_tolerance='1e-12'),
            'C05':dict(exceptional_11=len(special),max_size=max(int(v['size']) for v in special),
                       control_cases=controls,negative_cycles=neg_cycles)}


def slack():
    data=defaultdict(list)
    for r in rows('08-Coalescence/checks/cells.csv'):
        x={k:int(v) for k,v in r.items()}
        data[x['L'],x['s']].append(x)
    rows_checked=0
    peaks={}
    for (L,s),group in data.items():
        one=two=three=q=F()
        late=e=0
        N=1<<L
        assert sum(x['size']*x['cells'] for x in group)==N
        for x in group:
            m,b,c,h,u,n=[x[k] for k in ('size','slow','mid','cross_met','slow_disjoint','cells')]
            a=m-b
            v=max(a,b)
            assert 0<=h<=a*c<=a*b*n and 0<=u<=n*b*(b-1)//2
            one+=F(v*c-h,v)
            two+=F((a*b*n-h)*abs(a-b),m*v)
            three+=F(2*u,m)
            q+=F(2*(a*b*n-h+u),m)
            late+=c
            e+=n*min(a,b)
            rows_checked+=1
        assert one+two+three==q+late-e and min(one,two,three)>=0
        if (L,s) in ((24,4),(25,5),(28,5)):
            peaks[str(L)]=[str(p/N) for p in (one,two,three)]
    assert len(data)==46
    return {'C06':dict(groups=len(data),cells_rows=rows_checked,three_slacks=peaks)}


def classes():
    def follow(x,h):
        word=[]
        for _ in range(h):
            assert x%2 and x>0
            a=3*x+1
            b=(a&-a).bit_length()-1
            word.append(b)
            x=a>>b
        return x,word
    gaps=[]
    seen=set()
    for row in rows('09-Predecessors/checks/witnesses13.csv'):
        x,E,C,y,r,h,F0,D,z=(int(row[k]) for k in ('x','E','C','y','r','h','F','D','z'))
        assert 0<z<x<(2<<E) and 0<h<13 and y%3**13==r
        assert (y<<E)==3**13*x+C and (y<<F0)==3**h*z+D
        end,w=follow(x,13)
        alt,other=follow(z,h)
        assert end==alt==y and sum(w)==E and sum(other)==F0
        assert row['word']=='-'.join(map(str,w)) and row['word'] not in seen
        seen.add(row['word'])
        dx,dz=2<<E,(2<<F0)*3**(13-h)
        assert dx>dz and follow(x+dx,13)==(y+2*3**13,w)
        assert follow(z+dz,h)==(y+2*3**13,other)
        gaps.append((x-z,x,z,dx-dz))
    assert len(seen)==5262 and min(gaps)[:3]==(8,167,159)
    thresholds={}
    for d in (13,15,16,17):
        thresholds[d]=str(max([F(d,3)]+[F(d*3**j,3*((1<<(3**j).bit_length())-3**j))
                                       for j in range(1,d+1)]))
    assert thresholds[15]=='1215/13'
    return {'C07':dict(classes=len(seen),smallest_margin=min(gaps)[:3],
                       minimum_slope_increment=min(r[3] for r in gaps),thresholds=thresholds)}


def clocks_and_meetings():
    checked=0
    for n in range(1,2**14+1):
        z=n
        k=r=s=0
        num=den=1
        odd=set()
        while z!=1:
            if z&1:
                assert z not in odd
                odd.add(z)
                num*=3*z+1
                den*=3*z
                s+=1
            z=T(z)
            k+=1
            assert k<10000
        z=n
        while z!=1:
            z=3*z+1 if z&1 else z//2
            r+=1
            assert r<20000
        assert r==k+s and (den<<k)==n*3**s*num
        checked+=1

    def track(x,t):
        seq=[x]
        while len(seq)<=t or seq[-1]!=1:
            seq.append(T(seq[-1]))
            assert len(seq)<10000
        return seq,seq.index(1)
    witnesses={}
    for L in range(10,15):
        k=13*L//25+isqrt(L)
        t=8*L
        N=1<<L
        met=miss=0
        for v in range(1,N//2+1):
            b,q=track(v,t)
            if q<=t:
                continue
            lower=set(b[k:t+1])
            for u in range(N//2+1+((v-1)%(1<<k)),N+1,1<<k):
                a,p=track(u,t)
                if p>t:
                    continue
                pos=p-(q-t)
                hit=not lower.isdisjoint(a[k:t+1])
                assert hit==(pos>=k and a[pos]==b[t])==(b[t] in a[k:p])
                assert not hit or q<=p+t-k
                met+=hit
                miss+=not hit
        witnesses[str(L)]=[met,miss]
    assert witnesses['10']==[18,5]
    return {'C08':dict(ordinary_and_shortcut=checked,met_and_missed=witnesses)}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true',help='regenerate the local certificate summary')
    p.add_argument('--full',action='store_true',help='also replay VIII and both IX enumerations')
    opt=p.parse_args()
    results={}
    for fn in (height_and_product,potential,slack,classes,clocks_and_meetings):
        r=fn()
        print(r,flush=True)
        results.update(r)
    raw=(json.dumps(results,indent=2)+'\n').encode('ascii')
    file=HERE/'certificates.json'
    if opt.full:
        for rel in ('08-Coalescence/checks/verify.py','09-Predecessors/checks/sieve.py',
                    '09-Predecessors/checks/audit.py'):
            subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/rel)],cwd=ROOT,check=True)
    if opt.write:
        file.write_bytes(raw)
    if file.read_bytes()!=raw:
        raise SystemExit('Stored certificates differ from recomputed results')
    print('C01-C08 offline checks passed.')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Do not disable assertions')
    main()
