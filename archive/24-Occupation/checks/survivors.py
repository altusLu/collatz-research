"""First failed coefficient test. Independently count the prefixes and verify witnesses."""
import argparse
import csv
import re
import subprocess
from collections import Counter
from pathlib import Path
from uuid import uuid4

from occupation import step


HERE=Path(__file__).resolve().parent
LIMIT=2800
SLOPE=2688652168
P=48
LOW=28
RANGES=((24,14),(48,28))
FIELDS="depth,lowbits,odd,prefixes,suffixes,failed_at,count,minimum,unit_count,unit_minimum"


def thresholds():
    src=(HERE/"survivors.cpp").read_text(encoding="ascii")
    assert int(re.search("slope=([0-9]+)ULL",src)[1])==SLOPE
    assert int(re.search("limit=([0-9]+)",src)[1])==LIMIT
    assert 3**12<1<<20 and 3**20<1<<32
    assert ((1<<56)>>12)*3**12+3**12<1<<64
    assert ((1<<120)>>12)*3**12+3**12<1<<128
    assert (3**28*(1<<20)>>20)*3**20+3**20<1<<128
    result=[0]
    a=0
    three=1
    for i in range(1,LIMIT+1):
        # ceil(127*i/(128 log_2 3)) computed only with powers and bit lengths.
        if three.bit_length()<=127*i:
            a+=1
            three*=3**128
        assert three.bit_length()>127*i
        assert a==(i*SLOPE>>32)+1
        result.append(a)
    return result


def dp(lo,a,hi,cuts):
    row=Counter({a:1})
    for t in range(lo+1,hi+1):
        row=Counter({k:row[k]+row[k-1] for k in range(cuts[t],t+1)})
    return row


def walk_to_failure(x,b,p,cuts):
    a=0
    head=None
    for j in range(1,len(cuts)):
        a+=x&1
        if a<cuts[j]:
            assert j>p
            return head,j
        if j==b:
            head=a
        x=step(x,1)
    raise AssertionError("survived beyond the cutoff")


def direct(p,b,cuts):
    # Grow all words in forward order using the inverse formula for the low
    # residue. Neither rotations nor the fast 12-step table are used.
    bins={}
    def extend(j,a,c):
        if j==p:
            x=c or 1<<j
            h,t=walk_to_failure(x,b,p,cuts)
            row=bins.setdefault((h,t),[0,0,0,0])
            row[0]+=1
            if not row[1] or x<row[1]:
                row[1]=x
            if x%3:
                row[2]+=1
                if not row[3] or x<row[3]:
                    row[3]=x
            return
        if a>=cuts[j+1]:
            extend(j+1,a,c)
        if a+1>=cuts[j+1]:
            extend(j+1,a+1,(c-(1<<j)*inverses[a+1])%mod)
    mod=1<<p
    inverses=[pow(3**i,-1,mod) for i in range(p+1)]
    extend(0,0,0)
    return bins


def inspect(path,p,b,cuts,partial=False):
    with path.open(encoding="ascii",newline="") as f:
        rd=csv.reader(f)
        assert next(rd)==FIELDS.split(",")
        rows=[tuple(map(int,r)) for r in rd]
    assert rows==sorted(rows) and rows
    bins={}
    pref=dp(0,0,b,cuts)
    suff={a:sum(dp(b,a,p,cuts).values()) for a in pref}
    total=Counter()
    for d,lo,a,m,n,j,num,small,units,first in rows:
        assert (d,lo)==(p,b) and m==pref[a]>0 and n==suff[a]>0
        assert p<j<=LIMIT and 0<=units<=num and num>0
        assert 1<=small<=1<<p and walk_to_failure(small,b,p,cuts)==(a,j)
        assert (a,j) not in bins
        bins[a,j]=[num,small,units,first]
        assert bool(units)==bool(first)
        if units:
            assert small<=first<=1<<p and first%3!=0
            assert walk_to_failure(first,b,p,cuts)==(a,j)
        if small%3:
            assert first==small
        total[a]+=num
    assert all(total[a]==pref[a]*suff[a] for a in total)
    if not partial:
        assert set(total)==set(pref)
        assert sum(total.values())==sum(dp(0,0,p,cuts).values())
    if p==24:
        assert bins==direct(p,b,cuts)
    if p==P:
        with (HERE/"clock_count.csv").open(encoding="ascii",newline="") as f:
            clock=list(csv.reader(f))[1:]
        assert all(pref[a]==m and suff[a]==n and m*n==small+skip+time
                   for a,m,n,small,skip,time in (map(int,r) for r in clock))
        assert sum(pref[a]*suff[a] for a in pref)==1088406634530
    for u in (0,2):
        latest=max(j for (a,j),row in bins.items() if row[u])
        x=min(row[u+1] for (a,j),row in bins.items() if row[u] and j==latest)
        print("partial" if partial else "complete",p,"unit" if u else "all",
              "passed at p",sum(row[u] for row in bins.values()),
              "latest first failure",latest,"smallest witness",x)
    return bins


def frontier(bins,p):
    smallest=0
    points=[]
    for j in sorted({j for _,j in bins},reverse=True):
        xs=[row[3] for (a,t),row in bins.items() if t==j and row[3]]
        if xs and (not smallest or min(xs)<smallest):
            smallest=min(xs)
            points.append((j-1,smallest))
    return points[::-1]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--threads",type=int,default=6)
    args=parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    cuts=thresholds()
    for p,b in RANGES:
        summary=HERE/("survivors"+str(p)+".csv")
        bins=inspect(summary,p,b,cuts)
        if p==P:
            assert len(frontier(bins,p))==30
            assert frontier(bins,p)[-3:]==[(752,63671144915935),(768,70665924117439),(889,157195639188095)]
            tail={t:(sum(s[0] for (k,j),s in bins.items() if j>48+t),
                     sum(s[2] for (k,j),s in bins.items() if j>48+t))
                  for t in (0,2,12,24,48,96,192,256,384,512,640,720,800,842,844)}
            assert list(tail.values())==[(1088406634530,725604386582),(1008977407754,672651724023),
                (624070616782,416047173535),(319939734360,213293108371),(105881641206,70587720521),
                (13624948095,9083295413),(326026574,217345139),(29737085,19828032),
                (306410,204562),(3562,2361),(55,37),(4,3),(3,2),(1,0),(0,0)]
            from occupation import walk
            x=104797092792063
            a,b=walk(x,1,1115),walk(2*x+1,1,1116)
            assert a[1]==157195639188095 and a[-1]==1 and 1 not in a[:-1]
            assert b[-1]==1 and 1 not in b[:-1] and a[10:]==b[11:]
            assert a[9]!=b[10] and a[10]==2014376149830269
            print("Unit minimum changes",len(frontier(bins,p)))
        if args.replay:
            assert 1<=args.threads<=16
            temp=HERE.parents[1]/"tmp"
            temp.mkdir(exist_ok=True)
            out=temp/("survivors-"+uuid4().hex+".csv")
            try:
                subprocess.run([str(args.replay.resolve()),str(p),str(b),
                                str(args.threads),str(out)],check=True)
                assert out.read_bytes().splitlines()==summary.read_bytes().splitlines()
            finally:
                out.unlink(missing_ok=True)


if __name__=="__main__":
    main()
