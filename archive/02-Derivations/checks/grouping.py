"""Re-evaluate the variance decomposition from the sparse list of timeouts."""
import csv
from collections import Counter
from fractions import Fraction

with open('slow.csv') as fp:
    slow_rows = list(csv.DictReader(fp))
with open('variance.csv') as fp:
    variance = list(csv.DictReader(fp))

with open('decomposition.csv', 'w',newline='') as out:
    writer = csv.writer(out)
    writer.writerow(['L','J','delta','V_L','V_J','retained','removed','remaining','identity_error'])
    for row in variance:
        L = int(row['L'])
        J = L // 2
        N, q, R = 2**L, 2**J, 2**(L-J)
        over = [int(r['n']) for r in slow_rows if int(r['L'])==L]
        assert len(over)==int(row['over_d'])
        p = Fraction(len(over),N)
        V = p*(1-p)
        # The representative of a multiple of q is q (not 0).
        counts = Counter(1+(n-1)%q for n in over)
        class_sizes, group_counts = Counter(),Counter()
        for a in range(1,q+1):
            s,x=0,a
            for _ in range(J):
                s+=x%2
                x=(3*x+1)//2 if x%2 else x//2
            K = min(J, (3**s-1).bit_length())
            group=(s,(a-1)>>(J-K))
            class_sizes[group]+=1
            group_counts[group]+=counts[a]
        VJ=Fraction(sum(cnt*cnt for cnt in counts.values()),q*R*R)-p*p
        retained = sum(Fraction(cnt*cnt,q*R*R*class_sizes[key]) for key,cnt in group_counts.items())-p*p
        removed=VJ-retained
        tail=sum(Fraction(cnt*(R-cnt),q*R*R) for cnt in counts.values())
        error = V-(retained+removed+tail)
        assert not error and 0<=retained<=VJ<=V
        assert abs(float(VJ)-float(row['V_J']))<1e-17
        writer.writerow([L,J,*[float(v) for v in (p,V,VJ,retained,removed,tail,error)]])
