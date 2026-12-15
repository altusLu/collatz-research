"""Finite checks extracted from XXV; preparation and scope in library/sources.csv."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, gcd
from itertools import combinations
from pathlib import Path
from argparse import ArgumentParser
import subprocess, re, sys
import carry

HERE = Path(__file__).resolve().parent


def step(x, d=3, b=1):
    return ((d*x+b) if x % 2 else x)//2


def walk(x, n, d=3, b=1):
    word = 0
    for j in range(n):
        word |= (x % 2) << j
        x = step(x, d, b)
    return x, word


def numerator(mask, d=3):
    val = 0
    while mask:
        bit = mask & -mask
        val = d*val+bit
        mask -= bit
    return val


def inverse(y, n, d=3, b=1, ordinary=False):
    if not n:
        return [(y, 0)]
    out = inverse(2*y, n-1, d, b, ordinary)
    u, r = divmod((1 if ordinary else 2)*y-b, d)
    if not r and u > 0 and u % 2:
        out.extend((x, a+1) for x, a in inverse(u, n-1, d, b, ordinary))
    return out


def columns(n, d):
    table, missing, masks = Counter(), Counter(), set()
    for x in range(1, 2**n+1):
        y, w = walk(x, n, d)
        masks.add(w)
        a = w.bit_count()
        Q = d**a
        assert 1 <= y <= Q and 2**n*y == Q*x+numerator(w, d)
        table[a, y % Q] += 1
        lift = -x*pow(2, -n, d) % d
        missing[a, (y+Q*lift) % (d*Q)] += 1
        for j in (1, d, 11):
            assert walk(x+(j << n), n, d) == (y+j*Q, w)
    assert len(masks) == 2**n
    for a in range(n+1):
        assert sum(c for (j, y), c in table.items() if j == a) == comb(n, a)
    return table, missing


def trees():
    for d in (3, 5, 7):
        all_m = []
        for n in range(10):
            table, missing = columns(n, d)
            all_m.append(table)
            for y in range(1, 52):
                hits = inverse(y, n, d)
                assert len(set(x for x, a in hits)) == len(hits)
                counts = Counter(a for x, a in hits)
                stars = Counter(a for x, a in hits if x%d)
                for a in range(n+1):
                    Q = d**a
                    M = table[a, y % Q]
                    assert counts[a] == M
                    assert stars[a] == M-missing[a, y % (d*Q)]
                    assert sum(missing[a, (y+j*Q) % (d*Q)] for j in range(d)) == M
                assert y%d or not stars
            for b in (-1, 5, 7237):
                if b%d == 0:
                    continue
                for y in (1, 2, abs(b)*(d+1)**n+1, abs(b)*(d+1)**n+2):
                    hits = inverse(y, n, d, b)
                    m = Counter(a for x, a in hits)
                    for a in range(n+1):
                        Q = d**a
                        formal = table[a, pow(b, -1, Q)*y % Q]
                        assert m[a] <= formal
                        if b < 0 or y > b*(d+1)**n:
                            assert m[a] == formal
                    if b > 0:
                        assert set(inverse(b*y, n, d, b)) == {(b*x, a) for x, a in inverse(y, n, d)}
        # Check the conditional average in (1529) separately in each low column.
        for n in range(1, 9):
            for n1 in range(n+1):
                n2 = n-n1
                for a1 in range(n1+1):
                    for a2 in range(n2+1):
                        split = Counter()
                        for x in range(1, 2**n+1):
                            u, w1 = walk(x, n1, d)
                            y, w2 = walk(u, n2, d)
                            if w1.bit_count() == a1 and w2.bit_count() == a2:
                                split[y % d**a2] += 1
                        assert split == Counter({y: comb(n1, a1)*v for (a, y), v
                                                 in all_m[n2].items() if a == a2})
                        assert sum(v*v for (a, y), v in all_m[n].items() if a == a1+a2)*d**a1 >= sum(v*v for v in split.values())
    assert not any(a == 1 for x, a in inverse(1, 1, b=5))
    assert (1, 1) in inverse(4, 1, b=5)

    for n in range(13):
        def paired(y, steps):
            return {(x, a) for k in range((steps+1)//2, steps+1)
                    for x, a in inverse(y, k) if k+a == steps}
        for y in range(1, 51):
            got = paired(y, n)
            z, r = divmod(y-1, 3)
            if n and not r and z % 2:
                extra = {(x, a+1) for x, a in paired(z, n-1)}
                assert not extra.intersection(got)
                got |= extra
            assert got == set(inverse(y, n, ordinary=True))
    print("Finite slice identities, pruning, ordinary-map clocks and offsets passed.")


def lean(exe):
    f = HERE/'Tree.lean'
    source = f.read_text(encoding='utf8')
    assert not re.search(r'\b(?:sorry|admit|axiom|unsafe|native_decide|implemented_by)\b', source)
    cmd = [str(exe), '-DwarningAsError=true', str(f)]
    run = subprocess.run(cmd, text=True, encoding='utf8', capture_output=True)
    if run.returncode:
        print(run.stdout, run.stderr)
        run.check_returncode()
    checks = set(re.findall(r'^#print axioms (\w+)', source, flags=re.M))
    assert {'word_unique', 'recover', 'full_cap', 'exact_time', 'padding', 'padding5'} <= checks
    verified = set(re.findall(r"'InverseTree\.(\w+)' does not depend on any axioms", run.stdout))
    assert {'witness_A', 'witness_B', 'adjacent_roots'} <= verified and {'two_first_entries', 'separate_cycles'} <= checks
    for name, ax in re.findall(r"'InverseTree\.(\w+)' depends on axioms: \[([^]]*)\]", run.stdout):
        assert set(ax.split(', ')) <= {'propext', 'Classical.choice', 'Quot.sound'}, (name, ax)
        verified.add(name)
    assert {'common_clock', 'transfer_entry', 'clock_separation', 'forward_floor', 'entry_size'} <= verified
    assert verified == checks and len(checks) >= 28, run.stdout
    print("Lean axiom reports checked for", len(verified), "theorems.")


if __name__ == "__main__":
    assert __debug__
    parser = ArgumentParser()
    parser.add_argument('--lean')
    options = parser.parse_args()
    trees()
    carry.scalar()
    carry.padding()
    carry.carry_variance()
    if options.lean:
        lean(options.lean)
