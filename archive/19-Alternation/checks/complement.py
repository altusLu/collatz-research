"""Rational complementary cycles, clock-adapted residues and the exact entry identity."""
import argparse
from fractions import Fraction
from locks import check_csv, D, step, circles


def rational_rows():
    for d in (1,D):
        cycles=circles(d)
        for v,(_,idx,c) in cycles.items():
            if idx:continue
            a=u=0
            for j,x in enumerate(c):
                if x%2==0:
                    a+=1
                    u=3*u+(1<<j)
            y=Fraction(d*u,(1<<len(c))-3**a)
            w=y
            for x in c:
                assert w.denominator%2 and w.denominator%3
                assert (x+w.numerator)%2==1
                w=(3*w+d)/2 if w.numerator%2 else w/2
            assert y==w and (y.denominator==1)==(v==d)
            yield dict(d=d,root=v,period=len(c),odd_complement=a,
                       numerator_bits=y.numerator.bit_length(),denominator_bits=y.denominator.bit_length(),
                       num=y.numerator,den=y.denominator)


def finite_rows():
    for d in (1,D):
        for t in (0,1,4,16,64,128,240):
            # Practical depth strictly smaller than the uniform sufficient bound.
            k=16*(t+16)
            mod=1<<k
            nfast=nslow=0
            for n in list(range(1,129))+[d*j for j in range(1,33)]:
                y=n
                a=u=e=0
                in_at_start=int(n in (d,2*d))
                arrivals=0
                for j in range(k):
                    if j==t:
                        fast=y in (d,2*d)
                        assert int(fast)==in_at_start+arrivals
                    if j<t:
                        arrivals+=int(y==4*d)
                        e+=int(y%2==0)
                    if not y%2:
                        a+=1
                        u=3*u+(1<<j)
                    y=step(y,d)
                # The complementary word imposes 3^a Omega + d*u = 0 modulo 2^k.
                z=(-d*u*pow(3,e,mod)*pow(pow(3,a,mod),-1,mod))%mod
                if z>mod//2:z-=mod
                if fast:
                    nfast+=1
                    assert abs(z)<=1<<(k//16)
                else:
                    nslow+=1
                    assert abs(z)>1<<(k//16)
            yield dict(d=d,t=t,bits=k,entered=nfast,outside=nslow)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    for name,fn in (("rationals.csv",rational_rows),("heights.csv",finite_rows)):
        rows=list(fn())
        check_csv(name,rows,args.write)
        print(name,len(rows))
