"""Independent ternary fixed point, cyclic powers and tilted-block certificates."""
from fractions import Fraction as F
from math import gcd


def law(h, a=63093, b=100000):
    # Evaluate the affine contraction around each x -> 2x cycle.
    # For one cycle solve v(x0)=A+B*v(x0), then traverse it backwards.
    prev = [F(1)]
    for depth in range(1, h+1):
        size = 3**depth
        v = [None]*size
        terms = [(F(a, b)*prev[(2*x % size)//3] if 2*x % 3 == 1 else F(0))
                 for x in range(size)]
        q = F(b-a, b)
        for start in range(size):
            if v[start] is not None:
                continue
            x, cycle, c, factor = start, [], F(0), F(1)
            while True:
                c += factor*terms[x]
                factor *= q
                cycle.append(x)
                x = 2*x % size
                if x == start:
                    break
            current = c/(1-factor)
            for x in reversed(cycle):
                current = v[x] = terms[x]+q*current
            assert current == c/(1-factor)
        assert sum(v) == 1 and all(t >= 0 for t in v)
        assert all(sum(v[j::size//3]) == prev[j] for j in range(size//3))
        prev = v
    return prev


def exact_power(v, r, ell):
    # Radix packing of an ordinary polynomial. No carries since all
    # coefficients are nonnegative and sum to den**(r//2).
    n = len(v)
    den = 1
    for t in v:
        den = den*t.denominator//gcd(den, t.denominator)
    weights = [int(t*den) for t in v]
    assert sum(weights) == den and r % 2 == 0
    cap = den**(r//2)
    width = (cap.bit_length()+7)//8
    packed = int.from_bytes(b''.join(t.to_bytes(width, "little") for t in weights), "little")
    deg = (n-1)*(r//2)
    data = (packed**(r//2)).to_bytes((deg+1)*width, "little")
    counts = [0]*n
    for j in range(deg+1):
        counts[j % n] += int.from_bytes(data[j*width:(j+1)*width], "little")
    assert sum(counts) == cap
    # Center on each projected fibre to avoid subtracting two large energies.
    old = n//ell
    dev = 0
    for j in range(old):
        group = counts[j::old]
        dev += sum((x-y)**2 for i, x in enumerate(group) for y in group[i+1:])
    return F(old*dev, cap**2)


def logs(x, n=108):
    # Positive terms for -log(1-u). Use the geometric series for the tail.
    u = 1-F(1)/x
    assert 0 < u < 1
    lo = sum(u**j/j for j in range(1, n+1))
    return lo, lo + u**(n+1)/((n+1)*(1-u))


def costs(p):
    l2, _ = logs(2)
    l3, u3 = logs(3)
    lo, hi = logs(p/(1-p))
    return logs(1/(1-p))[1]/l2-lo/u3, hi/l3


def verify_stats():
    p = F(63093, 100000)
    v = law(4)
    h, g = costs(p)
    assert h < F(949955528, 10**9) and g < F(488079, 10**6)
    for r, d, cap, target in [(14, 999998, 1274, 536184), (10, 999920, 85736, 550400)]:
        power = exact_power(v, r, 3)
        first = exact_power([1-p, p], r, 2)
        assert first == (2*p-1)**r
        assert power < F(cap, 10**9)
        d = F(d, 10**6)
        assert power < (1-d)*logs(3)[0] and first < (1-d)*logs(2)[0]
        gain = 1-h+(d-h)/r-g/10**6
        assert gain > F(target, 10**7)
        print("B: R, P3,4 * 10^12 rounded up, saving * 10^10 rounded down",
              r, -((-power*10**12)//1), (gain*10**10)//1)
    # Strict upper enclosures for the comparison exponents.
    x = F(630930, 10**6)
    l2, u2 = logs(2)
    assert F(1, 2) < l2/logs(3)[1] <= u2/logs(3)[0] < x
    loss = 1-(x*logs(1/x)[0]+(1-x)*logs(1/(1-x))[0])/u2
    assert loss+F(1, 351) < F(52894, 10**6)
    assert loss+F(1, 251) < F(54030, 10**6)
    h, g = costs(F(5, 8))
    d = (F(999995, 10**6)+3*F(997872, 10**6))/4
    assert 1-(4*h-d)/3 > F(660489, 10**7)
    assert 1-(4*h-d)/3-(g+F(1,4))*F(4,3*65536) > F(660343, 10**7)


def cuts():
    # Exact integer comparisons for the stopping shape. Neither logarithms
    # nor any assumption about the next parity of a trajectory are needed.
    from itertools import product
    checked = 0
    for k in range(1, 11):
        for w in product((0, 1), repeat=k):
            for t in range(1, k+1):
                weights = [(1 << i)*3**sum(w[i:t]) for i in range(t+1)]
                peak = max(weights)
                if peak >= 1 << k:
                    break
            u = weights.index(peak)
            assert 1 << k <= peak < 3 << k
            s, r = sum(w[:t]), sum(w[u:t])
            def numerator(bits):
                c = 0
                for j, a in enumerate(bits):
                    if a:
                        c = 3*c+(1 << j)
                return c
            c = numerator(w[:t])
            assert c < 3*k*(1 << k)
            assert c == 3**r*numerator(w[:u])+(1 << u)*numerator(w[u:t])
            pos = [j+1 for j, odd in enumerate(reversed(w[u:t])) if odd]
            assert sum(3**j*(1 << (t-u-g)) for j, g in enumerate(pos)) == numerator(w[u:t])
            for b in (-1, 1, 5, 7237):
                x = -b*c*pow(3, -s, 1 << t) % (1 << t)
                for bit in w[:t]:
                    assert bit == x % 2
                    x = ((3*x+b) if bit else x)//2
            checked += 1
    print("B: stopped words checked", checked)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    verify_stats()
    cuts()
