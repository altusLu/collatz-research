"""Cumulative arrival certificates for the FULL energy. Integer and rational arithmetic."""
import argparse
from collections import deque
from fractions import Fraction as F
from functools import cache
from itertools import accumulate
from math import isqrt
from pathlib import Path
from bisect import bisect_right

from finite import result
from harmonic import data
from span import constants as old_constants
from span_check import radii

HERE = Path(__file__).resolve().parent
MAX, SAFE, STEP = 2**26, 200, 1024
WIDTH = (10000*(STEP+1)+15848)//15849
D, BASE, SQ, TICK = 19, 10**9, 10**6, 10**12
LN2, LN3 = F(69315, 100000), F(1099, 1000)
ERR = F(1, 2**20)
MARGIN = 2**10


def ceil(x):
    return -(int(-x//1))


@cache
def delay(m):
    if m <= SAFE:
        return 0
    e = isqrt(42*m)+1
    v = 15849*max(0, m//2-e)//10000
    if v > SAFE:
        return m+1+delay(v-1)
    b = m-SAFE
    return b+15849*max(0, b//2-e)//10000


J = tuple(delay(i) for i in range(0, MAX, STEP))
CUM = (0, *accumulate(J))


def level(t):
    assert 0 <= t < MAX
    i = bisect_right(J, t)
    assert J[i-1] <= t < J[i]
    return STEP*i


def constants():
    old_constants()
    assert len(J) == 2**16 and J[0] == 0 and J[-1] > MAX
    assert all(a <= b for a, b in zip(J, J[1:]))
    assert delay(1000000) == 4435259 and delay(100000) >= 370000
    term = tot = F(1)
    for i in range(1, 201):
        term *= F(84, i)
        tot += term
    assert F(MAX**2*(MAX+1)*(2*MAX+7), 18)/tot < ERR
    assert 2**D*ERR <= 1 and 3**(D+1) < 2**48
    assert F(MAX, 3*2**48)+F(2811, 3*2**16) < F(1, 2)
    assert F(2*256, 2**19) <= F(1, MARGIN)
    assert ERR*2 == F(1, 2**19)
    # Exact lower endpoints for the count of possible odd-count values.
    assert 15849*(WIDTH-1) < (STEP+1)*10000 <= WIDTH*15849
    # Validate the recursion also by visiting the record heights in order.
    for v, claimed in enumerate(J):
        m, total = STEP*v, 0
        while m > SAFE:
            z = isqrt(m*42)
            a = (m-2-2*z)//2
            r = (15849*a)//10000
            if r <= SAFE:
                total += m-SAFE+max(0, 15849*(a-SAFE//2)//10000)
                break
            total += 1+m
            m = r-1
        assert total == claimed


@cache
def curve():
    return data(HERE/"harmonic19.csv")


@cache
def policy(bits, h, k):
    assert bits in (48, 53) and 64 <= k <= 640
    if bits == 53:
        assert all((HERE/name).exists() for name in ("dual.csv", "dual_count.csv"))
    R, top = 2**bits, 2331+96*(bits-48)
    assert 2 <= h < top
    safe = radii()
    assert 2**16 <= min(safe[h+1:top+1]) <= max(safe[h+1:top+1]) <= R
    w = sum(F(j-h-1, safe[j]) for j in range(h+2, top+1))
    u = curve()
    knots = [i for m, i in u if m == D and i <= k]
    assert knots[-1] == k and knots[0] == D+1 and knots == sorted(knots)
    alpha = (k-D)*(1-F(k, 3*R))/k**2
    gamma = F(2, k)-alpha
    c = 1+alpha*(3+LN2*(top+k)+(LN2+LN3)*k)
    c += sum(u[D, i]*(1+LN3*(j-i)) for i, j in zip(knots, knots[1:]))
    chi = u[D, k]-F(1, k)
    assert gamma > 0 and chi >= 0 and c >= 1
    return top, w, c, gamma, chi


@cache
def nested_policy(bits, h, k):
    from collections import Counter
    from suffix import improved
    assert 64 <= k <= 640
    weights = Counter(min(640, 64*((k+h-j)//64)) for j in range(2, h+1))
    c = gamma = chi = F(0)
    for width, count in weights.items():
        top, _, v, a, b = policy(bits, h, width)
        c += count*(v+b*(1+LN2*width))
        gamma += count*a
        chi += count*b
    w = improved(bits, h)
    return top, F(ceil(w*2**96), 2**96), c, gamma, chi


def solve(case, audit=False, report=False, witness=None, nested=False, lift=None):
    bits, ppb, start, last, box, h, k, goal = case
    fixed, rate, first_d, width, offset = 672, 457, D, 640 if nested else k, 0
    if lift is not None:
        assert nested
        top, w, c, gamma, chi, fixed, rate, first_d, width, offset = lift
    elif nested:
        top, w, c, gamma, chi = nested_policy(bits, h, k)
    else:
        top, w, c, gamma, chi = policy(bits, h, k)
        c += chi*(1+LN2*k)
    R = 2**bits
    lag = max(h+k, top, offset)
    assert top+first_d < start <= last < MAX-128 and last+lag < MAX
    assert 0 < ppb <= BASE and ppb*last <= BASE*256**2
    assert level(start)*F(69, 100) > LN3*width
    # The high vector error is at most 2^-19, including its infinite tail.
    assert box > 0 and goal >= 1
    active = deque()
    lower = price = max_q = demand = best = 0
    H = (h+k-2)*(1 if nested else h-1)
    slope = ceil(gamma*TICK)
    for left in range(start, last+1, box):
        right = min(last, left+box-1)
        while active and active[0][0] <= left:
            lower = max(lower, active.popleft()[1])
        M = level(right)
        cnt = M//STEP
        # Caps in units 1/3000, 1/3 and 1/100000.
        A = WIDTH*(1000*fixed*cnt+rate*(right*cnt-CUM[cnt]))
        P = WIDTH*cnt
        rest = 69315*M+100000*(2-lower)
        assert rest >= 0
        loss = 3000*100000*R
        cut = (ppb*left*(SQ*SQ//BASE)-SQ*SQ//MARGIN
               -(SQ*SQ*A*rest+loss-1)//loss)
        q = isqrt(max(0, cut))
        if not q:
            continue
        if witness is not None:
            witness.append([left, right, lower, q, 0])
        if audit:
            test = F(ppb*left, BASE)-F(1, MARGIN)-F(A, 3000*R)*(2+LN2*M-lower)
            assert F(q, SQ)**2 <= test < F(q+1, SQ)**2
            assert J[cnt-1] <= right < J[cnt]
        demand += (right+1-left)*q
        max_q = max(max_q, q)
        price = max(price, ceil(w*P*SQ*TICK/(3*q)))
        due = (demand-(goal-1)*max_q)*(TICK//SQ)
        if due <= 0:
            continue
        T = right+lag
        m0 = level(T)
        high = 2+LN2*m0
        b0 = c+chi*LN2*m0
        flat = ceil(TICK*b0)
        def needs(z):
            rem = due-price*z
            return rem > 0 and rem**2*BASE**2 > (BASE+1)**2*H*z*(flat+slope*z)*TICK
        lo, hi = 0, ceil(high)
        contradiction = needs(hi)
        if contradiction:
            lo = hi
        else:
            while hi-lo > 1:
                mid = (hi+lo)//2
                if needs(mid):
                    lo = mid
                else:
                    hi = mid
        assert needs(lo) and (contradiction or not needs(lo+1))
        if witness is not None:
            witness[-1][-1] = lo
        if audit:
            rem = F(demand-(goal-1)*max_q, SQ)-F(price*lo, TICK)
            assert rem > 0 and rem**2 > F(BASE+1, BASE)**2*H*lo*(b0+gamma*lo)
        best = max(best, lo)
        if report and (right % 500000 >= 500000-box or contradiction):
            print(bits, ppb, right, "earlier", lower, "force", lo, "cap", ceil(high))
        if contradiction:
            return dict(bits=bits, ppb=ppb, first=start, last=right, box=box, h=h, k=k,
                        good=goal, T=T, required_strict=lo, mass_upper=ceil(high),
                        feedback=lower, demand=demand, peak=max_q, price=price)
        active.append((T, lo))
    return None


CASES = (
    (48, 35000, 100000, 5000000, 2000, 424, 320, 1),
    (48, 37000, 100000, 4000000, 2000, 417, 384, 5000),
    (48, 40000, 100000, 3600000, 2000, 417, 384, 50000),
    (48, 50000, 100000, 3300000, 2000, 408, 384, 235000),
    (48, 75000, 100000, 4200000, 2000, 408, 384, 870000),
    (48, 100000, 100000, 5500000, 2000, 408, 320, 1540000),
)


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--write", action="store_true")
    arg.add_argument("--report", action="store_true")
    opts = arg.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    constants()
    table = []
    for case in CASES:
        row = solve(case, audit=True, report=opts.report)
        assert row, case
        table.append(row)
    result("feedback.csv", table, opts.write)
    print("Verified", len(table), "layer-count certificates by cumulative lower bounds.")


if __name__ == "__main__":
    main()
