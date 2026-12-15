"""XXV. Exact finite tests and certificates. No exhaustive trajectory sweep."""
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd
from itertools import combinations
import sys

import carry
from pathlib import Path
from argparse import ArgumentParser
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def log_bounds(x, m=48):
    """2 atanh((x-1)/(x+1)), outward rational remainder."""
    x = F(x)
    assert 1 <= x <= 4
    z = (x-1)/(x+1)
    s = sum(2*z**(2*i+1)/(2*i+1) for i in range(m))
    err = 2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return s, s+err


def conv(a, b):
    n = len(a)
    assert len(b) == n
    out = [0]*n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[(i+j) % n] += x*y
    return out


def ternary(j, a=63093, b=100000):
    """Exact gap law at level j using periodicity. No truncated geometric tail."""
    nums, den = [1], 1
    for h in range(1, j+1):
        n, r = 3**h, b-a
        period = 2*n//3
        assert pow(2, period, n) == 1
        weight = [a*r**(e-1)*b**(period-e) for e in range(1, period+1)]
        scale = b**period-r**period
        assert sum(weight) == scale
        dest = [0]*n
        for e, mul in enumerate(weight, 1):
            inv = pow(2, -e, n)
            for x, v in enumerate(nums):
                dest[(inv*(1+3*x)) % n] += mul*v
        # A second description, separating gap=1 from gap>1.
        for x in range(n):
            u = (2*x) % n
            head = nums[u//3]*scale if u%3 == 1 else 0
            assert b*dest[x] == a*head+r*dest[u]
        nums, den = dest, den*scale
        assert sum(nums) == den and not any(nums[::3])
    return nums, den


def primitive_mass(nums, den, prime, order):
    n = len(nums)
    assert n % prime == 0 and order > 0 and order % 2 == 0
    w = nums
    for _ in range(order//2-1):
        w = conv(w, nums)
    assert sum(w) == den**(order//2)
    small = n//prime
    folded = [sum(w[x::small]) for x in range(small)]
    j = n*sum(u*u for u in w)-small*sum(u*u for u in folded)
    assert j >= 0
    return F(j, den**order)


def sieve():
    p = F(63093, 100000)
    q = 1-p
    P2 = (2*p-1)**14
    P3 = 2*(1-3*q/(1+q)**2)**7
    assert primitive_mass([36907, 63093], 100000, 2, 14) == P2
    assert primitive_mass(*ternary(1), 3, 14) == P3
    P4 = primitive_mass(*ternary(4), 3, 14)
    assert P2 < F(8, 10**9) and P3 < F(3848, 10**6) and P4 < F(1274, 10**9)
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    lo, hi = log_bounds(p/q)
    h = log_bounds(1/q)[1]/l2-lo/u3
    gamma = hi/l3
    assert h < F(949955528, 10**9) and gamma < F(488079, 10**6)
    for rate, value, target in ((996400, P3, 533600), (999998, P4, 536184)):
        d = F(rate, 10**6)
        assert P2 < (1-d)*l2 and value < (1-d)*l3
        g = 1-h+(d-h)/14-gamma/10**6
        assert g > F(target, 10**7)
        print("14 blocks, d =", d, "certified gain >", F(target, 10**7))
    # Independently enclose 1-H_2(log_3 2)+1/351 from above.
    alpha = F(630930, 10**6)
    assert F(1, 2) < l2/u3 <= u2/l3 < alpha
    lower = (alpha*log_bounds(1/alpha)[0]+(1-alpha)*log_bounds(1/(1-alpha))[0])/u2
    assert 1-lower+F(1, 351) < F(52894, 10**6)
    print("The 2-cell and 81-cell tests and the matched stopping clock passed.")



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


def residues(k):
    """DP keys retain the numerator mod 3^(k+a) and one actual witness."""
    sums = [{0: 0}]+[{} for _ in range(k)]
    target = 2*3**(2*k-1)
    for n in range(60):
        for a in range(min(k, n+1), 0, -1):
            mod = 3**(k+a)
            for j, mask in sums[a-1].items():
                sums[a].setdefault((3*j+2**n) % mod, mask | (1 << n))
        if len(sums[k]) == target:
            assert all(x%3 for x in sums[k])
            for x, mask in sums[k].items():
                assert mask.bit_count() == k and numerator(mask) % (3**(2*k)) == x
            return n+1, sums[k]
    raise AssertionError(k)


def routing():
    lengths = []
    for k in range(1, 7):
        length, words = residues(k)
        lengths.append(length)
        if k <= 2:
            direct = {sum((1 << j)*3**(k-1-i) for i, j in enumerate(t)) % (3**(2*k))
                      for t in combinations(range(length), k)}
            assert set(words) == direct
    assert lengths == [6, 15, 24, 33, 38, 41]
    print("Unit residue coverage through k=6, sharp lengths", lengths)
    # Direct finite check of directions in (1541), including the unit digit.
    b = 7237
    prefix = int("1010101010"[::-1], 2)
    start_mod = ((3**5+b*numerator(prefix))*pow(2, -10, 3**6)) % 3**6
    assert start_mod % 3
    routes = {}
    Q = 3**6
    for t in combinations(range(20), 5):
        mask = sum(1 << j for j in t)
        B = numerator(mask)
        for unit in (1, 2):
            y = (b*B+unit*3**5)*pow(2, -20, Q) % Q
            routes.setdefault(y, []).append(mask)
    assert all(y%3 for y in routes) and len(routes) == 486
    assert min(map(len, routes.values())) == 29 and max(map(len, routes.values())) == 95
    assert F(b, 3797)*(2*3**5+F(3**5, 2**20)*3**11) < 2**(38-24)
    assert F(2, 3)**11*(2**37)*3797 > 3977144
    for anchor, size, maximum in ((125, 868, 2649968), (119, 804, 3977144)):
        cycle = set()
        y = anchor
        for _ in range(size):
            assert y not in cycle and y%3
            cycle.add(y)
            y = step(y, b=b)
        assert y == anchor == min(cycle) and max(cycle) == maximum
        target = step(anchor, b=b)
        assert target in (3797, 3806) and 2*target not in cycle
        # Exhibit one actual branch for each target by lifting 8 blocks.
        u = target << 38
        for i in range(8):
            w = routes[u%Q][0]
            u, rem = divmod((u << 20)-b*numerator(w), 3**5)
            assert rem == 0 and u%3 and u > maximum
        s = ((u << 41)-Q*start_mod)*pow(b, -1, Q**2) % Q**2
        w = words[s]
        u, rem = divmod((u << 41)-b*numerator(w), Q)
        assert rem == 0 and u%Q == start_mod
        x, rem = divmod((u << 10)-b*numerator(prefix), 3**5)
        assert rem == 0 and x%3 == 1 and gcd(x, b) == 1
        assert walk(x, 10, b=b) == (u, prefix)
        y, odds = x, 0
        for i in range(249):
            assert y > 0 and y not in cycle
            odds += y%2
            y = step(y, b=b)
        assert y == target and odds == 51 and x.bit_length() == 181
        scale = target << 249
        assert 0 < (scale-3**51*x)*2**24 <= scale
        assert 2**180*3**51 < (2**24-1)*(target << (249-24))
        assert scale < 2**181*3**51
        print("First entry at step 249, target", target, "example", x)
    print("Same 10-bit prefix, each cycle has at least", 29**8, "distinct sources.")


def common_windows():
    """Distinct cycles and first entry, exact widths, two rotation intervals."""
    b = 7237
    sa = 756552049220702817474819503447803380779839426511010039363794433176036480071832370688
    sb = sa - 363
    assert 2**278 < sb < sa < 2**279 and (sa-sb)*2**269 < sb
    for start, target, base, period in ((sa, 3806, 125, 868), (sb, 3797, 119, 804)):
        x = base
        orbit = set()
        for _ in range(period):
            assert x not in orbit
            orbit.add(x)
            x = step(x, b=b)
        assert x == base and target in orbit
        assert start%3 == 1 and gcd(start, b) == 1
        x, count = start, 0
        for t in range(430):
            assert x > 0 and x not in orbit
            if t == 429:
                assert x == 2*target
            count += x % 2
            x = step(x, b=b)
        assert (x, count) == (target, 103)
        assert (2**430*x-3**count*start)%b == 0
    assert (3806-3797)%b != 0
    lean_src = (HERE/'Tree.lean').read_text(encoding='utf8')
    article = (HERE.parent/'window.md').read_text(encoding='utf8')
    assert str(sa) in lean_src and str(sa) in article
    omega = F(1,2**256)
    assert (1-omega/32)**2*(1+omega/3)>1
    assert (1+2*omega/3)*(1+omega/32)<1+omega
    assert F(sb,sa)>1-omega/32
    print("Narrow-window roots differ by 363. First entries at step 430, 103 odd inputs.")
    # One certified mesh suffices for both irrational rotations.
    p = 1178466563603112490511687485636679765558532219104380788170987457991292795965373212
    q = 743529618566314035813875354401284595012934424910152472577333415719420181823814941
    l2,u2 = log_bounds(2,320)
    l3,u3 = log_bounds(3,320)
    assert gcd(p,q)==1 and 2**268 < q < 2**269
    assert F(p*q-1,q*q)<l3/u2<=u3/l2<F(p*q+1,q*q)
    lengths = (1+omega/32, (1+2*omega/3)/(1+omega/3))
    assert all(3*u2 < q*(x-1)/x for x in lengths)  # ln x >= (x-1)/x
    allowance = F(55703,10**6)
    wide = log_bounds(F(9,8))[1]
    assert 51*l2-32*u3 > allowance+wide
    assert l3-u2 > allowance+wide
    assert F(285664,10**6)+allowance+2*wide < l2
    assert 1-allowance>F(47,50)
    assert 8*47*3*2**52>900*max(3**33,2**52)
    print("269-bit rotation mesh, width 1/8, conditional 34 and 53 thresholds checked.")

    # Exact class pullback, even if a whole prefix starts at a distant integer.
    for offset in (1, 5, b):
        for r in range(9):
            for c in range(1,2**r+1):
                u, w = walk(c, r, b=offset)
                s = w.bit_count()
                for v in (1,2):
                    z = (v-c)*pow(2,-r,3)%3
                    residue = (u+3**s*z)%3**(s+1)
                    for j in (z,z+3,z+3*(2**325+61)):
                        x = c+j*2**r
                        final, ww = walk(x,r,b=offset)
                        assert x%3==v and final==u+3**s*j and w==ww
                        assert final%3**(s+1)==residue
    print("Prefix pullback and an additional unit digit checked for offsets 1, 5 and 7237.")


def slope():
    """Only arithmetic. In particular this does not certify the enlarged radius."""
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    lo, hi = F(357638239, 225644606), F(272500658, 171928773)
    radius = 3*2**52
    fee = F(201, 3000*radius)
    old = (F(1, 2*radius)+F(3, 2*(4*radius-1)))/3
    assert lo < l3/u2 and u3/(l2-fee) < hi < (l3+old)/u2
    assert hi.numerator*lo.denominator-lo.numerator*hi.denominator == 1
    assert hi.numerator+lo.numerator == 630138897
    assert hi.denominator+lo.denominator == 397573379
    assert (u3+old)/l2 < F(187363077, 118212940)
    print("Conditional radius/fee arithmetic checked. Enlarged coverage UNPROVED.")


def frozen():
    """Optional, local snapshot only. Never launch or modify an unfinished pass."""
    import csv
    import hashlib
    import struct
    path = ROOT/'tmp'
    expected = {
        'pr': (1238, 7*1025*8, '3adc98d5b0cd27ff909e46046666e0d6c05e4de7bd6f697e6bc7c9788e404e28'),
        'd53': (166, 1024, '9e57fe17139996d5832454bc016322f69c07f66935ee35c7748a49f53c124ad5'),
    }
    dual = Counter()
    for part, (total, size, digest) in expected.items():
        files = sorted(path.glob(part+'_*.blk'))
        assert len(files) == total, (part, len(files), total)
        seen = hashlib.sha256()
        for f in files:
            data = f.read_bytes()
            assert len(data) == size
            seen.update(f.name.encode('ascii')+b'\0'+data)
            if part == 'd53':
                row = struct.unpack('<127Qi4x', data)
                assert row[1] == sum(row[6:-1])
                dual[int(f.stem.split('_')[1])] += row[1]
        assert seen.hexdigest() == digest, (part, seen.hexdigest())
    with (path/'dual_count53half.csv').open(encoding='ascii', newline='') as source:
        d = {int(i):int(row[3]) for typ, i, *row in csv.reader(source) if typ == 'row'}
    with (path/'dual53half.csv').open(encoding='ascii', newline='') as source:
        first = {int(i):int(row[3]) for typ, i, *row in csv.reader(source) if typ == 'row'}
    assert all(first[j] == d[j] for j in (21, 22))
    assert dual[23] == d[23] and dual[24] < d[24]
    assert sum(dual.values())+d[21]+d[22] == 3127612849286
    assert sum(d.values()) == 5028432755942
    blocks = {int(f.stem.split('_')[1]) for f in path.glob('pr_*.blk')}
    assert len(blocks.intersection(range(0,896,4))) == 155
    assert len(blocks.intersection(range(896,5701,4))) == 1083
    data = (path/'w4_39936.chk').read_bytes()
    assert len(data) == 40+6*8*(1 << 21)
    assert hashlib.sha256(data).hexdigest() == 'e59da3ce892893a6620292300ac325c8a2b715b05c623167d5391b7811a01082'
    k = struct.unpack_from('<5Q', data)
    assert k[:4] == (0x574156450003, 39936, (68835 << 18)+154390110*(39936-64), (39936 << 30)-2)
    h = 1469598103934665603
    for (v,) in struct.iter_unpack('<Q', memoryview(data)[40:]):
        h = ((h^v)*1099511628211) & ((1 << 64)-1)
    assert h == k[-1]
    print("Local frozen checkpoint and both block sets matched exactly.")


def inventory():
    text = (ROOT/'TRACKS.md').read_text(encoding='utf8')
    docs = [('moments', (564,565), range(1526,1532)),
            ('carry', (566,567,568,569), range(1532,1542)),
            ('sieve', (570,), range(1542,1546)),
            ('window', (571,572,573), range(1546,1550))]
    for name, keys, tags in docs:
        f = HERE.parent/(name+'.md')
        source = f.read_text(encoding='utf8')
        actual = [int(v) for v in re.findall(r'\\tag\{(\d+)\}', source)]
        assert actual == list(tags), (f, actual)
        assert source.count('$')%2 == 0 and source.count('{') == source.count('}'), f
        for key in keys:
            row, = (l for l in text.splitlines() if l.startswith(f'| T{key} |'))
            assert f'25-Inverse/{name}.md' in row and '| 无 |' in row and '| 库内已推 |' in row
    assert re.findall(r'^\| (T\d+) \| 待证 ', text, flags=re.M) == ['T07','T11','T17','T18','T36']
    assert [int(x) for x in re.findall(r'^\| T(\d+) \| ', text, flags=re.M)][:573] == list(range(1,574))
    print("T564 through T573, equations 1526 through 1549 and open items checked.")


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


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O.")
    p = ArgumentParser(description=__doc__)
    p.add_argument('--lean', help="Lean executable, tested with the 4.19.0 release")
    p.add_argument('--frozen', action='store_true', help="check this machine's frozen scan files")
    args = p.parse_args()
    inventory()
    trees()
    routing()
    common_windows()
    sieve()
    carry.scalar()
    carry.padding()
    carry.carry_variance()
    slope()
    subprocess.run([sys.executable, '-B', '-X', 'utf8',
                    ROOT/'24-Occupation/checks/primitive.py'], check=True)
    # The layer tables are archived. No heavy scan is started by these scripts.
    for name in ('dual', 'history'):
        subprocess.run([sys.executable, '-B', '-X', 'utf8',
                        ROOT/f'24-Occupation/checks/{name}.py'], check=True)
    if args.frozen:
        frozen()
    if args.lean:
        lean(args.lean)
    print("XXV finite checks completed.")


if __name__ == "__main__":
    main()
