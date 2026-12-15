"""Exact clock arithmetic and full integer table replay. Fourier checks are diagnostics."""
from pathlib import Path
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, pi
from cmath import exp
from uuid import uuid4
import argparse
import subprocess
from occupation import SEEDS, step, orbit_cycle
from moments import ROOT, data


def rolls():
    count = 0
    for a in SEEDS:
        D = abs(a)
        if D > 1:
            assert all(D % z for z in range(2, isqrt(D)+1))
            assert {pow(2, j, D) for j in range(D-1)} == set(range(1, D))
        for x in range(max(1, 1-a), 10000):
            if gcd(x, D) != 1:
                continue
            u = x+a
            r = 0
            while u % 2 == 0:
                u //= 2
                r += 1
            b = (3**r*u-a)//2
            p, z = x, 2*x+a
            for j in range(r+1):
                p = step(p, a)
                z = step(z, a)
            z = step(z, a)
            assert p == b and z == 3*b+a and min(p, z) > 0
            p, z = step(p, a), step(z, a)
            if b % 2:
                assert p == z
            else:
                assert (p, z) == (b//2, 9*(b//2)+2*a)
                assert gcd(p, D) == gcd(z, D) == 1
            count += 1
    print(count, "paired runs; both multiplicative orders verified.")


def fourier():
    tests = 0
    for j in range(2, 9):
        Q, P = 2**(j+1), 2**(j-1)
        plus = {pow(3, t, Q) for t in range(P)}
        minus = {Q-x for x in plus}
        assert len(plus) == P and len(plus | minus) == 2*P
        signs = []
        for x in range(Q):
            y = x
            for _ in range(j):
                y = step(y, 1)
            signs.append(1-2*(y & 1))
        assert all(signs[x] == -signs[x+Q//2] for x in range(Q//2))
        roots = [exp(-2j*pi*x/Q) for x in range(Q)]
        coeff = [abs(sum(roots[(x*r) % Q]*v for x,v in enumerate(signs)))/Q
                 for r in range(Q)]
        assert abs(sum(z*z for z in coeff)-1) < 1e-10
        assert max(coeff[::2]) < 1e-10
        total = 0
        for k in range(P):
            m = pow(3, k, Q)
            bound = sum(coeff[t]*coeff[(m*t) % Q] for t in range(1, Q, 2))
            total += bound
            for b in (-8, 0, 1, 2, 5):
                actual = sum(v*signs[(m*x+b) % Q] for x, v in enumerate(signs))
                assert abs(actual) <= Q*(bound+1e-10)
                tests += 1
        reference = sum(sum(coeff[x] for x in s)**2 for s in (plus, minus))
        assert abs(total-reference) < 1e-8
    print(tests, "finite frequency diagnostics (complex floating point).")


def joint_bits():
    tests = 0
    for d in SEEDS:
        for exponent, v in [(0, d), (2, 2*d)]:
            for n in range(1, 12):
                for r in range(1, 2**n+1):
                    def apply(x):
                        a = 0
                        for _ in range(n):
                            a += x & 1
                            x = step(x, d)
                        return a, x
                    a, x = apply(r)
                    b, z = apply(r*3**exponent+v)
                    hit = x == z and a == b+exponent
                    one = apply(r+2**n)
                    two = apply((r+2**n)*3**exponent+v)
                    assert one == (a, x+3**a)
                    assert two == (b, z+3**(b+exponent))
                    assert hit == (x == z and one[1] == two[1])
                    tests += 1
    print(tests, "affine low-bit classes with matching-slope check.")


def calculate_small(d, N, pair, n):
    ring = orbit_cycle(1, d)

    @lru_cache(None)
    def advance(x, t):
        if not t:
            return x
        return advance(step(x, d), t-1)
    counts = [0]*8
    for x in range(1, 2**N+1):
        if x+d <= 0 or gcd(x, abs(d)) > 1:
            continue
        z = x+d if pair == 0 else 9*x+2*d
        assert gcd(z, abs(d)) == 1 and z > 0
        a, b = advance(x, n), advance(z, n)
        p, q = a in ring, b in ring
        for j, v in enumerate((1, p, q, p and q, a == b, a == b and not p,
                               p != q, a != b and not (p and q))):
            counts[j] += int(v)
    advance.cache_clear()
    return counts


def edge_table():
    rows = data("edges.csv")
    vals = {}
    small = 0
    for row in rows:
        d, N, pair, n, *counts = map(int, row.values())
        X = 1 << N
        t = next(k for k in range(1, N+1) if k**3 >= N*N)
        central = 481884*N//100000+1
        assert X**2*3**central <= 4**central and X**2*3**(central-1) > 4**(central-1)
        late = int(n > central+t)
        assert n == central+(16*N if late else t)
        pop, a, b, both, eq, out, flip, apart = counts
        assert pop == X-(X//d if d>1 else int(d == -1))
        assert 0 <= out <= eq <= pop and 0 <= eq-out <= both <= min(a,b) <= max(a,b) <= pop
        assert flip == a+b-2*both and apart == pop-both-out
        assert 0 <= flip <= apart <= pop
        if not pair and d==1:
            assert abs(a-b) <= 1
        if late:
            prev = vals[d,N,pair,0]
            assert a >= prev[1] and b >= prev[2] and both >= prev[3]
            assert eq >= prev[4] and apart <= prev[7]
        if N <= 10:
            assert counts == calculate_small(d,N,pair,n)
            small += 1
        assert (d,N,pair,late) not in vals
        vals[d,N,pair,late] = counts
    assert list(vals) == [(d,N,p,l) for d in SEEDS for N in range(1,29)
                          for p in (0,1) for l in (0,1)]
    assert [vals[1,28,p,l][-1] for p in (0,1) for l in (0,1)] == [
        70223405,18,119361139,31]
    print(len(rows), "edge counts,", small, "by independent enumeration.")
    for d in SEEDS:
        for pair in (0,1):
            print("N=28", d, pair, "separate",
                  [vals[d,28,pair,j][-1] for j in (0,1)])
    seen = set()
    largest = Counter()
    for line in data("edge_late.csv"):
        pair, x, z, t, u = map(int, line.values())
        assert (pair,x) not in seen and 1 <= x <= 2**28
        seen.add((pair,x))
        assert z == (x+1 if pair == 0 else 9*x+2)
        for start, val in [(x,t),(z,u)]:
            y = start
            for _ in range(val):
                assert y > 1
                y = step(y,1)
            assert y == 1
        assert (t <= 584) != (u <= 584)
        largest[pair] = max(largest[pair], t, u)
    assert Counter(pair for pair,_ in seen) == Counter({0:18,1:31})
    print(len(seen), "late pairs checked to 1, latest H by kind:", dict(largest))


def replay(exe, threads):
    sub = ROOT.parents[1]/"tmp"
    sub.mkdir(exist_ok=True)
    files = [sub/(uuid4().hex+".csv") for _ in range(2)]
    try:
        subprocess.run([str(exe.resolve()), "28", str(threads), *map(str,files)],check=True)
        for a, b in zip(files, ("edges.csv", "edge_late.csv")):
            assert a.read_bytes().splitlines() == (ROOT/b).read_bytes().splitlines()
    finally:
        for path in files:
            path.unlink(missing_ok=True)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    opts = argparse.ArgumentParser()
    opts.add_argument("--replay", type=Path)
    opts.add_argument("--threads", type=int, default=6)
    args = opts.parse_args()
    rolls()
    joint_bits()
    fourier()
    edge_table()
    if args.replay:
        assert 1 <= args.threads <= 16
        replay(args.replay, args.threads)


if __name__ == "__main__":
    main()
