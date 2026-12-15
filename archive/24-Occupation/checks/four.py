"""Exact binary fourth-moment bounds and two changes of weights for the four blocks."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
from itertools import product

from cycles import ln_interval
from finite import result
from ternary import convolve

HERE=Path(__file__).resolve().parent
H=18
S=10**16
P=F(11943,20000)
Q=F(6611,10000)
D=F(99972,100000)
E=F(99747,100000)


def source(w):
    a=x=0
    m=1<<len(w)
    for i,z in enumerate(w):
        if z:
            a+=1
            x-=pow(3,-a,m)<<i
    return x%m


def counts(h):
    # A complete period at length j+1 has lifts y and y+3^a at time j.
    a=[0]
    t=[0]
    for j in range(h):
        t=t+[y+3**v for y,v in zip(t,a)]
        a=[v+(y&1) for y,v in zip(t,a+a)]
        t=[((3*y+1) if y&1 else y)//2 for y in t]
    # Cross-check every word by direct parity, and the short levels by inversion.
    for x,(b,v) in enumerate(zip(a,t)):
        y=x
        k=0
        for j in range(h):
            k+=y%2
            y=(3*y+1)//2 if y%2 else y//2
        assert (k,y)==(b,v)
    if h<=9:
        assert all(a[source(w)]==sum(w) for w in product((0,1),repeat=h))
    return a


def packed(h,p,a):
    # Independent per-residue rounding upwards, then an exact integer square.
    b=[p**i*(1-p)**(h-i)*S for i in range(h+1)]
    table=[-(-u.numerator//u.denominator) for u in b]
    v=[table[k] for k in a]
    assert S<=sum(v)<S+(1<<h)
    digest=hashlib.sha256(b''.join(z.to_bytes(8,'little') for z in v)).hexdigest()
    w=convolve(v,2)
    if h<=7:
        assert w==[sum(v[i]*v[(j-i)%(1<<h)] for i in range(1<<h)) for j in range(1<<h)]
    return dict(bits=h,numer=p.numerator,denom=p.denominator,total=sum(v),peak=max(v),
                sha256=digest,pair_sq=sum(z*z for z in w))


def check(r,p,d):
    assert r["bits"]==H and F(r["numer"],r["denom"])==p
    assert len(bytes.fromhex(r["sha256"]))==32
    assert S<=r["total"]<S+2**H and 0<r["peak"]<=r["total"]
    val=F((1<<H)*r["pair_sq"],S**4)
    assert 1<=val<2
    a,b=ln_interval(2,22)
    lo,hi=ln_interval(val,6)
    assert 1-hi/(H*a)>d
    print("Weight",p,"log exponent >=",round(float(1-hi/(H*a)),12),">",d)


def constants():
    l2,u2=ln_interval(2)
    l3,u3=ln_interval(3)
    # The last segment contains r ones in v positions, r<=v<=lambda*r.
    s=4*ln_interval(Q*(1-P)/(P*(1-Q)))[0]/u3
    t=E-4*ln_interval((1-P)/(1-Q))[1]/l2
    assert s+min(t,t*l2/u3)>D
    ratio=ln_interval(P/(1-P))
    h=ln_interval(1/(1-P))[1]/l2-ratio[0]/u3
    cap=ratio[1]/l3
    g=1-h+(D-h)/3
    penalty=F(4,3*65536)*(cap+F(1,4))
    assert h<F(953412,10**6) and cap<F(359,1000)
    assert g>F(62024,10**6) and g-penalty>F(62012,10**6)
    print("Suffix exponent >=",float(s+min(t,t*l2/u3)),"h <=",float(h),
          "loss coefficient <=",float(cap),"saving >=",float(g),
          "with slope >=",float(g-penalty))


def small():
    # Verify carry evaluation separately from the fourfold convolution.
    for h in range(1,10):
        a=counts(h)
        if h<7:
            for p in (P,Q):
                packed(h,p,a)
        for w in product((0,1),repeat=h):
            count=sum(w)
            numerator=0
            d=0
            for j,z in enumerate(w):
                if z:
                    d+=1
                    numerator+=3**(count-d)<<j
            assert (numerator+3**count*source(w))%(1<<h)==0
            for c in range(h+1):
                # Subwords contribute at the corresponding binary places.
                assert (numerator+3**count*source(w[:c])
                        +2**c*3**sum(w[c:])*source(w[c:]))%(1<<c)==0
                left=sum(w[:c])
                z=sum((3**(count-sum(w[:j+1]))<<j) for j in range(c) if w[j])
                assert (numerator-z+2**c*3**(count-left)*source(w[c:]))%(1<<h)==0
    print("Checked short periods and all cuts to nine bits.")


def main():
    opt=argparse.ArgumentParser(description=__doc__)
    opt.add_argument("--write",action="store_true")
    args=opt.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    small()
    constants()
    a=counts(H)
    rows=[]
    for p,d in [(P,D),(Q,E)]:
        r=packed(H,p,a)
        check(r,p,d)
        rows.append(r)
    result("four.csv",rows,args.write)
    print("Both 18-bit fourth moments checked by integer convolution.")


if __name__=="__main__":
    main()
