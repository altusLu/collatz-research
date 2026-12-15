// Exact primitive fourth Fourier mass over four coprime rings.
// clang++ -O3 -std=c++17 -pthread primitive.cpp -o primitive
// primitive BASE DEPTH PER_THOUSAND THREADS OUTPUT.csv
#include <algorithm>
#include <array>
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
constexpr U S=U(1)<<53;
constexpr U moduli[]={4510887035384365057ULL,4432888988663021569ULL,
                      4367890616395235329ULL,3886902661613617153ULL};
constexpr U bases[]={5,26,17,5};
static unsigned threads;
static void check(bool ok){if(!ok)throw std::runtime_error("primitive check");}

template<class F>
static void run(U n,const F& f){
    unsigned count=n>=32768?threads:1;
    if(count==1){f(0,n,0);return;}
    std::vector<std::thread> pool;
    for(unsigned k=0;k<count;k++)pool.emplace_back([&,k]{
        f(n*k/count,n*(k+1)/count,k);
    });
    for(auto& t:pool)t.join();
}

struct Ring{
    U p,inv,one,square;
    explicit Ring(U prime):p(prime),inv(1){
        check(p<(U(1)<<62) && (p&1));
        for(int i=0;i<6;i++)inv*=2-p*inv;
        check(p*inv==1);inv=0-inv;
        one=(0-p)%p;
        square=one;
        for(int i=0;i<64;i++)square=add(square,square);
        check(mul(square,1)==one && mul(one,1)==1);
    }
    U mul(U a,U b)const{
        W v=W(a)*b;
        U m=U(v)*inv;
        U x=U((v+W(m)*p)>>64);
        return x>=p?x-p:x;
    }
    U add(U a,U b)const{U v=a+b;return v>=p?v-p:v;}
    U sub(U a,U b)const{return a>=b?a-b:a+p-b;}
    U power(U a,U k)const{
        U v=one;
        for(;k;k>>=1,a=mul(a,a))if(k&1)v=mul(v,a);
        return v;
    }
};

static std::vector<U> binary(unsigned h,U a){
    std::vector<U> values(h+1,S);
    for(unsigned j=0;j<=h;j++){
        for(unsigned i=0;i<h;i++)
            values[j]=values[j]*(i<j?a:1000-a)/1000;
    }
    std::vector<U> v(U(1)<<h);
    run(v.size(),[&](U lo,U hi,unsigned){
        for(U x=lo;x<hi;x++){
            U y=x;
            unsigned r=0;
            for(unsigned i=0;i<h;i++){
                r+=unsigned(y&1);y=(y&1)?(3*y+1)/2:y/2;
            }
            v[x]=values[r];
        }
    });
    return v;
}

static std::vector<U> ternary(unsigned h,U a){
    std::vector<U> prev(1,S);
    for(unsigned j=1;j<=h;j++){
        const U n=3*prev.size();
        std::vector<U> v(n,0);
        for(U pass=0;pass<2+120/n;pass++){
            U y=1,w=v[1];
            for(U k=0;k<2*n/3;k++){
                U x=(y+(y&1)*n)/2;
                U t=(y%3==1)?prev[y/3]:0;
                w=((1000-a)*w+a*t)/1000;
                v[x]=w;y=x;
            }
            check(y==1);
        }
        // This inequality, not the number of sweeps, certifies the lower mass.
        for(U x=0;x<n;x++){
            U y=(2*x)%n;
            U t=y%3==1?prev[y/3]:0;
            check(v[x]<=S && 1000*v[x]<=(1000-a)*v[y]+a*t);
        }
        prev.swap(v);
    }
    return prev;
}

// Decimation in frequency, first digit nonzero. The surviving frequencies
// are in reversed base-q order, so negation is a reversal of this array.
template<unsigned Q>
static U transform(const std::vector<U>& v,const Ring& d,U base){
    const U n=v.size(),count=(Q-1)*(n/Q);
    check((d.p-1)%n==0 && n%Q==0 && !(count&1));
    U root=d.power(d.mul(base,d.square),(d.p-1)/n);
    U z=d.power(root,n/Q);
    check(d.power(root,n)==d.one);
    if constexpr(Q==2)check(d.add(z,d.one)==0);
    else check(d.add(d.add(z,d.mul(z,z)),d.one)==0);
    std::vector<U> work(count);
    for(U m=n;m>1;m/=Q){
        const bool first=m==n;
        U b=m/Q;
        U blocks=first?1:count/m;
        run(blocks*b,[&](U lo,U hi,unsigned){
            U tw=d.power(root,lo%b);
            U j=lo%b;
            U begin=(lo/b)*m;
            for(U t=lo;t<hi;t++){
                U i=begin+j;
                U x=first?d.mul(v[i],d.square):work[i];
                U y=first?d.mul(v[i+b],d.square):work[i+b];
                U out=first?i:i+b;
                if constexpr(Q==2){
                    if(!first)work[i]=d.add(x,y);
                    work[out]=d.mul(tw,d.sub(x,y));
                }else{
                    U c=first?d.mul(v[i+2*b],d.square):work[i+2*b];
                    U p=d.sub(x,c),q=d.sub(y,c),f=d.mul(z,q);
                    if(!first)work[i]=d.add(x,d.add(y,c));
                    work[out]=d.mul(tw,d.add(p,f));
                    work[out+b]=d.mul(d.mul(tw,tw),d.sub(d.sub(p,q),f));
                }
                if(++j==b){j=0;begin+=m;tw=d.one;}
                else tw=d.mul(tw,root);
            }
        });
        root=d.power(root,Q);
    }
    std::array<U,16> sums{};
    run(count/2,[&](U lo,U hi,unsigned k){
        U s=0;
        for(U i=lo;i<hi;i++){
            U t=d.mul(work[i],work[count-1-i]);
            s=d.add(s,d.mul(t,t));
        }
        sums[k]=d.add(s,s);
    });
    U out=0;
    for(U x:sums)out=d.add(out,x);
    return d.mul(out,1);
}

int main(int argc,char**argv){
    check(argc==6);
    unsigned q=std::stoul(argv[1]), h=std::stoul(argv[2]);
    U a=std::stoul(argv[3]);
    threads=std::stoul(argv[4]);
    check((q==2 || q==3) && h>=2 && h<=(q==2?25:18));
    check(a>=500 && a<=750 && threads>=1 && threads<=16);
    auto start=std::chrono::steady_clock::now();
    auto secs=[&]{return std::chrono::duration<double>(
                        std::chrono::steady_clock::now()-start).count();};
    auto v=q==2?binary(h,a):ternary(h,a);
    U total=0;
    for(auto x:v){check(x<=S && total<=S-x);total+=x;}
    std::cerr<<q<<"^"<<h<<" lower vector "<<total<<" at "<<secs()<<" s\n";
    std::ofstream f(argv[5],std::ios::binary);check(bool(f));
    f<<"q,h,a,total,ring,base,mass\n";
    for(int i=0;i<4;i++){
        Ring d(moduli[i]);
        U value=q==2?transform<2>(v,d,bases[i]):transform<3>(v,d,bases[i]);
        f<<q<<','<<h<<','<<a<<','<<total<<','<<moduli[i]<<','<<bases[i]<<','<<value<<'\n';
        f.flush();check(bool(f));
        std::cerr<<i<<" mod "<<d.p<<" mass "<<value<<" at "<<secs()<<" s\n";
    }
    f.close();check(!f.fail());
}
