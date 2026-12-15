// Finite comparison of unfiltered and meeting-pruned positive sources.
// meeting pilot|full|wide THREADS OUTPUT.csv
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <thread>
#include <tuple>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr unsigned MAXT=1100, B=7u<<19, NB=1u<<24;
constexpr U slope=693704015116ULL, unit=U(1)<<40;
constexpr W scale=W(1)<<92;
static void check(bool ok){if(!ok)throw std::runtime_error("meeting check");}
using Choice=std::tuple<unsigned,U,unsigned,unsigned>;
static const Choice none={MAXT+1,0,0,0};
struct Witness{
    Choice any=none,back=none,gap=none,free=none;
    void merge(const Witness& w){any=std::min(any,w.any);back=std::min(back,w.back);gap=std::min(gap,w.gap);free=std::min(free,w.free);}
};
struct Source{U x;unsigned failed;};
struct Query{U low;unsigned high,id,i,prev;};
static std::vector<Query> targets;
static std::vector<unsigned> bucket,mask;
static std::vector<Source> sources;
static W lo[MAXT+1],hi[MAXT+1];
static U bound;
static unsigned floor_x,first_t,last_t,slots=NB;
static inline W step(W x){
    if(x&1){
        if(x>=(W(1)<<96))std::abort();
        return (3*x+1)/2;
    }
    return x/2;
}
static inline unsigned slot(W z){return unsigned(z)&(slots-1);}
static inline bool fits(U b,U y,unsigned d){
    U a=U((lo[d]*b)>>92),u=U((hi[d]*b)>>92);
    check(a==u);
    return y<=a;
}
static W divide(W a,unsigned m){
    // Base-2^32 long division. Avoid a run-time dependency on 128-bit division.
    U rem=0;
    W q=0;
    for(int i=3;i>=0;i--){
        rem=(rem<<32)+std::uint32_t(a>>(32*i));
        q=(q<<32)+(rem/m);rem%=m;
    }
    return q;
}
static void prepare(){
    for(unsigned d=0;d<=MAXT;d++){
        W a=scale,b=scale;
        for(int k=0;k<32;k++){
            a=divide(a*B,B+d);
            b=divide(b*B+(B+d)-1,B+d);
        }
        lo[d]=a;hi[d]=b;
    }
}
static unsigned failure(U x){
    W y=x;U odd=0;
    for(unsigned t=1;t<=MAXT;t++){
        odd+=U(y&1);y=step(y);
        if(y<=floor_x || odd*unit<=t*slope)return t;
    }
    std::abort();
}
static void attach(){
    std::size_t count=1;
    for(U x=floor_x+1;x<=bound;x+=2){
        if(x%3==0)continue;
        unsigned f=failure(x);
        if(f<=first_t)continue;
        sources.push_back({x,f});
        last_t=std::max(last_t,f-1);
        count+=f;
    }
    std::cerr<<sources.size()<<" sources and "<<count<<" target slots\n";
    check(count<std::numeric_limits<unsigned>::max());
    bucket.resize(slots);mask.resize(slots>>5);
    targets.reserve(count);
    targets.push_back({0,0,0,0,0});
    for(unsigned id=0;id<sources.size();id++){
        W y=sources[id].x;
        for(unsigned i=0;i<sources[id].failed;i++){
            unsigned k=slot(y);
            check(y<(W(1)<<96));
            targets.push_back({U(y),unsigned(y>>64),id,i,bucket[k]});
            bucket[k]=unsigned(targets.size()-1);
            mask[k>>5]|=1u<<(k&31);
            y=step(y);
        }
    }
    check(!sources.empty());
}
static inline void visit(W z,U y,unsigned j,Witness* out){
    if(z<=floor_x)return;
    unsigned k=slot(z);
    if(!(mask[k>>5]&(1u<<(k&31))))return;
    for(unsigned q=bucket[k];q;q=targets[q].prev){
        const auto& r=targets[q];
        if(U(z)!=r.low || (z>>64)!=r.high)continue;
        U x=sources[r.id].x;
        if(y>=x)break; // bucket is in decreasing source order
        unsigned d=std::max(j,r.i);
        if(d>=sources[r.id].failed)continue;
        unsigned diff=d-std::min(j,r.i);

        Choice val{d,y,r.i,j};
        auto& w=out[r.id];
        w.free=std::min(w.free,val);
        if(!fits(x,y,diff))continue;
        w.gap=std::min(w.gap,val);
        if(!fits(x,y,d))continue;
        w.any=std::min(w.any,val);
        if(r.i==0)w.back=std::min(w.back,val);
    }
}
static void scan(U begin,U end,Witness* out){
    for(U y=begin;y<end;y++){
        if(y%3==0)continue;
        visit(y,y,0,out);
        W z=y;
        for(unsigned j=1;j<=last_t;j++){
            z=step(z);
            // Replacing the start by z buys j steps of the permitted lag.
            if(z<y && fits(y,U(z),j))break;
            visit(z,y,j,out);
        }
    }
}
static void write_choice(std::ofstream& f,const Choice& w){
    if(w==none)f<<",0,0,0,0";
    else f<<','<<std::get<0>(w)<<','<<std::get<1>(w)<<','<<std::get<2>(w)<<','<<std::get<3>(w);
}
int main(int argc,char** argv){
    check(argc==4);
    std::string mode=argv[1];
    unsigned threads=unsigned(std::stoi(argv[2]));
    check(1<=threads && threads<=28 && (mode=="pilot" || mode=="full" || mode=="wide"));
    if(mode=="pilot"){bound=65536;floor_x=128;first_t=28;}
    else if(mode=="wide"){bound=190537ULL*190537;floor_x=1u<<24;first_t=165;slots=1u<<26;}
    else {bound=31867u*31867u;floor_x=1u<<24;first_t=140;}
    check(bound<(U(1)<<36));
    auto start=std::chrono::steady_clock::now();
    auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();};
    prepare();attach();
    std::cerr<<sources.size()<<" sources, "<<targets.size()-1<<" targets, last t "<<last_t<<", "<<elapsed()<<" s\n";
    std::vector<std::vector<Witness>> sums(threads,std::vector<Witness>(sources.size()));
    std::vector<std::thread> pool;
    for(unsigned i=0;i<threads;i++){
        U l=1+(bound-1)*i/threads,r=1+(bound-1)*(i+1)/threads;
        pool.emplace_back(scan,l,r,sums[i].data());
    }
    for(auto& t:pool)t.join();
    std::ofstream f(argv[3],std::ios::binary);
    f<<"b,fail,h,y,i,j,back,by,bi,bj,gap,gy,gi,gj,free,fy,fi,fj\n";
    for(unsigned i=0;i<sources.size();i++){
        Witness w;
        for(const auto& row:sums)w.merge(row[i]);
        f<<sources[i].x<<','<<sources[i].failed;
        write_choice(f,w.any);write_choice(f,w.back);write_choice(f,w.gap);write_choice(f,w.free);f<<'\n';
    }
    f.close();check(!f.fail());
    std::cerr<<"done "<<elapsed()<<" s\n";
}
