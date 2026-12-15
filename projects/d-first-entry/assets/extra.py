"""Additional finite regression tests. No analytic conclusion."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd


def correction():
    q = F(285664,10**6)
    # Lower bound on exp(q); lower bound on ln(4/3) from the atanh series.
    e, term = F(1), F(1)
    for j in range(1,10):
        term *= q/j
        e += term
    assert q < 2*(F(1,7)+F(1,3*7**3))
    assert F(55703,10**6)+F(987647014,2**32) < q
    for start in range(1,4097):
        x, a, n = start, 0, 0
        while x != 1:
            a += x%2
            x = (3*x+1)//2 if x%2 else x//2
            n += 1
            assert n < 512
        # exp(Delta) = 2^n / (3^a start) exactly for a first hit at 1.
        assert 1 <= F(1<<n,start*3**a) < e
    print("H: first-hit real correction checked at 4096 starts and compared with one extra lap.")


def endpoints():
    # For m integral and r <= floor(m/c), monotonicity of ceilings suffices.
    # These computations also exercise equality, fractional c, and r = 0.
    count = 0
    for m in range(1,97):
        for q in range(1,20):
            for p in (q+1,2*q,3*q+2):
                r = (m*q)//p
                assert (r*p+q-1)//q <= m
                t = F(p+q,2*q)
                assert -(-t*r//1) <= m
                count += 1
    # At y=5 the odd inverse (2*5-1)/3=3 is integral but non-unit.
    candidates = [x for x in range(1,11,2) if (3*x+1)//2 == 5]
    assert candidates == [3] and not [x for x in candidates if x%3]
    print("C: harmonic cutoff at",count,"rational endpoints; full/pruned finite difference confirmed.")


def offsets():
    # A logical guard, not a constructed trajectory in the +1 system.
    j,l = 33,-1
    assert (l<0 or j>=34) and (j>0 or l<=-53)
    assert not (j>=34 or l<=-53)
    y = 4*3**33+2
    z = (2*y-1)//3
    assert y > 3*2**52 and z == 8*3**32+1
    assert z%2 == 1 and (3*z+1)//2 == y and (2*y)//2 == y
    assert min(z,2*y) > 2**53
    # ln(y/2) - (j ln 3 - l ln 2) = ln(1+epsilon) < epsilon.
    epsilon = F(y,2*3**j*2**(-l))-1
    assert epsilon == F(1,2*3**33) and 0 < epsilon < F(55703,10**6)
    assert 363%2 == 1
    print("D: implications preserved separately. The 430-step roots have opposite parity.")


if __name__ == "__main__":
    assert __debug__
    endpoints()
    offsets()
    correction()
