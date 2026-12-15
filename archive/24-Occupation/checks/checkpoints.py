"""Integer checks and outward bounds for harmonic energy at steps 70 to 106.

Use --report for per-row enclosures and digit counts. Optional --replay
reruns a small direct comparison followed by the original 43-bit computation.
Only Python's standard library and the adjacent finite.py are used.
"""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F

from pathlib import Path
import subprocess
from uuid import uuid4

from finite import decimal, multiplicity, result, sqrt_up, step, tail2, word_bounds

HERE = Path(__file__).resolve().parent
L, D, K, J, BITS, Q0 = 43, 22, 21, 12, 58, 4096
X, P, Z, S = 2**L, 2**D, 2**K, 2**BITS
CUTS = (70, 82, 94, 106)
FIRST, END = CUTS[0], CUTS[-1]
SCALE = 2**24
DEPTH = 8


def carry_bound(n=L, k=DEPTH, upper=True, scale=SCALE, beta=F(1)):
    """Min/max envelopes on h mod 3^k. Coupled lifts for the two divisions."""
    m, u = 3**k, 3**(k-1)
    num, den = beta.numerator, beta.denominator
    opt, rem = (max, 8*den-1) if upper else (min, 0)
    powers = [pow(3, d, m) for d in range(n+1)]
    twice = [2*h % m for h in range(m)]
    swap = [(1-2*h) % m for h in range(m)]
    lower = [2*h//3 % u for h in range(m)]
    v = [[scale]*m for _ in range(n+1)]
    out = [F(1)]
    for t in range(1, n+1):
        w = []
        for d in range(n-t+1):
            row, high = v[d], v[d+1]
            z = powers[d]
            r = [3*den*row[a] + num*high[(a+z) % m] + rem for a in twice]
            if d == 0:
                for h, a in enumerate(swap):
                    r[h] += num*high[a]
                for h in range(0, m, 3):
                    a = lower[h]
                    r[h] += 3*num*opt(row[a], row[a+u], row[a+2*u])
            else:
                down, c = v[d-1], powers[d-1]
                both = [9*den*down[i]+3*num*row[(i+c) % m] for i in range(m)]
                for h in range(2, m, 3):
                    a = lower[h]  # floor(2h/3) = (2h-1)/3
                    r[h] += opt(both[a], both[a+u], both[a+2*u])
            w.append([a//(8*den) for a in r])
        v = w
        out.append(F(v[0][0]*8**t, scale*3**t))
    return out


def pair_check(report=False, write=False):
    lo, hi = carry_bound(upper=False), carry_bound()
    known, _ = word_bounds()
    for b, bound in known.items():
        exact = bound*4**b/tail2(2**(28-b))
        assert lo[b] <= exact <= hi[b], b
        hi[b] = lo[b] = exact
    rows = []
    for b in range(L+1):
        assert F(4, 3)**b <= lo[b] <= hi[b] <= 4**b
        rows.append(dict(bits=b, F_lower=decimal(lo[b]), F_upper=decimal(hi[b], True),
                         ratio_lower=decimal(lo[b]/2**b), ratio_upper=decimal(hi[b]/2**b, True)))
        if report and b in (28, 32, 36, 40, 41, 42, 43):
            print("carry", b, rows[-1]["ratio_lower"], rows[-1]["ratio_upper"])
    result("carry.csv", rows, write)
    return hi


def interval(h, n=32):
    """Rigorous bounds for log(h) from an odd series, for 1 <= h <= 4."""
    assert 1 <= h <= 4
    x = F(h-1, h+1)
    lo = 2*sum(x**(2*j+1)/(2*j+1) for j in range(n))
    return lo, lo+2*x**(2*n+1)/((2*n+1)*(1-x*x))


def log2_bounds():
    return interval(2, 48)


def settings():
    src = (HERE/"checkpoints.cpp").read_text(encoding="utf8")
    assert "D=22,K=21,J=12,FIRST=D+4*J,COUNT=4" in src
    assert "S=U(1)<<58,COARSE=4096" in src
    assert (X+1)*3**END < 2**(END+108)
    assert ((2**55 >> J)+1)*3**J < 2**64
    assert Z*3**(END-FIRST) < 2**(50+END-FIRST)
    assert (31*S)**2 < 2**128
    assert 1+L*log2_bounds()[1] < 31
    assert X < 2**FIRST and L-D > 12
    return True


def table(path, bits=L):
    with path.open(encoding="ascii", newline="") as f:
        reader = csv.reader(f)
        assert next(reader) == "kind,bits,index,a,b,c,d,e,f,g,h".split(",")
        ans = []
        for r in reader:
            assert len(r) == 11 and int(r[1]) == bits
            ans.append((r[0], *map(int, r[2:])))
    assert [(r[0], r[1]) for r in ans] == (
        [("bin", i) for i in range(bits)] +
        [("cut", i) for i in CUTS] +
        [("row", i) for i in range(FIRST, END+1)])
    assert all(min(r[2:]) >= 0 for r in ans)
    return ans


def direct(bits):
    levels = [Counter() for _ in CUTS]
    rows = []
    # No batching by parity, no jump table or folded-cell push here.
    for l in range(bits):
        hits = [0]*4
        masses = [0]*4
        for x in range(1 << l, 2 << l):
            w = S//x
            y = x
            for _ in range(FIRST):
                y = step(y)
            hits[y % 4] += 1
            masses[y % 4] += w
            for h in range(len(CUTS)):
                if y < Z or h == len(CUTS)-1:
                    levels[h][y % Z] += w
                    break
                for _ in range(J):
                    y = step(y)
        rows.append(("bin", l, *hits, *masses))
    last = 1 << bits
    for _ in range(FIRST):
        last = step(last)
    assert last in (1, 2)
    levels[0][last] += S >> bits
    for n, v in zip(CUTS, levels):
        rows.append(("cut", n, len(v), sum(v.values()), sum(a*a for a in v.values()),
                     v[0], v[1], v[2], 0, 0))
    v = Counter()
    for n in range(FIRST, END+1):
        if n in CUTS[:-1]:
            v.update({x:a for x, a in levels[CUTS.index(n)].items() if x >= 3})
        cut = max(k for k in CUTS[:-1] if k <= n)
        threshold = Z >> (n-cut)
        rows.append(("row", n, len(v), sum(v.values()), sum(a*a for a in v.values()),
                     threshold, sum(a*a for x, a in v.items() if x >= threshold),
                     max(v, default=0), 0, 0))
        p = Counter()
        for x, a in v.items():
            if step(x) >= 3:
                p[step(x)] += a
        v = p
    return rows


def omission(bits):
    eps = F(2**bits, S)
    if bits > D+12:
        eps += F(P+1, 2*P)*(F(1, Q0)-F(1, 2**(bits-D)))
    return eps


def raw_check(data, bits=L):
    ref = direct(15)
    assert data[:min(bits, 15)] == ref[:min(bits, 15)]
    total = S >> bits
    lo, hi = log2_bounds()
    for name, i, *r in data[:bits]:
        masses, hits = r[4:], r[:4]
        assert name == "bin" and sum(hits) == 2**i
        assert all(a*(S >> (i+1)) <= b <= a*(S >> i) for a, b in zip(hits, masses))
        assert lo-omission(bits) <= F(sum(masses), S) <= hi+F(1, 2**i)
        total += sum(masses)
    assert total < 31*S
    cuts = {}
    for name, n, m, h, v, zero, one, two, g, q in data[bits:bits+4]:
        assert name == "cut" and m <= Z and g == q == 0
        assert zero+one+two <= h and zero**2+one**2+two**2 <= v
        assert v <= h*h <= m*v and (m == 0) == (h == 0)
        assert not zero or n == END
        assert n in (FIRST, END) or one == two == 0
        cuts[n] = (h, v)
        if n == FIRST:
            initial = (m-2, h-one-two, v-one*one-two*two)
    assert sum(h for h, v in cuts.values()) == total
    previous = 0
    for name, n, cells, mass, sq, threshold, tail, off, g, h in data[bits+4:]:
        t = max(k for k in CUTS[:-1] if k <= n)
        assert threshold == Z >> (n-t) and g == h == 0
        assert tail <= sq <= mass**2 <= cells*sq and off < 2**50
        assert cells <= max(0, off-2) and (cells == 0) == (mass == 0)
        if n == FIRST:
            assert (cells, mass, sq) == initial and tail == 0
        else:
            assert mass <= previous+(cuts[n][0] if n in CUTS[:-1] else 0)
        previous = mass
    return cuts


def enclosures(data, hi, bits=L, report=False, write=False):
    cuts = raw_check(data, bits)
    m = multiplicity(END)
    eps = omission(bits)
    tail2_prefix = [hi[b]/4**b*tail2(2**(bits-b)) for b in range(bits+1)]
    with (HERE/"finite.csv").open(encoding="ascii", newline="") as fp:
        old = {int(r["n"]):r for r in csv.DictReader(fp)}
    rows = []
    for name, n, cells, mass, sq, threshold, tail, off, g, h in data[bits+4:]:
        t = max(k for k in CUTS[:-1] if k <= n)
        low = F(sq, S*S)
        part = F(tail, S*S)
        # Each later bucket bounds the norm of this exact group at step n.
        r = sum(sqrt_up(F(v, S*S)) for j, (_, v) in cuts.items() if j > t)
        h2 = low + 2*r*sqrt_up(part) + r*r
        high_x = (sqrt_up(h2)+eps)**2
        rest, b = min((tail2_prefix[j]*m[n-j], j) for j in range(bits+1))
        high = (sqrt_up(h2)+eps+sqrt_up(rest))**2
        assert 0 <= low <= high_x <= high
        if n in old:
            assert low <= F(old[n]["E_upper"]) and F(old[n]["E_lower"]) <= high
        rows.append(dict(n=n, bits=bits, best_prefix=b, error_floor=decimal(eps, True),
                         later_norm=decimal(r, True), outer_norm=decimal(sqrt_up(rest), True),
                         E_lower=decimal(low), E_prefix_upper=decimal(high_x, True),
                         E_upper=decimal(high, True), ratio_lower=decimal(low/n),
                         ratio_upper=decimal(high/n, True)))
        if report:
            print(n, b, decimal(low), decimal(high_x, True), decimal(high, True), decimal(high/n, True))
    if bits == L:
        result("extended.csv", rows, write)
    return rows


def replay(exe, threads):
    folder = HERE.parents[1]/"tmp"
    folder.mkdir(exist_ok=True)
    path = folder/("checkpoints-"+uuid4().hex+".csv")
    try:
        for b in (6, 15, L):
            subprocess.run([str(exe.resolve()), str(b), str(threads), str(path)], check=True)
            rows = table(path, b)
            if b < L:
                assert rows == direct(b)
            else:
                assert rows == table(HERE/"checkpoints.csv")
    finally:
        path.unlink(missing_ok=True)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--replay", type=Path)
    args.add_argument("--threads", type=int, default=6)
    args.add_argument("--report", action="store_true")
    args.add_argument("--write", action="store_true", help="rebuild carry.csv and extended.csv")
    args.add_argument("--pilot", type=Path, help="check an optional smaller raw table")
    args.add_argument("--pairs-only", action="store_true")
    a = args.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    assert settings()
    hi = pair_check(a.report, a.write)
    if a.pairs_only:
        return
    if a.pilot:
        with a.pilot.open(encoding="ascii", newline="") as f:
            b = int(next(csv.DictReader(f))["bits"])
        assert 6 <= b < L
        rows = table(a.pilot, b)
        if b <= 16:
            assert rows == direct(b)
        enclosures(rows, hi, b, a.report, False)
        return
    if a.replay:
        assert 1 <= a.threads <= 16
        replay(a.replay, a.threads)
    enclosures(table(HERE/"checkpoints.csv"), hi, L, a.report, a.write)
    print(f"Energy steps {FIRST} to {END} checked. Grouped integer sources through 2^{L}.")


if __name__ == "__main__":
    main()
