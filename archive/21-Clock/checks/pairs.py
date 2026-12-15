"""Enumerate true prefix classes and compare two independent third-weight algorithms."""
import argparse
from fractions import Fraction
from functools import lru_cache
from scalar import save, width, odd_weight, PREV
import sys

sys.path.insert(0, str(PREV))
from atoms import cut, prefix, advance
from sample import observe, SCALE

UNIT = 1 << 96


def trial(n):
    k, b = prefix(n), cut(n)
    w = 5*width(b)//2
    size = 1 << (n-k)
    count = 1 << n

    @lru_cache(None)
    def weight(v):
        q = odd_weight(v, b, w)
        # Compare with the previous round's downward-rounded survival product.
        old = observe(v, b, w)[-1]
        assert old <= SCALE*q <= old+(b+1)**2
        return (q.numerator * UNIT)//q.denominator

    def value(x):
        return weight(x // (x & -x))

    # One-sided differences in sorted order. The diagonal is included.
    diff = deficit = collisions = classes = distinct = 0
    records = {}
    for c in range(1, (1 << k)+1):
        vals = sorted(value(x) for x in range(c,count+1,1 << k))
        assert len(vals) == size
        part = sum((2*j+1-size)*v for j,v in enumerate(vals))
        if n <= 11:
            assert 2*part == sum(abs(x-y) for x in vals for y in vals)
        classes += int(part > 0)
        diff += part
        deficit += size*UNIT-sum(vals)
        state = advance(c,k)
        if state in records:
            collisions += 1
            distinct += int(sum(vals) != records[state])
        else:
            records[state] = sum(vals)
    assert diff <= deficit * size
    pairs = count * size
    return dict(N=n, prefix=k, b=b, width=w, pairs=pairs,
                unequal_classes=classes, extra_classes=collisions,
                unequal_to_first=distinct,
                sum_positive=diff, sum_deficit=deficit, unit=UNIT,
                J3=f"{diff/(UNIT*pairs):.12f}", mean_deficit=f"{deficit/(UNIT*count):.12f}")


def proof_example():
    assert (prefix(6), cut(6)) == (5,33)
    assert advance(22,5) == advance(23,5) == (20,3)
    a,b,c,d = (odd_weight(x,33,22) for x in (22,23,54,55))
    assert a == b == 1
    assert c == Fraction(150094635296999121,281295958625468022784)
    assert d == Fraction(305748331160553765,562591917250936045568)
    assert a+c != b+d
    print("third-weight class averages at N=6:", (a+c)/2, (b+d)/2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    proof_example()
    rows = []
    for n in (*range(6,17),18):
        rows.append(trial(n))
        print(n, rows[-1]["pairs"], rows[-1]["J3"], rows[-1]["mean_deficit"], flush=True)
    save("pairs.csv", rows, args.write)
