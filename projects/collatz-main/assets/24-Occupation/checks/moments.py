"""Integer checks for the support gap and first-hit moments, T144--T147."""
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import io
import subprocess

import cycles

ROOT = Path(__file__).resolve().parent
N, DEPTH = 10, 62
S = 1 << 32


def data(name):
    with (ROOT / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def orbit(x, bound=4096):
    n, a, correction = 0, 1, 0
    while x != 1 and n < bound:
        if x % 2:
            correction += (S+3*x-1)//(3*x)
            a *= 3
            x = 3*x+1
        x //= 2
        n += 1
    return (n if x == 1 else None), a, correction


def primary():
    rows = cycles.read(ROOT/"primary.csv")
    assert len(rows) == 27
    peak, witness, x = 0, 1, 3
    for i, (m, count, upper, w) in enumerate(rows, 1):
        assert m == i and count == 2**(m-1)
        assert 0 < w < 2**m and w % 2 and upper < S
        n, _, z = orbit(w)
        assert n is not None and z == upper
        if m > 1:
            assert rows[m-2][2] <= upper
        if m <= 16:
            while x < 2**m:
                k, _, s = orbit(x)
                assert k is not None
                if s > peak:
                    peak, witness = s, x
                x += 2
            assert (upper, w) == (peak, witness)
    assert rows[-1] == (27, 2**26, 987647014, 993)
    with (ROOT / "range40.csv").open(encoding="utf8", newline="") as f:
        part = list(csv.reader(f))[1:]
    assert len([r for r in part if r[0] == "lift" and int(r[3]) == 0]) == 28
    assert part[-1][0] == "last" and int(part[-1][1]) == 568
    assert max((int(r["max_jumps"]), -int(r["witness"])) for r in data("range48.csv")) == (
        58, -123050835133287)
    a = 0
    best = (F(0), 0, 0)
    for j in range(1, 745):
        while 3**(a+1) < 2**j:
            a += 1
        assert 3**a < 2**j < 3**(a+1)
        best = max(best, (F(3**a, 2**j), a, j))
    assert best[1:] == (306, 485) and best[0] < F(999, 1000)
    assert F(999, 1000)/(1-F(248, 2**27)) <= 1-F(248, 250000)
    upper = F(rows[-1][2], S)+F(250248, 2**27)
    assert upper < F(231820, 10**6)
    assert upper+F(26, 100) < F(492, 1000) < cycles.ln_interval(F(81, 49))[0]
    print("Primary support bound checked. Middle-region upper < 0.231820.")


def poly(n, base=8):
    # T_n((base+1)^2 t/(2 base) - 1), ascending coefficients.
    slope = F((base+1)**2, 2*base)
    u, v = [F(1)], [F(-1), slope]
    for _ in range(1, n):
        q = [F(0)]*(len(v)+1)
        for j, c in enumerate(v):
            q[j] -= 2*c
            q[j+1] += 2*slope*c
        for j, c in enumerate(u):
            q[j] -= c
        u, v = v, q
    norm = F(base**(2*n)+1, 2*base**n)
    assert sum(v) == norm
    z = [F(1)-v[0]/norm]
    for c in v[1:-1]:
        z.append(z[-1]-c/norm)
    assert z[-1] == v[-1]/norm
    return z, 1/norm


def decimal(x, up=False, places=12):
    scale = 10**places
    m = -(-x*scale//1) if up else x*scale//1
    assert m >= 0
    return ("%d.%0*d" % (m//scale, places, m % scale))


def verify():
    rows = data("moments.csv")
    assert len(rows) == DEPTH
    h = [int(r["h1"]) for r in data("flux.csv")]
    old = {int(r["t"])+1: r for r in data("../../21-Clock/checks/trace.csv")}
    direct = {n: [] for n in range(1, 17)}
    for x in range(2, 2**16+1):
        n, a, _ = orbit(x, 16)
        if n is not None:
            direct[n].append((x, a, 2**n-a*x))
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["n", "count", "slope_total_lo", "h_lo", "h_hi", "compared_to_d0", "strong_lo", "strong_hi"])
    a, b = cycles.ln_interval(2)
    c, d = cycles.ln_interval(3)
    d_lo, d_hi = a-d/2, b-c/2
    assert 2*poly(N)[1]*d_hi < F(536, 10**12)
    polys = [poly(j) for j in range(1, N+1)]
    for n, row in enumerate(rows, 1):
        count, peak, witness = (int(row[t]) for t in ("count", "largest_numerator", "witness"))
        assert n == int(row["n"]) and 0 < count <= 2**n
        k, factor, _ = orbit(witness, n)
        assert k == n and 0 <= peak == 2**n-factor*witness
        assert 81*peak <= 32*2**n
        raw = [int(row["m%d_hex" % j], 16) for j in range(N)]
        assert raw[0] == h[n]-(3*h[n-2] if n >= 2 else 0)
        assert count <= raw[0] <= count*2**n
        assert all(0 <= raw[j+1] <= raw[j]*peak for j in range(N-1))
        vals = [F(v, 2**(n*(j+1))) for j, v in enumerate(raw)]
        low, high, monotone = F(0), F(2), F(0)
        for coefs, eps in polys:
            approx = sum(v*z for v, z in zip(vals, coefs))
            assert approx/(1+2*eps) >= monotone
            monotone = approx/(1+2*eps)
            lo, hi = approx/(1+eps), approx/(1-eps)
            low, high = max(low, lo), min(high, hi)
            assert 0 < low <= high
        assert 121*peak <= 40*2**n
        coefs, eps = poly(N, 10)
        assert 2*eps*d_hi < F(58, 10**12)
        approx = sum(v*z for v, z in zip(vals, coefs))
        l2, u2 = approx/(1+eps), approx/(1-eps)
        low, high = max(low, l2), min(high, u2)
        assert low <= high
        if n in direct:
            terms = direct[n]
            assert count == len(terms) and peak == max(v for _, _, v in terms)
            assert raw == [sum(z*v**j for _, z, v in terms) for j in range(N)]
            assert low <= sum(F(1, x) for x, _, _ in terms) <= high
        if n in old:
            layer = old[n]
            assert count == int(layer["level_size"])
            left = F(int(layer["H_layer_units"]), int(layer["scale"]))
            assert low <= left+F(count, int(layer["scale"])) and left <= high
        comp = "above" if lo > d_hi else "below" if hi < d_lo else "undecided"
        writer.writerow([n, count, decimal(vals[0]), decimal(lo), decimal(hi, True), comp,
                         decimal(l2), decimal(u2, True)])
    assert count == 37423702
    print("All 62 first-hit layers checked, 10 moments each. Last h lies in",
          decimal(l2), decimal(u2, True))
    return out.getvalue()


def main():
    if not __debug__:
        raise RuntimeError("Assertions required.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", nargs=2, type=Path, metavar=("PRIMARY", "MOMENTS"))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.replay:
        f = ROOT.parents[1] / "tmp" / ("first-"+uuid4().hex+".csv")
        f.parent.mkdir(parents=True, exist_ok=True)
        try:
            for exe, power, dst in zip(args.replay, (27, DEPTH), ("primary.csv", "moments.csv")):
                subprocess.run([str(exe.resolve()), str(power), str(f)], check=True)
                assert f.read_bytes().splitlines() == (ROOT/dst).read_bytes().splitlines()
        finally:
            f.unlink(missing_ok=True)
    primary()
    table = verify()
    dst = ROOT/"first.csv"
    if args.write:
        dst.write_bytes(table.encode())
    assert dst.read_text(encoding="utf8") == table


if __name__ == "__main__":
    main()
