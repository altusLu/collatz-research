"""All classes on [1,2**N], including self-pairs, d=1. No extrapolation."""
import argparse
from bisect import bisect_left
from math import isqrt
from locks import check_csv, psi, score, step
from paired import cutoff


def path(x,b):
    y=x
    states=[x]
    while y>2:
        y=step(y,1)
        states.append(y)
        if len(states)>1000:raise AssertionError(x)
    first=len(states)-1
    if first:assert states[-2]==4
    initial=states[min(b,first)]
    if first<b and (b-first)%2:initial=3-initial
    S=[0]
    A=[0]
    for y in states[b:-1]:
        f=score(y,1)
        S.append(S[-1]+f)
        A.append(A[-1]+abs(f))
    return initial,first,S,A


def test(n,h,paths):
    k=13*(n+1)//25+isqrt(n+1)
    b=cutoff(n)
    P=1<<k
    R=1<<(n-k)
    t=(9*h+15)//16
    u=h//20
    den=2*h*(h-u)
    q=r=bad=cuts=miss=ex=0
    b1=b2=0
    for c in range(P):
        group=paths[c::P]
        pts=[]
        for y,tau,S,A in group:
            value=lambda a,j:a[min(j,len(a)-1)]
            f=value(S,h)
            la=2*h-value(A,t+2*h)+value(A,t)
            ea=h-u-value(A,h)+value(A,u)
            safe=(2*(4*(y%2)+5*(y-1).bit_length())<=h and
                  27*((h+2)//3)+100*(2*(y-1).bit_length()+(2*h).bit_length()+1)<10*h)
            pts.append((f,la,ea,tau,safe))
        levels=sorted(x[0] for x in pts)
        r+=sum(a**8 for _,a,*_ in pts)*sum((h-u)**8-e**8 for _,_,e,_,_ in pts)
        b1+=sum(levels)*sum(psi(y,1,1) for y,*_ in group)
        b2+=sum(levels)*sum(psi(y,1,2) for y,*_ in group)
        l=sum(tau<=b+h//3 for _,tau,*_ in group)
        z=sum(tau<=b+2*h//3 for _,tau,*_ in group)
        cuts+=l*(R-l)+(z-l)*(R-z)
        event=direct=0
        for g,la,_,v,safe in pts:
            if 8*g>=h:continue
            event+=R-bisect_left(levels,g+(h+9)//10)
            bad+=R*int(60*g< -h or la!=2*h)
            ex+=R*int(not safe)
            for f,_,_,w,_ in pts:
                if 10*(f-g)<h:continue
                direct+=1
                split=v<=b+h//3<w or v<=b+2*h//3<w
                if not split:miss+=1
                assert split or not safe
        assert event==direct
        q+=event
    assert (q-bad)*(30**8-29**8)*den**8<=r*30**8
    assert q<=cuts+ex and miss<=ex
    return dict(N=n,k=k,b=b,h=h,oriented=P*R*R,U=q,E=bad,cut_union=cuts,
                cut_miss=miss,cut_uncovered_low=ex,signed1=b1,signed2=b2,base=den,R8=r)


def grid(n,paths,H=1,J=7):
    k=13*(n+1)//25+isqrt(n+1)
    b=cutoff(n)
    P=1<<k
    R=1<<(n-k)
    windows=[H*4**j for j in range(J)]
    total=dist=absolute=hist=fail=over=under=0
    plus=minus=bad_up=bad_lo=0
    for c in range(P):
        group=[]
        for y,T,S,_ in paths[c::P]:
            lag=max(0,T-b)
            height=(4*(y%2)+5*(y-1).bit_length()) if y>2 else 0
            q=sum(h<lag for h in windows)
            bad=sum(h<8*height for h in windows)
            fail+=R*bad
            values=[S[min(h,len(S)-1)] for h in windows]
            up=[32*f < -h or (8*f<h and lag>h) for h,f in zip(windows,values)]
            lo=[lag>h and 100*f<17*h for h,f in zip(windows,values)]
            assert all(not (a or d) or 8*height>h for h,a,d in zip(windows,up,lo))
            bad_up+=R*sum(up)
            bad_lo+=R*sum(lo)
            group.append((lag,q,values,up,lo))
        for h in windows:
            z=sum(w<=h for w,*_ in group)
            hist+=z*(R-z)
        for w,q,values,_,lo in group:
            for v,p,other,up,_ in group:
                count=0
                for h,f,g,ex_up,ex_lo in zip(windows,values,other,up,lo):
                    hit=8*g<h and 10*(f-g)>=h
                    if not ex_up and hit:
                        assert v<=h and 4*w>h
                        plus+=1
                    if not ex_lo and 4*v<=h<w:
                        assert hit
                        minus+=1
                    count+=hit
                a=max(0,q-p)
                assert -1-sum(lo)<=count-a<=1+sum(up)
                total+=count
                dist+=a
                absolute+=abs(q-p)
                over+=count>a+1
                under+=count<a-1
    assert absolute==2*hist==2*dist and max(bad_up,bad_lo)<=fail
    assert -P*R*R-bad_lo<=total-dist<=P*R*R+bad_up
    return dict(N=n,k=k,b=b,H=H,J=J,oriented=P*R*R,U_sum=total,
                positive_sum=dist,abs_sum=absolute,hist_sum=hist,bad_sum=fail,
                bad_upper=bad_up,bad_lower=bad_lo,checked_upper=plus,checked_lower=minus,
                over_one=over,under_one=under)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    rows=[]
    grids=[]
    for n in range(7,17):
        paths=[path(x,cutoff(n)) for x in range(1,(1<<n)+1)]
        grids.append(grid(n,paths))
        for h in (1,5*(n+1)-cutoff(n),n*40):
            rows.append(test(n,h,paths))
    assert (rows[0]["signed1"],rows[0]["signed2"])==(5,6)
    check_csv("finite.csv",rows,args.write)
    check_csv("grid.csv",grids,args.write)
    print("grid",grids[-1])
    print("exact rows",len(rows),"oriented pairs per window family",sum(r["oriented"] for r in rows[::3]))
    print(rows[0])
