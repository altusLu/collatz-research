"""Second implementation of the inequalities in an arrival-count witness.

No fixed-point root search is trusted here. Each claimed number is substituted
in the rational inequalities directly, without calling any feedback routine.
"""
from csv import DictReader
from fractions import Fraction as Q
from functools import cache
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def data(name):
    with (HERE/name).open(encoding="ascii", newline="") as f:
        for row in DictReader(f):
            yield {k: int(v) for k, v in row.items()}


@cache
def envelope():
    a = [2**42+1 for _ in range(967)]
    for row in data("histogram.csv"):
        s = row["h"]
        a[s] = min(a[s], row["least"])
    a[42] = min(a[42], 2**42)
    vals = [0]*967
    m = 2**42+1
    for s in range(966, -1, -1):
        m = min(m, a[s])
        vals[s] = m-1
    # Strict residual-time comparison. A bound through t protects s=t+1.
    vals += [2**42]*32+[2**43]*(1691-998)
    for k in range(43, 48):
        vals.extend([2**k]*128)
    assert len(vals) == 2332
    for k in range(48, 53):
        vals.extend([2**k]*96)
    assert len(vals) == 2812
    return vals


@cache
def clock(rank):
    m = rank*1024
    t = 0
    while m > 200:
        # Compare each root against the first strictly larger square.
        e = isqrt(42*m)+1
        assert (e-1)**2 <= 42*m < e**2
        bound = (15849*(m//2-e))//10000
        if bound < 201:
            return t+m-200+max(0, 15849*(m//2-100-e)//10000)
        t += m+1
        m = bound-1
    return t


def nested_constants(h, K, H, R, a, b, table):
    lengths = [max(i for i in range(64, 641, 64) if i <= K+j) for j in range(h-1)]
    intercept = grad = charge = Q(0)
    for k in set(lengths):
        m = lengths.count(k)
        keys = sorted([i for i in table if i <= k])
        initial = 1+sum(table[i]*(1+b*(j-i)) for i, j in zip(keys, keys[1:]))
        u = table[k]-Q(1, k)
        v = Q((k-19)*(3*R-k), 3*R*k*k)
        intercept += m*(initial+u*(1+a*k)+v*(3+a*H+(2*a+b)*k))
        grad += m*u*a
        charge += m*(Q(2, k)-v)
    return intercept, grad, charge


def trajectory_cost(h, H, limits):
    maxima = {r["index"]: r["peak"] for r in suffix_rows()}
    q = 2**104
    # A separate sweep of the suffix sum, replacing only the first 966 layers.
    total = seen = long_tail = 0
    for j in range(H-1, h, -1):
        if j >= 966:
            long_tail += -(-q//limits[j+1])
            total += long_tail
        else:
            seen += -(-q//limits[j+1])
            total += long_tail+min(seen, maxima[j]*2**48)
    return Q(total, q)


def suffix_rows():
    with (HERE/"suffix38.csv").open(encoding="ascii", newline="") as stream:
        for row in DictReader(stream):
            if row["kind"] == "tail":
                yield {k: int(v) for k, v in row.items() if k != "kind"}


def verify(row, witness, nested=False, lift=None):
    d = 19
    first, last, bits = row["first"], row["last"], row["bits"]
    goal, h, K = row["good"], row["h"], row["k"]
    r = Q(row["ppb"], 10**9)
    H, R = 2331+96*(bits-48), 2**bits
    fixed, rate, offset, width = 672, 457, 0, (640 if nested else K)
    if lift is not None:
        assert nested
        fixed, rate, d, width, offset, const, slope, actual = lift
    assert bits in (48, 53) and 1 <= goal <= last-first+1
    assert H+d < first <= last and last+max(H, h+K, offset) < 2**26 and last*r <= 256**2
    assert 2 <= h < H and 64 <= K <= (4096 if lift else 640)
    a = Q(69315, 100000)
    b = Q(1099, 1000)
    limits = envelope()
    assert min(limits[h+1:H+1]) >= 2**16
    # Reverse the order of the two sums in C_j. Pay 2^-104 per radius.
    q104 = 2**104
    sum_inv = tri = 0
    for j in range(H, h, -1):
        tri += sum_inv
        sum_inv += -(-q104//limits[j])
    cost = Q(tri, q104)
    rows = list(data("harmonic19.csv"))
    knots = [(x["k"], Q(x["weighted"], 3**19*2**67)) for x in rows if x["k"] <= K]
    if not lift:
        assert knots[0][0] == d+1 and knots[-1][0] == K and knots == sorted(knots)
    short = sum(u*(1+b*(j-i)) for (i, u), (j, v) in zip(knots, knots[1:]))
    discount = Q(K-d, K*K)*(1-Q(K, 3*R))
    allowance = 3+a*(H+K)+(a+b)*K
    if nested:
        cost = trajectory_cost(h, H, limits)
        all_u = {o["k"]: Q(o["weighted"], 3**19*2**67) for o in rows}
        if not lift:
            const, slope, actual = nested_constants(h, K, H, R, a, b, all_u)
    # Independently consume only the forced earlier masses valid at 'left'.
    queue = []
    z = p = prefix = 0
    charged = 0
    total = peak = ratio = Q(0)
    previous = first-1
    for line, (left, right, used, q_num, z_next) in enumerate(witness):
        assert previous < left <= right <= last
        while queue and queue[0][0] <= left:
            z = max(z, queue.pop(0)[1])
        assert 0 <= used <= z
        while clock(p) <= right:
            prefix += clock(p)
            p += 1
        assert 0 < p < 65536 and clock(p) > right >= clock(p-1)
        oh = Q(647*p, 3)
        cap = oh*(fixed+Q(rate, 1000)*(right-Q(prefix, p)))
        q = Q(q_num, 10**6)
        assert q > 0 and q*q+Q(1, 1024)+cap*(2+1024*p*a-used)/R <= r*left
        ratio = max(ratio, oh/q)
        peak = max(peak, q)
        total += q*(right-left+1)
        previous = right
        if not z_next:
            continue
        T = right+max(H, h+K, offset)
        k = p
        while clock(k) <= T:
            k += 1
        assert k < 65536 and 1024*k*Q(69, 100) > K*b
        high = 2+1024*k*a
        lhs = total-(goal-1)*peak-cost*ratio*z_next
        if nested:
            assert 1024*k*Q(69, 100) > width*b
            B = const+slope*(1024*k)+actual*z_next
            rhs2 = Q(1000000001, 1000000000)**2*(h+K-2)*z_next*B
        else:
            variation = (knots[-1][1]-Q(1, K))*(1+a*(1024*k+K))
            # Retain the exact alpha, not the stored upper affine coefficients.
            B = 1+short+variation+2*Q(z_next, K)+discount*(allowance-z_next)
            rhs2 = Q(1000000001, 1000000000)**2*(h+K-2)*(h-1)*z_next*B
        assert B > 0 and lhs > 0 and lhs*lhs > rhs2
        charged += 1
        if high <= z_next:
            assert right == last and line+1 == len(witness)
            assert z_next == row["required_strict"] and T == row["T"]
            assert max(peak, 0)*10**6 == row["peak"] and total*10**6 == row["demand"]
            assert z_next == row["mass_upper"] and z_next-1 < high
            return charged
        queue.append((T, z_next))
    raise AssertionError("No contradiction from the supplied witness.")


def verify_obstruction(bits, h, k, lift, ppb, box, proof):
    """Substitute the proposed ceilings into the inequalities, backwards in X.

    No calls to feedback, no reliance on the search's binning, integer
    quadratic roots, Q approximations or lists of record times.
    """
    from bisect import bisect_left
    from collections import deque
    top, w, c, gamma, chi, fixed, rate, d, _, offset = lift
    lag = max(top, h+k, offset)
    assert 1 <= box <= lag and proof and fixed >= 0 and rate > 0
    assert w >= 0 and c > 0 and gamma > 0 and chi >= 0
    r, unit, R = Q(ppb, 10**9), 10**6, 2**bits
    a, m, length = Q(69315, 100000), 1 << 26, h+k-2
    speed = Q(647*rate, 3000*R)
    # Bounds in the early maximum compare to all later times as well.
    previous = past = 40
    pending = deque()
    total = p = s = delay_sum = peak = 0
    keys, weights = [], {}
    last = top+d
    for bound, q, price in proof:
        assert all(type(t) is int and t >= 0 for t in (bound, q, price))
        u = last+1
        v = min(u+box-1, m-lag-1)
        assert u <= v and previous <= bound
        while pending and pending[0][0] <= v:
            past = pending.popleft()[1]
        while clock(p) <= u:
            delay_sum += clock(p)
            p += 1
        while clock(s) <= u+lag:
            s += 1
        M = 1024*s
        upper = 2+a*M
        assert past < 2+a*1024*p and bound < upper
        peak = max(peak, int(10**6*bound/upper))
        # Allow every starting position, no safety margin, no lost best rows
        # and even free fixed cost in A. Never round in favor of the barrier.
        cost = speed*(p*u-delay_sum)
        assert Q(q*q, unit**2) >= r*v-cost*(2+a*1024*p-past)
        if q:
            assert Q(price*q, unit**2) <= w*Q(647*p, 3)
            if price not in weights:
                keys.insert(bisect_left(keys, price), price)
                weights[price] = 0
            count = (v-u+1)*q
            weights[price] += count
            total += count
        else:
            assert not price
        # At the proposed cap test EVERY possible nonempty set of demands:
        # a maximum charge selects a prefix of the sorted buckets.
        allowed = isqrt((length*bound*(c+chi*a*M+gamma*bound)*unit**2)//1)
        remaining = total
        for x in reversed(keys):
            if remaining <= allowed:
                break
            assert remaining-x*bound <= allowed
            remaining -= weights[x]
        pending.append((u+lag, bound))
        last, previous = v, bound
    # Otherwise certify the entire remaining range in one step.
    if last+lag < m-1:
        assert not q and r*u <= cost*(2+a*1024*p-bound)
    return len(proof), last, previous, peak


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    from feedback import solve
    for row in data("feedback.csv"):
        case = tuple(row[name] for name in ("bits", "ppb", "first", "last", "box", "h", "k", "good"))
        trail = []
        assert solve(case, witness=trail) == row
        n = verify(row, trail)
        # A demand altered by an integer cannot pass the rational comparison.
        bad = [trail[0].copy(), *trail[1:]]
        bad[0][3] += 10**9
        try:
            verify(row, bad)
        except AssertionError:
            pass
        else:
            raise AssertionError("Inflated demand accepted.")
        print(row["bits"], row["ppb"], n, "forced bounds checked independently.")


if __name__ == "__main__":
    main()
