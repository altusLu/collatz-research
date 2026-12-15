"""Same-prefix pairs, both starts 1 mod 5. No sampling inside the orbits."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from hashlib import shake_256
from math import isqrt
from constant import save_check

DIMS = (256, 512, 1024, 2048, 4096)
SIGNS = (1, -1, 5)
ROOTS = {1:(1,), -1:(1, 5, 17), 5:(1, 19, 23, 187, 347)}
BLOCK = 13
MASK = (1 << BLOCK)-1


def step(x, d):
    return ((3*x+d) if x&1 else x) >> 1


@lru_cache(None)
def blocks(d):
    rows = []
    for v in range(1 << BLOCK):
        x, a, bits = v, 0, 0
        for _ in range(BLOCK):
            a += x&1
            bits = (bits << 1)+(x&1)
            x = step(x, d)
        rows.append((3**a, x, a, bits&15))
    return rows


@lru_cache(None)
def cycles(d):
    out = {}
    for root in ROOTS[d]:
        x = root
        while x not in out:
            out[x] = root
            x = step(x, d)
        assert x == root
    return out


def draw(n, num):
    k = 13*(n+1)//25+isqrt(n+1)
    R, P = 1 << (n-k), 1 << k
    buf = shake_256(f"collatz-17/{n}/{num}".encode()).digest((k+2*(n-k+80)+7)//8)
    u = int.from_bytes(buf, 'little')
    c = 1+u%P
    q0 = ((1-c)*pow(P, -1, 5))%5
    height = (R-1-q0)//5+1
    span = 1 << (n-k+80)
    def pick(w):
        return c+P*(q0+5*(w%height))
    x, y = pick((u >> k)%span), pick((u >> k)//span%span)
    assert x%P == y%P and x%5 == y%5 == 1 and 1 <= min(x,y) <= max(x,y) <= 1 << n
    return x, y


def one(n, x, d, direct=False):
    start = x
    lo, hi = (n+4)//5, 2*n//5
    tab = blocks(d)
    a = t = bits = 0
    obs = {}
    if not direct:
        while x.bit_length() > hi+BLOCK+1 and t+BLOCK <= 10*n:
            mul, b, add, bits = tab[x&MASK]
            x = mul*(x >> BLOCK)+b
            a += add
            t += BLOCK
    missing = 0
    for m in range(hi, lo-1, -1):
        upper = 1 << m
        while x > upper and t < 10*n:
            t += 1
            a += x&1
            bits = ((bits << 1)+(x&1)) & 15
            x = ((3*x+d) if x&1 else x) >> 1
        if x > upper:
            missing = m-lo+1
            break
        if bits == 10 and t >= 4 and (25 << (m-5)) <= x <= (31 << (m-5)):
            assert x%9 == d%9
            f = (t+a)%4
            if d == 5:
                assert x%5 == pow(2, -f, 5)
            obs[m] = (f, x%125)
    label = cycles(d)
    limit = 12*(n+1)
    if not direct:
        while x.bit_length() > BLOCK+1 and t+BLOCK <= limit:
            mul, b, _, _ = tab[x&MASK]
            x = mul*(x >> BLOCK)+b
            t += BLOCK
    while x not in label and t < limit:
        x = step(x, d)
        t += 1
    if d == 5:
        j = (-start*pow(2, -n, 5))%5
        base = (start+(j << n))//5
        assert (5*base-1) >> n == j and j != 0
    return obs, label.get(x, 0), missing


KEYS = "pairs levels left_mark right_mark both same5 same25 same125 zeros5 zeros25 zeros125".split()


def batch(task):
    n, d, first, length = task
    names = ("all", "same", "different", "one_other", "specific")
    sums = [[0]*len(KEYS) for _ in names]
    matrix = [[0]*5 for _ in range(4)]
    total = 2*n//5-(n+4)//5+1
    unknown = missed = 0
    for j in range(first, first+length):
        x, y = draw(n, j)
        a, u, i = one(n, x, d)
        b, v, h = one(n, y, d)
        if j in (first, first+length-1):
            assert (a,u,i) == one(n, x, d, True)
            assert (b,v,h) == one(n, y, d, True)
        missed += i+h
        unknown += int(not u or not v)
        for data in (a, b):
            for f, z in data.values():
                matrix[f][z%5] += 1
        both = a.keys() & b.keys()
        vals = [1,total,len(a),len(b), len(both),0,0,0,0,0,0]
        for m in both:
            z, w = a[m][1], b[m][1]
            for idx, q in enumerate((5, 25, 125)):
                if (z-w)%q == 0:
                    vals[5+idx] += 1
                    vals[8+idx] += (z%5 == 0)
        wanted = (True, 0<u==v, u*v and u!=v, u*v and min(u,v)==1<max(u,v),
                  {u,v}=={1,17 if d==-1 else 187} and d!=1)
        for active, row in zip(wanted, sums):
            if active:
                for t, z in enumerate(vals):
                    row[t] += z
    return n, d, names, sums, matrix, missed, unknown


def run(jobs):
    agg = {}
    for n,d,names,sums,mat,miss,unk in jobs:
        if (n,d) not in agg:
            agg[n,d] = [names,sums,mat,miss,unk]
            continue
        bag = agg[n,d]
        for slot, patch in ((1,sums), (2,mat)):
            for row, delta in zip(bag[slot],patch):
                for k,v in enumerate(delta):
                    row[k] += v
        bag[3] += miss
        bag[4] += unk
    pairs, phase = [], []
    for n in DIMS:
        for d in SIGNS:
            names,sums,mat,miss,unk = agg[n,d]
            assert sums[1][0]+sums[2][0]+unk == sums[0][0]
            assert sum(map(sum,mat))==sums[0][2]+sums[0][3]
            for name,row in zip(names,sums):
                assert row[4]>=row[5]>=row[6]>=row[7]
                assert row[5]>=row[8]>=row[9]>=row[10]
                if d==5:
                    assert row[8]==0
                pairs.append(dict(N=n,d=d,group=name,**dict(zip(KEYS,row)),
                                  late_endpoints=miss if name=="all" else "",
                                  unknown_pairs=unk if name=="all" else ""))
            for f,row in enumerate(mat):
                phase.append(dict(N=n,d=d,phase=f,**{f"z{i}":v for i,v in enumerate(row)}))
    return pairs,phase


def main():
    if not __debug__:raise RuntimeError("assertions required")
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--workers",type=int,default=3)
    opt = parser.parse_args()
    tasks = [(n,d,l,256) for n in DIMS for d in SIGNS for l in range(0,(1<<23)//n,256)]
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        rows, mat = run(pool.map(batch,tasks))
    save_check("streams.csv", rows, opt.write)
    save_check("phase.csv", mat, opt.write)
    print("OK",len(rows),len(mat))
    for d in SIGNS:
        bag = [r for r in rows if r["group"]=="all" and r["d"]==d]
        print(d, {k:sum(r[k] for r in bag) for k in (*KEYS,"late_endpoints","unknown_pairs")})


if __name__=="__main__":
    main()
