"""Independent bound on the x>2^43 part of the full harmonic energy.

The low targets use the integer summaries of columns.cpp. For the high
targets all tilted inverse and pair recurrences are rerun here.
"""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path
import subprocess
from uuid import uuid4

from finite import decimal, multiplicity, result, sqrt_up
from checkpoints import HERE, END, FIRST, L, S, CUTS, omission, carry_bound, table, raw_check

K = 15
HEIGHT = 20
SCALE = 2**47
M = 3**K
DEPTH = 12
BETA = F(89, 64)
PREFIX = 40


def tenth_up(value):
    """Return a rational upper bound for value**(1/10)."""
    u, v = value.numerator, value.denominator
    assert u > 0 and v > 0
    k = 10**25
    t = (u*k**10+v-1)//v
    lo, hi = 0, 1 << ((t.bit_length()+9)//10)
    while hi-lo > 1:
        mid = (hi+lo)//2
        if mid**10 >= t:
            hi = mid
        else:
            lo = mid
    assert (hi-1)**10*v < u*k**10 <= hi**10*v
    return F(hi, k)


def branch(n, k=DEPTH, beta=BETA):
    """Maximize a weighted one-path bound on each class mod 3^k."""
    scale = 2**20
    a, b = beta.numerator, beta.denominator
    m = 3**k
    v = [scale]*m
    js = [(2*h-1)//3 % (m//3) for h in range(2, m, 3)]
    maxima = [F(1)]
    for _ in range(n):
        best = [max(r) for r in zip(v, v[m//3:], v[2*m//3:])]
        raw = (v+v)[::2]
        for h, j in enumerate(js):
            raw[3*h+2] += (a*best[j]+b-1)//b
        maxima.append(F(max(raw), scale))
        v = raw
    return maxima


def constants():
    src = (HERE/"columns.cpp").read_text(encoding="utf8")
    assert "N=106,L=43,B=20,S=47,A=52" in src
    assert "k>=5&&k<=15" in src
    assert 3**52 < 2**(END-L+HEIGHT+1) < 3**53
    assert 3**53*2**L < 2**128 and 3**52+2**(END-47) < 2**128
    assert 100*2**(HEIGHT+1) < 2**32
    assert 2**(HEIGHT+1)*SCALE == 2**(L+25)
    # Every entry of the separate count envelopes is bounded by the
    # all-count envelope on the same residue. More trits can only help.
    bound = multiplicity(END, 5)[-1]
    assert bound < 2**62 and 121*53*bound*2**25 < 2**96
    assert BETA**10 > 27 and SCALE**2*2**HEIGHT < 2**128
    assert 2**108*2**(HEIGHT-1) < 2**128
    assert 0 < END < 102225496
    assert 'ceildiv(101*sums[y-R],100*y)' in src
    for h, m in ((17, 1819), (20, 4255)):
        for x in range(1, m):
            for j in range(END+1):
                assert x < 2**h
                x = (3*x+1)//2 if x % 2 else x//2
        assert F(3*m, 3*m-END) <= (F(101, 100) if h == 20 else F(51, 50))


def high_bounds():
    beta = BETA
    H = 2**(L-PREFIX)
    ft = carry_bound(n=PREFIX, beta=beta)[PREFIX]
    m = branch(END-PREFIX)
    # Upper Darboux estimates for (1+1/s)^.3 times s^(-1.7).
    q = H+32
    tail = sum(tenth_up(F((j+1)**3, j**20)) for j in range(H, q))
    tail += F(10, 7)*tenth_up(F((q+1)**3, q**3)*F(2, 2*q-1)**7)
    first = ft*tail/4**PREFIX
    def correction(h):
        return F(101, 100) if h == 20 else F(51, 50) if h >= 17 else F(121, 81)
    return {(n, h):first*m[n-PREFIX]*tenth_up((correction(h)/2**(h+n-PREFIX))**3)
            for n in range(FIRST, END+1) for h in range(8, HEIGHT+1)}


def low_bounds(path):
    low = {}
    with path.open(encoding="ascii", newline="") as f:
        r = csv.reader(f)
        assert next(r) == ["trits", "n", "h", "mass", "sq", "peak"]
        for n in range(FIRST, END+1):
            s = 0
            for h in range(1, HEIGHT):
                k0, t, a, mass, sq, peak = map(int, next(r))
                assert (k0, t, a) == (K, n, h)
                count = 2**h-(h == 1)
                assert 0 <= peak <= mass and peak < 2**54
                assert peak**2 <= sq <= peak*mass and mass*mass <= count*sq
                s += sq
                low[n, h+1] = F(s, SCALE**2)
        assert not list(r)
    return low


def verify(low, high, report, write):
    raw = table(HERE/"checkpoints.csv")
    cuts = raw_check(raw)
    with (HERE/"extended.csv").open(encoding="ascii", newline="") as f:
        old = {int(r["n"]):r for r in csv.DictReader(f)}
    out = []
    eps = omission(L)
    for name, n, _, _, sq, threshold, part, _, _, _ in raw[L+4:]:
        t = max(i for i in CUTS[:-1] if i <= n)
        r = sum(sqrt_up(F(v, S**2)) for j, (_, v) in cuts.items() if j > t)
        p, u = F(sq, S**2), F(part, S**2)
        known = p+2*r*sqrt_up(u)+r*r
        tot, h = min((low[n, k]+high[n, k], k) for k in range(8, HEIGHT+1))
        norm = min(sqrt_up(tot), F(old[n]["outer_norm"]))
        cross, g = min([(sqrt_up(p)*norm, 0)] +
                       [(sqrt_up(p)*sqrt_up(low[n, k])+sqrt_up(u)*sqrt_up(high[n, k]), k)
                        for k in range(8, HEIGHT+1) if 2**k >= threshold])
        estimate = (sqrt_up(known+norm**2+2*(cross+r*norm))+eps)**2
        up = min(estimate, F(old[n]["E_upper"]))
        assert 0 < F(old[n]["E_lower"]) <= p <= up
        out.append(dict(n=n, split=h, cross_split=g, low_squared=decimal(low[n, h], True),
                        high_squared=decimal(high[n, h], True), outer_norm=decimal(norm, True),
                        E_lower=decimal(p), E_upper=decimal(up, True),
                        ratio_lower=decimal(p/n), ratio_upper=decimal(up/n, True)))
        if report:
            print(n, h, g, decimal(norm, True), decimal(p), decimal(up, True), decimal(up/n, True))
    result("refined.csv", out, write)


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--report", action="store_true")
    arg.add_argument("--replay", type=Path)
    arg.add_argument("--write", action="store_true")
    arg.add_argument("--bounds-only", action="store_true")
    a = arg.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    constants()
    path = HERE/"columns.csv"
    if a.replay:
        tmp = HERE.parents[1]/"tmp"
        tmp.mkdir(exist_ok=True)
        dest = tmp/("columns-"+uuid4().hex+".csv")
        try:
            subprocess.run([str(a.replay.resolve()), str(K), str(dest)], check=True)
            assert dest.read_bytes().splitlines() == path.read_bytes().splitlines()
        finally:
            dest.unlink(missing_ok=True)
    low, high = low_bounds(path), high_bounds()
    if a.report:
        for n in [70, 76, 82, 90, 94, 100, 106]:
            value, h = min((low[n, h]+high[n, h], h) for h in range(8, HEIGHT+1))
            print(n, h, decimal(low[n, h], True), decimal(high[n, h], True),
                  decimal(sqrt_up(value), True))
    if a.bounds_only:
        return
    verify(low, high, a.report, a.write)
    print("Weighted and low-site energy bounds verified.")


if __name__ == "__main__":
    main()
