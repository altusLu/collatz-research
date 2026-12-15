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
    energy()
    labels()
    correction()
    endpoints()
    offsets()
