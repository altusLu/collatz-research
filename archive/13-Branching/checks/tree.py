"""Exact mod-9 transfer and certified (outward rounded) lifted tree weights."""
from fractions import Fraction
import argparse
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
UNITS = (1, 2, 4, 5, 7, 8)
SCALE = 1 << 64
CUT = 64
DEPTH = 10


def matrix():
    mat = []
    for z in UNITS:
        row = {y: Fraction() for y in UNITS}
        for lift in (z, z + 9, z + 18):
            for e in range(1, 19):
                a = (2**e * lift - 1) % 27
                if a % 3 == 0 and a // 3 in row:
                    row[a // 3] += Fraction(1 << (18 - e), (1 << 18) - 1)
        mat.append(list(row.values()))
    assert [21 * sum(r) for r in mat] == [20, 40, 17, 10, 5, 34]
    assert [sum(col) for col in zip(*mat)] == [1] * 6
    return [dict(z=z, **{'to_' + str(y): w for y, w in zip(UNITS, row)}, total=sum(row))
            for z, row in zip(UNITS, mat)]


def lift(prev):
    # prev indexes all residues modulo p. Zero on nonunits.
    p = len(prev)
    mod = 3 * p
    # Each tuple encloses H and A in units of 2^(-64).
    out = [(0, 0, 0, 0)] * mod
    tail_h = 3 * max(v[1] for v in prev)
    tail_a = 3 * max(v[3] for v in prev)
    up = (1 << CUT) - 1
    for z in range(1, mod):
        if not z % 3:
            continue
        first = 2 if z % 3 == 1 else 1
        w = (z << first) % mod
        lo = hi = al = ah = 0
        for e in range(first, CUT + 1, 2):
            v = prev[w // 3]  # w == 1 mod 3
            lo += v[0] << (CUT - e)
            hi += v[1] << (CUT - e)
            al += v[2] << (CUT - e)
            ah += v[3] << (CUT - e)
            w = (4 * w) % mod
        out[z] = ((3 * lo) >> CUT, (3 * hi + tail_h + up) >> CUT,
                  max(SCALE, (3 * al) >> CUT), max(SCALE, (3 * ah + tail_a + up) >> CUT))
    return out


def bounds():
    unit = (SCALE,) * 4
    values = [(0,) * 4, unit, unit]
    for d in range(1, DEPTH + 1):
        values = lift(values)
        rows = [v for z, v in enumerate(values) if z % 3]
        n = len(rows)
        assert n == 2 * 3**d
        assert all(0 < l <= h and l <= al <= ah and h <= ah for l, h, al, ah in rows)
        assert sum(v[0] for v in rows) <= n * SCALE <= sum(v[1] for v in rows)
        assert values[-1][1] * 2**d >= SCALE * 3**d
        record = dict(depth=d, modulus=len(values), units=n, scale=SCALE)
        for b, side in enumerate(('lo', 'hi')):
            record.update({
                'min_H_' + side: min(v[b] for v in rows),
                'max_H_' + side: max(v[b] for v in rows),
                'total_H_' + side: sum(v[b] for v in rows),
                'total_A_' + side: sum(v[2+b] for v in rows),
                'one_H_' + side: values[1][b],
                'minus_one_H_' + side: values[-1][b],
                'max_A_' + side: max(v[2+b] for v in rows)})
        # Extra factor from stopping at intermediate nodes, over *all*
        # fixed depths at that same residue (including depth zero).
        # Ratios to max_{j<=d} H_j are computed below.
        yield record, values


def diagnostics():
    best = [(0, 0), (SCALE, SCALE), (SCALE, SCALE)]
    for record, values in bounds():
        best = [(max(v[0], best[z % len(best)][0]), max(v[1], best[z % len(best)][1]))
                for z, v in enumerate(values)]
        for b, side in enumerate(('lo', 'hi')):
            maximum = 0
            for z, v in enumerate(values):
                if z % 3:
                    denom = best[z][1-b]
                    ratio = (SCALE * v[2+b] + b * (denom-1)) // denom
                    maximum = max(maximum, ratio)
            record['max_stop_over_best_' + side] = maximum
        yield record


def check(name, data, write):
    file = HERE / (name + '.csv')
    if write:
        with file.open('w', encoding='ascii', newline='') as fp:
            out = csv.DictWriter(fp, fieldnames=data[0], lineterminator='\n')
            out.writeheader()
            out.writerows(data)
    with file.open(encoding='ascii', newline='') as fp:
        assert list(csv.DictReader(fp)) == [{k: str(v) for k, v in r.items()} for r in data]


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O to enable the checks.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    opt = ap.parse_args()
    check('matrix', matrix(), opt.write)
    records = list(diagnostics())
    check('tree', records, opt.write)
    print('depth  min H    mean A    max stop/best   H(+1)   H(-1)    (display rounded)')
    for r in records:
        print(r['depth'], *(round(r[name + '_lo'] / SCALE / div, 6) for name, div in
                            [('min_H', 1), ('total_A', r['units']), ('max_stop_over_best', 1),
                             ('one_H', 1), ('minus_one_H', 1)]))
