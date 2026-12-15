"""Finite integer audits for the first B-hit identities, clock order and spikes."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse
import csv

from occupation import step

HERE = Path(__file__).resolve().parent
FIELDS = ("m", "L", "s", "odd_inverse", "solutions", "first_b", "last_b",
          "minimum_inverse", "maximum_inverse", "side_count")


def band(x):
    return (x-1).bit_length()


def walk(x,n):
    yield x
    for _ in range(n):
        x = step(x,1)
        yield x


@lru_cache(maxsize=150000)
def bad(x):
    if x==1:
        return True
    m = band(x)
    return min(walk(x,m+m//5)) > 1<<(m-1)


def gate(x):
    i = 0
    while not bad(x):
        x = step(x,1)
        i += 1
    return i,x


def profile(k):
    n = 1<<k
    passing = Counter()
    for x in range(n,0,-1):
        i,b = gate(x)
        m = band(x)
        assert i<=m*(m+1) and b<=1<<m
        assert min(walk(x,i))*2 > b and bad(b) and b%2==1
        if i:
            assert band(b)<m
        else:
            passing[m]+=1
            if x%3:
                t,r = gate(step(x,1))
                assert t+1<=1+(m+1)*(m+2) and r%3 and bad(r)
                assert band(r)<=m+1
                if band(r)==m+1:
                    assert t==0 and r==step(x,1) and x%4==3 and r%9 in (2,8)
    print(n,"starts and",sum(passing.values()),"B-points checked.")


def exact():
    # A finite integer vector in place of 1/x also tests the boundary at zero time.
    # Include the protocol for a positive-time first visit on the period {1,2}.
    source = {x:(17*x+5)%79+1 for x in range(1,601)}
    N = 50
    direct = [Counter() for _ in range(N+1)]
    first = [Counter() for _ in range(N+1)]
    stopped = [Counter() for _ in range(N+1)]
    for x,v in source.items():
        visited=set()
        t,b=gate(x)
        for i,y in enumerate(walk(x,N)):
            direct[i][y]+=v
            if y not in visited:
                first[i][y]+=v
                visited.add(y)
            if i<=t:
                stopped[i][y]+=v
    h=[{b:w for b,w in row.items() if bad(b)} for row in stopped]
    p=[z.copy() for z in stopped]
    f=[z.copy() for z in stopped]
    for n in range(N+1):
        if n>=2:
            for y in (1,2):
                f[n][y]-=stopped[n-2][y]
        for b,w in h[n].items():
            seen = set()
            for j,y in enumerate(walk(b,N-n)):
                if not j:
                    continue
                p[n+j][y]+=w
                if y not in seen:
                    f[n+j][y]+=w
                    seen.add(y)
        assert p[n]==direct[n] and f[n]==first[n]
        if n:
            tmp=Counter()
            for y,v in stopped[n-1].items():
                if not bad(y):
                    tmp[step(y,1)]+=v
            assert tmp==stopped[n]
    # Exact identity (626) for a finite source: replace kappa by Uv-v.
    kappa=Counter()
    cut=Counter()
    for x,v in source.items():
        y=step(x,1)
        kappa[y]+=v
        kappa[x]-=v
        if bad(x):
            cut[x]+=v
            cut[gate(y)[1]]-=v
    for x,v in kappa.items():
        cut[gate(x)[1]]+=v
    assert not any(cut.values())
    print("Finite killed/positive-time partitions checked at",N+1,"layers.")


def ceiling_scaled_power(x):
    # floor(256*x^(571/5000)) by integer powers near a floating initial guess.
    t=int(256*x**(571/5000))
    rhs=x**571 << 40000
    while t**5000 > rhs:
        t-=1
    while (t+1)**5000<=rhs:
        t+=1
    return t


def order():
    D={x:band(x)**2+ceiling_scaled_power(x)-256 for x in range(1,101) if x%3}
    def trial(d):
        paths={x:list(walk(x,2*max(d.values())+1)) for x in d}
        relation=Counter()
        for x,dx in d.items():
            for y,dy in d.items():
                if y>x:
                    continue
                a=paths[x][dx] in paths[y][dy:2*dx-dy+1]
                b=any(paths[x][i] in paths[y][max(0,i-dx+dy):i+dx-dy+1]
                      for i in range(dx+1))
                assert a==b
                relation[x,y]=bool(a)
        for x,y in relation:
            if relation[x,y]:
                assert all(relation[x,z] for z in d if relation[y,z])
        return sum(relation.values())
    count=trial(D)
    # Short artificial horizons retain more than one root.
    for k in (1,3,7):
        count+=trial({x:band(x)//k for x in D})
    print("Clock partial order checked on",count,"comparable pairs.")


def spike(m):
    # beta=1/8 in (659), ceilings certified by 2,3-integer comparisons.
    l=m+m//5
    L=m//8
    s=0
    while 3**s<1<<l:
        s+=1
    assert 3**(s-1)<1<<l<=3**s
    a=[0,0]
    for j in range(2,L+1):
        t=a[-1]
        if 3**t<=1<<(j-2):
            t+=1
        assert 3**(t-1)<=1<<(j-2)<3**t
        a.append(t)
    B=0
    for i in range(1,L+1):
        B=2*B+(3**a[i-1] if a[i]>a[i-1] else 0)
    q=3**a[-1]
    r=B*pow(1<<L,-1,q)%q
    first=-1+(1<<s)*((r+1)*pow(1<<s,-1,q)%q)
    mod=q<<s
    lo=(7<<m)//8
    x=first+((lo-first)//mod+1)*mod
    count=((1<<m)-x)//mod+1
    assert count>=1 and x-mod<=lo
    last=x+(count-1)*mod
    assert last<=1<<m<last+mod
    minima=[]
    maxima=[]
    for b in (x,last):
        assert lo<b<=1<<m and b%12==7 and bad(b)
        assert (b+1)%(1<<s)==0
        nodes=[b]
        sides=[]
        for j in range(1,L+1):
            z=nodes[-1]
            if a[j]==a[j-1]:
                y=2*z
            else:
                assert z%3==2 and not bad(2*z)
                sides.append(2*z)
                y=(2*z-1)//3
            assert 1<<m<y<=4<<m and step(y,1)==z and not bad(y)
            nodes.append(y)
        assert len(sides)==a[-1]
        assert len(set(nodes+sides))==len(nodes)+len(sides)
        assert all((2**j*b-3**a[j]*z) in range(0,j*3**a[j]+1)
                   for j,z in enumerate(nodes))
        assert gate(nodes[-1])==(L,b)
        minima.append(min(nodes[1:]))
        maxima.append(max(nodes[1:]))
    return (m,L,s,a[-1],count,x,last,min(minima),max(maxima),a[-1])


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",type=Path)
    opts=parser.parse_args()
    profile(15)
    exact()
    order()
    rows=[spike(m) for m in (48,64,96,128,192,256,384,512,768,1024)]
    if opts.write:
        with opts.write.open("x",encoding="ascii",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow(FIELDS)
            w.writerows(rows)
    else:
        with (HERE/"spikes.csv").open(encoding="ascii",newline="") as f:
            lines=list(csv.reader(f))
            assert tuple(lines[0])==FIELDS
            assert rows==[tuple(map(int,row)) for row in lines[1:]]
    print("CRT families and endpoint paths certified through 1024 bits.")


if __name__=="__main__":
    main()
