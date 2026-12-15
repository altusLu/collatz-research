"""Exact small-orbit, congruence, flow and defect certificates for round XIX."""
import argparse
import csv
from collections import Counter
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
D=7237
sys.path.insert(0,str(HERE.parents[1]/"18-Front"/"checks"))
from certify import step,score,circles


def check_csv(name,rows,write):
    path=HERE/name
    if write:
        with path.open("w",encoding="ascii",newline="") as f:
            w=csv.DictWriter(f, fieldnames=rows[0].keys(),lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    with path.open(encoding="ascii",newline="") as f:
        assert list(csv.DictReader(f))==[dict((k,str(v)) for k,v in row.items()) for row in rows]


def psi(x,d,r):
    q=4**r
    return int(x%q in (d%q,(2*d)%q))


def flow_certificate():
    rows=[]
    for d in (1,-1,5,D):
        for r in range(1,9):
            q=4**r
            n=Counter()
            I=pow(3,-1,2*q)*d%(2*q)
            for x in range(1,2*q+1):
                y=x
                first=x%2
                for j in range(2*r):
                    if y%2!=(first^(j%2)):break
                    y=step(y,d)
                else:
                    a=d if first else 2*d
                    assert q*(y-a)==3**r*(x-a)
                    assert psi(x,d,r)==1
                    n["words"]+=1
                f=psi(step(x,d),d,r)-psi(x,d,r)
                g=(int(x%(2*q)==4*d%(2*q))+int(x%(2*q)==I)
                   -int(x%(2*q)==(d+q)%(2*q))-int(x%(2*q)==(2*d+q)%(2*q)))
                assert f==g
                n[f]+=1
            assert n["words"]==4 and n[1]==n[-1]==2
            rows.append(dict(d=d,r=r,modulus=2*q,words=n["words"],incoming=n[1],
                             outgoing=n[-1],even_in=4*d%(2*q),odd_in=I))
    return rows


def cycle_certificate():
    rows=[]
    for d in (1,-1,5,D):
        states=circles(d)
        for v,(_,j,c) in states.items():
            if j:continue
            hist=Counter(score(y,d) for y in c)
            counts=[sum(psi(y,d,r) for y in c) for r in range(1,12)]
            assert counts[0]==hist[0]
            if d==D and v!=D:
                assert 4*(hist[-1]+hist[1])>=len(c)
                assert counts[5]==0
            rows.append(dict(d=d,root=v,period=len(c),positive=hist[1],negative=hist[-1],
                             defects=hist[1]+hist[-1],**{"psi"+str(i+1):a for i,a in enumerate(counts)}))
    return rows


def small_certificate():
    # A unit remains a unit at every step. Test both parity branches directly.
    d=D
    assert (3*32+1)**5 < (2**8)*(32**5)
    states=circles(d)
    memo={x:(v,0) for x,(v,_,_) in states.items()}
    rows=[]
    for j in range(32):
        group=Counter()
        for x in range(j*d+1,(j+1)*d+1):
            if not x%2 or x%d==0:continue
            y=x
            trail=[]
            while y not in memo:
                trail.append(y)
                y=step(y,d)
                if len(trail)>1000:raise AssertionError(x)
            v,t=memo[y]
            assert v in (119,125)
            for z in reversed(trail):
                t+=1
                memo[z]=(v,t)
            group[v]+=1
            group["steps"]+=t
            if t>group["max_steps"]:
                group["max_steps"]=t
                group["first_max"]=x
            if x%97==1 or t>=580:
                y=x
                for n in range(t):
                    assert y not in states
                    y=step(y,d)
                assert states[y][0]==v
        rows.append(dict(lo=j*d+1,hi=(j+1)*d,root119=group[119],root125=group[125],
                         total_steps=group["steps"],max_steps=group["max_steps"],witness=group["first_max"]))
    assert sum(row["root119"] for row in rows)==51048
    assert sum(row["root125"] for row in rows)==64728
    assert max(row["max_steps"] for row in rows)==591
    return rows


if __name__=="__main__":
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    for name,fn in (("cycles.csv",cycle_certificate),("small.csv",small_certificate),("flow.csv",flow_certificate)):
        rows=fn()
        check_csv(name,rows,args.write)
        print(name,len(rows))
