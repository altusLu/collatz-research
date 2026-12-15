"""Rigorous lower and upper sums for the four-bit first-passage mark."""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = 10**28
RHO = F(966, 1000)
DEPTHS = (4, 16, 32, 64, 128, 256, 512, 768)


def ln_bounds(a, b):
    z = F(a-b, a+b)
    assert 0 <= z <= F(1, 2)
    n = 80
    v = sum(2*z**(2*j+1)/(2*j+1) for j in range(n))
    return v, v+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def logs(a, b):
    lo, hi = ln_bounds(a, b)
    l2, u2 = ln_bounds(2, 1)
    return int(B*lo/u2), int(B*hi/l2)+1


def survive(k, lam, mid):
    # mid = twice the integration argument, in scale B.
    path = (0, 1, 0, 1)  # reverse chronological
    assert all(2*(j*B-lam*sum(path[:j])) > mid for j in range(1, 5))
    v = [1]
    for j in range(5, k+1):
        lim = (2*j*B-mid-1)//(2*lam)-2
        assert lim >= 0
        v = ([v[0]]+[x+y for x, y in zip(v, v[1:])]+[v[-1]])[:lim+1]
    return sum(v)


def integral(k, lam, lo, hi):
    # Each j contributes at most one cut in the window since hi-lo < lam.
    assert hi-lo < lam
    cuts = {lo, hi}
    for j in range(5, k+1):
        a = (j*B-lo)//lam
        x = j*B-a*lam
        if lo < x < hi:
            assert 2 <= a <= j
            cuts.add(x)
    u = sorted(cuts)
    num = sum((y-x)*survive(k, lam, x+y) for x, y in zip(u, u[1:]))
    return F(num, B*(1 << k))


def directed(v, up=False, places=13):
    n = v*10**places
    x = -((-n.numerator)//n.denominator) if up else n.numerator//n.denominator
    return f"{x//10**places}.{x%10**places:0{places}d}"


def compute():
    l0, l1 = logs(3, 1)
    a0, a1 = logs(32, 31)
    b0, b1 = logs(32, 25)
    assert 0 < a0 < a1 < b0 < b1 < 2*B-l1
    assert (8*RHO**2-4)>0 and (8*RHO**2-4)**2 > 12
    mu0, mu1 = 1-F(l1, 2*B), 1-F(l0, 2*B)
    low = F(b0-a1, B)*F(7, 25)/(16*mu1)
    high = F(1)
    for k in DEPTHS:
        m = integral(k, l1, a1, b0)
        n = integral(k, l0, a0, b1)
        tail = F(b1-a0, B)*RHO**(k-4)/16
        low = max(low, (m-tail)/mu1)
        high = min(high, n/mu0)
        assert 0 < low <= high
        yield dict(depth=k, lower=directed(low), upper=directed(high, True),
                   pair_lower=directed(low**2), pair_upper=directed(high**2, True))
    assert high-low < F(1, 10**11)


def save_check(name, rows, write):
    p = HERE/name
    if write:
        with p.open("w", newline="", encoding="ascii") as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    with p.open(encoding="ascii", newline="") as f:
        assert list(csv.DictReader(f)) == [{k:str(v) for k,v in row.items()} for row in rows]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    data = list(compute())
    save_check("theta.csv", data, parser.parse_args().write)
    print("OK", len(data), data[-1])
