"""Rational checks for (345)-(351). Verify all saved lag summaries, then
independently enumerate the first twelve dyadic scales with unbounded integers.
"""
from collections import Counter
from fractions import Fraction as F
from math import factorial, sqrt
from pathlib import Path
from uuid import uuid4
import argparse
import csv
import subprocess
from cycles import ln_interval

ROOT = Path(__file__).resolve().parent


def constants():
    a, b = ln_interval(2)
    c, d = ln_interval(3)
    dlt = F(13, 50)
    assert c > F(1098612, 10**6) and d < F(1098613, 10**6)
    assert 4*dlt < c and dlt < a and b < c-dlt
    assert dlt < 2*a-d and 2*b-c < c-dlt
    # 9/8 bands and the example in (333).
    assert dlt < ln_interval(F(4, 3))[0]
    assert dlt < ln_interval(F(15, 11))[0]
    assert dlt < ln_interval(F(20, 11))[0]
    e = sum(dlt**k/factorial(k) for k in range(5))
    assert c/(dlt+2*(3-e)/(3+e)) > F(10436, 10000)
    t = dlt/2
    ch = sum(t**(2*k)/factorial(2*k) for k in range(4))+(
        t**8/factorial(8)/(1-t*t/90))
    assert F(7, 8)*d*ch**2 < F(9777, 10000)
    assert ch**2 < F(1017, 1000)
    r = [F(3, 4)*(1/x+x/3) for x in [F(2), F(4, 3)]]
    assert r == [F(42, 48), F(43, 48)] and 43*r[0] == 42*r[1]
    print("Interval and lag constants verified.")


def step(x):
    return (3*x+1 if x % 2 else x)//2


def row(lo, hi, n):
    z = Counter()
    for x in range(lo+1, hi+1):
        for _ in range(n):
            x = step(x)
        if x >= 3:
            z[x] += 1
    return z


def dot(r, s):
    return sum(v*s[x] for x, v in r.items())


def check(path):
    with (ROOT/"critical.csv").open(encoding="utf8", newline="") as f:
        same = {int(r["m"]): (int(r["n"]), int(r["pairs"])) for r in csv.DictReader(f)
                if r["d"] == "1"}
    with path.open(encoding="utf8", newline="") as f:
        rows = [tuple(map(int, t)) for t in list(csv.reader(f))[1:]]
    assert [(r[0],r[2]) for r in rows] == [
        (m,j) for m in range(1,29) for j in range(1,min(same[m][0],12)+1)]
    elapsed = {}
    fixed = {}
    for m, n, j, p, e, cross, scale2, scale4, band in rows:
        assert (n, p) == same[m] and 4**(n-1) < 4**m*3**(n-1) and 4**m*3**n <= 4**n
        assert p >= 0 and e >= 0 and p+e >= 2*cross >= 0 and cross**2 <= p*e
        assert max(p, e, cross, scale2, scale4) <= 4**m and band == 0
        assert fixed.setdefault(m,(scale2,scale4,band)) == (scale2,scale4,band)
        elapsed[m,j] = cross
        if m <= 12:
            X = 2**m
            if j == 1:
                a = row(0,X,n)
                assert dot(a,a) == p
                if m>=2:
                    t = same[m-1][0]
                    assert scale2 == dot(row(0,X//2,t),row(0,X,t))
                if m>=3:
                    t = same[m-2][0]
                    assert scale4 == dot(row(0,X//4,t),row(0,X,t))
                    assert band == dot(row(X,9*X//8,n),row(2*X,9*X//4,n))
            b = row(0,X,n-j)
            assert dot(b,b) == e and dot(a,b) == cross
    assert elapsed[6,2] < elapsed[6,1] and elapsed[9,2] > elapsed[9,1]
    assert 43*elapsed[9,1] > 42*elapsed[9,2]
    assert 43*elapsed[10,1] < 42*elapsed[10,2]
    print("m n pairs1 pairs2 scaled_lag_gap scaled_cycle_combination")
    for m in (6,9,10,16,20,24,26,27,28):
        n = same[m][0]
        r, s = elapsed[m,1], elapsed[m,2]
        scale = sqrt(n)/4**m
        print(m,n,r,s,format(scale*(s-r),".9f"),format(scale*(43*r-42*s),".9f"))
    print(len(rows), "lag rows checked. 26 pairs of separated bands have zero collisions.")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", type=Path, metavar="EXECUTABLE")
    args = parser.parse_args()
    constants()
    path = ROOT/"phase.csv"
    check(path)
    if args.replay:
        scratch = ROOT.parents[1]/"tmp"/("phase-"+uuid4().hex+".csv")
        scratch.parent.mkdir(parents=True, exist_ok=True)
        try:
            subprocess.run([str(args.replay.resolve()),"28",str(scratch)],check=True)
            assert scratch.read_bytes().splitlines()==path.read_bytes().splitlines()
        finally:
            scratch.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
