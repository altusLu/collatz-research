// First-hit histogram on all dyadic shells [1,2^BITS), with witnesses.
// histogram BITS THREADS OUTPUT.csv.  clang++ -O3 -std=c++17 -pthread
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

using U=std::uint64_t;
using W=unsigned __int128;
constexpr unsigned TOP=42, K=24, J=12, C=19, MAXH=2331;
constexpr unsigned BASE=1u<<K, SMALL=1u<<C, M=(1u<<J)-1;
static inline void check(bool p){if(!p)throw std::runtime_error("histogram check");}
static inline W step(W v){return (v&1)?(3*v+1)/2:v/2;}
struct Jump{unsigned mul,off;};
static Jump table[1u<<J];
static std::uint16_t small[SMALL];
static inline U hop(U v){
    const Jump a=table[v&M];
    return (v>>J)*a.mul+a.off;
}
static void init(){
    for(unsigned v=0;v<=M;v++){
        unsigned mul=1,y=v;
        for(unsigned j=0;j<J;j++){
            if(y&1)mul*=3;
            y=unsigned(step(y));
        }
        table[v]={mul,y};
    }
    for(unsigned v=2;v<SMALL;v++){
        W y=v;
        unsigned t=0;
        do{
            y=step(y);++t;
            check(t<=MAXH && y<(W(1)<<116));
        }while(y>=v);
        check(t+small[U(y)]<=MAXH);
        small[v]=std::uint16_t(t+small[U(y)]);
    }
}
static unsigned wide(U x,unsigned h){
    W y=x;
    while(y>=SMALL){
        check(y<(W(1)<<120) && h<MAXH);
        ++h;y=step(y);
    }
    return h+small[U(y)];
}
static inline unsigned hit(U x,unsigned h){
    while(x>=SMALL){
        if(x>=(U(1)<<55) || h>MAXH-J)return wide(x,h);
        x=hop(x);h+=J;
    }
    return h+small[x];
}
struct Seed{U a,u;unsigned r;};
struct Group{U a,u;unsigned r,s,count;};
static std::vector<Group> compress(){
    std::vector<Seed> raw;
    raw.reserve(BASE);
    static_assert(K==2*J);
    for(unsigned x=0;x<BASE;x++){
        U u=hop(x);
        raw.push_back({U(table[x&M].mul)*table[u&M].mul,hop(u),x});
    }
    std::sort(raw.begin(),raw.end(),[](const Seed& x,const Seed& y){
        if(x.a!=y.a)return x.a<y.a;
        if(x.u!=y.u)return x.u<y.u;
        return x.r<y.r;
    });
    std::vector<Group> out;
    out.reserve(BASE/4);
    for(unsigned i=0;i<BASE;){
        unsigned j=i+1;
        while(j<BASE&&raw[j].a==raw[i].a&&raw[j].u==raw[i].u)++j;
        out.push_back({raw[i].a,raw[i].u,raw[i].r,raw[j-1].r,j-i});
        i=j;
    }
    return out;
}
struct Cell{
    U size=0,lo=~U(0),hi=0;
    void add(U n,U x,U y){
        size+=n;lo=std::min(lo,x);hi=std::max(hi,y);
    }
};
struct Histogram{
    Cell bin[TOP+1][MAXH+1];
    void merge(const Histogram& s){
        for(unsigned i=0;i<=TOP;i++)for(unsigned h=0;h<=MAXH;h++){
            const auto& r=s.bin[i][h];
            if(r.size)bin[i][h].add(r.size,r.lo,r.hi);
        }
    }
    inline void scan(const Group& g,unsigned bits){
        U v=g.u;
        for(unsigned l=K+1;l<=bits;l++){
            const unsigned end=1u<<(l-K);
            Cell *row=bin[l];
            for(unsigned q=end/2;q<end;q++){
                v+=g.a;
                unsigned h=hit(v,K);
                check(h<=MAXH);
                U prefix=U(q)<<K;
                row[h].add(g.count,prefix+g.r,prefix+g.s);
            }
        }
    }
    void output(std::ostream& f,unsigned bits)const{
        f<<"shell,h,count,least,greatest\n";
        for(unsigned l=1;l<=bits;l++){
            U sum=0;
            for(unsigned h=0;h<=MAXH;h++){
                const Cell& t=bin[l][h];
                if(t.size){
                    check(t.lo>=U(1)<<(l-1) && t.hi<(U(1)<<l));
                    sum+=t.size;
                    f<<l<<','<<h<<','<<t.size<<','<<t.lo<<','<<t.hi<<'\n';
                }
            }
            check(sum==(U(1)<<(l-1)));
        }
    }
};
static Histogram total;
int main(int argc,char** argv){
    check(argc==4);
    unsigned l=std::stoul(argv[1]),n=std::stoul(argv[2]);
    check(1<=l&&l<=TOP&&1<=n&&n<=16);
    auto start=std::chrono::steady_clock::now();
    auto seconds=[&](){return std::chrono::duration<double>(
                       std::chrono::steady_clock::now()-start).count();};
    init();
    // Half-open shells [2^(j-1),2^j). The endpoint 2^l has H=l exactly.
    for(unsigned x=1;x<(1u<<std::min(l,K));x++){
        unsigned h=hit(x,0);check(h<=MAXH);
        total.bin[32-__builtin_clz(x)][h].add(1,x,x);
    }
    if(l>K){
        auto groups=compress();
        std::cerr<<groups.size()<<" groups after "<<seconds()<<" seconds\n";
        std::vector<Histogram> local(n);
        std::vector<std::thread> pool;
        std::atomic<unsigned> idx{0};
        for(unsigned t=0;t<n;t++)pool.emplace_back([&,t](){
            for(;;){
                unsigned at=idx.fetch_add(1,std::memory_order_relaxed);
                if(at>=groups.size())break;
                local[t].scan(groups[at],l);
                if(!(at%131072))std::cerr<<at<<" groups, "<<seconds()<<" seconds\n";
            }
        });
        for(auto& t:pool)t.join();
        for(const auto& h:local)total.merge(h);
    }
    std::ofstream f(argv[3],std::ios::binary);
    check(bool(f));total.output(f,l);
    f.close();check(!f.fail());
    std::cerr<<l<<" bits, "<<seconds()<<" seconds\n";
}
