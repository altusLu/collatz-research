"""Three balanced spans in m bits and a full terminal block, for (1120)-(1125)."""
from argparse import ArgumentParser
from csv import DictReader
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from cycles import ln_interval
from finite import result
from four import counts, packed, S

HERE = Path(__file__).resolve().parent
N = 22
P, Q = F(59939, 100000), F(65936, 100000)
D, E = F(999751, 10**6), F(99803, 100000)
G = F(313, 5000)


def exponents():
    l2, u2 = ln_interval(2)
    l3, u3 = ln_interval(3)
    a, b = ln_interval((1-P)/(1-Q))
    K0, K1 = E-4*b/l2, E-4*a/u2
    q0 = 4*ln_interval(Q*(1-P)/(P*(1-Q)))[0]/u3
    s, t = ln_interval(P/(1-P))
    h = ln_interval(1/(1-P))[1]/l2-s/u3
    gamma = t/l3
    assert 0 < K0 <= K1 < F(62228, 10**6)
    assert K0+q0 > F(999844, 10**6) > D
    assert D-h-3*K1/4 > F(107, 10**6)
    assert h < F(952973, 10**6) and gamma < F(367, 1000)
    raw = 1-h+(D-h)/3
    rate = raw-(gamma+F(1,4))*F(23,15*65536)
    assert raw > F(62620, 10**6) and rate > F(62606, 10**6) > G
    assert 1+4*G-F(5,4) == F(1,2500)
    assert 2/(1+4*G) == F(2500,1563)
    assert (2-G)/(1+G) == F(9687,5313)
    assert F(8,5)*2*G == F(626,3125)
    assert F(228,125)*(1+G)-(2-G) == F(489,625000)
    assert F(8,5) > u3/l2
    print('K <=', float(K1), 'K+Q >=', float(K0+q0), 'gain per extra bit >=',
          float(D-h-3*K1/4), 'h <=', float(h), 'gamma <=', float(gamma),
          'saving >=', float(raw), 'after tolerance >=', float(rate))


def verify(recompute, write):
    if recompute:
        a = counts(N)
        data = [packed(N, v, a) for v in (P, Q)]
        result('adjusted.csv', data, write)
    with (HERE/'adjusted.csv').open(encoding='ascii') as f:
        rows = list(DictReader(f))
    assert len(rows) == 2
    for r, p, d in zip(rows, (P, Q), (D, E)):
        assert int(r['bits']) == N and F(int(r['numer']), int(r['denom'])) == p
        assert len(bytes.fromhex(r['sha256'])) == 32
        assert S <= int(r['total']) < S+2**N
        assert 0 < int(r['peak']) <= int(r['total'])
        u = F(2**N * int(r['pair_sq']), S**4)
        assert 1 <= u < 2
        lower = 1-ln_interval(u, 9)[1]/(N*ln_interval(2, 24)[0])
        assert lower > d
        print(f'{p}: exponent >= {float(lower):.12f}')


def partition(w):
    # Logarithms of the integer entries below are the spans in base 2.
    m = len(w)
    spans = []
    for i in range(m+1):
        values = [0]*i+[1]
        for j in range(i+1, m+1):
            values.append(max(1 << (j-i), values[-1]*(1+2*w[j-1])))
        spans.append(values)

    def first(i, h):
        if i > m:
            return m+1
        for j in range(i, m+1):
            if spans[i][j] >= 2**h:
                return j
        return m+1

    def end(h):
        i = 0
        for _ in range(3):
            i = first(i, h)
        return i

    k = max(h for h in range(1, m+1) if end(h) <= m)
    assert m//3 <= k <= 8*m//15 and end(k+1) > m
    options = {0: ()}
    for _ in range(3):
        trial = {}
        for i, cuts in options.items():
            lo, hi = first(i, k-1), first(i, k+1)
            for j in range(lo, hi+1):
                trial[j] = cuts+(j,)
        assert len(trial) == max(trial)-min(trial)+1
        options = trial
    assert m in options
    i = 0
    for j in options[m]:
        assert 2**(k-1) <= spans[i][j] < 3*2**(k+1) and j > i
        u = max(range(i, j+1), key=lambda z: 2**(z-i)*3**sum(w[z:j]))
        r = sum(w[u:j])
        assert 2**(u-i)*3**r == spans[i][j]
        assert r <= j-u and 2**(j-u) <= 3**r
        i = j


def main():
    op = ArgumentParser()
    op.add_argument('--full', action='store_true')
    op.add_argument('--write', action='store_true')
    args = op.parse_args()
    if not __debug__:
        raise RuntimeError('Run without -O.')
    exponents()
    verify(args.full or args.write, args.write)
    for m in range(6, 14):
        for w in product((0, 1), repeat=m):
            partition(w)
    # Long plateaus and both extreme densities.
    for w in ((1,)*48+(0,)*32, (0,)*32+(1,)*48, (1,)*60, (0,)*60):
        partition(w)
    print('Three cuts checked for every 6-13 bit word, plus plateau examples.')


if __name__ == '__main__':
    main()
