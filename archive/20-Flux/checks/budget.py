"""Two independent calculations of the stopped clock sum, all weights rational."""
from atoms import atom, step, check_csv
from fractions import Fraction
from math import log
import argparse


def odd_count(j,E,z):
    if j < 0 or E < 0 or E < j:
        return 0
    if j == 0:
        return int(E == 0)
    def all_words(t):
        if j > t:
            return 0
        return atom(t,j,0,(z << t) % (3**j))
    return all_words(E)-all_words(E-1)


def backward(j,E,z):
    if not j:
        if not E:
            yield z
        return
    if z%3==0:
        return
    for g in range(1,E-j+2):
        y = (z << g)-1
        if y%3 == 0:
            yield from backward(j-1,E-g,y//3)


def certificate(z,w):
    for _ in range(w):
        if z == 1:
            break
        z = step(z)
    return z==1


def trial(K):
    w = next(i for i in range(1,K+1) if i**5 >= K**3)
    Y = K**3
    targets = [z for z in range(1,Y+1,2) if certificate(z,w)]
    first=loss=Fraction()
    visits=duplicates=initial=0
    selected = {}
    for j in range(K+1):
        for E in range(max(j,2*j-w),2*j+w+1):
            for z in targets:
                raw = odd_count(j,E,z)
                whole = raw
                if z == 1:
                    back = odd_count(j-1,E-2,1)
                    raw -= back
                    duplicates += back
                assert raw>=0
                # Reverse positive integer edges. Test the first visit independently.
                found = seen = 0
                for x in backward(j,E,z):
                    seen += 1
                    y=x
                    L=0
                    gate=True
                    for _ in range(j):
                        if y==1:
                            gate=False
                        q=3*y+1
                        g=(q & -q).bit_length()-1
                        L+=g
                        y=q>>g
                    assert y==z and L==E
                    if not gate:
                        assert z==1
                        continue
                    found += 1
                    if j==0:
                        initial+=1
                    # Store the exact three numbers needed to recover the occupation.
                    selected.setdefault(x,[]).append((j,E,z))
                assert seen == whole and found == raw
                visits += raw
                if z==1:
                    first += Fraction(3**j*raw,1<<E)
                else:
                    loss += Fraction(3**j*raw,(1<<E)*z*(3*z+1))
    direct = Fraction()
    for x,marks in selected.items():
        parts=Fraction()
        survival=Fraction(1)
        y=x
        hits=set(marks)
        L=0
        for j in range(max(a for a,b,c in marks)+1):
            if (j,L,y) in hits:
                parts += survival if y==1 else survival/(3*y+1)
                hits.remove((j,L,y))
            if y==1:
                break
            survival *= Fraction(3*y,3*y+1)
            q=3*y+1
            g=(q & -q).bit_length()-1
            y=q>>g
            L+=g
        assert not hits and 0 < parts <= 1
        direct += parts/x
    assert direct==first+loss
    return dict(K=K,w=w,Y=Y,targets=len(targets),initial=initial,visits=visits,
                removed=duplicates,distinct=len(selected),first=str(first),loss=str(loss),
                total=str(direct),ratio=f"{float(direct)/(K*log(4/3)/2):.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    p=argparse.ArgumentParser()
    p.add_argument("--write",action="store_true")
    args=p.parse_args()
    rows = []
    for K in range(2,11):
        rows.append(trial(K))
        print(rows[-1],flush=True)
    check_csv("budget.csv",rows,args.write)
