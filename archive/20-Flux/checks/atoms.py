"""Count affine numerators by congruence, independently of the actual input list."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import comb, isqrt
from pathlib import Path
import argparse
import csv

HERE = Path(__file__).resolve().parent


def check_csv(name, rows, write):
    p = HERE / name
    if write:
        with p.open("w", newline="", encoding="ascii") as out:
            w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    with p.open(encoding="ascii", newline="") as f:
        assert list(csv.DictReader(f)) == [{k: str(v) for k, v in row.items()} for row in rows]


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def advance(x, t):
    m = 0
    for _ in range(t):
        m += x & 1
        x = step(x)
    return x, m


def cut(n):
    b = 0
    while 4**(b+1) <= 4**(n+1)*3**(b+1):
        b += 1
    return b


def prefix(n):
    return 13*(n+1)//25 + isqrt(n+1)


@lru_cache(200000)
def atom(t, m, a, residue):
    """Number of length t, weight m numerators at residue modulo 3**(m+a)."""
    if m == 0:
        return int(residue == 0)
    if m > t:
        return 0
    if a == 0 and m == 1:
        # B is a single power of two, at either an even or an odd index.
        return (t+2-residue)//2 if residue else 0
    if m == t:
        return int((3**m-2**m-residue) % 3**(m+a) == 0)
    result = atom(t-1, m, a, residue)
    w = (residue-(1 << (t-1))) % (3**(m+a))
    if w % 3 == 0:
        result += atom(t-1, m-1, a, w//3)
    return result


@lru_cache(150000)
def sources(t, m, z):
    """Factor the same congruence backwards. Keep the exact lift until the final reduction."""
    if m == 0:
        return (z << t,)
    if t < m or (z << t) <= 3**m or z % 3 == 0:
        return ()
    even = sources(t-1, m, z*2)
    if z % 3 == 2:
        return even + sources(t-1, m-1, (2*z-1)//3)
    return even


@lru_cache(60000)
def lifts(t, m, a, z):
    return Counter(y % 3**a for y in sources(t, m, z))


def mass(t, m, a, c, z):
    val = lifts(t, m, a, z)[c % 3**a]
    if t <= 14:
        assert val == atom(t, m, a, ((z << t) - 3**m*c) % 3**(m+a))
    return val


def brute_atoms():
    words = [(0, 0)]
    tested = 0
    for t in range(11):
        for a in range(4):
            actual = Counter((m, x % 3**(m+a)) for m, x in words)
            for m in range(t+1):
                assert sum(q for (i, _), q in actual.items() if i == m) == comb(t, m)
                for residue in range(3**(m+a) if t <= 6 else min(17,3**(m+a))):
                    assert atom(t, m, a, residue) == actual[m, residue]
                    tested += 1
            for (m, residue), num in actual.items():
                assert atom(t, m, a, residue) == num
                tested += 1
        words += [(m+1, 3*x+(1 << t)) for m,x in words]
    return tested


def frontier(n, k, a, H):
    """Emit disjoint exit or terminal tests. H is an absolute shortcut time."""
    for t in range(k, H+1):
        l = t-k
        for u in range(l+1):
            A = 3**(a+u) << (n-k)
            q, r = divmod(A, 1 << l)
            if t == H:
                for z in range(1, min(q, 2)+1):
                    yield l, u, z, True
            elif q & 1 and 3*r < 1 << l and (u == 0 or q % 3) and q > 0:
                if advance(q, H-t)[0] <= 2:
                    yield l, u, q, False


def by_atoms(n, k, H):
    groups = defaultdict(list)
    for c in range(1, 2**k+1):
        v, a = advance(c, k)
        assert 1 <= v <= 3**a
        groups[a,v].append(c)
    result = [0]*2**k
    terminal = exited = hits = queries = 0
    for a in sorted(set(a for a,_ in groups)):
        entries = list(frontier(n, k, a, H))
        for (b, v), cs in groups.items():
            if b != a:
                continue
            count = 0
            for l, u, z, is_terminal in entries:
                amt = mass(l, u, a, v, z)
                count += amt
                queries += 1
                hits += bool(amt)
                if is_terminal:
                    terminal += len(cs)*amt
                else:
                    exited += len(cs)*amt
            for c in cs:
                result[c-1] = count
    return result, exited, terminal, hits, queries


def compare(n, H):
    k = prefix(n)
    ref = [0]*2**k
    counts = Counter()
    for x in range(1, (1 << n)+1):
        z, m = x, 0
        event = None
        for t in range(H):
            if event is None and z & 1 and ((3*z+1) << t) > (3**(m+1) << n):
                event = t
                assert t >= n
            m += z & 1
            z = step(z)
        if z <= 2:
            ref[(x-1) % 2**k] += 1
            counts["end" if event is None else "out"] += 1
    grid, out, end, hits, queries = by_atoms(n, k, H)
    assert ref == grid and (out, end) == (counts["out"], counts["end"])
    raw, a, b, _, _ = by_atoms(n, 0, H)
    assert raw == [sum(ref)] and (a, b) == (out, end)
    return dict(N=n,k=k,H=H,classes=2**k,arrived=sum(grid),exit_main=out,terminal_main=end,
                mixed=sum(g*((1 << (n-k))-g) for g in grid),
                oriented=1 << (2*n-k),queries=queries,nonzero=hits),grid


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    p = argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    p.add_argument("--max-n",type=int,default=11)
    args = p.parse_args()
    if args.max_n != 11 and args.write:
        p.error("use the default range for the archived certificate")
    print("direct numerator checks", brute_atoms(),flush=True)
    data = []
    for n in range(7, args.max_n+1):
        levels = (n, 2*n, cut(n), 5*(n+1))
        for H in levels:
            row, grid = compare(n,H)
            data.append(row)
            print(row,flush=True)
    if args.max_n == 11:
        check_csv("atoms.csv",data,args.write)
