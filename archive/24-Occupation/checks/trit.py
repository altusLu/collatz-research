"""Check the shared height constant and its remainder. Optional C++ replay."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess
from cycles import ln_interval

HERE = Path(__file__).resolve().parent
Q = 10**24
J = 200


def ceil(x):
    return -(-x.numerator//x.denominator)


def log_bounds(t):
    a, b = ln_interval(t, 42)
    return int(a*Q), ceil(b*Q)


LO2, HI2 = log_bounds(2)
LO3, HI3 = log_bounds(3)


def decimal(x, n=12, upward=False):
    u = ceil(x*10**n) if upward else int(x*10**n)
    return f"{u//10**n}.{u%10**n:0{n}d}"


def read(path, header):
    with path.open(encoding="utf8", newline="") as fp:
        rows = csv.reader(fp)
        assert next(rows) == header.split()
        return [(r[0], *map(int, r[1:])) for r in rows]


def thresholds(k):
    return {3**a << (k-h): (a, h) for h in range(k+1)
            for a in range(h+1) if 3**a <= 2**h}


def trits(path):
    rows = read(path, "kind k index first second mass")
    k = rows[0][1]
    assert 0 <= k <= 47
    # Bound all C++ accumulators, including the sum across bands.
    p = sum(sum(comb(j, a) for a in range(j+1) if 3**a > 2**j) << (k-j)
            for j in range(1, k+1))
    size = 6**k
    assert (size+p*3**k//3)*24 < 2**128
    cuts = [0]+sorted(v for v in thresholds(k) if 3*v > 2**(k+1))
    assert len(cuts) <= 25 and len(rows) == len(cuts)+k
    t = len(cuts)-1
    means, lo, hi = [], 0, 0
    for i, (tag, n, r, left, right, value) in enumerate(rows[:t]):
        assert (tag, n, r, left, right) == ("band", k, i, cuts[i], cuts[i+1])
        assert size <= value <= (means[-1] if means else size+p*3**k//3)
        means.append(value)
        x = F(right, left) if left else F(3*right, 2**(k+1))
        low, high = log_bounds(x)
        lo += low*value
        hi += high*value
    total = 0
    for a, (tag, n, r, nodes, items, mass) in enumerate(rows[t:]):
        assert (tag, n, r) == ("depth", k, a)
        assert 1 <= nodes <= 3**a and nodes <= items <= comb(k, a)
        assert 0 <= mass
        if a == 0:
            assert mass == t*size
        total += mass
    assert total == sum(means)
    return k, means, F(lo, 2*size*Q), F(hi, 2*size*Q)


def gains(path):
    rows = read(path, "kind k index threshold count mass")
    k = rows[0][1]
    assert 1 <= k <= 37 and 6**k < 2**128
    cuts = thresholds(k)
    out = {}
    depth = []
    for tag, n, h, d, count, value in rows:
        assert n == k and 0 <= h <= k
        if tag == "gain":
            assert d in cuts and cuts[d][1] <= h and (h, d) not in out
            assert 1 <= count <= 2**h and 0 < value <= count*6**k//2**h
            out[h, d] = count, value
        else:
            assert tag == "depth" and d == 0 == value and 1 <= count <= comb(k, h)
            depth.append(h)
    assert depth == list(range(k+1))
    assert out[0, 2**k] == (1, 6**k)
    for h in range(1, k+1):
        cnt = sum(c for (i, _), (c, _) in out.items() if i == h)
        mass = sum(m for (i, _), (_, m) in out.items() if i == h)
        assert 1 <= cnt <= 2**(h-1) and 3*mass <= cnt*6**k//2**h
    return k, out


def forward(k):
    # Independent forward enumeration. C is the integer affine numerator.
    yield 0, 0, 0, 2**k, 2**k
    words = [(0, 0, 2**k)]
    for i in range(k):
        nxt = []
        for a, c, d in words:
            for bit in (0, 1):
                b = a+bit
                j = i+1
                cc = 3*c+2**i if bit else c
                dd = min(2**k, (3 if bit else 1)*d//2)
                nxt.append((b, cc, dd))
                v = cc*pow(2**j, -1, 3**b) % 3**b
                yield b, j, v, dd, 3**b << (k-j)
        words = nxt


def brute_trits(k):
    cuts = sorted(t for t in thresholds(k) if 3*t > 2**(k+1))
    words = list(forward(k))
    values = []
    for t in cuts:
        maxima = [0]*3**k
        for a, j, z, d, val in words:
            if d >= t:
                for r in range(z, 3**k, 3**a):
                    maxima[r] = max(maxima[r], val)
        values.append(sum(maxima))
    return values


def brute_gains(k):
    # Include even starts, tied cylinders, and arbitrary suffix thresholds.
    by_residue = defaultdict(list)
    out = {}
    for a, j, z, d, val in sorted(forward(k)):
        best = max((amount for c in range(a+1)
                    for h, cut, amount in by_residue[c, z % 3**c]
                    if (c < a or h < j) and cut >= d), default=0)
        if val > best:
            n, s = out.get((j, d), (0, 0))
            out[j, d] = n+1, s+(val-best)*3**(k-a)
        by_residue[a, z].append((j, d, val))
    return out


def ballots(limit):
    # Positive prefixes grouped by terminal count. Upward first crossings
    # are stored by (length, odd count, multiplicity, upper log slope).
    positive = [[1]]
    negative = [1]
    up = []
    for i in range(1, limit+1):
        row = [0]*(i+1)
        below = [0]*(i+1)
        for r in range(i+1):
            if 3**r > 2**i:
                row[r] = (positive[-1][r] if r < i else 0)+positive[-1][r-1]
                if negative[r-1]:
                    assert 2*3**r <= 3*2**i
                    up.append((i, r, negative[r-1], r*HI3-i*LO2))
            else:
                below[r] = negative[r]+(negative[r-1] if r else 0)
        positive.append(row)
        negative = below
        assert sum(positive[i-p][a-u]*n for p, u, n, _ in up
                   for a in range(u, i-p+u+1)) == sum(row)
    return positive, up


def prices(limit, tables):
    # V_{n-1}(d) * 2^(n-1) * Q rounded up. In the reversed segment
    # prepend a mandatory odd step, then split at the minimum after step 0.
    pos, up = ballots(limit)
    tails = []
    for row in pos:
        t = [0]*(len(row)+1)
        for i in reversed(range(len(row))):
            t[i] = t[i+1]+row[i]
        tails.append(t)
    result = {}
    for key, (a, h) in tables.items():
        vals = [0]*(limit+1)
        c = 0
        for m in range(limit):
            while 3**(a+c) < 2**(h+m):
                c += 1
            full = tails[m][c] if c <= m else 0
            part = pos[m][c-1] if 1 <= c <= m+1 else 0
            if full == 0 and part == 0:
                continue
            base = (a+c-1)*HI3-(h+m)*LO2
            for i, r, count, height in up:
                if i+m > limit:
                    break
                vals[i+m] += count*(full*height+part*min(height, max(0, base+height)))
        result[key] = vals
    return result


def check_prices(vals, tables):
    for key, (a, h) in tables.items():
        for n in range(1, 9):
            # All reversed suffix words. Compare the clipped logarithm
            # from the actual minimizing index with its DP counterpart.
            s = 0
            for word in range(1 << (n-1)):
                u = v = 1
                best = HI3-LO2
                for i in range(n-1):
                    u += word >> i & 1
                    v += 1
                    best = min(best, u*HI3-v*LO2)
                s += max(0, min(best, (u+a)*HI3-(v+h)*LO2))
            assert s == vals[key][n], (n, key, s, vals[key][n])


def tail(k, h, out, report):
    assert 1 <= h <= k < J
    bands = thresholds(h)
    used = {t: bands[t] for i, t in out if i}
    vals = prices(J, used)
    check_prices(vals, used)
    # Each word length admits its own best fixed split, no adaptive choice.
    layout = defaultdict(list)
    for (i, d), (_, value) in out.items():
        if i:
            layout[i].append((value, vals[d]))
    total = 0
    splits = Counter()
    for j in range(k+1, J+1):
        amount, first = min((sum(v*w[j-i+1] for v, w in row) << i, i)
                            for i, row in layout.items())
        total += amount << (J-j)
        splits[first] += 1
    finite = F(total, (2*Q*6**h) << J)
    # Sum the remaining geometric tail after splitting at h.
    u = F(sum(v for v, _ in layout[h]), 6**h)
    r = F(966, 1000)
    assert (8*r*r-4)**2 > 12 and r*r > F(1, 2)
    n = J+2-h
    leftover = u*r**n/(n*(1-r))
    if (k, h, J) == (47, 37, 200):
        assert splits == {37: 153}
        assert finite <= F("0.000098490671595") and leftover <= F("0.000000584684299")
    if report:
        print("First splits", dict(splits))
        print("From k+1 to", J, "<=", decimal(finite, 15, True),
              "remaining <=", decimal(leftover, 15, True))
    return finite+leftover


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", nargs=2, type=Path, metavar=("TRIT", "GAIN"))
    parser.add_argument("--data", type=Path, default=HERE)
    parser.add_argument("--k", type=int, default=47)
    parser.add_argument("--h", type=int, default=37)
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    assert __debug__
    def get(i, k):
        name = ("trit", "trit_gain")[i]+str(k)+".csv"
        path = args.data/name
        if args.replay:
            capture = path.with_name("."+uuid4().hex+"-"+name)
            try:
                subprocess.run([str(args.replay[i].resolve()), str(k), str(capture)], check=True)
                assert path.read_text().splitlines() == capture.read_text().splitlines()
            finally:
                capture.unlink(missing_ok=True)
        return path
    for n in (10, args.k):
        k, values, lo, hi = trits(get(0, n))
        assert k == n
        if n == 10:
            assert values == brute_trits(n)
        if args.report:
            print("C", k, decimal(lo, 16), decimal(hi, 16, True))
    for n in (16, args.h):
        h, out = gains(get(1, n))
        assert h == n
        if n == 16:
            assert out == brute_gains(n)
    remainder = tail(k, h, out, args.report)
    if (k, h) == (47, 37):
        assert F("0.2826112149181236") <= lo <= hi <= F("0.2826112149181237")
        assert hi+remainder <= F("0.282710290275")
    print("C in", decimal(lo, 12), decimal(hi+remainder, 12, True))
    print("Ternary slope averages and tail bound verified.")


if __name__ == "__main__":
    main()
