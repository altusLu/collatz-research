"""T452--T453. Reciprocals of sums of inverse columns on finite ternary rings."""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

from finite import decimal, step

HERE = Path(__file__).resolve().parent
FIELDS = "m,k,min_u,max_u,sum_u,max_f,square_f,weighted".split(",")
S = 2**29


def up(n, d):
    return (n+d-1)//d


def true_rows(k):
    """Full periods for H_0,...,H_k (numerators in units 2^-j)."""
    old = [1]
    for _ in range(k):
        size = len(old)
        old = [old[2*y % size]+(3*old[((2*y-1)//3) % size] if y % 3 == 2 else 0)
               for y in range(3*size)]
        yield old


def direct_rows(m, K):
    """Use y, not the rotating numerator. Keep the multiples of 3."""
    M, v = 3**m, [S]*(3**m)
    f = list(true_rows(m))[-1]
    for k in range(2, K+1):
        new = []
        for y in range(M):
            z = 2*S+S*S//v[2*y % M]
            if y % 3 == 2:
                h = (2*y-1)//3 % (M//3)
                z += 9*S*S//sum(v[h::M//3])
            new.append(up(2*S*S, z))
        v = new
        if k > m and (k % 64 == 0 or k == K or k == m+1):
            yield (m, k, min(v), max(v), sum(v), max(f), sum(a*a for a in f),
                   sum(x*y*y for x, y in zip(v, f)))


def independent():
    # Check exact Jensen bounds by averaging the actual reciprocals, without
    # compressing or rounding any trit. Also reconstruct H_j by direct words.
    for m in (2, 3, 4):
        M = 3**m
        real = [1]
        for j, row in enumerate(true_rows(8), 1):
            modulus = len(row)
            assert sum(row) == modulus*2**j
            real = [2*real[x % len(real)]+a for x, a in enumerate(row)]
            if j <= 6:
                for y, num in enumerate(row, 1):
                    paths = [(y, 1)]
                    for _ in range(j):
                        paths = [(2*z, w) for z, w in paths]+[
                            ((2*z-1)//3, 3*w) for z, w in paths if z % 3 == 2]
                    assert sum(w for z, w in paths) == row[y % modulus]
                    for x, w in paths:
                        z = x
                        for _ in range(j):
                            z = step(z)
                        assert z == y and w*x <= y*2**j
            if j < m:
                continue
            *_, cert = list(direct_rows(m, j+1))[-1]
            fm = list(true_rows(m))[-1]
            # Partial sums are in units 2^-j. Replace each reciprocal by an
            # upper rational with a common denominator before the comparison.
            q = 2**72
            lhs = sum(fm[i % M]**2*up(q*2**j, den) for i, den in enumerate(real))
            assert lhs*S*M <= cert*q*modulus
    assert 9*S*S+S*S+2*S < 2**64
    assert 3**19*2**(29+64) < 2**128 and 3**19 < 2**31
    src = (HERE/"harmonic.cpp").read_text(encoding="utf8")
    assert "9*SQ/(U(t[l])+t[l+h]+t[l+2*h])" in src
    assert "check(r<(U(1)<<32))" in src and "depth<=19" in src
    assert "rounded(2*S+SQ/change[j]+odd)" in src


def data(path, report=False):
    with path.open("r", newline="", encoding="ascii") as f:
        rows = csv.reader(f)
        assert next(rows) == FIELDS
        table = [tuple(map(int, v)) for v in rows]
    m, K = table[-1][:2]
    assert 2 <= m <= 19 and m < K <= 4096
    assert [r[:2] for r in table] == [
        (m, i) for i in range(m+1, K+1) if i in (m+1, K) or i % 64 == 0]
    if m <= 10:
        assert table == list(direct_rows(m, K))
    assert len({r[5:7] for r in table}) == 1
    prev = None
    ans = {}
    for _, k, lo, hi, total, peak, square, w in table:
        M = 3**m
        assert 1 <= lo <= hi <= S and lo*M <= total <= hi*M
        assert 2**m <= peak < 2**32
        assert max(peak**2, M*4**m) <= square <= peak*M*2**m
        assert lo*square <= w <= hi*square
        U = F(w, M*S*4**m)
        assert U >= F(1, k)
        if prev:
            assert U <= prev[0] and total <= prev[1]
        if report:
            print(m, k, "U <=", decimal(U, True), "k U <=", decimal(k*U, True))
        prev = U, total
        ans[m, k] = U
    return ans


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    independent()
    for m, K in ((6, 200), (16, 640), (19, 640)):
        path = HERE/f"harmonic{m}.csv"
        result = data(path, a.report)
        assert (m, K) in result
        if m == 16:
            assert result[16, 512] < F(56001259, 10**10)
        if a.replay:
            tmp = HERE.parents[1]/"tmp"
            tmp.mkdir(exist_ok=True)
            with TemporaryDirectory(prefix="harmonic-", dir=tmp) as d:
                dest = Path(d)/"replay.csv"
                subprocess.run([str(a.replay.resolve()), str(m), str(K), str(a.threads), str(dest)], check=True)
                assert dest.read_bytes().splitlines() == path.read_bytes().splitlines()
    print("Ternary harmonic-mean certificates verified.")


if __name__ == "__main__":
    main()
