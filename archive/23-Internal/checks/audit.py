"""Finite checks of XXIII's identities. No sampling and no asymptotic certification."""
import argparse
import re
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def centered(x, m):
    return (x + m // 2) % m - m // 2


def phases():
    tests = Counter()
    for K in range(4, 16):
        mod = 1 << K
        for c in (1, 3, 5, 7):
            cycle = {c * pow(9, j, mod) % mod for j in range(mod // 8)}
            assert cycle == set(range(c, mod, 8))
            tests['omega'] += len(cycle)
        for s in range(5, K + 1):
            for low in range(1, 1 << (s - 2), 2):
                values = [(low + (b << (s - 2))) * 9**K for b in range(4)]
                assert sum(4 * abs(centered(u, 1 << s)) >= 1 << s for u in values) >= 2
                tests['reveal'] += 1
    for d, a, l in product(range(1, 97), (-5, -1, 1, 7), (0, 3)):
        mod = 3**(2*d + 32)
        xi = (a << (d + l + 2)) % mod
        assert centered(xi * pow(2, -l-2, mod), mod) == a << d
        for t in range(d//4, (d+3)//4 + 3):
            m = mod // 9**t
            for s in range(1, 14):
                u = centered(xi * pow(2, -l-d-s-2, m), m)
                k, rem = divmod((u << s) - a, m)
                assert rem == 0 and k % 2
                assert (k + a * pow(mod, -1, 1 << s) * 9**t) % (1 << s) == 0
                if 8*abs(a) < m and abs(centered(k, 1 << s))*4 >= 1 << s:
                    assert abs(u)*1024 > m
                tests['phase'] += 1
    for d in range(1, 13):
        for bits in product((0, 1), repeat=d):
            positions = [a for a, e in enumerate(bits + (1, 1), 1) if e]
            first = next(t for t, v in enumerate(positions[1::2], 1) if v > d)
            assert first == 1 + sum(bits)//2
            tests['crossing'] += 1
    return tests


def words(total):
    for mask in range(1 << (total - 1)):
        cut = [0] + [i for i in range(1, total) if mask >> (i-1) & 1] + [total]
        yield tuple(b-a for a, b in zip(cut, cut[1:]))


def numerator(w):
    u = 0
    for i, a in enumerate(w):
        u = (u << a) + 3**i
    return u


def offsets():
    tests = Counter()
    for d in range(1, 18):
        seen = set()
        for w in words(d):
            u = numerator(w)
            assert (len(w), u) not in seen
            seen.add((len(w), u))
            z = u
            for i in range(len(w)-1, 0, -1):
                z -= 3**i
                assert (z & -z) == 1 << w[i]
                z >>= w[i]
            assert z == 1
            tests['distinct'] += 1
        assert len(seen) == sum(comb(d-1, r) for r in range(d))
    # Toy generations b0=2,b1=3. Check the transport in both the
    # zero-tail and nonzero-tail cases, at fixed final sum before weighting.
    for n in range(5, 9):
        for d in range(n, 16):
            mass = Counter()
            rhs = Counter()
            for w in words(d):
                if len(w) != n or sum(w[:2]) not in (3, 4, 5):
                    continue
                for depth in {5, n}:
                    m = 3**depth
                    x = numerator(w) * pow(2, -d, m) % m
                    mass[depth, x] += 1
                    tests['transport'] += 1
            for a in (3, 4, 5):
                for head in words(a):
                    if len(head) != 2 or d-a < n-2:
                        continue
                    for tail in words(d-a):
                        if len(tail) != n-2:
                            continue
                        for depth in {5, n}:
                            m = 3**depth
                            y = numerator(tail) * pow(2, a-d, m//9) % (m//9)
                            x = (numerator(head) + 9*y) * pow(2, -a, m) % m
                            rhs[depth, x] += 1
            assert mass == rhs
    return tests


def run(x, n):
    a = 0
    for _ in range(n):
        a += x % 2
        x = (3*x+1)//2 if x % 2 else x//2
    return a, x


def synchronization():
    tests = Counter()
    for n in range(1, 12):
        for x in range(1 << n):
            a, y = run(x, n)
            for h in (-17, -3, -1, 0, 1, 5, 17, 64):
                b, z = run(x+h, n)
                assert run(x+h+(1 << n), n) == (b, z+3**b)
                assert run(x+(1 << n), n) == (a, y+3**a)
                assert ((a, y) == (b, z)) == ((a, y+3**a) == (b, z+3**b))
                tests['lifts'] += 1
    assert run(12, 3) == run(13, 3) == (1, 5)
    for h in range(2, 10001):
        if h % 2 == 0:
            x, t, expect = 4, 1, h//2
        elif h % 4 == 3:
            x, t, expect = 2, 2, (3*h-1)//4
        else:
            x, t, expect = 1, 2, (3*h+1)//4
        a, y = run(x, t)
        b, z = run(x+h, t)
        assert a == b and z-y == expect < h
        tests['shrink'] += 1
    return tests


def cut(w):
    # Use integers instead of comparing floating-point logarithms.
    return max(((1 << p)*3**sum(w[p:]), -p) for p in range(len(w)+1))


def binary_numerator(w):
    z = 0
    for i, b in enumerate(w):
        if b:
            z = 3*z + (1 << i)
    return z


def cells():
    tests = Counter()
    for n in range(1, 15):
        seen = set()
        for w in product((0, 1), repeat=n):
            s = sum(w)
            x = -binary_numerator(w) * pow(3, -s, 1 << n) % (1 << n)
            assert x not in seen
            seen.add(x)
            z = x
            for b in w:
                assert z % 2 == b
                z = (3*z+1)//2 if b else z//2
            tests['coding'] += 1
    for k in range(1, 13):
        for raw in product((0, 1), repeat=k):
            t = next(j for j in range(1, k+1) if cut(raw[:j])[0] >= 1 << k)
            w = raw[:t]
            h, negp = cut(w)
            p = -negp
            r = sum(w[p:])
            b = binary_numerator(w)
            assert 1 << k <= h < 3 << k
            assert b <= k*h
            assert b == 3**r*binary_numerator(w[:p]) + (binary_numerator(w[p:]) << p)
            tests['cuts'] += 1
    # Complete 12-block reconstruction at the first rank for k=1.
    k, L = 1, 15
    for w in product((0, 1), repeat=L):
        x = -binary_numerator(w) * pow(3, -sum(w), 1 << L) % (1 << L)
        fixed = -binary_numerator(w[:3]) * pow(3, -sum(w[:3]), 1 << L) % (1 << L)
        floors, exact = 0, fixed
        for u in range(3, L):
            M = L-u
            z = -w[u] * pow(3, -sum(w[:u+1]), 1 << M) % (1 << M)
            floors += z >> (M-k)
            exact += z << u
        assert exact % (1 << L) == x
        assert 0 <= exact-fixed-(floors << (L-k)) < 12 << (L-k)
        tests['assembly'] += 1
    return tests


def constants():
    lo, hi = 63092, 63094
    assert 3**lo < 2**100000 < 3**hi
    assert lo**lo * (100000-lo)**(100000-lo) * 2**95000 > 100000**100000
    p = F(hi, 100000)
    r2 = (1+3*(p/(2-p))**2)/4
    assert (1+2*r2**6)**1000 < 3**9
    assert (1+(2*p-1)**12)**1000 < 2**9
    assert F(1, 350) - F(1, 1000000) > F(1, 351)
    assert F(3, 1)/(2*(F(1, 7)+F(1, 3*7**3))) < F(1046, 100)
    return Counter(strict_bounds=6)


def inventory():
    tags = [int(t) for path in HERE.parent.glob('*.md')
            for t in re.findall(r'\\tag\{(\d+)\}', path.read_text(encoding='utf8'))]
    assert sorted(tags) == list(range(235, 273)), sorted(tags)
    with (HERE/'dependencies.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(DictReader(stream))
    assert [r['id'] for r in rows] == [f'T{i:02}' for i in range(1, 111)]
    lines = (ROOT/'TRACKS.md').read_text(encoding='utf8').splitlines()
    table = [list(map(str.strip, line.strip('|').split('|'))) for line in lines if line.startswith('| T')]
    # Keep the XXIII CSV immutable. XXIV discharges X only, leaving T18 open.
    assert len(table) >= len(rows)
    upgraded = len(table) > len(rows)
    if upgraded:
        assert any(r[0] == 'T155' and r[1:4:2] == ['库内已推', '无'] for r in table)
    for r, (key, status, claim, needs, details) in zip(rows, table):
        assert (r['needs'] == 'X') == (r['id'] in {'T16', 'T18', 'T24', 'T45', 'T107', 'T109'})
        if upgraded and r['needs'] == 'X':
            assert (key, status, needs) == (r['id'], '待证' if key == 'T18' else '库内已推', '无'), key
            assert '24-Occupation/two-primes.md' in details
        else:
            assert (key, status, needs) == (r['id'], r['status'], r['needs']), key
        assert (status == '待证') == (r['old_status'] == '待证')
    assert Counter(r['old_status'] for r in rows[:99]) == Counter({'库内已推':18, '条件已推':76, '待证':5})
    assert Counter(r['status'] for r in rows) == Counter({'库内已推':100, '条件已推':5, '待证':5})
    return Counter(tracks=len(rows), equations=len(tags))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--history', action='store_true', help='also check the XXIII ledger snapshot')
    opt = parser.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O to keep all assertions')
    result = Counter()
    for check in (phases, offsets, synchronization, cells, constants):
        result.update(check())
    data = 'check,instances\n'+''.join(f'{key},{value}\n' for key, value in sorted(result.items()))
    path = HERE/'audit.csv'
    if opt.write:
        path.write_bytes(data.encode('ascii'))
    assert path.read_bytes() == data.encode('ascii')
    if opt.history:
        print(inventory())
    print(data.rstrip())


if __name__ == '__main__':
    main()
