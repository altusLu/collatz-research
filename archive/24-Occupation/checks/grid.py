"""Rigorous real-offset bound by positive interpolation on a logarithmic grid."""
from fractions import Fraction as F
from functools import lru_cache
from bisect import bisect_right
from pathlib import Path
import argparse
import csv
import io

from cycles import ln_interval
from reciprocal import THETA, up

ROOT = Path(__file__).resolve().parent
END = 400
BINS = 64
WEIGHTS = [(3, 2, 73), (41, 26, 3), (60, 38, 2)]
COEFS = [sum(w for b, _, w in WEIGHTS if b > i) for i in range(END)]
PAY = sum(m*w for _, m, w in WEIGHTS)
UNIT = 1000*2**20
MASS = 2**86
GRID = [*range(BINS), *((BINS+j)<<a for a in range(86) for j in range(BINS)),
        BINS<<86]
TEST = [max(0, 3*UNIT-2*z) for z in GRID]
EXTRA = 2**20-1


@lru_cache(None)
def interpolate(weight):
    out = []
    for z in GRID:
        line = []
        for den in (1, 3):
            value = 2*z+den*weight*EXTRA
            k = bisect_right(GRID, value//den)-1
            if k == len(GRID)-1 or value == den*GRID[k]:
                line.append((k, 1, 2))
                continue
            diff = value-den*GRID[k]
            width = den*(GRID[k+1]-GRID[k])
            assert 0 < diff < width
            line.extend(((k, width-diff, 2*width), (k+1, diff, 2*width)))
        out.append(tuple(line))
    return out


def deficits():
    # The last letter visited (first forward parity) is required to be odd.
    mass = [MASS]+[0]*(len(GRID)-1)
    values = {}
    for k in range(1, END):
        links = interpolate(COEFS[k-1])
        nxt = [0]*len(mass)
        for v, cell in zip(mass, links):
            if v:
                for j, a, b in cell:
                    nxt[j] += (a*v+b-1)//b
        assert MASS <= sum(nxt) <= MASS+4*len(GRID)*k
        mass = nxt
        values[k] = F(sum(c*t for c, t in zip(mass, TEST)), 6*UNIT*MASS)
    return values


def direct(k):
    cost = 0
    for bits in range(1, 2**k, 2):
        a, num = 0, 0
        for j in range(1, k+1):
            a += (bits >> (j-1)) & 1
            num += COEFS[k-j]*EXTRA*2**j*3**(k-a)
        cost += max(0, UNIT*3**k-num)
    return F(cost, UNIT*6**k)


def block(start):
    # Counts at most two unit representatives in each triple of blocks.
    return sum(F(1, v) for v in range(start, 24) if (v-start) % 3 != 2)


def calculate(values, p):
    start = p-4
    bulk = block(16)*values[start]+block(12)*sum(values[k] for k in range(start+1, END))
    # w0=0.078, x >=12*2^k, so D>0 implies 3^a/2^k>1/16.
    assert F(COEFS[0], 1000)*F(12, 13) > F(1, 16)
    far = block(12)*4*THETA**END/(1-THETA)
    # At most one initial 3-multiple, plus fewer than k terminal omissions per shell.
    edge = F(1, 2**p)+F(2*PAY, 1000*2**p)+F(start, 16*2**start)+F(start+2, 12*2**start)
    feedback = 1-F(PAY, 1000)*(F(4, 3)+F(2, 9*2**p))
    assert feedback > 0
    return bulk, far, edge, feedback, (bulk+far+edge)/feedback


def main():
    if not __debug__:
        raise RuntimeError("Assertions required.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    assert all(2**b <= 3**l for b, l, w in WEIGHTS)
    assert PAY == 300 and END*2**20 <= 3*2**40
    values = deficits()
    assert all(direct(k) <= values[k] for k in range(1, 16))
    table = io.StringIO()
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(["k", "scaled_deficit_upper", "deficit_upper"])
    for k, v in values.items():
        scaled = v*6*UNIT*MASS
        assert scaled.denominator == 1
        writer.writerow([k, scaled.numerator, up(v)])
    if args.write:
        (ROOT/"grid.csv").write_bytes(table.getvalue().encode("ascii"))
    assert (ROOT/"grid.csv").read_text(encoding="ascii") == table.getvalue()
    for p in (40, 48):
        data = calculate(values, p)
        print("p =", p, "bulk, tail, edge, divisor, result",
              " ".join(up(x) for x in data))
    x = calculate(values, 48)[-1]
    print("Correction <=", up(x/3))
    assert x < F(44, 100)
    assert calculate(values, 40)[-1] < F(64, 100)
    assert F(231820, 10**6)+F(44, 300) < F(379, 1000) < ln_interval(F(121, 81))[0]
    assert F(44, 300) < ln_interval(3)[0]/7
    assert F(44, 300) < ln_interval(F(7, 6))[0]


if __name__ == "__main__":
    main()
