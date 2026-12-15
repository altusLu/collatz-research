"""Pure-integer utilities shared by the XXII audit programs."""
from pathlib import Path
import argparse
import csv

HERE = Path(__file__).resolve().parent


def step(x, d=1):
    return (3*x + d)//2 if x % 2 else x//2


def advance(x, n, d=1):
    for _ in range(n):
        x = step(x,d)
    return x


def first(x, t):
    for j in range(t+1):
        if x == 1:
            return j
        x = step(x)
    return t+1


def save(name, rows):
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    path = HERE / name
    if parser.parse_args().write:
        with path.open("w", encoding="ascii", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    with path.open(encoding="ascii", newline="") as f:
        assert list(csv.DictReader(f)) == [{k:str(v) for k,v in row.items()} for row in rows]
    print(name,len(rows),"rows checked")
