"""Finite subeigenvector check on ternary residues. Only integer inequalities certify the bound."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse
import csv
import io

K = 9
A, B = 36602541, 10**8
Q = B - A
S = 10**13


def certificate():
    # g and v are positive integer vectors. How they are found does not enter the proof.
    m = 3**K
    n = 3*m
    g = [S]
    for j in range(K):
        r = 3**j
        h = g * 3
        lift = [3*A*g[2*y//3 % r] if y % 3 == 2 else 0 for y in range(3*r)]
        for _ in range(70):
            h = [max(10**4, (Q*h[2*y % (3*r)]+z)//B) for y, z in enumerate(lift)]
        g = h
    assert len(g) == m and min(g) > 0
    numer = [Q*g[2*y % m]+(3*A*g[(2*y-1)//3 % m] if y % 3 == 2 else 0)
             for y in range(n)]
    ratio = [(u*S+B*g[y % m]-1)//(B*g[y % m]) for y, u in enumerate(numer)]
    half = [(x+(x % 2)*n)//2 for x in range(n)]
    odd = [half[(3*x+1) % n] for x in range(n)]
    v = [S]*n
    for _ in range(48):
        prod = [x*y for x, y in zip(ratio, v)]
        v = [(Q*prod[i]+A*prod[j])//(B*S) for i, j in zip(half, odd)]
    return g, v


def check(g, v):
    # Independent final test using exact R=L(g)/g, without the ceiling used to find v.
    m, n = 3**K, 3**(K+1)
    assert len(g) == m and len(v) == n and min(g+v) > 0
    assert 3*A*A >= Q*Q and Q >= A > 0
    p, q = F(A, B), F(Q, B)
    theta = F(1000733, 1000000)
    f = []
    for y in range(n):
        lg = q*g[(2*y) % m]
        if (2*y-1) % 3 == 0:
            lg += 3*p*g[((2*y-1)//3) % m]
        f.append(lg*v[y]/g[y % m])
    inv2 = pow(2, -1, n)
    upper = F(0)
    witness = None
    for x in range(n):
        y0, y1 = (inv2*x) % n, (inv2*(3*x+1)) % n
        z = (q*f[y0]+p*f[y1])/v[x]
        assert z <= theta
        if z > upper:
            upper, witness = z, x
    assert theta/(2*q*q) < F(124493, 100000)
    # An elementary bound for the prefactor of the weighted norm comparison.
    low = min(F(w,g[y % m]) for y,w in enumerate(v))
    high = max(F(w,g[y % m]) for y,w in enumerate(v) if y % 3)
    weight = [(w*10**6+g[y % m]-1)//g[y % m] for y,w in enumerate(v)]
    U0 = F(sum(w for j,w in enumerate(weight) if j % 3),n*10**6)
    U1 = F(sum(weight[5::9]),n*10**6)
    assert low > F(189,1000) and U0 <= F(4,5)**2 and U1 <= F(37,100)**2
    assert (F(4,5)+3*F(37,100))**2/F(189,1000)+F(1,3)<20
    def fingerprint(a):
        return sha256(','.join(map(str,a)).encode("ascii")).hexdigest()
    return dict(k=K,residues=n,p=p,theta=theta,largest_ratio=upper,at_residue=witness,
                upper_base=theta/(2*q*q),weight_min=low,unit_weight_max=high,
                units_mean_upper=U0,nonunit_source_mean_upper=U1,
                sha256_g=fingerprint(g),sha256_v=fingerprint(v))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    d = check(*certificate())
    out = io.StringIO()
    w = csv.DictWriter(out,fieldnames=list(d),lineterminator="\n")
    w.writeheader()
    w.writerow(d)
    path = Path(__file__).with_suffix('.csv')
    data = out.getvalue().encode("ascii")
    if args.write:
        path.write_bytes(data)
    else:
        assert path.read_bytes().replace(b'\r\n',b'\n') == data
    print("Ternary certificate checked on", d["residues"], "residues, base <", "1.24493")


if __name__ == '__main__':
    main()
