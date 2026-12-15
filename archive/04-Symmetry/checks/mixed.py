"""Test the mixed dyadic/odd-modulus projection with and without the random shift."""
from math import gcd,lcm,isqrt,sqrt,log2
from collections import Counter
from csv import writer
with open('mixed.csv','w',newline='') as f:
    out=writer(f)
    out.writerow(['t','R','dyadic_bits','source_odd','target_odd','u_class',
                  'sample_u','TV_unshifted','TV_shifted','upper_bound'])
    runs=0
    for t in (2,5,8):
        for R,k in [(10,3),(13,5)]:
            for src,dst in [(3,3),(9,3),(3,9),(5,9),(9,15),(1,5)]:
                M=lcm(src,dst)
                for s in {0,1,M-1}:
                    q=(1<<k)*dst
                    us=range(s,1<<R,M)
                    old=Counter()
                    new=Counter()
                    for u in us:
                        y=(3**t)*u+17
                        old[y%q]+=1
                        for h in range(dst):new[(y+h)%q]+=1
                    def tv(count,N):
                        return sum(abs(q*count[x]-N) for x in range(q))/(2*q*N)
                    pre=tv(old,len(us))
                    post=tv(new,len(us)*dst)
                    # A complete block of 2^k successive values of the parameter fills
                    # every combined residue exactly once after all shifts are used.
                    bound=min(1,(1<<k)/len(us))
                    assert post<=bound+1.e-13
                    assert post<=pre+1.e-13
                    if len(us)%(1<<k)==0: assert post==0
                    if dst%3==0:assert pre>=2/3-1.e-13
                    out.writerow([t,R,k,src,dst,s,len(us),pre,post,bound])
                    runs+=1
with open('mixed_geometry.csv','w',newline='') as f:
    out=writer(f)
    out.writerow(['L','m','dyadic_margin_L','dyadic_margin_m','LCM_bits_upper','effective_target_margin'])
    theta=sqrt(log2(3)/2)
    for L in [1000000,5000000,10000000,20000000]:
        m=int(theta*L)
        t0=(L-m)/(2-log2(3))
        lo=int(t0)-10*isqrt(L)-11
        hi=int(t0)+10*isqrt(L)+11
        jl=L-m+(3**lo).bit_length()
        jr=L-m+(3**hi).bit_length()
        ml=jl-52*L//100
        mr=L-jr-52*m//100
        b=(3**isqrt(L)).bit_length()
        out.writerow([L,m,ml,mr,b,mr-b])
        if L>=10000000:assert ml>0 and mr>b
print(runs,'finite residue comparisons. 4 large mixed index windows measured.')
