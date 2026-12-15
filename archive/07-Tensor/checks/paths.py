"""可在 Python 3.9+ 运行，无外部依赖。所有筛查均用整数。"""
from itertools import combinations, accumulate
def U(x):
    z=3*x+1
    return z//(z&-z)
for n in range(1,33):
    z=n
    for _ in range(300):
        if z==1:break
        z=U(z)
    assert z==1

def replay(n,d):
    out=[n]
    for _ in range(d):
        out.append(U(out[-1]))
    return out

def audit(d):
    M=3**d
    B=M.bit_length()-1
    assert 100**d < 33**d*2**(B+1)
    # 组合数枚举所有和不超过 B 的正整数组成。s 是累积除 2 指数。
    coeff=[3**(d-1-i) for i in range(d)]
    growth=[(3**j).bit_length()-1 for j in range(1,d+1)]
    inv={E:pow(2,-E,M) for E in range(d,B+1)}
    best={}
    largest={}
    sample=[]
    for s in combinations(range(1,B+1),d):
        E=s[-1]
        C=sum(c<<u for c,u in zip(coeff,(0,)+s[:-1]))
        b=C*inv[E]%M
        # 主排序键为总次数最小，次排序键为修正项最大。
        key=E,-C,s
        if b not in best or key<best[b]:best[b]=key
        if (b,E) not in largest or C>largest[b,E][0]:largest[b,E]=C,s
        if all(x<=y for x,y in zip(s,growth)):
            assert 3*C<=M*d
            sample.append((b,E,C,s))
    A=[t for t in sample if t[2]==largest[t[0],t[1]][0]]
    Q=[t for t in A if (t[1],-t[2],t[3])==best[t[0]]]
    assert len(Q)==len(set(t[0] for t in Q))
    for b,E,C,s in sample:
        y=b if b%2 else b+M
        x=((y<<E)-C)//M
        assert x>0 and x%2 and replay(x,d)[-1]==y
        k,r,t=best[b]
        z=((y<<k)+r)//M
        assert z>0 and z%2 and replay(z,d)[-1]==y
        if (k,-r)!=(E,C) and x>=33:
            assert z<x
    print(d,B,len(sample),len(A),len(Q))
    return sample,A,Q,largest,best
if __name__=="__main__":
    print("d  Emax  growth  tied  shortest")
    for d in range(1,14):audit(d)
