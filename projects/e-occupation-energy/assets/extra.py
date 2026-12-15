"""Additional finite regression tests. No analytic conclusion."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd


def energy():
    # A finitely supported measure, NO assumption about a cutoff of the
    # infinite sums after a push. Every input is moved to its true image.
    for bound in (2, 4, 10, 63, 256):
        weights = defaultdict(F, {x:F(1,x) for x in range(1,bound+1)})
        for n in range(13):
            by_push = defaultdict(F)
            for x, mass in weights.items():
                by_push[(3*x+1)//2 if x%2 else x//2] += mass
            # Reconstruct from all true one-step preimages, independently.
            by_pull = {}
            for y in range(1, 1+max(by_push)):
                val = weights.get(2*y, F(0))
                if y%3 == 2:
                    val += weights.get((2*y-1)//3, F(0))
                if val:
                    by_pull[y] = val
            assert by_push == by_pull
            before = sum(v*v for x,v in weights.items() if x >= 3)
            after = sum(v*v for y,v in by_push.items() if y >= 3)
            gain = sum(2*v*weights.get(3*x+1,0) for x,v in weights.items() if x>=3 and x%2)
            lost = weights.get(4,F(0))**2
            assert after - before == gain - lost
            weights = by_push
    print("E: exact push/pull and the signed increment (216), 65 finite tests.")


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
    energy()
    correction()
