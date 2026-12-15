"""Independent stratification by highest changed bit, counted from bit zero of x-1."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from pathlib import Path
import random
from common import prefix,track,meet,config,beta_floor

HERE=Path(__file__).resolve().parent
NTRIALS=16384
SIZES=(128,256,512,1024)
TOP_SIZES=(24,32,48,64,96,128,192,256,512,1024)
SEED=202612130011


def run(job):
    L,j,n=job
    k,B,m,_,cut=config(L)
    assert j==-1 or k<=j<L
    rng=random.Random(SEED+2048*L+j)
    rand=rng.getrandbits
    before=beta_floor(j)-L//10 if j>=0 else cut-L//10
    early=sync=balanced=too_early=crit=miss=saved=0
    miss6=cross6=cross8=0
    clocks=[]
    for _ in range(n):
        if j<0:
            # Uniform ordered pairs conditional on distance >= N/8 (resample BOTH indices).
            while True:
                u,v=rand(L-k),rand(L-k)
                if abs(v-u)*8>=m:
                    break
            low=rand(k)+1
            x,y=u*B+low,v*B+low
        else:
            x=rand(L)+1
            y=1+((x-1)^((1<<j)|(rand(j-k)<<k)))
            assert ((x-1)^(y-1)).bit_length()==j+1
        sx,a=prefix(x,k)
        sy,b=prefix(y,k)
        assert x!=y and (x-y)%B==0 and a==b
        tx,ty=track(sx),track(sy)
        w,r,s=meet(tx,ty)
        tau=k+w
        clocks.append(tau)
        if tau<=4*L:
            early+=1
            if s==w:
                sync+=1
                p,ac=prefix(sx,w)
                q,bc=prefix(sy,w)
                assert p==q
                balanced+=ac==bc
        too_early+=tau<=before
        crit+=tau<=cut
        miss+=tau>8*L
        miss6+=tau>6*L
        earlier=k+min(tx[0],ty[0])
        cross6+=earlier<=6*L<tau
        cross8+=earlier<=8*L<tau
        saved+=r>=L
    clocks.sort()
    return dict(L=L,k=k,stratum=('far' if j<0 else 'bit'),j=j,n=n,
                before=before,met_before=too_early,met4=early,sync4_at_first=sync,
                balanced4=balanced,met_beta=crit,miss8=miss,save_L=saved,
                tau_p10=clocks[(n-1)//10],tau_p50=clocks[(n-1)//2],
                miss6=miss6,cross6=cross6,cross8=cross8)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--write',action='store_true')
    opt=p.parse_args()
    tasks=[(L,j,NTRIALS) for L in SIZES
           for j in (config(L)[0],65*L//100,3*L//4,85*L//100,L-1,-1)]
    for L in sorted({i for big in TOP_SIZES for i in (big,big*89//100)}):
        if L not in SIZES:
            tasks.append((L,L-1,NTRIALS))
    with ProcessPoolExecutor(opt.jobs) as pool:
        rows=list(pool.map(run,tasks))
    f=HERE/'gaps.csv'
    if opt.write:
        with f.open('w',encoding='ascii',newline='') as stream:
            w=csv.DictWriter(stream,fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    with f.open(encoding='ascii',newline='') as stream:
        for a,b in zip(csv.DictReader(stream),rows,strict=True):
            assert a=={k:str(v) for k,v in b.items()}
    print('Gap checks:',len(rows),'rows,',len(rows)*NTRIALS,'pairs')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Use Python without -O')
    main()
