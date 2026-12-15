"""Last small test, actual trajectories, and independent inverse counting."""
import argparse
from collections import Counter
from atoms import advance, check_csv, cut, mass, prefix, step


def last(z, A, t, L, Y):
    # A = 2**N * 3**m, t = global time. Check all later hits, not only the next step.
    for u in range(t+1, L+1):
        if z & 1:
            A *= 3
        z = step(z)
        if z <= Y and (z << u) <= A:
            return False
    return True


def inverse(n,k,L,Y):
    bins = Counter()
    for c in range(1,2**k+1):
        v, a = advance(c,k)
        for t in range(k,L+1):
            for j in range(t-k+1):
                m = a+j
                A = 3**m << n
                for z in range(1, min(Y,A >> t)+1):
                    if j and z%3 == 0:
                        continue
                    if last(z,A,t,L,Y):
                        w = mass(t-k,j,a,v,z)
                        if w:
                            bins[c,t,m,z] += w
    return bins


def test(n,L,Y,full):
    k = prefix(n)
    H = L+max(1,n//2)
    X = 1 << n
    R = X >> k
    bins = Counter()
    first_missed = Counter()
    missing = Counter()
    raw = Counter()
    live = Counter()
    ok = Counter()

    for x in range(1,X+1):
        c = (x-1) % 2**k+1
        z, m, key = x,0,None
        entered = False
        for t in range(L+1):
            if t>=k and z<=Y:
                entered = True
                if (z << t) <= X*3**m:
                    key = (c,t,m,z)
            if t!=L:
                m += z & 1
                z = step(z)
        e = advance(z,H-L)[0]
        raw[c] += e<=2
        live[c] += e>2
        if key is None:
            missing[c] += 1
            if entered:
                first_missed[c] += 1

                at_k,a = advance(x,k)
                assert (3*Y+1)**(L-k)*at_k > (3*Y)**(L-k)*3**a*R
            continue
        _,t,m,v = key
        assert last(v,X*3**m,t,L,Y)
        assert advance(v,H-t)[0] == e
        bins[key] += 1
        ok[c] += e>2


    if full:
        assert bins == inverse(n,k,L,Y)
    for c in range(1,2**k+1):
        assert 3*Y*first_missed[c] <= R*(L-k)+3*Y
    fail = sum(missing.values())
    actual = sum(raw[c]*live[c] for c in raw)
    kept = sum(raw[c]*ok[c] for c in raw)
    assert 0 <= actual-kept <= R*fail
    return dict(N=n,k=k,L=L,H=H,Y=Y,keys=len(bins),kept=X-fail,
                no_visit=fail-sum(first_missed.values()),boundary=sum(first_missed.values()),
                mixed=actual,mixed_kept=kept,oriented=X*R,reverse_check=int(full))


def adversarial():
    # d=7237: the positive congruence 2*z = 7237 (mod 3) can have a negative lift.
    assert (2*2-7237) % 3 == 0 and (2*2-7237)//3 == -2411
    # Same t,m allow many distinct positive exits for this offset.
    examples = []
    for d in (1,5,7237):
        for n in (8,12,16):
            X = 1 << n
            cells = {}
            for x in range(1,X+1):
                if x%d == 0 and d != 1:
                    continue
                z,m,A = x,0,X
                for t in range(n+1):
                    if z & 1:
                        if ((3*z+d) << t)>3*A:
                            assert 0 <= 3*(A-(z<<t)) < (d<<t)
                            group = cells.setdefault((t,m),set())
                            group.add(z)
                            break
                        A *= 3
                        m += 1
                        z = (3*z+d)//2
                    else:
                        z //= 2
            (t,m),states = max(cells.items(),key=lambda item:len(item[1]))
            assert len(states) <= (d+5)//6
            if d == 1:
                assert all(t>=n and len(v)==1 for (t,_),v in cells.items())
            if d == 7237:
                assert len(states)>1
            examples.append(dict(d=d,N=n,t=t,m=m,distinct=len(states),low=min(states),high=max(states)))
    return examples


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    p = argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    rows = []
    for n in range(7,16):
        L = cut(n)
        for Y in (8,64,512):
            row = test(n,L,Y,n<=8 and Y==8)
            print(row,flush=True)
            rows.append(row)
    check_csv("local.csv",rows,args.write)
    check_csv("offsets.csv",adversarial(),args.write)
