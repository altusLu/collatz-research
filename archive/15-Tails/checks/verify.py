"""Independent scalar checks. Run with Python 3.10+ and assertions enabled."""
import csv
from collections import Counter
from fractions import Fraction
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / '14-Variance' / 'checks'


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]


def bisect_clock(i):
    b = 0
    while 4**(b+1) <= 2**(2*i)*3**(b+1):
        b += 1
    return b


def step(x, sign):
    return (3*x+sign)//2 if x & 1 else x//2


def sample(sign, x, b, h):
    anchors = (1,) if sign == 1 else (1, 5, 17)
    path = [x]
    for _ in range(b+h):
        path.append(step(path[-1], sign))
    z = path[b]
    u = next((j for j in range(h+1) if path[b+j] in anchors), h)
    w = path[b+u]
    vals = path[b:b+u]
    assert len(set(vals)) == u
    a = sum(v & 1 for v in vals)
    num = w << u
    # Test the two opposite rounding rules with unbounded integers.
    if sign == 1:
        assert z*3**a <= num < z*3**(a+1)
    else:
        assert num <= z*3**a < 3*num
    j = (num//z).bit_length()-1
    assert z << j <= num < z << (j+1)
    if sign == 1:
        lo = max(k for k in range(u+1) if 3**k <= 2**j)
        hi = max(k for k in range(u+1) if 3**k < 2**(j+1))
    else:
        lo = min(k for k in range(u+1) if 3**k >= 2**j)
        hi = min(k for k in range(u+1) if 3**k >= 2**(j+1) or k == u)
    assert lo <= a <= hi <= lo+1
    count = sum(v % 2 for v in path[b:b+h])
    end = count-a
    late = int(1 not in path)
    y = w
    for _ in range(2000):
        if y in anchors:
            return count, lo+end, hi+end, late, y
        y = step(y, sign)
    raise AssertionError((sign, x))


def brute(row, b, p):
    i, h, cut, sign = (row[k] for k in ('i','h','cut','sign'))
    m = 2**(i-1)
    acc = Counter()
    for c in range(1, p+1):
        group = [sample(sign, x, b, h) for x in range(c, m+1, p)]
        for u, (a,l,r,s,y) in enumerate(group):
            acc['odd_inputs'] += a
            acc['wide_points'] += l < r
            for v, (a2,l2,r2,s2,y2) in enumerate(group):
                acc['den'] += 1
                acc['lower'] += max(l-r2, l2-r) >= cut
                acc['upper'] += u != v and max(r-l2, r2-l) >= cut
                acc['split'] += s != s2
                acc['diff_component'] += y != y2
                if abs(a-a2) >= cut:
                    acc['large_gap'] += 1
                    acc['both'] += s != s2
                    name = 'same_gap' if y == y2 else f'gap_{min(y,y2)}_{max(y,y2)}'
                    acc[name] += 1
    for name in set(row)-{'sign','i','T','start','h','cut'}:
        assert row[name] == acc[name], (i, sign, h, name, row[name], acc[name])


def algebra():
    for sign, target, period, odd in [(1,1,2,1),(-1,1,1,1),(-1,5,3,2),(-1,17,11,7)]:
        cycle = []
        y = target
        while y not in cycle:
            cycle.append(y)
            y = step(y, sign)
        assert y == target and len(cycle) == period and sum(v%2 for v in cycle) == odd
    assert 2*364+1 == 3**6 and 3*242+1 < 3**6
    # The products bound the one-sign correction even with all smallest odds.
    for s,d in ((1,364),(-1,242)):
        prod = Fraction(1)
        for j in range(1,d+1):
            a = 3*(2*j+1)
            prod *= Fraction(a+s,a)**s
        assert 1 < prod < 3
    assert 97**5 < 256*32**5
    assert Fraction(89,100)*Fraction(4,11) > Fraction(189,100)*Fraction(1,8)
    # Width-one intervals, ordered pairs including the diagonal, cut=1.
    for n in range(1,12):
        assert 2*n*n-n*(n+1) == n*(n-1)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    algebra()
    def key(row):
        return row['sign'], row['i'], row['T']
    gap = {key(row):row for row in rows(OLD/'gap.csv')}
    clocks = {key(row):row for row in rows(OLD/'windows.csv') if row['rule'] <= 2}
    data = rows(HERE/'terminal.csv')
    expected = {(s,i,h*i) for s in (-1,1) for i in range(10,29) for h in (5,8,12)}
    assert len(data) == len(expected) and {key(row) for row in data} == expected
    total = direct = old = 0
    for row in data:
        sign,i,t = key(row)
        m,p = 2**(i-1), 2**(13*i//25+isqrt(i))
        b = bisect_clock(i)
        den = m*m//p
        assert row['start'] == b and row['h'] == t-b and row['cut'] == (t-b+7)//8
        assert row['den'] == den and 0 <= row['wide_points'] <= m
        assert 0 <= row['lower'] <= row['large_gap'] <= row['upper'] <= den-m
        assert all(0 <= row[k] <= den-m and row[k]%2 == 0 for k in
                   ('split','both','lower','upper','large_gap','diff_component','same_gap',
                    'gap_1_5','gap_1_17','gap_5_17'))
        assert row['both'] <= min(row['split'],row['large_gap'])
        assert row['large_gap'] == row['same_gap']+row['gap_1_5']+row['gap_1_17']+row['gap_5_17']
        assert row['large_gap']-row['same_gap'] <= row['diff_component']
        clock = clocks[key(row)]
        assert den == clock['den'] and row['split'] == 2*clock['within']
        assert row['diff_component'] >= 2*clock['permanent']
        assert row['gap_1_5'] <= 2*clock['v5'] and row['gap_1_17'] <= 2*clock['v17']
        if sign == 1:
            assert row['diff_component'] == 0
        if key(row) in gap:
            old += 1
            other = gap[key(row)]
            for name in set(row) & set(other):
                assert row[name] == other[name], (key(row),name)
        if i <= 16:
            brute(row,b,p)
            total += den
            direct += 1
    print(f'OK rows={len(data)}, old gaps={old}, scalar rows={direct}, ordered pairs={total}')


if __name__ == '__main__':
    main()
