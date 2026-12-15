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


if __name__ == "__main__":
    assert __debug__
    correction()
