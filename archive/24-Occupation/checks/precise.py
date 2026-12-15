"""Joint high-source and delayed-group bounds, including all mixed terms."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import cap
import wave as snapshots
from finite import result, sqrt_up, decimal

HERE = Path(__file__).resolve().parent


def pair(t, energy, cuts, low, branch, bits, height):
    # Distinct future first cut times give disjoint current supports.
    rank = snapshots.K-(t-max(j for j in cuts if j <= t))
    later2 = sum(F(w, snapshots.S**2) for j, (m, w) in cuts.items() if j > t)
    known = sum(energy.values(), F(0))
    delayed = sum(v for h, v in energy.items() if h >= rank)
    eps = snapshots.omission(bits)
    choices = []
    for H in range(22, height+1):
        hi, prefix = cap.high(bits, branch, t, H)
        outer = sum(w for h, w in low.items() if h < H)+hi
        above = sum(w for h, w in low.items() if rank <= h < H)+hi
        cross = sum(sqrt_up(low[h]*energy.get(h, 0)) for h in range(1, H))
        cross += sqrt_up(hi*sum(w for h, w in energy.items() if h >= H))
        # The late vector lives entirely above 2^rank. Its own squared
        # norm and each of its cross terms are included once.
        top = known+2*cross+outer+later2+2*(sqrt_up(later2*delayed)+sqrt_up(later2*above))
        assert top <= (sqrt_up(known)+sqrt_up(outer)+sqrt_up(later2)+F(1, 10**9))**2
        upper = (sqrt_up(top)+eps)**2
        choices.append((upper, H, prefix, outer, cross))
    bound, h, p, tail, cross = min(choices)
    assert known <= bound
    return dict(n=t, source_bits=bits, rank=rank, height=h, cut=p,
                partial_low=decimal(known), delayed_norm_upper=decimal(sqrt_up(later2), True),
                outside_norm_upper=decimal(sqrt_up(tail), True), inner_product_upper=decimal(cross, True),
                omission_upper=decimal(eps, True), energy_upper=decimal(bound, True),
                scaled_low=decimal(known/t), scaled_upper=decimal(bound/t, True))


def lower_bins(low, t, height):
    """Squared norms above 2^45, from the completed 2^46 table.

    Sending x to 2x gives the same endpoint one step later, at half weight.
    For the final row only, first use that fact at t-1, then push forward.
    """
    assert cap.START <= t <= cap.STOP
    if t < cap.STOP:
        return {h: 4*low[t+1][h] for h in range(1, height)}, height
    # Each output has <=2 parents. Each parent belongs to only one output.
    # The three possible input bins may overlap across rows, an upper bound.
    return {h: 8*sum(low[t][i] for i in range(max(1, h-1), h+2))
            for h in range(1, height-1)}, height-1


def test_lift():
    from collections import defaultdict
    from finite import step
    # Exact positive sources, strict left endpoints, aligned right endpoints.
    for bits in (4, 8):
        X = 1 << bits
        a = {x: F(1, x) for x in range(X+1, 5*X+1)}
        b = {x: F(1, x) for x in range(2*X+1, 10*X+1)}

        def advance(d):
            nxt = defaultdict(F)
            for x, w in d.items():
                nxt[step(x)] += w
            return nxt

        b = advance(b)
        for _ in range(21):
            assert all(m <= 2*b.get(y, 0) for y, m in a.items())
            c = advance(a)
            nb = defaultdict(F)
            for y, w in b.items():
                if y >= 3:
                    nb[y.bit_length()-1] += w*w
            test = {cap.STOP: nb, cap.STOP-1: nb}
            for j, d in enumerate((a, c)):
                table, h = lower_bins(test, cap.STOP-1+j, 14)
                for i in range(1, h):
                    lhs = sum(w*w for y, w in d.items() if y >= 3 and y.bit_length() == i+1)
                    assert lhs <= table[i]
            a, b = c, advance(b)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true")
    p.add_argument("--report", action="store_true")
    args = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    raw = snapshots.read_table(HERE/"wave.csv")
    bits, levels, cuts = snapshots.verify(raw)
    cap.constants()
    _, L, H = cap.PARAMS
    assert bits == 45 and L == bits+1 and snapshots.END == cap.STOP
    test_lift()
    low, branch = cap.table(HERE/f"cap{L}.csv", cap.PARAMS)
    table = []
    for t, values in levels.items():
        bins, height = lower_bins(low, t, H)
        table.append(pair(t, values, cuts, bins, branch, bits, height))
    assert len(table) == 55 and int(table[-1]["n"]) == 126
    if args.report:
        for row in table:
            print(row["n"], row["energy_upper"], row["scaled_low"], row["scaled_upper"])
        print("Best upper bound", min(table, key=lambda a: F(a["scaled_upper"])))
    result("precise.csv", table, args.write)
    print("Checked", len(table), "full finite-time bounds with delayed groups and tails.")


if __name__ == "__main__":
    main()
