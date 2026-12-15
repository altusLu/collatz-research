"""Exact smaller-scale tests for (49). Only r and s are fully enumerated."""
import argparse
from bisect import bisect_right
import csv
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
from large import SIZES, advance, pars

FILE = Path(__file__).with_suffix('.csv')


def inputs(sign):
    anchors = (1,) if sign == 1 else (1,5,17)
    memo = {x:(0,0,x) for x in anchors}

    def entry(x):
        path = []
        while x not in memo:
            if len(path) >= 10000:
                raise RuntimeError("anchor not reached")
            path.append(x)
            x = (3*x+sign)//2 if x & 1 else x//2
        d,n,w = memo[x]
        for v in reversed(path):
            d += 1
            n += v & 1
            if v < 2**19:
                memo[v] = (d,n,w)
        return d,n,w

    @lru_cache(None)
    def tail(root,steps):
        return advance(root, steps, sign)[1]

    def count(x,h):
        d,n,w = entry(x)
        if d<=h:
            return n+tail(w,h-d)
        return advance(x,h,sign)[1]
    return count


def row(i, j, name, sign, count):
    _,_,h = pars(i)
    k = 13*j//25 + isqrt(j)
    m,p,cut = 1 << (j-1), 1 << k, (h+7)//8
    den = m*m//p
    gap = ss = total = 0
    minimum,maximum = h,0
    for c in range(1,p+1):
        values = sorted(count(x,h) for x in range(c,m+1,p))
        minimum = min(minimum,values[0])
        maximum = max(maximum,values[-1])
        n = len(values)
        one = sum(values)
        total += one
        two = sum(v*v for v in values)
        # Both directions, denominator includes all diagonal pairs.
        gc = 2*sum(bisect_right(values,v-cut) for v in values)
        sq = 2*(n*two-one*one)
        if j<=12:
            plain = sorted(advance(x,h,sign)[1] for x in range(c,m+1,p))
            assert plain == values
            assert gc == sum(abs(a-b)>=cut for a,b in product(plain,repeat=2))
            assert sq == sum((a-b)**2 for a,b in product(plain,repeat=2))
        gap += gc
        ss += sq
    assert gap*cut**2 <= ss <= den*(maximum-minimum)**2
    assert 0 <= gap <= den-m
    return dict(i=i,sign=sign,scale=name,j=j,k=k,h=h,cut=cut,M=m,R=m//p,
                den=den,total=total,minimum=minimum,maximum=maximum,gap=gap,sum_sq=ss)


def make():
    result = []
    for sign in (1,-1):
        count = inputs(sign)
        for L,_ in SIZES:
            for i in (L,89*L//100):
                r = i.bit_length()-1+5
                for name,j in (('r',r), ('s',89*r//100)):
                    result.append(row(i,j,name,sign,count))
    return result


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    arg = argparse.ArgumentParser()
    arg.add_argument('--write', action='store_true')
    change = arg.parse_args().write
    result = make()
    if change:
        with FILE.open('w',encoding='ascii',newline='') as fout:
            writer = csv.DictWriter(fout,fieldnames=list(result[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(result)
    with FILE.open(encoding='ascii',newline='') as fin:
        assert list(csv.DictReader(fin)) == [{k:str(v) for k,v in r.items()} for r in result]
    print('OK rows',len(result),'starts',sum(r['M'] for r in result),
          'ordered pairs',sum(r['den'] for r in result))


if __name__ == '__main__':
    main()
