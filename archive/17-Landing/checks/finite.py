"""All original classes in small ranges. Ordered pairs include self pairs."""
import argparse
from collections import Counter
from itertools import product
from math import isqrt
from constant import save_check
from streams import step, SIGNS, cycles

GRID = {12:(9,10), 16:(9,10,12,14), 20:(10,12,14,16)}


def verify_words():
    ntest = 0
    for d in SIGNS:
        for n in (8,12):
            M = 1 << n
            seen = set()
            for x in range(1, M+1):
                q = (d*x-1)//M
                y = d*x-M*q
                seen.add(y)
                u, v, a = x, y, 0
                for _ in range(n):
                    assert (u^v)&1 == 0
                    a += u&1
                    u, v = step(u,1), step(v,d)
                assert v == d*u-3**a*q
                assert v%2 == (u-q)%2
                if d==5:
                    assert v%5 == (-q*pow(2,-a,5))%5
                ntest += 1
            assert len(seen)==M
        for q in (5,25,125):
            for types in product((0,1,2),repeat=5):
                j = types.count(1)
                vals = Counter()
                calc = Counter()
                for bits in product((0,1), repeat=j):
                    u = 1
                    s = iter(bits)
                    for kind in types:
                        first = next(s) if kind == 1 else kind//2
                        for e in (first,kind-first):
                            u = (pow(3,e,q)*u+e*d)*pow(2,-1,q)%q
                    vals[u]+=1
                    # Independently expand the affine correction, using 10 as baseline.
                    base, diff, mul = 1, 0, 1
                    rest=list(bits)
                    for k in reversed(types):
                        if k==1:
                            diff += mul*d*(1-rest.pop())*pow(4,-1,q)
                        mul = mul*3**k*pow(4,-1,q)%q
                    for k in types:
                        base = (3**k*base+d*(0,1,5)[k])*pow(4,-1,q)%q
                    calc[(base+diff)%q]+=1
                    ntest += 1
                assert vals == calc
            for a in range(1,q):
                g = 1
                while 4**g <= q:g+=1
                for word in product((0,1,2),repeat=g):
                    h = a
                    big = False
                    for v in word:
                        big |= 14*min(h,q-h)>=q
                        h = h*3**v*pow(4,-1,q)%q
                    assert big
                    ntest += 1
    return ntest


def point(x,n,d,levels,known):
    z = x
    marks = {}
    v = len(levels)-1
    t = a = bits = 0
    while v>=0 or z not in known:
        while v>=0 and z<=1<<levels[v]:
            m = levels[v]
            if t>=4 and bits==10 and 25*(1<<m)<=32*z<=31*(1<<m):
                assert z%9==d%9
                y = (4*z-d)//3
                assert y > 1<<m and y%3 == d%3
                if d==5:assert (z*pow(2,t+a,5)-x)%5==0
                marks[m] = z
            v -= 1
        if v<0 and z in known:break
        assert t<10000
        a += z&1
        bits = (bits*2+z%2)%16
        z = step(z,d)
        t += 1
    return known[z],marks


def diff_count(labels):
    return len(labels)**2-sum(t*t for t in Counter(labels).values())


def stats(arr,m):
    l = [(r,w[m]) for r,w in arr if m in w]
    a = [r for r,z in l]
    out = [len(arr),len(arr)**2,diff_count([r for r,w in arr]),len(l),
           len(l)**2,diff_count(a)]
    if not l:
        return out+[0]*9
    for q in (5,25,125):
        table = Counter(z%q for r,z in l)
        labels = Counter((z%q,r) for r,z in l)
        eq = sum(v*v for v in table.values())
        out.extend([eq,eq-sum(v*v for v in labels.values()),
                    sum(v*v for z,v in table.items() if z%5==0)])
    return out


def direct(arr,m):
    out=[len(arr)]+[0]*14
    out[3]=sum(m in a for _,a in arr)
    for r,a in arr:
        for s,b in arr:
            out[1]+=1
            out[2]+=r!=s
            if m not in a or m not in b:continue
            out[4]+=1
            out[5]+=r!=s
            for i,q in enumerate((5,25,125)):
                if (a[m]-b[m])%q:continue
                out[6+3*i]+=1
                out[7+3*i]+=r!=s
                out[8+3*i]+=a[m]%5==0
    return out


def compute(n,d):
    k = 13*(n+1)//25+isqrt(n+1)
    P = 1 << k
    keys = "starts pairs cross marks both both_cross eq5 cross5 zero5 eq25 cross25 zero25 eq125 cross125 zero125".split()
    known = cycles(d).copy()
    if d==5:known.update({5:5,10:5})
    levels = GRID[n]
    counters = {(m,f):[0]*15 for m in levels for f in (0,1)}
    for c in range(1,P+1):
        points = [(x,point(x,n,d,levels,known)) for x in range(c,(1<<n)+1,P)]
        for f in (0,1):
            arr = [v for x,v in points if f==0 or x%5==1]
            for m in levels:
                st = stats(arr,m)
                if n==12 or c<=8:assert direct(arr,m)==st
                bag = counters[m,f]
                for j,value in enumerate(st):bag[j]+=value
    for (m,f),bag in counters.items():
        if not f:assert bag[:2] == [1<<n,1<<(2*n-k)]
        if d==1:assert not bag[2]
        if d==5 and f:assert not bag[8]
        assert bag[2]>=bag[5]>=bag[7]>=bag[10]>=bag[13]
        yield dict(N=n,k=k,d=d,m=m,filter=f,**dict(zip(keys,bag)))


if __name__ == "__main__":
    if not __debug__:raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    opt = parser.parse_args()
    print("carry, exchange and Fourier checks",verify_words(),flush=True)
    rows = [r for n in GRID for d in SIGNS for r in compute(n,d)]
    save_check("finite.csv",rows,opt.write)
    print("OK",len(rows))
