"""Finite certificates for the negative sign. Python 3, no packages, no floats used in comparisons."""
from fractions import Fraction as F
from csv import writer
gate=F(3,50)
B=1<<10
def step(x):
    return (3*x-1)//2 if x&1 else x//2
def factor(x):
    return F(3*x,3*x-1) if (x&1 and x!=1) else F(1)
# For each compulsory low target one particular short segment suffices.
# The elementary estimate 2*(z-1)/(z+1) <= log z suffices for all four.
for z,k in [(3,1),(5,1),(17,11),(85,15)]:
    x=z;c=F(1);seen=set()
    for i in range(k):
        assert x not in seen
        seen.add(x);c*=factor(x);x=step(x)
    assert 2*(c-1)/(c+1)>gate
    print('witness',z,'length',k,'product',c,'next',x)
x=85
while x!=1:
    assert x not in (3,5,17)
    x=step(x)
with open('windows.csv','w',newline='') as f:
    csv=writer(f)
    csv.writerow(('window','low_start','first_target_or_one','steps_to_it','worst_prefix_length','bound_num','bound_den'))
    for k in [14,15]:
        mandatory={3,5,17} if k==14 else {3,5,17,85}
        # no low state in the window
        ans=(F(k,3*B-1),0,0)
        kept=0
        for n in range(1,B):
            seen=set();x=n;c=F(1)
            while x!=1 and x not in mandatory:
                assert x not in seen
                seen.add(x);x=step(x)
            if x in mandatory:
                csv.writerow((k,n,x,len(seen),'','',''))
                continue
            kept+=1
            # first j departures starting at n give log c <= c-1;
            # at most k-j earlier departures at x>=B give <=(k-j)/(3B-1).
            x=n;worst=(F(0),0)
            for j in range(1,k+1):
                c*=factor(x)
                worst=max(worst,(c-1+F(k-j,3*B-1),j))
                x=step(x)
            assert worst[0]<gate
            ans=max(ans,(worst[0],n,worst[1]))
            v=worst[0]
            csv.writerow((k,n,1,len(seen),worst[1],v.numerator,v.denominator))
        v,n,j=ans
        assert n==127 and j==14 and v<gate
        print('K',k,'low starts without target',kept,'max bound',v,float(v),'at',n,'length',j)
# Standalone positive-sign certificate for short windows. Requires only n<128.
avoid={}
for n in range(1,128):
    x=n;seen=set();c=F(1)
    while x not in (1,5):
        assert x not in seen
        seen.add(x)
        if x&1:c*=F(3*x+1,3*x)
        x=(3*x+1)//2 if x&1 else x//2
    if x==1:avoid[n]=c
assert len(avoid)==13 and max(avoid.values())==F(64,63)
assert F(15,3*128)+max(avoid.values())-1<gate<F(1,16)
print('positive, K<=15, avoiding 5 below 128',list(avoid),'max product',max(avoid.values()))
