"""Exact same-prefix finite collision counts. Does not certify a vanishing limit."""
import argparse
from fractions import Fraction
from math import asin, isqrt, pi, log2
from pathlib import Path
import subprocess
from uuid import uuid4

from cycles import ln_interval
from moments import ROOT, data
from occupation import step


def clocks(N, n, R, w):
    # Certify floor(beta i), floor(sqrt(n)), 1+floor(2 sqrt(n)/log(n+2)).
    i = N+1
    assert 4**n <= 3**n * 4**i and 4**(n+1) > 3**(n+1)*4**i
    assert R == isqrt(n) and 1 <= w <= R
    e = (n+2).bit_length()-1
    a,b = ln_interval(2)
    l,h = ln_interval(Fraction(n+2, 2**e))
    assert (w-1)**2*(e*b+h)**2 <= 4*n < w*w*(e*a+l)**2


def direct(N,k,n,R,w):
    # Explicit independent enumeration of ordered pairs and delays.
    ans = [0]*9
    for c in range(1,2**k+1):
        cell = []
        for x in range(c,2**N+1,2**k):
            path = [x]
            for _ in range(max(5*(N+1),n+w+R)):
                path.append(step(path[-1],1))
            z = path[n]
            if z>=3:
                assert z not in path[n+1:n+R]
            a = int(1 in path[:n+1])
            b = int(1 in path[:5*(N+1)+1])
            cell.append((path,a,b))
            ans[0] += a
            ans[2] += b
            ans[4] += z>=3
        for x,h,f in cell:
            for y,i,j in cell:
                ans[1] += h*i
                ans[3] += f*j
                for s in range(3):
                    ans[5+s] += x[n] == y[n-s] >= 3
                ans[8] += sum(u==v>=3 for u in x[n:n+w] for v in y[n:n+w])
    return ans


def verify():
    rows = [list(map(int,row.values())) for row in data("mass.csv")]
    assert [r[0] for r in rows] == list(range(1,31))
    for N,k,n,R,w,X,P,*s in rows:
        clocks(N,n,R,w)
        assert k == min(N,13*(N+1)//25+isqrt(N+1))
        assert X == 2**N and P == X*2**(N-k)
        a,aa,b,bb,d,m,u,v,g = s
        J = P//X
        assert a*a <= aa*2**k and b*b <= bb*2**k
        assert 0 <= a <= b <= X and 0 <= aa <= bb <= b*J and aa <= a*J
        assert X-b <= d <= X-a and d <= m <= min(J*d, P-2*a*J+aa)
        assert (m-d)%2 == 0 and 0 <= u <= J*d and 0 <= v <= J*d
        assert m <= g <= J*d*w*w
        if N<=13:
            assert s == direct(N,k,n,R,w)
        if N>=27:
            A = 0.25+asin((1-log2(3)/2)*13/25)/(2*pi)
            print(f"N={N} k={k} diag={d/m:.6f} B0={R*m/P:.9f} "
                  f"B1={R*u/P:.9f} B2={R*v/P:.9f} W={R*g/(P*w*w):.9f} "
                  f"central={a/X-aa/P:.8f} corrected={2*a/X-aa/(A*P):.8f} "
                  f"late={b/X-bb/P:.8f}")
    print("30 original prefix rows; 13 checked by enumerating each allowed pair and delay.")


def replay(exe,threads):
    sandbox = ROOT.parents[1]/"tmp"
    sandbox.mkdir(exist_ok=True)
    dest = sandbox/(uuid4().hex+".csv")
    try:
        subprocess.run([str(exe.resolve()),"30",str(threads),str(dest)],check=True)
        assert dest.read_bytes().splitlines()==(ROOT/"mass.csv").read_bytes().splitlines()
    finally:
        dest.unlink(missing_ok=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not use -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--threads",type=int,default=6)
    parser.add_argument("--replay",type=Path)
    opts = parser.parse_args()
    verify()
    if opts.replay:
        assert 1 <= opts.threads <= 16
        replay(opts.replay,opts.threads)
