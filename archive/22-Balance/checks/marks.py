"""Integer sparse tests, first stopping times, and the terminal compensation in (228)."""
from functools import lru_cache
from math import isqrt
from common import step, save


def simple(y):
    m = y.bit_length()-1
    z = y
    if y<3:
        return False
    for l in range(1,m+1):
        z = step(z)
        # Compare the exact ratio with 2^(-l/64).
        if (z**64 << l) <= y**64:
            return False
    return True


@lru_cache(None)
def witnesses(b):
    hits = set()
    for x in range(1,b+1):
        z = x
        for _ in range(b):
            z = step(z)
            hits.add(z)
    return hits


@lru_cache(None)
def flags(y):
    return simple(y), y>=3 and y in witnesses(8*isqrt(isqrt(y)))


def stop(x):
    path = []
    y = x
    while y >= 3 and not any(flags(y)):
        path.append(y)
        y = step(y)
        assert len(path) < 64*x.bit_length()
    assert (1 << len(path)) <= x**64
    return len(path)


@lru_cache(None)
def weight(y):
    val = int(y>=3)+stop(step(y))-stop(y)
    assert val >= 0
    assert (val>0) == any(flags(y))
    return val


def trials():
    rows = []
    # Only a certificate of the bounded computations. No density inferred.
    for m in range(2,16):
        size = 1 << m
        a=b=hits=top=0
        for x in range(size,2*size):
            f,g = flags(x)
            a += int(f)
            b += int(g)
            hits += int(f or g)
            top = max(top,weight(x))
        rows.append(dict(m=m,total=size,B_count=a,D_count=b,union_count=hits,max_weight=top))
    for x in range(1,4097):
        val = bad = visits = 0
        y = x
        tau = stop(x)
        for n in range(1,129):
            val += weight(y)
            bad += int(y>2)
            visits += int(flags(y)[0])
            y = step(y)
            if n in (1,4,17,32,64,128):
                assert val-bad == stop(y)-tau
                if y>=max(3,x**4,n**4):
                    assert stop(y)==0
                if bad==n:
                    # (225) with log_2(5/3). Exponentiate without rounding.
                    assert (1<<n)*3**(64*visits) <= x**64 * (1<<visits)*5**(64*visits)
    print("6 clocks x 4096 sources, last band:",rows[-1])
    save("marks.csv",rows)


if __name__=="__main__":
    trials()
