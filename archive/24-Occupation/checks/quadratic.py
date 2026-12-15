"""Recheck ternary quadratic majorants and independently recompute small periods."""
import argparse
import csv
from functools import cache
from fractions import Fraction as F
from pathlib import Path
from harmonic import true_rows
from records import file_check

HERE = Path(__file__).resolve().parent
S, A = 1 << 29, 1 << 22
HEADER = "m d k weights centers max_a norm deduct error upper".split()
SPECS = [(5, 8, 6, "quad5.csv"),
         (15, 192, 512, "quad15a.csv"),
         (16, 256, 512, "quad16b.csv"),
         (18, 320, 576, "quad18c.csv"),
         (18, 112, 576, "quad18d.csv"),
         (18, 184, 576, "quad18e.csv"),
         (18, 248, 576, "quad18f.csv"),
         (18, 416, 384, "quad18g.csv"),
         (18, 512, 384, "quad18h.csv"),
         (17, 48, 512, "quad17j.csv"),
         (17, 80, 512, "quad17k.csv")]


def up(p, q):
    return -(-p//q)


def direct(m, start, steps):
    """Use y itself, not the scaled y coordinates of the native computation."""
    M = 3**m
    loc = [(2*y % M, list(range(((2*y-1)//3) % (M//3), M, M//3))
            if y % 3 == 2 else []) for y in range(M)]
    v = [S]*M
    f = [t*(A >> m) for t in list(true_rows(m))[-1]]
    loss = saved = prev = 0
    for k in range(1, start+steps+1):
        d = k-start+m
        if k >= start:
            norm = sum(a*a*b for a, b in zip(f, v))
            if k > start:
                loss += prev-saved
            yield m, d, k, sum(v), sum(f), max(f), norm, saved, loss, 2*norm+loss
            prev = norm
        if k == start+steps:
            break
        new = []
        g = []
        saved = 0
        for e, odd in loc:
            den = 2*S+S**2//v[e]
            t = 0
            if odd:
                w = sum(v[r] for r in odd)
                den += 9*S*S//w
                if k >= start:
                    b = sum(v[r]*f[r] for r in odd)
                    t = up(b, w)
                    # Tangent at the lower integer. No division of 128-bit
                    # products needed in the compiler used for the full table.
                    saved += (b//w)*(2*b-(b//w)*w)
            new.append(up(2*S*S, den))
            if k >= start:
                g.append(up(f[e]+3*t, 2))
        v = new
        if g:
            f = g


def small():
    # Compare with unreduced trit periods. The true H_d are numerators of
    # denominator 2^d, and W_k uses a common denominator 2^(k-1).
    rows = [[1], *true_rows(9)]
    for m, start, steps in ((2, 3, 7), (3, 4, 6), (4, 6, 4)):
        W = []
        for j, col in enumerate(rows):
            W = [c+2*(W[t % len(W)] if W else 0) for t, c in enumerate(col)]
            if j+1 < start:
                continue
            d = m+j+1-start
            table = list(direct(m, start, steps))[j+1-start]
            val = sum(up((rows[d][t % 3**d]**2) << (j+80), w << (2*d))
                      for t, w in enumerate(W))
            assert val*2*S*A*A*3**m <= table[-1]*len(W)*(1 << 80)
    assert (1 << 54)*3 < 1 << 56
    assert 2*S+10*S**2 < 2**64
    assert 2*3**19*(1 << (41+54)) < 2**128


@cache
def series(path, m, start, steps, replay=None, threads=1):
    assert 2 <= m <= 19 and m < start <= start+steps <= 4096
    if replay:
        file_check(replay, (m, start, steps, threads), path)
    with path.open(encoding="ascii", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == HEADER
        data = [tuple(map(int, row)) for row in rows]
    assert len(data) == steps+1
    if m <= 9:
        assert data == list(direct(m, start, steps))
    den = 2*S*A*A*3**m
    upper = {}
    prev = error = 0
    for i, row in enumerate(data):
        depth, d, k, w, a, maximum, norm, deduct, loss, value = row
        assert (depth, d, k) == (m, m+i, start+i)
        assert 3**m <= w <= S*3**m and 1 <= maximum < 2**41
        assert maximum <= a <= maximum*3**m and (i or a == A*3**m)
        assert maximum**2 <= norm <= maximum**2*w
        assert a*a <= norm*3**m
        assert 0 <= deduct <= prev
        error += prev-deduct
        assert error == loss and value == 2*norm+error
        assert den <= k*value and value <= den
        upper[d, k] = F(value, den)
        prev = norm
    return upper


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    p.add_argument("--data", type=Path, default=HERE)
    p.add_argument("--threads", type=int, default=6)
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    assert __debug__ and 1 <= a.threads <= 16
    small()
    for m, start, steps, name in SPECS:
        rows = series(a.data/name, m, start, steps, a.replay, a.threads)
        if a.report:
            print(name)
            for i in sorted({0, steps, *range(64, steps, 64)}):
                d, k = m+i, start+i
                q = rows[d, k]
                print(d, k, up(q.numerator*10**10, q.denominator), "in 1e-10 units")
    print("Quadratic ternary bounds checked.")


if __name__ == "__main__":
    main()
