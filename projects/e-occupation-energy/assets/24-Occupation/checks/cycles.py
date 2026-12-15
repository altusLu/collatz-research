"""Verify integer sieve counts, sample witnesses, logarithms and Farey bounds.

The default mode reads the saved summaries. To recompute the trajectories, give
--replay PATH_TO_DESCENT PATH_TO_EXTEND PATH_TO_SIEVE. This takes much longer.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess

ROOT = Path(__file__).resolve().parent
B, K = 28, 12


def slope_counts(start, odd, last):
    counts = Counter({odd: 1})
    for j in range(start+1, last+1):
        counts = Counter({a: counts[a]+counts[a-1] for a in range(j+1) if 3**a > 2**j})
    return counts


def witness(x, initial, jumps, odd=None):
    assert (1 if initial == B else 2**40) < x <= 2**(40 if initial == B else 48)
    assert x % 3 != 2
    y, h = x, 0
    for j in range(1, initial+K*jumps+1):
        h += y % 2
        y = (3*y+1 if y & 1 else y)//2
        if j == B and odd is not None:
            assert h == odd
        if odd is not None and j <= initial:
            assert 3**h > 2**j
        if j >= initial and (j-initial) % K == 0:
            assert (y < x) == (j == initial+K*jumps)
    return initial+K*jumps


def base40():
    with (ROOT/"range40.csv").open(encoding="utf8", newline="") as f:
        rows = [(r[0], *map(int, r[1:])) for r in list(csv.reader(f))[1:]]
    count, removed = 1, 0
    for j in range(1, B+1):
        tag, level, down, shared, kept, covered = rows[j-1]
        assert (tag, level) == ("lift", j) and shared == 0
        assert 0 <= down <= 2*count and kept+down+shared == 2*count
        removed += (down+shared)*2**(40-j)
        assert covered == removed and removed+kept*2**(40-j) == 2**40
        count = kept
    assert count == 4287281
    tag, level, one, small, scan, wide = rows[B]
    assert (tag, level, one, small, scan) == ("finish", 40, 1, 5853567643, 11707135332)
    assert 0 <= wide and one+small+scan == count*2**(40-B)
    hist = rows[B+1:-1]
    assert all((a, b, c, d, f) == ("jump", j, 0, 0, 0) and e >= 0
               for j, (a, b, c, d, e, f) in enumerate(hist))
    assert sum(r[4] for r in hist) == scan and hist[-1][4] > 0
    tag, depth, v, w, x, covered = rows[-1]
    assert (tag, v, w, covered) == ("last", 0, 0, 2**40)
    assert witness(x, B, len(hist)-1) == depth
    print("2^40 summary checked. Sample", x, "at", depth, "steps.")


def read(path):
    with path.open(encoding="utf8", newline="") as f:
        return [tuple(map(int, r)) for r in list(csv.reader(f))[1:]]


def extension():
    # The slope-only rejection is valid on (2^40, 2^48].
    for j in range(1, 49):
        for a in range(j+1):
            if 3**a < 2**j:
                assert a <= 30 and (2**j-3**a)*2**40 > 200000*2**j
    assert 3**30 < 200001*2**30
    prefixes = slope_counts(0, 0, B)
    counts = read(ROOT/"sieve.csv")
    assert [r[0] for r in counts] == list(range(18, 29))
    assert sum(r[3] for r in counts) == sum(slope_counts(0, 0, 48).values())
    assert sum(r[4] for r in counts) <= sum(slope_counts(0, 0, 40).values())
    for a, c, d, total, low, skip, run in counts:
        assert c == prefixes[a] and d == sum(slope_counts(B, a, 48).values())
        assert total == c*d and 0 <= low <= c*2**(40-B)
        assert total == low+skip+run and run > 0 and skip > 0
    rows = read(ROOT/"range48.csv")
    assert len(rows) == len(counts)
    witnesses = []
    for row, audit in zip(rows, counts):
        a, c, d, skip, standard, wide, wide_steps, jumps, x = row
        assert row[:3] == audit[:3]
        assert skip == audit[5] and standard+wide == audit[6]
        assert (standard if a == B else wide) == 0
        assert 0 < jumps <= 1024 and 0 <= wide_steps <= audit[6]*jumps
        witnesses.append((witness(x, 48, jumps, a), -x))
    depth, nx = max(witnesses)
    print("2^48 summary checked, including", sum(r[6] for r in counts),
          "direct tests. Sample", -nx, "at", depth, "steps.")


def ln_interval(t, n=50):
    x = F(t-1, t+1)
    lo = 2*sum(x**(2*k+1)/(2*k+1) for k in range(n))
    return lo, lo+2*x**(2*n+1)/((2*n+1)*(1-x*x))


def constants():
    a, b = ln_interval(2)
    c, d = ln_interval(3)
    drift = b-c/2
    assert 0 < a-d/2 <= drift
    for p, lo, hi, expected in [
        (40, F(16785921, 10590737), F(301994, 190537), 17087915),
        (48, F(85137581, 53715833), F(17087915, 10781274), 102225496),
    ]:
        R = 2**p
        odd_pair = F(1, 2*R)+F(3, 2*(4*R-1))
        assert F(5, 6*R) <= odd_pair <= F(1, R)
        assert lo < c/b and (d+odd_pair/3)/a < hi
        assert hi.numerator*lo.denominator-lo.numerator*hi.denominator == 1
        length = hi.numerator+lo.numerator
        assert length == expected
        if p == 40:
            assert drift**2/length < F(1211, 10**12)
        else:
            assert drift**2/length < F(2024, 10**13)
            assert drift/length < F(1408, 10**12)
            for n, bound in [(10**5, F(21224, 10**9)), (10**6, F(2122, 10**6))]:
                upper = F((n+1)*(n+3), 3*R)*(b+d+(1+p*b)/n)+F(2, n*R)
                assert upper < bound
        print("R=2^%d: minimum additional period %d" % (p, length))


def replay(binaries, threads):
    assert 1 <= threads <= 16
    for binary, name, args in zip(binaries,
                                 ["range40.csv", "range48.csv", "sieve.csv"],
                                 [[40, B, K, threads], [48, B, K, threads], []]):
        f = ROOT.parents[1]/"tmp"/("cycles-"+uuid4().hex+".csv")
        f.parent.mkdir(parents=True, exist_ok=True)
        try:
            subprocess.run([str(binary.resolve()), *map(str, args), str(f)], check=True)
            assert f.read_bytes().splitlines() == (ROOT/name).read_bytes().splitlines()
        finally:
            f.unlink(missing_ok=True)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", nargs=3, type=Path, metavar=("DESCENT", "EXTEND", "SIEVE"))
    parser.add_argument("--threads", type=int, default=6)
    args = parser.parse_args()
    constants()
    base40()
    extension()
    if args.replay:
        replay(args.replay, args.threads)


if __name__ == "__main__":
    main()
