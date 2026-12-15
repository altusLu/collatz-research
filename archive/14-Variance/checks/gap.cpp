/* Count ordered pairs in the same prefix, including equal starts.
   Count a mismatch only if the two true deadline labels differ. */
#define RESIDUE_BLOCKS_ONLY
#include "residues.cpp"

struct Counts {
    S split=0, large=0, both=0, same=0, missed=0, odds=0;
    S total[361]{}, slow[361]{};
    void add(I n,bool late) {
        ++total[n];
        slow[n]+=late;
        odds+=n;
    }
    void finish_cell(I h,I r) {
        const I d=(h+7)/8;
        S f=0,g=0,m=0;
        for(I v=0;v<=h;++v){
            m+=slow[v];
            if(v>=d){
                g+=slow[v-d];
                f+=total[v-d]-slow[v-d];
            }
            large+=2*total[v]*(f+g);
            both+=2*(slow[v]*f+(total[v]-slow[v])*g);
        }
        split+=2*m*(r-m);
        std::fill_n(total,h+1,0);
        std::fill_n(slow,h+1,0);
    }
};

static void pairs(const Stepper& step,I i) {
    I j=0;
    while((j+1)*(j+1)<=i)++j;
    const I P=1u<<(13*i/25+j),M=1u<<(i-1),R=M/P,b=critical[i-10];
    Counts count[2];
    I t[2]={5*i,12*i};
    for(I c=1;c<=P;++c){
        for(I x=c;x<=M;x+=P){
            Part p{x,0,0};
            step.advance(p,b);
            I e=I(p.z%2);
            p.hit=p.zero=0;
            I done=b;
            for(int a=0;a<2;++a){
                step.advance(p,t[a]-done-1);
                U previous=p.z;
                step.one(p);
                done=t[a];
                const S twice=S(p.hit)-p.zero+t[a]-b+e-S(p.z%2);
                if(twice<0 || (twice%2) || twice>2*S(t[a]-b))
                    throw std::logic_error("input parity");
                count[a].add(I(twice/2),step.sign>0 ? previous>2 : p.z!=1);
            }
        }
        for(int a=0;a<2;++a) count[a].finish_cell(t[a]-b,R);
    }
    for(int a=0;a<2;++a) {
        auto& v=count[a];
        v.same=v.large-v.both;
        v.missed=v.split-v.both;
        if(v.same<0 || v.missed<0 || v.large>S(M)*R) throw std::logic_error("pair split");
        std::cout<<step.sign<<','<<i<<','<<t[a]<<','<<b<<','<<t[a]-b<<','
                 <<(t[a]-b+7)/8<<','<<S(M)*R<<','<<v.odds<<','<<v.split<<','
                 <<v.large<<','<<v.both<<','<<v.same<<','<<v.missed<<'\n';
    }
}
int main() {
    std::cout<<"sign,i,T,start,h,cut,den,odd_inputs,split,large_gap,both,same_large,split_small\n";
    for(int sign:{1,-1}){
        Stepper step(sign);
        for(I i=10;i<=28;++i)pairs(step,i);
    }
}
