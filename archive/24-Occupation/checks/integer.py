"""Exact small-word checks of the return correction, moments, extra digits and bands."""
from fractions import Fraction as F
from collections import Counter
from math import comb, gcd

from cycles import ln_interval
from moments import poly


def step(x):
    return (3*x+1 if x % 2 else x)//2


def forward(x, t):
    y, a = x, 0
    for _ in range(t):
        a += y % 2
        y = step(y)
    return y, a


def extra():
    # Enumerate all low binary words and compare to the reversed offset in
    # the enlarged modulus, keeping exact multiplicities and any leading zeros.
    count = 0
    for t in range(1, 9):
        for m in range(1, 4):
            q = 3**m
            words = []
            for c in range(1, 2**t+1):
                y, a = forward(c, t)
                assert 1 <= y <= 3**a
                mod = q*3**a
                num = y*2**t-c*3**a
                v = c
                parities = []
                for _ in range(t):
                    parities.append(v % 2)
                    v = step(v)
                d = [j for j, e in enumerate(reversed(parities), 1) if e]
                assert num == sum(3**j*2**(t-b) for j, b in enumerate(d))
                words.append((a, num, mod))
            for u in range(q):
                ref = Counter((a, (num+3**a*u)*pow(2**t, -1, mod) % mod)
                              for a, num, mod in words)
                direct = Counter()
                for j in range(2**t):
                    x = (u or q)+q*j
                    y, a = forward(x, t)
                    direct[a, y % (q*3**a)] += 1
                assert ref == direct
                count += len(words)
    print("Extra-digit identities:", count, "inputs, retaining odd count.")


def bands():
    b, t = ln_interval(2)
    h, u = ln_interval(3)
    assert ln_interval(F(60, 41))[0] > F(379, 1000)
    z = F(22, 7)*F(147, 1000)/h
    c = 1-z*z/2+z**4/24-z**6/720
    assert 0 < z < 1 and c > 0 and c*c > F(5, 6)
    p, q = 15601, 24727
    assert gcd(p, q) == 1 and F(p, q) < b/u <= t/h < F(p, q)+F(1, q*q)
    r = 2**48
    assert q*q < 3*r*h
    w, mult = F(129, 128), F(97, 56)
    assert min(ln_interval(mult/w)[0], ln_interval(3/(mult*w))[0]) > F(541, 1000)
    lim = (10**15*(2/(3*h)+F(8, 3*q))+q+1)/(4*r)
    assert lim < F(540, 1000)
    print("Band separation > 0.541, high path correction through 10^15 < 0.540.")


def check_words():
    # y = 1 is added to test an actual nontrivial multi-lap correction.
    nmax = 9
    targets = range(1, 2**nmax+1)
    order = 5
    coefs, eps = poly(order, 10)
    sums = [Counter() for _ in range(nmax+1)]
    layers = [Counter() for _ in range(nmax+1)]
    raw = [{} for _ in range(nmax+1)]
    slope = [{} for _ in range(nmax+1)]
    hits, periods = Counter(), {}
    for y in targets:
        for j in range(1, nmax+1):
            z, a = forward(y, j)
            if z == y:
                periods[y] = (j, 3**a)
                break
    for x in range(1, 2**(2*nmax)+1):
        y, power = x, 1
        for n in range(nmax+1):
            if y <= 2**(2*nmax-n):
                sums[n][y] += power
                if y != 2 and (y == 1 or y <= 2**n):
                    hits[n, y] += 1
                    layers[n][y] += F(1, x)
                    moment = raw[n].setdefault(y, [0]*order)
                    u = 2**n*y-power*x
                    assert u >= 0
                    w = power
                    for j in range(order):
                        moment[j] += w
                        w *= u
            if y % 2:
                power *= 3
            y = step(y)
    cells = 0
    for n in range(nmax+1):
        for y in [1, *range(3, 2**n+1)]:
            if n:
                rec = sums[n-1][2*y]
                if y % 3 == 2:
                    rec += 3*sums[n-1][(2*y-1)//3]
                assert sums[n][y] == rec
            m = [F(v, 2**(n*(j+1))*y**j) for j, v in enumerate(raw[n][y])]
            first = list(m)
            integer = sums[n][y]
            result = F(0)
            if y in periods:
                length, b = periods[y]
                ratio = F(b, 2**length)
                integer += (2**length-b)*sum(
                    2**(j-length)*sums[n-j][y] for j in range(length, n+1, length))
                if n >= length:
                    prev = raw[n-length][y]
                    for i in range(order):
                        first[i] -= ratio*sum(
                            comb(i, j)*ratio**j*(1-ratio)**(i-j)
                            *F(prev[j], 2**((n-length)*(j+1))*y**j) for j in range(i+1))
                    result = slope[n-length][y]
            result += sum(c*v for c, v in zip(coefs, first))/y
            slope[n][y] = result
            true = layers[n][y]
            assert 0 < F(integer, 2**n*y) <= true <= F(121*integer, 81*2**n*y)
            assert (1-eps)*true <= result <= (1+eps)*true
            cells += 1
    print("Return and moment enclosures:", cells, "cells and", sum(hits.values()), "sources.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required.")
    bands()
    extra()
    check_words()
