"""Exact (157) for multiple budgets by a single reverse search per target."""
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import argparse
import csv

HERE = Path(__file__).resolve().parent
PREV = HERE.parents[1] / "20-Flux" / "checks"
MAX = 35
DEPTH = 7


def save(name, rows, write):
    path = HERE / name
    if write:
        with path.open("w", newline="", encoding="ascii") as output:
            writer = csv.DictWriter(output, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    with path.open(encoding="ascii", newline="") as f:
        assert list(csv.DictReader(f)) == [{k: str(v) for k, v in row.items()} for row in rows]


def hit(z, w):
    for e in range(w + 1):
        if z == 1:
            return e
        z = (3*z + 1)//2 if z & 1 else z//2
    return w + 1


def width(k):
    return next(w for w in range(1, k+1) if w**5 >= k**3)


@lru_cache(None)
def recovery(residue, h, remaining):
    """Upper bound for the largest decrease of E-2j at a descendant."""
    if h == 0 or remaining == 0:
        return remaining
    if residue % 3 == 0:
        return 0
    best = 0
    # With e>=remaining+1 the gain is <=0 even if every later e is 1.
    for e in range(2 if residue % 3 == 1 else 1, remaining+1, 2):
        if remaining+1-e <= best:
            break
        x = (((residue << e)-1)//3) % (3**(h-1))
        best = max(best, 2-e+recovery(x, h-1, remaining-1))
    return best


def reverse(z, k, w):
    # At depth j, any extension to l<=k costs at least l-j more steps.
    # Thus E <= k+w+j. Nodes outside the *current* window must still branch.
    counts = Counter()
    def visit(y, j, E):
        if abs(E - 2*j) <= w:
            counts[j, E] += 1
        if j == k or y % 3 == 0:
            return
        if E-2*j > w and E-2*j-w > recovery(y % (3**DEPTH), DEPTH, k-j):
            return
        first = 2 if y % 3 == 1 else 1
        if y == 1:
            first = 4  # no 1 -> 1 edge when computing the first root
        for e in range(first, k+w+j+2-E, 2):
            x = ((y << e) - 1)//3
            if x % 3 or abs(E + e - 2*(j+1)) <= w:
                visit(x, j + 1, E + e)
    visit(z, 0, 0)
    return counts


def exact(k, trees):
    w = width(k)
    roots = comp = Fraction()
    visits = targets = 0
    for z, (h, counts) in trees.items():
        if z > k**3 or h > w:
            continue
        targets += 1
        num = 0
        for (j, E), mult in counts.items():
            if j <= k and abs(E - 2*j) <= w:
                visits += mult
                num += mult * 3**j << (2*k+w-E)
        weight = Fraction(num, 1 << (2*k+w))
        if z == 1:
            roots = weight
        else:
            comp += weight / (z*(3*z+1))
    return targets, visits, roots, comp


def odd_weight(x, k, w, cap=None):
    """Equivalent forward sum with f_j/v = 3^j/(2^E z_j), from a finite source."""
    v = x // (x & -x)
    y = v
    marks = []
    E = j = 0
    cap = k**3 if cap is None else cap
    while E <= 2*k+2*w:
        if j <= k and y <= cap and abs(E-2*j) <= w:
            den = 1 if y == 1 else y*(3*y+1)
            marks.append((E, Fraction(3**j * v, (1 << E)*den)))
        if y == 1:
            val = sum((b for e, b in marks if E-e <= w), Fraction())
            assert 0 <= val <= 1
            return val
        y = 3*y+1
        div = y & -y
        E += div.bit_length()-1
        j += 1
        y //= div
    return Fraction()


def main(write):
    w = width(MAX)
    trees = {}
    for z in range(1, MAX**3+1, 2):
        h = hit(z, w)
        if h <= w:
            trees[z] = h, reverse(z, MAX, w)
            print("target", z, "visits", sum(trees[z][1].values()), flush=True)
    with (PREV / "budget.csv").open(encoding="ascii", newline="") as f:
        ref = {int(r["K"]): r for r in csv.DictReader(f)}
    getcontext().prec = 50
    d0 = (Decimal(4)/3).ln()/2
    rows = []
    for k in range(2, MAX+1):
        targets, visits, roots, comp = exact(k, trees)
        total = roots+comp
        if k <= 10:
            old = ref[k]
            assert (targets, visits, roots, comp, total) == (
                int(old["targets"]), int(old["visits"]), Fraction(old["first"]),
                Fraction(old["loss"]), Fraction(old["total"]))
        if k <= 13:
            # Exhaust the full support using the actual largest certified z.
            cap = max(z for z, (h, _) in trees.items() if h <= width(k) and z <= k**3)
            limit = ((4**k << width(k)) * cap) // 3**k
            assert total == sum(odd_weight(v,k,width(k))/v for v in range(1,limit+1,2))
        # 2^(gk/2) = sqrt((4/3)^k). Avoid a floating cutoff.
        lo = range(1, 2**k+1, 2)
        rem = Fraction()
        L = 0
        for v in lo:
            if v*v * 3**k > 4**k:
                break
            rem += (1 - odd_weight(v,k,width(k)))/v
            L += 1
        real = lambda q: Decimal(q.numerator)/q.denominator
        rows.append(dict(K=k, w=width(k), targets=targets, visits=visits, first=str(roots),
                         compensation=str(comp), total=str(total), low_odds=L, R_half_g=str(rem),
                         ratio=f"{real(total)/(k*d0):.10f}",
                         excess_with_R=f"{real(total+rem)-k*d0:.10f}"))
    save("scalar.csv", rows, write)
    print("Checked", len(rows), "budgets up to", MAX, rows[-1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    main(parser.parse_args().write)
