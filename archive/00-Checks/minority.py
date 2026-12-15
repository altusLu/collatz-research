"""按余数分组的少数项计数与熵。默认枚举到 2^16，传入 --full 会计算至 2^24。
只使用 Python 标准库。按起点正序计算并重用已求出的时钟。"""
from math import log2, fsum, isqrt
from array import array
import sys

def H(counts,alpha=1):
    total=sum(counts)
    if alpha==1:
        return fsum(w*log2(total/w) for w in counts if w)/total
    return log2(fsum((w/total)**alpha for w in counts if w))/(1-alpha)

def geom(counts,t):
    return (18+t)*log2(fsum(w**(18/(18+t)) for w in counts if w))

for a in ([1,2,5],[15,1],[600,180,7,13],[32],[1]*15):
    for t in (1,2,4):
        assert abs((geom(a,t)-18*log2(sum(a)))-t*H(a,18/(18+t)))<1e-10
    assert abs((geom(a,1e-5)-geom(a,0))/1e-5-H(a))<1e-5

# 复算实际时钟，并分别使用一位和 floor(sqrt(L)) 位附加信息。
def checks(cap):
    clocks=array('H',[0])*((1<<cap)+1)
    cur=1
    for L in [14,16,20,24]:
        if L>cap:break
        N=1<<L
        for i in range(cur+1,N+1):
            x=i; t=0
            while x>=i:
                x=(3*x+1)//2 if x%2 else x//2
                t+=1
                if t>10000: raise ValueError(i)
            clocks[i]=t+clocks[x]
        cur=N
        for s in (1,isqrt(L)):
            M=(1<<(52*L//100+s))*3**s
            M=min(N,M)
            # 从 1 开始编号，最后一个余数类代表 0。
            r=[0]*(N//M+2)
            rf=[0]*len(r)
            timeout=0
            minority=0
            for j in range(1,M+1):
                slow=0
                for n in range(j,N+1,M):
                    if clocks[n]>8*L:slow+=1
                k=(N-j)//M+1
                timeout+=slow
                minority+=min(slow,k-slow)
                r[k]+=1
                rf[slow]+=1; rf[k-slow]+=1
            assert sum(i*w for i,w in enumerate(r))==N
            assert sum(i*w for i,w in enumerate(rf))==N
            def entropy(counts):
                return fsum(i*w*log2(N/i) for i,w in enumerate(counts) if i and w)/N
            def cost(counts):
                return 19*log2(fsum(w*i**(18/19) for i,w in enumerate(counts) if i and w))
            diff=cost(rf)-cost(r)
            J=entropy(rf)-entropy(r)
            err=minority/N
            assert err<=timeout/N
            assert 2*err-1e-10 <= J <= H([minority,N-minority])+1e-10
            print(L,s,timeout,minority,'%.9f'%err,'%.9f'%diff,'%.9f'%J)
            if L==24:
                assert timeout==413372
                assert abs(J-(0.15160839269109 if s==1 else 0.066642830850794))<1e-9
        if L==24: assert max(clocks)==441

if __name__=="__main__":
    print('L extra timeout_count minority_count minority_fraction exact_price_diff Shannon_conditional_bits')
    checks(24 if '--full' in sys.argv else 16)
