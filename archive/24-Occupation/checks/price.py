"""Audit the all-prefix high-segment certificates, with optional full replay."""
import argparse
import csv
from array import array
from collections import Counter
from functools import cache
from hashlib import sha256
from tempfile import TemporaryDirectory
from pathlib import Path
from records import file_check

HERE = Path(__file__).resolve().parent
Q = 1 << 24
FIELDS = "bits rate j fork cost empty leaf drop done first".split()
SETS = {(32, 385): (24513, 10492, 52, 4548275067),
        (48, 250): (26415022948, 19567579786, 185, 337250743540731),
        (53, 250): (356735401850, 265063593054, 213, 17154674791346337)}


def ceildiv(a, b):
    return -(-a//b)


def cut(j, a):
    return min(8*Q, ceildiv(Q << j, 3**a))


def step(z):
    return (3*z+1)//2 if z & 1 else z//2


TRITS, SHIFT = 13, 20


@cache
def inverse_slopes():
    """Full forward enumeration, independent of the backward C++ recursion."""
    assert 2**SHIFT < 3**TRITS < 2**(SHIFT+1)
    assert 3**TRITS*2**(SHIFT-TRITS) < 2**32
    mod = [3**d for d in range(TRITS+1)]
    out = [array("I", [1 << SHIFT])*m for m in mod]
    for j in range(1, SHIFT+1):
        for x in range(1, (1 << j)+1):
            y, odd = x, 0
            for _ in range(j):
                odd += y & 1
                y = step(y)
            if odd <= TRITS:
                score = mod[odd] << (SHIFT-j)
                if score > 1 << SHIFT:
                    p = y % mod[odd]
                    out[odd][p] = max(out[odd][p], score)
    for d in range(1, TRITS+1):
        prev = out[d-1]
        cur = out[d]
        for i, cost in enumerate(prev):
            for j in (i, i+len(prev), i+2*len(prev)):
                cur[j] = max(cur[j], cost)
    assert max(out[-1]) == 3**TRITS << (SHIFT-TRITS)
    return out


def box(j, a, score, lo, hi, bits, rate, half=False, endpoint=None):
    R = (2+half) << (bits-1)
    adj = cut(j, a)
    if endpoint is not None:
        lookup = inverse_slopes()[min(a, TRITS)]
        adj = (adj-1)*lookup[endpoint % len(lookup)] >> SHIFT
    lo = max(lo, adj-2)
    hi = min(hi, 1000*score//(j*rate))
    low = lo*(R >> 24)+1
    high = (hi+1)*(R >> 24)-1
    return lo, hi, low, high


def trace(x, bits, rate, half=False, prune=False):
    # Follow the actual integer from the start. Locate its singleton depth
    # without using an affine lift. Recheck every upper charge separately.
    y, a, j, score = x, 0, 0, 0
    lo, hi = Q, 7*Q
    while True:
        if y & 1:
            score += cut(j, a)
            a += 1
        y = step(y)
        j += 1
        lo, hi, low, high = box(j, a, score, lo, hi, bits, rate, half, y if prune else None)
        assert low <= x <= high and j <= bits+4
        if x-(1 << j) < low and x+(1 << j) > high:
            break
    depth = j
    R = (2+half) << (bits-1)
    factor = R >> (bits-30)
    cost = ceildiv(score*factor, x >> (bits-30))
    assert x*cost >= R*score
    while 1000*cost > j*rate*Q and y > R:
        assert j < 1024 and y < 2**124
        if y % 2:
            v = ceildiv(Q*factor, y >> (bits-30))
            assert Q*R <= v*y and v <= Q
            cost += v
        y = step(y)
        j += 1
    return depth, j, "drop" if y <= R else "done"


def independent(bits, rate, half=False, prune=False):
    # Enumerate the parity word first. Compute its residue by solving
    # 3^a x + C = 0 mod 2^j with an arbitrary-precision inverse at each step.
    counts = [Counter(fork=1)]
    def at(i):
        while i >= len(counts):
            counts.append(Counter())
        return counts[i]

    stack = [(0, 0, 0, 0, Q, 7*Q)]
    while stack:
        i, a, C, S, L, H = stack.pop()
        j = i+1
        for odd in (0, 1):
            b = a+odd
            c = C*3**odd+(odd << i)
            s = S+odd*cut(i, a)
            slope = 3**b
            r = (-c*pow(slope, -1, 2**j)) % (1 << j)
            y = (slope*r+c) >> j
            lo, hi, u, v = box(j, b, s, L, H, bits, rate, half, y if prune else None)
            row = at(j)
            if u > v:
                row["cost"] += 1
                continue
            l = ceildiv(u-r, 1 << j)
            h = (v-r) >> j
            if l > h:
                row["empty"] += 1
            elif l < h:
                row["fork"] += 1
                stack.append((j, b, c, s, lo, hi))
            else:
                row["leaf"] += 1
                x = r+(l << j)
                start, t, kind = trace(x, bits, rate, half, prune)
                assert start == j
                z = at(t)
                z[kind] += 1
                z["first"] = min(z["first"] or x, x)
    return [[bits, rate, i, *(r[k] for k in FIELDS[3:])] for i, r in enumerate(counts)]


def audit(path, bits, rate, replay=None, threads=1, half=False, prune=False, full=False):
    R = (2+half) << (bits-1)
    assert 32 <= bits <= 53 and 160 <= rate <= 600
    assert 8*Q*58 < 3*2**32 and 7*R+(R >> 24) < 2**57
    assert 8*Q*3**58 < 2**128
    assert 58*8*Q*3*2**29+11*2**30 < 2**64
    assert 58*8*Q*1000 < 2**64 and 1024*Q*1000 < 2**64
    if prune:
        assert half and (8*Q)*3**TRITS*(1 << (SHIFT-TRITS)) < 2**64
        cpp = (HERE/"price.cpp").read_text(encoding="utf8")
        assert "TRITS=13, SHIFT=20" in cpp
        inverse_slopes()
    if replay:
        flag = ('prune',) if prune else (('half',) if half else ())
        file_check(replay, (bits, rate, threads), path, flag)
    with path.open(encoding="ascii", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == FIELDS
        data = [list(map(int, r)) for r in rows]
    assert data[0] == [bits, rate, 0, 1, 0, 0, 0, 0, 0, 0]
    assert 1 <= len(data) <= 1025
    live = forks = leaves = stops = 0
    for j, r in enumerate(data):
        m, p, depth, branch, cost, empty, leaf, drop, done, x = r
        assert (m, p, depth) == (bits, rate, j) and min(r) >= 0
        assert branch+cost+empty+leaf == (2*live if j else 1)
        assert (not branch) or j < bits+4
        live = branch
        forks += live
        leaves += leaf
        stops += drop+done
        assert 0 <= stops <= leaves < 7*R
        assert bool(x) == bool(drop+done)
        if x:
            dep, end, which = trace(x, bits, rate, half, prune)
            assert data[dep][6] and j == end and r[FIELDS.index(which)] > 0
    assert live == 0 and leaves == stops
    if bits == 32 and (not prune or full):
        assert independent(bits, rate, half, prune) == data
    return forks, leaves, len(data)-1, data[-1][-1]


PILOT = (11197480, 8164282, 140, 9154112507)
PILOT_SHA256 = "010ef5eba4d1e218bb364f73b871d8a5103b312bfef089a9c73b60be34db897e"


def pilot(exe, threads, full):
    """Compare the independent 32-bit replay to the normalized reference."""
    import subprocess
    tmp = HERE.parents[1]/"tmp"
    tmp.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix="price-", dir=tmp) as root:
        path = Path(root)/"pilot.csv"
        if exe:
            subprocess.run([str(exe.resolve()), "32", "201", str(threads), str(path),
                            "prune"], check=True)
        else:
            assert full
            with path.open("w", encoding="ascii", newline="") as fp:
                out = csv.writer(fp, lineterminator="\n")
                out.writerow(FIELDS)
                out.writerows(independent(32, 201, True, True))
        digest = sha256(path.read_text(encoding="ascii").encode("ascii")).hexdigest()
        assert digest == PILOT_SHA256
        assert audit(path, 32, 201, half=True, prune=True, full=bool(full and exe)) == PILOT


def visibility(radius, per_thousand, last, log_R, cut_N, cut_k, gain):
    """Visibility of (1379) vs contributions to (1493), using rational enclosures."""
    from cycles import ln_interval
    from fractions import Fraction as F

    l2, u2 = ln_interval(2)
    _, u3 = ln_interval(3)
    l5, u5 = ln_interval(5, 110)
    price = F(per_thousand, 1000)
    ratio = 3*radius/price
    D = F(55703, 10**6)
    alpha = F(6309297, 10**7)
    L0 = log_R+l2-u5
    assert price == F(3*radius, ratio)
    assert l2-1/ratio > alpha*u3
    assert (2*alpha-1)*(l5-u3)-D > F(78, 1000)
    assert (1-price)*last+price*cut_N < 3*radius*l2
    assert alpha*(L0-D)*ratio > cut_k
    assert F(78, 1000)*ratio > gain
    assert (L0+D)/(L0-D) < F(100312, 100000)
    assert 2*alpha*(L0-D) > 65*(u2+1/ratio)
    trivial = F(1, 3*radius)
    assert l2-trivial > alpha*u3
    assert u2/ln_interval(3)[0] < l2-D
    assert D < ln_interval(F(15, 14))[0]
    assert 2*alpha*(L0-D) > 65*(u2+trivial)


def witness_test():
    """Illustrate even padding on an 8-cycle for 3x+13. No use of +1 gap bounds."""
    def step13(x):
        return (3*x+13)//2 if x & 1 else x//2

    orbit = [211]
    while step13(orbit[-1]) != orbit[0]:
        orbit.append(step13(orbit[-1]))
        assert len(orbit) <= 8
    assert len(orbit) == 8 and sum(y & 1 for y in orbit) == 5
    m0 = next(i for i in range(1, 100) if 256**i > 2*243**i)
    assert 8*m0 >= 107
    phases = set()
    for y in orbit:
        z, a = y, 0
        for n in range(1, 108):
            a += z & 1
            z = step13(z)
            if 2**n*z > 2*3**a*y:
                phases.add(n)
        m = 1
        while 2*y*243**m >= 5*256**m:
            m += 1
        k = 5*m
        x = y << (2*m)
        assert 3*4**k <= 2*x*3**k < 5*4**k
        z, a = x, 0
        for _ in range(2*k):
            a += z & 1
            z = step13(z)
        assert z == y and a == k
        if y == 211:
            assert m == 86 and k == 430
    assert 107 in phases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--data", type=Path, default=HERE)
    parser.add_argument("--threads", type=int, default=6)
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--full", action="store_true",
                        help="also enumerate the 32-bit inverse pilot in Python (slow)")
    args = parser.parse_args()
    assert __debug__ and 1 <= args.threads <= 16
    for (bits, rate), expected in SETS.items():
        result = audit(args.data/f"price{bits}.csv", bits, rate, args.replay, args.threads)
        assert result == expected
        if args.report:
            print(bits, rate, *result)
    from cycles import ln_interval
    visibility(2**53, 250, SETS[53, 250][2], 53*ln_interval(2)[0],
               749*10**14, 2438*10**15, 843*10**13)
    witness_test()
    if args.replay or args.full:
        pilot(args.replay, args.threads, args.full)
    print("All-prefix high-segment prices checked.")


if __name__ == "__main__":
    main()
