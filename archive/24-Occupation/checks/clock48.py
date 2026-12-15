"""Integer checks for the time-dependent descent screen, with optional C++ replay."""
from array import array
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import re
import subprocess

from occupation import step
from stopped import band

HERE=Path(__file__).resolve().parent
BASE=1<<24
P=48
B=28
K=12
LIMIT=1152


def constants():
    src=(HERE/"clock48.cpp").read_text(encoding="ascii")
    def literal(name):
        found=re.search(name+r"\[\] = \{([0-9,]+)\}",src)
        return [int(n) for n in found[1].split(",")]
    need=literal("need")
    roots=literal("roots")
    alt=(HERE/"clock_count.cpp").read_text(encoding="ascii")
    assert list(map(int,re.search(r"cutoff=\{([0-9,]+)\}",alt)[1].split(",")))==need
    assert len(need)==49 and need[0]==0 and len(roots)==32
    for j in range(1,P+1):
        for a in range(j+1):
            # Smallest kept odd count, and intercept for every rejected count.
            assert (a>=need[j]) == (3**(128*a)>2**(127*j))
            if a<need[j]:
                rate=F(3**a,2**j)+(F(3,2)**a-1)/BASE
                assert rate**128 * (1<<j) <= 1
    for j,r in enumerate(roots):
        exact=1<<(15*32-j)
        assert r**32<=exact<(r+1)**32
    gates=[]
    for t in range(P,LIMIT+1,K):
        cap=roots[(t%128)//4]>>(t//128)
        assert 0<cap<=32768
        assert cap**128*(1<<t) <= 1<<(15*128) < (cap+1)**128*(1<<t)
        gates.append(cap)
    assert (1<<P)*max(gates)<1<<64
    assert (3**B<<20)+(3**B) <1<<66
    assert 3**20 <1<<32 and 3**K<1<<32
    assert ((1<<53)>>K)*3**K + 3**K < 1<<64
    print("Time-dependent prefix bounds and",len(gates),"jump thresholds certified.")
    return need,gates


def enough(x,t):
    # Is floor(256*(x^(.1142)-1)) + k^2 >= t?
    required=256+t-band(x)**2
    return required<=0 or required**5000 <= x**571 << 40000


def base_check(full):
    end=BASE if full else 4096
    times=array("H",[0])*(end+1)
    total=0
    peak=0
    witness=0
    for x in range(2,end+1):
        y=x
        h=0
        while y>=x:
            y=(3*y+1 if y&1 else y)//2
            h+=1
            assert h<=512
        h+=times[y]
        times[x]=h
        total+=h
        if h>peak:
            peak=h
            witness=x
    if full:
        assert (peak,witness,total)==(441,15733191,1800259677)
    for x in range(1,4097):
        if x<=256:
            assert enough(x,times[x])
        else:
            assert times[x]<=256
    assert enough(257,256) and enough(4097,512)
    for k in range(25,49):
        assert enough((1<<(k-1))+1,441+LIMIT+128*(k-24))
    y=15733191
    for i in range(441):
        assert y>1
        y=step(y,1)
    assert y==1
    print("Direct first-arrival check through",end,"and all dyadic clock comparisons.")


def counts(need,lo,odd,hi):
    v=Counter({odd:1})
    for j in range(lo+1,hi+1):
        v=Counter({a:v[a-1]+v[a] for a in range(need[j],j+1)})
    return v


def check_witness(x,odd,jumps,need,gates):
    assert BASE<x<=1<<P and x%3!=2 and x%9!=4
    y=x
    a=0
    for j in range(1,P+K*jumps+1):
        a+=y&1
        y=step(y,1)
        if j<=P:
            assert a>=need[j]
        if j==B:
            assert a==odd
        if j>=P and (j-P)%K==0:
            i=(j-P)//K
            assert (y*32768<=x*gates[i]) == (i==jumps)
    assert y**128 * 2**(P+K*jumps)<=x**128


def check_rows(file,need,gates):
    with file.open(encoding="ascii",newline="") as f:
        rows=list(csv.reader(f))
    assert rows[0]==["type","index",*"abcdefgh"]
    assert all(len(row)==10 for row in rows)
    assert rows[1][0]=="base" and list(map(int,rows[1][1:]))==[
        24,441,15733191,1800259677,0,0,0,0,0]
    groups=[tuple(map(int,r[1:])) for r in rows[2:] if r[0]=="group"]
    with (HERE/"clock_count.csv").open(encoding="ascii",newline="") as f:
        other=[tuple(map(int,r)) for r in list(csv.reader(f))[1:]]
    assert [r[:6] for r in groups]==other
    assert all(r[0] in ("group","bin") for r in rows[2:])
    pref=counts(need,0,0,B)
    assert [r[0] for r in groups]==list(pref)
    all_words=all_visits=peak=who=skips=lows=bins=0
    for a,size,valid,low,skip,visits,wide,jumps,x in groups:
        assert size==pref[a] and valid==sum(counts(need,B,a,P).values())
        assert 0<=low<=size and 0<=skip and 0<visits
        assert low+skip+visits==size*valid and 0<=wide<=visits*jumps
        assert 0<=jumps<len(gates)
        hist=[tuple(map(int,line[2:])) for line in rows[2:]
              if line[0]=="bin" and int(line[1])==a]
        assert len(hist)==jumps+1 and hist[-1][1]>0
        assert all(r[0]==j and r[1]>=0 and not any(r[2:]) for j,r in enumerate(hist))
        assert sum(r[1] for r in hist)==visits
        bins+=len(hist)
        all_words+=size*valid
        all_visits+=visits
        lows+=low
        skips+=skip
        check_witness(x,a,jumps,need,gates)
        if jumps>peak or (jumps==peak and (not who or x<who)):
            peak,who=jumps,x
    assert len(rows)==2+bins+len(groups)
    assert all_words==sum(counts(need,0,0,P).values())==1088406634530
    t=P+K*peak
    print("Sieve",all_words,"in base",lows,"smaller",skips,"traced",all_visits)
    print("Largest sampling time",t,"at",who,"uniform bound",441+t+128*(P-24))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--replay",type=Path,nargs=2,metavar=("CLOCK48","COUNT"))
    parser.add_argument("--threads",type=int,default=6)
    parser.add_argument("--full-base",action="store_true")
    parser.add_argument("--constants-only",action="store_true")
    args=parser.parse_args()
    need,gates=constants()
    base_check(args.full_base or bool(args.replay))
    if args.constants_only:
        return
    summary=HERE/"clock48.csv"
    check_rows(summary,need,gates)
    if args.replay:
        assert 1<=args.threads<=16
        temp=HERE.parents[1]/"tmp"
        temp.mkdir(exist_ok=True)
        out=temp/("clock-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(args.replay[1].resolve()),str(out)],check=True)
            assert out.read_bytes().splitlines()==(HERE/"clock_count.csv").read_bytes().splitlines()
            subprocess.run([str(args.replay[0].resolve()),str(P),str(args.threads),str(out)],check=True)
            assert out.read_bytes().splitlines()==summary.read_bytes().splitlines()
        finally:
            out.unlink(missing_ok=True)


if __name__=="__main__":
    main()
