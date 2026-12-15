"""Check the binary/geometric word correspondence and doubled residue identity."""
import argparse
from collections import Counter
import csv
from itertools import combinations
from math import comb, isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '12-Diagnostics' / 'checks'))
from lifts import back, image, step


def words():
    total = 0
    for k in range(2, 15):
        for s in range(1, k+1):
            if not (k <= 4*s <= 3*k and (2*s-k)**2 <= 4*s):
                continue
            P = 3**s
            # D_s is the last selected position, so each configuration
            # contributes 2^(-D_s)*2^D_s = 1 before normalization in (3).
            powers = [pow(2, -j, P) for j in range(k+1)]
            counts = Counter()
            for d in combinations(range(1, k+1), s):
                counts[sum(3**j*powers[t] for j, t in enumerate(d)) % P] += 1
            total += sum(counts.values())
            assert sum(counts.values()) == comb(k, s)
            for sign in (1, -1):
                target = Counter({sign*c % P: n for c, n in counts.items()})
                assert target == back(k, s, sign)
                assert target == Counter(c for r in range(1, 2**k+1)
                                         for a, c in [image(r, k, sign)] if a == s)
    return total


def cycles():
    known = {}
    for sign, cycle, exponents in ((1, [1], [2]), (-1, [1], [1]),
                                   (-1, [5, 7], [1, 2]),
                                   (-1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4])):
        for x, y, e in zip(cycle, cycle[1:] + cycle[:1], exponents):
            assert 3*x+sign == y*2**e and y % 2
            if sign < 0:
                known[x] = int(cycle[0] != 1)
    return known


def labels(n):
    status = cycles()
    for x in range(1, n+1):
        z = x
        path = set()
        while z not in status:
            if z in path or len(path) > 10000:
                raise ValueError('Unclassified orbit from ' + str(x))
            path.add(z)
            z = step(z, -1)
        for y in path:
            status[y] = status[z]
    assert all(status[2*x] == status[x] for x in range(1, n//2+1))
    return [0] + [status[x] for x in range(1, n+1)]


def test(i):
    k = 13*i//25 + isqrt(i)
    s = min(a for a in range(1, k+1) if k <= 4*a <= 3*k and (k-2*a)**2 <= 4*a)
    P, R = 3**s, 2**(i-k-1)
    M = P*R
    G = labels(2*M)
    # index c-1 for representatives 1,...,P (including P)
    g = [sum(G[c:M+1:P]) for c in range(1, P+1)]
    u = [sum(G[c+M:2*M+1:P]) for c in range(1, P+1)]
    D = I = energy = corr = 0
    for c in range(1, P+1):
        h, top = g[c-1], u[c-1]
        a, b = (g[((c+j)*pow(2, -1, P)-1) % P] for j in (0, 1))
        rem = sum(G[x]-G[x+1] for x in range(c, 2*M+1, P) if x % 2)
        assert h+top == a+b+rem
        D += h*(R-top)
        I += h*(R-h)
        energy += (h-a)**2+(h-b)**2
        corr += h*rem
    assert energy % 2 == 0 and D == I+energy//2-corr
    # Real prefixes, as an independent calculation using original starts.
    real = 0
    for r in range(1, 2**k+1):
        if image(r, k, -1)[0] == s:
            low = high = 0
            for j in range(2*R):
                z = r + (j << k)
                for _ in range(k):
                    z = step(z, -1)
                if j < R:
                    low += G[z]
                else:
                    high += 1-G[z]
            real += low*high
    weights = back(k, s, -1)
    assert real == sum(w*g[c-1]*(R-u[c-1]) for c, w in weights.items())
    return dict(i=i, k=k, s=s, P=P, R=R, all_den=P*R**2, all_D=D, within=I,
                doubling=energy//2, signed_correction=corr, real_den=comb(k, s)*R**2,
                real_D=real)


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O to enable the checks.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    opt = ap.parse_args()
    n = words()
    rows = [test(i) for i in range(10, 23)]
    out = HERE / 'pairs.csv'
    if opt.write:
        with out.open('w', encoding='ascii', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
    with out.open(newline='', encoding='ascii') as f:
        assert list(csv.DictReader(f)) == [{k: str(v) for k, v in r.items()} for r in rows]
    print('Checked', n, 'words per sign, 4 cycles and', len(rows), 'negative-map scales.')
