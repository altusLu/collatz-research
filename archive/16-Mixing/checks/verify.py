"""Independent scalar and pair checks for the three maps and all six +5 filters."""
from collections import Counter
import csv
from fractions import Fraction
from math import isqrt
from pathlib import Path

BASE = Path(__file__).resolve().parent
PERIODS = {1:{1:(2,1)}, -1:{1:(1,1),5:(3,2),17:(11,7)},
           5:{1:(3,1),5:(2,1),19:(5,3),23:(5,3),187:(27,17),347:(27,17)}}
SCALE = {1:2,-1:33,5:270}


def T(d,x):
    return (3*x+d)//2 if x&1 else x//2


def trace(d,x,h):
    w = [x]
    for _ in range(h):
        w.append(T(d,w[-1]))
    z = next(t for t,v in enumerate(w) if v in PERIODS[d])
    root = w[z]
    q,a = PERIODS[d][root]
    odds = sum(y&1 for y in w[:-1])
    alt = sum(y&1 for y in w[:-1:2])-sum(y&1 for y in w[1:-1:2])
    mod = sum(int(y%4 == -d%4)-int(y%4==0) for y in w[:-1])
    assert mod == 2*odds-h-(x%2)+(w[-1]%2)
    rate = SCALE[d]*a//q
    assert abs(q*odds-a*h) <= q*(z+q)
    return (z,root,odds,alt,mod,rate)


def inside(x,f):
    return f==0 or (f==1 and x%5!=0) or (f>1 and x%5==f-1)


def scalar(row,all_points):
    d,j,k,h = (row[key] for key in ('bias','j','k','h'))
    total=Counter()
    for c in range(1,2**k+1):
        group=[all_points[x] for x in range(c,2**(j-1)+1,2**k) if inside(x,row['filter'])]
        for t,y,a,b,score,u in group:
            total['starts']+=1
            total['max_entry']=max(total['max_entry'],t)
            total['after_h']+= t>h
            total['odds']+=a
            total['score']+=score
            total['point_err']+=(SCALE[d]*a-h*u)**2
            for _,z,p,q,_,v in group:
                total['pairs']+=1
                total['cycle_sum']+=u
                total['dc_sq']+=(a-p)**2
                total['pi_sq']+=(b-q)**2
                total['cycle_sq']+=(u-v)**2
                if y==z:
                    total['same_sq']+=(a-p)**2
                else:
                    total['cross']+=1
                    if u==v:
                        total['flat_pairs']+=1
                        total['flat_sq']+=(a-p)**2
    for key in list(row)[7:]:
        assert row[key]==total[key],(d,j,key,row[key],total[key])


def check_algebra():
    for d,roots in PERIODS.items():
        seen=set()
        for root,(p,a) in roots.items():
            vals=[root]
            for _ in range(1,p):
                vals.append(T(d,vals[-1]))
            assert T(d,vals[-1])==root and len(set(vals))==p
            assert min(vals)==root and not seen.intersection(vals)
            assert sum(x&1 for x in vals)==a
            assert (3**a < 2**p) == (d>0)
            seen.update(vals)
        for x in range(1,1025):
            assert (x%4==-d%4)-(x%4==0)==(x%2)+(T(d,x)%2)-1
            if d==5:
                assert (x%5==0) == (T(d,x)%5==0)
                assert T(5,5*x)==5*T(1,x)
            if x&1 and d==1 and x<32:
                y=x
                for _ in range(1000):
                    if y==1:break
                    y=T(d,y)
                assert y==1
    a=[3]
    while a[-1]!=19 and len(a)<100:
        a.append(T(5,a[-1]))
    assert 7 in a and a[-1]==19 and len(set(a))==len(a)
    assert 32**8 < (9**8)*(2**15)
    assert Fraction(89,100)*Fraction(8,15) > Fraction(1,3)+Fraction(712,5103)
    assert Fraction(89,189)*Fraction(8,27)==Fraction(712,5103)>Fraction(1,8)
    assert 97**5 < 256*32**5
    # The coset correction chooses one of four successive exponents of 3.
    for u in range(1,5):
        for v in range(1,5):
            for t in range(4):
                assert sum(pow(3,20-e,5)*u%5==pow(2,t,5)*v%5 for e in range(4,8))==1


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    check_algebra()
    with (BASE/'waves.csv').open(encoding='ascii',newline='') as f:
        data=[{k:int(v) for k,v in row.items()} for row in csv.DictReader(f)]
    rows={(d['bias'],d['r'],d['j'],d['filter']):d for d in data}
    expected={(b,r,j,f) for b in PERIODS for r in (12,16,20,24,26)
              for j in (r,89*r//100) for f in range(6 if b==5 else 1)}
    assert set(rows)==expected and len(rows)==len(data)
    checks=points=pairs=0
    for key,row in rows.items():
        d,r,j,f=key
        k=13*j//25+isqrt(j)
        R=2**(j-1-k)
        h,n,m,u=(row[a] for a in ('h','pairs','starts','unit'))
        assert h==2*r*r and k==row['k'] and u==SCALE[d]
        assert row['after_h']==0 and row['max_entry']<=h
        assert 0<=row['odds']<=m*h and abs(row['score']-2*row['odds']+m*h)<=m
        assert 0<=row['dc_sq']+row['pi_sq']<=n*h*h//2
        assert 0<=row['same_sq']+row['flat_sq']<=row['dc_sq']
        assert 0<=row['flat_pairs']<=row['cross']<=n-m
        assert row['cycle_sq']<=n*u*u//2 and row['cycle_sum']<=n*u
        if f==0:
            assert m==2**(j-1) and n==m*R
        else:
            # Sum the squared sizes without traversing the orbits.
            ns=[]
            for a in range(5):
                q=(2**k+((5-a)%5))//5 if a else 2**k//5
                per=R//5*(4 if f==1 else 1)+sum(inside(a+t*(2**k),f) for t in range(R%5))
                ns.append((q,per))
            assert sum(q for q,_ in ns)==2**k
            assert sum(q*size for q,size in ns)==m and sum(q*size**2 for q,size in ns)==n
        # Reverse triangle inequality for the difference norm, no floats.
        # Conditional pair sizes can differ after filtering. Use the largest one.
        mx=R if not f else max(size for _,size in ns)
        x,y,b=row['dc_sq']*u*u,row['cycle_sq']*h*h,2*mx*row['point_err']
        assert x+y<=b or (x+y-b)**2<=4*x*y
        if d==1:
            assert row['cross']==row['cycle_sq']==0
        if j<=14:
            if f==0:
                obs={x:trace(d,x,h) for x in range(1,2**(j-1)+1)}
            scalar(row,obs)
            checks+=1; points+=m; pairs+=n
    print('OK',len(data),'rows, scalar rows',checks,'starts with filters',points,'ordered pairs',pairs)


if __name__=='__main__':
    main()
