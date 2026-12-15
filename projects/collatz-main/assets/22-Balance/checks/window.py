"""Finite shell and moving-endpoint audit. No extrapolation of Q constants."""
from fractions import Fraction as F
from functools import lru_cache
from common import step, first, save
from kernel import tent, kernel
from energy import inv, UNIT


@lru_cache(None)
def packet(y,n):
    assert y>=3
    value,_,size = inv(y,n)
    return value,size


def trial(r,n):
    band = range(r//2+1,3*r//2+1)
    support = set()
    left = middle = clocks = F()
    for x in band:
        v = x
        wt = tent(r,x)/x
        hits = 0
        for _ in range(n):
            if v>2:
                hits += 1
                support.add(v)
            v = step(v)
        k = first(x,n)
        assert hits == min(max(k-1,0),n)
        left += wt*(k>n)
        middle += wt*hits/n
        clocks += wt*sum(k>j for j in range(1,n+1))/n
    assert left<=middle==clocks and len(support)<=r*n
    raw = sum(kernel(x) for x in range(1,3*r//2+1) if first(x,n)>n)
    # Compare two non-asymptotic bounds before adding the transport error.
    lo = hi = square = 0
    for y in support:
        w,c = packet(y,n)
        lo += w
        hi += w+c
        square += (w+c)**2
    assert hi**2 <= len(support)*square
    return dict(R=r,n=n,endpoints=len(support),raw=f"{float(raw):.12f}",
                shell_unconfirmed=f"{float(left):.12f}",shell_average=f"{float(middle):.12f}",
                inverse_average=f"{lo/(n*UNIT):.12f}",lower_units=lo,upper_units=hi,
                square_upper_units=square,unit=UNIT)


if __name__=="__main__":
    data=[]
    for n in (4,8,12,16,20,24):
        for r in (8,32,128):
            row=trial(r,n)
            print(n,r,row["endpoints"],row["shell_average"],row["inverse_average"],flush=True)
            data.append(row)
    save("window.csv",data)
