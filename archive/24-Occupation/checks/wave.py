"""Direct checks of lower harmonic wave tables for (221). No floating point."""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

from checkpoints import log2_bounds
from finite import decimal, sqrt_up, step

HERE = Path(__file__).resolve().parent
D, SM, LOW, BITS, K, J = 30, 18, 36, 59, 21, 12
S, Z, P = 1 << BITS, 1 << K, 1 << D
CUTS = (72, 84, 96, 108, 120, 132)
END = 126
HEADER = "kind,bits,n,h,cells,mass,sq,zero,one,two".split(",")


def omission(bits):
    # Exclude 0 and 1. The exact dyadic right endpoint is in {1,2} after 72 steps.
    if bits <= LOW:
        return F(2**bits, S)
    q = 2**(LOW-D)
    t = 2**(bits-D)
    # Tail of 1/(q+s) after constant + linear terms, s=c/P.
    quad = F((P+1)*(2*P+1), 6*P*P)
    residual = quad*F(1, 2)* (F(1, (q-1)**2) - F(1, (t-1)**2))
    # Slope coordinate discarded once for each group.
    coeff = F(1, 2**14) * (F(1, q) - F(1, t))
    # At most one unit lost per group, and the two fixed-point coefficients
    # are rounded down by <2^-10 each per original source in units of 1/S.
    total_rounding = F(2**bits, S) + 2*F(2**bits-2**LOW, 2**10*S)
    return residual+coeff+total_rounding


def check_code():
    text = (HERE/"wave.cpp").read_text(encoding="utf8")
    assert "D=30,SM=18,K=21,J=12,FIRST=72,COUNT=6,END=126,LOW=36" in text
    assert "n*v.base+((l*v.slope)>>14)" in text
    assert "n<=(U(1)<<22)" in text
    assert 3**30*2**16 < 2**64
    assert 3**18*2**18 < 2**64
    assert 2**46*3**132 < 2**(128+132)
    assert 2**60*3**6 < 2**(64+6) and 2**56*3**12 < 2**(64+12)
    assert Z*3**(END-72) < 2**(54+END-72)
    assert 46*log2_bounds()[1] < 32
    factor = S*1024//P
    assert factor == 2**39 and factor//65**2 < 2**27
    assert (2**22*(factor//65+(factor//65**2))) < 2**64
    assert ((2**22 << 14)*(factor//65**2)) < 2**64


def test_groups(depth=14):
    buckets = {(0, 0): (1, 0)}
    # Group directly, lift each low part with either next bit. No stream merge.
    for j in range(depth):
        v = {}
        for (a, y), (num, total) in buckets.items():
            assert 0 <= y < 3**a
            for b in range(2):
                u = y+b*3**a
                key = a+(u % 2), step(u)
                cnt, s = v.get(key, (0, 0))
                v[key] = cnt+num, s+total+b*num*2**j
        buckets = v
    actual = defaultdict(list)
    for r in range(2**depth):
        y, a = r, 0
        for _ in range(depth):
            a += y % 2
            y = step(y)
        actual[a, y].append(r)
    assert buckets == {key:(len(v), sum(v)) for key, v in actual.items()}
    # Dilate test residues to the production grid to audit the two floors.
    for q in (64, 101, 8191, 65535):
        f = (S//P)<<10
        for group in actual.values():
            xs = [(q<<D)+(c << (D-depth)) for c in group]
            u = [P-x % P for x in xs]
            m = len(xs)
            slope = sum(u) >> (D-14)
            val = (m*(f//(q+1)) + ((slope*(f//(q+1)**2)) >> 14)) >> 10
            scale = P*P*(q+1)**2
            ideal = S*(m*P*(q+1)+sum(u))
            assert val*scale <= ideal
            assert ideal < (val+1+F(2*m, 1024))*scale+S*(P >> 14)
            assert all((P*(q+1)+v)*x <= scale for x, v in zip(xs, u))


def read_table(path):
    with path.open(encoding="ascii", newline="") as f:
        raw = csv.reader(f)
        assert next(raw) == HEADER
        rows = [(t, *map(int, rest)) for t, *rest in raw]
    assert all(len(r) == 10 and min(r[1:]) >= 0 for r in rows)
    return rows


def direct(bits):
    """Check against an unsorted, uncompressed enumeration at small sizes."""
    tables = [Counter() for _ in CUTS]
    for x in range(2, 2**bits):
        y = x
        for _ in range(72):
            y = step(y)
        for i in range(len(tables)):
            if y < Z or i == len(tables)-1:
                tables[i][y % Z] += S//x
                break
            for _ in range(J):
                y = step(y)
    rows = []
    for n, v in zip(CUTS, tables):
        rows.append(("cut", bits, n, 0, len(v), sum(v.values()), sum(a*a for a in v.values()),
                     v[0], v[1], v[2]))
    v = Counter()
    for n in range(72, END+1):
        if n in CUTS:
            v.update({x:w for x, w in tables[CUTS.index(n)].items() if x >= 3})
        bins = defaultdict(list)
        dest = Counter()
        for y, w in v.items():
            bins[y.bit_length()-1].append(w)
            if step(y) >= 3:
                dest[step(y)] += w
        for h, wts in sorted(bins.items()):
            rows.append(("row", bits, n, h, len(wts), sum(wts), sum(x*x for x in wts),
                         max(wts), 0, 0))
        v = dest
    return rows

def mass_check(total, bits):
    t = min(4096, 2**bits)
    exact = sum(F(1, i) for i in range(2, t))
    lo, hi = log2_bounds()
    diff = bits-(t.bit_length()-1)
    # Sum over t,...,2^bits-1 lies between the integral and that plus 1/t.
    assert exact+diff*lo-omission(bits) <= F(total, S) <= exact+diff*hi+F(1, t)


def verify(rows):
    kind, bits, a, b, count, records, c, d, e, f = rows[0]
    assert kind == "input" and 6 <= bits <= 46 and a+b+c+d+e+f == 0
    assert all(r[1] == bits for r in rows)
    assert count == 2**bits-2 and 0 < records <= 2**bits
    assert [r[2] for r in rows[1:7]] == list(CUTS)
    cuts = {}
    for kind, _, t, h, cells, mass, sq, z0, z1, z2 in rows[1:7]:
        assert kind == "cut" and h == 0 and cells <= Z
        assert mass*mass <= cells*sq and sq <= mass**2 and sq >= z0*z0+z1*z1+z2*z2
        assert mass >= z0+z1+z2 and (t == 132 or z0 == 0)
        assert t in (72, 132) or z1+z2 == 0
        cuts[t] = (mass, sq)
    total = sum(mass for mass, sq in cuts.values())
    assert total < 32*S
    mass_check(total, bits)
    other = rows[7:]
    assert all(r[0] == "row" and 72 <= r[2] <= END for r in other)
    assert [(r[2], r[3]) for r in other] == sorted({(r[2], r[3]) for r in other})
    levels = {}
    mass = sq = low4 = cells = 0
    for t in range(72, END+1):
        bins = [r for r in other if r[2] == t]
        now = sum(r[5] for r in bins)
        energy = sum(r[6] for r in bins)
        number = sum(r[4] for r in bins)
        for _, _, _, h, how, value, size, peak, a, b in bins:
            assert 1 <= h <= 53 and 0 < how <= 2**h-(h == 1)
            assert a+b == 0 and 0 < peak <= value
            assert peak**2 <= size <= peak*value and value**2 <= how*size
            assert how == 1 or (value-peak)**2 <= (how-1)*(size-peak**2)
        if t == 72:
            _, _, _, _, count, value, size, z, u, v = rows[1]
            assert number == count-(u > 0)-(v > 0)
            assert now == value-u-v and energy == size-u*u-v*v
        else:
            gone = mass+cuts.get(t, (0, 0))[0]-now
            assert 0 <= gone <= low4
            assert number <= cells+sum(r[4] for r in rows[1:7] if r[2] == t)
            assert energy >= sq-gone*gone+cuts.get(t, (0, 0))[1]
        low4 = sum(r[7] for r in bins if r[3] == 2)
        mass, sq, cells = now, energy, number
        levels[t] = {r[3]: F(r[6], S*S) for r in bins}
    return bits, levels, cuts


def envelope(t, levels, cuts):
    last = max(j for j in CUTS if j <= t)
    h = K-(t-last)
    late = sum(sqrt_up(F(sq, S*S)) for j, (_, sq) in cuts.items() if j > last)
    energy = sum(levels[t].values(), F(0))
    tail = sum((s for i, s in levels[t].items() if i >= h), F(0))
    return energy, tail, late, energy+2*late*sqrt_up(tail)+late**2


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    p.add_argument("--threads", type=int, default=8)
    p.add_argument("--report", action="store_true")
    p.add_argument("--file", type=Path, default=HERE/"wave.csv")
    args = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check_code()
    test_groups()
    rows = read_table(args.file)
    bits, levels, cuts = verify(rows)
    if bits <= SM:
        assert rows[1:] == direct(bits)
    eps = omission(bits)
    if args.report:
        print("bits", bits, "omission", decimal(eps, True))
        for t in range(72, END+1):
            p, u, r, top = envelope(t, levels, cuts)
            print(t, decimal(p), decimal((sqrt_up(top)+eps)**2, True),
                  decimal(u, True), decimal(r, True))
    if args.replay:
        tmp = HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        with TemporaryDirectory(prefix="wave-", dir=tmp) as d:
            name = Path(d)/"replay.csv"
            def gen(l):
                subprocess.run([str(args.replay.resolve()), str(l), str(args.threads), str(name)], check=True)
                return read_table(name)
            for l in (9, SM):
                small = gen(l)
                verify(small)
                assert small[1:] == direct(l)
            assert gen(bits) == rows
    print("Harmonic wave at", bits, "bits verified.")


if __name__ == "__main__":
    main()
