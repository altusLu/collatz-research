"""Replace the sum of separate reciprocal maxima by a bound along actual tails."""
from argparse import ArgumentParser
from csv import DictReader, reader
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import subprocess

from finite import step
from span_check import radii

HERE = Path(__file__).resolve().parent
MAX, MIN, UNIT = 966, 200, 2**56
TOP = 38


def read(path):
    with path.open(encoding="ascii", newline="") as stream:
        it = reader(stream)
        assert next(it) == ["kind", "index", "h", "count_or_baseline", "peak", "witness"]
        return [(s, *map(int, row)) for s, *row in it]


@cache
def selection():
    table = [[0]*(MAX+1) for _ in range(TOP+1)]
    with (HERE/"histogram.csv").open(encoding="ascii", newline="") as stream:
        for row in DictReader(stream):
            l, s, v = (int(row[k]) for k in ("shell", "h", "count"))
            if l <= TOP:
                table[l][s] = v
    cut = [0]
    s = MIN+1
    for l in range(1, TOP+1):
        assert sum(table[l]) == 2**(l-1)
        while sum(table[l][s:]) > 10**6:
            s += 1
        cut.append(s)
    cpp = (HERE/"suffix.cpp").read_text(encoding="utf8")
    raw = re.search(r"cut\[TOP\+1\]=\{([^}]+)\}", cpp)[1]
    assert cut == list(map(int, raw.split(",")))
    assert "j>MIN" in cpp and "UNIT-1)/U(y)+1" in cpp
    assert "s>=cut[l]" in cpp and "trace(offset+members[i].r,s)" in cpp
    assert 3**24*2**(TOP-24) < 2**64 and 2**55*3**12 < 2**76
    assert radii()[MIN+1] >= 4096
    assert MAX*(UNIT//4096+1) < 2**64
    return cut, table


def trace(x):
    path = []
    while x != 1:
        path.append(x)
        x = step(x)
        assert len(path) <= MAX
    return path


def constants(bits):
    cuts, counts = selection()
    costs = [0]*(MAX+1)
    for t in range(MAX-1, MIN-1, -1):
        b = max(j for j in range(1, bits+1) if cuts[j] <= t+1)
        costs[t] = costs[t+1]+UNIT//2**b
    selected = {(l, s): counts[l][s] for l in range(1, bits+1)
                for s in range(cuts[l], MAX+1) if counts[l][s]}
    return costs, selected


def verify(path, bits, report=False):
    costs, selected = constants(bits)
    rows = read(path)
    header, tails = rows[:-767], rows[-767:]
    assert header == [("selected", l, s, v, 0, 0) for (l, s), v in selected.items()]
    total = sum(selected.values())
    if bits == TOP:
        assert total == 13371308
    scores = [0]*(MAX+1)
    for j, (kind, k, s, start, w, x) in enumerate(tails, MIN):
        assert (kind, k, start) == ("tail", j, costs[j])
        assert w >= start
        if x:
            assert 1 <= x < 2**bits and (x.bit_length(), s) in selected and s > j
            route = trace(x)
            assert len(route) == s
            expected = costs[s]+sum((UNIT+z-1)//z for z in route[:s-j] if z%2)
            assert expected == w > start
        else:
            assert not s and w == start
        scores[j] = w
    assert scores[-1] == 0
    assert all(a >= b for a, b in zip(scores[MIN:], scores[MIN+1:]))
    if bits == 18:
        winners = [(v, 0, 0) for v in costs]
        # No grouping, jumps or pruning in the small replay.
        for x in range(1, 2**bits):
            route = trace(x)
            s = len(route)
            w = costs[s]
            for k, z in enumerate(route[:max(0, s-MIN)]):
                j = s-k-1
                w += ((UNIT-1)//z+1) if z%2 else 0
                winners[j] = max(winners[j], (w, -x, s))
        assert [(w, -x, s) for _, _, s, a, w, x in tails] == winners[MIN:]
    if report:
        print(bits, total, "selected inputs")
        for j in (200, 250, 300, 350, 400, 450, 500, 550, 600, 650):
            print(j, *tails[j-MIN][2:])
    return scores


@cache
def full_scores():
    return verify(HERE/"suffix38.csv", TOP)


@cache
def improved(bits, h):
    assert bits in (48, 53) and MIN <= h < MAX
    safe = radii()
    scores = full_scores()
    top = 2331+96*(bits-48)
    high = sum(F(j-h-1, safe[j]) for j in range(MAX+1, top+1))
    base = F(0)
    best = F(0)
    for j in range(MAX-1, h, -1):
        base += F(1, safe[j+1])
        best += min(base, F(scores[j], UNIT))
    return best+high


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    p.add_argument("--threads", type=int, default=6)
    p.add_argument("--report", action="store_true")
    p.add_argument("--file", type=Path, default=HERE/"suffix38.csv")
    args = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    for bits, path in ((18, HERE/"suffix18.csv"), (TOP, args.file)):
        verify(path, bits, args.report)
        if args.replay:
            tmp = HERE.parents[1]/"tmp"
            tmp.mkdir(exist_ok=True)
            with TemporaryDirectory(prefix="suffix-", dir=tmp) as d:
                dest = Path(d)/"output.csv"
                subprocess.run([str(args.replay.resolve()), str(bits), str(args.threads), str(dest)], check=True)
                assert dest.read_bytes().splitlines() == path.read_bytes().splitlines()
    print("Trajectory corrections, coverage counts and maximizing witnesses verified.")


if __name__ == "__main__":
    main()
