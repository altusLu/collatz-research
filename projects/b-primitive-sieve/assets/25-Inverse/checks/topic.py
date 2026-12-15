"""Finite checks extracted from XXV; preparation and scope in library/sources.csv."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd
from itertools import combinations
from pathlib import Path
from argparse import ArgumentParser
import subprocess, re, sys

HERE = Path(__file__).resolve().parent


def log_bounds(x, m=48):
    """2 atanh((x-1)/(x+1)), outward rational remainder."""
    x = F(x)
    assert 1 <= x <= 4
    z = (x-1)/(x+1)
    s = sum(2*z**(2*i+1)/(2*i+1) for i in range(m))
    err = 2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return s, s+err


def conv(a, b):
    n = len(a)
    assert len(b) == n
    out = [0]*n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[(i+j) % n] += x*y
    return out


def ternary(j, a=63093, b=100000):
    """Exact gap law at level j using periodicity. No truncated geometric tail."""
    nums, den = [1], 1
    for h in range(1, j+1):
        n, r = 3**h, b-a
        period = 2*n//3
        assert pow(2, period, n) == 1
        weight = [a*r**(e-1)*b**(period-e) for e in range(1, period+1)]
        scale = b**period-r**period
        assert sum(weight) == scale
        dest = [0]*n
        for e, mul in enumerate(weight, 1):
            inv = pow(2, -e, n)
            for x, v in enumerate(nums):
                dest[(inv*(1+3*x)) % n] += mul*v
        # A second description, separating gap=1 from gap>1.
        for x in range(n):
            u = (2*x) % n
            head = nums[u//3]*scale if u%3 == 1 else 0
            assert b*dest[x] == a*head+r*dest[u]
        nums, den = dest, den*scale
        assert sum(nums) == den and not any(nums[::3])
    return nums, den


def primitive_mass(nums, den, prime, order):
    n = len(nums)
    assert n % prime == 0 and order > 0 and order % 2 == 0
    w = nums
    for _ in range(order//2-1):
        w = conv(w, nums)
    assert sum(w) == den**(order//2)
    small = n//prime
    folded = [sum(w[x::small]) for x in range(small)]
    j = n*sum(u*u for u in w)-small*sum(u*u for u in folded)
    assert j >= 0
    return F(j, den**order)


def sieve():
    p = F(63093, 100000)
    q = 1-p
    P2 = (2*p-1)**14
    P3 = 2*(1-3*q/(1+q)**2)**7
    assert primitive_mass([36907, 63093], 100000, 2, 14) == P2
    assert primitive_mass(*ternary(1), 3, 14) == P3
    P4 = primitive_mass(*ternary(4), 3, 14)
    assert P2 < F(8, 10**9) and P3 < F(3848, 10**6) and P4 < F(1274, 10**9)
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    lo, hi = log_bounds(p/q)
    h = log_bounds(1/q)[1]/l2-lo/u3
    gamma = hi/l3
    assert h < F(949955528, 10**9) and gamma < F(488079, 10**6)
    for rate, value, target in ((996400, P3, 533600), (999998, P4, 536184)):
        d = F(rate, 10**6)
        assert P2 < (1-d)*l2 and value < (1-d)*l3
        g = 1-h+(d-h)/14-gamma/10**6
        assert g > F(target, 10**7)
        print("14 blocks, d =", d, "certified gain >", F(target, 10**7))
    # Independently enclose 1-H_2(log_3 2)+1/351 from above.
    alpha = F(630930, 10**6)
    assert F(1, 2) < l2/u3 <= u2/l3 < alpha
    lower = (alpha*log_bounds(1/alpha)[0]+(1-alpha)*log_bounds(1/(1-alpha))[0])/u2
    assert 1-lower+F(1, 351) < F(52894, 10**6)
    print("The 2-cell and 81-cell tests and the matched stopping clock passed.")


if __name__ == "__main__":
    assert __debug__
    parser = ArgumentParser()
    options = parser.parse_args()
    sieve()
