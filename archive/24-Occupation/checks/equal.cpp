// Full 2^l residue table at the single critical time in (947).
// clang++ -O3 -std=c++17 -pthread equal.cpp -o equal
// equal MAX_L THREADS OUTPUT.csv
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
constexpr int K=18,J=12,TOP=40;
static inline void check(bool p){if(!p)throw std::runtime_error("equal interval failure");}
static inline W step(W x){return (x&1)?(3*x+1)/2:x/2;}
constexpr int times[]={
0,4,9,14,19,24,28,33,38,43,48,53,57,62,67,72,77,81,86,91,96,101,106,110,115,120,125,130,134,139,144,149,154,159,163,168,173,178,183,187,192
};
struct Block{unsigned mul,off;};
struct Seed{unsigned mul,off,r;};
struct Group{U mul,off;unsigned l,h;};
static Block jump[1u<<J];
static std::vector<Seed> seeds;
static std::vector<Group> groups;
static void init(){
    for(unsigned x=0;x<(1u<<K);x++){
        unsigned y=x,mul=1;
        for(int j=1;j<=K;j++){
            if(y&1)mul*=3;
            y=unsigned(step(y));
            if(j==J && x<(1u<<J))jump[x]={mul,y};
        }
        seeds.push_back({mul,y,x});
    }
    std::sort(seeds.begin(),seeds.end(),[](Seed a,Seed b){
        if(a.mul!=b.mul)return a.mul<b.mul;
        if(a.off!=b.off)return a.off<b.off;
        return a.r<b.r;
    });
    for(unsigned i=0;i<seeds.size();){
        unsigned e=i+1;
        while(e<seeds.size() && seeds[e].mul==seeds[i].mul && seeds[e].off==seeds[i].off)++e;
        groups.push_back({seeds[i].mul,seeds[i].off,i,e});i=e;
    }
}
static W slow(W y,int n){
    for(int i=0;i<n;i++){
        check(y<(W(1)<<122));
        y=step(y);
    }
    return y;
}
static inline W forward(U y,int n){
    while(n>=J){
        if(y>=(U(1)<<54))return slow(y,n);
        Block b=jump[y&((1u<<J)-1)];
        y=(y>>J)*b.mul+b.off;n-=J;
    }
    return slow(y,n);
}

struct Counts{
    U mod[16]{},small[9]{};
    void add(W y,U n){
        check(y>0);
        mod[unsigned(y)&15]+=n;
        if(y<=8)small[unsigned(y)]+=n;
    }
    void merge(const Counts& c){
        for(int i=0;i<16;i++)mod[i]+=c.mod[i];
        for(int i=1;i<=8;i++)small[i]+=c.small[i];
    }
};
int main(int argc,char** argv){
    check(argc==4);
    int L=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(1<=L && L<=TOP && 1<=threads && threads<=16);
    auto start=std::chrono::steady_clock::now();
    init();
    std::ofstream file(argv[3],std::ios::binary);check(bool(file));
    file<<"bits,n";
    for(int i=0;i<16;i++)file<<",r"<<i;
    for(int i=1;i<=8;i++)file<<",x"<<i;
    file<<'\n';
    for(int l=1;l<=L;l++){
        int n=times[l];
        U X=U(1)<<l;
        Counts total;
        if(l<K){
            for(U x=1;x<=X;x++)total.add(forward(x,n),1);
        }else{
            std::vector<Counts> local(threads);
            std::vector<std::thread> pool;
            std::atomic<unsigned> id{0};
            for(int tid=0;tid<threads;tid++)pool.emplace_back([&,tid](){
                Counts result;
                for(;;){
                    unsigned i=id.fetch_add(1,std::memory_order_relaxed);
                    if(i>=groups.size())break;
                    const auto& g=groups[i];
                    U mult=g.h-g.l;
                    U y=g.off;
                    // Traverse [0,X) by complete blocks. Skip the zero input.
                    if(y)result.add(forward(y,n-K),mult);
                    else check(mult==1 && !seeds[g.l].r);
                    for(U q=1;q<(X>>K);q++){
                        y+=g.mul;
                        result.add(forward(y,n-K),mult);
                    }
                }
                local[tid]=result;
            });
            for(auto& t:pool)t.join();
            for(const auto& r:local)total.merge(r);
            total.add(forward(X,n),1);
        }
        file<<l<<','<<n;
        U all=0;
        for(U c:total.mod){all+=c;file<<','<<c;}
        check(all==X);
        for(int i=1;i<=8;i++)file<<','<<total.small[i];
        file<<'\n';file.flush();check(bool(file));
        std::cerr<<l<<" bits, "
                 <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
    }
    file.close();check(!file.fail());
}
