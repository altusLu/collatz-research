"""XXV. Rational certificates for the two-digit argument. No float comparisons."""
from fractions import Fraction as F
from math import isqrt
from functools import cache

SCALE = 10**16
P0 = F(2087, 10000)
P1 = F(21, 100)


def down(x):
    return F(x*SCALE//1, SCALE)


def up(x):
    return -down(-x)


@cache
def base_log(x):
    """Bounds on log(x) for 1 <= x <= 2. Truncate 2 atanh and enclose the tail."""
    assert 1 <= x <= 2
    v = F(x-1, x+1)
    n = 18
    s = sum(2*v**(2*j+1)/(2*j+1) for j in range(n))
    err = 2*v**(2*n+1)/((2*n+1)*(1-v*v))
    return down(s), up(s+err)


L2, U2 = base_log(F(2))


def log(x):
    x = F(x)
    assert x > 0
    if x < 1:
        a, b = log(1/x)
        return -b, -a
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    a, b = base_log(x)
    return a+k*L2, b+k*U2


L3, U3 = log(3)
AL, AU = L2/U3, U2/L3


def sqrt(x):
    n = isqrt(x*SCALE*SCALE//1)
    return F(n, SCALE), F(n+1, SCALE)


def ent_at(u, side):
    # The probability vector with Fourier coefficient u.
    a, b = (1+2*u)/3, (1-u)/3
    return a*log(1/a)[side]+2*b*log(1/b)[side]


def envelope(x, side):
    """side=0 lower, side=1 upper. E is decreasing."""
    assert 0 <= x < 1
    if 4*x <= 1:
        return (L3, U3)[side]-4*(U2, L2)[side]*x/3
    return ent_at(sqrt(x)[1-side], side)


def surplus(p, side):
    q = 1-p
    return log(1/p)[side]+q/p*log(1/q)[side]-(U3, L3)[side]


def phi(c, side, mesh=256):
    """On each interval use Jensen with the mean of 1-1/t, or a chord."""
    dt = (c-1)/mesh
    total = 0
    for j in range(mesh):
        a = 1+j*dt
        b = a+dt
        if side:
            # Exact average x = 1-log(b/a)/(b-a). Use a lower bound.
            x = 1-log(b/a)[1]/dt
            total += up(envelope(x, 1))
        else:
            # Concavity of E and monotonicity of E give the chord
            # bound using average x, not a trapezoid in t.
            xl, xr = 1-1/a, 1-1/b
            w = (1-log(b/a)[1]/dt-xl)/(xr-xl)
            assert 0 <= w <= 1
            # w is a lower bound and the chord slopes down. Need an upper bound.
            W = (1-log(b/a)[0]/dt-xl)/(xr-xl)
            assert w <= W <= 1
            total += down((1-W)*envelope(xl, 0)+W*envelope(xr, 0))
    return total*dt


def tangent():
    # At r=1/sqrt(2), H(r)+A(r)*r^2 - log(3) > .05 r^2.
    v, u = sqrt(F(1, 2))
    A = log((1+2*v)/(1-v))[0]/(3*u)
    assert ent_at(u, 0)+A/2-U3 > F(1, 40)
    assert 4*L2/3 > F(9, 10)
    assert (1+2*F(70, 100))*(1-F(70, 100)) < F(3, 4)
    assert log((1+2*F(82, 100))/(1-F(82, 100)))[1]/(3*F(82, 100)) < F(11, 10)
    assert F(2, 3)*F(1, 5)**2/F(82, 100) > F(3, 100)
    assert F(1, 20)/(1+F(14, 25)) > F(3, 100)
    # cos(2*pi/9) < .77 by the increasing cubic on [.5, 1].
    t = F(77, 100)
    assert 4*t**3-3*t > -F(1, 2)
    assert F(23, 100)/(2/F(3, 100)+9/F(4, 5)) > 3*F(95, 100000)
    # Root-conditioned child probabilities (order 0,1,2).
    low, high = 1-P1, 1-P0
    m = min(low+low**2, 1+low**5, low**3+low**4)/sum(high**i for i in range(6))
    assert m > P1 > F(1, 5)


def scalar():
    tangent()
    # On each interval bound Delta'(c) from above and Phi'(c) from below.
    # c=log_3(2)/p decreases with p.
    assert AL/P1 > 3
    for j in range(126):
        a = max(P0, F(208+j, 1000))
        b = min(F(1, 3), F(209+j, 1000))
        assert a < b
        assert log(1/(1-b))[1]/AL < envelope(1-a/AU, 0)
    gain = F(95, 100000)*log(F(3, 2))[0]
    assert gain > F(385, 10**6)
    shortfall = phi(AU/P0, 1)-surplus(P0, 0)
    assert shortfall < F(340, 10**6)
    margin = surplus(P1, 0)-phi(AU/P1, 1)
    assert margin > F(12, 10**4)
    # Check that the single-digit criterion alone misses the ordinary map.
    pl, pu = F(20871215, 10**8), F(20871216, 10**8)
    assert (5-2*pl)**2 > 21 > (5-2*pu)**2
    left = phi(AL/pu, 0)-surplus(pl, 1)
    right = phi(AU/pl, 1)-surplus(pu, 0)
    assert F(322, 10**6) < left <= right < F(325, 10**6)
    print("One-digit deficit in (322,325) ppm at the ordinary-map bias.")
    print("Two-digit gain >385 ppm, deficit <340 ppm on [.2087,.21].")
    print("One-digit surplus >1200 ppm on [.21,1/3].")


def padding():
    """Shortest paths on units, verified by actual (positive) inverse lifts."""
    rows = {1: (0, ()), 2: (0, ())}
    maxima = []
    for r in range(1, 6):
        small = 3**r
        new = {}
        for z in range(1, 3*small):
            if z % 3 == 0:
                continue
            choices = []
            for g in range(1, 4*r+1):
                val = z << g
                if val % 9 in (4, 7):
                    prev, word = rows[((val-1)//3) % small]
                    choices.append((g+prev, (g,)+word))
            cost, word = new[z] = min(choices)
            assert cost == sum(word) <= 4*r and len(word) == r
            for target in (z, z+3*small, z+15*small):
                x = target
                for g in word:
                    x, rem = divmod((x << g)-1, 3)
                    assert rem == 0 and x > 0 and x % 3 and x % 2
                odds = 0
                for _ in range(cost):
                    odds += x % 2
                    x = (3*x+1)//2 if x % 2 else x//2
                assert x == target and odds == r
        maxima.append(max(c for c, w in new.values()))
        assert len(new) == 2*small
        rows = new
    assert maxima == [4, 7, 10, 12, 14]

    # Unrelated search. Enumerate gap tuples at the sharp fifth-level cost.
    from itertools import combinations
    covered = set()
    for total in range(5, 15):
        for four in combinations(range(1, total), 4):
            b = sum(3**i*2**(total-j) for i, j in enumerate(four+(total,)))
            mod = 3**6
            for u in (1, 2):
                covered.add((b+u*3**5)*pow(2, -total, mod) % mod)
        if total == 13:
            assert len(covered) < len(rows)
    assert covered == set(rows)
    print("Padding on all 486 units mod 729, sharp costs", maxima)


def carry_variance():
    """Exact checks of the mod 9 variance loss, on rational laws with zeros."""
    from random import Random
    rng = Random(20261215)

    def k(v):
        # Squared modulus of an unnormalized ternary characteristic value.
        return F(3*sum(i*i for i in v)-sum(v)**2, 2)

    def J(v):
        return sum((k(v[i::3])/sum(v[i::3]) for i in range(3) if sum(v[i::3])), F(0))/sum(v)

    for _ in range(144):
        x = [rng.randrange(0, 3) for i in range(9)]
        y = [rng.randrange(1, 6) for i in range(9)]
        # Set low-digit weights to 1/5, 1/5, 3/5.
        y = [F(a*(3 if i%3 == 2 else 1), 5*sum(y[i%3::3])) for i, a in enumerate(y)]
        x[0] += 1
        x = [F(a, sum(x)) for a in x]
        w = [sum(x[j]*y[(i-j) % 9] for j in range(9)) for i in range(9)]
        loss = 0
        for t in range(3):
            s = sum(w[t::3])
            vals = []
            for i in range(3):
                j = (t-i) % 3
                u, v = x[i::3], y[j::3]
                weight = sum(u)*sum(v)
                if not weight:
                    continue
                carry = (i+j)//3
                h = [sum(u[r]*v[(l-r-carry) % 3] for r in range(3))/weight for l in range(3)]
                vals.append((weight, h))
            for i, (a, h) in enumerate(vals):
                for b, g in vals[:i]:
                    loss += a*b/s*k([u-v for u, v in zip(h, g)])
        assert J(x)*J(y)-J(w) == loss >= 0
    print("144 exact mod 9 convolution/variance identities checked.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O.")
    scalar()
    padding()
    carry_variance()
