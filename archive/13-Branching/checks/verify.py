"""Audit cutoff residuals and build the two counting measures. Standard library."""
import argparse
import csv
from collections import defaultdict
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / '12-Diagnostics' / 'checks'
sys.path.insert(0, str(OLD))
from lifts import back, step, table, walk


def fast_paths(c, P, R, a):
    # Exact independent check. Never consult the native clock table.
    union = set()
    lengths = []
    for q in range(R, 2 * R):
        z = c + P * q
        path = [z]
        for _ in range(a):
            if z == 1:
                break
            z = step(z)
            path.append(z)
        if z == 1:
            union.update(path)
            lengths.append(len(path) - 1)
    return union, len(lengths), max(lengths)


def summary(i, label, size, points, weighted_late):
    total = sum(w for r, w in points)

    def count(test):
        return sum(w for r, w in points if test(r))

    def quant(key, percent):
        acc = 0
        for z, w in sorted((r[key], w) for r, w in points):
            acc += w
            if 100 * acc >= total * percent:
                return z
        return ''

    hard = count(lambda r: r['remaining'] > r['a'])
    local = count(lambda r: r['max_fast'] < r['remaining'] <= r['a'])
    spatial = count(lambda r: r['remaining'] <= r['max_fast'])
    assert total == hard + local + spatial
    data = dict(i=i, measure=label, size=size, late=weighted_late, missed=total,
                hard=hard, local_only=local, spatial=spatial,
                endpoint_le100=count(lambda r: r['endpoint'] <= 100),
                endpoint_gt1M=count(lambda r: r['endpoint'] > 10**6),
                join_le100=count(lambda r: r['first_join'] <= 100),
                extra_le10=count(lambda r: r['extra'] <= 10))
    for field in ('endpoint', 'remaining', 'extra', 'first_join'):
        for col, p in (('min', 0), ('p50', 50), ('p90', 90), ('max', 100)):
            data[field + '_' + col] = quant(field, p)
    return data


def run(full, write, replay):
    data = table(HERE / 'residual.csv')
    if replay:
        assert table(replay) == data
    keys = [(r['i'], r['c'], r['q']) for r in data]
    assert keys == sorted(set(keys))
    assert all(23 <= i <= 36 for i, c, q in keys)
    grouped = defaultdict(lambda: defaultdict(list))
    for r in data:
        grouped[r['i']][r['c']].append(r)
    results = []
    checked = 0
    mult = {}
    for old in table(OLD / 'progressions.csv'):
        i, k, s, P, R = (old[j] for j in ('L', 'k', 'odd', 'P', 'R'))
        if i < 23:
            continue
        if (k, s) not in mult:
            mult[k, s] = back(k, s, 1)
        weights = mult[k, s]
        assert sum(weights.values()) == comb(k, s) == old['classes']
        assert not (old['empty_units'] or old['ontime_no_fast'] or old['unrealized_misses'])
        assert len(grouped[i]) == old['bad_states']
        points = []
        for j, (c, rows) in enumerate(grouped[i].items()):
            assert 0 < c < P and c % 3 and weights[c] > 0
            t, a = 8 * i - k, 5 * i - k
            direct = full or j % 100 == 0 or c == 35
            if direct:
                union, n, h = fast_paths(c, P, R, a)
                checked += 1
            for r in rows:
                assert (k, s, a, t) == tuple(r[v] for v in ('k', 's', 'a', 't'))
                assert 0 <= r['q'] < R and r['v'] == c + r['q'] * P
                path = walk(r['v'], r['K'])
                assert path.index(1) == r['K'] and path[t] == r['endpoint']
                assert 1 <= r['extra'] <= r['remaining'] == r['K'] - t
                assert 0 < r['fast'] <= R and 0 < r['max_fast'] <= a
                assert path[t + r['extra']] == r['first_join']
                if direct:
                    assert (n, h) == (r['fast'], r['max_fast'])
                    assert next(b for b, z in enumerate(path) if z in union) == t + r['extra']
                points.append((r, weights[c]))
        for j in (1, 2):
            assert sum(r['c'] % 3 == j for r, w in points) == old['unit_miss' + str(j)]
        assert sum(w for r, w in points) == old['late_missed'] == old['uncovered']
        results.append(summary(i, 'V', 2 * (P // 3) * R, [(r, 1) for r, w in points], ''))
        results.append(summary(i, 'Z', old['classes'] * R, points, old['late']))
    assert [r['i'] for r in results[::2]] == list(range(23, 37))
    path = HERE / 'residual-summary.csv'
    if write:
        with path.open('w', newline='', encoding='ascii') as f:
            out = csv.DictWriter(f, fieldnames=results[0], lineterminator='\n')
            out.writeheader()
            out.writerows(results)
    with path.open(newline='', encoding='ascii') as f:
        assert list(csv.DictReader(f)) == [{k: str(v) for k, v in r.items()} for r in results]
    print('Verified', len(data), 'misses,', checked, 'fast unions,', len(results), 'summary rows.')


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O to enable the checks.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--full', action='store_true', help='rebuild every affected fast union in Python')
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--replay', type=Path, help='compare independent native rerun CSV')
    opt = ap.parse_args()
    run(opt.full, opt.write, opt.replay)
