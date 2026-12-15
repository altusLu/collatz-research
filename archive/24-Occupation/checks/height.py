"""Check all capped component summaries, with an independent small reference."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess

HERE = Path(__file__).resolve().parent
P = 2**59
BASE = {1: (1,), -1: (1, 5, 17), 5: (1, 3, 23, 123, 171), 7237: (1, 3)}
LABELS = {1: ((1, 2),), -1: ((1, 1), (5, 3), (17, 11)),
          5: ((1, 3), (19, 5), (23, 5), (187, 27), (347, 27)),
          7237: ((125, 868), (119, 804))}
COLS = "b k units components second exits cycles seen strict first omega short loop"


def step(b, x):
    return (3*x+b)//2 if x % 2 else x//2


def orbit(b, x):
    position = {}
    while x not in position:
        position[x] = len(position)
        x = step(b, x)
    ring = list(position)[position[x]:]
    return (min(ring), len(ring)), max(position)


def reference(b, k):
    # Follow each source forward to the first exit or any already visited node.
    cap = 1 << k
    known = {}
    minima, short = {}, {}
    seen = 0
    for x in range(1, cap+1):
        if gcd(x, b) != 1:
            continue
        chain, y = {}, x
        while y <= cap and y not in chain and y not in known:
            chain[y] = len(chain)
            y = step(b, y)
        if y > cap:
            label, offset = next(reversed(chain)), -1
        elif y in chain:
            label, offset = -y, 0
        else:
            label, offset = known[y]
        for u in reversed(chain):
            offset += 1
            known[u] = label, offset
        key, dist = known[x]
        minima.setdefault(key, x)
        if key > 0 and dist <= k:
            short.setdefault(key, x)
            seen += 1
    tail = [minima[y] for y in short if minima[y] < short[y]]
    return (b, k, len(known), len(minima),
            min((v for v in minima.values() if v > 1), default=cap+1), len(short),
            len(minima)-len(short), seen, len(tail), min(tail, default=cap+1),
            sum(P//v for v in minima.values()), sum(P//v for v in short.values()),
            sum(P//v for key, v in minima.items() if key < 0))


def count_to(x, b, odd=False):
    d = abs(b)*(1+odd)
    period = sum(gcd(i, d) == 1 for i in range(1, d+1))
    return x//d*period+sum(gcd(i, d) == 1 for i in range(1, x%d+1))


def decimal(x, digits=10, up=False):
    t = 10**digits
    q = -((-x*t)//P) if up else x*t//P
    return f"{q//t}.{q%t:0{digits}d}"


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--replay", type=Path)
    arg.add_argument("--file", type=Path, default=HERE/"height.csv")
    arg.add_argument("--report", action="store_true")
    args = arg.parse_args()
    assert __debug__
    if args.replay:
        dst = args.file.with_name("."+uuid4().hex+"-height.csv")
        try:
            subprocess.run([str(args.replay.resolve()), "27", str(dst)], check=True)
            assert dst.read_text().splitlines() == args.file.read_text().splitlines()
        finally:
            dst.unlink(missing_ok=True)
    with args.file.open(encoding="utf8", newline="") as fp:
        rows = csv.reader(fp)
        assert next(rows) == COLS.split()
        rows = [tuple(map(int, r)) for r in rows]
    assert [r[:2] for r in rows] == [(b, k) for b in BASE for k in range(28)]
    assert 29*P < 2**64 and 3*2**28+7237 < 2**31
    for b, origins in BASE.items():
        first = {}
        for x in range(1, max(origins)+1):
            if gcd(b, x) == 1:
                key, _ = orbit(b, x)
                first.setdefault(key, x)
        assert tuple(first.values()) == origins and tuple(first) == LABELS[b]
        if args.report:
            print(b, "components", list(first.items()), "sum", sum(F(1, x) for x in origins))
    assert orbit(7237, 23) == ((125, 868), 45690128)
    assert orbit(7237, 19051) == ((119, 804), 184871402)
    assert orbit(1, 60975) == ((1, 2), 296639576)
    for row in rows:
        b, k, units, components, m, exits, cycles, seen, strict, first, omega, short, loop = row
        B = 1 << k
        assert units == count_to(B, b)
        assert exits == count_to(B, b, True)-count_to(max(0, (2*B-b)//3), b, True)
        assert components == exits+cycles and exits <= seen <= units
        assert 1 < m <= B+1 and 1 <= first <= B+1
        assert 0 <= strict <= exits and (strict == 0) == (first == B+1)
        assert 0 <= loop+short <= omega < 2**64
        assert (loop+short < omega) == (strict > 0)
        if k <= 15:
            assert row == reference(b, k)
        if k >= 22:
            assert cycles == len(BASE[b])
            assert loop == sum(P//x for x in BASE[b])
        if args.report and k in (25, 26, 27):
            print(b, k, "second", m, "strict", strict, "first", first,
                  "omega", decimal(omega), decimal(omega+components, up=True),
                  "short", decimal(short), decimal(short+exits, up=True),
                  "net exits", decimal(omega-loop-short-strict),
                  decimal(omega-loop-short+strict, up=True))
    assert [(r[4], r[8], r[9]) for r in rows if r[1] == 27] == [
        (60975, 1949, 60975), (5, 1938, 28161), (3, 1565, 23291), (3, 1975, 19051)]
    assert [r[9] for r in rows if r[0] == 7237 and r[1] in (25, 26)] == [23, 19051]
    print("Height summaries at four offsets verified.")


if __name__ == "__main__":
    main()
