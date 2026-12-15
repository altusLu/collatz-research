"""Push integer masses; independently reconstruct the boundary by carries."""
import argparse
import csv
from collections import Counter
from math import log2
from certify import D, SIGNS, HERE, step, score, save_check, circles


def boundary(x,d,M):
    # Correspondence x -> y = d*x - q*M in [1,M].
    q=(d*x-1)//M
    return d*x-M*q,q


def carry_check(n,rows):
    M=1<<n
    distr={d:Counter() for d in SIGNS}
    for x in range(1,M+1):
        z=x
        a=0
        for j in range(n):
            a+=z%2
            z=step(z,1)
        for d in SIGNS:
            y,q=boundary(x,d,M)
            v=d*z-q*(3**a)
            assert v>0 and v%2==(z-q)%2
            if n<=12 or x%193==0:
                for j in range(n):y=step(y,d)
                assert y==v
            distr[d][v]+=1
    for d in SIGNS:
        pop=distr[d]
        h={(r["step"]):r for r in rows if r["N"]==n and r["d"]==d}
        for j in range(n,n+12):
            assert [sum(w for y,w in pop.items() if y%4==u) for u in range(4)]==[h[j][f"f{u}"] for u in range(4)]
            nxt=Counter()
            for y,w in pop.items():nxt[step(y,d)]+=w
            pop=nxt


def run(n,d):
    M=1<<n
    h=(n+1)**2
    labels=circles(d)
    cum=odds=0
    pop=Counter(range(1,M+1))
    for j in range(h+1):
        cells=[0]*4
        nxt=Counter()
        one=neutral=charged=0
        for y,w in pop.items():
            cells[y%4]+=w
            one+=w*(y==1)
            if y in labels:
                r=labels[y][0]
                if d==1:neutral+=w
                if d==D:
                    neutral+=w*(r==119)
                    charged+=w*(r==125)
            nxt[step(y,d)]+=w
        assert sum(cells)==M
        if j<n-1:assert cells==[M//4]*4
        assert cum==2*odds-j*M-M//2+cells[1]+cells[3]
        if j==h:break
        delta=cells[(-d)%4]-cells[0]
        odds+=cells[1]+cells[3]
        cum+=delta
        yield dict(N=n,d=d,step=j,f0=cells[0],f1=cells[1],f2=cells[2],f3=cells[3],
                   delta=delta,total=cum,one=one,ring1=neutral,ring2=charged,
                   states=len(pop))
        pop=nxt


def verify_push(rows):
    path=HERE.parents[1]/"16-Mixing"/"checks"/"push.csv"
    key={(r["N"],r["d"],r["step"]):r for r in rows}
    count=0
    with path.open(encoding="ascii") as f:
        for r in csv.DictReader(f):
            if int(r["filter"]):continue
            t=key.get((int(r["j"])-1,int(r["bias"]),int(r["step"])))
            if t:
                assert all(t[f"f{a}"]==int(r[f"c{a}"]) for a in range(4))
                assert t["total"]==int(r["cumulative"])
                count+=1
    assert count==3*16*16
    return count


def main():
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    rows=[]
    for n in (12,15,18):
        for d in SIGNS:
            part=list(run(n,d))
            rows.extend(part)
            b=int(2*(n+1)/(2-log2(3)))
            print(n,d,part[n-1]["delta"],part[b-1]["total"],part[-1]["total"])
        carry_check(n,rows)
    print("matches to XVI",verify_push(rows))
    save_check("front.csv",rows,args.write)
    print("OK",len(rows))


if __name__=="__main__":
    main()
