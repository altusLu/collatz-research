"""Rigorous integer enclosures of all-source excess and clipped squares, including the infinite tail."""
from collections import Counter
from decimal import Decimal, localcontext
from pathlib import Path
from fractions import Fraction as F
import csv
import io
import sys

HERE=Path(__file__).resolve().parent
Q=1<<96
XMAX=1<<16
SAMPLES=[1<<j for j in (6,10,13,16)]


def step(x):
    return (3*x+1)//2 if x&1 else x//2


def columns(n):
    M=3**n
    D=2**n
    rows=[[] for _ in range(M+1)]
    for r in range(1,D+1):
        t=r
        a=0
        for _ in range(n):
            a+=t&1
            t=step(t)
        p=3**a
        b=t*D-r*p
        assert 0<=b<=M-D
        for u in range(t,M+1,p):
            rows[u].append((p,b))
    assert sum(map(len,rows))==4**n
    return rows


def ceil_div(p,q):
    return -(-p//q)


def cert(n):
    M,D=3**n,2**n
    excess=[0]*len(SAMPLES)
    uncertainty=0
    small=[0]*len(SAMPLES)
    tail_lo=tail_hi=0
    hist=Counter()
    for u,col in enumerate(columns(n)):
        if not col:
            continue
        total=sum(p for p,b in col)
        hist[total]+=1
        # From this first omitted y on, P <= total/(D*y-max b) <= 1/XMAX.
        bmax=max(b for _,b in col)
        L=max(8*M,ceil_div(4*total*XMAX+bmax,D))
        first=u+max(0,ceil_div(L-u,M))*M
        assert D*first-bmax>=total*XMAX
        for y in range(u,first,M):
            w=0
            for p,b in col:
                x=(D*y-b)//p
                assert x>0 and x*p==D*y-b
                w+=Q//x
            uncertainty+=len(col)
            for j,X in enumerate(SAMPLES):
                c=Q//X
                excess[j]+=max(0,w-c)
                small[j]+=min(w,c)**2
        # For a convex reciprocal square the trapezoid gives a lower
        # bound on the sum via integral+half of the first term. Midpoints
        # give the complementary upper bound using integral from -1/2.
        d=D*first
        a=D*M
        sq=Q*Q*total*total
        tail_lo+=sq//(a*d)+sq//(2*d*d)
        tail_hi+=ceil_div(2*sq,a*(2*(d-bmax)-a))
    assert sum(t*c for t,c in hist.items())==M*D
    assert 0<tail_lo<=tail_hi
    records=[]
    for j,X in enumerate(SAMPLES):
        lo,hi=excess[j],excess[j]+uncertainty
        s0=small[j]+tail_lo
        s1=small[j]+tail_hi+2*(Q//X)*uncertainty
        assert 0<=lo<=hi and 0<s0<s1
        if n==0:
            exact=sum((F(1,k) for k in range(1,min(X,2048)+1)),F())
            if X<=2048:
                assert lo<=Q*(exact-1)<=hi
        records.append((n,X,lo,hi,s0,s1))
    return records,hist


def calculate():
    rec=[]
    for n in (0,2,4,6,8):
        group,hist=cert(n)
        rec+=group
        with localcontext() as context:
            context.prec=38
            M=3**n
            ent=sum(Decimal(c*t)*(Decimal(t)/(2**n)).ln() for t,c in hist.items())/(M*2**n)
            assert ent>=0
            if '--report' in sys.argv:
                print("n",n,"entropy",f"{ent:.12f}")
                for _,X,lo,hi,s0,s1 in group:
                    center=Decimal(X).ln()+Decimal("0.5772156649015328606065120900824")-1
                    center+=n*(Decimal(2).ln()-Decimal(3).ln()/2)
                    print(X,f"{Decimal(lo)/Q-center:.10f}",f"{s0*X/Q**2:.10f}",f"{s1*X/Q**2:.10f}")
    stream=io.StringIO()
    w=csv.writer(stream,lineterminator="\n")
    w.writerow(("n","X","excess_lo_96","excess_hi_96","clipped_lo_192","clipped_hi_192"))
    w.writerows(rec)
    return stream.getvalue()


def occupancy():
    # Check B=V+R exactly on real orbits, including two nontrivial controls.
    for d in (1,-1,5,7237):
        for X in (31,256):
            for n in (12,512):
                visits=Counter()
                repeated=set()
                for x in range(1,X+1):
                    seen=set()
                    for _ in range(n):
                        x=(3*x+d)//2 if x&1 else x//2
                        if x in seen:
                            repeated.add(x)
                        seen.add(x)
                        visits[x]+=1
                assert sum(visits.values())==X*n
                v=r=b=0
                for y,t in visits.items():
                    if y<3:
                        continue
                    assert t<=X or y in repeated
                    v+=min(t,X)**2
                    r+=max(0,t-X)*X
                    b+=min(t*t,t*X)
                assert b==v+r and b<=n*X*X
                if d==1:
                    assert r==0
                if d==5 and n==512:
                    assert r>0


if __name__=="__main__":
    if not __debug__:
        sys.exit("Run without -O.")
    out=calculate()
    occupancy()
    if '--emit' in sys.argv:
        sys.stdout.write(out)
    else:
        assert out==(HERE/'excess.csv').read_text(encoding='utf-8')
        print("All 20 excess and clipped tail enclosures and sample occupancies passed.")
