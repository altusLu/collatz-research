"""Rational tests of the mean projection, moving cutoff and principal deficit."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import argparse
import csv
import io

from cycles import ln_interval
from moments import ROOT, data
from occupation import SEEDS, walk, step, orbit_cycle


def decimal(x, up=False):
    unit = 10**10
    t = -((-x*unit)//1) if up else (x*unit)//1
    return ("-" if t < 0 else "") + str(abs(t)//unit) + "." + str(abs(t) % unit).zfill(10)


def table(write):
    a, b = ln_interval(F(4, 3))
    lo, hi = F(1), F(1)
    bounds = []
    buf = io.StringIO()
    wr = csv.writer(buf, lineterminator="\n")
    wr.writerow(["n", "primary_lower", "primary_upper", "deficit_lower", "deficit_upper"])
    for n, h in enumerate(data("first.csv")):
        assert int(h["n"]) == n+1
        lo += F(h["strong_lo"])
        hi += F(h["strong_hi"])
        lower, upper = n*a/2-hi, n*b/2-lo
        assert lower <= upper < 0
        bounds.append((lower, upper))
        wr.writerow([n, decimal(lo), decimal(hi, True), decimal(lower), decimal(upper, True)])
        if n <= 13:
            # All n-step preimages of 1 or 2 are at most 2^(n+1).
            y = sum(F(1, x) for x in range(1, (1 << (n+1))+1)
                    if walk(x, 1, n)[-1] in (1, 2))
            z = sum(F(1, x) for x in range(1, (1 << (n+1))+1)
                    if 1 in walk(x, 1, n+1))
            assert lo <= y == z <= hi
    assert len(bounds) == 62
    assert bounds[16][1] < bounds[61][0] < bounds[61][1] < bounds[0][0]
    assert bounds[16][1] < F(-2865, 1000) and bounds[61][0] > F(-1503, 1000)
    dest = ROOT/"gaps.csv"
    if write:
        dest.write_bytes(buf.getvalue().encode("ascii"))
    assert dest.read_bytes() == buf.getvalue().encode("ascii")
    print("62 principal deficits enclosed. 14 complete layers checked by forward enumeration.")


def projection():
    tests = 0
    for offset, seed in SEEDS.items():
        paths = [walk(x, offset, 90) for x in [1, 2, seed or 3, 4, 7, 11, 19]]
        rings = {tuple(sorted(orbit_cycle(1, offset)))}
        if seed:
            rings.add(tuple(sorted(orbit_cycle(seed, offset))))
        for n in (4, 9, 26, 61, 80):
            # Include the main ring to exercise the projection even for +1.
            active = [o for o in rings if len(o) < n]
            total, small = Counter(), Counter()
            for i, path in enumerate(paths):
                v = Counter(path[:n])
                projected = sum(v0**2 for v0 in v.values())
                for o in active:
                    vals = [v[y] for y in o]
                    assert max(vals)-min(vals) <= 1
                    projected -= F(sum(vals)**2, len(o))
                # If other unlisted cycles occur, add them before estimating.
                if projected > n:
                    o = orbit_cycle(path[0], offset)
                    assert tuple(sorted(o)) not in rings and len(o) < n
                    projected -= F(sum(v[y] for y in o)**2, len(o))
                assert 0 <= projected <= n
                for y, count in v.items():
                    total[y] += (i+1)*count
                    if i < 3:
                        small[y] += (i+1)*count
                tests += 1
            residual = {y: F(w) for y, w in total.items()}
            energy, means, errors = sum(w*w for w in total.values()), 0, 0
            for o in active:
                mean = F(sum(total[y] for y in o), len(o))
                correction = F(sum(small[y] for y in o), len(o))-small[min(o)]
                errors += (mean-total[min(o)]-correction)**2
                for y in o:
                    residual[y] = total[y]-mean
                means += len(o)*mean**2
            assert energy == means+sum(w*w for w in residual.values())
            assert errors <= sum(range(4, len(paths)+1))**2
    print("Projection identities:", tests, "path windows.")


S = 1 << 96
r = F(33, 32)**2


@lru_cache(None)
def R(j):
    return 4*r**(j+1)


@lru_cache(None)
def b(j, x):
    # Use the same rational discretization everywhere in the algebraic identity.
    return F(isqrt(int(S*S*min(1, R(j)/x))), S)


def kappa(y):
    return (F(3, 2*y-1) if y % 3 == 2 else 0) - F(1, 2*y)


def preimages(y):
    yield 2*y
    if y % 3 == 2:
        yield (2*y-1)//3


def zeta(j, y):
    return (b(j-1, y)-(b(j, 2*y)+b(j, F(2*y, 3)))/2)/y


def error(j, y):
    e = (1-b(j, F(2*y, 3)))*kappa(y)
    if y % 3 == 2:
        x = (2*y-1)//3
        e -= (b(j, x)-b(j, F(2*y, 3)))/x
    return e


def moving():
    assert F(1, 2) < F(708, 1000)**2 and F(3, 2) < F(1225, 1000)**2
    assert F(708+1225, 2000)*F(33, 32) < 1
    samples = 0
    for j in range(40):
        for y in range(1, 310):
            mass = zeta(j, y)
            assert 0 <= mass <= b(j-1, y)/y
            if 2*y <= R(j):
                assert mass == 0
            if y >= R(j-1):
                assert mass > 0
            delta = sum(b(j, x)/x for x in preimages(y))-b(j-1, y)/y
            assert kappa(y) == delta+mass+error(j, y)
            samples += 1
    for y in range(1, 27):
        inv = [y]
        ans = (1-b(-1, y))/y
        for n in range(11):
            exact = sum(F(1, x) for x in inv)
            assert ans+sum(b(n-1, x)/x for x in inv) == exact
            ans += sum(zeta(n, x)+error(n, x) for x in inv)
            inv = [z for x in inv for z in preimages(x)]
    print("Moving identity tested on", samples, "positions and 286 full inverse trees.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    opt = parser.parse_args()
    projection()
    moving()
    table(opt.write)
