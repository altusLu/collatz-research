"""An odd-preimage potential with exact averaging over the logarithmic phase."""
from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import defaultdict
import csv
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from cycles import ln_interval
from records import file_check

HERE = Path(__file__).resolve().parent
DEPTH, S, B = 15, 1 << 30, 128
R, STOP, LARGE = 1 << 53, 1000, 2048
WEIGHTS = [(3, 2, 70), (11, 7, 4), (30, 19, 4)]
PAY = F(sum(w*m for _, m, w in WEIGHTS), 1000)
MASS = 1 << 86
EXTRA = 2**20-1
UNIT = 1000*2**20
GRID = [*range(B), *((B+j)<<a for a in range(86) for j in range(B)), B<<86]
COEF = [sum(w for d, _, w in WEIGHTS if d > i) for i in range(STOP)]


def up(x, digits=13):
    a, b = divmod(-(-x.numerator*10**digits//x.denominator), 10**digits)
    return f"{a}.{b:0{digits}d}"


def constants():
    cpp = (HERE/"history.cpp").read_text(encoding="utf8")
    for text in ("S=U(1)<<30", "B=128", "e<=16", "w=r-p[z%m]+2",
                 "(375*w+255)/256"):
        assert text in cpp
    assert all(2**d <= 3**m for d, m, _ in WEIGHTS)
    assert F(2)*F(3, 2)**(DEPTH+1) < LARGE
    assert F(3*LARGE, 2**17) < F(3, 16)
    assert 3*LARGE*S < 2**64 and 375*S*LARGE+255 < 2**64
    assert 4*3**(DEPTH+1) < 2**32 and F(LARGE*S, 3*R) < 1
    assert 2*F(S, 3*UNIT) == F(256, 375)
    assert F(STOP, 3*R) < F(1, 2**20)
    assert PAY == F(244, 1000)


def direct(depth):
    p = [0, S, S]
    for d in range(1, depth+1):
        m = len(p)
        out = [0]*(3*m)
        buckets = defaultdict(lambda: [0, 0])
        for z in range(1, 3*m):
            if z % 3 == 0:
                continue
            choices = []
            for j in range(1, 21):
                u, r = divmod((z << j)-1, 3)
                if not r and u % 3:
                    choices.append(3*p[u % m]//2**j)
            out[z] = S+max(choices)
            w = out[z]-p[z % m]+2
            g = bisect_left(GRID, F(3*UNIT*w, 2*S))
            buckets[g][0] += 1
            buckets[g][1] += w
        p = out
        yield d, dict(buckets)


def read_table(path):
    data = {d: {} for d in range(1, DEPTH+1)}
    with path.open(encoding="ascii", newline="") as f:
        it = csv.reader(f)
        assert next(it) == ["depth", "bin", "count", "sum"]
        for row in it:
            d, j, n, v = map(int, row)
            assert j not in data[d] and 1 <= j < len(GRID) and n > 0
            assert n*GRID[j-1]*256 < 375*v <= n*GRID[j]*256
            assert 2*n <= v < min(2**64, LARGE*S*n)
            data[d][j] = [n, v]
    for d, cells in data.items():
        assert sum(n for n, v in cells.values()) == 2*3**d
    for d, cells in direct(8):
        assert data[d] == cells
    return data


def tests(cells):
    # sum_z (375*w[z] - 256*g)_+, without rounding the thresholds
    n, v = map(sum, zip(*cells.values()))
    out = []
    for j, g in enumerate(GRID):
        if j in cells:
            cnt, wt = cells[j]
            n -= cnt
            v -= wt
        out.append(375*v-256*g*n)
    assert n == v == 0 and min(out) == 0
    return out


@lru_cache(None)
def links(c):
    result = []
    for x in GRID:
        line = []
        for den in (1, 3):
            a = 2*x+den*c*EXTRA
            j = bisect_right(GRID, a//den)-1
            left = a-den*GRID[j]
            if not left or j+1 == len(GRID):
                line.append((j, 1, 2))
            else:
                width = den*(GRID[j+1]-GRID[j])
                assert 0 < left < width
                line += [(j, width-left, 2*width), (j+1, left, 2*width)]
        result.append(tuple(line))
    return result


def rows(data, depths):
    vectors = {d: tests(data[d]) for d in depths}
    mass = [MASS]+[0]*(len(GRID)-1)
    sums = {d: [0] for d in depths}
    for s in range(1, STOP):
        trans = links(COEF[s-1])
        nxt = [0]*len(GRID)
        for v, cell in zip(mass, trans):
            if v:
                for j, a, b in cell:
                    nxt[j] += (a*v+b-1)//b
        mass = nxt
        assert MASS <= sum(mass) <= MASS+4*len(GRID)*s
        for d, test in vectors.items():
            sums[d].append(sum(a*b for a, b in zip(test, mass)))
    return sums


def check_grid(sums, d):
    p = [0, S, S]
    for i in range(1, d+1):
        m = 3**i
        q = [0]*(3*m)
        for z in range(1, 3*m):
            if z % 3:
                q[z] = S+max(3*p[((z << e)//3) % m]//2**e for e in range(1, 17)
                             if (z << e) % 3 == 1 and (z << e) % 9 != 1)
        if i == d:
            defects = [q[j]-p[j % m]+2 for j in range(1, 3*m) if j % 3]
        p = q
    for k in range(1, 11):
        z = 0
        for w in range(1, 2**k, 2):
            a = c = 0
            for i in range(1, k+1):
                a += (w >> (i-1)) & 1
                c += COEF[k-i]*EXTRA*2**i*3**(k-a)
            z += sum(max(0, v*UNIT*3**k-c*S) for v in defects)
        assert F(z, 6**k*UNIT) <= F(sums[d][k], 2*MASS*375)


def phase(x):
    # Upper bound for G(x/2)/x for 1 <= x < 2.
    u = x/2
    return (1-u*u*(sum(1/(j*(j+u)) for j in range(1, 33))+F(1, 33)))/x


def bound(depth, values, radius):
    M = 3**(depth+1)
    start = (radius//M).bit_length()-1
    x = F(radius, M*2**start)
    assert 1 <= x < 2 and start > 0
    first = phase(x)
    ln2 = ln_interval(2)[1]
    denom = 2*M*MASS*375*S
    bulk = (first*values[start]+ln2*sum(values[start+1:]))/denom
    theta = F(966, 1000)
    # ((1+sqrt(3))/(2*sqrt(2)))^2 = (2+sqrt(3))/4
    assert (4*(theta*(1-F(1, 6*radius)))**2-2)**2 > 3
    assert 4*(theta*(1-F(1, 6*radius)))**2 > 2
    assert LARGE*1000 <= 256**2*COEF[0]
    far = LARGE*256*theta**STOP/(1-theta)
    edge = F(LARGE+2, radius)+F(2*PAY, radius)+F(2*LARGE*(start+1), M*2**start)
    divisor = 1-PAY*(F(4, 3)+F(2, 9*radius))
    z = (bulk+far+edge)/divisor
    return start, first, bulk, far, edge, divisor, z, z/3


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--replay", type=Path)
    cli.add_argument("--file", type=Path, default=HERE/"history.csv")
    cli.add_argument("--report", action="store_true")
    args = cli.parse_args()
    assert __debug__
    constants()
    if args.replay:
        file_check(args.replay, (DEPTH,), args.file)
    data = read_table(args.file)
    sums = rows(data, [4, 14, 15])
    check_grid(sums, 4)
    for r in (R, 3*R//2):
        for d in (14, 15):
            first, *values = bound(d, sums[d], r)
            if args.report:
                print(d, r, first, *(up(x) for x in values))
    hi = bound(15, sums[15], R)[-1]
    lo = F(987647014, 2**32)+F(2811, 3*2**27)
    assert F(71, 1000) < ln_interval(F(5, 3))[0]/4-F(55703, 10**6)
    assert ln_interval(F(5, 3))[1]+F(55703, 10**6) < F(567, 1000)
    assert 40*(ln_interval(2)[0]-F(1+2*55703, 10**6)) > 41*(ln_interval(F(5, 3))[1]+F(55704, 10**6))
    assert hi < F(55702352, 10**9) and lo+hi < F(285664, 10**6) < ln_interval(F(4, 3))[0]
    assert bound(14, sums[14], R)[-1] < F(56577088, 10**9)
    print("High correction <=", up(hi), "combined <=", up(lo+hi))


if __name__ == "__main__":
    main()
