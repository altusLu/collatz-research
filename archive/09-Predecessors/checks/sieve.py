"""Compare inverse paths of unequal lengths. All decisions use integers."""
from csv import DictWriter
from itertools import combinations
from pathlib import Path
import argparse
import io

BASE = Path(__file__).resolve().parent
LIMIT = 15
POW3 = [3**j for j in range(LIMIT+1)]
CAP = [m.bit_length()-1 for m in POW3]


def proof_constants():
    for j in range(1,LIMIT+1):
        gap = (2 << CAP[j])-POW3[j]
        assert 100*3*gap > LIMIT*POW3[j]
    assert 100*3 > LIMIT*(3**2-1)
    for n in range(1,101):
        for _ in range(1000):
            if n == 1:
                break
            n = (3*n+1)//2 if n&1 else n//2
        assert n == 1


def inverse_table(d):
    """Group all positive words by total E and terminal residue, including dropping words."""
    mod = POW3[d]
    weights = POW3[d-1::-1]
    best = {}
    growth = tied = 0
    kept = []
    for E in range(d,CAP[d]+1):
        inv = pow(2,-E,mod)
        largest, good = {}, []
        for cuts in combinations(range(1,E),d-1):
            C = sum(p << k for p,k in zip(weights,(0,)+cuts))
            r = C*inv % mod
            largest[r] = max(C,largest.get(r,0))
            if all(k <= CAP[j] for j,k in enumerate(cuts,1)):
                assert 3*C <= d*mod
                good.append((r,C,cuts))
        growth += len(good)
        for r,C,cuts in good:
            if C == largest[r]:
                tied += 1
                if r not in best:
                    kept.append((r,E,C,cuts+(E,)))
        for r,C in largest.items():
            if r not in best:
                best[r] = E,C
    assert len(kept) == len({r for r,_,_,_ in kept})
    return best, growth, tied, kept


def representative(r,d,E,C):
    # Use a genuine odd endpoint and the first representative with x > 100.
    m = POW3[d]
    y = r if r%2 else r+m
    x, rem = divmod((y<<E)-C,m)
    assert rem == 0 and x%2 and x > 0
    while x <= 100:
        y += 2*m
        x += 2 << E
    return x,y


def earlier(tables,d,r,E):
    for h in range(1,d):
        other = tables[h].get(r%POW3[h])
        if other is None:
            continue
        F,D = other
        if (POW3[d-h] << F) < (1 << E):
            return h,F,D
    return None


def lift_mask(tables,d,r,E):
    # Bit j refers to the terminal residue r + j*3^d modulo 3^(d+2).
    mask = 0
    for j in range(9):
        y = r + j*POW3[d]
        for h in (d+1,d+2):
            alt = tables[h].get(y%POW3[h])
            if alt and (1 << alt[0]) < (POW3[h-d] << E):
                break
        else:
            mask |= 1 << j
    return mask


def sieve():
    proof_constants()
    tables = {}
    stats, witnesses, survivors = [], [], []
    for d in range(1,LIMIT+1):
        tables[d], growth, tied, kept = inverse_table(d)
        extra = weight = 0
        for r,E,C,cuts in kept:
            rival = earlier(tables,d,r,E)
            if rival is None:
                extra += 1
                weight += 1 << (CAP[d]-E)
            if d != 13:
                continue
            x,y = representative(r,d,E,C)
            word = '-'.join(str(k-j) for j,k in zip((0,)+cuts,cuts))
            item = dict(word=word,r=r,E=E,C=C,x=x,y=y)
            if rival is None:
                survivors.append(item)
            else:
                h,F,D = rival
                z, rem = divmod((y<<F)-D, POW3[h])
                assert rem == 0 and z%2 and 0 < z < x
                witnesses.append(dict(**item,h=h,F=F,D=D,z=z))
        stats.append(dict(d=d,Emax=CAP[d],growth=growth,tied=tied,same_depth=len(kept),
                          shorter=extra,removed=len(kept)-extra,odd_numerator=weight,
                          odd_denominator=1<<CAP[d]))
    for row in survivors:
        row['mask'] = lift_mask(tables,13,row['r'],row['E'])
    hist = []
    for i in range(10):
        group = [w for w in survivors if bin(w['mask']).count('1') == i]
        hist.append(dict(allowed=i,words=len(group),
                         odd_numerator=sum(i << (CAP[13]-w['E']) for w in group),
                         odd_denominator=9 << CAP[13]))
    return {'depths.csv':stats, 'witnesses13.csv':witnesses,
            'survivors13.csv':survivors, 'lifts13.csv':hist}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    files = sieve()
    for name,rows in files.items():
        buf = io.StringIO(newline='')
        writer = DictWriter(buf,list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
        file = BASE/name
        if args.write:
            file.write_bytes(buf.getvalue().encode('ascii'))
        assert file.read_text(encoding='ascii') == buf.getvalue(), name
        print(name,len(rows))
    print(files['depths.csv'][12])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    main()
