"""Checks for centered rows, ternary columns, carries, and balanced cycles."""
from collections import Counter
from math import comb, gcd
from argparse import ArgumentParser
from fractions import Fraction as Q

from powers import path, step

D = (1, -1, 5, 7237)
S = 1 << 80


def omega(x, b):
    return x % 2+step(x, b) % 2-1


def loops(report):
    cases = {(1, 1): (1, 2, 2, 1, 0, 0),
             (-1, 5): (5, 10, 3, 2, 1, 0),
             (5, 1): (1, 4, 3, 1, 0, 1),
             (5, 3): (19, 76, 5, 3, 2, 1),
             (5, 5): (5, 10, 2, 1, 0, 0),
             (7237, 1): (125, 2649968, 868, 443, 219, 201),
             (7237, 3): (119, 3977144, 804, 402, 208, 208),
             (7237, 7237): (7237, 14474, 2, 1, 0, 0)}
    for (b, x), expected in cases.items():
        xs, h = path(x, b)
        z = xs[h:]
        ell = len(z)
        r = sum(y % 2 for y in z)
        counts = Counter(omega(y, b) for y in z)
        actual = min(z), max(z), ell, r, counts[1], counts[-1]
        assert actual == expected and step(z[-1], b) == z[0]
        assert counts[1]-counts[-1] == 2*r-ell
        assert all(y % 3 for y in z)
        if 2*r == ell:
            assert b > 0 and min(z) <= b
            assert (min(z) == b) == (not counts[1]) == (ell == 2)
        if report:
            print("cycle", b, x, *actual, "defect", Q(counts[1]+counts[-1], ell))


def word(x, b, t):
    a = C = w = 0
    for j in range(t):
        if x % 2:
            w += 1 << j
            C = 3*C+(1 << j)
            a += 1
        x = step(x, b)
    return w, C, a, x


def column(k):
    # Independently pull every positive target through the recurrence.
    rows = {0: [1]}
    for t in range(1, 2*k+1):
        new = {}
        for a in range(max(0, t-k), min(t, k)+1):
            prev = rows.get(a)
            m = 3**a
            v = [0]*m if prev is None else [prev[2*y % m] for y in range(m)]
            if a and a-1 in rows:
                prev = rows[a-1]
                for y in range(2, m, 3):
                    v[y] += prev[(2*y-1)//3 % (m//3)]
            assert sum(v) == comb(t, a)
            new[a] = v
        rows = new
    return rows[k]


def interval(mass, err):
    return (10**10*(mass-err)//S, -(-10**10*(mass+err)//S))


def scan(n, report):
    k = n*n
    N, M, q = 2*k, 4**k, 3**k
    inverse = pow(M, -1, q)
    hist = [0]*q
    U = L = W = R = P = 0
    stats = Counter()
    for x in range(1, M+1):
        w, C, a, y = word(x, 1, N)
        if a != k:
            continue
        assert M*y == q*x+C and 1 <= y <= q
        assert (inverse*C-y) % q == 0
        hist[y % q] += 1
        s = omega(y, 1)
        u = (S*s)//x
        v = (S*q*s)//(M*y)
        r = (S*s*max(0, M*y-2*x*q))//(x*M*y)
        U += u
        W += v
        R += r
        if q*x < M:
            assert y <= 2
            L += u
            P += S//x
        if y > 2:
            assert 121*q*x > 81*M*y
        for b in D[1:]:
            c = (b*x-1) % M+1
            j = (b*x-c)//M
            ww, CC, aa, z = word(c, b, N)
            assert (ww, CC, aa, z) == (w, C, k, b*y-j*q)
            if b < 0:
                assert y+z == q and j == -1
                continue
            assert gcd(c, b) == gcd(z, b) == gcd(j, b)
            stats[b, "primitive"] += gcd(c, b) == 1
            if y*b <= q:
                assert not j
            if j == 0:
                assert (c, z) == (b*x, b*y)
                assert b*Q(omega(z, b), c) == Q(s, x)
                assert b*Q(q*omega(z, b), M*z) == Q(q*s, M*y)
                assert b*Q(omega(z, b)*max(0, M*z-2*q*c), M*z*c) == Q(s*max(0, M*y-2*q*x), M*y*x)
            else:
                assert b*x > M
                stats[b, "carry"] += 1
                if b <= 2**k:
                    assert r == 0
    assert hist == column(k)
    direct = sum(m*((S*q*omega(y or q, 1))//(M*(y or q))) for y, m in enumerate(hist))
    assert W == direct
    count = comb(N, k)
    assert sum(hist) == count and L == R == 0
    if report:
        print("row", n, count, "U", *interval(U, count), "W", *interval(W, count),
              "P", *interval(P, count), dict(stats))
    return U, W, P


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--report", action="store_true")
    args = cli.parse_args()
    assert __debug__
    loops(args.report)
    for n in (1, 2, 3):
        scan(n, args.report)
    print("Balanced rings, shifts, and independent centered residue columns checked.")


if __name__ == "__main__":
    main()
