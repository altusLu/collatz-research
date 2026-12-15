"""Exact integer super-solution of the inverse tree estimate on units modulo 3^6."""
import csv,sys
s_num,s_den=592,625
# 3^s < A and 2^-s < B.
assert 3**s_num*1000**s_den<2831**s_den
assert 100000**s_den<2**s_num*51864**s_den
assert 184**95 < 2**53*125**95   # 19*log2(184/125)<10.6
P=3**6
Q=1<<56
def up(x,y):
    return (x+y-1)//y
v=[up(2831*Q,1000)]
for j in range(1,57):
    v.append(up(51864*v[-1],100000))
tail=up(v[-1]*51864,48136)
def rows():
    for z in range(3*P):
        if z%3==0:continue
        y=z
        row=[]
        for j in range(1,57):
            y=2*y%(3*P)
            if y%3==1 and (y-1)//3%3:
                row.append(((y-1)//3,v[j]))
        yield z,row
T=list(rows())
def update(W):
    out=[0]*P
    c=max(W)*tail
    for z,row in T:
        out[z%P]=max(out[z%P],c+sum(W[y]*w for y,w in row))
    return out
def check(W):
    assert len(W)==P and all((v>0 if i%3 else v==0) for i,v in enumerate(W))
    u=update(W);bad=0
    # max over all three lifts of each unit is included.
    for i in range(P):
        if i%3:
            assert 125*u[i]<184*Q*W[i]
            bad=max(bad,up(10**10*u[i],Q*W[i]))
    print('unit rows',len(T),'min weight',min(x for x in W if x),'max weight',max(W))
    print('largest row ratio rounded UP in 1e-10 units',bad,'bound',14720000000)
if '--make' in sys.argv:
    a=[int(i%3!=0) for i in range(P)]
    for r in range(80):
        u=update(a);d=max(u)
        a=[up(x*10**12,d) for x in u]
    check(a)
    with open('weights.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['residue','weight']);w.writerows(enumerate(a))
with open('weights.csv') as f:
    rows_in=list(csv.DictReader(f))
    assert [int(z['residue']) for z in rows_in]==list(range(P))
    check([int(z['weight']) for z in rows_in])
