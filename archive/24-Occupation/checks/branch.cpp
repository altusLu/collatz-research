// Direct unit sweep up to 2^38. Independent of the logarithmic window algorithm.
// clang++ -O3 -std=c++17 -pthread branch.cpp -o branch
// branch THREADS OUTPUT.csv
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
constexpr int K=20, J=10;
constexpr U top=U(1)<<38, P=U(1)<<K;
constexpr U b1=137618105791,b2=272285041903;
static void check(bool ok){if(!ok)throw std::runtime_error("branch replay failed");}
static W step(W z){check(z<(W(1)<<125));return z&1?(3*z+1)>>1:z>>1;}
static unsigned trit(W z){return unsigned((U(z)%3+U(z>>64)%3)%3);}
static W third(W z){
    U high=U(z>>64);
    U mid=((high%3)<<32)|std::uint32_t(z>>32);
    U low=((mid%3)<<32)|std::uint32_t(z);
    W a=(W(high/3)<<64)|(W(mid/3)<<32)|(low/3);
    check(a*3==z);return a;
}
struct Link{W value;U b;int length;};
static bool less_link(const Link& a,const Link& b){return a.value<b.value;}
static std::vector<Link> near;
static unsigned bitmap[1u<<14];
static unsigned key(W v){return unsigned(((U(v)^U(v>>64))*0xd6e8feb86659fd93ULL)>>45);}
static void reverse(W z,U b,int d){
    if(trit(z)==0)return; // The forward orbit of a unit contains only units.
    check(z<(W(1)<<119));
    if(z<b)throw std::runtime_error("early meeting in reverse search");
    if(d<J){
        unsigned k=key(z);
        bitmap[k>>5]|=1u<<(k&31);
        near.push_back({z,b,d});
    }
    if(d==K-1)return;
    reverse(z*2,b,d+1);
    if(trit(z)==2)reverse(third(2*z-1),b,d+1);
}
static inline void probe(W z,U x,int t){
    if(x>=b2)return;
    unsigned k=key(z);
    if(!(bitmap[k>>5]&(1u<<(k&31))))return;
    auto it=std::lower_bound(near.begin(),near.end(),Link{z,0,0},less_link);
    for(;it!=near.end() && it->value==z;++it)
        if(x<it->b && t+it->length<=401)
            throw std::runtime_error("meeting found for "+std::to_string(x));
}
struct Hop {unsigned m,c,odd;};
static Hop jumps[1<<J];
struct Prefix{U c,scale,off,last;unsigned odd;};
static std::vector<Prefix> live;
static void setup(){
    for(U b:{b1,b2}){
        W z=b;
        for(int i=0;i<=400;i++){reverse(z,b,0);z=step(z);}
    }
    std::sort(near.begin(),near.end(),less_link);
    for(unsigned v=0;v<1u<<J;v++){
        W z=v;unsigned a=0,m=1;
        for(int j=0;j<J;j++){
            if(z&1){a++;m*=3;}
            z=step(z);
        }
        jumps[v]={m,unsigned(z),a};
    }
    // Exact intersection of the K linear inequalities on the high part.
    for(U c=1;c<P;c+=2){
        U z=c,m=1,last=top/P-1;unsigned a=0;
        bool pass=true;
        for(int j=1;j<=K;j++){
            if(z&1){a++;m*=3;}
            z=U(step(z));
            U coeff=m<<(K-j);
            if(z<c){check(coeff<P);pass=false;break;}
            if(coeff<P)last=std::min(last,(z-c)/(P-coeff));
        }
        if(pass)live.push_back({c,m,z,last,a});
    }
}
struct Output{U count=0,total=0,hops=0;std::vector<U> found;};
static inline void follow(const Prefix& p,U q,Output& out){
    U x=q*P+p.c;
    if(x%3==0)return;
    out.count++;out.total+=x;
    W z=q*p.scale+p.off;
    unsigned a=p.odd;
    for(int t=K;;t+=J){
        if(z<x)return;
        probe(z,x,t);
        if(t==400)break;
        const auto h=jumps[unsigned(z)&1023];
        out.hops++;a+=h.odd;
        if(z<(W(1)<<56))z=(U(z)>>J)*h.m+h.c;
        else {check(z<(W(1)<<118));z=(z>>J)*h.m+h.c;}
    }
    if(a!=253 || (z&1) || x<=(1u<<24) || x%9==2 || x%9==8)return;
    W u=x;
    for(int j=1;j<=400;j++){
        u=step(u);
        if(u<x)return;
    }
    check(u==z);
    out.found.push_back(x);
}
int main(int argc,char** argv){
    check(argc==3);
    int n=std::stoi(argv[1]);check(1<=n && n<=24);
    auto start=std::chrono::steady_clock::now();
    auto secs=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();};
    setup();
    std::cerr<<live.size()<<" prefixes, "<<near.size()<<" short reverse targets\n";
    std::vector<std::thread> pool;
    std::vector<Output> work(n);
    std::atomic<unsigned> next{0};
    for(int i=0;i<n;i++)pool.emplace_back([&,i](){
        Output local;
        while(true){
            unsigned id=next++;
            if(id>=live.size())break;
            if(id && !(id&4095))std::cerr<<id<<" prefixes after "<<secs()<<" s\n";
            auto p=live[id];
            for(U q=0;q<=p.last;q++)follow(p,q,local);
        }
        work[i]=local;
    });
    for(auto& w:pool)w.join();
    Output all;
    for(auto& r:work){
        all.count+=r.count;all.total+=r.total;all.hops+=r.hops;
        all.found.insert(all.found.end(),r.found.begin(),r.found.end());
    }
    std::sort(all.found.begin(),all.found.end());
    std::ofstream f(argv[2],std::ios::binary);
    f<<"b,count,total,hops,targets\n";
    f<<"0,"<<all.count<<','<<all.total<<','<<all.hops<<','<<near.size()<<'\n';
    for(U x:all.found)f<<x<<",0,0,0,0\n";
    f.close();check(!f.fail());
    std::cerr<<all.count<<" units, "<<all.hops<<" jumps, "<<all.found.size()<<" candidates in "<<secs()<<" s\n";
}
