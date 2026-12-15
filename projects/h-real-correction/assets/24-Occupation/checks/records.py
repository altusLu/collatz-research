"""Audit ternary records of the unrestricted inverse maximum and weight tails."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess
from trit import forward, decimal

HERE = Path(__file__).resolve().parent
P = 2**44
END = 480
RHO = F(966, 1000)


def upward(a, b):
    return (a+b-1)//b


def arithmetic():
    assert 7237*3**43*1024 < (1 << (48+43))
    assert 2*7237*1100*2**21 < 2**48
    assert (8*RHO**2-4)**2 > 12 and RHO*RHO > F(1, 2)
    for a in range(1, 1101):
        v = 3**a
        j = v.bit_length()-1
        assert (a*1701840526) >> 30 == j
        for h in (j, j+1):
            q = 128 if max(a, h) <= 43 else 2**20
            assert q*max(v, 2**h) > (q+1)*min(v, 2**h)


def file_check(exe, args, path, extra=()):
    dst = path.with_name("."+uuid4().hex+"-"+path.name)
    try:
        subprocess.run([str(exe.resolve()), *map(str, args), str(dst), *extra], check=True)
        assert dst.read_text().splitlines() == path.read_text().splitlines()
    finally:
        dst.unlink(missing_ok=True)


def frequency(k, root=HERE, replay=None):
    path = root/f"records{k}.csv"
    if replay:
        file_check(replay, (k,), path)
    out = {}
    with path.open(encoding="utf8", newline="") as fp:
        rows = csv.reader(fp)
        assert next(rows) == "k prev_a prev_h a h count".split()
        for row in rows:
            n, b, l, a, h, v = map(int, row)
            assert n == k and 0 <= b <= l <= k and b < a <= h <= k
            assert (3**a << l) > (3**b << h) and v > 0
            assert (b, l, a, h) not in out
            out[b, l, a, h] = v
    return out


def direct(k):
    # Direct affine numerators, no real threshold and no branch pruning.
    raw = {}
    for a, h, z, d, val in forward(k):
        if val > 2**k:
            raw[a, z] = min(h, raw.get((a, z), k+1))
    win, out = {}, Counter()
    for (a, z), h in sorted(raw.items()):
        b, l = next((win[i, z % 3**i] for i in range(a-1, 0, -1)
                     if (i, z % 3**i) in win), (0, 0))
        if (3**a << l) > (3**b << h):
            out[b, l, a, h] += 1
            win[a, z] = (a, h)
    return out


def credits(k, changes):
    base, loss = Counter({(0, 0): 1}), Counter()
    for (b, l, a, h), v in changes.items():
        base[h, a] += v
        loss[l, b, a-b] += v
    out = {}
    for (h, a), v in base.items():
        assert v <= comb(h, a) and (3**a >= 2**h)
        for d in range(k-a+1):
            if d:
                v = 3*v-loss[h, a, d]
            assert v >= 0
            out[h, a, d] = v
    for b, l, _, _ in changes:
        assert (l, b) in base
    for a in range(k+1):
        assert sum(v for (h, b, d), v in out.items() if b+d == a) == 3**a
    return out


def initial(k, data, depth=0):
    # Dyadic prefix counts times surviving lifts, for each number of odds.
    h = k-(3**depth).bit_length()+1
    assert h > 0
    rows = {}
    for n in range(1, END+1):
        if n <= h:
            rows[n] = [data.get((n, a, depth), 0) for a in range(n+1)]
        else:
            prev = rows[n-1]
            rows[n] = [0]+[(prev[a-1]+(prev[a] if a < n else 0))
                           * (3**a > 2**n) for a in range(1, n+1)]
    return rows


@lru_cache(maxsize=None)
def residue_price(p, s, b=1):
    # Maximum over the nine translations of the allowed starting residues.
    L = 1 << s
    u = [0]*9
    for i in range(L):
        u[i % 9] += upward(P, L+i)
    w = {i*b*pow(2, -p, 9) % 9 for i in (0, 1, 3, 6, 7)}
    return max(sum(u[(r+t) % 9] for r in w) for t in range(9))


def ordinary(k, data, b=1):
    # Return dyadic upper numerators for denominator P * 2^m.
    bounds = {m: P << m for m in range(48, END+1)}
    for depth in (0, 1, 2, 4):
        rows = initial(k, data, depth)
        for s in range(13):
            L = 1 << s
            cost = sum(upward(P, L+i) for i in range(0, L, 3**depth))
            for m in bounds:
                p = m-s
                t = sum(rows[p])
                value = cost
                if depth == 0:
                    value = min(cost, residue_price(p % 6, s, b))
                bounds[m] = min(bounds[m], (value*t) << s)
    return bounds


def finish(bounds, bits):
    t = sum(v << (END-m) for m, v in bounds.items() if m >= bits)
    assert len(bounds) == END-47 and max(bounds) == END
    return F(t, P << END)+2*RHO**(END+1)/(1-RHO)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--data", type=Path, default=HERE)
    parser.add_argument("--k", type=int, default=43)
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    assert __debug__ and 16 <= args.k <= 43
    arithmetic()
    assert direct(16) == frequency(16, args.data, args.replay)
    c = credits(args.k, frequency(args.k, args.data, args.replay))
    assert [c[0, 0, j] for j in range(5)] == [1, 2, 5, 15, 44]
    if args.report:
        for (h, d) in ((args.k, 0), (args.k-3, 2), (args.k-6, 4)):
            print(h, d, sum(c.get((h, a, d), 0) for a in range(h+1)))
    for b in (1, -1, 5, 7237):
        bounds = ordinary(args.k, c, b)
        if args.report:
            print("b", b, "limits for bits 48 and 53",
                  *[decimal(finish(bounds, bits), 14, True) for bits in (48, 53)])
    print("Inverse records and reciprocal tails verified.")


if __name__ == "__main__":
    main()
