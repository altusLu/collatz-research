"""Certified cumulative and tilted column bounds for the omitted high sources."""
import argparse
from bisect import bisect_left
from csv import reader
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

from finite import step, decimal, sqrt_up
from columns import tenth_up
from checkpoints import carry_bound

HERE = Path(__file__).resolve().parent
Q = 256
TICKS = 1 << 60
ROOT = 1156047391917129430
START, STOP, MAXODD = 72, 126, 70
S = 2**47
BETA = F(89, 64)
PARAMS = (17, 46, 25)
SMALL = (6, 43, 8)


def up(n, d):
    return -(-n//d)


def constants():
    code = (HERE/"cap.cpp").read_text(encoding="utf8")
    assert "A=70, Q=256, S=47" in code and f"ROOT={ROOT}ULL" in code
    assert "merge(dst[j+1],b)" in code and "U(100)*y" in code
    assert "W(89)*a[j]+63" in code and "val=U(sum)" in code
    assert 2*Q*STOP < 2**16 and 3**(MAXODD+1) < 2**128
    assert 3**(MAXODD+1)*2**43 > 2**(STOP+27)
    assert 100*2**27 < 2**34 and 101*2**88 < 2**96
    assert 2**27*2**53 < 2**128 and 3**17 < 2**31
    assert BETA**10 >= 3**3
    ymax = 0
    for x in range(1, 4301):
        for _ in range(STOP+1):
            ymax = max(ymax, x)
            x = step(x)
    assert ymax < 2**22 and F(1)/(1-F(126, 3*4301)) < F(101, 100)
    # Exercise both fixed-limb division branches independently.
    for v in (1, 2**63+17, 2**91+7, 2**92-1, 2**92, 2**95-1, 101*(2**88-1)):
        for d in (2**33-1, 2**34-1, 100*(2**26+321), 100*(2**27-1)):
            if v < 1 << 92:
                q, rem = divmod(v >> 28, d)
                r = (rem << 28)+(v % 2**28)
                z = (q << 28)+up(r, d)
                assert q < 2**35 and r < 2**64
            else:
                q, rem = divmod(v >> 32, d)
                r = (rem << 16)+((v >> 16) % 2**16)
                j, rem = divmod(r, d)
                t = (rem << 16)+(v % 2**16)
                z = (q << 32)+(j << 16)+up(t, d)
                assert q < 2**31 and max(r, t) < 2**64
            assert z == up(v, d)


@cache
def arithmetic():
    assert ROOT**Q < 2*TICKS**Q < (ROOT+1)**Q
    lo, hi = [TICKS], [TICKS]
    for j in range(1, Q):
        lo.append(lo[-1]*ROOT//TICKS)
        hi.append(up(hi[-1]*(ROOT+1), TICKS))
        assert lo[-1]**Q <= 2**j*TICKS**Q <= hi[-1]**Q
    levels = [lo[h%Q] << (h//Q) for h in range(2*Q+1)]
    assert levels == sorted(levels) and levels[-1] == 4*TICKS
    ad, bd = [], []
    for diff in range(2*Q*STOP+1):
        v = up(hi[-diff % Q], 1 << up(diff, Q))
        e = bisect_left(levels, TICKS+3*v)
        f = bisect_left(levels, 3*TICKS+v)
        assert max(e, f) <= 2*Q
        ad.append(e)
        bd.append(f)
    return ad, bd, hi


def tiny():
    """Rebuild all small summaries in the ordinary y coordinate.

    The formal factor 101/100 here tests arithmetic only.  The small height
    does not satisfy the real-path estimate used in the full run.
    """
    m, L, H = SMALL
    mod, R = 3**m, 2**H
    da, db, high = arithmetic()
    digits = [1 << L]
    for _ in range(MAXODD):
        digits.append(3*digits[-1])
    previous = [[0]*mod]
    low = [0]*(2*R)
    maxima = []
    tilted = [256]*mod
    def merge(a, b):
        return a+da[a-b] if a >= b else b+db[b-a]
    def ceil_power(a, shift):
        z = high[a%Q]
        p = a//Q+shift-60
        return (z << p) if p >= 0 else up(z, 1 << -p)
    for t in range(1, STOP+1):
        if t <= 86:
            new = [tilted[2*y % mod] for y in range(mod)]
            for y in range(2, mod, 3):
                r = (2*y-1)//3 % (mod//3)
                new[y] += up(89*max(tilted[r::mod//3]), 64)
            tilted = new
            maxima.append(max(tilted))
        current = [[0]*mod]
        for a in range(1, min(MAXODD, t)+1):
            v = previous[min(t-1, a)]
            w = previous[a-1]
            row = [v[2*y % mod] for y in range(mod)]
            for y in range(2, mod, 3):
                r = (2*y-1)//3 % (mod//3)
                row[y] = merge(row[y], max(w[r::mod//3]))
            assert max(row) <= t*2*Q
            if t <= 5:
                for y in range(1, mod+1):
                    layer = [(y, 0)]
                    for _ in range(t):
                        layer = [(2*z, u) for z, u in layer]+[
                            ((2*z-1)//3, u+1) for z, u in layer if z%3 == 2]
                    v = sum(3**u for z, u in layer if u <= a)
                    assert v**Q <= 1 << row[y%mod]
            current.append(row)
        previous = current
        nxt = [0]*(2*R)
        for y in range(3, R):
            nxt[y] = low[2*y]+(low[(2*y-1)//3] if y%3 == 2 else 0)
        for y in range(R, 2*R):
            a = bisect_left(digits, y << t)-1
            if a >= 0:
                assert a < t and a < MAXODD
                v = current[a][y%mod]
                nxt[y] = up(101*ceil_power(v, 47-t), 100*y)
        low = nxt
        if t >= START:
            for h in range(1, H):
                r = low[max(3, 1 << h):2 << h]
                yield ("low", t, h, sum(r), sum(x*x for x in r), max(r))
    for t, u in enumerate(maxima, 1):
        yield ("branch", t, m, 0, 0, u)


def table(path, params):
    m, bits, height = params
    with path.open(encoding="ascii", newline="") as f:
        rows = reader(f)
        assert next(rows) == ["part", "t", "index", "mass", "sq", "peak"]
        values = [(s, *map(int, rest)) for s, *rest in rows]
    if params == SMALL:
        assert values == list(tiny())
    else:
        assert 6 <= m <= 17 and 43 <= bits <= 46 and 22 <= height <= 26
    it = iter(values)
    low, upper = {}, [F(1)]
    for t in range(START, STOP+1):
        low[t] = {}
        for h in range(1, height):
            s, j, k, mass, sq, peak = next(it)
            assert (s, j, k) == ("low", t, h)
            number = 2**h-(h == 1)
            assert 0 <= peak <= mass and peak < 2**53
            assert (1 << h)*peak**2 < 2**128
            assert peak**2 <= sq <= mass*peak and mass**2 <= number*sq
            assert (mass-peak)**2 <= (number-1)*(sq-peak**2)
            low[t][h] = F(sq, S**2)
    for t in range(1, 87):
        s, j, k, mass, sq, peak = next(it)
        assert (s, j, k, mass, sq) == ("branch", t, m, 0, 0)
        assert 0 < peak < 2**64
        val = F(peak, 256)
        assert upper[-1] <= val <= (1+BETA)*upper[-1]+F(1, 256)
        assert val >= (1+BETA/3)**t
        upper.append(val)
    assert not list(it)
    return low, upper


@cache
def prefix(bits):
    """Tilted carry majorants for the initial cut. The returned factors use 1/s^2."""
    paired = carry_bound(n=bits, k=8, beta=BETA)
    terms = {}
    for b in range(40, bits+1):
        a = 1 << (bits-b)
        z = a+64
        tail = sum(tenth_up(F((s+1)**3, s**20)) for s in range(a, z))
        tail += F(10, 7)*tenth_up(F((z+1)**3, z**3)*F(2, 2*z-1)**7)
        terms[b] = paired[b]*tail/4**b
    return terms


def high(bits, branch, t, h):
    assert 22 <= h <= 26 and START <= t <= STOP
    return min((v*branch[t-b]*tenth_up(F(101, 100 << (h+t-b))**3), b)
               for b, v in prefix(bits).items())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    p.add_argument("--threads", type=int, default=6)
    p.add_argument("--report", action="store_true")
    p.add_argument("--file", type=Path, default=HERE/"cap46.csv")
    a = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    constants()
    for args, path in [(SMALL, HERE/"cap6.csv"), (PARAMS, a.file)]:
        low, branch = table(path, args)
        if a.replay:
            tmp = HERE.parents[1]/"tmp"
            tmp.mkdir(exist_ok=True)
            with TemporaryDirectory(prefix="cap-", dir=tmp) as d:
                dest = Path(d)/"computed.csv"
                subprocess.run([str(a.replay.resolve()), *map(str, args), str(a.threads), str(dest)], check=True)
                assert path.read_bytes().splitlines() == dest.read_bytes().splitlines()
    if a.report:
        _, bits, h = PARAMS
        for t in range(START, STOP+1):
            u, b = high(bits, branch, t, h)
            print(t, b, decimal(sqrt_up(sum(low[t].values())), True), decimal(sqrt_up(u), True))
    print("Cumulative column and tilted bounds checked.")


if __name__ == "__main__":
    main()
