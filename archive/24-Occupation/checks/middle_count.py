"""A harmonic count below (4/3)^k with no endpoint test in the statistic."""
from argparse import ArgumentParser
import csv
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
import re
from records import file_check
from powers import step

HERE = Path(__file__).resolve().parent
S = 1 << 58
TOP = 81


def measure(k, x):
    y = x
    a = 0
    for _ in range(2*k):
        a += y % 2
        y = step(y)
    return a, y


def direct(k, size):
    h = p = to1 = other = hits = first = last = 0
    for x in range(1, size+1):
        a, y = measure(k, x)
        v = S//x
        h += v
        if a == k:
            to1 += y == 1
            other += y > 2
            hits += 1
            first = first or x
            last = x
            p += v
    return [k, size, h, hits, p, to1, other, first, last, 0]


def constants():
    src = (HERE/"middle_count.cpp").read_text(encoding="utf8")
    ends = list(map(int, re.findall(r"\d+", re.search(r"ends\[\]=\{([^}]+)\}", src)[1])))
    expected = [0]+[(4**j)//3**j for j in range(1, TOP+1)]
    assert ends == expected
    assert 1+ends[-1].bit_length() < 64 and S*(1+ends[-1].bit_length()) < 2**64
    for l in range(1, 13):
        assert 3**l < 2**32 and 3**l*(1+2**55//2**l) < 2**64
    assert 3*(2**124-1)+1 < 2**128
    return ends


def bounds(row):
    k, size, h, hits, p, *_ = row
    q = Q(comb(2*k, k), 4**k)
    ratio_lo = p/(q*(h+size))
    ratio_hi = (p+hits)/(q*h)
    gap_lo = (2*h-(p+hits)/q)/(4*k*S)
    gap_hi = (2*(h+size)-p/q)/(4*k*S)
    return (ratio_lo, ratio_hi), (gap_lo, gap_hi)


def interval(lo, hi):
    return (10**7*lo.numerator//lo.denominator, -(-10**7*hi.numerator//hi.denominator))


def check(path, top=TOP, report=False):
    ends = constants()
    with path.open(encoding="ascii", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == "k end harmonic count weight to1 other first last wide".split()
        data = [list(map(int, row)) for row in rows]
    assert len(data) == top
    total = prev = pprev = hit0 = 0
    for j, row in enumerate(data, 1):
        k, size, h, hits, p, to1, other, first, last, wide = row
        assert k == j and size == ends[j] and min(row) >= 0
        assert 0 <= wide <= size-prev
        assert (size-prev)*(S//size) <= h-total <= (size-prev)*(S//(prev+1))
        total, prev = h, size
        assert other == 0 and to1 <= hits <= size and first == 1 and first <= last <= size
        assert hits*(S//last) <= p <= min(h, S*hits)
        assert measure(j, first) == (j, 1)
        assert measure(j, last)[0] == j and measure(j, last)[1] <= 2
        assert hits >= hit0 and p >= pprev+(hits-hit0)*(S//last)
        if j <= 36:
            assert direct(j, size) == row
        hit0, pprev = hits, p
        if report and isqrt(j)**2 == j:
            ratio, gap = bounds(row)
            print(isqrt(j), size, hits, to1, *interval(*ratio), *interval(*gap))
    return data


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--file", type=Path, default=HERE/"middle_count.csv")
    cli.add_argument("--max", type=int, default=TOP)
    cli.add_argument("--replay", type=Path)
    cli.add_argument("--threads", type=int, default=4)
    cli.add_argument("--report", action="store_true")
    args = cli.parse_args()
    assert __debug__ and 1 <= args.max <= TOP and 1 <= args.threads <= 16
    if args.replay:
        file_check(args.replay, (args.max, args.threads), args.file)
    check(args.file, args.max, args.report)
    print("Harmonic count below the scale and rational bounds checked.")


if __name__ == "__main__":
    main()
