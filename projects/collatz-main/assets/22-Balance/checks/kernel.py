"""Rational checks of the kernel, the sign of the affine correction and the time index."""
from fractions import Fraction as F
from common import first, step, save


def kernel(y,d=1):
    odd = F(3,2*y-d) if (2*y-d)%3==0 and 2*y-d>=3 else 0
    return odd-F(1,2*y)


def b(r,x):
    return min(F(1),r/F(x))


def tent(r,x):
    if 2*x <= r or 2*x >= 3*r:
        return F()
    return F(1,2)-F(r,4*x) if x<=r else F(3*r,4*x)-F(1,2)


def verify(r,d,points):
    lhs = sum(kernel(y,d)*b(r,F(2*y,3)) for y in points)
    end = max(points)
    diag = source = correction = F()
    for x in range(1,2*end+1):
        fx,ft = int(x in points),int(step(x,d) in points)
        diag += F(1,x)*b(r,x)*(ft-fx)
        source += F(1,x)*tent(r,x)*fx
        if x%2 and ft:
            correction += (b(r,x)-b(r,F(3*x+d,3)))/x
        assert tent(r,x) == b(r,x)-(b(r,2*x)+b(r,F(2*x,3)))/2
    assert correction*d >= 0
    assert lhs == diag + source - correction
    return diag,correction


def run():
    rows = []
    confirmed = {1,2}
    for t in range(1,17):
        nxt = {2*x for x in confirmed}|{(2*x-1)//3 for x in confirmed if x%3==2}
        assert confirmed <= nxt
        new = nxt-confirmed
        assert sum(kernel(y) for y in confirmed) == sum(F(1,x) for x in new)
        if t<=12:
            assert confirmed == {x for x in range(1,2**t+1) if first(x,t)<=t}
        for r in (5,16,64):
            shell = sum((tent(r,x)/x for x in range(1,2*r) if x not in confirmed),F())
            next_hit = sum((b(r,x)/x for x in new),F())
            if t<=10:
                diag,correction = verify(r,1,confirmed)
                assert diag==next_hit
            # The finite part of E_R(u_t) and a certified bound on its infinite remainder.
            cut = 4*r
            loss = sum(((b(r,x)-b(r,F(3*x+1,3)))/x for x in range(1,cut,2)
                        if step(x) not in confirmed),F())
            err = F(r,6*cut**2)
            rows.append(dict(t=t,R=r,certified=len(confirmed),next_layer=len(new),
                             original_Y=3*r//2,
                             raw=str(sum(kernel(x) for x in range(1,3*r//2+1) if x not in confirmed)),
                             shell=str(shell),next_hit=str(next_hit),correction_lower=str(loss),
                             tail_cap=str(err),mean_lower=str(shell-next_hit-loss-err),
                             mean_upper=str(shell-next_hit-loss)))
        confirmed = nxt
    for d in (-1,1,5,7237):
        for r in (5,16,64):
            # For 7237 include target 3620, the first admissible odd predecessor.
            a = {y for y in range(1,127) if y%7 in (0,1,2,4)}
            if d==7237:
                a.update((3617,3620,3623,3650,3800))
            verify(r,d,a)
    assert kernel(2)==F(3,4) and kernel(2,7237)==-F(1,4)
    assert kernel(1,5)==-F(1,2) and kernel(1,-1)==F(1,2)
    print("4 shifts, 3 scales, first-hit checks through 17 steps")
    save("kernel.csv",rows)


if __name__=="__main__":
    run()
