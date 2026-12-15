"""交叉检查两套筛查和仿射编码切分。请在本目录运行。"""
from itertools import product
from paths import replay
def nums(file):
    with open(file) as g:return [list(map(int,r.split())) for r in list(g)[1:]]
a,b=nums("paths.log"),nums("audit.log")
assert len(a)==len(b)==13
for x,y in zip(a,b):
    assert x==y[:4]+[y[5]] and y[3]==y[4] and y[5]==y[6]
print('The two enumerations agree for every depth from 1 through 13.')
assert replay(79,4)==[79,119,179,269,101]
assert replay(39,4)==[39,59,89,67,101]
assert replay(445439,12)[-1]==replay(445437,12)[-1]==903035
def check(w):
    d=len(w)
    E=sum(w);M=2**E*3**d
    a=1
    for i,c in enumerate(w[::-1]):
        a=(2**c*a-1)*pow(3,-1,2**(E+1))%2**(E+1)
    assert a%2
    arc=replay(a,d)
    assert all(3*x+1==y*2**e for x,y,e in zip(arc,arc[1:],w))
    states=set()
    for u in range(M):
        chain=replay(a+2**(E+1)*u,d)
        assert all(x==arc[i]+2**(E+1-sum(w[:i]))*3**i*u for i,x in enumerate(chain))
        states.add(tuple(x%(2*M) for x in chain))
    assert len(states)==M
    for j in range(d):
        left=len({s[:j+1] for s in states})
        right=len({s[j+1:] for s in states})
        assert left*right==M*(2**sum(w[:j]))*(3**(d-j-1))
for d in (1,2,3):
    for w in product([1,2,3],repeat=d):check(w)
print('Verified the projection count at every chronological cut of 39 individual words.')
