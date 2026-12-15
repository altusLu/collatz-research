"""Finite induction and independent counting for dual.cpp and dual_count.cpp."""
from argparse import ArgumentParser
from collections import defaultdict
import csv
from fractions import Fraction as F
from pathlib import Path
import re
from records import file_check

from cycles import ln_interval

HERE = Path(__file__).resolve().parent
D, UNIT, STEP = 10, 1 << 20, 654686
Q = (1 << 64) - 1
PERIOD = 272500658


def step(y):
    return (3*y+1)//2 if y & 1 else y//2


def constants(top):
    cpp = (HERE/'dual.cpp').read_text(encoding='utf8')
    aux = (HERE/'dual_count.cpp').read_text(encoding='utf8')
    assert 'D=10,J=12,MAXJ=120,UNIT=1<<20,STEP=654686;' in cpp
    def table(s, name):
        return list(map(int, re.search(name+r'\[\]=\{([^}]+)\}', s)[1].split(',')))
    limit = table(aux, 'need')
    assert len(limit) == 54 and limit[0] == 0
    error = (2**40+1)**(96*53)
    for i in range(1, 54):
        u = limit[i]
        assert 0 < u <= i
        assert 3**(96*u) > 2**(95*i)
        assert 3**(96*(u-1))*error < 2**(95*i+40*96*53)
        assert (u-1)*UNIT < i*STEP < u*UNIT
    assert D*UNIT < 17*STEP
    base = table(cpp, 'caps'+str(top))
    assert len(base) == 8
    caps = [base[j % 8] >> (j//8) for j in range(121)]
    for j, c in enumerate(caps):
        assert 0 < c and c**96 < 2**(24*96-top-12*j) < (c+1)**96
    assert (2**56+1)*3**12 < 2**76 and (2**118+1)*3**12 < 2**140
    assert 3**20 < 2**32 and 3**33 < 2**53
    assert (2**53+1)*3**53 < 2**(53+118)
    assert 441+1493 < 2331 and 998+53 < 2331
    assert 694+16*24+F(5, 6)*1493 < 2331
    for k in range(44, 49):
        assert 1691+128*(k-43) <= 2331+96*(k-48)
    for k in range(49, 54):
        assert 2331+96*(k-48) <= min(k*k+45, 2811)
    assert (3*2**52+1)*3**53 < 2**(53+118)
    assert (3*2**52)**96 < 2**(48*96+2868-2331)
    assert 2868 <= 54**2+45
    for r in (2, 4, 5, 8):
        x = 9*2**48+r
        z, j = ((2*x-1)//3, 1) if r != 4 else ((8*x-5)//9, 3)
        assert z < x
        for _ in range(j):
            assert z > 1
            z = step(z)
        assert z == x
    return caps


def public_implications():
    """Arithmetic only. Does NOT certify the Barina or Hercher computations."""
    a, b = ln_interval(2)
    c, d = ln_interval(3)
    # Use the published strict lower range, not the changing live counter.
    R = 2**71-1
    assert 1536*2**60 <= R
    pair = F(1, 2*R)+F(3, 2*(4*R-1))
    assert F(5, 6*R) <= pair <= F(1, R)
    lo = F(103768467013, 65470613321)
    hi = F(10439860591, 6586818670)
    assert lo < c/b and (d+pair/3)/a < hi
    assert hi.numerator*lo.denominator-lo.numerator*hi.denominator == 1
    p, q = lo.numerator+hi.numerator, lo.denominator+hi.denominator
    assert (p, q) == (114208327604, 72057431991)
    assert q < 137500000000
    assert (d+pair/3)/a < F(p+hi.numerator, q+hi.denominator)
    assert (p+lo.numerator, q+lo.denominator) == (217976794617, 137528045312)
    assert (b-c/2)**2/217976794617 < F(9492, 10**17)


def period():
    a, b = ln_interval(2)
    c, d = ln_interval(3)
    R = 2**53
    pair = F(1, 2*R)+F(3, 2*(4*R-1))
    assert F(5, 6*R) <= pair <= F(1, R)
    lo, hi = F(85137581, 53715833), F(187363077, 118212940)
    assert lo < c/b and (d+pair/3)/a < hi
    assert hi.numerator*lo.denominator-lo.numerator*hi.denominator == 1
    assert hi.numerator+lo.numerator == PERIOD
    assert hi.denominator+lo.denominator == 171928773
    drift = b-c/2
    assert drift**2/PERIOD < F(7593, 10**14)
    assert drift/PERIOD < F(5279, 10**13)


def preimages():
    # Independently compare shortest inverse lengths and actual forward
    # parity words, modulo 3^r. The suffix of an all-even run is optional.
    forward = [[17]*(3**r) for r in range(D+1)]
    forward[0][0] = 0
    for x in range(1, 65537):
        y = x
        r = 0
        for j in range(1, 17):
            r += y & 1
            if r > D:
                break
            y = step(y)
            m = 3**r
            if x <= 2**j:
                assert 1 <= y <= m
            u = y % m
            if j < forward[r][u]:
                forward[r][u] = j
    for r in range(1, D+1):
        m = 3**r
        prev = forward[r-1]
        for u in range(m):
            shortest = min([17]+[h+prev[((u << h)-1)//3 % (m//3)]
                                for h in range(1, 17) if (u << h) % 3 == 1])
            assert shortest == forward[r][u]
    for d in range(D+1):
        m = 3**d
        best = [0]*m
        for u in range(m):
            for r in range(1, d+1):
                j = forward[r][u % 3**r]
                best[u] = max(best[u], r*UNIT-j*STEP)
        yield best


def witness(x, a, top, caps, best, half=False):
    b = 25 if top == 41 else 33
    if half:
        assert 2**top <= x < 3*2**(top-1)
    else:
        assert 2**(40 if top == 41 else 48) <= x < 2**top
    assert x % 9 not in (2, 4, 5, 8)
    y, odd = x, 0
    for i in range(1, top+1):
        odd += y & 1
        y = step(y)
        if i == b:
            assert odd == a
        d = min(D, odd if i <= b else odd-a)
        # An inverse may coincide with the current prefix. Only a strict
        # improvement prunes. Ordinary descent is a separate test.
        assert odd*UNIT-i*STEP > 0
        assert odd*UNIT-i*STEP >= best[d][y % 3**d]
    for j, c in enumerate(caps):
        if y*2**24 <= c*x:
            assert y**96 * 2**(top+12*j) <= x**96
            break
        for _ in range(12):
            y = step(y)
    else:
        raise AssertionError((x, 'no descent'))
    y = x
    for h in range(2869):
        if y == 1:
            break
        y = step(y)
    else:
        raise AssertionError((x, 'no arrival'))
    assert h <= (x-1).bit_length()**2+45
    if top == 53:
        assert 2**(h+96*48) <= x**96 * 2**2331
    return j, h


def records(path, width):
    with path.open(encoding='utf8', newline='') as f:
        it = csv.reader(f)
        assert next(it) == ['kind', 'idx', *'abcdefghi'[:width]]
        for k, idx, *rest in it:
            vals = tuple(map(int, rest))
            assert len(vals) == width and min(vals) >= 0
            yield k, int(idx), vals


def verify(main, other, top, report, half=False):
    caps = constants(top)
    best = list(preimages())
    b = 25 if top == 41 else 33
    L = 2**(top-b)
    low = L >> (1 if half or top == 41 else 5)
    rows, bins, projected = {}, defaultdict(dict), []
    for k, i, v in records(main, 9):
        if k == 'jumps':
            assert not any(v[2:]) and v[1] > 0
            assert 0 <= v[0] <= 120 and v[0] not in bins[i]
            bins[i][v[0]] = v[1]
        else:
            assert k in ('lift', 'row', 'tail') and (k, i) not in rows
            projected.append((k, i, v[:4]+v[-1:]))
            if k != 'row':
                assert not any(v[3:])
            rows[k, i] = v
    assert projected == list(records(other, 5))
    live = 1
    for i in range(1, b+1):
        poor, alt, cur = rows.pop(('lift', i))[:3]
        assert poor+alt+cur == 2*live
        live = cur
    expected = set(range(b*STEP//UNIT+1, b+1))
    assert set(bins) == expected
    total = [0]*6
    hardest = []
    for a in sorted(expected):
        poor, alt, good = rows.pop(('tail', a))[:3]
        assert poor+alt+good == L
        record = rows.pop(('row', a))
        size, count, skip, walk, work, wide, j, x, checksum = record
        assert size > 0 and count == good and checksum <= Q
        assert size*max(0, good-low) <= skip+walk <= size*min(good, L-low)
        assert sum(bins[a].values()) == walk and 0 <= wide <= work
        assert sum(u*v for u, v in bins[a].items()) == work
        assert max(bins[a]) == j and walk > 0
        u, h = witness(x, a, top, caps, best, half)
        assert j == u
        hardest.append((j, x, a, h))
        total = [u+v for u, v in zip(total, record)]
        if report:
            print(f'a={a}: {size:,} x {count:,}, skipped {skip:,}, traced {walk:,}, '
                  f'max {j} at {x} (H={h})')
    assert total[0] == live and not rows
    assert sum(total[2:4]) <= (2**b)*(L-low)
    print(f'{top} bits: {live:,} prefixes, {total[2]:,} skipped, {total[3]:,} traced, '
          f'{total[4]:,} blocks ({total[5]:,} wide), longest (j,x,a,H) {max(hardest)}')
    if top == 53 and not half:
        assert total[3] == 9742586933225
        period()
        public_implications()
        print(f'additional cycle: length >= {PERIOD:,}, odd count >= 171,928,773')


def main():
    parser = ArgumentParser()
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--pilot', type=Path, nargs=2, metavar=('TRACE', 'COUNT'))
    parser.add_argument('--replay', type=Path, nargs=2, metavar=('TRACE', 'COUNT'))
    parser.add_argument('--threads', type=int, default=6)
    parser.add_argument('--half', action='store_true')
    args = parser.parse_args()
    assert __debug__ and 1 <= args.threads <= 28
    top = 41 if args.pilot else 53
    files = args.pilot or [HERE/'dual.csv', HERE/'dual_count.csv']
    assert not args.half or args.pilot
    verify(*files, top, args.report, args.half)
    if args.replay:
        for i, binary in enumerate(args.replay):
            opts = (top,) if i else (top, args.threads)
            file_check(binary, opts, files[i], ('half',) if args.half else ())


if __name__ == '__main__':
    main()
