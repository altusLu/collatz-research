"""Check the height version on finite samples. Run after the C++17 check."""
import csv
import math
from functools import lru_cache
from statistics import fmean

rho, q, K = (1+math.sqrt(3))/(2*math.sqrt(2)), math.sqrt(.75), math.sqrt(.5)
Gamma = 1 + K*(1+.25/(1-q))/(1-rho)
tol = 1e-10

def complement(n):
    # Compute Omega(n)=A/3**D by reversing the actual itinerary to {1,2}.
    x = n
    word = []
    while x > 2:
        bit = x & 1
        word.append(bit)
        x = (3*x+1)//2 if bit else x//2
    A, den, D = 3-x, 1, 0
    for bit in reversed(word):
        if bit:
            A *= 2
        else:
            A, den, D = 2*A-den, 3*den, D+1
    # Independent finite forward check of the two complementary words.
    x, z, w = n, A, den
    for bit in word:
        assert (x & 1) == bit and (z & 1) == 1-bit
        if bit:
            x, z = (3*x+1)//2, z//2
        else:
            x, z, w = x//2, (3*z+w)//6, w//3
    assert w == 1 and x+z == 3
    return A, D

@lru_cache(maxsize=None)
def modulus_data(L, excess):
    k = 1024*L*L
    m = 3**excess
    return 1 << k, m, pow(pow(2, k, m), -1, m)

def observable(ret, L, d):
    A, D = ret
    k = 1024*L**2
    if D > d:
        base, m, inv = modulus_data(L, D-d)
        t = (-A*inv) % m
        z = (A+(t << k))//m % base
        assert ((m*z-A) % base) == 0
        H = min(z, base-z)
        assert H > 1 << (k//8)
    else:
        H = abs(A)*3**(d-D)
        assert H.bit_length() < k and H <= 1 << (40*L+2)
    u = math.log2(H+1)/k
    return float(D>d), u, min(1.0, 8*u), H.bit_length()

def offsets(n, j):
    x, y = 0., 0.
    for i in range(j):
        if n & 1:
            x, y, n = (3*x+1)/2, y/2, (3*n+1)//2
        else:
            x, y, n = x/2, (3*y+1)/2, n//2
    return math.sqrt(x)+math.sqrt(y), math.sqrt(x*y)

def moments(values):
    avg = fmean(values)
    return avg, fmean((v-avg)**2 for v in values)

def join(left, right):
    a, v = left
    b, w = right
    return (a+b)/2, (v+w)/2 + (a-b)**2/4

def check(values, L):
    J = L//2
    size = 1 << J
    eps = 8*(40*L+3)/(1024*L**2)
    stats = [[moments(obs[a::size]) for a in range(size)] for obs in values]
    ac = bc = cc = 1.
    tests = 0
    for j in range(J, -1, -1):
        now = []
        for a in range(size):
            S, P = offsets(a+1, j)
            W = ac*S+bc*P+cc
            v, u, z = [row[a][1] for row in stats]
            assert (1-eps)**2*v <= z + tol and z <= v + eps**2/4 + tol
            assert (1-eps)**2*v <= 64*u + tol
            psi = [math.sqrt(W*r) for r in (v, u, z)]
            now.append(psi)
            if j < J:
                for b in range(3):
                    assert (previous[a][b]+previous[a+size][b])/2 <= psi[b]+tol
                tests += 1
        if j == J:
            Q, QU, QZ = [fmean(row) for row in zip(*now)]
            assert (1-eps)*Q <= QZ+tol and QZ <= Q + eps*math.sqrt(Gamma)/2+tol
            B = fmean(v for _, v in stats[0])
        previous = now
        ac, bc, cc = rho*ac+bc/4, q*bc, cc+K*ac
        size //= 2
        stats = [[join(row[a], row[a+size]) for a in range(size)] for row in stats]
    return B, Q, QU, QZ, tests

with open('summary.csv') as f:
    original = {(int(row['L']), float(row['rate'])): row for row in csv.DictReader(f)}
top = min(16, max(L for L, _ in original))
sample = [complement(n) for n in range(1, (1 << top)+1)]
total, tests = 0, 0
with open('height.csv','w',newline='') as f:
    out = csv.writer(f)
    out.writerow(['rate','L','cutoff','count','B','Q','Q_raw_height','Q_clipped_height',
                  'max_U_below_cutoff_or_equal','min_U_above_cutoff','node_tests'])
    for L in range(10, top+1):
        for rate in (2.5,3.,4.,8.):
            d = int(rate*L)
            vals = [observable(ret,L,d) for ret in sample[:1 << L]]
            b, u, z, _ = list(zip(*vals))
            B, Q, QU, QZ, ntests = check([b,u,z],L)
            high = max((t for e,t in zip(b,u) if not e), default='')
            low = min((t for e,t in zip(b,u) if e), default='')
            row = original[L,rate]
            assert int(sum(b)) == int(row['count'])
            assert abs(B-float(row['B'])) < tol and abs(Q-float(row['Q'])) < tol
            out.writerow([rate,L,d,int(sum(b)),B,Q,QU,QZ,high,low,ntests])
            tests += ntests
            total += len(b)
with open('outliers.csv') as f, open('outlier_heights.csv','w',newline='') as h:
    out = csv.writer(h)
    out.writerow(['L','n','D','H_bit_length','k','U','Z'])
    count = 0
    for row in csv.DictReader(f):
        L, n, D = (int(row[key]) for key in ['L','n','D'])
        pair = complement(n)
        assert pair[1] == D
        b, u, z, bits = observable(pair,L,8*L)
        assert b and z == 1
        out.writerow([L,n,D,bits,1024*L**2,u,z])
        count += 1
print(f'height cases={total}, nonleaf nodes={tests}, additional outlier records={count}')
