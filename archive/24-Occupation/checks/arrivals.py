"""Exact first arrivals, sibling paths, sparse branch selection and clock tests."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import chain
import argparse

from finite import ROOT, UNIT, LIMITS, result
from occupation import step, walk, SEEDS
from moments import data


def pre(y, d):
    t = 2*y-d
    return (2*y, t//3) if t >= 3 and t % 3 == 0 else (2*y,)


def sibling(x, d):
    return next((z for z in pre(step(x, d), d) if z != x), None)


def ray(x, d, cap=600):
    seen = {}
    while x not in seen and len(seen) < cap:
        seen[x] = len(seen)
        x = step(x, d)
    path = list(seen)
    return path, set(path[seen[x]:]) if x in seen else set()


def geometry():
    cases = arrivals = 0
    worst = 0
    for d in SEEDS:
        paths = [ray(x, d) for x in range(1, 109)]
        sets = [set(p) for p, _ in paths]
        rings = set().union(*(ring for _, ring in paths))
        entries = {x for y in rings for x in pre(y, d) if x not in rings}
        for p, _ in paths:
            bs = {sibling(y, d) for y in p} - {None}
            for t in sets:
                worst = max(worst, len(t & bs))
                assert len(t & bs) <= 3 and len(t & entries) <= 1
                cases += 1
            if d == 1:
                assert p[-1] in (1, 2)
                for R in (3, 9, 25, 48):
                    low = {v for v in p if v <= R} | {1, 2}
                    for p2, _ in paths:
                        end = next(i for i, y in enumerate(p2) if y <= R)
                        if set(p2[:end]) & (bs | entries):
                            assert p2[end] in low
                            arrivals += 1
    assert worst == 3 and arrivals > 0
    print(cases, "sibling path counts, maximum", worst, "and", arrivals, "first low entries.")


def recurrence():
    tests = 0
    for d in SEEDS:
        # A finite integer initial vector, with all its pushforward included.
        v = Counter({x: (17*x+7) % 31+1 for x in range(1, 180)})
        kernel = Counter()
        for x, c in v.items():
            kernel[x] -= c
            kernel[step(x, d)] += c
        nmax = 49
        f, h = ([Counter() for j in range(nmax+1)] for _ in range(2))
        for x, c in kernel.items():
            p, _ = ray(x, d, nmax+1)
            for j, y in enumerate(p):
                f[j][y] += v[x]
                h[j][y] += c
        periods = {}
        for y in v:
            pos = walk(y, d, nmax)[1:]
            if y in pos:
                periods[y] = pos.index(y)+1
        for j in range(nmax):
            for y in set().union(v, f[j], f[j+1], h[j]):
                correction = v[y] if periods.get(y) == j+1 else 0
                assert f[j+1][y]-f[j][y] == h[j][y]-correction
                tests += 1
    print(tests, "first-return-corrected coordinate differences.")


def cutoff():
    # Exact unbounded source v(x)=1/x. Only finitely many starts can first hit
    # a given y in at most n steps, including for the once-shifted correction.
    count = 0
    for y in (1, 2, 3, 4, 5, 7, 8, 10, 19, 59, 257, 983):
        period = next((j for j, z in enumerate(walk(y, 1, 16)) if j and z == y), 0)
        layers = [{y}]
        for n in range(16):
            layers.append({z for x in layers[-1] for z in pre(x, 1) if z != y})
        assert len(set(chain.from_iterable(layers))) == sum(map(len, layers))
        for R in (3, 9, 16, 45, 210):
            def b(x):
                return min(F(1), F(R)/x)
            def lam(x):
                return (b(x)-b(2*x)/2-b(F(2*x, 3))/2)/x
            def kappa(x):
                return sum(F(1, z) for z in pre(x, 1))-F(1, x)
            def e(x):
                return sum((b(z)-b(z+F(1, 3)))/z for z in pre(x, 1) if z % 2)
            total = signed = F(0)
            previous = F(0)
            for n, layer in enumerate(layers):
                f = sum(F(1, x) for x in layer)
                moving = sum(b(x)/x for x in layer)
                revisit = (1-b(y))/y if not period or period > n else 0
                assert f == total+moving+revisit+signed
                assert total >= previous
                previous = total
                total += sum(lam(x) for x in layer)
                signed += sum(kappa(x)*(1-b(F(2*x, 3)))-e(x) for x in layer)
                count += 1
            for x in range(1, 2*R+1):
                assert lam(x) >= 0
                assert bool(lam(x)) == (R < 2*x < 3*R)
    print(count, "exact first-visit decompositions with fixed cutoff.")


@lru_cache(None)
def selected(R, n):
    v = set(range(1, R+1))
    layer = v.copy()
    for _ in range(1, n):
        layer = {step(y, 1) for y in layer}-v
        if not layer:
            break
        v.update(layer)
    pairs = sorted(y for y in v if y >= 3 and y % 2 and 3*y+1 in v)
    assert len(pairs) <= R
    return len(v), pairs


def selectors():
    for e in range(3, 10):
        R = 2**e
        for n in (1, 2, 7, 17, 35, 60):
            v = set(chain.from_iterable(walk(x, 1, n-1) for x in range(1, R+1)))
            counts = Counter(step(x, 1) for x in v)
            y = sorted((2*z-1)//3 for z, c in counts.items() if z > 2 and c == 2)
            assert selected(R, n) == (len(v), y)
    # Explicit long odd runs, no assumption about the rest of the trajectory.
    for r in range(3, 202, 2):
        a, b = (3**r-1)//2, (3**(r+1)-1)//2
        assert a % 2 and b == 3*a+1
        assert walk(2**r-1, 1, r+1)[-1] == a
        assert walk(2**(r+1)-1, 1, r+2)[-1] == b
    print("42 independent sparse selections and 100 explicit high-branch constructions.")


def sparse_rows(lower, upper, write):
    rows = []
    for n in range(1, len(lower)):
        lo, hi = lower[n], upper[n]
        for e in range(3, 15):
            R = 2**e
            size, odd = selected(R, n)
            high = 3*max(odd, default=1)+1
            if high >= len(lo):
                break
            # For d=1 these paths all lead to the main ring, so the two
            # predecessors and 4 are nonperiodic: P_n=f_n at every readout.
            low = sum(2*lo[y]*lo[3*y+1] for y in odd)-hi[4]**2
            top = sum(2*hi[y]*hi[3*y+1] for y in odd)-lo[4]**2
            rows.append(dict(n=n, R=R, visited=size, pairs=len(odd), last=high,
                             filtered_lo=low, filtered_hi=top))
    result("sparse.csv", rows, write)


def verify_sparse():
    rows = list(data("sparse.csv"))
    seen = {}
    for row in rows:
        n, R, size, count, high, low, top = map(int, row.values())
        size2, odd = selected(R, n)
        assert size == size2 and count == len(odd) <= R
        assert high == 3*max(odd, default=1)+1 and low <= top and (n, R) not in seen
        assert high < max(hi for _, hi, j in LIMITS if j >= n)
        if (n, R//2) in seen:
            last = seen[n, R//2]
            assert last[0] <= low and last[1] <= top
        seen[n, R] = low, top
        if n <= 9 and R <= 64:
            @lru_cache(None)
            def full(j, y):
                if j == 0:
                    return F(1, y)
                return sum(full(j-1, z) for z in pre(y, 1))
            ref = 2*sum(full(n, y)*full(n, 3*y+1) for y in odd)-full(n, 4)**2
            assert low <= ref*UNIT**2 <= top
    assert list(seen) == sorted(seen)
    for n in range(1, 61):
        cap = max(hi for _, hi, j in LIMITS if j >= n)
        assert [r for j, r in seen if j == n] == [
            2**e for e in range(3, 15)
            if 3*max(selected(2**e, n)[1], default=1)+1 < cap]
    print(len(rows), "sparse branch intervals,", sum(lo > 0 for lo, _ in seen.values()),
          "positive,", sum(hi < 0 for _, hi in seen.values()), "negative.")
    for key in [(32, 2048), (36, 512), (44, 128), (52, 32), (57, 32)]:
        print(key, [float(F(t, UNIT**2)) for t in seen[key]])


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    geometry()
    recurrence()
    cutoff()
    selectors()
    verify_sparse()


if __name__ == "__main__":
    main()
