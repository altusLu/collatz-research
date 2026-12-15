"""Nested time windows and a true-trajectory correction for the full energy."""
from argparse import ArgumentParser
from fractions import Fraction as F
from feedback import constants, policy, solve
from feedback_check import verify
from finite import result
from suffix import improved

CASES = (
    (48, 24000, 100000, 5000000, 2000, 334, 192, 1000),
    (48, 24500, 100000, 4100000, 2000, 330, 192, 15000),
    (48, 25000, 100000, 3900000, 2000, 326, 192, 30000),
    (48, 30000, 100000, 3200000, 2000, 322, 192, 150000),
    (48, 35000, 100000, 3200000, 2000, 320, 192, 300000),
    (48, 40000, 100000, 3500000, 2000, 320, 192, 480000),
    (48, 50000, 100000, 4300000, 2000, 320, 192, 875000),
    (48, 100000, 100000, 7900000, 2000, 320, 192, 2500000),
)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--write", action="store_true")
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    constants()
    out = []
    assert improved(48, 400) < F(36684, 10**9)
    assert policy(48, 400, 192)[1] > F(393175, 10**9)
    for case in CASES:
        trail = []
        row = solve(case, nested=True, witness=trail)
        assert row, case
        steps = verify(row, trail, nested=True)
        out.append(row)
        if a.report:
            print(row["bits"], row["ppb"], row["good"], row["last"], steps,
                  "strict lower vs upper", row["required_strict"], row["mass_upper"])
    result("nested.csv", out, a.write)
    print("Verified", len(out), "nested time bounds, each with independent inequalities.")


if __name__ == "__main__":
    main()
