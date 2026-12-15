"""Effective existence and count of layers with small (221), all tails included.

All comparisons in the certificates use integers or fractions. No iteration to
the (unspecified) witness n is required.  Run without -O.
"""
import argparse
from bisect import bisect_right
import csv
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate
from math import gcd, isqrt
from pathlib import Path

from cycles import ln_interval
from finite import result
from harmonic import data

HERE = Path(__file__).resolve().parent
MAX = 2**26
BLOCK = 8192
SAFE = 200
STEPS = 14
TRUNC = 2**40
LN2 = F(69315, 10**5)
LN3 = F(1099, 1000)
LAM = F(15849, 10000)
SCALE = 10**9
BOX = 1000


def up(x):
    return -(-x.numerator//x.denominator)


def root_down(x):
    return isqrt(x.numerator*SCALE**2//x.denominator)


def root_up(x):
    return root_down(x)+1


def constants():
    a, b = ln_interval(2)
    c, d = ln_interval(3)
    assert b < LN2 and d < LN3 and LAM < c/b < d/a < F(8, 5)
    assert LN2 < F(7, 10)
    # Angle of successive odd inputs modulo one.
    q, p = 665, 1054
    assert gcd(p, q) == 1
    eta = F(1, 10000)
    assert abs(q*c/b-p)+q/(3*2**32*a) < eta and abs(q*d/a-p)+q/(3*2**32*a) < eta
    z = a/q
    assert 1/((1-2*eta*b)*2*q*(z-z*z/2)) < F(722, 1000)
    assert F(722, 1000) < F(457, 1000)*LAM
    assert F(722, 1000)+q+F(3, 2)+F(MAX*2**53, 2**SAFE)+3 < 672
    assert F(MAX, 3*2**32) < a
    # Calendar of full binary blocks and exceptional weight.
    assert MAX % BLOCK == 0 and MAX//BLOCK == 8192
    assert MAX + (F(8, 5)-1)*MAX/(1-F(8, 10)) <= 2**28
    assert (2**28+2)*STEPS*(MAX//BLOCK)*(F(1, 2**115)+F(MAX, 4*2**144)) < F(1, 2**66)
    assert 5*(MAX+1) <= 2**31
    # Discarded vectors are bounded before taking the energy.
    assert 2**128 > MAX*(MAX+1)*(MAX+3)  # crude check of sizes
    eps = F(1, TRUNC)
    assert (MAX+1)*(MAX+3)*(1+MAX*LN2)/(3*2**SAFE) < (eps/4)**2
    assert F(2, 2**128) < (eps/4)**2 and F(1, 2**66) < eps/4
    assert 2*eps*isqrt(MAX) <= F(1, 2**24)
    assert 2**19 < 2**32 and 3**19 < 2**48
    assert F(2**12, 2**48) < F(1, 2**35)
    assert (F(3, 2)**19) < 2**12


def schedule(m, trace=None):
    # Starting height m or more. Each transfer uses a NEW full interval bound.
    k, cost = max(0, m-SAFE), 0
    j = 0
    for i in range(STEPS):
        if not k:
            break
        assert 0 < k <= MAX
        d = cost+144
        e = isqrt(35*k*(cost+115)//100)+1
        assert 100*e*e >= 35*k*(cost+115)
        low = max(0, k//2-e)
        v = 15849*low//10000
        assert 0 <= v <= F(8, 10)*k
        if trace is not None:
            trace.append((i, k, cost, d, e, low, v))
        j += k
        if v <= d:
            j += v  # no new trit or parity constraint at this last short step
            break
        cost += d+31
        k = v
    assert 0 <= j <= 5*max(0, m-SAFE)
    return j


TIME = [schedule(j*BLOCK) for j in range(MAX//BLOCK)]
SUM = [0]+list(accumulate(TIME))
assert sorted(TIME) == TIME and TIME[0] == 0 and TIME[-1] >= MAX
COUNTS = up(F(BLOCK+1, 1)/LAM)


def active(n):
    k = bisect_right(TIME, n)
    assert TIME[k-1] <= n < TIME[k]
    return k


def height(n):
    return active(n)*BLOCK


def height_cost(n):
    # A(n)/R bounds every relevant high target coordinate.
    k = active(n)
    return F(COUNTS*(672000*k+457*(n*k-SUM[k])), 3000)


def first_unsafe():
    # Reconstruct the least source at each H height, then take a suffix minimum.
    least = {}
    with (HERE/"histogram.csv").open("r", newline="", encoding="ascii") as f:
        for row in csv.DictReader(f):
            j = int(row["h"])
            least[j] = min(least.get(j, 2**42), int(row["least"]))
    assert max(least) == 966
    v = [2**42]*967
    for j in range(966, 0, -1):
        v[j] = min(v[j+1] if j < 966 else 2**42, least.get(j, 2**42+1)-1)
    return v


UNSAFE = first_unsafe()


@lru_cache(maxsize=None)
def radii(bits, h):
    assert bits in (48, 53)
    if bits == 53:
        assert (HERE/"dual.csv").exists() and (HERE/"dual_count.csv").exists()
    upper = 2331+(bits-48)*96
    assert 700 <= h <= upper
    spans = {42:966, 43:998}
    spans.update({k:1691+128*(k-43) for k in range(44, 49)})
    spans.update({k:2331+96*(k-48) for k in range(49, bits+1)})
    w = F(0)
    for j in range(h+1, upper+1):
        radius = UNSAFE[j] if j <= 966 else 2**max(k for k, t in spans.items() if t < j)
        assert 2**32 <= radius < 2**bits
        w += F(1, radius)
    return upper, F(up(w*2**100), 2**100)


@lru_cache(maxsize=None)
def harmonic_bound(m, k):
    return data(HERE/("harmonic%d.csv" % m))[m, k]


def budgets(bits, h, end, m, k):
    u = harmonic_bound(m, k)
    upper, weight = radii(bits, h)
    t = end+upper+k+m+2
    assert end <= MAX-128 and t < MAX
    count = height(t)
    mass = 2+LN2*count
    dual = 3+LN3*k+u*LN2*count
    assert 2 <= m <= 19 and k > m and LN3*k < LN2*count
    assert (1+F(1, 10**9))*(1-F(1, 2**35)) > 1
    main = F(root_up(mass*dual*(h+k-2)*(h-1)), SCALE)*(1+F(1, 10**9))
    return count, mass, dual, main, weight

def lower_blocks(bits, start, end, r, box=BOX):
    assert 10000 <= start <= end and 0 < r <= 1
    total = peak = 0
    coeff = F(0)
    for a in range(start, end+1, box):
        b = min(end, a+box-1)
        cap = height_cost(b)
        loss = cap*LN2*height(b)/2**bits
        remain = r*a-F(1, 2**24)-loss
        if remain <= 0:
            continue
        q = root_down(remain)
        assert F(q, SCALE)**2 <= remain < F(q+1, SCALE)**2
        if not q:
            continue
        total += (b+1-a)*q
        peak = max(peak, q)
        coeff = max(coeff, cap*SCALE/q)
    return F(total, SCALE), F(peak, SCALE), coeff


def verify(case, save=True, echo=False):
    bits, start, end, h, m, k, billion = case
    count, mass, dual, main, weight = budgets(bits, h, end, m, k)
    total, peak, coeff = lower_blocks(bits, start, end, F(billion, SCALE))
    assert peak > 0
    middle = mass*weight*coeff
    hits = max(0, (total-main-middle)//peak)
    assert hits <= end-start+1
    if echo:
        print(*case, "min_good", hits, "scaled", up(main), up(middle), total//1)
    if save:
        assert hits > 0
    return dict(bits=bits, first=start, last=end, h=h, m=m, k=k, billion=billion,
                height=count, mass_upper=up(mass), reciprocal_upper=up(dual),
                initial_upper=up(main), middle_upper=up(middle), demand_lower=total//1,
                peak_upper=up(peak), min_good=hits)


CASES = (
    (48, 100000, 3700000, 767, 16, 320, 200000),
    (48, 100000, 3700000, 767, 16, 320, 210000),
    (48, 100000, 4400000, 842, 16, 384, 300000),
    (48, 100000, 4400000, 842, 16, 384, 250000),
)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true")
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    constants()
    if a.report:
        sample = []
        print("schedule", schedule(2**20, sample), sample)
    rows = [verify(case, echo=a.report) for case in CASES]
    result("span.csv", rows, a.write)
    print("Verified", len(rows), "finite layer-count bounds, with all high targets.")


if __name__ == "__main__":
    main()
