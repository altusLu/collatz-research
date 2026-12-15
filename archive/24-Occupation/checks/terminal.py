"""Rational bounds for the single moving interval and independent parity checks."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from math import comb
from middle_count import check, HERE, S, TOP, interval
from powers import step


def direct(k, lo, hi):
    n = w = h = 0
    for x in range(lo+1, hi+1):
        z = x
        a = 0
        h += S//x
        for _ in range(4*k):
            a += z % 2
            z = step(z)
        if a == 2*k:
            assert z in (1, 2)
            n += 1
            w += S//x
    return n, w, h


def bounds(row, nxt):
    k, lo, h, n, w = row[:5]
    j, hi, hh, nn, ww = nxt[:5]
    assert j == k+1 and 4**k//3**k == lo < hi == 4**j//3**j
    n, w, h = nn-n, ww-w, hh-h
    assert 0 <= n <= hi-lo and n*(S//hi) <= w <= n*(S//(lo+1))
    assert (hi-lo)*(S//hi) <= h <= (hi-lo)*(S//(lo+1))
    if k <= 35:
        assert (n, w, h) == direct(k, lo, hi)
    f = Q(comb(2*k, k), 4**k)
    return n, interval(w/(f*(h+hi-lo)), (w+n)/(f*h))


def run(data, report):
    for k in range(4, len(data)):
        n, (lo, hi) = bounds(data[k-1], data[k])
        if report and (k % 8 == 0 or k >= 70):
            print(k, n, lo, hi)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    assert __debug__
    run(check(HERE/"middle_count.csv", TOP), args.report)
    print("Single intervals checked. No asymptotic lower bound is asserted.")
