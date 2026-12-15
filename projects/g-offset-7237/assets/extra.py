"""Additional finite regression tests. No analytic conclusion."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd


def labels():
    # Only finite observed hits are labeled. Unknowns stay in a distinct
    # category even when an iteration budget is exhausted.
    d = 7237
    assert all(d%k for k in range(2,86))
    cycles = {}
    for lo, period, score in ((119,804,0),(125,868,18)):
        z, states, signed = lo, set(), 0
        for _ in range(period):
            assert z not in states and z not in cycles and z%d
            states.add(z)
            cycles[z] = lo
            signed += (z%4 == 3) - (z%4 == 0)
            z = (3*z+d)//2 if z%2 else z//2
        assert z == min(states) == lo and signed == score
    for N in range(6,13):
        for k in (0, N//2, N-1):
            counts = [Counter() for _ in range(1<<k)]
            words = {}
            for x in range(1,2**N+1):
                c = (x-1)%(1<<k)
                z, w = x, 0
                for t in range(k):
                    w |= (z%2)<<t
                    z = (3*z+d)//2 if z%2 else z//2
                assert words.setdefault(c,w) == w
                z = x
                for _ in range(48):
                    if z in cycles:
                        break
                    z = (3*z+d)//2 if z%2 else z//2
                counts[c][cycles.get(z,0)] += 1
            K = 1<<k
            L = 1<<(N-k)
            assert len(set(words.values())) == K
            assert all(sum(b.values()) == L for b in counts)
            for label in (0,119,125):
                p = F(sum(b[label] for b in counts), K*L)
                cross = sum((F(b[label],L)-p)**2 for b in counts)/K
                within = F(sum(b[label]*(L-b[label]) for b in counts),K*L**2)
                assert within + cross == p*(1-p)
            joint = sum(b[119]*b[125] for b in counts)
            if N == 12 and k == N//2:
                assert joint > 0 and sum(b[0] for b in counts) > 0
    print("F/G: two disjoint cycles, identical prefix words and 63 exact variance tests. Unknowns kept.")


if __name__ == "__main__":
    assert __debug__
    labels()
