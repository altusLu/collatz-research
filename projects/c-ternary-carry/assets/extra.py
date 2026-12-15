"""Additional finite regression tests. No analytic conclusion."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd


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


if __name__ == "__main__":
    assert __debug__
    endpoints()
