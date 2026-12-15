"""Same actual inputs for +1 and +7237. No random bits in the trajectories."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from hashlib import shake_256
from math import isqrt, log2
from certify import D, circles, score, step, save_check

BITS = 12
MASK = 2**BITS-1
SIZES=(256,512,1024,2048)


@lru_cache(None)
def blocks(d):
    tab=[]
    for x in range(1<<BITS):
        a=b=p=0
        y=x
        for i in range(BITS):
            u=y%2
            a+=u
            b+=u if not i%2 else -u
            p=2*p+u
            y=step(y,d)
        tab.append((3**a,y,a,b,p%16))
    return tab


@lru_cache(None)
def labels(d):
    return circles(d)


def draw(n,j):
    k=13*(n+1)//25+isqrt(n+1)
    P,R=1<<k,1<<(n-k)
    width=n-k+80
    u=int.from_bytes(shake_256(f"collatz-18/{n}/{j}".encode()).digest((k+2*width+7)//8),"little")
    c=u%P+1
    q=(1-c)*pow(P,-1,D)%D
    count=(R-1-q)//D+1
    assert count>0
    def pick(shift):
        return c+P*(q+D*((u>>shift)%(1<<width)%count))
    x,y=pick(k),pick(k+width)
    assert x%P==y%P and x%D==y%D==1 and 0<x<=1<<n and 0<y<=1<<n
    return x,y


def observe(n,x,d,slow=False):
    h=2*n*n
    orig=x
    t=a=b=p=0
    tab=blocks(d)
    hi=2*n//5
    lo=(n+4)//5
    hits={}
    if not slow:
        while x.bit_length()>hi+BITS+1 and t+BITS<=10*n:
            g,y,c,e,p=tab[x&MASK]
            x=g*(x>>BITS)+y
            t+=BITS
            a+=c
            b+=e
    for m in range(hi,lo-1,-1):
        M=1<<m
        while x>M and t<10*n:
            u=x&1
            a+=u
            b+=u if not t%2 else -u
            p=(2*p+u)%16
            x=((3*x+d) if u else x)>>1
            t+=1
        if t>=4 and x<=M and p==10 and 25*M<=32*x<=31*M:
            assert x%9==1
            if d==D:assert (pow(2,t,D)*x-pow(3,a,D)*orig)%D==0
            hits[m]=x%25
    states=labels(d)
    while x not in states and t<h:
        if not slow and t+BITS<=h and x.bit_length()>BITS+2:
            g,y,c,e,p=tab[x&MASK]
            x=g*(x>>BITS)+y
            t+=BITS
            a+=c
            b+=e if not t%2 else -e
        else:
            a+=x%2
            b+=x%2 if not t%2 else -(x%2)
            t+=1
            x=step(x,d)
    if x not in states:
        return 0,hits,a,b,2*a-h-orig%2+x%2
    r,idx,ring=states[x]
    assert r!=D
    assert len(ring)%2==0
    rounds,tail=divmod(h-t,len(ring))
    ar=1 if r==1 else 402 if r==119 else 443
    br=1 if r==1 else -20 if r==119 else 29
    a+=ar*rounds
    b+=(-1)**(idx+t)*br*rounds
    for _ in range(tail):
        a+=x%2
        b+=(-1)**t*(x%2)
        t+=1
        x=step(x,d)
    return r,hits,a,b,2*a-h-orig%2+x%2


@lru_cache(None)
def cutoff(n):
    b=int(2*(n+1)/(2-log2(3)))
    assert 4**b<=4**(n+1)*3**b and 4**(b+1)>4**(n+1)*3**(b+1)
    return b


def initial_score(n,x,d):
    tab=blocks(d)
    blocks_n,rest=divmod(cutoff(n),BITS)
    a=0
    start=x%2
    for _ in range(blocks_n):
        g,y,c,_,_=tab[x&MASK]
        x=g*(x>>BITS)+y
        a+=c
    for _ in range(rest):
        a+=x%2
        x=step(x,d)
    return 2*a-cutoff(n)-start+x%2


def direct_window(n,x,d):
    a=b=s=0
    start=cutoff(n)
    prefix=initial_score(n,x,d)
    for j in range(2*n*n):
        if j==start:assert s==prefix
        a+=x%2
        b+=(-1)**j*(x%2)
        s+=score(x,d)
        x=step(x,d)
    return a,b,s


KEYS=("pairs cross unknown neutral charged sq alt score levels marks pass5 pass25 "
      "cross_marks cross_pass5 cross_pass25 post_z post_pos low low_errors low_split").split()


def sample(task):
    n,d,base=task
    z=Counter()
    for i in range(base,base+256):
        x,y=draw(n,i)
        left=observe(n,x,d)
        right=observe(n,y,d)
        if i==base:
            assert left==observe(n,x,d,True) and right==observe(n,y,d,True)
        if not i:assert left[2:]==direct_window(n,x,d)
        r,m,a,b,s=left
        u,w,e,f,v=right
        cross=bool(r and u and r!=u)
        z["pairs"]+=1
        z["cross"]+=cross
        z["unknown"]+=int(not r or not u)
        z["neutral"]+=sum(t in (1,119) for t in (r,u))
        z["charged"]+=(r==125)+(u==125)
        z["sq"]+=(a-e)**2
        z["alt"]+=(b-f)**2
        z["score"]+=s+v
        # Both orientations of (107). For +7237 classify only the two observed cycles.
        length=2*n*n-cutoff(n)
        f=s-initial_score(n,x,d)
        g=v-initial_score(n,y,d)
        num,den=(1,8) if d==1 else (9,868)
        fl=f*den<num*length
        gl=g*den<num*length
        z["post_z"]+=fl*g+gl*f
        z["post_pos"]+=fl*max(0,g)+gl*max(0,f)
        z["low"]+=fl+gl
        z["low_errors"]+=int(bool(r) and fl!=(r in (1,119)))+int(bool(u) and gl!=(u in (1,119)))
        z["low_split"]+=int(fl!=gl)
        z["levels"]+=2*n//5-(n+4)//5+1
        for j in m.keys() & w.keys():
            for g in ("", "cross_") if cross else ("",):
                z[g+"marks"]+=1
                z[g+"pass5"]+=int(m[j]%5==w[j]%5==0)
                z[g+"pass25"]+=int(m[j]==w[j] and m[j]%5==0)
    return n,d,z


def main():
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    p.add_argument("--workers",type=int,default=3)
    args=p.parse_args()
    tasks=[(n,d,l) for n in SIZES for d in (1,D) for l in range(0,(1<<21)//n,256)]
    counts={(n,d):Counter() for n,d,_ in tasks}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for n,d,z in pool.map(sample,tasks):
            counts[n,d].update(z)
    rows=[]
    for (n,d),z in counts.items():
        h=2*n*n
        assert 2*(z["sq"]+z["alt"]) <= z["pairs"]*h*h*2
        assert abs(z["low_split"]-z["cross"])<=z["low_errors"]+z["unknown"]
        rows.append(dict(N=n,d=d,h=h,b=cutoff(n),**{k:z[k] for k in KEYS}))
    save_check("paired.csv",rows,args.write)
    for d in (1,D):
        v=[r for r in rows if r["d"]==d]
        print(d,{k:sum(r[k] for r in v) for k in KEYS if k not in ["sq","alt","score","post_z","post_pos"]})


if __name__=="__main__":
    main()
