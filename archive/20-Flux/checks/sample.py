"""Reproducible finite probes of (158) on original prefix pairs. No inference of density."""
from hashlib import shake_256
from functools import lru_cache
import argparse
from atoms import prefix, cut, check_csv

SCALE = 1 << 64
ZSET = (1,5,21,85,341)


def draw(n,r):
    k=prefix(n)
    v=int.from_bytes(shake_256(f"XX/pair/{n}/{r}".encode()).digest((2*n-k+7)//8),"little")
    c=1+v%(1<<k)
    x=c+(1<<k)*((v>>k)%(1<<(n-k)))
    y=c+(1<<k)*((v>>n)%(1<<(n-k)))
    assert (x-y)%(1<<k)==0 and max(x,y)<=1<<n
    return x,y


@lru_cache(None)
def fifth(n):
    a,b=0,n
    while a+1<b:
        m=(a+b)//2
        if m**5 >= n**3:
            b=m
        else:
            a=m
    return b


def observe(x,K,w):
    y = x // (x & -x)
    p=SCALE
    E=j=0
    marks=[]
    # The first time at 1 up to 2K+2w decides the eligibility of every candidate.
    while E<=2*K+2*w:
        if j<=K and abs(E-2*j)<=w and y<=K**3:
            weight=p if y==1 else p//(3*y+1)
            marks.append((y,E,weight))
        if y==1:
            break
        r=3*y+1
        p-=1 if r>SCALE else (p+r-1)//r
        g=(r & -r).bit_length()-1
        y=r>>g
        E+=g
        j+=1
    vals=[0]*(len(ZSET)+1)
    if y==1 and E<=2*K+2*w:
        for z,t,b in marks:
            if E-t<=w:
                for l,Z in enumerate(ZSET):
                    if z<=Z:
                        vals[l]+=b
                vals[-1]+=b
    assert 0<=vals[0]<=vals[-1]<=SCALE and vals==sorted(vals)
    return vals


def run(n,count):
    K=cut(n)
    w=fifth(K)
    assert (w-1)**5<K**3<=w**5 and (K+1)**2 * 10**9 < SCALE
    sums=[0]*(len(ZSET)+1)
    widths=(w,7*w//4,5*w//2)
    deltas=[0]*3
    totals=[0]*3
    zeros=0
    for r in range(count):
        x,y=draw(n,r)
        probes=[(observe(x,K,l),observe(y,K,l)) for l in widths]
        for side in (0,1):
            line=[p[side][-1] for p in probes]
            assert line==sorted(line)
        for j,(p,q) in enumerate(probes):
            deltas[j]+=abs(p[-1]-q[-1])
            totals[j]+=p[-1]+q[-1]
        a,b=probes[0]
        zeros+=int(a[-1]==0)+int(b[-1]==0)
        for j in range(len(sums)):
            sums[j]+=a[j]+b[j]
    return dict(N=n,k=prefix(n),K=K,w=w,pairs=count,zero_lower=zeros,
                **{"sum"+str(z):s for z,s in zip(ZSET,sums)},
                total=sums[-1],absdiff=deltas[0],total2=totals[1],absdiff2=deltas[1],
                total3=totals[2],absdiff3=deltas[2],scale=SCALE)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    rows=[]
    for n in (64,256,1024,4096):
        row=run(n,256)
        rows.append(row)
        print(n,row["K"],row["w"],row["zero_lower"],
              [round(row[k]/(512*SCALE),6) for k in ["sum1","sum5","sum21","sum85","sum341","total"]],
              [round(row[s]/(256*SCALE),6) for s in ("absdiff","absdiff2","absdiff3")],flush=True)
    check_csv("sample.csv",rows,args.write)
