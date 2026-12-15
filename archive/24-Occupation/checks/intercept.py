"""Verify the first-hit, intercept and carry formulas on finite word tables."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from math import gcd
from powers import step, path


def itinerary(x, b, n):
    w = C = a = 0
    for j in range(n):
        if x % 2:
            w |= 1 << j
            C = 3*C+(1 << j)
            a += 1
        x = step(x, b)
    return x, a, C, w


@cache
def kernel(n, y):
    if not n:
        return 1
    s = kernel(n-1, 2*y)
    if y % 3 == 2:
        s += 3*kernel(n-1, (2*y-1)//3)
    return s


def walk(n, y):
    stack = [(y, n, 1, False)]
    first = total = 0
    price = Q()
    while stack:
        z, i, weight, hit = stack.pop()
        if i == 0:
            total += weight
            if not hit:
                first += weight
            price += Q(1, z)
            continue
        stack.append((2*z, i-1, weight, hit or 2*z == y))
        if z % 3 == 2:
            v = (2*z-1)//3
            stack.append((v, i-1, weight*3, hit or v == y))
    return total, first, price


def columns(n, report):
    width = 0
    best = (Q(), 0)
    for y in sorted(set(range(1, 15)) | set(range(n+1, (3*n+1)//2+1))):
        total, first, price = walk(n, y)
        z, r, correction = y, 1, 0
        for j in range(1, n+1):
            if z & 1:
                r *= 3
            z = step(z)
            if z == y:
                correction = r*kernel(n-j, y)
                break
        assert total == kernel(n, y) and first == total-correction
        if y <= 2:
            continue
        raw = Q(total, y << n)
        assert raw <= price <= Q(121, 81)*raw
        assert first == total
        if n < y <= (3*n+1)//2 and y % 3 == 2:
            width += 1
            best = max(best, (raw, y))
    maxima = {3:(7,40,5), 8:(283,2816,11), 13:(18661,163840,20), 16:(157327,1310720,20)}
    a, b, loc = maxima[n]
    assert best == (Q(a, b), loc)
    if report:
        print("strip", n, width, "maximum", *best)


def words(n, report):
    unit = 1 << n
    counters = [0]*4
    for c in range(1, unit+1):
        u, a, C, w = itinerary(c, 1, n)
        p = 3**a
        assert 1 <= u <= p and p*c+C == u*unit
        assert 0 <= C <= (p-2**a) << (n-a)
        assert C <= p*c or u <= 2
        for b in (-1, 5, 7237):
            k = (c*b-1)//unit
            x = c*b-unit*k
            v, r, D, z = itinerary(x, b, n)
            assert (w, a, C) == (z, r, D)
            assert v == b*u-k*p and v > 0 and 1 <= x <= unit
            assert gcd(x, b) == gcd(k, b) == gcd(v, b)
            if b == -1:
                if a:
                    assert k == -1 and v+u == p
                continue
            if gcd(x, b) == 1:
                assert k >= 1 and C*(2**a+b) < b*unit*u
            if p > b*u:
                assert not k
            if b == 7237 and a >= 13 and u >= 3:
                counters[0] += 1
                counters[1] += k == 0
                counters[2] += gcd(x, b) == 1
                counters[3] += p > b*u
    if report:
        print("carries", n, *counters)


def contrast(report):
    for b, x, answer in [(5, 3, (3, 22)), (5, 19, (21, 31)),
                         (7237, 3, (1, 3623)), (7237, 4409, (5, 5537)),
                         (-1, 5, None), (1, 3, (8, 2))]:
        seq, t = path(x, b)
        p = 1
        y = x
        hit = None
        for i in range(1, 2049):
            if y & 1:
                p *= 3
            y = step(y, b)
            if b < 0:
                assert y << i <= x*p
            if y << i > 2*x*p:
                hit = (i, y)
                break
        assert hit == answer
        if report:
            print("offset", b, x, "entry", t, "period", len(seq)-t, "threshold", hit)
        if b in (5, 7237) and x == 3:
            assert hit[0] < t and y not in seq[t:]
            assert set(seq).isdisjoint(path(1, b)[0])
    for b, x in [(5, 19), (7237, 4409)]:
        seq, j = path(x, b)
        assert j == 0
        h = len(seq)*(1 if b == 7237 else 6)
        y, r, C, w = itinerary(x, b, h)
        assert y == x and b*C > x*3**r and gcd(x, b) == 1
        c = 1+(x*pow(b, -1, 1 << h)-1) % (1 << h)
        u, a, D, z = itinerary(c, 1, h)
        k = (b*c-x) >> h
        assert z == w and (r, C) == (a, D) and 0 < k < b
        assert b*u == x+k*3**a and C*(2**a+b) < b*u*(1 << h)
        assert (h, a, k, u.bit_length()) == {5: (30,18,4,29), 7237:(804,402,146,632)}[b]
        if report:
            print("same word", b, h, a, k, "u bits", u.bit_length())


def depth(n):
    d = 0
    for j in range(1, n+1):
        r, p = 1, 1 << j
        while r*3 < p:
            r *= 3
        k = 1
        while p**k <= 2*r**k:
            k += 1
        assert p**k > 2*r**k and p**(k-1) <= 2*r**(k-1)
        d = max(d, k*j)
    return n+d


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    assert __debug__
    for n in (3, 8, 13, 16):
        words(n, args.report)
        columns(n, args.report)
    for n, expected in [(3,9), (4,12), (7,32), (8,120), (10,122), (13,125), (16,128), (17,129), (22,134), (53,1341)]:
        value = depth(n)
        assert value == expected, (n, value)
        if args.report:
            print("delay", n, value)
    contrast(args.report)
    print("First arrivals, all parity words, signed carries and delays checked.")


if __name__ == "__main__":
    main()
