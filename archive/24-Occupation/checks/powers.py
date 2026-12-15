"""First-visit losses on powers of inverse slopes. Exact integer checks."""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import isqrt

SCALE = 1 << 80
J, Y, X = 18, 1 << 17, 1 << 15


def step(x, b=1):
    return (3*x+b)//2 if x % 2 else x//2


def path(x, b):
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = step(x, b)
    return list(seen), seen[x]


def log2floor(r):
    h = r.numerator.bit_length()-r.denominator.bit_length()
    return h-int(r < F(2)**h)


def controls(report):
    for b, x, mu, ell, r, log in [(5, 3, 5, 5, 3, -7),
                                  (7237, 3, 72, 804, 402, -385),
                                  (-1, 5, 0, 3, 2, -5)]:
        p, t = path(x, b)
        m, a = path(1, b)
        loop = p[t:]
        assert t == mu and len(loop) == ell and sum(y % 2 for y in loop) == r
        assert not set(loop).intersection(m[a:])
        slope = F(3**r, 2**ell)
        assert (slope < 1) == (b > 0)
        end = F(3**sum(y % 2 for y in p), p[t]*2**len(p))**2
        assert log2floor(end) == log
        acc = F(1, x*x)
        losses = F(0)
        seen = set()
        for i, y in enumerate([*p, *loop, *loop]):
            if i == len(p):
                assert acc == end
            if y in seen:
                assert i >= len(p)
                continue
            seen.add(y)
            if y & 1:
                q = acc*(1-F(3*y, 3*y+b)**2)
                losses += q
                acc -= q
        assert acc == end and acc+losses == F(1, x*x)
        assert (end*slope**4 < end) == (b > 0)
        if report:
            print("control", b, x, "entry", p[t], mu, ell, r, "log2 floor", log)


def short_cycles():
    # A positive nonprincipal cycle with minimum m satisfies
    # 2^l <= (3+1/m)^a, with 3^a < 2^l. Check all lengths used here.
    for ell in range(1, J+1):
        a = max(r for r in range(ell+1) if 3**r < 2**ell)
        assert (3*1000+1)**a < 2**ell*1000**a
    for x in range(3, 1001):
        y = x
        for _ in range(J):
            y = step(y)
            assert y != x


def initial():
    # Integral over unit intervals centered on the integers, with a
    # correction for the difference 1/(x*x-1/4)-1/(x*x).
    total = sum(SCALE//(x*x) for x in range(3, Y+1))
    center = F(total, SCALE)+F(2, 2*Y+1)
    return center-F(1, 9*Y**3), center+F(Y, SCALE)


def classes(table):
    out = Counter()
    for (a, u), count in table.items():
        v = u+3**a
        if u % 2:
            u, v = v, u
        out[a, u//2] += count
        out[a+1, (3*v+1)//2] += count
    return out


def check_lifts(j, table):
    low = Counter()
    for x in range(1, 2**j+1):
        y, a = x, 0
        for _ in range(j):
            a += y % 2
            y = step(y)
        low[a, y] += 1
    assert low == table


@cache
def inverse(j, y):
    if not j:
        return 1
    v = inverse(j-1, 2*y)
    if y % 3 == 2:
        v += 9*inverse(j-1, (2*y-1)//3)
    return v


def loss(j, table):
    assert sum(table.values()) == 1 << j
    col = [0]*(Y+1)
    for (a, u), count in table.items():
        m = 3**a
        assert 0 < u <= m
        v = m*m*count
        for i in range(u, Y+1, m):
            col[i] += v
    for y in (1, 2, 3, 4, 5, 83, 151, Y-3, Y):
        assert inverse(j, y) == col[y]
    factor = SCALE >> (2*j)
    total = factor*col[4]//16
    for y in range(3, Y+1, 2):
        total += factor*col[y]*(6*y+1)//((3*y+1)**2*y**2)
    tail = F(2*5**j, 3*2**j*Y**3)+F(1, 3*Y**2)
    return F(total, SCALE), F(total+Y//2, SCALE)+tail


def forward():
    # No residue reduction: evaluate the actual positive integers <= X.
    parts = [0]*(J+1)
    for x in range(3, X+1):
        v, y = SCALE, x
        for j in range(J+1):
            if y < 3:
                break
            parts[j] += v//(y*y)
            v = (9*v if y & 1 else v)//4
            y = step(y)
    return parts


def intervals(report):
    low, high = initial()
    table = Counter({(0, 1): 1})
    direct = forward()
    best = F(1)
    for j in range(J+1):
        assert 0 < low < high
        z = min(F(u << j, 3**a) for a, u in table)
        assert z >= best
        best = z
        # Lambda_j(x) >= x, so only finitely many positive x need be tried.
        raw = []
        for x in range(1, int(z)+1):
            a, y, value = 0, x, F(x)
            for i in range(j):
                if y & 1:
                    a += 1
                    value += F(1 << i, 3**a)
                y = step(y)
            assert value == F(y << j, 3**a)
            raw.append(value)
        assert z == min(raw)
        assert low <= F(direct[j]+X, SCALE)+F(1, X) and high >= F(direct[j], SCALE)
        if j in (0, 4, 10, 18):
            lo, hi = {0: (3949340668, 3949340669), 4: (1276978237, 1276978239),
                      10: (474122204, 474122207), 18: (134674720, 134674753)}[j]
            assert lo < low*10**10 <= high*10**10 < hi
        if report:
            print("V2 times 1e10", j, (10**10*low)//1, -((-10**10*high)//1))
        if j == J:
            break
        if j in (0, 5, 12, J-1):
            check_lifts(j, table)
        u, v = loss(j, table)
        assert 0 < u <= v
        low -= v
        high -= u
        table = classes(table)
    assert high-low < F(1, 10**8)
    return low, high


def places():
    # Same rational partial sums can have incompatible limits in R and Z_2.
    top = 1
    y = 1
    total = F(0)
    digits = set()
    for n in range(1, 257):
        t, u = 3**n, 2**n
        z = (t+isqrt(5*t*t))//u-2
        d = 2*z-3*y
        assert 1 <= d <= 4
        digits.add(d)
        total += F(d*top, t)
        assert total == F(u*z, t)-1 and (total.numerator+total.denominator) % u == 0
        assert (total+2*F(u, t))**2 <= 5 < (total+3*F(u, t))**2
        y = z
        top *= 2
    assert digits == {1, 2, 3, 4}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    assert __debug__ and 4**J <= SCALE
    short_cycles()
    controls(a.report)
    places()
    intervals(a.report)
    print("First-visit powers, inverse classes and comparison orbits checked.")


if __name__ == "__main__":
    main()
