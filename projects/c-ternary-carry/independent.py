"""Independent interval estimates, a carry witness, and exact clock regression."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt

S = 10**24


def basic(p, q):
    # log(p/q) = sum (1-q/p)^i/i. In fixed point a truncated power
    # loses less than two units since 0 <= u <= 1/2. Division loses
    # less than one further unit. The tail after 96 terms costs < 1 unit.
    assert q <= p <= 2*q and 2**95 > S
    power, low = S, 0
    for i in range(1, 97):
        power = power*(p-q)//p
        low += power//i
    return F(low, S), F(low+3*96+1, S)


L2, U2 = basic(2, 1)


def log(x):
    x = F(x)
    assert x >= 1
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    low, high = basic(x.numerator, x.denominator)
    return low+k*L2, high+k*U2


L3, U3 = log(3)
AL, AU = L2/U3, U2/L3
X = F(825, 1000)
P = F(2087, 10000)
Q = F(21, 100)


def envelope(b, upper):
    assert 0 <= b <= X**2
    if 4*b <= 1:
        return (L3, U3)[upper]-4*b*(U2, L2)[upper]/3
    # Entropy decreases with x. Round the square root accordingly.
    x = F(isqrt(b.numerator*S*S//b.denominator)+int(not upper), S)
    r, s = (1+2*x)/3, (1-x)/3
    return r*log(1/r)[upper]+2*s*log(1/s)[upper]


def difference(p, upper, count=2048):
    c = (AL, AU)[upper]/p
    assert 1 < c < F(31, 10)
    width = (c-1)/count
    samples = sum(envelope(1-1/(1+width*F(2*i+1, 2)), upper)
                  for i in range(count))
    # The derivative of E(1-1/t) is 7-Lipschitz, also across t=4/3.
    err = 7*(c-1)**3/(24*count**2)
    q = 1-p
    delta = log(1/p)[not upper]+q/p*log(1/q)[not upper]-(L3, U3)[upper]
    return width*samples + (err if upper else -err) - delta


def constants():
    assert 1-F(10, 31) < X**2
    assert log((1+2*X)/(1-X))[1]/(3*X) < F(6, 5)
    assert 2/((1+2*X)*(1-X)) < F(22, 5)
    assert 4*U2/3 < F(6, 5)
    assert AL/Q > 3 and AU/P < F(31, 10)
    for j in range(64):
        a = P+(F(1,3)-P)*j/64
        b = P+(F(1,3)-P)*(j+1)/64
        assert log(1/(1-b))[1]/AL < envelope(1-a/AU, False)
    bad = difference(P, True)
    good = difference(Q, True)
    gain = F(95, 100000)*log(F(3, 2))[0]
    assert bad < F(340, 10**6) and good < F(-1200, 10**6)
    assert gain > F(385, 10**6)
    assert F(21,10)*F(6,5)/2 < 2
    assert min(gain-bad, -good) > F(2, 50000)
    print("C: upper deficits and lower gain, outward billionths",
          -((-bad*10**9)//1), -((-good*10**9)//1), (gain*10**9)//1)


def carry():
    # All high digits initially zero. Compare Z/9 with (Z/3)^2.
    def information(counts):
        out = F(0)
        for k in range(3):
            a = [counts[k+3*t] for t in range(3)]
            if sum(a):
                out += F(3*sum(x*x for x in a)-sum(a)**2, 2*sum(a))
        return out/sum(counts.values())
    pairs = [(i, j) for i in (0,1) for j in (0,1,2)]
    true = Counter((i+j) % 9 for i, j in pairs)
    fake = Counter((i+j) % 3 for i, j in pairs)
    assert information(true) == F(3, 4) and information(fake) == 1
    print("C: conditional high-digit energies with and without carry", "3/4, 1")


def padding():
    # Read forward, including all three possible source lifts. A shortest
    # completion need not start with an even step.
    best = [{} for _ in range(6)]
    maxima = {}
    for t in range(1, 15):
        for x in range(1, (3 << t)+1, 2):
            if x % 3 == 0:
                continue
            z, a = x, 0
            for _ in range(t):
                a += z & 1
                z = (3*z+1)//2 if z & 1 else z//2
            if a <= 5:
                best[a].setdefault(z % 3**(a+1), t)
        for a in range(1, 6):
            if len(best[a]) == 2*3**a:
                maxima.setdefault(a, t)
    assert [maxima[a] for a in range(1, 6)] == [4, 7, 10, 12, 14]
    print("C: all five padding costs verified by forward enumeration")


def clocks():
    # Compute U^N directly. Every possible source with terminal value
    # <= bound is <= bound*2**N. Separately count complete shortcut words.
    bound, horizon = 20, 10
    ordinary, complete = Counter(), Counter()
    for x in range(1, (bound << horizon)+1):
        u = t = x
        time = 0
        for i in range(horizon+1):
            for live in range(1+int(x % 3 != 0)):
                if u <= bound:
                    ordinary[live, i, u] += 1
                if t <= bound and time <= horizon:
                    complete[live, time, t] += 1
            u = 3*u+1 if u % 2 else u//2
            time += 1+(t % 2)
            t = (3*t+1)//2 if t % 2 else t//2
    for live in (0, 1):
        for n in range(horizon+1):
            for y in range(1, bound+1):
                last = complete[live, n-1, (y-1)//3] if y % 6 == 4 else 0
                assert ordinary[live, n, y] == complete[live, n, y]+last
    print("C: exact clock identities", 2*bound*(horizon+1))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    constants()
    carry()
    padding()
    clocks()
