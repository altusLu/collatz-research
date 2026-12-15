"""Certified intervals for the infinite quadratic sum and finite exact checks."""
from fractions import Fraction as F
from collections import defaultdict
from common import step, advance, save

UNIT = 1 << 96
DIGITS = 10**10
CAP = 3**10


def inv(y, n):
    """sum floor(2^96/x), slope numerator, count. No first-hit deletion."""
    if not n:
        return UNIT//y, 1, 1
    p,a,c = inv(2*y,n-1)
    if y%3 != 2:
        return p,a,c
    q,b,d = inv((2*y-1)//3,n-1)
    return p+q,a+3*b,c+d


def inv_fraction(y, n):
    if not n:
        return F(1,y)
    return inv_fraction(2*y,n-1) + (inv_fraction((2*y-1)//3,n-1) if y%3==2 else 0)


def exact():
    # Both energy identities here are for source-truncated data with all images retained.
    m = 256
    a = {x:F(1,x) for x in range(1,m+1)}
    comparisons = 0
    for n in range(13):
        b = defaultdict(F)
        for x,w in a.items():
            b[step(x)] += w
        squares = lambda d: sum(w*w for x,w in d.items() if x>=3)
        cross = 2*sum(v*a.get(3*z+1,0) for z,v in a.items() if z>=3 and z%2)
        assert squares(b)-squares(a) == cross-a.get(4,0)**2
        assert a.get(4,0) == sum(F(1,x) for x in range(1,m+1)
                                 if advance(x,n)==4)
        a = b
        # Compare untruncated inverse recursion to a complete forward support for y<=32.
        if n <= 7:
            data = defaultdict(F)
            for x in range(1,(32<<n)+1):
                data[advance(x,n)] += F(1,x)
            for y in range(1,33):
                real = inv_fraction(y,n)
                down,_,size = inv(y,n)
                assert data[y] == real and down <= UNIT*real < down+size
                comparisons += 1
    print("Exact source-cut transitions",13,"full inverse cells",comparisons)


def dec(x, upper):
    d = (x.numerator*DIGITS + (x.denominator-1 if upper else 0))//x.denominator
    return f"{d//DIGITS}.{d%DIGITS:010}"


def row(n):
    period = 3**n
    cutoff = max(CAP,period)
    lo = hi = first = count = 0
    slope = []
    for y in range(1,cutoff+1):
        p,a,c = inv(y,n)
        if y <= period:
            slope.append(a)
        else:
            assert a == slope[(y-1)%period]
        if y>=3:
            lo += p*p
            hi += (p+c)**2
            count += c
        if y == 4:
            first = p
    assert sum(slope) == period * 2**n
    avg = F(sum(v*v for v in slope), period * 4**n)
    # For y>cutoff, P_n(y) lies between s_n(y)/y and s_n(y)/(y-c_n).
    c_n = F(3,2)**n-1
    # Monotone integral comparison after grouping into full periods.
    tail_lo = avg / (cutoff+period)
    tail_hi = avg * (1/(cutoff-c_n) + period/(cutoff-c_n)**2)
    low = F(lo,UNIT**2) + tail_lo
    high = F(hi,UNIT**2) + tail_hi
    assert 0 < low < high
    if n == 0:
        assert low < F(3949340668482264,10**16) < high
    print(n,count,dec(low,False),dec(high,True),flush=True)
    return dict(n=n,Y=cutoff,source_visits=count,period=period,mean_square_slope=str(avg),
                E_lower=dec(low,False),E_upper=dec(high,True),
                cut_lower_units=lo,cut_upper_units=hi,unit=UNIT,P4_floor_sum=first)


if __name__ == "__main__":
    exact()
    save("energy.csv",[row(n) for n in range(13)])
