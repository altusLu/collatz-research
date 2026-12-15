"""Short meetings. Verify the two exact 401-step exceptions by rational windows."""
import argparse
import csv
import subprocess
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from cycles import ln_interval

HERE = Path(__file__).resolve().parent
Y, B, C = 2**24, 7*2**19, 65536
FIRST, SECOND = 137618105791, 272285041903


def step(x, a=1):
    return (3*x+a)//2 if x % 2 else x//2


def path(x, r, a=1):
    v = [x]
    for _ in range(r):
        x = step(x, a)
        v.append(x)
    return v


def floor3(t):
    lo, hi = 0, t
    while hi-lo > 1:
        m = (lo+hi)//2
        if 3**m < 2**t:
            lo = m
        else:
            hi = m
    assert 3**lo < 2**t < 3**(lo+1)
    return lo


def constants():
    lo, hi = ln_interval(2)
    c, d = ln_interval(3)
    assert hi < F(7, 10)
    assert F(32, B) < F(7, 10*C)
    for i in range(1, 402):
        k = floor3(i)
        u = F(3**k, 2**i)
        delta = min(1-u, 1-1/(3*u))
        assert (delta > F(7*i, 10*C)+F(802, 3*Y)) == (i <= 400)
    assert floor3(401) == 253
    assert 106 < 401-C*(401*hi-253*c)/lo
    assert C*(401*lo-253*d-F(253, 3*2**27)) > 294*hi
    assert F(3**253, 2**401) > F(B, B+401)**32
    assert 253*d-401*lo+F(253, 3*2**26) < 0
    assert 3**254 > 2**402
    assert 3**253 < 2**401
    assert C*(401*lo-253*d) > 294*hi
    assert F(1, 3) < ln_interval(F(7, 5))[0]
    assert F(313, 2500)+F(1, 11) == F(5943, 27500)
    assert 5*F(5943, 27500)-F(107, 100) > F(105, 10000)
    assert F(313, 2500)*F(7, 100) == F(8764, 10**6)
    L = 2331
    q = floor3(2952)+1
    sigma = 2*floor3(L)-L
    # floor(2*L/log2(3)) can differ by one from 2*floor(L/log2(3)).
    assert floor3(2*L)-L in (sigma, sigma+1)
    assert 3**q >= 2**2952 and 2*q >= 3000+floor3(2*L)-L
    for t in range(4, 3010):
        k = floor3(t)
        assert 2*k >= t


def construct(k, a):
    m = k-2
    q = floor3(k-1)
    h = 2**k
    b = 2**m*((a*pow(3, -m, 4)) % 4)-a
    b += h*((a-b)*pow(h, -1, 3**q) % 3**q)
    stride = h*3**q
    b += stride*((Y-b)//stride+1)
    assert Y < b <= Y+stride < Y+4**k
    p = 5*7237
    b += stride*((1-b)*pow(stride, -1, p) % p)
    assert b % p == 1 and (b-a) % 3**q == 0
    u = (b+a)//2**m
    assert b == 2**m*u-a and (pow(3, m, 4)*u-a) % 4 == 0
    z = 3*(b+a)//4-a
    assert 0 < z < b and z % 3
    assert path(b, k, a)[-1] == path(z, k-2, a)[-1] == (3**m*u-a)//4
    if a == 1:
        assert z*(B+2)**32 < b*B**32 and z*4 < b*3
        if k >= 9:
            assert path(b, 2, -1)[-1] == (3*b-1)//4 < b
            for s in (5, 7237):
                assert path(b, 4, s)[-1] == (9*b+5*s)//16 < b
    elif a == 7237 and k >= 9:
        assert path(b, 7)[-1] == (81*b+85)//128 < b
    return b


def windows(b, s, t):
    """Half-open integer intervals covering the least smaller source of a meeting."""
    v = max(s, t)
    if v == 0 or b <= 1:
        return []
    radius = (2*v+4)//5
    raw = [(1, min(v+1, b))]
    for d in range(-s, t+1):
        num, den, k = b << max(d, 0), 1 << max(-d, 0), 0
        while num > 2*b*den:
            den *= 3
            k -= 1
        while 3*num <= 2*b*den:
            num *= 3
            k += 1
        while 2*num >= v*den and k >= -t:
            if k <= s:
                z = num//den
                a, e = max(v+1, z-radius), min(b, z+radius+1)
                if a < e:
                    raw.append((a, e))
            den *= 3
            k -= 1
    result = []
    for a, e in sorted(raw):
        if not result or result[-1][1] < a:
            result.append((a, e))
        elif result[-1][1] < e:
            result[-1] = (result[-1][0], e)
    return result


def find_smaller(b, seq, t, all_y=False, reverse=False):
    s = len(seq)-1
    slots = {z:i for i, z in reversed(list(enumerate(seq)))}
    small = min(slots)
    intervals = windows(b, s, t)
    for l, r in (reversed(intervals) if reverse else intervals):
        # If small >= b an even source fails at the first step or is replaced.
        omit_even = small >= b
        for y in (range(l | 1, r, 2) if omit_even else range(l, r)):
            if not all_y and not y % 3:
                continue
            if y in slots:
                return (y, slots[y], 0)
            z = y
            for j in range(1, t+1):
                z = (3*z+1)//2 if z & 1 else z//2
                if z < y:
                    break
                if z >= small and z in slots:
                    return (y, slots[z], j)
    return None

def pilot():
    # No window, no early stop on the reference side.
    bound = 1024
    for s, t in ((0, 1), (1, 0), (3, 7), (8, 5), (12, 12), (23, 31)):
        for all_y in (False, True):
            least = {}
            for b in range(1, bound+1):
                seq = path(b, s)
                ans = find_smaller(b, seq, t, all_y)
                expected = min((least.get(z, b) for z in seq))
                if ans:
                    y, i, j = ans
                    assert y == expected < b
                    assert seq[i] == path(y, t)[j]
                else:
                    assert expected == b
                if b % 3 or all_y:
                    for z in path(b, t):
                        least.setdefault(z, b)
    for k in (*range(5, 45), 84, 127, 401, 485, 1000, 3001):
        for a in (1, 5, 7237):
            b = construct(k, a)
            # Enumerate an entire short backward tree for small k.
            if k <= 16:
                v = set(path(b, k-1, a))
                for _ in range(k-1):
                    assert min(v) >= b
                    v = {2*z for z in v} | {(2*z-a)//3 for z in v if (2*z-a) % 3 == 0}
                assert min(v) >= b


def prefix_stats():
    # Generate only surviving prefixes, lifting by one bit at a time.
    v = [(0, 0, 1)]
    for i in range(20):
        w = []
        for c, z, scale in v:
            for q in (0, 1):
                x = c+(q << i)
                p = z+scale*q
                if step(p) >= x:
                    w.append((x, step(p), scale*(3 if p % 2 else 1)))
        v = w
    count = total = 0
    for c, z, scale in v:
        if c == 0:
            continue
        # Recheck the high-part conditions from the actual parity digits.
        last, n, m = 2**18-1, c, 1
        for j in range(1, 21):
            m *= 3 if n % 2 else 1
            n = step(n)
            diff = 2**20 - (m << (20-j))
            if diff > 0:
                last = min(last, (n-c)//diff)
        assert n == z and m == scale
        for r in range(3):
            if (c+r*2**20) % 3:
                j = max(0, (last-r)//3+1)
                count += j
                total += j*c+2**20*(r*j+3*j*(j-1)//2)
    return count, total % 2**64


def reverse_targets(b):
    # Keep multiplicities just as in the direct replay.
    v = path(b, 400)
    cnt = 0
    for j in range(20):
        assert min(v) >= b and all(z % 3 for z in v)
        if j < 10:
            cnt += len(v)
        v = [2*z for z in v]+[(2*z-1)//3 for z in v if z % 9 in (2, 8)]
    return cnt


def run(report):
    with (HERE/'branch.csv').open(encoding='ascii', newline='') as inp:
        header, *data = [tuple(map(int, r.values())) for r in csv.DictReader(inp)]
    assert header[0] == 0 and header[1:3] == prefix_stats()
    assert header[3] == 11403221848
    assert header[4] == reverse_targets(FIRST)+reverse_targets(SECOND) == 55508
    hits = []
    prev = Y
    for b, *args in data:
        assert args == [0]*4 and prev < b < 2**38 and b % 9 in (1, 4, 5, 7)
        prev = b
        seq = path(b, 401)
        w = seq.pop()
        assert b > 2**27 and min(seq) == b > w
        assert sum(x % 2 for x in seq) == 253 and seq[-1] == 2*w
        if w % 9 in (2, 8):
            y = (2*w-1)//3
            assert 0 < y < b and y % 3 and step(y) == w
            if report:
                print(b, 'odd predecessor', y)
            continue
        ans = find_smaller(b, seq, 401, reverse=True)
        if ans:
            y, i, j = ans
            assert y < b and y % 3 and i <= 400 and j <= 401
            assert seq[i] == path(y, j)[-1]
            if report:
                print(b, 'found smaller', ans)
            continue
        assert b*B**32 < w*(B+401)**32
        assert (w**C << 294) < b**C < (w**C << 295)
        # The intervals alone need no assumption about the other starting points.
        cells = windows(b, 400, 401)
        h = path(b, 630).index(1)
        hits.append((b, w, h, len(cells), sum(z-a for a, z in cells)))
        if report:
            print('Exception', hits[-1])
    assert len(data) == 13
    assert hits == [(FIRST, 137190727355, 584, 9652, 3353041),
                    (SECOND, 271439450005, 612, 10149, 3513937)]
    print("Two exceptions at 401, first", FIRST, "and last through 38 bits", SECOND)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--replay', type=Path)
    parser.add_argument('--threads', type=int, default=6)
    opt = parser.parse_args()
    assert __debug__
    constants()
    pilot()
    run(opt.report)
    if opt.replay:
        with TemporaryDirectory() as tmp:
            dest = Path(tmp)/'replay.csv'
            subprocess.run([str(opt.replay.resolve()), str(opt.threads), str(dest)], check=True)
            assert dest.read_bytes() == (HERE/'branch.csv').read_bytes()


if __name__ == '__main__':
    main()
