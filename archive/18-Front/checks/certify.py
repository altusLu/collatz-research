"""Finite orbit certificates and exact small controls. Standard library only."""
from collections import Counter
import argparse
import csv
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = 7237
ROOTS = {1:(1,), -1:(1,5,17), 5:(1,5,19,23,187,347), 7:(5,7), D:(119,125,D)}
SIGNS = (1,-1,5,D)


def step(x,d):
    return (3*x+d)//2 if x%2 else x//2


def score(x,d):
    return int(x%4 == -d%4)-int(x%4 == 0)


def path(x,d):
    xs = {}
    while x not in xs:
        xs[x] = len(xs)
        x = step(x,d)
        if len(xs)>100000:
            raise AssertionError("unclassified source")
    n = xs[x]
    return tuple(xs)[:n], tuple(xs)[n:]


def circles(d):
    seen = {}
    for root in ROOTS[d]:
        pre, c = path(root,d)
        assert not pre and min(c)==root
        for i,x in enumerate(c):
            assert x not in seen
            seen[x]=(root,i,c)
    return seen


def save_check(name,rows,write):
    p = HERE / name
    if write:
        with p.open("w",encoding="ascii",newline="") as f:
            writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    with p.open(encoding="ascii",newline="") as f:
        assert list(csv.DictReader(f))==[{k:str(v) for k,v in r.items()} for r in rows]


def root_rows():
    assert all(D%j for j in range(2,isqrt(D)+1))
    assert D%36==1 and D%5!=0
    assert len({pow(2,i,D) for i in range(D-1)})==D-1
    assert pow(3,1809,D)==1 and all(pow(3,i,D)!=1 for i in range(1,1809))
    assert pow(2,4*(D-1)//4,D)==1 and pow(2,4,D) in {pow(3,i,D) for i in range(1809)}
    for d,roots in ROOTS.items():
        states=circles(d)
        for x in range(1,16385):
            assert score(x,d)==x%2+step(x,d)%2-1
        for r in roots:
            _,_,c=states[r]
            a=sum(x%2 for x in c)
            s=sum(score(x,d) for x in c)
            assert s==2*a-len(c)
            alt=sum((-1)**i*(x%2) for i,x in enumerate(c)) if len(c)%2==0 else 0
            yield dict(d=d,root=r,period=len(c),odd=a,total_score=s,alt_numerator=alt,
                       largest=max(c),states=" ".join(map(str,c)))


def sources():
    states=circles(D)
    for x in range(1,D,2):
        y=x
        t=0
        a=0
        mx=x
        while y not in states:
            a+=y%2
            y=step(y,D)
            mx=max(mx,y)
            t+=1
            assert t<10000
        r,idx,c=states[y]
        assert r in (119,125)
        if x%101==1:
            p,z=path(x,D)
            assert len(p)==t and min(z)==r
        yield dict(x=x,entry=y,root=r,steps=t,odd=a,peak=mx,index=idx)


def phase_test():
    # Bound 2 E F_pi^2 by its pointwise extremal envelope on non-hits.
    assert (3*32+1)**5<2**8*32**5
    for d in SIGNS:
        for x in range(1,129):
            t=x
            a=b=0
            for h in range(1,101):
                a+=t%2
                b+=(-1)**(h-1)*(t%2)
                t=step(t,d)
                assert abs(b)<=min(a,h-a+h%2)
                if h%2==0:assert a*a+b*b <= h*a


def main():
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    rings=list(root_rows())
    save_check("cycles.csv",rings,args.write)
    table=list(sources())
    save_check("small.csv",table,args.write)
    assert Counter(z["root"] for z in table)=={119:1596,125:2022}
    phase_test()
    print("cycles",len(rings),"odd below d",len(table),"max entry time",max(z["steps"] for z in table))
    print("first source",table[0])
    for d in (7,241,163,7237):
        print("d, root of 1",d,min(path(1,d)[1]))


if __name__=="__main__":
    main()
