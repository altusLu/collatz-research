"""Long numerators, a tapered right endpoint and rational high-path prices."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import csv

from feedback import (LN2, LN3, constants, ceil, policy, solve)
from feedback_check import verify
from finite import result
from harmonic import data
from price import SETS as PRICES
from quadratic import SPECS, series
from suffix import improved

HERE = Path(__file__).resolve().parent
UNIT = 2**64
CASES = (
    (48, 14750, 100000, 10000000, 1000, 360, 112, 1000, 18, 5460),
    (53, 4750, 100000, 30000000, 2000, 427, 112, 1000, 18, 9552),
)


@cache
def options(root=HERE, specs=tuple(SPECS)):
    out = {}
    for m, start, steps, name in specs:
        if start-m < 1 or m < 15:
            continue
        table = series(root/name, m, start, steps)
        lead = start-m
        if lead in out:
            raise ValueError("Expected distinct differences k-d.")
        out[lead] = table
    return out


def price(bits):
    _, _, length, _ = PRICES[bits, 250]
    return 4+ceil(Q(3*length, 4)), 250


@cache
def section(bits, d, k, duration, u):
    assert 16 <= d < k <= 4096 and 1 <= duration
    top, radius = 2331+96*(bits-48), 2**bits
    small = short()
    knots = [i for i in small if i <= k-d+16]
    assert knots[0] == 17 and knots == sorted(knots)
    p = knots[-1]
    G = sum(small[i]*(1+LN3*(j-i)) for i, j in zip(knots, knots[1:]))
    G += small[p]*(1+LN2*(d-16)+LN3*(k-p))
    a = 1-Q(k, 3*radius)
    gamma = (2-a)/k + a*Q(d*(d+1), 2*duration*k**2)
    chi = u-Q(1, k)
    E = 3+LN2*(top+k)+(LN2+LN3)*k
    c = 1+G+chi*(1+LN2*k)+a*E/k
    assert chi >= 0 and gamma >= Q(1, k)
    return tuple(ceil(UNIT*t) for t in (c, gamma, chi))


@cache
def short():
    return {k: u for (m, k), u in data(HERE/"harmonic16.csv").items() if m == 16}


def choose(h, k, d0, duration, tables):
    # Choose using integers. This criterion is only used to locate a legal row.
    assert 16 <= d0 < k and duration > 0
    rows = []
    for j in range(2, h+1):
        avail = []
        d = d0+j-2
        for dif, table in tables.items():
            if dif > k-d0+h-j:
                continue
            t = min(d, next(reversed(table))[0])
            w = t+dif
            if (t, w) in table:
                u = table[t, w]
                score = u+Q(t*(t+1), 2*duration*w*w)
                avail.append((score, t, w, u))
        _, t, w, u = min(avail)
        assert 16 <= t <= d0+j-2 and t < w <= 4096
        assert 1 <= w-t <= k-d0+h-j
        rows.append((t, w, u))
    return rows


def package(bits, h, k, d0, duration, tables=None):
    tables = options() if tables is None else tables
    rows = choose(h, k, d0, duration, tables)
    fixed, rate = price(bits)
    top = policy(bits, h, 192)[0]
    assert top <= 2811 and 3**17 < 2**bits and 4096*10**9+4096 < 3*2**bits
    assert min(x for x, _, _ in rows) >= 16
    w = Q(ceil(improved(bits, h)*2**96), 2**96)
    vals = [section(bits, d, i, duration, u) for d, i, u in rows]
    c, gamma, chi = (Q(sum(v), UNIT) for v in zip(*vals))
    width = max(i for _, i, _ in rows)
    return (top, w, c, gamma, chi, fixed, rate, d0, width, h+duration), rows


def independent(bits, h, k, d0, duration, rows, tables):
    """Second summation of (1317), (1319) and the interval inclusions."""
    from feedback_check import data as files
    a, b = Q(69315, 100000), Q(1099, 1000)
    size = 2**bits
    top = {48: 2331, 53: 2811}[bits]
    assert 2 <= h < top and d0 >= 16 and len(rows) == h-1 and duration > 0
    costs = {r["k"]: Q(r["weighted"], 3**16 * 2**61)
             for r in files("harmonic16.csv")}
    scale = 2**88
    C = L = G = 0
    for j, (d, w, u) in enumerate(rows, 2):
        assert u == tables[w-d][d, w] and 16 <= d < w <= 4096
        assert 2-d0 <= j-d and j-d+w-1 < h+k-d0
        assert 1 <= w <= 4096 and w*u >= 1 and d*1000000001 <= 3*size
        m = max(i for i in costs if i <= w-d+16)
        small = costs[m]*(1+a*(d-16)+b*(w-m))
        while m > 17:
            p = max(i for i in costs if i < m)
            small += costs[p]*(1+b*(m-p))
            m = p
        assert m == 17
        drop = Q(3*size-w, 3*size*w)
        tau = Q(2, w)-drop+drop*Q(d*(d+1), 2*duration*w)
        eps = u-Q(1, w)
        intercept = (1+small+eps*(1+a*w)+drop*(3+a*top+(2*a+b)*w))
        C += -(-scale*intercept//1)
        L += -(-scale*eps//1)
        G += -(-scale*tau//1)
    last = PRICES[bits, 250][2]
    fixed = 4+(3*last+3)//4
    return (fixed, 250, d0, max(w for _, w, _ in rows), duration+h,
            Q(C, scale), a*Q(L, scale), Q(G, scale))


REFINED = (
    (48, 14390, 2350, 7000000, 500, 360, 112, 1000, 18, 5460),
    (53, 4630, 2830, 26000000, 800, 427, 112, 1000, 18, 9552),
)
FLOORS = {14390: 14350, 4630: 4623}


def obstruction(bits, h, k, lift, ppb, box=500):
    """Upper envelope of what (1226)-(1228) can *force* using a fixed (1321).

    This is a negative result about this inference rule only. The values S
    below are bounds on lower bounds, not upper estimates on the real S.
    """
    from bisect import bisect_right
    from math import isqrt
    from feedback import J, CUM, WIDTH, STEP, MAX

    top, w, c, gamma, chi, fixed, rate, first, width, offset = lift
    lag = max(top, h+k, offset)
    lo, end = top+first+1, MAX-lag-1
    assert 0 < box <= lag and w >= 0 and WIDTH == 647
    assert rate > 0 and fixed >= 0 and c > 0 and gamma > 0 and chi >= 0
    # q, Y and X in units of 1/10^6. Drop the safety margin and all
    # rounding against the proof. Round the coefficients DOWN.
    sq = 10**6
    cap = sq**2
    H = h+k-2
    C = int(c*H*cap)
    G = int(gamma*H*cap)
    B = int(chi*LN2*H*cap)
    W = int(w*cap)
    assert G > 0
    den = 3000*100000*2**bits
    # Round the required cost X down to one of these knots.
    scale = 256
    knots = [i*sq//scale for i in range(4*scale)]
    knots += [4*sq+i*sq//(scale//4) for i in range(3*scale)]
    knots += [sq << i for i in range(4, 14)]
    counts = {}
    bound, record = 40, []
    for u in range(lo, end+1, box):
        v = min(u+box-1, end)
        # The last N contributing to a previous lower bound available by v.
        j = (v-lag-lo)//box
        past = record[j][0] if j >= 0 else 40
        p = bisect_right(J, u)
        val = 2*100000+69315*STEP*p
        assert past*100000 < val
        cost = WIDTH*rate*(u*p-CUM[p])  # even allow zero fixed cost
        head = ppb*v*1000-(cost*(val-100000*past)*cap//den)
        q = price = 0
        if head > 0:
            q = isqrt(head-1)+1
            X = W*WIDTH*p//(3*q)
            price = knots[bisect_right(knots, X)-1]
            counts[price] = counts.get(price, 0)+(v-u+1)*q
        unit_price = price
        # At old 'bound', upper-bound max(Y-X*bound) over ANY subset of
        # blocks. Every positive q entails X >= its assigned price.
        total = need = 0
        for price, weight in sorted(counts.items()):
            total += weight
            need = max(need, total-price*bound)
        b = bisect_right(J, u+lag)
        const = C+B*STEP*b
        if need*need > bound*(const+G*bound):
            e = isqrt(const*const+4*G*need*need)
            bound = (e-const)//(2*G)+1
        assert need*need <= bound*(const+G*bound)
        assert 100000*bound < 2*100000+69315*STEP*b
        record.append((bound, q, unit_price))
        if head <= 0 and cost*(val-100000*bound)*cap >= ppb*u*1000*den:
            # Future zero demand: sum_i (n-J_i)_+/n is nondecreasing.
            break
    return record


def floor_check(bits, h, k, lift, ppb, report):
    """Analytic barrier and discrete obstruction with arbitrary subdivisions."""
    from feedback_check import verify_obstruction
    top, _, _, gamma, chi, _, rate, d, width, _ = lift
    assert top+d >= 2000 and width <= h+k-2 and gamma*(h+k-2) >= h-1
    eta = 1-Q(15849, 20000)
    slope = LN2*eta
    alpha = Q(647*rate, 6000*1024)*eta
    ratio = Q(3, 4)
    c = (h+k-2)*(gamma+chi/ratio)
    analytic = Q(27*1000, 2001)*alpha*(1-ratio)*ratio**4*slope**5*c**2
    assert 0 < analytic < (Q(ppb, 10**9)**3)*2**bits
    x, y = 0, ppb
    while y > x+1:
        m = (x+y)//2
        if Q(m, 10**9)**3*2**bits <= analytic:
            x = m
        else:
            y = m
    box = 500
    result = verify_obstruction(bits, h, k, lift, ppb, box,
                                obstruction(bits, h, k, lift, ppb, box))
    if report:
        print("Feedback obstruction only", bits, rate, x, ppb, *result)
    return x, ppb, *result


def check(case, report):
    *args, d0, duration = case
    bits, ppb, low, high, box, h, k, goal = args
    lift, rows = package(bits, h, k, d0, duration)
    trail = []
    ans = solve(args, nested=True, witness=trail, lift=lift)
    assert ans, case
    second = independent(bits, h, k, d0, duration, rows, options())
    assert second[:5] == lift[5:]
    assert second[5] <= lift[2] and second[6] <= lift[4]*LN2 and second[7] <= lift[3]
    checks = verify(ans, trail, nested=True, lift=second)
    limits = (0,)*6
    if ppb in FLOORS:
        assert 0 < FLOORS[ppb] < ppb
        limits = floor_check(bits, h, k, lift, FLOORS[ppb], report)
    ans.update(d0=d0, duration=duration, checks=checks)
    ans.update(zip(("analytic_ppb", "obstruction_ppb", "blocks", "cut", "cap", "peak_ppm"), limits))
    if report:
        print(bits, ppb, goal, ans["last"], checks, ans["T"], ans["required_strict"],
              sorted(Counter(w-d for d, w, u in rows).items()))
    return ans


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    assert __debug__ and CASES and REFINED and {r[1] for r in REFINED} == set(FLOORS)
    constants()
    result("long_window.csv", [check(case, args.report) for case in CASES+REFINED], args.write)
    print("Long-window bounds checked with both rational implementations.")


if __name__ == "__main__":
    main()
