"""Independent forward verification by odd starting residues, without modular inverses."""
import csv
from collections import Counter
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def read(name):
    with (HERE/name).open(encoding='ascii') as f:
        return [{k:(v if k=='word' else int(v)) for k,v in row.items()} for row in csv.DictReader(f)]


def follow(x, count):
    word = []
    for _ in range(count):
        v = 3*x+1
        e = (v & -v).bit_length()-1
        word.append(e)
        x = v >> e
    return x,'-'.join(map(str,word))


def forward(d):
    """Each word has a unique odd representative x in [1, 2^(E+1))."""
    m = 3**d
    B = m.bit_length()-1
    caps = [(3**i).bit_length()-1 for i in range(1,d+1)]
    minima = bytearray([255])*m
    maxima, growth = {}, {}
    nwords = 0
    for start in range(1,2 << B,2):
        y, E, good = start,0,True
        for cap in caps:
            v = 3*y+1
            f = (v & -v).bit_length()-1
            E += f
            if E > B:
                break
            y = v >> f
            if E > cap:
                good = False
        if E > B or start >= (2 << E):
            continue
        nwords += 1
        C, r = (y << E)-m*start, y%m
        if E < minima[r]:
            minima[r] = E
        key = r,E
        if C > maxima.get(key,0):
            maxima[key] = C
        if good:
            growth[start] = (r,E,C)
    assert nwords == comb(B,d)
    ties = {x:(r,E,C) for x,(r,E,C) in growth.items() if C == maxima[r,E]}
    kept = {x:(r,E,C) for x,(r,E,C) in ties.items() if E == minima[r]}
    return minima,len(growth),len(ties),kept


def main():
    rows = read('depths.csv')
    archived = (ROOT/'07-Tensor/checks/paths.log').read_text(encoding='utf8').splitlines()
    assert len(rows)==15 and len(archived)==14
    for row,old in zip(rows,archived[1:]):
        assert [row[k] for k in ('d','Emax','growth','tied','same_depth')]==list(map(int,old.split()))
    minima = {}
    for d,row in enumerate(rows,1):
        minima[d],g,t,words = forward(d)
        assert (d,g,t,len(words)) == (row['d'],row['growth'],row['tied'],row['same_depth'])
        left = {x for x,(r,E,C) in words.items() if all(
            (3**d << minima[j][r%3**j]) >= (3**j << E) for j in range(1,d))}
        assert len(left) == row['shorter']
        assert sum(1 << (row['Emax']-words[x][1]) for x in left) == row['odd_numerator']
        assert row['odd_denominator'] == 1 << row['Emax']
        if d==13:
            observed,remaining = words,left
        print(f'Forward d={d}: {len(words)} -> {len(left)}',flush=True)

    killed,kept = read('witnesses13.csv'),read('survivors13.csv')
    seen,distribution,weights = set(),Counter(),Counter()
    M = 3**13
    for row in killed+kept:
        r,E,C,x,y = (row[k] for k in ('r','E','C','x','y'))
        a = x%(2 << E)
        assert a not in seen and observed[a] == (r,E,C)
        seen.add(a)
        assert x > 100 and x%2 and y%M==r and (y<<E) == M*x+C
        assert follow(x,13) == (y,row['word'])
        if 'z' in row:
            h,F,D,z = (row[k] for k in ('h','F','D','z'))
            assert a not in remaining and 0 < z < x and 0 < h < 13
            assert (y<<F) == 3**h*z+D and (M<<F) < (3**h << E)
            end,word = follow(z,h)
            assert end == y and sum(map(int,word.split('-')))==F
            continue
        assert a in remaining
        mask = 0
        for j in range(9):
            Y = r+M*j
            if not Y%2:
                Y += 9*M
            X = ((Y<<E)-C)//M
            assert X%2 and follow(X,13)==(Y,row['word'])
            passes = all((M << minima[h][Y%3**h]) >= (3**h << E) for h in (14,15))
            assert passes == (X%9 in {0,1,3,6,7})
            mask |= int(passes) << j
        count = bin(mask).count('1')
        assert mask == row['mask'] and count == 5
        distribution[count] += 1
        weights[count] += count << (20-E)
    assert seen == set(observed)
    for v in read('lifts13.csv'):
        assert (v['words'],v['odd_numerator'],v['odd_denominator']) == (
            distribution[v['allowed']],weights[v['allowed']],9 << 20)
    print(f'{len(killed)} witnesses and {9*len(kept)} terminal lifts checked by forward iteration.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    main()
