"""First-hit layers and the signed mod-3 identity, using integer error bounds."""
import argparse
from fractions import Fraction
from scalar import save, width

S = 1 << 100


def parents(y):
    yield 2*y
    if y % 3 == 2 and y != 2:  # omit the return to the root
        yield (2*y-1)//3


def signed(y, scale):
    if y % 3 != 2:
        return (-scale)//(2*y)
    return scale*(4*y+1)//(2*y*(2*y-1))


def forward(y, t):
    for j in range(t+1):
        if y == 1:
            return True
        y = (3*y+1)//2 if y % 2 else y//2
    return False


def calculate():
    layer = [1]
    sums = []
    count = 0
    signed_sum = 0
    exact_sum = Fraction()
    probes = (2,5,10,20,30,35,50,80,125,200,320,450)
    clocks = {k: width(k) for k in probes}
    for t in range(max(clocks.values())+1):
        small = [k for k in probes if clocks[k] == t]
        if t <= 13:
            for x in layer:
                exact_sum += Fraction(3 if x%3 == 2 else 0,2*x-1)-Fraction(1,2*x)
        signed_sum += sum(signed(y,S) for y in layer)
        count += len(layer)
        if t == 0:
            assert layer == [1]
        new = [x for y in layer for x in parents(y)]
        if t >= 1:
            h = sum(S//x for x in new)
            assert -count <= signed_sum-h <= len(new)
            if t <= 13:
                assert exact_sum == sum(Fraction(1,x) for x in new)
            if small:
                sums.extend(dict(K=k,t=t,Y=k**3,level_size=len(new),certified_all=count,
                                 H_layer_units=h,uncut_units=signed_sum,scale=S) for k in small)
        layer = new
    # Recreate the finite trace by inverse enumeration and by direct tests for small K.
    first = [1]
    for t in range(max(clocks.values())+1):
        items = [s for s in sums if s["t"] >= t]
        for row in items:
            Y = row["Y"]
            take = [x for x in first if x <= Y]
            row["certified_small"] = row.get("certified_small",0) + len(take)
            row["cut_units"] = row.get("cut_units",0) + sum(signed(y,S) for y in take)
        first = [x for y in first for x in parents(y)]
    for row in sums:
        if row["K"] <= 50:
            vals = [y for y in range(1,row["Y"]+1) if forward(y,row["t"])]
            assert len(vals) == row["certified_small"]
            assert sum(signed(y,S) for y in vals) == row["cut_units"]
        row["H_layer"] = f"{row['H_layer_units']/S:.12f}"
        row["cut"] = f"{row['cut_units']/S:.12f}"
        print(row["K"], row["t"],row["level_size"],row["H_layer"],row["cut"])
    assert [r["K"] for r in sums] == list(probes)
    return sums


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    save("trace.csv",calculate(),parser.parse_args().write)
