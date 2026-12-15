"""Actual tilted candidates and earliest meetings. All costs use integer powers."""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

from cycles import ln_interval
from finite import result
from math import isqrt

HERE = Path(__file__).resolve().parent
B, C, S, LIMIT = 7*2**19, 65536, 2**96, 1100
UNIT, SLOPE = 2**40, 693704015116
NONE = (0, 0, 0, 0)


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def constants():
    a, b = ln_interval(2)
    c, d = ln_interval(3)
    assert B*a/32 >= F(7*C, 6) and F(1, 3*2**24) < a/(7*C)
    assert 1+F(2*B, 31) < 4*C
    assert F(313, 5000)-(2-F(313, 5000))/32 == F(329, 160000)
    assert SLOPE < UNIT*(C-1)*a/(C*d) <= UNIT*(C-1)*b/(C*c) < SLOPE+1
    # For the first 400 steps even the closest pair of distinct multipliers
    # pays for the unpriced time shift, with room for both affine offsets.
    p3 = 1
    for j in range(1, 402):
        p2 = 1 << j
        while p3*3 < p2:
            p3 *= 3
        assert p3 < p2 < 3*p3
        delta = min(1-F(p3, p2), 1-F(p2, 3*p3))
        sufficient = delta > F(32*j, B)+F(800, 3*2**24)
        assert sufficient == (j <= 400)
    for i in range(1, LIMIT+1):
        k = SLOPE*i//UNIT
        assert k < i*(C-1)*a/(C*d) <= i*(C-1)*b/(C*c) < k+1
    for v, u in ((15601, 24727), (31867, 50508), (79335, 125743),
                 (111202, 176251), (190537, 301994), (10590737, 16785921),
                 (10781274, 17087915), (42934559, 68049666), (53715833, 85137581)):
        assert F(u, v)-F(1, v*v) < c/b < d/a < F(u, v)+F(1, v*v)
    assert 190537**2 < 2**36 and B+LIMIT < 2**22


def trajectory(x, cutoff):
    seq = [x]
    odd = 0
    for i in range(1, LIMIT+1):
        odd += x % 2
        x = step(x)
        if x <= cutoff or odd*UNIT <= i*SLOPE:
            return seq
        seq.append(x)
    raise AssertionError('slope failure too late')


def read(path, pilot, wide=False):
    bound, bottom, start = (65536, 128, 28) if pilot else (31867**2, 2**24, 140)
    if wide:
        bound, bottom, start = 190537**2, 2**24, 165
    data = {}
    with path.open(encoding='ascii', newline='') as f:
        for row in csv.DictReader(f):
            b, k, h, y, i, j, bh, by, bi, bj, gh, gy, gi, gj, fh, fy, fi, fj = map(int, row.values())
            assert bottom < b <= bound and b % 3 and b not in data
            t = trajectory(b, bottom)
            assert start < k == len(t)
            for u, a, r, s, cost in [(h, y, i, j, h), (bh, by, bi, bj, bh),
                                     (gh, gy, gi, gj, abs(gi-gj)),
                                     (fh, fy, fi, fj, 0)]:
                if not u:
                    assert (u, a, r, s) == NONE
                    continue
                assert 0 < a < b and a % 3 and u == max(r, s) < k
                assert a*(B+cost)**32 <= b*B**32
                z = a
                for pos in range(1, s+1):
                    z = step(z)
                    assert z*(B+pos)**32 > a*B**32
                assert t[r] == z
            if bh:
                assert bi == 0 and 0 < h <= bh
            if h:
                assert 0 < gh <= h
            if gh:
                assert 0 < fh <= gh
            if not pilot and 0 < fh <= 400:
                assert gh == fh
            data[b] = (k, (h, y, i, j), (bh, by, bi, bj), (gh, gy, gi, gj), (fh, fy, fi, fj))
    if not pilot:
        assert len(data) == (317279 if wide else 26174)
        assert all(h[0] == gap[0] == free[0] for _, h, _, gap, free in data.values())
        for b, t, y, a, H in ((95592191, 368, 78255547, 232, 591),
                              (3136510111, 444, 2710690535, 280, 588),
                              (14500812391, 547, 12729682859, 345, 744)):
            if b <= bound:
                assert data[b][0] == t
                x = b
                k = 0
                for j in range(1, H+1):
                    assert x != 1
                    k += x % 2
                    x = step(x)
                    if j == t:
                        assert (x, k) == (y, a)
                assert x == 1
    assert list(data) == sorted(data) and data
    return data


def brute(data):
    # Unlike the C++ sieve, follow every smaller unit even after it falls.
    ends = defaultdict(list)
    sources = {}
    for b in range(129, 65537):
        if b % 3:
            path = trajectory(b, 128)
            if len(path) > 28:
                sources[b] = [len(path), NONE, NONE, NONE, NONE]
                for i, z in enumerate(path):
                    ends[z].append((b, i))
    assert list(sources) == list(data)
    max_time = max(q[0] for q in sources.values())
    factors = [(B+h)**32 for h in range(max_time)]
    for y in range(1, 65536):
        if not y % 3:
            continue
        z = y
        for j in range(max_time):
            for b, i in ends.get(z, ()):
                h = max(i, j)
                if y >= b or h >= sources[b][0]:
                    continue
                row = (h, y, i, j)
                for which in ((1, 2, 3, 4) if i == 0 else (1, 3, 4)):
                    cost = 0 if which == 4 else abs(i-j) if which == 3 else h
                    if y*factors[cost] > b*factors[0]:
                        continue
                    if sources[b][which] == NONE or row < sources[b][which]:
                        sources[b][which] = row
            z = step(z)
    assert {b:tuple(v) for b, v in sources.items()} == data
    print('Every pilot source compared even after descent:', len(data))


def evaluate(data, report, write, wide=False):
    rows = []
    for v in ((79335, 111202, 190537) if wide else (15601, 31867)):
        R = v*v
        cut = 5*(R-1).bit_length()
        selected = {b:r for b, r in data.items() if b <= R}
        limit = max(h if h else k for k, (h, *_), *_ in selected.values())
        reduced = max(gh if gh else k for k, _, _, (gh, *_), _ in selected.values())
        free_last = max(fh if fh else k for k, _, _, _, (fh, *_) in selected.values())
        last = max(k for k, *_ in selected.values())
        times = {cut, 180, 240, 300, 360, 420, 480, 540, 600,
                 reduced-1, reduced, limit-1, limit, last-1, last, free_last-1, free_last}
        first_ok = {}
        # Running ungrouped counts and weights for the first sufficient time.
        changes = defaultdict(Counter)
        for b, (f, (h, *_), _, (gh, *_), (fh, *_)) in selected.items():
            for name, k in [('raw', f), ('screen', h or f), ('gap', gh or f), ('free', fh or f)]:
                if k > cut:
                    changes[k][name] += S//b+1
                    changes[cut][name] -= S//b+1
        upper = Counter()
        for t in range(cut, last+1):
            upper.update(changes[t])
            for name in ('raw', 'screen', 'gap', 'free'):
                if name not in first_ok and -upper[name]*16*C*v <= S:
                    first_ok[name] = t
        assert len(first_ok) == 4
        for w in first_ok.values():
            times.update((w-1, w))
        if report:
            print(f'v={v}, R={R}, floor(v^(5/4))={isqrt(isqrt(v**5))}, '
                  f'first sufficient times {first_ok}')
        times = sorted(q for q in times if cut <= q <= last)
        ends = {t:{} for t in times}
        for b, (k, *_) in selected.items():
            if k <= cut:
                continue
            z = b
            for j in range(1, k):
                z = step(z)
                if j in ends:
                    ends[j][b] = z
        for t in times:
            raw = ends[t]
            back = 0
            screen, gap, free = {}, {}, {}
            for b, z in raw.items():
                k, (h, *_), (bh, *_), (gh, *_), (fh, *_) = selected[b]
                if bh and t >= bh:
                    back += 1
                if not h or t < h:
                    screen[b] = z
                if not gh or t < gh:
                    gap[b] = z
                if not fh or t < fh:
                    free[b] = z
            row = dict(v=v, t=t, backward_deleted=back)
            for name, choices in [('raw', raw), ('screen', screen), ('gap', gap), ('free', free)]:
                one = {}
                for b, z in choices.items():
                    one.setdefault(z, b)
                for suf, ys in (('', choices), ('_merged', tuple(one.values()))):
                    label = name+suf
                    s = sum(S//b for b in ys)
                    n = len(ys)
                    row[label] = n
                    row[label+'_weight'] = s
                    if not suf:
                        assert (t >= first_ok[name]) == ((s+n)*16*C*v <= S)
                        if t < first_ok[name]:
                            assert s*16*C*v > S
            assert row['raw'] >= back+row['screen']
            assert row['raw_merged'] >= row['screen_merged']
            assert row['gap'] == row['gap_merged'] <= row['screen_merged']
            assert row['free'] == row['free_merged'] <= row['gap']
            row['least'] = min(free, default=0)
            rows.append(row)
            if report:
                print(t, row['raw'], back, row['screen'], row['gap'], row['free'],
                      f"{row['raw_weight']/S:.10g}", f"{row['screen_weight']/S:.10g}",
                      f"{row['gap_weight']/S:.10g}", row['least'])
    result('meeting_wide_rows.csv' if wide else 'meeting_rows.csv', rows, write)
    print('Meeting checks:', len(data), 'sources,', len(rows), 'summary rows.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pilot', type=Path)
    parser.add_argument('--skip-wide', action='store_true')
    parser.add_argument('--replay', type=Path)
    parser.add_argument('--threads', type=int, default=6)
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--write', action='store_true')
    opt = parser.parse_args()
    assert __debug__ and 1 <= opt.threads <= 28
    constants()
    path = opt.pilot or HERE/'meeting.csv'
    data = read(path, bool(opt.pilot))
    if opt.pilot:
        brute(data)
    else:
        evaluate(data, opt.report, opt.write)
        if not opt.skip_wide:
            large = read(HERE/'meeting_wide.csv', False, True)
            assert {b:r for b,r in data.items() if r[0] > 165} == {
                b:r for b,r in large.items() if b <= 31867**2}
            evaluate(large, opt.report, opt.write, True)
    if opt.replay:
        with TemporaryDirectory() as tmp:
            modes = ['pilot'] if opt.pilot else ['pilot', 'full']
            if not opt.pilot and not opt.skip_wide:
                modes.append('wide')
            for mode in modes:
                dest = Path(tmp)/(mode+'.csv')
                subprocess.run([str(opt.replay.resolve()), mode, str(opt.threads),
                                str(dest)], check=True)
                if mode == 'pilot' and not opt.pilot:
                    brute(read(dest, True))
                else:
                    target = HERE/'meeting_wide.csv' if mode == 'wide' else path
                    assert dest.read_bytes() == target.read_bytes()


if __name__ == '__main__':
    main()
