"""Independent cross-check for (1193)--(1207). No import of span or its kernels."""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from functools import cache
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
S = 10**9
B = 8192
A = 69315
C = 100000
L = (10000*(B+1)+15848)//15849
EPS = 1 << 24


def rows(file):
    with (HERE/file).open("r", encoding="ascii", newline="") as f:
        for r in DictReader(f):
            yield {k: int(v) for k, v in r.items()}


def ceil(x):
    return -(int((-x)//1))


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def tiny():
    # Generate complete time layers by inverse images of 4.
    tree = [[1], [2], [4]]
    for _ in range(20):
        prev = tree[-1]
        tree.append([2*x for x in prev]+[(2*x-1)//3 for x in prev if x%3 == 2])
    assert sum(map(len, tree)) == len(set().union(*tree))
    for t, group in enumerate(tree):
        for x in group:
            for _ in range(t):
                assert x != 1
                x = step(x)
            assert x == 1
    ht = [sum(Fraction(1, x) for x in g) for g in tree]
    for s in range(10, 18):
        records = []
        for y in tree[s]:
            by_time = [[(y, 1)]]
            for _ in range(5):
                prev = by_time[-1]
                by_time.append([(2*x, a) for x, a in prev]+[
                    ((2*x-1)//3, 3*a) for x, a in prev if x%3 == 2])
            f = [Fraction(sum(a for x, a in g), 2**i) for i, g in enumerate(by_time)]
            p = [sum(Fraction(1, x) for x, a in g) for g in by_time]
            assert all(b <= y*v for b, v in zip(f, p))
            records.append((y, f, p))
        for t in range(6):
            assert sum(p[t] for y, f, p in records) == ht[s+t]
        for d in range(1, 5):
            radius = min(tree[s])-1
            if radius < 3**d:
                continue
            inv = sum(f[d]**2 / (y*sum(f)) for y, f, p in records)
            assert ht[s+d]**2*(1-Fraction(3, 2)**d/radius)**2 <= inv*sum(ht[s:s+6])
    assert step(1) == 2 and step(2) == 1
    # H=1 would wrongly include the earlier hit at x=1.
    assert sum(Fraction(1, x) for x in (1, 4)) > ht[2]


def calendar(m):
    # Solve the recurrence for the loss in the exponent explicitly.
    k, h = m-200, 0
    for i in range(14):
        if k < 1:
            break
        h += k
        c = 175*((1 << i)-1)
        e = isqrt(35*k*(c+115))//10+1
        assert 100*(e-1)**2 <= 35*k*(c+115) < 100*e**2
        k = max(0, 15849*((k>>1)-e)//10000)
        if k <= c+144:
            return h+k
    return h


TIME = tuple(calendar(m) for m in range(0, 1 << 26, B))
assert TIME[128] == 3896375 and TIME[-1] >= 2**26
assert TIME[0] == 0 and all(a <= b for a, b in zip(TIME, TIME[1:]))


@cache
def radii():
    # A fixed maximum for each binary magnitude.  Do not use suffix minima.
    records = list(rows("histogram.csv"))
    assert sum(r['count'] for r in records) == 2**42-1
    levels = {966: 2**42, 998: 2**43}
    levels.update({1691+128*j: 2**(43+j) for j in range(1, 6)})
    levels.update({2331+96*j: 2**(48+j) for j in range(1, 6)})
    first = defaultdict(lambda: 2**42+1)
    for r in records:
        first[r["h"]] = min(first[r["h"]], r["least"])
    first[42] = min(first[42], 2**42)
    assert max(first) == 966 and 966 in first
    return [min(x for t, x in first.items() if t >= s)-1 if s <= 966 else
            max(x for t, x in levels.items() if t < s) for s in range(2812)]


def check(bits, first, last, h, m, k, billion, height, mass_upper, reciprocal_upper,
          initial_upper, middle_upper, demand_lower, peak_upper, min_good):
    assert bits in (48, 53)
    if bits > 48:
        assert all((HERE/name).is_file() for name in ("dual.csv", "dual_count.csv"))
    H = 2331+96*(bits-48)
    assert 2 <= m <= 19 and m < k and H+m < first <= last <= 2**26-128
    times = [x for x in TIME if x <= last+H+k+m+2]
    assert 0 < len(times) < len(TIME) and len(times)*B == height
    assert 1099*k*100 < A*height and 3**m <= 2**bits
    low = radii()[h+1:H+1]
    assert len(low) == H-h and all(2**32 <= z < 2**bits for z in low)
    W = Fraction(ceil(sum(Fraction(2**100, x) for x in low)), 2**100)
    U = [r['weighted'] for r in rows(f"harmonic{m}.csv") if (r['m'], r['k']) == (m, k)]
    num, = U
    U = Fraction(num, 2**29 * 12**m)
    mass = 2+Fraction(A*height, C)
    budget = 3+Fraction(1099*k, 1000)+(mass-2)*U
    square = mass*budget*(k+h-2)*(h-1)
    z = isqrt((S*S*square)//1)+1
    assert (z-1)**2 <= S*S*square < z*z
    bond = Fraction(z*(S+1), S*S)
    assert (ceil(mass), ceil(budget), ceil(bond)) == (mass_upper, reciprocal_upper, initial_upper)
    # Integrate the piecewise-linear cap by event times, all fixed-point.
    total = largest = j = accum = 0
    now = 0
    cost, base = 0, 1
    for left in range(first, last+1, 1000):
        right = min(left+999, last)
        while TIME[j] <= right:
            accum += (TIME[j]-now)*457*j+672000
            now = TIME[j]
            j += 1
        cap = (accum+457*(right-now)*j)*L
        den = 3000*C*(1 << bits)
        # q is in billionths, cap is 3000 times A(right).
        num = left*billion*den*S-S*S*(den//EPS + cap*A*j*B)
        if num <= 0:
            continue
        q = isqrt(num//den)
        assert den*q*q <= num < den*(q+1)**2
        if q == 0:
            continue
        total += q*(right+1-left)
        largest = max(largest, q)
        if cap*base > q*cost:
            cost, base = cap, q
    assert total//S == demand_lower and (largest+S-1)//S == peak_upper
    mid = W*mass*Fraction(cost*S, 3000*base)
    assert ceil(mid) == middle_upper
    surplus = total-(bond+mid)*S
    assert 0 < min_good*largest <= surplus < (min_good+1)*largest
    return min_good


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    tiny()
    tested = list(rows("span.csv"))
    values = [check(**r) for r in tested]
    assert values[:4] == [20034, 131700, 881247, 493730]
    print("Verified independent time windows, caps and integer lower counts:", *values)


if __name__ == "__main__":
    main()
