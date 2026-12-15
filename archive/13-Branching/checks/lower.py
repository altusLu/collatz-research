"""Independent finite reconstruction by literal normalization and path walks."""
import argparse
from collections import Counter
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '12-Diagnostics' / 'checks'))
from lifts import table, step


def arbitrary_labels():
    # Test all 2^M binary assignments to odd inputs, irrespective of Collatz.
    # This covers even and odd moduli, including P=1 and border cases R=2.
    checks = 0
    for M in (4, 6, 8, 10, 12):
        for mask in range(1 << M):
            G = [0]*(2*M+1)
            for x in range(1, 2*M+1):
                G[x] = (mask >> (x//2)) & 1 if x % 2 else G[x//2]
            small = sum(G[x] != G[x+1] for x in range(1, M, 2))
            flip = sum(G[x] != G[x+1] for x in range(1, 2*M, 2))
            for P in range(1, M//2+1):
                if M % (2*P):
                    continue
                R = M//P
                g = [sum(G[c:M+1:P]) for c in range(1, P+1)]
                u = [sum(G[c+M:2*M+1:P]) for c in range(1, P+1)]
                I = sum(a*(R-a) for a in g)
                D = sum(a*(R-b) for a, b in zip(g, u))
                correction = sum(g[(x-1) % P]*(G[x]-G[x+1]) for x in range(1, 2*M, 2))
                energy = sum((g[(x-1) % P]-g[((x-1)//2) % P])**2 for x in range(1, M+1))
                assert R*(D-I+correction) == energy
                assert energy <= R*(3*I+small*R)
                assert I-flip*R <= D <= 4*I+(small+flip)*R
                checks += 1
    return checks


def direct(sign, i, k, P, R, M):
    # Cache only exact finite times or proven cycles. Stop on any unknown
    # cycle instead of attributing it to a particular known basin.
    K = {1: 0}
    if sign == -1:
        K.update({5: 10**6, 17: 10**6})

    def clock(z):
        path = []
        while z not in K:
            path.append(z)
            assert len(path) < 10000
            z = step(z, sign)
        t = K[z]
        for v in reversed(path):
            t += 1
            K[v] = t
        return t

    def label(x):
        while x <= M:
            x *= 2
        return int(clock(x) > 5*i)

    G = [0]+[label(x) for x in range(1, 2*M+1)]
    assert all(G[x] == G[2*x] for x in range(1, M+1))
    cnt = Counter()
    for c in range(1, P+1):
        lo = G[c:M+1:P]
        hi = G[c+M:2*M+1:P]
        a = sum(lo)
        cnt['within'] += a*lo.count(0)
        cnt['directional'] += a*hi.count(0)
        raw = sum(clock(x) > 5*i for x in range(c, M+1, P))
        cnt['raw_within'] += raw*(R-raw)
        cnt['raw_directional'] += raw*hi.count(0)
        if i <= 13:
            assert a*hi.count(0) == sum(x > y for x in lo for y in hi)
        for x in range(c, M+1, P):
            d = ((x+1)//2 - 1) % P + 1
            cnt['doubling_sum'] += (a-sum(G[d:M+1:P]))**2
        if c % 2:
            cnt['correction'] += a*sum(G[x]-G[x+1] for x in range(c, 2*M+1, P))
    assert cnt['doubling_sum'] % R == 0
    cnt['doubling'] = cnt.pop('doubling_sum')//R
    cnt['lower_slow'] = sum(G[1:M+1])
    cnt['upper_slow'] = sum(G[M+1:])
    cnt['changed'] = sum(G[x] and clock(x) <= 5*i for x in range(1, M+1))
    for col, m in (('flip_lower', M), ('flip_all', 2*M)):
        cnt[col] = sum(G[x] != G[x+1] for x in range(1, m, 2))
    return cnt


def verify(replay):
    rows = table(HERE / 'lower.csv')
    if replay:
        assert table(replay) == rows
    old = {(r['sign'], r['L']): r for r in table(HERE.parents[1] / '12-Diagnostics/checks/meeting.csv')}
    assert [(r['sign'], r['i']) for r in rows] == [(s, i) for s in (1, -1) for i in range(10, 29)]
    for row in rows:
        i, sign, k, R, M = (row[n] for n in ('i', 'sign', 'k', 'R', 'M'))
        P = 2**k
        assert k == 13*i//25+isqrt(i) and R*P == M == 2**(i-1)
        assert M*R == row['den'] and M-row['upper_slow'] == old[sign, i]['fast_upper']
        I, E, C, D, a, b = (row[n] for n in
                            ('within', 'doubling', 'correction', 'directional', 'flip_lower', 'flip_all'))
        assert D == I+E-C and E <= 3*I+R*a and abs(C) <= R*b
        assert I-R*b <= D <= 4*I+R*(a+b)
        assert abs(row['raw_within']-I) <= R*row['changed']
        assert 0 <= D-row['raw_directional'] <= R*row['changed']
        if i <= 17:
            counts = direct(sign, i, k, P, R, M)
            assert all(row[n] == w for n, w in counts.items())
    print('Checked 38 clock rows, 16 literal normalization runs and',
          arbitrary_labels(), 'arbitrary label/modulus cases.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O to enable the checks.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--replay', type=Path)
    verify(ap.parse_args().replay)
