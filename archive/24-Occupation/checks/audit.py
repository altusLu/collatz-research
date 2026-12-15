"""XXIV checks of the ledger, finite arithmetic and (optionally) C++ replays."""
from collections import Counter
from pathlib import Path
import argparse
import csv
import os
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PROGRAMS = {
    "pressure": (), "finite": ("finite",), "occupation": ("critical",),
    "cycles": ("descent", "extend", "sieve"), "reciprocal": (),
    "phase": ("phase",), "flux": ("flux",), "moments": ("primary", "moments"),
    "grid": (), "integer": (), "sampling": (), "deficit": (),
    "branch_limit": ("finite",), "arrivals": (),
    "clocks": ("edges",), "prefix": ("prefix",),
    "mass": ("mass",), "ternary": (), "cross": (), "stopped": (),
    "clock48": ("clock48", "clock_count"),
    "clock42": ("clock42",), "rate": (), "filtered": ("filtered",),
    "ladder": (), "ballot": (), "ballot_mass": ("ballot_mass",),
    "survivors": ("survivors",), "entropy": ("entropy",),
    "critical_map": (), "critical_kernel": (), "excess": (), "levels": ("levels",),
    "critical_sample": ("critical_sample",), "center": ("center",),
    "shell": ("shell",), "equal": ("equal",), "checkpoints": ("checkpoints",),
    "columns": ("columns",), "negative": ("negative",),
    "histogram": ("histogram",), "four": (), "adjusted": (),
    "meeting": ("meeting",), "branch": ("branch",), "dual": ("dual", "dual_count"),
    "harmonic": ("harmonic",), "span": (), "wave": ("wave",),
    "span_check": (), "feedback": (), "feedback_check": (), "cap": ("cap",),
    "suffix": ("suffix",), "nested": (), "precise": (),
    "height": ("height",), "trit": ("trit", "trit_gain"),
    "records": ("records",), "rotation": ("rotation",), "price": ("price",),
    "quadratic": ("quadratic",), "long_window": (), "powers": (),
    "primitive": ("primitive",), "intercept": (),
    "middle": ("middle",), "middle_count": ("middle_count",), "middle_scan": (), "terminal": (), "history": ("history",),
}


def progress(claims, equations, table):
    """Check the coverage of the review and its counts, not the proofs."""
    with (HERE/"progress.csv").open(encoding="utf-8-sig", newline="") as fp:
        data = list(csv.reader(fp))
    assert data[0] == ["编号", "题名", "核对式", "与式221的关系", "主要作用", "判据归类",
                       "对照", "判断依据", "原登记边界", "文稿"]
    assert [row[0] for row in data[1:]] == [f"T{i}" for i in range(111, 564)]
    rels = ["明示全判据", "可直接推出全判据", "只判逃逸", "只判额外环"]
    roles = ["直接改写", "换观测量", "简化测量", "减少估计负担"]
    groups = ["主份额", "碰撞与峰值", "原量比较", "代表与存活", "分项检验",
              "前缀与分歧", "分量熵与幂和", "逃逸", "额外环"]
    ledger = {row[0]: row for row in table}
    matrix, other, families, docs = Counter(), Counter(), Counter(), set()
    actions = {}
    direct = []
    for key, title, tags, rel, role, group, refs, why, limit, name in data[1:]:
        i = int(key[1:])
        line = ledger[key]
        assert f"[XXIV {title}](24-Occupation/{name})" in line[2], key
        assert line[4] == limit and why.strip() and Path(claims[i]).name == name, key
        assert all(ref in ledger and ref != key for ref in refs.split("/")), key
        m = re.fullmatch(r"\((\d+)\)(?:–\((\d+)\))?", tags)
        bounds = re.search(r"式 \((\d+)\)(?:–\((\d+)\))?", line[2])
        assert m and bounds, key
        lo, hi = int(m[1]), int(m[2] or m[1])
        assert int(bounds[1]) <= lo <= hi <= int(bounds[2] or bounds[1]), key
        assert all(equations[t] == name for t in range(lo, hi+1)), key
        if rel in rels:
            assert role in roles and group in groups, key
            assert (rel == rels[2]) == (group == "逃逸"), key
            assert (rel == rels[3]) == (group == "额外环"), key
            matrix[rel, role] += 1
            families[group] += 1
            docs.add(name)
            if role == roles[0]:
                direct.append(key)
        else:
            assert rel in ("单侧或另有条件", "其他") and group == "—", key
            assert role in ("部分估计或结构", "配套工具", "有限核验", "对照或反例"), key
            other[role] += 1
        actions.setdefault(name, set()).add(role)
    notes = set(claims.values())
    assert len(notes) == 425
    assert notes == {p.relative_to(ROOT).as_posix() for p in HERE.parent.glob("*.md")
                     if p.stem != "README"}
    overview = (HERE.parent/"README.md").read_text(encoding="utf8")
    def require_row(label, nums):
        assert "| " + label + " | " + " | ".join(map(str, nums)) + " |" in overview, label
    for rel in rels:
        cells = [matrix[rel, role] for role in roles]
        require_row(rel, [*cells, sum(cells)])
    require_row("合计", [*(sum(matrix[r, role] for r in rels) for role in roles),
                         sum(matrix.values())])
    for name, count in (other | families).items():
        assert f"{name} {count} 项" in overview, (name, count)
    assert f"涉及 {len(docs)} 份文稿" in overview
    assert sum(matrix.values())+sum(other.values()) == len(data)-1
    only = lambda k: sum(v <= set(roles[:k]) for v in actions.values())
    assert (only(1), only(2), only(4)) == (11, 42, 144)
    listed = overview.split("逐项为 ", 1)[1].split("。", 1)[0]
    assert direct == re.findall(r"\[(T\d+)\]", listed)
    assert len(direct) == 12 and len(docs) == 153
    reduced = [line[0] for line in data[1:] if line[4] == roles[-1]]
    block = overview.split("### 65 项具体省掉了什么", 1)[1].split("\n### ", 1)[0]
    checked = []
    for row in block.splitlines():
        if row.startswith("| ") and "（" in row:
            count = int(re.search(r"（([0-9]+)）", row)[1])
            links = re.findall(r"\[(T\d+)\]\(([^)]+)\)", row)
            assert len(links) == count
            for key, file in links:
                assert Path(claims[int(key[1:])]).name == file
                checked.append(key)
    assert sorted(checked) == sorted(reduced) and len(reduced) == 65
    assert sum(matrix[r, c] for r in rels for c in roles[:2]) == 49
    assert sum(matrix[r, c] for r in rels for c in roles[:3]) == 99
    print(f"{len(notes)} notes reviewed by entry. {sum(matrix.values())} criterion entries "
          f"in {len(docs)} notes, {sum(other.values())} other entries. Counts only.")


def inventory():
    equations, section = {}, {}
    claims = {}
    for note in sorted(HERE.parent.glob("*.md")):
        s = note.read_text(encoding="utf8")
        if note.stem == "README":
            continue
        headline = re.match(r"^# XXIV　T(\d+)(?:–T(\d+))?　", s)
        assert headline, note
        lo, hi = map(int, (headline[1], headline[2] or headline[1]))
        for key in range(lo, hi+1):
            assert key not in claims
            claims[key] = note.relative_to(ROOT).as_posix()
        assert s.count("$") % 2 == 0 and s.count("{") == s.count("}"), note
        starts = []
        current = lo
        for part in re.finditer(r"^## T(\d+)(?!\d)|\\tag\{([^{}]+)\}", s, re.M):
            if part[1]:
                current = int(part[1])
                starts.append(current)
                continue
            tag = part[2]
            assert tag.isdigit() and int(tag) not in equations, (note, tag)
            equations[int(tag)] = note.name
            section[int(tag)] = current
        if lo != hi:
            assert starts == list(range(lo, hi+1)), (note, starts)
    assert sorted(equations) == list(range(273, 1526))
    assert sorted(claims) == list(range(111, 564))
    table = [list(map(str.strip, line.strip("|").split("|")))
             for line in (ROOT/"TRACKS.md").read_text(encoding="utf8").splitlines()
             if re.match(r"^\| T\d+ \|", line)]
    assert [r[0] for r in table] == [f"T{i:02}" for i in range(1, len(table)+1)]
    assert len(table) >= 563
    current = table[:563]
    assert {r[0] for r in current if r[1] == "待证"} == {"T07", "T11", "T17", "T18", "T36"}
    assert Counter(r[1] for r in current) == Counter({"库内已推": 558, "待证": 5})
    for key, status, statement, needs, limits in current:
        assert needs == "无" and limits
        i = int(key[1:])
        if i >= 111:
            assert "("+claims[i]+")" in statement, key
            for start, stop in re.findall(r"式 \((\d+)\)(?:–\((\d+)\))?", statement):
                for tag in range(int(start), int(stop or start)+1):
                    assert equations[tag] == Path(claims[i]).name, (key, tag)
                    assert section[tag] == i, (key, tag, section[tag])
    progress(claims, equations, current)
    for ext, names in [("cpp", {p for ps in PROGRAMS.values() for p in ps}),
                       ("py", set(PROGRAMS) | {"audit"})]:
        assert names == {path.stem for path in HERE.glob("*."+ext)}
    print(len(claims), "claims,", len(equations), "equation tags and 563 ledger entries checked.")


def prefix_controls():
    """Local competitors at a growing all-odd root, including actual arrivals."""
    def T(x):
        return (3*x+1)//2 if x & 1 else x//2

    def rep(k, m):
        z = 1+3**m*((-2*pow(3**m, -1, 2**k)) % 2**k)
        return z if z > 1 else z+(2**k)*3**m

    def check(x, k, m, depth=0):
        assert x > 1 and (x+1) % (1 << k) == 0 and (x-1) % 3**m == 0
        y = x
        for j in range(k+1):
            assert ((y+1) << j) == 3**j*(x+1)
            todo = [(y, 0, 0)]
            while todo:
                z, h, a = todo.pop()
                if a > j+m:
                    continue
                assert z >= x and (3**a << j) <= (3**j << h)
                if (3**a << j) == (3**j << h):
                    assert h == a == j and z == x
                if h >= depth:
                    continue
                todo.append((2*z, h+1, a))
                if z % 3 == 2:
                    todo.append(((2*z-1)//3, h+1, a+1))
            if j < k:
                assert y % 2 == 1
                y = T(y)
        return y

    for k in range(1, 8):
        for m in range(1, 8):
            check(rep(k, m), k, m, 15)
            # Construct an exponent by lifting solutions one trit at a time.
            # Test two different guaranteed hits for small parameters.
            if k+m <= 9:
                mod = 3**(k+m)
                rhs = (3**k*pow(2, 1-k, mod)-1) % mod
                ell, period = 1, 2
                for t in range(2, k+m+1):
                    ell = next(e for e in (ell, ell+period, ell+2*period)
                               if pow(2, e, 3**t) == rhs % 3**t)
                    period *= 3
                for e in (ell+period, ell+2*period):
                    x = ((1 << e)+1)//3**k*(1 << k)-1
                    assert check(x, k, m) == 1 << e
    assert check(31, 5, 1) == 242 and T(T(T(27))) == 31
    assert 3**2 > 2**3 and 4*3**88 < 3*2**(52+88)
    for k, h in [(43, 612), (53, 737), (1024, 16172)]:
        x = rep(k, k)
        if k == 43:
            assert x == 2376140571499414320973073818320895
        y = check(x, k, k)
        for _ in range(k, h):
            assert y > 1
            y = T(y)
        assert y == 1
    # r <= 0 in the integer prefix cannot cross to a positive integer
    # for b=1. The negative input -1 pinpoints failure for b=5,7237.
    assert T(-1) == -1 and all((-3+b)//2 > 0 for b in (5, 7237))
    print("All-odd CRT controls, finite preimage trees and actual first hits checked.")


def check_late_visits():
    """Exercise the two window lengths and both charges at the cutoff in T563.

    These are tests of counting identities, not of an infinite-time estimate.
    """
    from fractions import Fraction as Q
    for m in range(2, 136):
        n = m//2
        for r in range(1, m+2):
            k = lambda t: max(0, t-r+1)
            area = sum(k(t) for t in range(n, 2*n))
            if r <= n:
                assert n*k(m) <= 3*area
            else:
                assert 2*area == k(2*n)*(k(2*n)-1)
                assert k(m)**2 <= 4*area+5
            assert k(m) <= 2*(k(2*n)-k(n))+m-2*n
        for length in (1, 3, 7, 19, 80):
            late = Counter()
            weight = moment = 0
            for r in range(n+1, m+1):
                b = 1+(5*r % 7)
                phase = (r*r+3) % length
                for i in range(m-r+1):
                    late[(phase+i) % length] += b
                weight += b
                moment += b*max(0, 2*n-r+1)*max(0, 2*n-r)//2
            B = sum(late.values())
            assert B**2 <= weight*(4*moment+5*weight)
            assert length*sum(t*t for t in late.values()) <= B*(B+length*weight)
    for r in range(2, 500):
        assert sum(r <= 2**j < 2*r for j in range(1, 11)) == 1
        assert sum(Q(1, m) for m in range(r, 2*r)) < 1
    for h in (2, 5, 13, 80, 501):
        # A separate scalar ramp for each window, no path hypothesis.
        v = Q(1, 8)
        n = h**3
        area = v*(h*h-1)*h*h/2
        assert area/(n*h) < Q(1, 6)
        assert h*(h*v)**2/(2*n) == v*v/2
    print("Early and late cycle visits, odd cutoffs and scalar countercheck passed.")


def diagnostics():
    """Finite identities behind the review. No test of a limiting value."""
    from fractions import Fraction as Q
    from functools import cache

    def T(x, b=1):
        return (3*x+b)//2 if x & 1 else x//2

    @cache
    def minus_component(x):
        seen = set()
        while x not in seen:
            assert 0 < x and len(seen) < 10000
            seen.add(x)
            x = T(x, -1)
        return 5 in seen

    # Nonconstant invariant labels and the all-integer label. For b > 1
    # only count positive odd preimages. Include truncations on both sides
    # of the first odd image, and an incomplete final residue class.
    for b, label in [(1, lambda x: True), (-1, minus_component),
                     (5, lambda x: x % 5 != 0), (7237, lambda x: x % 7237 == 0)]:
        for t in [1, 2, 3, 13, 129, 2003, 21716 if b == 7237 else 2048]:
            G = [x for x in range(1, t+1) if label(x)]
            assert all(label(x) == label(T(x, b)) for x in range(1, t+1))
            u = max(0, (2*t-b)//3)
            assert u <= t
            N = lambda v: sum(x <= v for x in G)
            L = lambda v: sum((Q(1, x) for x in G if x <= v), Q(0))
            pos = [y for y in G if 2*y > b and (2*y-b) % 3 == 0]
            assert 3*len(pos)-len(G) == 3*N(u)-3*N(u//2)-N(t)
            lhs = sum(Q(3, 2*y-b) for y in pos)-L(t)/2
            assert 2*lhs == 2*L(u)-L(u//2)-L(t)

    @cache
    def survives(x, j):
        return x != 1 and (not j or survives(T(x), j-1))

    wrong = 0
    for t in [3, 22, 129, 2003]:
        u = (2*t-1)//3
        for j in [1, 2, 12, 43, 65, 119]:
            L = lambda h, v: sum((Q(1, x) for x in range(1, v+1)
                                  if survives(x, h)), Q(0))
            lhs = sum(Q(3, 2*y-1) for y in range(2, t+1, 3) if survives(y, j))-L(j, t)/2
            assert 2*lhs == 2*L(j+1, u)-L(j, u//2)-L(j, t)
            wrong += L(j+1, u) != L(j, u)
    assert wrong

    # Enumerate forward images from the entire relevant range x <= y*2^j.
    # Compare (357), the one-step form of (1523), and the two different
    # predecessor sums, with and without the odd-step factor.
    B, depth, K = 48, 8, Q(1, 6)
    pos = lambda x: max(0, x)
    F = lambda s: s**2-pos(s-K)**2
    P, G = [], []
    for j in range(depth+1):
        size = 2*B
        p, g = [[Q(0)]*(size+1) for _ in range(2)]
        for x in range(1, (size << j)+1):
            y, odds = x, 0
            for _ in range(j):
                odds += y & 1
                y = T(y)
            if y <= size:
                g[y] += Q(3**odds, y << j)
                p[y] += Q(1, x)
        assert all(0 < g[y] <= p[y] for y in range(1, size+1))
        G.append(g)
        P.append(p)
    for j in range(depth):
        g, p = G[j], P[j]
        diff = sum(F(G[j+1][y])-F(g[2*y]) for y in range(1, B+1))
        for y in range(1, B+1):
            a = (2*y-1)//3
            u, v = g[2*y], p[2*y]
            if y % 3 == 2:
                assert T(a) == T(2*y) == y and a % 2
                u += Q(3*a, 2*y)*g[a]
                v += p[a]
                D = F(u)-F(g[a])-F(g[2*y])
                assert D == (F(u)-F(u-g[2*y])-F(g[2*y]))-(F(g[a])-F(u-g[2*y]))
                diff -= F(g[a])+D
            assert G[j+1][y] == u and P[j+1][y] == v
        assert not diff
    for n in range(1, depth//2+1):
        W = lambda x: sum(P[j][x] for j in range(n, 2*n))/n
        for a in range(1, (2*B-1)//3+1, 2):
            u, v = W(a), W(3*a+1)
            assert u+v == sum(P[j+1][T(a)] for j in range(n, 2*n))/n
            c = pos(u+v-K)-pos(u-K)-pos(v-K)
            assert 0 <= c <= min(K, u, v)
            if u >= K and v < K:
                assert c == v
    # Surrogate finite measures on genuine cycles from (1391), including
    # the main cycle for b=1 only in this local test. Do not infer a
    # uniform estimate for other offsets from the algebraic identity.
    for b, seed, size in [(1, 1, 2), (-1, 5, 3), (5, 19, 5), (7237, 4409, 804)]:
        O, x = set(), seed
        for _ in range(size):
            O.add(x)
            x = T(x, b)
        assert len(O) == size and x == seed
        incoming = {y: [2*y] for y in O}
        for y in O:
            if 2*y > b and (2*y-b) % 3 == 0:
                incoming[y].append((2*y-b)//3)
            assert all(T(x, b) == y for x in incoming[y])
        gamma = {x for xs in incoming.values() for x in xs}-O
        assert gamma and sum(map(len, incoming.values())) == size+len(gamma)
        n = 4
        for weight in (Q(1, 5), Q(1, 41)):
            measure = {x: weight for x in O}
            for z in gamma:
                for j in range(2*n):
                    measure[z << j] = Q(1+(z+j) % 7, 16)
            early = Counter()
            late = Counter()
            total = []
            for j in range(2*n+1):
                total.append(sum(measure.get(x, 0) for x in O))
                if n <= j < 2*n:
                    early.update(measure)
                if n < j <= 2*n:
                    late.update(measure)
                nxt = Counter()
                for x, w in measure.items():
                    nxt[T(x, b)] += w
                measure = nxt
            phi = lambda v: pos(v-n*K)
            branches = 0
            for y in O:
                assert late[y] == sum(early[x] for x in incoming[y])
                if len(incoming[y]) == 2:
                    u, v = (early[x] for x in incoming[y])
                    branches += phi(u+v)-phi(u)-phi(v)
            charge = sum(phi(early[z]) for z in gamma)
            assert branches == sum(phi(late[y])-phi(early[y]) for y in O)-charge
            assert 0 <= branches <= total[2*n]-total[n]
            if weight >= K:
                assert charge > 0 and branches+charge == total[2*n]-total[n]
    print("Finite label, clock shift, predecessor and cycle boundary identities checked.")


def check_local_component():
    """Finite-height labels in the T230 audit. No asymptotic threshold inferred."""
    from fractions import Fraction as Q

    def step(x):
        return (3*x+1)//2 if x & 1 else x//2

    assert 2*Q(966, 1000)**2-1 > 0
    assert (2*Q(966, 1000)**2-1)**2 > Q(3, 4)
    assert Q(1515, 100)*Q(66048, 10**6) == Q(10006272, 10**7)
    assert Q(6603, 10**5)*Q(9999, 10000) > Q(6602, 10**5) > Q(100, 1515)
    assert (Q(3, 2)**4 < 2**3)  # the peak starting below sqrt(Z)
    positive = negative = seen = 0
    for k in range(8, 15):
        B, Z = 1 << k, 1 << (k-2)
        parent = list(range(B+1))

        def root(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for x in range(1, B+1):
            y = step(x)
            if y <= B:
                i, j = root(x), root(y)
                parent[max(i, j)] = min(i, j)
        groups, exits = {}, {}
        for x in range(1, B+1):
            u = root(x)
            if step(x) > B:
                assert u not in exits
                exits[u] = x
            if x <= Z:
                groups.setdefault(u, []).append(x)
        for u, group in groups.items():
            assert u == group[0] and u & 1
            for t in range(Z-2, Z+1):
                V = (2*t-1)//3
                chosen = [x for x in group if x <= t]
                L = lambda a: sum((Q(1, x) for x in chosen if x <= a), Q())
                signed = sum((Q(3, 2*x-1) for x in chosen if x % 3 == 2), Q())-L(t)/2
                assert 2*signed == 2*L(V)-L(V//2)-L(t)
                seen += 1
            if u == 1:
                assert u not in exits
                continue
            assert u in exits
            positive += signed > 0
            negative += signed < 0
            # The first exit is forced. Later re-entry need not belong
            # to the same finite component. Walk all the way to 1.
            for x in group:
                y, first, peak = x, None, x
                for j in range(1000):
                    if y == 1:
                        break
                    if first is None:
                        assert root(y) == u and y >= u
                        if step(y) > B:
                            first = y
                    y = step(y)
                    peak = max(peak, y)
                assert y == 1 and first == exits[u] and peak > B
            if k == 12 and u == 27:
                assert (len(group), exits[u]) == (361, 3077)
                assert Q(58770, 10**6) < signed < Q(58771, 10**6)
                y = u
                path = [u]
                while y != 1:
                    y = step(y)
                    path.append(y)
                assert (len(path)-1, max(path)) == (70, 4616)
        # The stopped entry estimate in the text uses half a moment for
        # the terminal tail and the first crossing for the prefix maximum.
        # Enumerate words once and verify the two bounds and martingale.
        base = 1 << (k//4)
        crossed, high, stopped = 0, 0, Q()
        for word in range(1 << k):
            gain = 1
            first = None
            for i in range(k):
                if word & (1 << i):
                    gain *= 3
                if first is None and gain >= base << (i+1):
                    first = Q(gain, 1 << (i+1))
            high += 2*gain >= 1 << k
            crossed += first is not None
            stopped += first if first is not None else Q(gain, 1 << k)
        assert stopped == 1 << k and crossed*base <= 1 << k
        assert Q(high, 1 << k)**2 <= 2*Q(966, 1000)**(2*k)
    assert positive and negative
    print("T230 finite components, boundary sums and stopped words checked:",
          seen, "signed sums,", positive, "positive and", negative, "negative at Z outside 1.")


def check_exterior():
    """Check the T560 boundary algebra and the fixed-word estimates separately."""
    from fractions import Fraction as Q

    # (2^(1/32)*(1+sqrt(3))/(2sqrt(2)))^1024 < 1/20000.
    s = Q(1732051, 10**6)
    assert s*s > 3
    assert 2*((1+s)**2/8)**16 < Q(99, 100)**32
    assert Q(99, 100)**1024 < Q(1, 20000)
    assert Q(1, 64)+Q(8, 32*64)+Q(33, 10000) < Q(1, 32)
    assert 2*Q(6603, 10**5) < Q(1, 2)

    def T(x):
        return (3*x+1)//2 if x & 1 else x//2

    def lines(R):
        # End at the first previously seen vertex, including one's own path.
        seen = set()
        for start in range(1, R+1):
            x, path = start, []
            while x not in seen:
                seen.add(x)
                path.append(x)
                x = T(x)
            if path:
                yield path

    M = 640
    paths = list(lines(M))
    full = set().union(*paths)
    assert len(full) == sum(map(len, paths)) and all(T(x) in full for x in full)
    # Finite sources inject a mass at their own vertex. Include that injection
    # in the divergence. Only non-source rows obey the homogeneous recurrence.
    mass, disc, stopped = Counter(), Counter(), Counter()
    alpha = Q(1, 8*M)
    for start in range(1, M+1):
        x, v, passed = start, alpha, False
        while x not in (1, 2):
            mass[x] += alpha
            disc[x] += v
            if passed:
                stopped[x] += alpha
            passed |= (x % 7 == 3)  # arbitrary test gate, before the next move
            if x % 2:
                v *= Q(3*x, 3*x+1)
            x = T(x)
    assert all(0 < disc[x] <= mass[x] <= Q(1, 8) for x in full-{1, 2})
    divergence = Counter({x: disc[x]**2 for x in full})
    for x in full:
        divergence[T(x)] -= disc[x]**2
    for y in full-{1, 2}:
        a = (2*y-1)//3 if y % 3 == 2 else 0
        v = Q(3*a, 3*a+1)*disc[a]+disc[2*y]
        assert disc[y] == v+(alpha if y <= M else 0)
        if y > M:
            assert divergence[y] == v*v-disc[a]**2-disc[2*y]**2
    count = 0
    for R in (1, 3, 7, 26, 27, 41, 97, 509):
        pieces = list(lines(R))
        kept = set().union(*pieces)
        E = full-kept
        W = {x for x in E if T(x) in kept}
        assert W and all(step in kept for step in map(T, kept))
        assert sum(divergence[x] for x in E) == sum(disc[z]**2 for z in W)
        assert sum(stopped[z] for z in W) <= sum(mass[z] for z in W) <= (M-R)*alpha
        theta = sum((mass[z]-stopped[z])*(mass[z]+stopped[z]) for z in W)
        assert theta+sum(stopped[z]**2 for z in W) == sum(mass[z]**2 for z in W)
        assert theta >= sum((mass[z]-stopped[z])**2 for z in W)
        for J in (1, 3, 8, 32, 1024):
            tail = {x for path in pieces for x in path[-J:]}
            image = []
            assert len(tail) <= J*R
            for x in kept-tail:
                for _ in range(J):
                    x = T(x)
                image.append(x)
            assert len(set(image)) == len(image) and set(image) <= kept
            count += 1
    print("Signed boundary sums with finite injections and", count,
          "disjoint segment deletions checked.")


def check_step_rows():
    """T308 addendum. Test the sums, including the leak and the last edge."""
    from fractions import Fraction as Q
    assert Q(722, 100)*Q(6603, 100000)*Q(21, 10) > 1
    K = Q(1, 6)
    def u(s):
        return min(K, s)**2
    def v(s):
        return max(s-K, 0)
    def b(s):
        return s*min(K, s)
    def T(x):
        return (3*x+1)//2 if x % 2 else x//2
    def row(s, t):
        a, e, c = (h(s+t)-h(s)-h(t) for h in (u, v, b))
        d = min(s*t, K*s, K*t)
        assert abs(a) <= 2*d and 0 <= K*e <= d and 0 <= c <= 2*d
        assert a+K*e == c
        return a, e, c
    def totals(p):
        return [sum(h(s) for x, s in p.items() if x >= 3) for h in (u, v, b)]
    for i in range(28):
        for j in range(28):
            row(Q(i, 60), Q(j, 60))
    # Independent forward push of a finite measure on the entire graph.
    p = Counter({x: Q(1, x) for x in range(1, 641)})
    tested = 0
    for n in range(41):
        q, sums = Counter(), [-h(p[4]) for h in (u, v, b)]
        for x, s in p.items():
            q[T(x)] += s
            if x >= 3 and x % 2:
                sums = [i+j for i, j in zip(sums, row(s, p[3*x+1]))]
        assert totals(q) == [i+j for i, j in zip(totals(p), sums)]
        assert sum(t*t for x, t in p.items() if x >= 3) == (
            totals(p)[0]+2*K*totals(p)[1]+sum(v(t)**2 for x, t in p.items() if x >= 3))
        assert n or v(p[4]) == Q(1, 12)
        p = q
        tested += 1
    # Now use ALL preimages for y <= Y. T(x) >= x/2 gives the initial cut.
    # Keep the incoming contribution from Y < x <= 2Y and outgoing x <= Y.
    Y = 73
    for n in range(9):
        p = Counter()
        for start in range(1, (Y << (n+1))+1):
            x = start
            for _ in range(n):
                x = T(x)
            if x <= 2*Y:
                p[x] += Q(1, start)
        q = {y: p[2*y]+(p[(2*y-1)//3] if y % 3 == 2 else 0)
             for y in range(3, Y+1)}
        sums = []
        for h in (u, v, b):
            a = sum(h(p[x]) for x in range(3, Y+1))
            extra = sum(h(p[x]) for x in range(Y+1, 2*Y+1) if T(x) <= Y)
            lost = sum(h(p[x]) for x in range(3, Y+1) if T(x) > Y)
            sums.append(a+extra-lost-h(p[4]))
        for k in range(1, (Y-2)//3+1):
            sums = [i+j for i, j in zip(sums, row(p[2*k+1], p[6*k+4]))]
        assert sums == totals(q)
        tested += 1

    # A real short-cycle control in the +5 map. At n=5 z is the last vertex.
    def T5(x):
        return (3*x+5)//2 if x % 2 else x//2
    def visited(R, time):
        seen = set()
        for x in range(1, R+1):
            for _ in range(time):
                seen.add(x)
                x = T5(x)
        return seen
    cycle = [19, 31, 49, 76, 38]
    assert list(map(T5, cycle)) == cycle[1:]+cycle[:1] and T5(11) == 19
    assert 11 in visited(3, 5) and 38 not in visited(3, 5)
    assert 38 not in visited(3, 9) and {11, 38} <= visited(3, 10)
    for R in (3, 7, 14, 39, 128):
        for n in range(1, 20):
            seen = visited(R, 2*n)
            assert sum(x % 2 and 3*x+5 in seen for x in seen) <= R
    print("Single-depth split and cut corrections checked for", tested,
          "layers. The +5 example needs the full 2n horizon.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-dir", type=Path, help="also run all compiled C++ programs")
    parser.add_argument("--threads", type=int, default=6)
    parser.add_argument("--inventory", action="store_true", help="only check notes and ledger")
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    if args.inventory and args.replay_dir:
        parser.error("--inventory cannot be used with --replay-dir")
    inventory()
    if args.inventory:
        return
    diagnostics()
    prefix_controls()
    check_late_visits()
    check_local_component()
    check_exterior()
    check_step_rows()
    suffix = ".exe" if os.name == "nt" else ""
    if args.replay_dir:
        assert 1 <= args.threads <= 16
        for binaries in PROGRAMS.values():
            for name in binaries:
                binary = args.replay_dir/(name+suffix)
                if not binary.is_file():
                    raise FileNotFoundError(binary)
    for script, binaries in PROGRAMS.items():
        cmd = [sys.executable, "-B", "-X", "utf8", str(HERE/(script+".py"))]
        if script in ("ternary", "cross", "clock42", "rate", "filtered", "entropy", "adjusted"):
            cmd.append("--full")
        if script == "clock48":
            cmd.append("--full-base")
        if args.replay_dir and binaries:
            cmd.append("--replay")
            cmd.extend(str((args.replay_dir/(p+suffix)).resolve()) for p in binaries)
            if script in ("cycles", "clocks", "mass", "clock48", "clock42", "ballot_mass", "survivors", "entropy", "levels", "critical_sample", "center", "shell", "equal", "checkpoints", "negative", "histogram", "meeting", "branch", "dual", "harmonic", "wave", "cap", "suffix", "price", "quadratic", "primitive", "middle", "middle_count"):
                cmd.extend(["--threads", str(args.threads)])
        print("Running", script, flush=True)
        subprocess.run(cmd, check=True, cwd=ROOT)
    mode = "with C++ replay" if args.replay_dir else "using saved summaries"
    print("XXIV checks passed", mode + ". No asymptotic limit is certified by this program.")


if __name__ == "__main__":
    main()
