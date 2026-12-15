"""Independent finite inverse sets, moving targets, cycles and the main entrance."""
import csv
from fractions import Fraction as F
from pathlib import Path
from common import step, advance, save
from kernel import kernel


def parents(y,d):
    yield 2*y
    if 2*y-d >= 3 and (2*y-d)%3 == 0:
        yield (2*y-d)//3


def first_layers(root,d,period,depth):
    layer = {root}
    prev = set()
    h = []
    total = F()
    for j in range(depth+1):
        new = layer-prev
        if period == 0:
            assert new == layer
        h.append(sum((F(1,x) for x in new),F()))
        assert len(layer) == sum(1 for x in layer if advance(x,j,d)==root)
        full = sum((F(1,x) for x in layer),F())
        if period:
            assert full == sum(h[j::-period])
        else:
            assert full == h[j]
        if j:
            assert h[j] == total + (F(1,root) if not period or j<period else 0)
        total += sum((kernel(x,d) for x in new),F())
        prev |= layer
        layer = {x for y in layer for x in parents(y,d)}
    return dict(d=d,root=root,period=period,depth=depth,h=str(h[-1]),P=str(full),
                inverse_count=len(prev),distinct_last=len(new))


def tests():
    rows = []
    path = Path(__file__).resolve().parents[2]/"18-Front"/"checks"/"cycles.csv"
    with path.open(encoding="ascii",newline="") as f:
        for record in csv.DictReader(f):
            d,r,L = (int(record[s]) for s in ("d","root","period"))
            if d not in (1,-1,5,7237):
                continue
            cycle = list(map(int,record["states"].split()))
            assert len(set(cycle))==L==len(cycle)
            assert [step(x,d) for x in cycle]==cycle[1:]+cycle[:1] and cycle[0]==r
            rows.append(first_layers(r,d,L,14))
    # These targets enter the main cycle without lying on it.
    for r in (3,4,5,7,11,21,27,41,97):
        y = r
        for _ in range(512):
            y = step(y)
            assert y != r
            if y == 1:
                break
        assert y==1
        rows.append(first_layers(r,1,0,14))
    print("Checked targets:",len(rows))
    save("branches.csv",rows)


if __name__=="__main__":
    tests()
