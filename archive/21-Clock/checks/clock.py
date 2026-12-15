"""Verify finite word weights, the two TV laws, and the independence step by counts."""
from collections import Counter, defaultdict
from itertools import combinations
from fractions import Fraction
from scalar import save
import argparse


def follow(x, t):
    a = 0
    for _ in range(t):
        if x % 2:
            a += 1
            x = 3*x+1
        x //= 2
    return a, x


def word_check(l):
    actual = Counter()
    for c in range(1,2**l+1):
        a, y = follow(c,l)
        assert 1 <= y <= 2 * 3**a
        assert follow(c+(1 << l),l) == (a,y+3**a)
        actual[a, y % 3**a] += 1
    reverse = Counter({(0,0): 1})
    for a in range(1,l+1):
        modulus = 3**a
        for hits in combinations(range(1,l+1),a):
            total = hits[-1]
            mass = Fraction(1, 1 << total) * Fraction(1 << total,1 << l)
            assert mass == Fraction(1, 1 << l)
            residue = sum(3**j*pow(2,-d,modulus) for j,d in enumerate(hits)) % modulus
            reverse[a,residue] += 1
    assert actual == reverse
    return sum(actual.values())


def tv(n,t):
    # Left has mass 1/2^n per x. The two right branches have masses
    # 1/2^n and 1/(3*2^n) per x, respectively.
    mass = 3 << n
    diff = Counter()
    for x in range(1,2**n+1):
        diff[follow(x,t+1)] += 3
    for x in range(1,3*2**(n-1)+1):
        a, y = follow(x,t)
        if x <= 2**(n-1):
            diff[a,y] -= 3
        diff[a+1,y] -= 1
    assert sum(diff.values()) == 0
    return Fraction(sum(max(d,0) for d in diff.values()), mass)


def toy(n):
    # Smaller prefixes just for testing the counting identity in (185)-(186).
    # Enumerate candidates, including repeated X, without selecting a first hit.
    m = n-1
    large = 3
    small = n-6
    hist = defaultdict(Counter)
    counts = Counter()
    for v in (1,2,3):
        j = n-m+(3**v).bit_length()
        assert large <= j and small <= n-j
        for x in range(1,2**n+1):
            a,z = follow(x,j)
            d = v-a
            if 0 <= d <= 1:
                counts[x] += 1
                for U in range(3**(d+1)):
                    y = 3**d*z+U
                    hist[x % 2**large][y % 2**small] += 3**(1-d)
    for row in hist.values():
        assert len(row) == 2**small and len(set(row.values())) == 1
    selected = sum(counts.values())
    assert selected*9 == sum(sum(h.values()) for h in hist.values())
    return selected, len(counts), max(counts.values())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print("full words verified:",sum(word_check(t) for t in range(1,16)))
    rows = []
    for n in range(8,19):
        law = tv(n,n//4)
        pairs, sources, choices = toy(n)
        rows.append(dict(N=n,t=n//4,TV=str(law),decimal=f"{float(law):.10f}",
                         toy_large=3,toy_small=n-6,selected_pairs=pairs,
                         selected_sources=sources,max_choices=choices))
        print(n,law,pairs,sources,flush=True)
    save("clock.csv",rows,args.write)
