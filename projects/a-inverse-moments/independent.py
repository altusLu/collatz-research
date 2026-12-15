"""Independent finite checks for (1526)-(1531). Only Python's standard library."""
from collections import Counter
from itertools import product
from math import comb


def step(y, d):
    return (d*y+1)//2 if y & 1 else y//2


def affine(n, d):
    # Build each affine numerator without scanning any trajectories.
    full, pruned = Counter(), Counter()
    for word in product((0, 1), repeat=n):
        c = a = 0
        for j, odd in enumerate(word):
            if odd:
                c = d*c + (1 << j)
                a += 1
        modulus = d**a
        target = 1 + (pow(2, -n, modulus)*c-1) % modulus
        x, r = divmod((target << n)-c, modulus)
        assert r == 0 and 1 <= x <= (1 << n)
        full[a, target] += 1
        for t in range(d):
            if (x+(t << n)) % d:
                pruned[a, target+t*modulus] += 1
    return full, pruned


def direct(n, d):
    # Positive representatives for a full pruned period. No modular inverses.
    full, pruned = Counter(), Counter()
    for x in range(1, (d << n)+1):
        y, a = x, 0
        for _ in range(n):
            a += y & 1
            y = step(y, d)
        if x <= (1 << n):
            full[a, y] += 1
        if x % d:
            pruned[a, y] += 1
    return full, pruned


def check(d, depth):
    moments, ncuts, injections = {}, 0, 0
    for n in range(depth+1):
        counts, live = direct(n, d)
        assert (counts, live) == affine(n, d)
        for a in range(n+1):
            v = {y: k for (b, y), k in counts.items() if b == a}
            assert sum(v.values()) == comb(n, a)
            for y, k in v.items():
                lifts = [live[a, y+j*d**a] for j in range(d)]
                assert sum(lifts) == (d-1)*k and max(lifts) <= k
            if (d, n, a) == (3, 5, 1):
                assert v[2] == max(v.values()) == 3
                assert max(k for (b, y), k in live.items() if b == 1) == 2
            for s in (2, 3, 5):
                moments[n, a, s] = sum(k**s for k in v.values())
                for n1 in range(n+1):
                    n2 = n-n1
                    for a1 in range(max(0, a-n2), min(n1, a)+1):
                        lhs = moments[n, a, s]*d**((s-1)*a1)
                        rhs = comb(n1, a1)**s * moments[n2, a-a1, s]
                        assert lhs >= rhs
                        ncuts += 1
            # Force any additional all-odd suffix. Check distinct targets
            # and multiplicities directly against the larger level.
            for t in range(1, depth-n+1):
                images = set()
                for z, cnt in v.items():
                    m = 1 << t
                    j = (-(d-2)*z-1)*pow((d-2)*d**a, -1, m) % m
                    y = z+j*d**a
                    for _ in range(t):
                        assert y & 1
                        y = step(y, d)
                    r = 1+(y-1) % d**(a+t)
                    assert r not in images
                    images.add(r)
                    assert tables[d, n+t][a+t, r] >= cnt
                    injections += 1
    return ncuts, injections


def weighted_rows(n=13):
    # A direct sum over parity words, independent of the inverse row recurrence.
    from array import array
    columns, _ = affine(n, 3)
    rows = array("Q", [0]) * 3**n
    for (a, y), count in columns.items():
        value = count*3**(n-a)
        for i in range(y % 3**a, len(rows), 3**a):
            rows[i] += value
    assert sum(rows) == 10**n
    assert max(rows) == rows[1370] == 10010871
    print("A: Bergman integer row at depth", n, rows[1370])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    depths = {3: 10, 5: 9, 7: 9, 11: 8}
    tables = {(d, n): affine(n, d)[0] for d, h in depths.items() for n in range(h+1)}
    stats = [check(d, h) for d, h in depths.items()]
    # Counterexample to extending the digit-generation step to composite d.
    assert len({3*j % 81 for j in range(81)}) == 27
    print("A: exact cuts, suffix injections", tuple(map(sum, zip(*stats))))
    weighted_rows()
