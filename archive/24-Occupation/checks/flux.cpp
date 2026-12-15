// Homogeneous ternary counts h_n(y)=2^n H_n(y). See loss.md.
// clang++ -O3 -std=c++17 flux.cpp -o flux
// flux TABLE.csv
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
using R=std::vector<std::uint32_t>;
constexpr int B=15,N=76;
constexpr unsigned workers=3;
constexpr unsigned bits=54;
std::array<R,B+1> h;
U modulus=1;
void ensure(bool ok){if(!ok) throw std::runtime_error("range or data failure");}
std::string str(W a) {
    std::string s;
    do { s+=char('0'+a%10); a/=10; } while(a);
    std::reverse(s.begin(),s.end());
    return s;
}
void base() {
    h[0]={1};
    for(int r=1;r<=B;r++) {
        auto& f=h[r];
        auto& g=h[r-1];
        modulus*=3;
        f.resize(modulus);
        U total=0;
        for(U y=0;y<modulus;y++) {
            U s=g[(2*y)%g.size()];
            if(y%3==2) s+=3*U(g[((2*y-1)/3)%g.size()]);
            ensure(s<=(U(1)<<(2*r)));
            f[y]=std::uint32_t(s);
            total+=s;
        }
        ensure(total==(modulus<<r));
    }
}
using Vector=std::array<W,N+1>;
void visit(U y,U weight,int level,int max_n,Vector& values) {
    // depth = level - B. Both y and weight are bounded by
    // root * 2^depth. This is an integer recursion over all reverse words.
    values[level]+=W(weight)*h[B][y%modulus];
    if(level==max_n) return;
    visit(2*y,weight,level+1,max_n,values);
    if(y%3==2) visit((2*y-1)/3,3*weight,level+1,max_n,values);
}
U rounded(W number,int level,U denom) {
    // floor(2^54 h_level/(2^level * denom)), with no variable 128-bit division.
    W v=level<int(bits)?number<<(int(bits)-level):number>>(level-int(bits));
    ensure(!(v>>96) && denom<(U(1)<<48));
    if(!(v>>64)) return U(v)/denom;
    U q=0,r=0;
    for(int j=80;j>=0;j-=16) {
        U part=(r<<16)|(U(v>>j)&65535);
        U d=part/denom;
        r=part-denom*d;
        ensure(!(q>>48));
        q=(q<<16)+d;
    }
    return q;
}
struct Totals {
    Vector loss{},variation{},sum{},one{},five{};
    void add(const Totals& s) {
        for(int i=0;i<=N;i++) {
            loss[i]+=s.loss[i];variation[i]+=s.variation[i];sum[i]+=s.sum[i];
            one[i]+=s.one[i];five[i]+=s.five[i];
        }
    }
};
void band(unsigned from,unsigned to,int n,Totals& all) {
    ensure(to<=22 && n>=B && n<=N && n-B+int(to)<=63);
    std::atomic<U> next(from?(U(1)<<from)+1:1);
    const U end=U(1)<<to;
    std::array<Totals,workers> output{};
    auto task=[&](unsigned id) {
        Totals stats;
        for(;;) {
            U y=next.fetch_add(2);
            if(y>=end) break;
            Vector values{};
            for(int r=0;r<B;r++) values[r]=h[r][y%h[r].size()];
            visit(y,1,B,n,values);
            U last=0;
            U denom=y*(3*y+1);
            for(int r=0;r<=n;r++) {
                // H_r/y <= P_r(y) <= 1+r*ln2.
                ensure(values[r]<=(W(y)*(r+1)<<r));
                U term=rounded(values[r],r,denom);
                stats.loss[r]+=term;
                if(r) stats.variation[r]+=term<last ? last-term : term-last;
                stats.sum[r]+=values[r];
                if(y==1) stats.one[r]=values[r];
                if(y==5) stats.five[r]=values[r];
                last=term;
            }
        }
        output[id]=stats;
    };
    std::vector<std::thread> pool;
    for(unsigned i=0;i<workers;i++) pool.emplace_back(task,i);
    for(auto& t:pool)t.join();
    for(auto& s:output) all.add(s);
    std::cerr<<"Odd y < 2^"<<to<<" through n="<<n<<"\n";
}
int main(int argc,char**argv){
    ensure(argc==2);
    base();
    std::ofstream file(argv[1],std::ios::binary);ensure(bool(file));
    file<<"n,cutoff_bits,odd,slope_numerator,loss_floor,variation_floor,h1,h5\n";
    Totals all;
    std::array<unsigned,N+1> limit{};
    const std::array<int,11> depths{{76,74,70,66,62,57,53,48,43,38,32}};
    for(unsigned i=0;i<depths.size();i++) {
        band(2*i,2*i+2,depths[i],all);
        for(int n=0;n<=depths[i];n++) limit[n]=2*i+2;
    }
    // h5 is outside the last band for n>74; those rows use 0 as a sentinel.
    for(int n=0;n<=N;n++) {
        file<<n<<','<<limit[n]<<','<<(U(1)<<(limit[n]-1))<<','<<str(all.sum[n])<<','
            <<str(all.loss[n])<<','<<str(all.variation[n])<<','<<str(all.one[n])<<','
            <<str(all.five[n])<<'\n';
    }
    file.close();ensure(!file.fail());
}
