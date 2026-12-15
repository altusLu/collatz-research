"""Check integer counts without any asymptotic hypothesis. Python 3.10+."""
import argparse
import csv
from fractions import Fraction as Q
from functools import lru_cache
from io import StringIO
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def records(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def hit(x):
    # Direct first hit, without recursion or the native cache.
    for t in range(10000):
        if x == 1:
            return t
        x = (3*x+1)//2 if x%2 else x//2
    raise ArithmeticError(x)


def enumerate_pairs(L, k, a, b):
    n = 2**L
    times = [None]+[hit(x) for x in range(1,n+1)]
    @lru_cache(maxsize=4096)
    def window(x,t):
        points=set()
        for j in range(t+1):
            if j>=k:
                points.add(x)
            x = (3*x+1)//2 if x%2 else x//2
        return points
    out = [0]*15
    for x in range(1,n+1):
        h = int(x>n//2)
        out[h] += times[x]<=a
        out[2+h] += times[x]>b
        out[12] += h and times[x]<=5*L
        first = (1-h)*(n//2)+1+(x-1)%(2**k)
        for y in range(first,first+n//2,2**k):
            if times[y]>b:
                out[4+h] += times[x]<=a
                out[6+h] += times[x]<=b
                if h:
                    out[13] += times[x]<=5*L
                    if times[x]<=b and window(x,b).isdisjoint(window(y,b)):
                        out[8] += 1
                        out[9] += times[x]<=a
                        out[14] += times[x]<=5*L
                    if times[x]<=12*L<times[y]:
                        out[10] += 1
                        out[11] += window(x,12*L).isdisjoint(window(y,12*L))
    window.cache_clear()
    return out


def direct_12(L,k):
    # At small scales this event can be empty. Also test an entire larger
    # scale, generating only finite windows, without knowing later clocks.
    t=12*L
    def window(x):
        seen=set()
        for j in range(t+1):
            if j>=k:
                seen.add(x)
            if x==1:
                return True,seen
            x=(3*x+1)//2 if x&1 else x//2
        return False,seen
    raw=miss=0
    half=1<<(L-1)
    for v in range(1,half+1):
        z=v
        for _ in range(t):
            if z==1:
                break
            z=(3*z+1)//2 if z&1 else z//2
        if z==1:
            continue
        _,low=window(v)
        start=half+1+(v-1)%(1<<k)
        for u in range(start,start+half,1<<k):
            fast,high=window(u)
            if fast:
                raw+=1
                miss+=low.isdisjoint(high)
    return raw,miss


def checked(path):
    old = records(ROOT/'08-Coalescence/checks/summary.csv')
    groups = records(ROOT/'10-Prefix/checks/groups.csv')
    rows = records(path)
    assert [int(r['L']) for r in rows] == list(range(10,29))
    result = {}
    pairs = 0
    for row in rows:
        L,k,a,b,R,*data = map(int,row.values())
        assert (k,a,b) == (13*L//25+isqrt(L),77*L//10,8*L)
        n = 2**L
        assert R*2**(k+1)==n
        lo,hi,sl,sh,u,v,p,q,miss8,bm,raw12,miss12,fast5,band5,miss5 = data
        assert min(data)>=0 and max(lo+sl,hi+sh)<=n//2
        assert u<=p<=sh*R and v<=q<=sl*R
        assert p-u<=(n//2-sl-lo)*R and q-v<=(n//2-sh-hi)*R
        assert p-q==(sh-sl)*R
        assert bm<=v and bm<=miss8<=q and miss8-bm<=q-v
        assert miss12<=raw12<=sl*R
        assert fast5<=hi and miss5<=band5<=min(v,fast5*R)
        assert miss5<=bm and bm-miss5<=v-band5
        assert {int(r['slow']) for r in old if int(r['L'])==L}=={sl+sh}
        if L%2==0:
            same = [r for r in groups if (int(r['L']),int(r['k']),int(r['t']))==(L,k,b)]
            assert sum(int(r['hit']) for r in same)==n-sl-sh
        if L<=16:
            assert data==enumerate_pairs(L,k,a,b)
            pairs += n*R
        if L==20:
            assert direct_12(L,k)==(raw12,miss12) and miss12>0
            print('Direct L=20 window (12L), late pairs / disjoint:',raw12,miss12)
        total = n*R//2
        result[L] = {'W':Q(v,total), 'raw':Q(q,total), 'both':Q(u+v,n*R),
                     'f':Q(2*fast5,n), 'delta':Q(2*sl,n), 'H8':Q(miss8,total),
                     'H12':Q(miss12,total), 'met':Q(v-bm,total),
                     'W5':Q(band5,total), 'H5':Q(miss5,total)}
        assert 0<=result[L]['W']<=result[L]['raw']<=result[L]['delta']
    print('19 scales, 10 checks against X,',pairs,'ordered pairs enumerated independently')
    return result


def two_scales(data):
    out = StringIO()
    w = csv.writer(out,lineterminator='\n')
    w.writerow(('L','m','W_L','W5_m','W_sum','H12_L','H5_8_m','H_sum',
                'late8_lower_L','fast5_upper_m','late_times_fast','W_met8_L',
                'W77_sum','raw8_sum','both_orientations_mean_sum','H8_m'))
    for L in range(12,29):
        m = 89*L//100
        x,y = data[L],data[m]
        w.writerow((L,m,x['W'],y['W5'],x['W']+y['W5'],x['H12'],y['H5'],x['H12']+y['H5'],
                    x['delta'],y['f'],x['delta']*y['f'],x['met'],x['W']+y['W'],
                    x['raw']+y['raw'],x['both']+y['both'],y['H8']))
        if L in (12,16,20,24,28):
            print(L,m,*(f'{float(z):.8f}' for z in
                  (x['W'],y['W5'],x['W']+y['W5'],x['H12'],y['H5'],x['H12']+y['H5'],x['met'])))
    return out.getvalue()


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true', help='rebuild two-scales.csv')
    parser.add_argument('--input',type=Path,default=HERE/'band.csv')
    args = parser.parse_args()
    content = two_scales(checked(args.input))
    if args.input.resolve()!=(HERE/'band.csv').resolve():
        assert records(args.input)==records(HERE/'band.csv')
    target = HERE/'two-scales.csv'
    if args.write:
        target.write_bytes(content.encode('ascii'))
    assert target.read_text(encoding='ascii')==content
    print('All 17 pairs of scales checked.')
