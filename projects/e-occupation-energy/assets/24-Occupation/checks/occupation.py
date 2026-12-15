"""Integer checks of (275), (311)-(312), (320)-(322) and the raw dyadic table."""
from collections import Counter
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess

ROOT = Path(__file__).resolve().parent
SEEDS = {1: 0, -1: 5, 5: 19, 7237: 119}


def step(x, d):
    return (3*x+d if x & 1 else x)//2


def walk(x, d, n):
    w = [x]
    for _ in range(n):
        w.append(step(w[-1], d))
    return w


def orbit_cycle(x, d):
    path = []
    seen = set()
    while x not in seen:
        seen.add(x)
        path.append(x)
        x = step(x, d)
        assert 0 < x and len(path) < 10000
    return set(path[path.index(x):])


def windows(d):
    # Window lengths also cross several short periods. Weights have no normalization.
    paths = {x: walk(x, d, 160) for x in range(1, 90)}
    for n, k in [(1, 1), (12, 6), (32, 5), (51, 51), (70, 17)]:
        L, kW = Counter(), Counter()
        for x, path in paths.items():
            w = 1+(x*x) % 43
            v = Counter(path[:n])
            later = [Counter(path[i:i+n]) for i in range(k)]
            for y, count in v.items():
                assert all(row[y] >= count-1 for row in later)
                assert count <= walk(y, d, n-1).count(y)
                L[y] += w*count
            for row in later:
                for y, count in row.items():
                    kW[y] += w*count
        s = sum(L.values())//n
        assert sum(kW.values()) == k*n*s and sum(L.values()) == n*s
        kD = Counter({y: max(0, k*t-kW[y]) for y, t in L.items()})
        assert max(kD.values()) <= k*s and 2*sum(kD.values()) <= k*(k-1)*s
        kw = max(v for y, v in kW.items() if y >= 3)
        assert 2*k*sum(v*v for y, v in L.items() if y >= 3) <= (
            2*n*s*kw+s*(k-1)*(kw+k*s))


def crossing():
    # In multiplicative coordinates compare 2^i / 3^a with a rational
    # threshold P/Q. Exact equality at first passage is allowed.
    tests = 0
    for k in range(1, 12):
        for mask in range(1 << k):
            vals = [(1, 1)]
            for j in range(k):
                u, v = vals[-1]
                vals.append((2*u, v*(3 if mask >> j & 1 else 1)))
            for P, Q in [(2, 1), (4, 3), (7, 5), (16, 9), (3, 1)]:
                a, b = vals[-1]
                reached = a*Q >= b*P
                first = reached and all(u*Q < v*P for u, v in vals[:-1])
                reverse = reached
                r, t = 1, 1
                for j in reversed(range(k)):
                    r *= 2
                    t *= 3 if mask >> j & 1 else 1
                    reverse &= r*b*P > t*a*Q
                assert first == reverse
                tests += 1
    return tests


def lifting(d, limit):
    for m in range(1, limit+1):
        X = 2**m
        reps = {}
        for c in range(1, X+1):
            w = walk(c, 1, m)
            a = sum(t & 1 for t in w[:-1])
            u, D = w[-1], 3**a
            q = (d*c-1)//X
            r = d*c-q*X
            other = walk(r, d, m)
            v = other[-1]
            assert 1 <= r <= X and r not in reps
            assert all((x-z) % 2 == 0 for x, z in zip(w[:-1], other[:-1]))
            assert 1 <= u <= D and v == d*u-q*D
            residue = 1+(d*u-1) % D
            if d > 1:
                assert (r % d != 0) == (d*c > X)
                assert (residue % d != 0) == (d*u > D)
            if v != residue:
                assert d > 1 and v > D and (X-r)*2**a < d*X
            reps[r] = v
        assert len(reps) == X


def validate(path):
    with path.open(encoding="utf8", newline="") as f:
        rows = [{k: int(t) for k, t in r.items()} for r in csv.DictReader(f)]
    assert [(r["d"], r["m"]) for r in rows] == [
        (d, m) for d in SEEDS for m in range(1, 29)]
    for d, seed in SEEDS.items():
        ring = orbit_cycle(1, d)
        alt = orbit_cycle(seed, d) if seed else set()
        assert not ring & alt
        if d > 1:
            assert all(x % d for x in ring | alt)
        for r in rows:
            if r["d"] != d:
                continue
            m, n = r["m"], r["n"]
            X = 2**m
            assert X*X*3**n <= 4**n and X*X*3**(n-1) > 4**(n-1)
            assert r["sources"] == X - (X//d if d > 1 else 0)
            assert (r["principal"], r["length"]) == (min(ring), len(ring))
            assert (r["second"], r["period"]) == (min(alt, default=0), len(alt))
            a, b, j = r["remaining"], r["second_mass"], r["endpoints"]
            p, q, u = r["pairs"], r["second_pairs"], r["peak"]
            assert 0 <= b <= a <= r["sources"] and 0 <= j <= a
            assert b <= q <= b*b and b*b <= q*len(alt)
            assert a <= p <= a*u <= a*a and a*a <= p*j
            assert q <= p and u*u <= p and (not u or r["peak_at"] not in ring)
            if m <= 12:
                freq = Counter()
                for x in range(1, X+1):
                    if d > 1 and not x % d:
                        continue
                    y = walk(x, d, n)[-1]
                    if y not in ring:
                        freq[y] += 1
                assert (a, j, p) == (sum(freq.values()), len(freq),
                                     sum(v*v for v in freq.values()))
                assert u == max(freq.values(), default=0)
                assert r["peak_at"] == min((y for y in freq if freq[y] == u), default=0)
                assert b == sum(freq[y] for y in alt)
                assert q == sum(freq[y]**2 for y in alt)
            if m == 28:
                print("d =", d, "n =", n, "collision =", p / r['sources']**2)
    return rows


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", type=Path, metavar="EXECUTABLE")
    args = parser.parse_args()
    for d in SEEDS:
        windows(d)
        lifting(d, 12)
    count = crossing()
    original = ROOT/"critical.csv"
    rows = validate(original)
    if args.replay:
        scratch = ROOT.parents[1]/"tmp"/("critical-"+uuid4().hex+".csv")
        scratch.parent.mkdir(parents=True, exist_ok=True)
        try:
            subprocess.run([str(args.replay.resolve()), "28", str(scratch)], check=True)
            assert scratch.read_bytes().splitlines() == original.read_bytes().splitlines()
        finally:
            scratch.unlink(missing_ok=True)
    print(len(rows), "dyadic rows checked.", count, "word/threshold comparisons.")


if __name__ == "__main__":
    main()
