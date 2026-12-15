// Upper certificates for the time-averaged square bound. Integer arithmetic.
// clang++ -O3 -std=c++17 -pthread harmonic.cpp -o harmonic
// harmonic TRITS K THREADS OUTPUT.csv  (K>=TRITS+1)
#include <algorithm>

#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using C=std::uint32_t;
using U=std::uint64_t;
using W=unsigned __int128;
using Vec=std::vector<C>;
constexpr U S=U(1)<<29,SQ=S*S;
static void check(bool ok){if(!ok)throw std::runtime_error("harmonic: certificate check failed");}
static std::string decimal(W a){
    std::string s;
    do{s+=char('0'+a%10);a/=10;}while(a);
    std::reverse(s.begin(),s.end());return s;
}
static C units,workers,depth;
template<class Fn> static void run(Fn fn){
    std::vector<std::thread> pool;
    auto work=[&](C tid){
        C low=C(U(units)*tid/workers),high=C(U(units)*(tid+1)/workers);
        fn(low,high);
    };
    for(C i=1;i<workers;i++)pool.emplace_back(work,i);
    work(0);
    for(auto& t:pool)t.join();
}
static inline C rounded(U d){
    return C(1+(2*SQ-1)/d);
}
// Coordinates q=2^k r. Arrays only store q=1,2 modulo 3.
// For each child residue i mod 3^(m-1), the odd parent has q=3i+2^k.
struct Pair{
    Vec a,b;
    C zero=0;
    explicit Pair(C u=0):a(units,u),b(units,u),zero(u){}
    C at(C z)const{return z%3==1?a[z/3]:z%3==2?b[z/3]:zero;}
};
static void exact_row(Pair& v,Pair& w,C c){
    const Vec& prev=c%3==1?v.a:v.b;
    Vec& dst=c%3==1?w.a:w.b;
    run([&](C lo,C hi){
        C j=(lo+c/3)%units;
        for(C i=lo;i<hi;i++){
            U r=prev[j]+3ULL*v.at(i);
            check(r<(U(1)<<32));dst[j]=C(r);
            if(++j==units)j=0;
        }
    });
    // The other class, and the zero class, are unchanged in this numerator.
    (c%3==1?v.a:v.b).swap(dst);
}
static void next(Pair& v,Pair& w,C c){
    const Vec& change=c%3==1?v.a:v.b;
    const Vec& keep=c%3==1?v.b:v.a;
    Vec& dst=c%3==1?w.a:w.b;
    Vec& other=c%3==1?w.b:w.a;
    C h=units/3;
    U z0=9*SQ/(3*U(v.zero));
    run([&](C lo,C hi){
        C j=(lo+c/3)%units;
        for(C i=lo;i<hi;i++){
            U odd=z0;
            if(i%3){
                const Vec& t=i%3==1?v.a:v.b;
                C l=i/3;
                odd=9*SQ/(U(t[l])+t[l+h]+t[l+2*h]);
            }
            dst[j]=rounded(2*S+SQ/change[j]+odd);
            other[i]=rounded(2*S+SQ/keep[i]);
            if(++j==units)j=0;
        }
    });
    w.zero=rounded(2*S+SQ/v.zero);
    std::swap(v,w);
}
static void report(C k,C multiplier,const Pair& v,const Pair& numer,std::ofstream& out){
    U total=U(units)*v.zero,min_v=v.zero,max_v=v.zero,peak=1;
    W q=W(units)*v.zero,sq=units;
    C mod=3*units;
    // numer is indexed by 2^depth r. Look up v at 2^k r.
    // Use a streaming loop over v for each class separately.
    C inv=1;
    for(C j=depth;j<k;j++)inv=(inv%2?inv+mod:inv)/2;
    check(U(multiplier)*inv%mod==1);
    for(C d=1;d<=2;d++){
        C i0=U(inv)*d%mod,j=i0/3;
        const Vec& w=(i0%3==1?numer.a:numer.b);
        const Vec& p=d==1?v.a:v.b;
        C stride=inv%units;
        for(C i=0;i<units;i++){
            U z=p[i],r=w[j];
            min_v=std::min(min_v,z);max_v=std::max(max_v,z);peak=std::max(peak,r);
            total+=z;q+=W(z)*r*r;sq+=W(r)*r;
            j+=stride;if(j>=units)j-=units;
        }
    }
    check(min_v>0&&max_v<=S);
    out<<depth<<','<<k<<','<<min_v<<','<<max_v<<','<<total<<','<<peak<<','<<decimal(sq)<<','<<decimal(q)<<'\n';
    out.flush();check(bool(out));
}
int main(int argc,char** argv){
    check(argc==5);
    depth=std::stoul(argv[1]);
    C K=std::stoul(argv[2]);
    workers=std::stoul(argv[3]);
    check(2<=depth&&depth<=19&&K>depth&&K<=4096&&workers>=1&&workers<=24);
    units=1;
    for(C j=1;j<depth;j++)units*=3;
    C mod=3*units;
    std::ofstream out(argv[4],std::ios::binary);check(bool(out));
    out<<"m,k,min_u,max_u,sum_u,max_f,square_f,weighted\n";
    auto start=std::chrono::steady_clock::now();
    Pair numer(1),w,v{C(S)};
    C c=1;
    for(C j=0;j<depth;j++){exact_row(numer,w,c);c=2*c%mod;}
    c=2;C mul=1;
    for(C k=2;k<=K;k++){
        next(v,w,c);
        c=2*c%mod;
        if(k>depth)mul=2*mul%mod;
        if(k>depth&&(k==K||k%64==0||k==depth+1)){
            report(k,mul,v,numer,out);
            std::cerr<<"harmonic "<<depth<<' '<<k<<" in "
                     <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" s\n";
        }
    }
    out.close();check(!out.fail());
}
