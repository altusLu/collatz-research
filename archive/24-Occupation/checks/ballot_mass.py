"""Reconstruct the short layers from 3-adic congruences, with optional integer replay."""
import argparse
import csv
import re
import subprocess
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4

from ballot import counts
from cycles import ln_interval
from ladder import congruence_words, first_fail, SCORE

HERE=Path(__file__).resolve().parent
SCALE=1<<80
FIELDS="score,depth,points,units,minimum,leaves,top_leaves,D_hi,D_lo,mass_hi,mass_lo,top_hi,top_lo"


def constants():
    src=(HERE/"ballot_mass.cpp").read_text(encoding="ascii")
    table=list(map(int,re.search(r"logfloor\[\]=\{([0-9,]+)\}",src)[1].split(",")))
    assert table==[pow(3,128*a).bit_length()-1 for a in range(29)]
    assert tuple(map(int,re.search(r"unsigned c\[\]=\{([0-9,]+)\}",src)[1].split(",")))==SCORE
    assert (1<<28)*3**28<1<<80
    assert (1<<28)*(1<<28)<1<<64
    assert SCALE*(1<<28)*29*2 < 1<<128
    # d=1: x<=2^m * b, and x >= b-62 for all admitted words.
    assert (1+F(1,186))**128<2


def naive(m,sharp):
    # Forward word, then solve one congruence per admissible reverse word.
    charge=SCORE if sharp else (1,1,1,1)
    allowed=congruence_words(m,sharp)
    vals=[0]*8
    for b in range(129,2**m+1):
        if first_fail(b,1,charge,m):
            continue
        vals[0]+=1
        if b%3:
            vals[1]+=1
            vals[2]=vals[2] or b
            vals[5]+=SCALE//b
        for a,A,D in allowed[b%2]:
            if b%A!=a:
                continue
            x,r=divmod((b<<m)-D,A)
            assert not r and 0<x<=1<<(2*m)
            vals[3]+=1
            vals[6]+=SCALE//x
            if b>1<<(m-1):
                vals[4]+=1
                vals[7]+=SCALE//x
    return tuple(vals)


def inspect(path,n=28):
    constants()
    N,cut=counts(128)
    with path.open(encoding="ascii",newline="") as f:
        data=csv.reader(f)
        assert next(data)==FIELDS.split(",")
        table=[list(map(int,r)) for r in data]
    assert [(s,m) for s,m,*rest in table]==[(s,m) for s in (0,1) for m in range(8,n+1)]
    out={}
    for row in table:
        assert len(row)==13
        s,m,k,u,x,h,t,*limbs=row
        assert 0<u<=k<=2**m and 0<t<=h<=k*(1<<m)
        assert 128<x<=2**m and x%3
        assert all(0<=z<1<<64 for z in limbs)
        d,y,f=[(a<<64)+b for a,b in zip(limbs[::2],limbs[1::2])]
        assert d>0 and y>=f>0
        assert first_fail(x,1,SCORE if s else (1,1,1,1),m) is None
        if not s:
            small=sum(first_fail(b,1,(1,1,1,1),m) is None for b in range(1,129))
            assert k+small==N[m]
        else:
            assert k>=out[0,m][0] and u>=out[0,m][1]
        z=(k,u,x,h,t,d,y,f)
        if m<=13:
            assert z==naive(m,s)
        out[s,m]=z
    doc=(HERE.parent/"ballot-data.md").read_text(encoding="utf8")
    for (kind,m),(k,u,x,h,t,d,y,f) in out.items():
        if m%4:
            continue
        row=f"| {'模 4' if kind else '统一'} | {m} | {k:,} |"
        for z,num in ((d,u),(y,h),(f,t)):
            value=(10**9*z+SCALE//2)//SCALE
            assert (10**9*(z+num)+SCALE//2)//SCALE==value
            row+=f" {value//10**9}.{value%10**9:09d} |"
        assert row in doc, row
    if n>=24:
        # A certified finite overshoot. This is not an estimate of the limit.
        a,b=ln_interval(2)
        c,d=ln_interval(3)
        assert F(out[1,24][6],SCALE)>F(150,1000)>F(144,1000)>b-c/2
        assert a-d/2>F(143,1000)>F(59,1000)>F(out[0,24][6]+out[0,24][3],SCALE)
        if n>=28:
            assert F(out[1,28][6],SCALE)>F(159,1000)
    for s in (0,1):
        print("mod4" if s else "constant","depth",n,
              "points/units/min/leaves/top",out[s,n][:5],
              "value",float(F(out[s,n][6],SCALE)),
              "top",float(F(out[s,n][7],SCALE)))
    return out


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--threads",type=int,default=6)
    args=parser.parse_args()
    summary=HERE/"ballot_mass.csv"
    inspect(summary)
    if args.replay:
        assert 1<=args.threads<=16
        temp=HERE.parents[1]/"tmp"
        temp.mkdir(exist_ok=True)
        out=temp/("ballot-mass-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(args.replay.resolve()),"28",str(args.threads),str(out)],check=True)
            assert out.read_bytes().splitlines()==summary.read_bytes().splitlines()
        finally:
            out.unlink(missing_ok=True)


if __name__=="__main__":
    main()
