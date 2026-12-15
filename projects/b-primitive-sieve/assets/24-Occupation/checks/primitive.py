"""Primitive fourth Fourier mass, ring reconstruction and four-block bounds."""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import csv

from records import file_check
from cycles import ln_interval

HERE = Path(__file__).resolve().parent
S = 2**53
HEAD = ["q", "h", "a", "total", "ring", "base", "mass"]
SPECS = ((2, 8, 625), (3, 6, 625), (2, 22, 625), (3, 17, 625))
DEN = 10**9


def upper4(x):
    t = isqrt(isqrt(x))
    z = t+(t**4 < x)
    assert x <= z**4 and (not z or (z-1)**4 < x)
    return z


def small(q, h, a):
    # Recreate both lower vectors without the Fourier transform.
    m = q**h
    if q == 2:
        v = []
        for x in range(m):
            y = x
            ones = 0
            for _ in range(h):
                ones += y % 2
                y = (3*y+1)//2 if y & 1 else y//2
            t = S
            for i in range(h):
                t = t*(a if i < ones else 1000-a)//1000
            v.append(t)
    else:
        v = [S]
        for k in range(1, h+1):
            w = [0]*(3**k)
            for j in range(1, (2+120//(3**k))*2*3**(k-1)+1):
                x = pow(2, -j, 3**k)
                z = (2*x) % 3**k
                w[x] = ((1000-a)*w[z]+(a*v[z//3] if z % 3 == 1 else 0))//1000
            for x, u in enumerate(w):
                z = (2*x) % 3**k
                assert 1000*u <= (1000-a)*w[z]+(a*v[z//3] if z % 3 == 1 else 0)
            v = w
    w = [0]*m
    for x, u in enumerate(v):
        for y, t in enumerate(v):
            w[(x+y) % m] += u*t
    b = m//q
    folded = [sum(w[i::b]) for i in range(b)]
    return sum(v), m*sum(t*t for t in w)-b*sum(t*t for t in folded)


def read(path, q, h, a, replay=None, threads=4):
    if replay:
        file_check(replay, (q, h, a, threads), path)
    with path.open(encoding="ascii", newline="") as f:
        t = csv.reader(f)
        assert next(t) == HEAD
        rows = [list(map(int, r)) for r in t]
    assert q in (2, 3) and 2 <= h <= {2: 25, 3: 18}[q]
    assert len(rows) == 4 and 500 <= a <= 750 and 1000*S < 2**64
    total = rows[0][3]
    assert 0 < total <= S
    n = q**h
    num, den = 0, 1
    for p, k, tilt, v, ring, base, mass in rows:
        assert (p, k, tilt, v) == (q, h, a, total)
        assert 1 < ring < 2**62 and 1 <= base < ring and ring % 2 == 1
        assert (ring-1) % n == 0 and 0 <= mass < ring
        omega = pow(base, (ring-1)//n, ring)
        assert pow(omega, n, ring) == 1
        assert sum(pow(omega, t*(n//q), ring) for t in range(q)) % ring == 0
        assert gcd(ring, den) == 1
        num += den*((mass-num)*pow(den, -1, ring) % ring)
        den *= ring
    assert all(num % row[4] == row[6] for row in rows)
    assert 0 <= num <= n*S**4 < den
    if n <= 1024:
        assert (total, num) == small(q, h, a)
    return F(upper4(num)+upper4(n)*(S-total), S)**4


def gain(q, h, loss):
    # Lower bound for exp(t) with the argument rounded down.
    logq = (ln_interval(q)[0]*10**15//1)
    lo, hi = 0, DEN
    while hi-lo > 1:
        step = (lo+hi)//2
        t = F(step*logq, DEN*10**15)
        u = 1+t+t**2/2+t**3/6
        if (u-1)*u**(h-1) > loss:
            hi = step
        else:
            lo = step
    assert hi < DEN
    return 1-F(hi, DEN)


def premise(data, q, h, a, replay=None, threads=4):
    price = read(data/f"primitive{q}_{h}.csv", q, h, a, replay, threads)
    return price, gain(q, h, price)


def exponents(a, d, e):
    p = F(a, 1000)
    assert F(1, 2) < p < F(3, 4)
    l2, u2 = ln_interval(2)
    l3, u3 = ln_interval(3)
    low, high = ln_interval(p/(1-p))
    h = ln_interval(1/(1-p))[1]/l2-low/u3
    gamma = high/l3
    assert h < min(d, e)
    unshifted = 1-(4*h-(d+3*min(d, e))/4)/3
    shifted = unshifted-(gamma+F(1, 4))*F(4, 3*65536)
    return tuple(x*DEN//1 for x in (h, gamma, unshifted, shifted))


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--report", action="store_true")
    p.add_argument("--data", type=Path, default=HERE)
    p.add_argument("--replay", type=Path)
    p.add_argument("--threads", type=int, default=4)
    args = p.parse_args()
    assert __debug__ and 1 <= args.threads <= 16
    gains = {}
    for q, h, a in SPECS:
        v, d = premise(args.data, q, h, a, args.replay, args.threads)
        gains[q, h] = v, d
        if args.report:
            print(q, h, a, float(v), float(d))
    d, e = F(999995, 10**6), F(997872, 10**6)
    assert gains[2, 22][0] < F(34075, 10**10) and gains[2, 22][1] >= d
    assert gains[3, 17][0] < F(242873, 10**8) and gains[3, 17][1] >= e
    h, gamma, unshifted, shifted = exponents(625, d, e)
    assert h < 950064000 and gamma < 464974000
    assert unshifted >= 66048900 and shifted >= 66034300
    g = F(33, 500)
    assert 2*g+F(1, 11) == F(613, 2750)
    assert F(363, 200)*(1+g)-(2-g) == F(79, 100000)
    assert F(9, 2)*(2*g+F(1, 11))-1 == F(17, 5500)
    if args.report:
        print("Certificates in billionths", h, gamma, unshifted, shifted)
    print("Primitive fourth masses and exponents checked.")


if __name__ == "__main__":
    main()
