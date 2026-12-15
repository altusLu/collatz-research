"""Rational enclosures for the infinite outer-cycle energy, including cross terms.

Default checks the saved integer summaries. --replay PATH reruns finite.cpp
and a separate direct-enumeration check in a fresh temporary directory.
"""
from pathlib import Path
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb, isqrt
from uuid import uuid4
import argparse
import csv
import io
import subprocess

ROOT = Path(__file__).resolve().parent
B = 28
X = 2**B
Z = 2**27
N = 76
UNIT = 2**58
LIMITS = [(3,16,60),(16,64,57),(64,256,52),(256,1024,47),
          (1024,4096,42),(4096,16384,37),(16384,65536,32)]


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def numbers(path):
    with path.open(encoding="ascii",newline="") as f:
        it = csv.reader(f)
        next(it)
        for row in it:
            yield tuple(map(int,row))


def check_file(name,data,write):
    path = ROOT/name
    if write:
        path.write_bytes(data)
    else:
        assert path.read_bytes().replace(b'\r\n',b'\n') == data, str(path)


def result(name,rows,write):
    table = io.StringIO()
    w = csv.DictWriter(table,fieldnames=list(rows[0]),lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    check_file(name,table.getvalue().encode("ascii"),write)


def command(exe, *args):
    subprocess.run([str(exe),*map(str,args)],check=True)


def small_check(exe,d):
    b,depth,z,n = 10,9,8,21
    cutoff = 2**b
    command(exe,"source",b,n,d/"small.csv")
    command(exe,"middle",b,n,depth,z,d/"small_pairs.csv",d/"small_middle.csv")
    command(exe,"fibre",b,d/"small_fibres.csv")
    command(exe,"inverse",3,43,12,b,d/"small_inv.csv")
    true = {}
    for j in range(b+1):
        buckets = [Counter() for _ in range(j+1)]
        for c in range(1,2**j+1):
            y,a = c,0
            for _ in range(j):
                a += y%2
                y = step(y)
            assert 1<=y<=3**a
            buckets[a][y] += 1
        true[j] = buckets
    for j,a,total,size,diag,cross in numbers(d/"small_fibres.csv"):
        row = true[j][a]
        assert (total,size,diag) == (sum(row.values()),len(row),sum(t*t for t in row.values()))
        assert cross == sum(3**(j-t)*m*row[(y-1)%3**a+1]
                            for t in range(a+1,j+1) for y,m in true[j][t].items())
    records = list(numbers(d/"small_pairs.csv"))
    for a,c,count in records[:-1]:
        assert count == sum(w*true[depth][c][(y-1)%3**c+1] for y,w in true[depth][a].items())
    aug = Counter()
    errs = 0
    for y in range(3,2**z+1):
        # Direct inverse enumeration calculates the rational omitted weight.
        orig = [y]
        for _ in range(depth):
            orig = [u for x in orig for u in ([2*x,(2*x-1)//3] if x%3==2 else [2*x])]
        val = sum((F(UNIT,x) for x in orig if x>cutoff),F(0))
        low = slack = 0
        for a,row in enumerate(true[depth]):
            h = 2**(b-depth)
            if h*3**a>=y:
                continue
            numer = row[(y-1)%3**a+1]*3**a
            low += numer
            if a:
                den = h*2**a-1
                slack += (numer*((2**18+den-1)//den)+2**18-1)//2**18
        aug[y] = UNIT*low//(2**depth*y)
        delta = UNIT*slack//(2**depth*y)+1
        assert aug[y] <= val <= aug[y]+delta
        errs += delta**2
    assert records[-1]==(-1,-1,errs)
    for mode in ["small","small_middle"]:
        test = []
        p = Counter({x:UNIT//x for x in range(3,cutoff+1)})
        for j in range(n+1):
            if j==depth and mode=="small_middle":
                p.update(aug)
            bins = defaultdict(list)
            nxt = Counter()
            for x,w in p.items():
                bins[x.bit_length()-1].append(w)
                if step(x)>=3:
                    nxt[step(x)] += w
            for k,row in sorted(bins.items()):
                test.append((b,j,k,len(row),sum(row),sum(t*t for t in row)))
            p = nxt
        assert test==list(numbers(d/(mode+".csv")))
    layers = [defaultdict(list) for _ in range(13)]
    for x in range(1,(42<<12)+1):
        y=x
        for layer in layers:
            if y<=42:
                layer[y].append(x)
            y=step(y)
    for k,j,y,size,s,c,t in numbers(d/"small_inv.csv"):
        xs=layers[j][y]
        assert k==b and (size,s,c,t)==(len(xs),sum(UNIT//x for x in xs),
            sum(x>cutoff for x in xs),sum(UNIT//x for x in xs if x>cutoff))
    print("Small forward, inverse, pair, residue and shift tests passed",flush=True)


def replay(exe,d):
    small_check(exe,d)
    command(exe,"fibre",B,d/"f28.csv")
    command(exe,"source",B,128,d/"s28.csv")
    command(exe,"middle",B,128,B,27,d/"x28.csv",d/"m28.csv")
    for lo,hi,n in LIMITS:
        command(exe,"inverse",lo,hi,n,B,d/f"i28_{lo}.csv")


def assemble(d,write):
    for short,stored in [("f28.csv","fibres.csv"),("x28.csv","pairs.csv")]:
        check_file(stored,(d/short).read_bytes().replace(b'\r\n',b'\n'),write)
    ycut = [2]*(N+1)
    # count, low sum of squares, high sum, omitted squares, retained squares
    inv = [[0]*5 for _ in ycut]
    for lo,hi,maxdepth in LIMITS:
        seen=0
        for b,n,y,count,mass,tc,tm in numbers(d/f"i28_{lo}.csv"):
            assert b==B and 0<=n<=maxdepth and lo<=y<hi
            assert (y-lo)*(maxdepth+1)+n==seen
            assert count>=tc>=0 and mass>=tm>=0 and count<=2**n
            seen+=1
            v=inv[n]
            v[0]+=count
            v[1]+=mass**2
            v[2]+=(mass+count)**2
            v[3]+=tm**2
            v[4]+=(mass-tm)**2
        assert seen==(hi-lo)*(maxdepth+1)
        for j in range(maxdepth+1):
            assert ycut[j]==lo-1
            ycut[j]=hi-1
    def collect(path):
        r=[[0]*4 for _ in ycut]
        for b,n,k,cells,w,sq in numbers(path):
            assert b==B and k>=1 and cells>0 and w*w>=sq and w*w<=cells*sq
            if n>N:
                continue
            r[n][0]+=cells
            r[n][1]+=w
            assert 2**(k+1)-1<=ycut[n] or 2**k>ycut[n] or ycut[n]==2
            r[n][2+int(2**(k+1)-1>ycut[n])]+=sq
        return r
    initial = collect(d/"s28.csv")
    middle = collect(d/"m28.csv")
    rows = []
    for n,y in enumerate(ycut):
        assert initial[n][2]==inv[n][4]
        assert middle[n][2]>=initial[n][2] and middle[n][3]>=initial[n][3]
        if n<B:
            assert initial[n]==middle[n]
        row = dict(n=n,Y=y,visits=inv[n][0],inv_lo=inv[n][1],inv_hi=inv[n][2],inv_tail=inv[n][3])
        for key,data in [('base',initial),('aug',middle)]:
            for col,val in zip(('cells','mass','near','far'),data[n]):
                row[key+'_'+col]=val
        rows.append(row)
    result("summaries.csv",rows,write)


def multiplicity(n,k=9):
    # For each residue retain one valid upper bound on its full inverse count.
    q=3**k
    a=[1]*q
    res=[1]
    index=[(2*i-1)//3 % (q//3) for i in range(2,q,3)]
    for _ in range(n):
        w=[max(x,y,z) for x,y,z in zip(a,a[q//3:],a[2*q//3:])]
        d=(a+a)[::2]
        for i,j in enumerate(index):
            d[3*i+2]+=w[j]
        a=d
        res.append(max(a))
    return res


def tail2(H):
    # Convexity bounds the remaining sum by the integral starting half a unit earlier.
    j=12
    return sum((F(1,i*i) for i in range(H,H+j)),F(2,2*(H+j)-1))


def word_bounds():
    f=defaultdict(F)
    rows=list(numbers(ROOT/"fibres.csv"))
    assert [(b,a) for b,a,*r in rows]==[(b,a) for b in range(B+1) for a in range(b,-1,-1)]
    for b,a,words,cells,diag,sc in rows:
        assert words==comb(b,a) and 0<cells<=min(3**a,words) and diag>=words
        assert cells*diag>=words**2 and sc>=0
        f[b]+=diag+F(2*sc,3**(b-a))
    pairs=list(numbers(ROOT/"pairs.csv"))
    assert [(a,c) for a,c,d in pairs[:-1]]==[(a,c) for a in range(B,-1,-1) for c in range(a,-1,-1)]
    assert pairs[-1][:2]==(-1,-1)
    lookup={(a,c):d for a,c,d in pairs[:-1]}
    for b,c,w,cells,diag,sc in rows:
        if b==B:
            assert lookup[c,c]==diag
            assert sum(3**(B-a)*lookup[a,c] for a in range(c+1,B+1))==sc
    aug=F(pairs[-1][-1],UNIT**2)
    for a,c,count in pairs[:-1]:
        assert 0<=count<=comb(B,a)*comb(B,c)
        aug+=F(count*(1 if a==c else 2),4**B*3**(a-c))*tail2(max(1,Z//3**a))
    base={b:f[b]*tail2(2**(B-b))/4**b for b in f}
    return base,aug


def sqrt_up(x):
    scale=10**32
    return F(1+isqrt(x.numerator*scale**2//x.denominator),scale)


def decimal(x,upper=False):
    h=10**10
    d=(x.numerator*h+((x.denominator-1) if upper else 0))//x.denominator
    return f"{d//h}.{d%h:010d}"


def verify(write):
    m=multiplicity(N)
    T,R=word_bounds()
    data=[]
    for n,Y,visits,lo,hi,invt,bc,bw,bnear,bfar,ac,aw,anear,afar in numbers(ROOT/"summaries.csv"):
        assert n==len(data) and 0<=invt<=lo<=hi and bnear<=anear<=hi
        assert 0<=bfar<=afar and aw>=bw>=0 and ac>=bc>=0
        assert Y==max([2]+[t-1 for _,t,k in LIMITS if n<=k])
        assert (Y==2)==(visits==0)
        rem,b=min((T[j]*m[n-j],j) for j in range(min(B,n)+1))
        assert rem>=F(invt,UNIT**2)
        rem-=F(invt,UNIT**2)
        first=(sqrt_up(rem)+F(X,UNIT)+sqrt_up(F(bfar,UNIT**2)))**2
        upper,method=first,"prefix"
        if n>=B:
            # Errors of the already included low sources have l1 <= X/unit.
            second=(sqrt_up(R*m[n-B])+F(X,UNIT)+sqrt_up(F(afar,UNIT**2)))**2
            if second<first:
                upper,method=second,"middle"
        upper+=F(hi,UNIT**2)
        lower=F(lo+afar,UNIT**2)
        assert 0<lower<upper
        row=dict(n=n,Y=Y,method=method,best_prefix=b,max_preimage_bound=m[n],
                 E_lower=decimal(lower),E_upper=decimal(upper,True),
                 ratio_lower=decimal(lower/n) if n else '',
                 ratio_upper=decimal(upper/n,True) if n else '')
        data.append(row)
    assert len(data)==N+1
    with (ROOT/"../../22-Balance/checks/energy.csv").open(encoding="utf-8-sig") as fp:
        for r in csv.DictReader(fp):
            t=data[int(r["n"])]
            assert F(t["E_lower"])<=F(r["E_upper"]) and F(r["E_lower"])<=F(t["E_upper"])
    assert F(data[24]["E_upper"]) < F(data[32]["E_lower"]) < F(data[40]["E_lower"])
    assert F(data[32]["E_upper"]) < F(data[40]["E_lower"])
    assert F(data[47]["ratio_upper"]) < F(data[64]["ratio_lower"])
    result("finite.csv",data,write)
    print("Energy bounds verified,",len(data),"depths. Middle squared error <=",decimal(R,True))
    for n in [12,24,32,40,48,52,56,60,64,68,72,76]:
        row=data[n]
        print(n,row['E_lower'],row['E_upper'],row['ratio_upper'])


def main():
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--replay",type=Path,metavar="EXECUTABLE")
    group.add_argument("--from-data",type=Path,metavar="DIRECTORY")
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    if args.replay:
        # A regular workspace directory inherits the same permissions as the
        # verifier and its child. Only clean the exact files created by this run.
        scratch=ROOT.parents[1]/"tmp"/("energy-"+uuid4().hex)
        scratch.mkdir(parents=True)
        try:
            replay(args.replay.resolve(),scratch)
            assemble(scratch,args.write)
        finally:
            names=['small','small_pairs','small_middle','small_fibres','small_inv',
                   'f28','s28','x28','m28']+[f'i28_{lo}' for lo,_,_ in LIMITS]
            for name in names:
                (scratch/(name+'.csv')).unlink(missing_ok=True)
            scratch.rmdir()
    if args.from_data:
        assemble(args.from_data,args.write)
    verify(args.write)


if __name__=="__main__":
    main()
