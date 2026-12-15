"""Exact upward envelopes and carry-free convolution for the 12-digit certificate."""
from decimal import Decimal, localcontext, Inexact, Rounded
from fractions import Fraction as F
from pathlib import Path
import argparse
import csv
import hashlib

from cycles import ln_interval
from moments import data

ROOT = Path(__file__).resolve().parent
P, Q = 5, 8
SCALE = 10**12


def distribution(h):
    # For x != 0 (mod 3), use the odd gap law's recursion on an entire orbit
    # of multiplication by 2. Iterating from an upper bound keeps upper bounds.
    v = [SCALE]
    for j in range(1,h+1):
        q = 3**j
        prob = [0]*q
        x = 1
        bound = max(v)
        for _ in range(40):
            initial = bound
            # Starting at x=1 with a bound for mu_j(1), move backwards around
            # the cycle. The predecessor of 1 is 2^{-1} mod q.
            for _ in range(2*q//3):
                raw = P*v[(x-1)//3] if x%3==1 else 0
                new = (x+(q if x&1 else 0))//2
                bound = (raw+(Q-P)*bound+Q-1)//Q
                prob[new] = bound
                x = new
            assert x==1 and bound<=initial
            if initial==bound:
                break
        for x,b in enumerate(prob):
            assert (b>0)==(x%3!=0)
            r = 2*x%q
            raw = P*v[(r-1)//3] if r%3==1 else 0
            assert Q*b >= raw+(Q-P)*prob[r]
        assert SCALE <= sum(prob) <= SCALE+2*q
        v=prob
    return v


def convolve(v,power):
    # This uses Decimal as an exact big-integer multiplication engine.
    # The input is a base-10^width polynomial and no carries are possible.
    width = len(str(sum(v)**power))
    q=len(v)
    digits=power*q*width
    with localcontext() as ctx:
        ctx.prec=digits+10
        ctx.Emax=ctx.prec
        ctx.traps[Inexact]=True
        ctx.traps[Rounded]=True
        chunks=''.join(str(x).zfill(width) for x in reversed(v))
        z=Decimal(chunks)
        val=z*z
        if power==3:
            val=val*z
        else:
            assert power==2
        packed=format(val,"f").zfill(digits)
        assert len(packed)==digits and packed.isdigit()
    out=[0]*q
    for j in range(power*q):
        out[j%q]+=int(packed[digits-(j+1)*width:digits-j*width])
    assert sum(out)==sum(v)**power
    if q<=3**5:
        ans=[1]+[0]*(q-1)
        for _ in range(power):
            ans=[sum(ans[j]*v[(i-j)%q] for j in range(q)) for i in range(q)]
        assert ans==out
    return out


def row(h):
    v=distribution(h)
    digest=hashlib.sha256(b''.join(n.to_bytes(8,"little") for n in v)).hexdigest()
    triple=convolve(v,3)
    return [h,len(v),sum(v),max(v),digest,sum(n*n for n in triple)]


def certify(r):
    h,q,area,mx,digest,E=r
    assert q==3**h and SCALE<=area<=SCALE+2*q and 0<mx<=SCALE
    assert len(bytes.fromhex(digest))==32 and E>0
    assert area**6<=q*E<=q*area**6
    if h==12:
        # E / SCALE^6 < 3^(-.9861 h).
        assert E**10000 * 3**(h*9861) < SCALE**60000


def constants():
    assert (F(1,2)*(1+F(1,4)**6))**10000 < F(1,2)**9861
    a,b = ln_interval(2)
    c,d = ln_interval(3)
    e,f = ln_interval(F(5,4))
    # -alpha log2(5/8) - (1-alpha) log2(3/8)


    # Equivalent exact simplification H=4 - log2(3) - log_3(5).
    lower = 4-d/a-(2*b+f)/c
    upper = 4-c/b-(2*a+e)/d
    assert F(949,1000)<lower<upper<F(95007,100000)
    assert 1-upper+(F(9861,10000)-upper)/5 > F(571,10000)
    print("Upper bound on cross entropy",float(upper),"exponent above",.0571)


def main():
    if not __debug__:
        raise RuntimeError("Do not use -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--write",type=Path)
    opts=parser.parse_args()
    constants()
    hs=(1,2,3,4,5,8,10,12)
    if opts.write:
        with opts.write.open("x",encoding="ascii",newline="") as f:
            writer=csv.writer(f,lineterminator="\n")
            writer.writerow(["h","q","upper_mass","max_entry","sha256_u64le","sixth_numerator"])
            for h in hs:
                r=row(h)
                print("computed",h,r[2],r[-1],flush=True)
                certify(r)
                writer.writerow(r)
        return
    rows=data("ternary.csv")
    assert len(rows)==len(hs)
    for h,line in zip(hs,rows):
        r=[str(x) if k=="sha256_u64le" else int(x) for k,x in line.items()]
        assert r[0]==h
        certify(r)
        if opts.full or h<=8:
            assert row(h)==r
        else:
            v=distribution(h)
            assert sum(v)==r[2] and max(v)==r[3]
            assert hashlib.sha256(b''.join(x.to_bytes(8,"little") for x in v)).hexdigest()==r[4]
    print("Ternary integer envelopes to 12 digits; convolution through",12 if opts.full else 8)


if __name__=="__main__":
    main()
