/* Count signed residues in the last window, independently of the clock table.
   11-step blocks need 12 low bits for the last mod 4 observation. */
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using U=std::uint64_t;
using I=std::uint32_t;
using S=std::int64_t;
constexpr I L=30, A=11, Q=1u<<(A+1), H=128;
constexpr I critical[]={48,53,57,62,67,72,77,81,86,91,96,101,106,110,115,120,125,130,134,139,144};
struct Part {
    U z;
    I hit,zero;
};
struct Stepper {
    int sign;
    I good;
    std::array<Part,Q> blocks{};
    std::array<U,Q> factor{};
    std::vector<std::array<Part,H>> tails;
    explicit Stepper(int s):sign(s),good(s>0?3u:1u),tails(L*L+1) {
        for(I r=0;r<Q;++r) {
            Part p{r,0,0};
            U a=1;
            for(I j=0;j<A;++j) {
                if(p.z&1) a*=3;
                one(p);
            }
            blocks[r]=p;
            factor[r]=a;
        }
        for(I x=1;x<H;++x){
            Part p{x,0,0};
            tails[0][x]=p;
            for(I j=1;j<=L*L;++j) {
                one(p);
                tails[j][x]=p;
            }
        }
    }
    void one(Part& p) const {
        const U z=p.z;
        p.hit+=((z&3)==good);
        p.zero+=((z&3)==0);
        if(!(z&1)){p.z=z/2; return;}
        if(z>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("orbit");
        p.z=(sign>0?3*z+1:3*z-1)/2;
    }
    void advance(Part& p,I d) const {
        while(d){
            if(p.z<H){
                auto v=tails[d][std::size_t(p.z)];
                p={v.z,p.hit+v.hit,p.zero+v.zero};
                return;
            }
            if(d>=A && p.z<(U(1)<<52)){
                I r=I(p.z)&(Q-1);
                auto v=blocks[r];
                p.z=(p.z>>(A+1))*(factor[r]*2)+v.z;
                p.hit+=v.hit;
                p.zero+=v.zero;
                d-=A;
            } else {
                one(p);
                --d;
            }
        }
    }
};

#ifndef RESIDUE_BLOCKS_ONLY
static I ceiling_log(U x) {
    I a=0;
    for(--x;x;x>>=1)++a;
    return a;
}
static I charge(int sign,U z) {
    if(sign>0 && z<=2) return 0;
    return 4*I(z%2)+5*ceiling_log(z)-(sign>0?3u:4u);
}
struct Row {
    S hit=0,zero=0,bound=0,clip=0,valid=0,terminal=0;
    S slow=0,alarm=0,fn=0,fp=0,alarmV=0,rawV=0;
};
struct Cell {I valid=0, alarm=0, slow=0;};

static void run(const Stepper& f,I i) {
    const I M=1u<<(i-1),b=critical[i-10];
    I j=0;
    while((j+1)*(j+1)<=i)++j;
    I k=13*i/25+j, P=1u<<k, R=M/P;
    const std::array<I,4> t{5*i,8*i,12*i,i*i};
    std::array<Row,4> rows{};
    std::vector<std::array<Cell,4>> cells(P);
    S initial=0;
    for(I x=1;x<=M;++x) {
        Part p{x,0,0};
        f.advance(p,b);
        const I cost=charge(f.sign,p.z);
        initial+=cost;
        p.hit=p.zero=0;
        I time=b;
        for(I a=0;a<4;++a){
            // At i<=12 the final clock is not larger than the previous one.
            if(t[a]<=time){
                p={x,0,0};
                f.advance(p,b);
                p.hit=p.zero=0;
                time=b;
            }
            f.advance(p,t[a]-time-1);
            const U last_input=p.z;
            f.one(p);
            time=t[a];
            const I h=time-b;
            const S upper=4*(S(p.hit)-p.zero)+cost;
            if(upper<0 || (f.sign<0 && upper<h))
                throw std::logic_error("per-point inequality");
            auto &out=rows[a];
            out.hit+=p.hit;
            out.zero+=p.zero;
            out.bound+=upper;
            out.valid+=(upper>=h);
            out.terminal+=p.z<=2;
            // For +, K<=t iff the input of step t belongs to {1,2}.
            // For -, 1 is fixed. Neither test enters the mod-4 alarm.
            const bool slow=f.sign>0 ? last_input>2 : p.z!=1;
            const bool alarm=8*(S(p.hit)-p.zero)>=h;
            if(slow && upper<h) throw std::logic_error("survivor omitted");
            out.slow+=slow;
            out.alarm+=alarm;
            out.fn+=slow && !alarm;
            out.fp+=!slow && alarm;
            Cell& g=cells[(x-1)&(P-1)][a];
            g.valid+=(upper>=h);
            g.alarm+=alarm;
            g.slow+=slow;
        }
    }
    for(I a=0;a<4;++a){
        auto &z=rows[a];
        for(auto const& g:cells) {
            S m=std::min(g[a].valid,R/2);
            z.clip+=m*(R-m);
            z.alarmV+=S(g[a].alarm)*(R-g[a].alarm);
            z.rawV+=S(g[a].slow)*(R-g[a].slow);
        }
        std::cout<<f.sign<<','<<i<<','<<a<<','<<t[a]<<','<<b<<','<<M<<','<<initial
            <<','<<z.hit<<','<<z.zero<<','<<z.bound<<','<<z.valid<<','<<z.clip
            <<','<<z.terminal<<','<<z.slow<<','<<z.rawV<<','<<z.alarm<<','<<z.alarmV
            <<','<<z.fn<<','<<z.fp<<'\n';
    }
}
int main() {
    std::cout<<"sign,i,rule,T,start,M,cost,hit,zero,budget,eligible,variance_cap,end_le2,"
               "slow,raw_within,alarm,alarm_within,missed,false_alarm\n";
    for(int sign:{1,-1}) {
        Stepper f(sign);
        for(I i=10;i<=L;++i)run(f,i);
    }
}
#endif
