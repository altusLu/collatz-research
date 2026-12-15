"""Finite rational checks for (407)–(438). No assertion about the open limit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, prod

from cycles import ln_interval
from occupation import SEEDS, walk, step, orbit_cycle


def exponents():
    l2, u2 = ln_interval(2, 18)
    l3, u3 = ln_interval(3, 24)
    a, b = F(63092975, 10**8), F(63092976, 10**8)
    assert a < l2/u3 < u2/l3 < b
    # Binary entropy decreases on [a,b].
    def numerator(t, side):
        return (t*ln_interval(1/t, 18)[side]
                + (1-t)*ln_interval(1/(1-t), 18)[side])
    lo = 1 - numerator(a, 1)/l2 + F(1, 351)
    hi = 1 - numerator(b, 0)/u2 + F(1, 351)
    g = F(52893, 10**6)
    assert g < lo < hi < F(52894, 10**6)
    gamma = 1-g
    assert (2-g)/(1+g) < F(185, 100)
    assert 1/(F(1, 2)+2*g) < F(1651, 1000)
    assert F(185, 100)*gamma < F(1753, 1000)
    assert F(1651, 1000)*gamma < F(1564, 1000)
    assert (1+1/(l3/u2))*(u3/l2-1) < 1
    a0, b0 = F(19, 20), F(6211, 2000)
    assert a0*gamma < F(9, 10) and 2*gamma < F(61, 100)*b0
    assert 1-a0*(1+g) < 0 and 1-20*g < 0
    assert b0-3-2*g < 0 and b0*(1-14*g)-1 < 0
    beta = F(658, 625)
    assert beta - 1 - lo < F(-93, 10**6)
    assert 4*(1-hi) > 2
    for alpha, cost, power in [(F(1, 10), F(822, 1000), 10), (1, F(4614, 10000), 5)]:
        assert gamma < cost*(beta+alpha)
        assert (beta+alpha)*(1-2*power*g)-alpha < 0
    assert beta+1 == F(1283, 625)
    for u, v in [(8, 5), (19, 12), (65, 41), (485, 306), (1054, 665), (24727, 15601)]:
        assert gcd(u, v) == 1 and F(u*v-1, v*v) < l3/u2 < u3/l2 < F(u*v+1, v*v)
        for odd in range(1, v//2+1):
            ell = odd*u//v
            for j in (ell, ell+1):
                assert abs(j*v-odd*u) >= 1
                assert j*l2-odd*u3 >= u2/(2*v) or odd*l3-j*u2 >= u2/(2*v)
    print("Entropy and cutoffs verified. 0.052893 < g < 0.052894.")


def determinant():
    # Check the mixed divided-derivative factorization at many evaluation points.
    # A=(X^2+3Z, XZ), B=(1+Y,Y^2), P=A_1 B_1 + A_2 B_2.
    for x, z, y in product(range(1, 5), repeat=3):
        a, b, c, d = x*x+3*z, x*z, 2*x, z
        f, h, j, k = 1+y, y*y, 1, 2*y
        p, px = a*f+b*h, c*f+d*h
        py, pxy = a*j+b*k, c*j+d*k
        assert p*pxy-px*py == (a*d-b*c)*(f*k-h*j)
    for d in range(1, 40):
        for r in range(1, d+2):
            for s in (F(1), F(1, 2), F(1, 7), F(1, 17)):
                assert sum(max(0, 3*s/4-F(b, d)) for b in range(r)) >= s*s*r/16
    # Pascal evaluation determinant at two unequal degrees.
    for i in range(5):
        for j in range(i+1, 9):
            assert comb(i, 0)*comb(j, 1)-comb(i, 1)*comb(j, 0) == j-i


def vp(x, p):
    assert x
    k = 0
    while x % p == 0:
        k += 1
        x //= p
    return k


def logarithms():
    def floor_sum(u):
        return u-u//2-u//3-u//5+u//30
    assert all(floor_sum(u) in (0, 1) and floor_sum(u) == floor_sum(u+30) for u in range(30))
    assert all(floor_sum(u) == 1 for u in range(1, 6))
    # 6 b/5 < log(3.022), raised to the power 150.
    C = F(3022, 1000)
    assert 2**90*3**60*5**36 < 30**6*C**150
    terms = [
        ((-2, 1), 36, 1, 0), ((-3, 1), 46, 0, 1), ((-4, 1), 29, 2, 0),
        ((-12, 5), 7, 2, 1), ((144, -102, 17), 2, 3, 2), ((144, -108, 19), 4, 4, 2)]
    for col, prime, cost, expected in [(2, 2, 2, 130), (3, 3, 1, 65)]:
        assert sum(row[1]*row[col] for row in terms) == expected
        for row in terms:
            assert all(vp(c, prime) >= row[col]-k*cost for k, c in enumerate(row[0]))

    def value(p, x):
        return sum(z*x**k for k, z in enumerate(p))

    def derivative(p, x):
        return sum(k*z*x**(k-1) for k, z in enumerate(p) if k)

    def J(x):
        return sum(h*derivative(p, x)/value(p, x) for p, h, _, _ in terms)-65/x

    def multiply(a, b):
        c = [0]*(len(a)+len(b)-1)
        for i, y in enumerate(a):
            for j, z in enumerate(b):
                c[i+j] += y*z
        return c

    polynomial = [1]
    for p, h, _, _ in terms:
        for _ in range(h):
            polynomial = multiply(polynomial, p)
    assert len(polynomial) == 131 and abs(value(polynomial, -3)) < (18*3)**65
    scale = F(2217, 10000)
    assert (18*C)*(scale*C)**10 < 1
    # Seven separated intervals. Passing each test gives seven distinct
    # interior critical points. The eight roots of the factors are positive.
    assert 102**2 > 4*144*17 and 108**2 > 4*144*19
    for t in (211350, 223040, 230927, 251919, 347118, 366361, 377637):
        u, v = F(t, 100000), F(t+3, 100000)
        assert J(u) > 0 > J(v)
        upper = 1
        for p, h, _, _ in terms:
            assert derivative(p, u)*derivative(p, v) > 0
            assert value(p, u)*value(p, v) > 0
            upper *= max(abs(value(p, u)), abs(value(p, v)))**h
        assert upper < (scale*u)**65
    for s in (1, 2):
        N = 130*s
        coeff = [-3, 1]
        for _ in range(2*s):
            coeff = multiply(coeff, polynomial)
        assert len(coeff) == 2*N+2 and coeff[N] < 0
        assert all(coeff[N-j] % 12**j == 0 for j in range(1, N+1))
    print("T164: valuations, seven intervals, two coefficient expansions and exponent checked.")


def split_paths(vertices, edges):
    # For each target retain the smaller predecessor. Then cut cycles.
    pred = {}
    for x, y in edges:
        pred[y] = min(x, pred.get(y, x))
    nxt = {x: y for y, x in pred.items()}
    assert len(nxt) == len(pred)
    todo = set(vertices)
    result = []
    for first in sorted(todo-set(pred)) + sorted(todo):
        if first not in todo:
            continue
        path = []
        x = first
        while x in todo:
            path.append(x)
            todo.remove(x)
            x = nxt.get(x)
        result.append(path)
    assert not todo
    return result


def sample(offset):
    principal = orbit_cycle(1, offset)
    sources = list(range(1, 61))
    if offset == 7237:
        sources.extend([119, 238, 476])
    weights = {x: 1+x*x % 31 for x in sources}
    mass = sum(weights.values())
    count = 0
    for n in (2, 7, 19, 38, 61, 103):
        L, end = Counter(), Counter()
        for x, w in weights.items():
            trajectory = walk(x, offset, n-1)
            for y in trajectory:
                L[y] += w
            end[trajectory[-1]] += w
        assert sum(L.values()) == n*mass
        for y in L:
            assert L[y]-L[step(y, offset)] <= end[y]
        rings, vertices, edges = {}, set(), set()
        for x in sources:
            path = walk(x, offset, n-1)
            for j, y in enumerate(path):
                if y in principal:
                    break
                future = walk(y, offset, n-1)
                if y in future[1:]:
                    cycle = future[:future.index(y, 1)]
                    rings[min(cycle)] = set(cycle)
                    break
                vertices.add(y)
                if j:
                    edges.add((path[j-1], y))
        paths = split_paths(vertices, edges)
        assert len(paths) <= 2*len(sources) and len(rings) <= len(sources)
        union = set().union(*rings.values())
        assert not vertices & union and set(L) - principal <= union | vertices
        assert len(union) == sum(map(len, rings.values()))
        for p in paths:
            assert all(step(y, offset) == z for y, z in zip(p, p[1:]))
            assert max(map(L.get, p)) <= mass
            assert sum(abs(L[y]-L[z]) for y, z in zip(p, p[1:])) <= 3*mass
        assert sum(abs(L[y]-L[step(y, offset)]) for y in union) <= 2*mass
        total = sum((L[y]-L[rep])**2 for rep, ring in rings.items() for y in ring)
        assert total <= 4*max(map(len, rings.values()), default=0)*mass**2
        for rep, ring in rings.items():
            cycle = walk(rep, offset, len(ring)-1)
            mark = {rep} | {y for y in ring if y % 7 == 0}
            tau = {y: next(j for j, x in enumerate(walk(y, offset, len(ring))) if x in mark)
                   for y in cycle}
            W = {y: 1+tau[step(y, offset)]-tau[y] for y in ring}
            assert all((v > 0) == (y in mark) for y, v in W.items())
            assert sum(W.values()) == len(cycle)
        count += len(rings)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    exponents()
    determinant()
    logarithms()
    total = sum(sample(d) for d in SEEDS)
    assert total
    print("Four offsets checked. Recurrent sets tested across all windows:", total)
