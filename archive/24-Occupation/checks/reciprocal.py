"""Exact upper bound on the odd reciprocal sum of a distinct high segment."""
from fractions import Fraction as F
from math import comb
import argparse

END = 400
H = 16
A = sum(F(1, 16+r) for r in range(16) if r % 3 != 2)
THETA = F(966, 1000)
# Compare (1+sqrt(3))/(2 sqrt(2)) against THETA after two squarings.
assert 4*THETA**2-2 > 0 and (4*THETA**2-2)**2 > 3
assert END*2**30 <= 3*2**40


def blocks(k):
    """Sum the integer upper deficits for k=m-4 over odd parity words."""
    j = k-H
    v = [1]
    for _ in range(k):
        v.append(v[-1]*3)
    scale = 25*2**30
    a1 = (2**30-1)*2**j
    by_b = [a1*(v[b]+3*2**H) for b in range(H+1)]
    weights = [comb(H,b) for b in range(H+1)]
    total = 0
    h = 1
    for a in range(1, j+1):
        if scale*v[a+H] > by_b[0]:
            total += h*sum(
                weights[b]*max(0, scale*v[a+b]-by_b[b])*v[k-a-b]
                for b in range(H+1))
        h = h*(j-a)//a
    return F(total, scale*6**k)


def bounds():
    tail = 3*THETA**END/(1-THETA)
    series = tail
    results = {}
    for k in reversed(range(36, END)):
        series += blocks(k)
        p = k+4
        if p in (40, 48):
            # At most k terminal times in rank m, one non-unit and
            # a final run of even targets not charged to a later odd target.
            boundary = F(2*(p-3)+2, 2**p)
            results[p] = (A*series+boundary)*F(25,17)
    return results


def up(x):
    digits = 10**10
    t = (digits*x.numerator+x.denominator-1)//x.denominator
    return f"{t//digits}.{t%digits:010d}"


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser=argparse.ArgumentParser()
    parser.parse_args()
    values=bounds()
    for p in sorted(values):
        print("p =",p,"odd reciprocals <=",up(values[p]),"log correction <=",up(values[p]/3))
    assert values[40]<F(1098,1000)
    assert values[48]<F(778,1000)
