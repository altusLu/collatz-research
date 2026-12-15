"""Deterministic same-prefix experiment with exact integer gates, including both orientations."""
import argparse
import csv
import math
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from locks import check_csv, D, HERE, psi, score, step
from paired import draw, cutoff, blocks, labels, BITS, MASK, SIZES

POWERS=(1,8,32)
STAGES=("N1","before","b","after")
# xi=1/10 for the original statistic, xi=1/120 at d=7237's own scale.
@lru_cache(None)
def intervals(n):
    b=cutoff(n)
    w=math.ceil(math.sqrt(n*math.log(n)))
    m=n.bit_length()-1+6
    return b,m,(n-1,b-2*w,b,b+2*w),(5*(n+1)-b,math.isqrt(n)*(n.bit_length()-1)**2,2*n*n-b)


@lru_cache(None)
def period_sums(d,root):
    c=labels(d)[root][2]
    S=[0]
    A=[0]
    for y in c*2:
        u=score(y,d)
        S.append(S[-1]+u)
        A.append(A[-1]+abs(u))
    return S,A


def trajectory(n,d,start,slow=False):
    b,m,times,windows=intervals(n)
    x=start
    j=0
    tab=blocks(d)
    states=labels(d)
    seen=[]
    at=None
    target=1<<m
    # No skipped transition can drop by more than a factor of 2 per step.
    for t in times:
        if not slow:
            while j+BITS<=t and x>target<<BITS:
                g,y,*_=tab[x&MASK]
                x=g*(x>>BITS)+y
                j+=BITS
        while j<t:
            if at is None and x<=target and x%2:at=(j,x)
            x=step(x,d)
            j+=1
        seen.append(x)
        if t==b:initial=x
    if at is None:
        while j<=b+n:
            if x<=target and x%2:
                at=(j,x)
                break
            x=step(x,d)
            j+=1
    # Single-scale hard cut. Misses remain in the denominator, with local bit zero.
    if at is not None:
        z=at[1]
        for _ in range(6*m):z=step(z,d)
        assert z<4**(3*m)
        local=psi(z,d,3*m)
        assert local==int(z in (d,2*d))
    else:local=0
    x=initial
    S=[0]
    A=[0]
    while x not in states:
        u=score(x,d)
        S.append(S[-1]+u)
        A.append(A[-1]+abs(u))
        x=step(x,d)
        if len(S)>100000:raise ArithmeticError("unclassified endpoint")
    root,idx,c=states[x]
    assert root in ((1,) if d==1 else (119,125))
    p=len(c)
    a=len(S)-1
    ps,pa=period_sums(d,root)
    def sums(t):
        if t<=a:return S[t],A[t]
        q,r=divmod(t-a,p)
        return (S[-1]+q*ps[p]+ps[idx+r]-ps[idx], A[-1]+q*pa[p]+pa[idx+r]-pa[idx])
    obs=[]
    for h in windows:
        t=(9*h+15)//16
        u=h//20
        f,g=sums(h)
        late=sums(t+2*h)[1]-sums(t)[1]
        early=g-sums(u)[1]
        w=2*h-late
        v=h-u-early
        penalty=4*(initial&1)+5*(initial-1).bit_length()
        if d==1 and 8*f<h and 16*penalty<=h:
            assert w==2*h
        if slow and h!=windows[-1]:
            y=initial
            fs=ws=vs=0
            for l in range(t+2*h):
                fs+=score(y,d)*(l<h)
                ws+=psi(y,d,1)*(t<=l)
                vs+=psi(y,d,1)*(u<=l<h)
                y=step(y,d)
            assert (f,w,v)==(fs,ws,vs)
        knots=(int(d==1 and a<=h//3),int(d==1 and a<=2*h//3))
        cost=2*(initial-1).bit_length()+(2*h).bit_length()+1
        safe=(2*penalty<=h and 27*((h+2)//3)+100*cost<10*h)
        obs.append((f,w,v,penalty,knots,safe))
    return root,at is not None,local,tuple(seen),obs


def sample(task):
    n,d,base=task
    b,m,times,windows=intervals(n)
    q=Counter()
    rows=[Counter() for _ in windows]
    for index in range(base,base+256):
        starts=draw(n,index)
        pair=[trajectory(n,d,x) for x in starts]
        if index==base:
            assert pair==[trajectory(n,d,x,True) for x in starts]
        q["pairs"]+=1
        q["cross"]+=pair[0][0]!=pair[1][0]
        q["local_split"]+=pair[0][2]!=pair[1][2]
        for root,entered,local,seen,obs in pair:
            q["local"]+=local
            q["not_in_time"]+=not entered
            for stage,x in zip(STAGES,seen):
                for k in (1,3,6):
                    q[stage+str(k)]+=psi(x,d,k)
        for k,h in enumerate(windows):
            z=rows[k]
            for side in (0,1):
                f,w,v,c,top,_=pair[side][4][k]
                g,a,e,u,other,safe=pair[1-side][4][k]
                event=8*g<h and 10*(f-g)>=h
                hit1,hit2=(y and not x for x,y in zip(top,other))
                z["cut1"]+=hit1
                z["cut2"]+=hit2
                z["cut_union"]+=hit1 or hit2
                z["cut_miss"]+=event and not (hit1 or hit2)
                z["cut_uncovered_low"]+=8*g<h and not safe
                if d==1 and safe and event:assert hit1 or hit2
                z["U"]+=event
                z["U_scaled"]+=event if d==1 else 868*g<9*h and 120*(f-g)>=h
                z["late_pure"]+=a==2*h
                z["both_good_U"]+=event and 20*max(c,u)<=h
                z["post_z"]+=f*(8*g<h if d==1 else 868*g<9*h)
                bad_low=60*g < -h or (8*g<h and a!=2*h)
                z["bad_low"]+=bad_low
                z["regular_U"]+=event and not bad_low
                z["exception"]+=int(20*max(c,u)>h)
                den=h-h//20
                if event and not bad_low:
                    assert a==2*h and 30*v<=29*den
                for l in POWERS:
                    z["R"+str(l)]+=a**l*(den**l-v**l)
                    z["M"+str(l)]+=a**l*(den-v)
    return n,d,q,rows


def main():
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    p.add_argument("--workers",type=int,default=3)
    args=p.parse_args()
    with (HERE.parents[1]/"18-Front"/"checks"/"paired.csv").open(encoding="ascii") as f:
        ref={(int(row["N"]),int(row["d"])):row for row in csv.DictReader(f)}
    tasks=[(n,d,l) for n in SIZES for d in (1,D) for l in range(0,(1<<21)//n,256)]
    results={(n,d):(Counter(),[Counter() for _ in range(3)]) for n,d,_ in tasks}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for n,d,q,rows in pool.map(sample,tasks):
            a,c=results[n,d]
            a.update(q)
            for z,y in zip(c,rows):z.update(y)
    curves=[]
    table=[]
    for (n,d),(a,rows) in results.items():
        b,m,times,windows=intervals(n)
        for key in ("cross","pairs"):assert a[key]==int(ref[n,d][key])
        assert rows[-1]["post_z"]==int(ref[n,d]["post_z"])
        curves.append(dict(N=n,d=d,b=b,m=m,**dict(a)))
        for h,z in zip(windows,rows):
            den=2*h*(h-h//20)
            for l in POWERS:
                assert z["R"+str(l)]*30**l>=z["regular_U"]*(30**l-29**l)*den**l
                assert z["M"+str(l)]*30>=z["regular_U"]*(2*h)**l*(h-h//20)
                if d==1:assert z["R"+str(l)]*30**l>=z["both_good_U"]*(30**l-29**l)*den**l
            table.append(dict(N=n,d=d,h=h,oriented=2*a["pairs"],base=den,**dict(z)))
            print(n,d,h,z["U"],z["U_scaled"],*[float("%.6g"%(z["R"+str(l)]/(2*a["pairs"]*den**l))) for l in POWERS])
    check_csv("critical.csv",curves,args.write)
    check_csv("pairs.csv",table,args.write)
    print("All eight XVIII cross and post_z comparisons passed")


if __name__=="__main__":
    main()
