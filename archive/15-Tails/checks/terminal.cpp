// Exact lower-half counts. The new part starts at T^b(x).
// The anchor is the FIRST visit at or after b, even on an existing cycle.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
#define RESIDUE_BLOCKS_ONLY
#include "../../14-Variance/checks/residues.cpp"

constexpr I cap=242, cacheSize=1u<<18, anchors[]={1,5,17}, factors[]={5,8,12};
struct Window { I count=0,lo=0,hi=0,late=0; };
struct Trace { I id=3; Window win[3]; };

static I lg(U z) {
    I n=0;
    while(z>1){ z>>=1; ++n; }
    return n;
}
static I scale(I d,U w,U z) {
    // floor(log2(2^d w/z)) without forming the large numerator.
    const I a=lg(w), b=lg(z);
    const bool below=a>=b ? w<(z<<(a-b)) : (w<<(b-a))<z;
    if(d+a<b+I(below)) throw std::logic_error("ratio");
    return d+a-b-I(below);
}
struct IntegerLogs {
    I log3pow[2*cap+2]{};
    IntegerLogs() {
        // floor(log_3 2^j), j>=1. Compare powers by their binary lengths.
        std::uint32_t limb[18]{1};
        I last=0, bits=0;
        for(I a=1; bits<=2*cap; ++a) {
            U carry=0;
            for(I k=0;k<=last;++k){
                U v=3*U(limb[k])+carry;
                limb[k]=I(v); carry=v>>32;
            }
            if(carry) limb[++last]=I(carry);
            bits=32*last+lg(limb[last]);
            if(bits<2*cap+1) log3pow[bits+1]=a;
        }
        for(I j=1;j<=2*cap+1;++j)
            log3pow[j]=std::max(log3pow[j],log3pow[j-1]);
    }
} const logs;

struct Terminal {
    const Stepper& step;
    I h[3]{},cycle[3][cap+1]{};
    std::vector<Trace> memo;
    Terminal(const Stepper& f,I i,I b):step(f),memo(cacheSize) {
        for(I a=0;a<3;++a) {
            h[a]=factors[a]*i-b;
            if(h[a]>cap) throw std::logic_error("window");
        }
        for(I j=0;j<(step.sign>0?1u:3u);++j) {
            Part p{anchors[j],0,0};
            for(I t=1;t<=cap;++t) {
                cycle[j][t]=cycle[j][t-1]+I(p.z&1);
                step.one(p);
            }
        }
    }
    Trace trace(U z) const {
        Trace row;
        Part p{z,0,0};
        I d=0,n=0;
        auto id=[&]() -> I {
            if(p.z==1) return 0;
            if(step.sign<0 && p.z==5) return 1;
            if(step.sign<0 && p.z==17) return 2;
            return 3;
        };
        auto next=[&]() {
            if(++d>10000) throw std::runtime_error("unclassified trajectory");
            n+=I(p.z%2); step.one(p);
        };
        for(I a=0;a<3;++a) {
            while(d<h[a] && id()==3) next();
            I u=id(), end=u==3?0:cycle[u][h[a]-d];
            I j=scale(d,p.z,z);
            if(j>2*cap) throw std::logic_error("log index");
            I lo=logs.log3pow[j], hi=logs.log3pow[j+1];
            if(step.sign<0){ lo+=j!=0; ++hi; }
            hi=std::min(hi,d);
            if(lo>n || n>hi || hi>lo+1) throw std::logic_error("dyadic enclosure");
            row.win[a]={n+end,lo+end,hi+end,I(u!=0)};
        }
        while(id()==3) next();
        row.id=id();
        return row;
    }
    Trace get(U z) {
        if(z>=cacheSize) return trace(z);
        auto& t=memo[std::size_t(z)];
        if(t.id==3) t=trace(z);
        return t;
    }
};

struct Bin { I mass[3]{},late=0,lo=0,hi=0,wide=0; };
struct Table {
    Bin bins[cap+1]{};
    S odds=0,split=0,both=0,large=0,lower=0,upper=0;
    S same=0,p15=0,p117=0,p517=0,diff=0,wide=0;
    void add(const Window& w,I id) {
        ++bins[w.count].mass[id];
        bins[w.count].late+=w.late;
        ++bins[w.lo].lo; ++bins[w.hi].hi;
        bins[w.lo].wide+=w.hi-w.lo;
        wide+=w.hi-w.lo;
        odds+=w.count;
    }
    void finish(I h,I R) {
        I cut=(h+7)/8, n[3]{},late=0,lo=0,hi=0;
        I total[3]{},slow=0;
        for(I v=0;v<=h;++v) {
            const auto& b=bins[v];
            for(I k=0;k<3;++k) total[k]+=b.mass[k];
            slow+=b.late;
            if(v>=cut) {
                const auto& a=bins[v-cut];
                for(I k=0;k<3;++k) n[k]+=a.mass[k];
                late+=a.late; lo+=a.lo; hi+=a.hi;
                // Guaranteed separation, then possible separation.
                lower+=2*S(b.lo)*hi;
                upper+=2*S(b.hi)*lo;
                S m=b.mass[0]+b.mass[1]+b.mass[2];
                S q=n[0]+n[1]+n[2];
                large+=2*m*q;
                both+=2*(b.late*(q-late)+(m-b.late)*late);
                for(I k=0;k<3;++k) same+=2*S(n[k])*b.mass[k];
                p15+=2*(S(n[0])*b.mass[1]+S(n[1])*b.mass[0]);
                p117+=2*(S(n[0])*b.mass[2]+S(n[2])*b.mass[0]);
                p517+=2*(S(n[1])*b.mass[2]+S(n[2])*b.mass[1]);
            }
            // Width <=1. At cut 1, both directions hold precisely for
            // identical wide intervals. Equal starts cannot realize a gap.
            if(cut==1) upper-=S(b.wide)*(b.wide+1);
        }
        split+=2*S(slow)*(R-slow);
        diff+=2*(S(total[0])*(total[1]+total[2])+S(total[1])*total[2]);
        std::fill_n(bins,h+1,Bin{});
    }
};
static void run(const Stepper& f,I i) {
    I j=0;
    while((j+1)*(j+1)<=i) ++j;
    I M=1u<<(i-1),P=1u<<(13*i/25+j),R=M/P,b=critical[i-10];
    Terminal term(f,i,b);
    Table rows[3];
    for(I c=1;c<=P;++c) {
        for(I x=c;x<=M;x+=P) {
            Part p{x,0,0}; f.advance(p,b);
            Trace t=term.get(p.z);
            for(I a=0;a<3;++a) rows[a].add(t.win[a],t.id);
        }
        for(I a=0;a<3;++a) rows[a].finish(term.h[a],R);
    }
    for(I a=0;a<3;++a){
        auto& w=rows[a]; I h=term.h[a];
        if(w.same+w.p15+w.p117+w.p517!=w.large || w.lower>w.large ||
           w.upper<w.large || w.upper>S(M)*(R-1) || w.large-w.same>w.diff)
            throw std::logic_error("inconsistent counts");
        std::cout<<f.sign<<','<<i<<','<<b+h<<','<<b<<','<<h<<','<<(h+7)/8<<','
                 <<S(M)*R<<','<<w.odds<<','<<w.split<<','<<w.both<<','<<w.wide<<','
                 <<w.lower<<','<<w.large<<','<<w.upper<<','<<w.diff<<','<<w.same<<','
                 <<w.p15<<','<<w.p117<<','<<w.p517<<'\n';
    }
}
int main() {
    std::cout<<"sign,i,T,start,h,cut,den,odd_inputs,split,both,wide_points,lower,large_gap,upper,diff_component,same_gap,gap_1_5,gap_1_17,gap_5_17\n";
    for(int sign:{1,-1}) {
        Stepper f(sign);
        for(I i=10;i<=28;++i) run(f,i);
    }
}
