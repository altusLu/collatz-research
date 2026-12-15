"""逐对、精确地检查总览第 5 页的有限不等式，使用 Python 标准库。
每类抽样权重取该类起点个数除以总样本量。每类内有放回抽取两点。
"""
from collections import defaultdict
from fractions import Fraction
from math import isqrt

def orbit(n, t):
    small = {n}
    hit = 0 if n == 1 else None
    for j in range(1, 2*t+1):
        n = (3*n+1)//2 if n%2 else n//2
        if j<=t: small.add(n)
        if hit is None and n == 1:hit=j
    return small, hit

def check(L, s):
    N, t = 2**L, 8*L
    M = 2**(52*L//100+s)*3**s
    classes = defaultdict(list)
    late = 0
    for n in range(1,N+1):
        path, hit = orbit(n,t)
        if hit is not None and t<hit<=2*t:late+=1
        classes[n%M].append((path,hit is None or hit>t))
    errors = 0
    disagree = Fraction()
    disjoint = Fraction()
    for row in classes.values():
        k = len(row)
        b = sum(f for _, f in row)
        errors += min(b,k-b)
        conflict = never = 0
        for a,i in row:
            for c,j in row:
                conflict+=int(i!=j)
                never+=int(a.isdisjoint(c))
        assert conflict==2*b*(k-b)
        disagree += Fraction(conflict,k)
        disjoint += Fraction(never,k)
    e, twoB, q, twice_late = Fraction(errors,N),disagree/N,disjoint/N,Fraction(2*late,N)
    assert e<=twoB<=q+twice_late
    print(L,s,e,twoB,q,twice_late)

if __name__=='__main__':
    print('L extra e_L twice_B q_L twice_late')
    for l in range(1,15):
        for extra in sorted({isqrt(l),1}):
            check(l,extra)
