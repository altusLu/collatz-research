from pathlib import Path
import csv
def T(n):return n//2 if n%2==0 else (3*n+1)//2
# For each n, complement residues also have exact formulas
def res(n,k):
 x=n;c=0;e=0
 for i in range(k):
  if x%2==0:c=c*3+(1<<i);e+=1
  x=T(x)
 return (-c*pow(3**e,-1,1<<k))%(1<<k)
tests=0
for t in range(1,17):
 M=1<<t; mini=1<<50
 for a in range(1,M+1):
  b=res(a,t)
  for x in [a,a+M]:
   for y in [b,b-M,b+M]:
    if (x,y) in [(1,2),(2,1)]:continue
    if t<=16:
     z=x;w=y
     for _ in range(t):
      assert (z-w)&1
      z=T(z);w=T(w)
    tests+=1
    U=x*max(1,abs(y));mini=min(mini,U)
    assert U*2*8*(t+1)*3**t>=4**t
 print("pair",t,"min",mini,round(mini/(4/3)**t,3))
print("total",tests)
def height(n,d,k):
 x=n; C=0;e=0;t=0
 while x>2 and t<k:
  if x%2==0: C=3*C+(1<<t);e+=1
  x=T(x);t+=1
 md=1<<k
 assert x in (1,2)
 z=(3-x)*(1<<t)-C
 if e>d: z=z*pow(3**(e-d),-1,md)
 else:z*=3**(d-e)
 z%=md
 return min(z,md-z),e
num=0
for L in range(1,11):
 B=128*L*L;k=8*B
 for n in range(1,2**L+1):
  z,e=height(n,8*L,k)
  assert (z>1<<B)==(e>8*L)
  num+=1
print("clock tests",num)

# Cross-check H on both sides of the cutoff. For these samples an already
# observed terminal hit lets us evaluate the exact residue efficiently.
with open('height.csv','w',newline='') as out:
 write=csv.writer(out)
 write.writerow(['L','n','D','cutoff','k','bits_of_H','log2_threshold','over'])
 for L in range(26,31):
  for n in (63728127,95592191,127456254,127456255,2**L,2**L-1):
   if n>2**L:continue
   k=1024*L*L; B=k//8
   h,e=height(n,8*L,k)
   assert (h>1<<B)==(e>8*L)
   write.writerow([L,n,e,8*L,k,h.bit_length(),B,int(e>8*L)])
if Path('slow.csv').exists():
 with open('slow.csv') as f:
  for row in csv.DictReader(f):
   L,n,e,d=map(int,row.values())
   h,e1=height(n,d,1024*L*L)
   assert e1==e and h>(1<<(128*L*L))
print('Height tests passed.')
