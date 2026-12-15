/* Exact oriented TOP pairs for the two shortcut maps. C++17. No randomness.
   A clock cache is rebuilt for each sign. Abort on an unresolved trajectory.
   Only the slow-to-1 columns require actual orbit intersections. */
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using I = std::uint32_t;
using Clock = std::uint16_t;
constexpr Clock five = 65534, seventeen = 65535;
constexpr int width = 5*28+1;
struct Tail { U z[width]; int last; };
struct Row {
    U fast=0, slow=0, c5=0, c17=0, wfin=0, w5=0, w17=0;
    U too_late=0, miss=0, join=0, at_k=0, first100=0, first20=0, first_both=0;
    U end100=0, end20=0, end_both=0, first1=0, same=0;
};

template<int S> U step(U x){
    if(!(x&1)) return x/2;
    if(x>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("trajectory");
    if constexpr(S==1) return (3*x+1)/2;
    else return (3*x-1)/2;
}

// At residual clock p>0 the state is unique along a terminating orbit.
template<int S> void tail(Tail& a, I x, int K, int k) {
    U z=x;
    for(int i=0;i<k;++i) z=step<S>(z);
    a.last=std::min(K-k,width-1);
    for(int p=K-k;p>=1;--p) {
        if(p<width) a.z[p]=z;
        z=step<S>(z);
    }
    if(z!=1) throw std::logic_error("invalid clock");
}

template<int S> void run(int cap, bool counts){
    std::vector<Clock> K((1u<<cap)+1);
    for(int L=1;L<=cap;++L){
        I N=1u<<L, half=N/2;
        for(I x=half+1;x<=N;++x){
            if constexpr(S<0){
                if(x==5 || x==17){
                    K[x]=(x==5?five:seventeen);
                    continue;
                }
            }
            U z=x;
            int t=0;
            while(z>=x){
                z=step<S>(z);
                if(++t>=10000) throw std::runtime_error("unresolved orbit");
            }
            if(K[z]>=five) K[x]=K[z];
            else {
                if(K[z]+t>=five) throw std::overflow_error("clock");
                K[x]=Clock(K[z]+t);
            }
        }
        if(L<10) continue;
        int root=0;
        while((root+1)*(root+1)<=L) ++root;
        int k=13*L/25+root, a=5*L,b=8*L;
        I B=1u<<k, R=half/B;
        struct Group {
            U classes=0,fast=0,late=0,w=0,empty=0,ontime_no_fast=0;
            U met=0,covered_late=0,other_cycles=0;
        };
        std::vector<Group> g(k+1);
        Row o;
        std::vector<Tail> paths(R);
        std::vector<I> fast(R),late(R);
        Tail lower{};
        for(I r=1;r<=B;++r){
            I n=0,l=0,c=0,e=0;
            for(I v=r;v<=half;v+=B){
                if(K[v+half]<=a) fast[n++]=v+half;
                if(K[v]==five) ++c;
                else if(K[v]==seventeen) ++e;
                else if(K[v]>b) late[l++]=v;
            }
            o.fast+=n; o.slow+=l; o.c5+=c; o.c17+=e;
            o.wfin+=U(n)*l; o.w5+=U(n)*c; o.w17+=U(n)*e;
            int odd=0;
            U z=r;
            for(int i=0;i<k;++i){ odd+=int(z&1); z=step<S>(z); }
            Group& cell=g[odd];
            ++cell.classes; cell.fast+=n; cell.late+=l+c+e; cell.w+=U(n)*(l+c+e);
            cell.other_cycles+=c+e;
            if(!n){ ++cell.empty; cell.ontime_no_fast+=R-l-c-e; }
            if(!l || !n) continue;
            bool ready=false;
            for(I j=0;j<l;++j){
                I v=late[j];
                int d=K[v]-b;
                if(d>a-k){ o.too_late+=n; continue; }
                if(!ready) {
                    for(I t=0;t<n;++t) tail<S>(paths[t],fast[t],K[fast[t]],k);
                    ready=true;
                }
                tail<S>(lower,v,K[v],k);
                bool covered=false;
                for(I i=0;i<n;++i){
                    const auto& h=paths[i];
                    if(d>h.last){ ++o.too_late; continue; }
                    if(h.z[d]!=lower.z[d]){ ++o.miss; continue; }
                    ++cell.met; covered=true;
                    ++o.join;
                    if(counts) continue;
                    // Equality at residual d implies equality for every smaller
                    // positive residual. Go back to the first common state.
                    int p=d;
                    while(p<h.last && h.z[p+1]==lower.z[p+1]) ++p;
                    o.at_k+=p==h.last;
                    o.first100+=h.z[p]<=100; o.first20+=p<=20;
                    o.first_both+=h.z[p]<=100 && p<=20;
                    o.end100+=h.z[d]<=100; o.end20+=d<=20;
                    o.end_both+=h.z[d]<=100 && d<=20;
                    o.first1+=h.z[p]==1; o.same+=p==d;
                }
                cell.covered_late+=covered;
            }
        }
        if(o.first1 || o.wfin!=o.join+o.miss+o.too_late)
            throw std::logic_error("partition failure");
        if(counts){
            for(int h=0;h<=k;++h){
                auto& t=g[h];
                std::cout<<S<<','<<L<<','<<h<<','<<t.classes<<','<<t.fast<<','
                         <<t.late<<','<<t.w<<','<<t.empty<<','<<t.ontime_no_fast<<','
                         <<t.met<<','<<t.covered_late<<','<<t.other_cycles<<'\n';
            }
            continue;
        }
        std::cout<<S<<','<<L<<','<<k<<','<<R;
        for(U x:{o.fast,o.slow,o.c5,o.c17,o.wfin,o.w5,o.w17,o.too_late,o.miss,
                 o.join,o.at_k,o.first100,o.first20,o.first_both,o.end100,o.end20,
                 o.end_both,o.same}) std::cout<<','<<x;
        std::cout<<std::endl;
    }
}
int main(int argc,char** argv){
    int cap=argc>1?std::stoi(argv[1]):28;
    const bool counts=argc==3 && std::string(argv[2])=="--counts";
    if(cap<10 || cap>28 || (argc>2 && !counts)) return 2;
    if(counts) std::cout<<"sign,L,odd,classes,fast,late,w,empty_classes,ontime_no_fast,"
                         "met,covered_late,other_cycles\n";
    else std::cout<<"sign,L,k,R,fast_upper,late_finite_lower,basin5_lower,basin17_lower,"
                "w_finite,w_basin5,w_basin17,lag_miss,other_finite_miss,met,at_k,"
                "first_le100,first_Kle20,first_both,end_le100,end_Kle20,end_both,first_is_end\n";
    run<1>(cap,counts);
    run<-1>(cap,counts);
}
