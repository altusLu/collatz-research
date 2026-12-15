"""First-hit cross-products and independent fixed-cutoff sign tests."""
from array import array
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import io

from finite import LIMITS, ROOT, UNIT, B, command, numbers, step
from moments import data
from arrivals import sparse_rows
from occupation import SEEDS, walk, orbit_cycle

CUTS = (1, 2, 3, 5, 8, 9, 10, 16, 32, 41, 64, 128, 169, 256, 512,
        681, 682, 1024, 2048, 2729, 4096, 8192, 10921)


def branch_rows(directory, write):
    nmax = max(n for _, _, n in LIMITS)
    ycut = [max(hi-1 for _, hi, m in LIMITS if m >= n) for n in range(nmax+1)]
    lower = [array("Q", [0])*(Y+1) for Y in ycut]
    upper = [array("Q", [0])*(Y+1) for Y in ycut]
    for start, stop, depth in LIMITS:
        count = 0
        for b, n, y, visits, mass, tc, tm in numbers(directory/f"i28_{start}.csv"):
            assert b == B and (y-start)*(depth+1)+n == count
            assert start <= y < stop and 0 <= n <= depth
            assert 0 <= tc <= visits <= 2**n and mass >= tm >= 0
            lower[n][y] = mass
            upper[n][y] = mass+visits
            count += 1
        assert count == (stop-start)*(depth+1)
    stream = io.StringIO()
    wr = csv.writer(stream, lineterminator="\n")
    wr.writerow(["n", "K", "branch_lo", "branch_hi", "P4_lo", "P4_hi", "sign"])
    for n, Y in enumerate(ycut):
        lo, hi = lower[n], upper[n]
        total, ceiling = 0, 0
        prev = 0
        kmax = (Y-4)//6
        for k in range(1, kmax+1):
            a, b = 2*k+1, 6*k+4
            total += 2*lo[a]*lo[b]
            ceiling += 2*hi[a]*hi[b]
            sign = 1 if total > hi[4]**2 else -1 if ceiling < lo[4]**2 else 0
            if k in CUTS or k == kmax or sign != prev:
                if k > 1 and sign != prev and k-1 not in CUTS:
                    wr.writerow([n, k-1, total-2*lo[a]*lo[b], ceiling-2*hi[a]*hi[b],
                                 lo[4], hi[4], prev])
                wr.writerow([n, k, total, ceiling, lo[4], hi[4], sign])
            prev = sign
    dest = ROOT/"branch_limits.csv"
    if write:
        dest.write_bytes(stream.getvalue().encode("ascii"))
    assert dest.read_bytes() == stream.getvalue().encode("ascii")
    aligned(lower, upper, write)
    sparse_rows(lower, upper, write)


def delay(k):
    x = 3*k+2
    for j in range(4097):
        if x == 4:
            return 1+j
        x = step(x)
    raise AssertionError("not certified")


def aligned(lower, upper, write):
    stream = io.StringIO()
    wr = csv.writer(stream, lineterminator="\n")
    wr.writerow(["n", "K", "aligned_lo", "aligned_hi", "shift_lo", "shift_hi",
                 "end_lo", "end_hi"])
    for kmax in (1, 3, 9, 16, 41, 169):
        delays = [delay(k) for k in range(1, kmax+1)]
        terms = [[], []]
        for n, row in enumerate(lower):
            if 6*kmax+4 >= len(row):
                break
            shifted, delta, edges = [], [], []
            for t, matrix in enumerate((lower, upper)):
                term = [2*matrix[n][2*k+1]*matrix[n][6*k+4] for k in range(1, kmax+1)]
                terms[t].append(term)
                time = sum(terms[t][n-j][k] for k, j in enumerate(delays) if n >= j)
                edge = sum(sum(terms[t][i][k] for i in range(max(0, n-j+1), n+1))
                           for k, j in enumerate(delays))
                shifted.append(time)
                delta.append(sum(term))
                edges.append(edge)
            wr.writerow([n, kmax, shifted[0]-upper[n][4]**2, shifted[1]-lower[n][4]**2,
                         delta[0]-shifted[1], delta[1]-shifted[0], *edges])
    dest = ROOT/"aligned.csv"
    if write:
        dest.write_bytes(stream.getvalue().encode("ascii"))
    assert dest.read_bytes() == stream.getvalue().encode("ascii")


def alignment_test():
    intervals = {(n, k): (a-d*d, b-c*c)
                 for n,k,a,b,c,d,sign in (tuple(map(int, r.values())) for r in data("branch_limits.csv"))}
    end, count = {}, 0
    for row in data("aligned.csv"):
        n, K, lo, hi, shift_lo, shift_hi, el, eu = map(int, row.values())
        assert lo <= hi < 0 and shift_lo <= shift_hi
        assert 0 <= el <= eu and (n, K) in intervals
        low, high = intervals[n, K]
        assert lo+shift_lo <= low <= high <= hi+shift_hi
        pl, pu = end.get(K, (0, 0))
        assert el-pu <= shift_hi and eu-pl >= shift_lo
        end[K] = el, eu
        if (n, K) in [(52, 9), (57, 9), (50, 16), (52, 16)]:
            print(n, K, "aligned and shift", [float(F(z, UNIT**2))
                                               for z in (lo, hi, shift_lo, shift_hi)])
        count += 1
    assert count == sum(1 for n,k in intervals if k in end)
    for n in range(10):
        roots = [x for x in range(1, (4 << n)+1) if walk(x, 1, n)[-1] == 4]
        target = sum(F(1, x) for x in roots)**2 - sum(F(1, x*x) for x in roots)
        cross = F(0)
        for j in range(n):
            a = Counter()
            for x in roots:
                a[walk(x, 1, j)[-1]] += F(1, x)
            for x in a:
                if x % 2:
                    assert delay((x-1)//2) == n-j
                    cross += 2*a[x]*a[3*x+1]
        assert cross == target
    print(count, "aligned intervals and 10 complete root-pair identities checked.")


def box(r):
    n, k, a, b, c, d, sign = r
    return F(a-d*d, UNIT**2), F(b-c*c, UNIT**2)


def compare():
    first = data("first.csv")
    rows = [tuple(map(int, row.values())) for row in data("branch_limits.csv")]
    values = {}
    for n, k, a, b, c, d, sign in rows:
        assert (n, k) not in values and a <= b and c <= d
        lower, upper = box((n, k, a, b, c, d, sign))
        assert sign == (1 if lower > 0 else -1 if upper < 0 else 0)
        assert F(c, UNIT) <= F(first[n+1]["strong_hi"])
        assert F(d, UNIT) >= F(first[n+1]["strong_lo"])
        values[n, k] = lower, upper
    assert list(values) == sorted(values)
    for n in range(61):
        cap = (max(hi-1 for _, hi, depth in LIMITS if depth >= n)-4)//6
        present = [k for m, k in values if m == n]
        assert {k for k in CUTS if k <= cap} <= set(present) and max(present) == cap
        for k, j in zip(present, present[1:]):
            x, y = values[n, k]
            s, t = values[n, j]
            assert x <= s and y <= t
            if y < 0 < s:
                assert j == k+1
    assert values[52, 9][0] > 0 and values[57, 9][1] < 0
    assert values[52, 16][0] > F(17, 10000) and values[50, 16][1] < 0
    # Independent exact inverses on a small subrectangle.
    def p(y):
        return F(1, y)

    memo = {}
    def P(n, y):
        if n == 0:
            return p(y)
        if (n, y) not in memo:
            memo[n, y] = P(n-1, 2*y) + (P(n-1, (2*y-1)//3) if y % 3 == 2 else 0)
        return memo[n, y]
    for n in range(14):
        run = -P(n, 4)**2
        for k in range(1, 170):
            run += 2*P(n, 2*k+1)*P(n, 6*k+4)
            if (n, k) in values:
                a, b = values[n, k]
                assert a <= run <= b
    print(len(rows), "certified fixed-cutoff branch intervals.")
    for n, k in [(50, 16), (52, 16), (52, 9), (57, 9)]:
        print("n =", n, "K =", k, "range", tuple(float(t) for t in values[n, k]))


def finite_sets():
    tests = 0
    for d in SEEDS:
        paths = [walk(x, d, 120) for x in range(1, 106)]
        periodic = set()
        for path in paths:
            if len(path) != len(set(path)):
                periodic |= orbit_cycle(path[0], d)
        for n in (2, 5, 16, 32, 73):
            row = Counter(path[n] for path in paths)
            future = Counter(path[n+1] for path in paths)
            v = {x: n for x, path in enumerate(paths) if path.index(path[n]) == n}
            layer = set()
            for x in v:
                y = paths[x][n]
                if x+1 in periodic:
                    continue
                for z, w in enumerate(paths):
                    if x+1 in w:
                        assert (y, z) not in layer
                        layer.add((y, z))
            off = sum(w*w for y, w in row.items() if y not in periodic)
            later = sum(w*w for y, w in future.items() if y not in periodic)
            pairs, exits = 0, 0
            for x, w in row.items():
                if x in periodic:
                    continue
                y = (3*x+d if x % 2 else x)//2
                if y in periodic:
                    exits += w*w
                elif x % 2:
                    pairs += 2*w*row[2*y]
            assert later-off == pairs-exits
            tests += 1
        # Distinct ordered rectangles. Only count common targets that have
        # a certified nonperiodic first visit in the given finite histories.
        rects = {}
        fixed = {y for path in paths if path[-1] in periodic for y in path if y not in periodic}
        for i, path in enumerate(paths):
            for x, y in zip(path, path[1:]):
                if y in fixed:
                    rects.setdefault(y, {}).setdefault(x, set()).add(i)
        total = 0
        seen = set()
        for y, incoming in rects.items():
            if len(incoming) == 2:
                left, right = incoming.values()
                assert not left & right
                total += 2*len(left)*len(right)
                for x in left:
                    for z in right:
                        assert (x, z) not in seen
                        seen.add((x, z))
                        seen.add((z, x))
        assert len(seen) == total <= len(paths)**2
    print(tests, "off-cycle balances and four disjoint rectangle checks passed.")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--from-data", type=Path)
    modes.add_argument("--replay", type=Path, metavar="FINITE")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.from_data:
        branch_rows(args.from_data, args.write)
    if args.replay:
        scratch = ROOT.parents[1]/"tmp"/("branches-"+uuid4().hex)
        scratch.mkdir(parents=True)
        try:
            for lo, hi, n in LIMITS:
                command(args.replay.resolve(), "inverse", lo, hi, n, B, scratch/f"i28_{lo}.csv")
            branch_rows(scratch, args.write)
        finally:
            for lo, hi, n in LIMITS:
                (scratch/f"i28_{lo}.csv").unlink(missing_ok=True)
            scratch.rmdir()
    compare()
    alignment_test()
    finite_sets()


if __name__ == "__main__":
    main()
