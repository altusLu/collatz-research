"""Single-time ordinary dyadic samples, phase arithmetic, and low-site checks."""
import argparse
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import csv
import re
import subprocess
from uuid import uuid4

HERE=Path(__file__).resolve().parent
FILE=HERE/"equal.csv"
TOP=40


def step(x,d=1):
    return (3*x+d)//2 if x%2 else x//2


def ntime(l):
    n=4*l
    while 4**(n+1)<=4**l*3**(n+1):
        n+=1
    assert 4**n<=4**l*3**n<4**(n+1)//3+1
    return n


def logbox(z):
    x=F(z-1,z+1)
    lo=2*sum(x**(2*j+1)/(2*j+1) for j in range(32))
    return lo,lo+2*x**65/(65*(1-x*x))


def constants():
    src=(HERE/"equal.cpp").read_text(encoding="utf8")
    assert "TOP="+str(TOP) in src
    times=src.split("constexpr int times[]={")[1].split("};")[0]
    assert [int(k) for k in re.findall(r"\d+",times)]==[ntime(i) for i in range(TOP+1)]
    assert ((1<<(TOP-18))+2)*3**18<2**64
    p,q=31867,50508
    l2,h2=logbox(2)
    l3,h3=logbox(3)
    assert gcd(p,q)==1 and F(p,q)-F(1,q*q)<l2/h3<h2/l3<F(p,q)+F(1,q*q)
    low=F(193649167,10**8)
    high=low+F(1,10**8)
    assert 4*low**2<15<4*high**2
    assert (4*low-F(15,2))/h3-F(12,q)-2*high/(1536*l3)>F(221,1000)
    assert F(147,1000)/l3<F(134,1000)
    assert 2*(F(134,1000)+F(2,100)+F(2,100)*F(134,1000))<F(32,100)
    assert F(26,100)*2/h3-F(32,100)>F(1,8)
    # 2^(-1/128)/(3(1-2^(-1/128))) < 62
    assert F(187,186)**128<2 and 62*2**26<2**32
    assert (F(1,1024)-F(1,2**26))/h3>F(1,4096)
    assert (F(1,32)+F(1,2**26))/(1-F(1,32)-F(1,2**26))/l3<F(1,8)
    assert F(1,2**26)/(1-F(1,2**26))/l3<F(1,2**24)
    peak=0
    for b in range(1,513):
        y=b
        for t in range(92):
            if y==1:
                peak=max(peak,t)
                break
            y=step(y)
        assert y==1
        if b%3:
            h=next(k for k in range(4,10) if b*2**(k+1)%9==4)
            z=(b*2**(h+1)-1)//3
            assert z>=11 and z%3==1 and z%2
            assert z>2*step(step(step(z)))
            for i in range(h+1):
                if i:
                    assert z%2==0 and z>b
                z=step(z)
            assert z==b
    assert peak==91


def rotation(v):
    assert 1<v<=3
    return (3*v if v<=2 else v)/2


def phase():
    for x in (1,2,5,17,27,41,73,97,327,511,871,6171,2**27-1):
        for v0 in (F(101,100),F(3,2),F(8,3),F(2),F(3)):
            v=v0
            y=x
            s=t=0
            for j in range(1,74):
                a=v
                v=rotation(v)
                y=step(y)
                d=y%2
                h=step(y)%2
                sigma=2*d-1
                w=int(y%4==3)-int(y%4==0)
                assert w==d+h-1
                assert a==(2*v if v<=F(3,2) else 2*v/3)
                s+=v*w
                t+=(v+a)*sigma/2
                assert s-t==(v*(2*h-1)-v0*(2*(step(x)%2)-1))/2
                b=int(v<=2)
                assert v*sigma==2*(rotation(v)-v)+4*(d-b)+2*abs(v-2)*(d!=b)
    # On the other offsets the sign or the low cycle can change.
    for off,root,length,odd in ((-1,1,1,1),(1,1,2,1),(5,1,3,1),
                                (5,19,5,3),(7237,119,804,402),(7237,125,868,443)):
        y=root
        count=0
        for j in range(length):
            assert j==0 or y!=root
            count+=y%2
            y=step(y,off)
        assert y==root and count==odd


def direct(l):
    n=ntime(l)
    r=[0]*16
    a=[0]*9
    for x in range(1,2**l+1):
        for _ in range(n):
            x=(3*x+1)//2 if x%2 else x//2
        r[x%16]+=1
        if x<=8:
            a[x]+=1
    return [l,n]+r+a[1:]


def read(path,top=TOP,report=False):
    constants()
    phase()
    with path.open(encoding="utf8",newline="") as f:
        rows=csv.reader(f)
        assert next(rows)==["bits","n"]+["r"+str(i) for i in range(16)]+["x"+str(i) for i in range(1,9)]
        data=[list(map(int,r)) for r in rows]
    assert [r[0] for r in data]==list(range(1,top+1))
    for row in data:
        l,n=row[:2]
        r=row[2:18]
        a=row[18:]
        assert n==ntime(l) and len(a)==8
        assert min(r+a)>=0 and sum(r)==2**l and all(v<=r[i] for i,v in enumerate(a,1))
        assert a[2]==a[5]==0 and min(a[:2])>=1
        diff=sum(r[3::4])-sum(r[::4])
        v=2*sum(r[1::2])-2**l
        next_v=sum(count*(2*(step(i)%2)-1) for i,count in enumerate(r))
        assert v+next_v==2*diff
        if l<=18:
            assert row==direct(l)
        if report:
            print(l,n,diff,f"{diff/2**l:.12f}",v,f"{v/2**l:.12f}",
                  f"{sum(a[:2])/2**l:.12f}")
    print("Dyadic tables verified through",top,"bits, direct through",min(top,18))
    return data


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--report",action="store_true")
    p.add_argument("--threads",type=int,default=6)
    p.add_argument("--replay",type=Path)
    a=p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    read(FILE,TOP,a.report)
    if a.replay:
        assert 1<=a.threads<=16
        tmp=HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest=tmp/("equal-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(a.replay.resolve()),str(TOP),str(a.threads),str(dest)],check=True)
            assert dest.read_bytes().splitlines()==FILE.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)


if __name__=="__main__":
    main()
