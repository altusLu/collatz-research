"""Verify the census, compare with Work and derive exact conditional pair weights."""
import argparse
from array import array
from collections import defaultdict
import csv
from fractions import Fraction as F
from math import isqrt, log2, fsum
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def summary(L, s, rows):
    N, M = 1 << L, (1 << (52 * L // 100 + s)) * 3**s
    assert sum(r['cells'] for r in rows) == min(M, N)
    assert sum(r['cells'] * r['size'] for r in rows) == N
    assert len({(r['size'], r['slow']) for r in rows}) == len(rows)
    assert len({r['max_K'] for r in rows}) == 1
    b_total = mid = errors = singleton = cross = met = missed_late = 0
    q = twoB = hit = e_met = e_miss = F(0)
    entropy = []
    for r in rows:
        k, b, c = r['size'], r['slow'], r['cells']
        a, m, u = k - b, r['cross_met'], r['slow_disjoint']
        assert r['modulus'] == M and k in (N//M, N//M+1) and k > 0
        assert c > 0 and 0 <= b <= k and 0 <= m <= a*b*c
        assert 0 <= u <= c*b*(b-1)//2 and 0 <= r['mid'] <= c*b
        assert m <= r['mid']*a
        b_total += b*c
        mid += r['mid']
        errors += min(a,b)*c
        singleton += c if k == 1 else 0
        cross += a*b*c
        met += m
        missed_late += u
        entropy.extend(c*x*log2(k/x) for x in (a,b) if x)
        twoB += F(2*a*b*c, k*N)
        hit += F(2*m, k*N)
        q += F(2*(a*b*c-m+u), k*N)
        e_met += F(m, max(a,b)*N)
        e_miss += F(a*b*c-m, max(a,b)*N)
    e, late = F(errors,N), F(mid,N)
    J = fsum(entropy)/N
    assert e_met + e_miss == e and e_miss <= q and e_met <= late
    assert e <= q + late and e <= twoB <= q + 2*late
    assert 2*e - 1e-12 <= J <= sum(x*log2(1/x) for x in (float(e),1-float(e)) if x) + 1e-12
    distinct = 1 - F(min(M, N), N)
    null = F(2*b_total*(N-b_total), N*(N-1))
    return dict(L=L, s=s, N=N, modulus=M, max_K=rows[0]['max_K'], slow=b_total,
                mid=mid, over_16L=b_total-mid, minority=errors, singletons=singleton,
                cross_pairs=cross, cross_met=met, slow_disjoint=missed_late,
                e=e, J_bits=J, twoB=twoB, q=q, e_matched=e_met, e_unmatched=e_miss,
                q_plus_mid=q+late, p_distinct=distinct,
                q_distinct=q/distinct if distinct else None,
                twoB_distinct=twoB/distinct if distinct else None, shuffled_different=null,
                meet_given_different=hit/twoB if twoB else None)


def work_checks(results):
    lines = (ROOT/'00-Checks/pairs.log').read_text(encoding='utf8').splitlines()
    for line in lines[1:]:
        L,s,e,b,q,twice = line.split()
        r = results[int(L),int(s)]
        assert (r['e'],r['twoB'],r['q'],F(2*r['mid'],r['N'])) == tuple(map(F,(e,b,q,twice)))
    for line in (ROOT/'00-Checks/minority.log').read_text(encoding='utf8').splitlines()[1:]:
        L,s,b,e,_,_,entropy = line.split()
        r = results[int(L),int(s)]
        assert (r['slow'],r['minority']) == (int(b),int(e))
        assert abs(r['J_bits']-float(entropy)) < 5.1e-10
    with (ROOT/'06-Entry/checks/timeouts.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            key = int(row['L']),int(row['s'])
            if key in results:
                assert abs(results[key]['J_bits']-float(row['J'])) < 1e-12
    assert results[24,4]['max_K'] == 441
    print(f'Work: {len(lines)-1} rational comparisons, 8 minority counts and overlapping VI entropies OK')


def direct(L, s, rows):
    # A separate path-set check. No endpoint shortcut, block jumps or time alignment.
    N, t, M = 1 << L, 8*L, rows[0]['modulus']
    K = array('H',[0])*(N+1)
    def step(x):
        return (3*x+1)//2 if x & 1 else x//2
    for x in range(2,N+1):
        if x % 2 == 0:
            K[x] = 1 + K[x//2]
            continue
        y = (3*x+1)//2
        j = 1
        while y >= x:
            y = step(y)
            j += 1
            assert j < 10000
        K[x] = j + K[y]
    assert max(K) == rows[0]['max_K']
    def window(x):
        out = {x}
        for _ in range(t):
            x = step(x)
            out.add(x)
        return out
    table = defaultdict(lambda: [0,0,0,0])
    for r in range(1,min(M,N)+1):
        cell = range(r,N+1,M)
        slow = [x for x in cell if K[x]>t]
        v = table[len(cell),len(slow)]
        v[0] += 1
        for y in slow:
            v[1] += K[y] <= 2*t
            path = window(y)
            for x in cell:
                if K[x] <= t:
                    v[2] += not path.isdisjoint(window(x))
                elif x < y:
                    v[3] += path.isdisjoint(window(x))
    assert table == {(r['size'],r['slow']):[r[k] for k in ('cells','mid','cross_met','slow_disjoint')]
                     for r in rows}
    print(f'Direct window check L={L}, s={s}: all {N} starts OK')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--direct24',action='store_true',help='slow independent set intersection check')
    parser.add_argument('--write',action='store_true',help='regenerate summary.csv')
    args = parser.parse_args()
    data = defaultdict(list)
    with (HERE/'cells.csv').open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            r = {k:int(v) for k,v in row.items()}
            data[r['L'],r['s']].append(r)
    assert set(data) == {(L,isqrt(L)) for L in range(1,29)} | {(L,1) for L in [*range(1,21),24]}
    results = {key:summary(*key,rows) for key,rows in sorted(data.items())}
    work_checks(results)
    for key in [(7,1),(14,1),(21,4)] if args.direct24 else [(7,1),(14,1)]:
        direct(*key,data[key])
    if args.direct24:
        direct(24,4,data[24,4])
    def formatted(v):
        if v is None:
            return ''
        if isinstance(v, (F,float)):
            return format(float(v),'.15g')
        return str(v)
    out = [{k:formatted(v) for k,v in row.items()} for row in results.values()]
    file = HERE/'summary.csv'
    if args.write:
        with file.open('w',encoding='utf8',newline='') as f:
            w = csv.DictWriter(f,fieldnames=list(out[0]))
            w.writeheader()
            w.writerows(out)
    with file.open(encoding='utf8') as f:
        saved = list(csv.DictReader(f))
    assert len(saved) == len(out)
    for u,v in zip(saved,out):
        assert u.keys() == v.keys()
        for k in v:
            if u[k] != v[k]:
                assert k == 'J_bits' and abs(float(u[k])-float(v[k])) < 1e-13
    print(f'{len(results)} rows with exact pair and minority identities verified.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    main()
