"""Check the rotated binary windows and combine them with ternary records."""
from functools import lru_cache
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import argparse
import csv
from records import (HERE, P, arithmetic, credits, decimal, file_check, finish,
                     frequency, initial, ordinary, residue_price, upward)


def read(path, r, s, last, replay=None):
    if replay:
        file_check(replay, (r, s, last), path)
    blocks = 32 << (r-s)
    out = {}
    with path.open(encoding="utf8", newline="") as fp:
        rows = csv.reader(fp)
        assert next(rows) == ["r", "s", "p", "a", "upper", "block"]
        for row in rows:
            u, v, p, a, mass, at = map(int, row)
            assert (u, v) == (r, s) and -1 <= at < blocks
            assert (p, a) not in out and 0 <= mass < P
            assert (at < 0) == (mass == 0)
            out[p, a] = (mass, at)
    assert out.keys() == {(p, a) for p in range(48-s, last-s+1) for a in range(1, p+1)
                          if 2**p < 3**a < 2**(p+r)}
    return out


@lru_cache(maxsize=800000)
def inverse_best(d, z):
    # Independent trit recurrence, scaled by 2^20. Choose how many
    # even inverse steps precede the next odd inverse step.
    ans = 1 << 20
    if d == 0 or z % 3 == 0:
        return ans
    # Total length at least e+j-1 for j odd steps. If 3^d <= 2^(e+d-1)
    # then not even d odd steps can yield slope greater than one.
    for e in range(1 if z % 3 == 2 else 2, (3**d).bit_length()-d+1, 2):
        numerator = (z << e)-1
        assert numerator % 3 == 0
        v = 3*inverse_best(d-1, (numerator//3) % 3**(d-1))
        if v > (ans << e):
            assert v % (1 << e) == 0
            ans = v >> e
    return ans


def passes(x, r, p, a):
    lhs = (3**a) << 20
    b = 0
    for i in range(1, r+1):
        if x & 1:
            x = (3*x+1)//2
            lhs *= 3
            b += 1
        else:
            x //= 2
        d = min(b, 13)
        if lhs <= inverse_best(d, x % 3**d) << (p+i):
            return False
    return True


def block_sum(i, r, s, p, a):
    # Index i may lie in the extra (wrapped) part of a period.
    w = 1 << (s-5)
    histogram = [0]*9
    for t in range(i*w, (i+1)*w):
        if passes((3**a*t) % (1 << r), r, p, a):
            histogram[t % 9] += 1
    return histogram


def price(p, s, window):
    u = [0]*9
    for j, row in enumerate(window):
        mass = upward(P, (1 << s)+max(0, j-1)*(1 << (s-5)))
        for a, count in enumerate(row):
            u[a] += count*mass
    safe = [(r*pow(2, -p, 9)) % 9 for r in (0, 1, 3, 6, 7)]
    return max(sum(u[(r+offset) % 9] for r in safe) for offset in range(9))


def verify(data, r, s, full=False):
    if full:
        for (p, a), (v, at) in data.items():
            blocks = 32 << (r-s)
            hist = [block_sum(i, r, s, p, a) for i in range(blocks+32)]
            totals = [price(p, s, hist[i:i+33]) for i in range(blocks)]
            assert max(totals) == v and (at == -1 or totals.index(v) == at)
    else:
        # Recompute maximizing windows by walking the original binary inputs.
        for p in sorted({48-s, 53-s, 90-s, max(j for j, a in data)}):
            a = next(i for i in range(1, p+1) if 3**i > 2**p)
            v, at = data[p, a]
            assert at >= 0
            win = [block_sum(i, r, s, p, a) for i in range(at, at+33)]
            assert price(p, s, win) == v


def refine(bounds, rows, data, r, s, last):
    for m in range(48, last+1):
        p = m-s
        total = 0
        allcost = residue_price(p % 6, s)
        for a, count in enumerate(rows[p]):
            if count:
                assert 3**a > 2**p
                worst = data[p, a][0] if 3**a < 2**(p+r) else allcost
                total += count*min(worst, allcost)
        bounds[m] = min(bounds[m], total << s)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=HERE)
    parser.add_argument("--k", type=int, default=43)
    parser.add_argument("--r", type=int, default=28)
    parser.add_argument("--s", type=int, default=15)
    parser.add_argument("--last", type=int, default=210)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    assert __debug__ and 16 <= args.k <= 43 and 48 <= args.last <= 480
    assert 8 <= args.s <= 20 and args.s < args.r <= 28 and args.r-args.s <= 14
    arithmetic()
    t = read(args.data/"rotation12.csv", 12, 9, 54, args.replay)
    verify(t, 12, 9, full=True)
    table = read(args.data/f"rot{args.r}s{args.s}.csv", args.r, args.s, args.last, args.replay)
    verify(table, args.r, args.s)
    c = credits(args.k, frequency(args.k, args.data))
    rows = initial(args.k, c)
    bounds = ordinary(args.k, c)
    standard = (args.k, args.r, args.s, args.last) == (43, 28, 15, 210)
    for trial in range(2):
        if trial:
            refine(bounds, rows, table, args.r, args.s, args.last)
        if standard:
            ceilings = (("0.02267706256160", "0.01766614687419"),
                        ("0.00837655911430", "0.00652911934193"))[trial]
            for m, cap in zip((48, 53), ceilings):
                assert finish(bounds, m) <= F(cap)
        if args.report:
            print("rotations", bool(trial))
            for m in (48, 53, 60, 70, 100, 140, 171):
                print(m, decimal(finish(bounds, m), 14, True))
    if standard:
        # The finite inequalities combining T478, T479, T482 and T484.
        plus = 1+finish(bounds, 53)
        assert plus+F("0.282710290275") < F("1.28924")
        for b, roots, gap in ((-1, (1, 5, 17), "0.25229"),
                              (5, (1, 3, 23, 123, 171), "0.38426"),
                              (7237, (1, 3), "0.32680")):
            base = sum(F(1, x) for x in roots)
            unit = F(sum(gcd(i, b) == 1 for i in range(1, abs(b)+1)), abs(b))
            assert base-plus > F(gap)
            assert base+unit*F("0.282611214918") > F("1.54143")
    print("Worst rotated windows and reciprocal tails checked.")


if __name__ == "__main__":
    main()
