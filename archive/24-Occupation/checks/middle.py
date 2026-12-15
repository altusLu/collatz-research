"""One odd count, all low targets. Exact harmonic bounds and independent checks."""
from argparse import ArgumentParser
from collections import defaultdict
from csv import DictReader
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import re

from powers import step
from records import file_check

HERE = Path(__file__).resolve().parent
S = 1 << 81


def measure(x, n):
    y, a = x, 0
    for _ in range(2*n*n):
        a += y % 2
        y = step(y)
    return y, a


def direct(n, end):
    # Scalar iteration. No early stopping, table lookups or time blocks.
    ans = {i: [0]*4 for i in range(3, 2*n+1)}
    for x in range(1, end+1):
        y, a = measure(x, n)
        if a == n*n and y in ans:
            row = ans[y]
            row[0] += 1
            row[1] += S//x
            row[2] = row[2] or x
            row[3] = x
    return ans


def constants():
    src = (HERE/"middle.cpp").read_text(encoding="utf8")
    ends = [int(i) for i in re.findall(r"\d+", re.search(r"ends\[\]=\{([^}]+)\}", src)[1])]
    assert ends == [(2*n << (2*n*n))//3**(n*n) for n in range(10)]
    assert max(ends) < 2**38
    for k in range(1, 13):
        assert (2**55//2**k+1)*3**k < 2**64
        assert 3**k < 2**32
    assert (max(ends)+1)*3**82 < 2**(128+82-2)
    assert 2**38*2**20 < 2**64 and S*(1+38) < 2**128
    return ends


def scaled(q):
    return (10**10*q.numerator)//q.denominator


def audit(file, report, maximum=9):
    limits = constants()
    tables = defaultdict(dict)
    with file.open(encoding="ascii", newline="") as stream:
        rows = DictReader(stream)
        assert rows.fieldnames == "n y count lower first last main over shortage large wide".split()
        for r in rows:
            n, y, *values = map(int, r.values())
            assert y not in tables[n] and min(values) >= 0
            tables[n][y] = values
    assert sorted(tables) == list(range(3, maximum+1))
    peaks = []
    for n, table in tables.items():
        assert list(table) == list(range(3, 2*n+1))
        size = limits[n]
        if n <= 6:
            assert direct(n, size) == {y: v[:4] for y, v in table.items()}
        lo, hi, plain = {}, {}, {}
        total = 0
        X = Q(4, 3)**(n*n)
        for y, values in table.items():
            count, h, x, z, bulk, over, low, large, wide = values
            assert wide <= size and (y == 3 or not any(values[4:]))
            total += count+bulk+over+low+large
            if count:
                assert y % 3 and count <= z-x+1 and 0 < x <= z <= size
                assert count*(S//z) <= h <= count*(S//x)
                assert measure(x, n) == measure(z, n) == (y, n*n)
                assert 3*X*y < 4*x and z <= X*y
            else:
                assert h == x == z == 0
            w = min(1, Q(y, isqrt(n)))
            lo[y] = w*n*Q(h, S)
            hi[y] = w*n*Q(h+count, S)
            plain[y] = w*n*count/(X*y)
            assert plain[y] <= hi[y] and 3*lo[y] <= 4*plain[y]
        assert total == size
        loc = max(lo, key=lo.get)
        assert lo[loc] and all(hi[y] < lo[loc] for y in table if y != loc)
        row = (n, loc, table[loc][0], scaled(lo[loc]), scaled(hi[loc])+1,
               scaled(max(plain.values())), size)
        peaks.append(row)
        if report:
            print(*row, flush=True)
    return peaks


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--file", type=Path, default=HERE/"middle.csv")
    p.add_argument("--replay", type=Path)
    p.add_argument("--threads", type=int, default=6)
    p.add_argument("--report", action="store_true")
    p.add_argument("--max", type=int, default=9)
    a = p.parse_args()
    assert __debug__ and 3 <= a.max <= 9 and 1 <= a.threads <= 16
    if a.replay:
        file_check(a.replay, (a.max, a.threads), a.file)
    audit(a.file, a.report, a.max)
    print("One middle column and the low-target peaks checked.")


if __name__ == "__main__":
    main()
