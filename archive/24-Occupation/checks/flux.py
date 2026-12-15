"""Enclose the complete positive loss sum at every depth n=0,...,76."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from uuid import uuid4
import csv
import subprocess
from cycles import ln_interval
from finite import UNIT, decimal, numbers, result, sqrt_up

ROOT = Path(__file__).resolve().parent
SCALE = 2**54
DEPTHS = [76,74,70,66,62,57,53,48,43,38,32]


def independent(n):
    # Construct the 3-adic periods from forward words, without (357).
    m = 3**n
    values = [0]*m
    freq = Counter()
    for x in range(1,2**n+1):
        y = x
        p = 1
        for _ in range(n):
            if y % 2:
                y = (3*y+1)//2
                p *= 3
            else:
                y //= 2
        assert 1 <= y <= p
        freq[y%p,p] += p
    for (r,p), count in freq.items():
        for y in range(r,m,p):
            values[y] += count
    assert sum(values) == 2**n*m
    return values


def confirm_small(rows):
    prev = None
    for n,k,odd,total,loss,variation,one,five in rows[:6]:
        values = independent(n)
        assert one == values[1%len(values)] and five == values[5%len(values)]
        assert k == 22
        h = var = weights = 0
        for y in range(1,2**k,2):
            z = values[y % len(values)]
            denom = y*(3*y+1) << n
            term = SCALE*z//denom
            h += term
            weights += z
            if prev is not None:
                old = SCALE*prev[y%len(prev)]*2//denom
                var += abs(old-term)
        assert (total,loss,variation) == (weights,h,var)
        prev = values
    for y, col in [(1,6),(5,7)]:
        current = [(y,1)]
        for n in range(37):
            assert rows[n][col] == sum(w for x,w in current)
            if n == 36:
                break
            nxt = [(2*x,w) for x,w in current]
            nxt.extend(((2*x-1)//3,3*w) for x,w in current if x%3 == 2)
            current = nxt


def intervals(write):
    rows = list(numbers(ROOT/"flux.csv"))
    assert len(rows) == 77
    confirm_small(rows)
    with (ROOT/"finite.csv").open(encoding="ascii", newline="") as f:
        energy = list(csv.DictReader(f))
    inv = list(numbers(ROOT/"summaries.csv"))
    c,d = ln_interval(F(4,3))
    d0min,d0max = c/2,d/2
    assert len(rows) == len(energy) == len(inv)
    data = []
    for row, r, near in zip(rows, energy, inv):
        n,k,odd,total,loss,variation,one,five = row
        assert n == int(r["n"]) == near[0] == len(data)
        assert k == max(2*i+2 for i,depth in enumerate(DEPTHS) if n<=depth)
        Y = 2**k
        assert (n-15)+k <= 63 and Y > near[1] and Y//2 == odd
        assert odd <= total <= (n+1)*odd*odd*2**n
        assert 0 < one <= total and 0 <= five <= total and (five==0) == (Y<5)
        assert (one*SCALE//(4*2**n)) <= loss
        assert loss*4*2**n <= SCALE*total and variation >= 0
        far = F(r["E_upper"])-F(near[3],UNIT**2)
        tail = sqrt_up(far/(18*Y))
        lower = F(loss,SCALE)
        upper = F(loss+odd,SCALE) + tail
        assert 0 < lower < upper
        # The absolute increment sum uses the same cutoff for consecutive layers.
        prefix_var = F(max(0,variation-odd),SCALE)
        position = 'above' if lower>d0max else 'below' if upper<d0min else 'overlap'
        data.append(dict(n=n,Y=Y,H1=decimal(F(one,2**n)),
                         H5=decimal(F(five,2**n)) if Y>5 else '',
                         loss_lower=decimal(lower),loss_upper=decimal(upper,True),
                         tail_upper=decimal(tail,True),sign=position,
                         variation_lower=decimal(prefix_var)))
        if n in (0,12,24,28,32,40,48,53,57,60,66,70,74,76):
            print(n, Y, data[-1]['loss_lower'],data[-1]['loss_upper'],position)
    assert [data[j]["sign"] for j in (24,28,48,70)]==['above','below','below','above']
    result("loss.csv",data,write)
    print("77 depths enclosed. Forward word cross-checks passed.")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    parser = ArgumentParser()
    parser.add_argument("--replay",type=Path,metavar="EXECUTABLE")
    parser.add_argument("--write",action="store_true")
    opt = parser.parse_args()
    if opt.replay:
        scratch = ROOT.parents[1]/"tmp"/("flux-"+uuid4().hex+".csv")
        scratch.parent.mkdir(parents=True, exist_ok=True)
        try:
            subprocess.run([str(opt.replay.resolve()),str(scratch)],check=True)
            assert scratch.read_bytes().splitlines()==(ROOT/"flux.csv").read_bytes().splitlines()
        finally:
            scratch.unlink(missing_ok=True)
    intervals(opt.write)


if __name__ == "__main__":
    main()
