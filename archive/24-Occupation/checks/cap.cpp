// Cumulative odd-count columns on ternary residues with dyadic upper rounding.
// No machine floating point is used for the bounds.
// clang++ -O3 -std=c++17 -pthread cap.cpp -o cap
// cap TRITS SOURCE_BITS INNER_BITS THREADS OUTPUT.csv
#include <algorithm>
#include <atomic>
#include <chrono>
#include <condition_variable>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <mutex>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
using C=std::uint16_t;
using Vec=std::vector<C>;
constexpr unsigned N=126, A=70, Q=256, S=47, MAXC=Q*2*N;
constexpr U F=U(1)<<60, ROOT=1156047391917129430ULL;
static void check(bool ok){if(!ok) throw std::runtime_error("cap check failed");}
static std::string show(W n){
    std::string s;
    do{s+=char('0'+n%10);n/=10;}while(n);
    std::reverse(s.begin(),s.end());return s;
}
static U lower[Q],upper[Q];
static C addA[MAXC+1],addB[MAXC+1];
static U ceil_shift(U u,unsigned s){
    if(s>=64)return u!=0;
    return (u>>s)+((u&((U(1)<<s)-1))!=0);
}
static W power_up(unsigned c,int bias){
    int e=int(c/Q)+bias-60;
    U u=upper[c%Q];
    if(e<0)return ceil_shift(u,unsigned(-e));
    check(e<66);
    return W(u)<<e;
}
static void codes(){
    lower[0]=upper[0]=F;
    for(unsigned j=1;j<Q;j++){
        lower[j]=U((W(lower[j-1])*ROOT)>>60);
        upper[j]=U((W(upper[j-1])*(ROOT+1)+F-1)>>60);
    }
    auto find=[](U goal){
        unsigned h=0;
        while((lower[h%Q]<<(h/Q))<goal)h++;
        check(h<=2*Q);return C(h);
    };
    for(unsigned d=0;d<=MAXC;d++){
        U v=ceil_shift(upper[(Q-d%Q)%Q],(d+Q-1)/Q);
        addA[d]=find(F+3*v);addB[d]=find(3*F+v);
    }
}
static inline void merge(C& a,C b){
    // a,b <= 2*Q*(t-1), and every addend in the log scale is at most 2*Q.
    a=C(a>=b?a+addA[a-b]:b+addB[b-a]);
}
static U ceildiv(W v,U d){
    check(d && d<(U(1)<<34) && v<(W(1)<<96));
    if(v<(W(1)<<92)){
        U z=U(v>>28),r=((z%d)<<28)+(U(v)&((1u<<28)-1));
        check((z/d)<(U(1)<<35));
        return ((z/d)<<28)+r/d+(r%d!=0);
    }
    U z=U(v>>32),r=((z%d)<<16)+std::uint16_t(v>>16);
    U t=((r%d)<<16)+std::uint16_t(v);
    check((z/d)<(U(1)<<31));
    return ((z/d)<<32)+((r/d)<<16)+t/d+(t%d!=0);
}
static unsigned mod, power[N+1], size_a[A+1], stride_a[A+1];
static W p3[A+2];
static Vec row[A+1];
static inline C at(unsigned a,unsigned v){
    if(!a || v%3==0)return 0;
    unsigned z=v%size_a[a];
    return row[a][(z%3==1?0:stride_a[a])+z/3];
}
static unsigned trits,workers,L,H,R;
static void build(){
    codes();
    p3[0]=1;
    for(unsigned j=1;j<=A+1;j++)p3[j]=p3[j-1]*3;
    mod=unsigned(p3[trits]);power[0]=1;
    for(unsigned j=1;j<=N;j++)power[j]=2*power[j-1]%mod;
    size_a[0]=1;
    for(unsigned a=1;a<=A;a++){
        unsigned size=unsigned(p3[std::min(a,trits)]);
        size_a[a]=size;stride_a[a]=size/3;
        row[a].resize(2*(size/3));
    }
}
// q is 2^t times the end residue.  Only q == 2^(t-1) mod 3 changes.
static void small(unsigned t,unsigned a){
    unsigned m=size_a[a],u=m/3;
    auto& v=row[a];
    unsigned c=power[t-1]%m,o=(c%3-1)*u;
    for(unsigned i=0;i<u;i++){
        unsigned r=(i+c/3)%u;
        C e=t==a?at(a-1,3*r+c%3):v[r+o];
        merge(e,at(a-1,i));v[r+o]=e;
        if(t==a)v[r+u-o]=at(a-1,3*r+3-c%3);
    }
}
static void patch(unsigned t,unsigned a,unsigned id){
    const unsigned u=mod/3,h=u/3,c=power[t-1];
    C* dst=row[a].data()+((c%3)-1)*u;
    const C* one=row[a-1].data();const C* two=one+u;
    const unsigned l=unsigned(U(h)*id/workers),end=unsigned(U(h)*(id+1)/workers);
    unsigned j=(3*l+c/3)%u;
    for(unsigned i=l;i<end;i++){
        C b=std::max({one[i],one[i+h],one[i+2*h]});
        C d=std::max({two[i],two[i+h],two[i+2*h]});
        if(j+3<=u){
            merge(dst[j],0);merge(dst[j+1],b);merge(dst[j+2],d);
            j+=3;if(j==u)j=0;
        }else{
            merge(dst[j],0);merge(dst[(j+1)%u],b);merge(dst[(j+2)%u],d);j-=u-3;
        }
    }
}

static std::mutex gate;
static std::condition_variable start_cv,done_cv;
static unsigned done=0,epoch=0,current_a=0,current_t=0;
static void thread_main(unsigned id){
    unsigned it=0;
    while(true){
        std::unique_lock<std::mutex> lock(gate);
        start_cv.wait(lock,[&](){return epoch>it;});
        ++it;unsigned a=current_a,t=current_t;
        lock.unlock();
        if(!t)return;
        patch(t,a,id);
        lock.lock();
        if(++done==workers-1)done_cv.notify_one();
    }
}
static void advance(unsigned t){
    for(unsigned a=std::min(t,A);a>trits;a--){
        if(t==a)row[a]=row[a-1];
        if(workers==1){patch(t,a,0);continue;}
        std::unique_lock<std::mutex> lock(gate);
        current_a=a;current_t=t;done=0;++epoch;
        lock.unlock();start_cv.notify_all();
        patch(t,a,0);
        lock.lock();done_cv.wait(lock,[](){return done==workers-1;});
    }
    for(unsigned a=std::min(t,trits);a;a--)small(t,a);
}
static std::vector<U> v,next_v;
static U threshold(unsigned t,unsigned a){
    W z=p3[a];
    if(t>=L)z>>=t-L;
    else{
        if(z>=(W(1)<<50))return U(1)<<50;
        z<<=L-t;
    }
    return U(std::min(z,W(1)<<50));
}
static void collect(unsigned t,std::ofstream& out){
    for(unsigned h=1;h<H;h++){
        U peak=0;W mass=0,sq=0;
        for(unsigned y=std::max(3u,1u<<h);y<(2u<<h);y++){
            U z=v[y];peak=std::max(z,peak);
            check(z<(U(1)<<53));
            mass+=z;sq+=W(z)*z;
        }
        out<<"low,"<<t<<','<<h<<','<<show(mass)<<','<<show(sq)<<','<<peak<<'\n';
    }
}
// The positive last-piece bound of (1034), beta=89/64.  Units of 1/256.
// At step t, v[q] uses q = 2^t y mod 3^m; division by three has three lifts.
static void branch(std::ofstream& f){
    const unsigned u=mod/3;
    std::vector<U> w(mod,256), a(u);
    U peak=256;
    for(unsigned t=1;t<=86;t++){
        const unsigned c=power[t-1],j0=c/3;
        unsigned q=j0;
        U mx=0;
        // Read the previous values from immutable storage.
        for(unsigned j=0;j<u;j++)a[j]=std::max({w[j],w[j+u],w[j+2*u]});
        for(unsigned j=0;j<u;j++){
            U& val=w[q*3+c%3];
            W sum=W(val)+((W(89)*a[j]+63)>>6);
            check(sum<(W(1)<<64));
            val=U(sum);
            mx=std::max(mx,val);
            if(++q==u)q=0;
        }
        peak=std::max(peak,mx);
        f<<"branch,"<<t<<','<<trits<<",0,0,"<<peak<<'\n';
    }
}
static void boundary(unsigned t){
    if(t+H+1<=L)return;
    for(unsigned y=3;y<R;y++){
        U z=v[2*y];
        if(y%3==2)z+=v[(2*y-1)/3];
        check(z<(U(1)<<56));next_v[y]=z;
    }
    unsigned a=0,s=power[t],q=U(s)*R%mod;
    U prec=threshold(t,0);
    for(unsigned y=R;y<2*R;y++){
        while(a<A && threshold(t,a+1)<y)a++;
        check(a<t && threshold(t,a+1)>=y);
        if(y<=prec){next_v[y]=0;}
        else{
            unsigned code=at(a,q);
            W w=power_up(code,int(S)-int(t));
            check(w<(W(1)<<88));
            next_v[y]=ceildiv(101*w,U(100)*y);
        }
        q+=s;if(q>=mod)q-=mod;
    }
    v.swap(next_v);
}
int main(int argc,char** argv){
    check(argc==6);
    trits=std::stoul(argv[1]);L=std::stoul(argv[2]);H=std::stoul(argv[3]);
    workers=std::stoul(argv[4]);
    // The one tiny run is only for testing the recurrence, not the 101/100 bound.
    check((L>=43 && L<=46 && H>=22 && H<=26) ||
          (trits==6 && L==43 && H==8));
    R=1u<<H;v.resize(2*R);next_v.resize(2*R);
    check(trits>=6 && trits<=17 && workers>=1 && workers<=20);
    std::ofstream f(argv[5],std::ios::binary);check(bool(f));
    f<<"part,t,index,mass,sq,peak\n";
    auto begin=std::chrono::steady_clock::now();
    auto secs=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();};
    build();
    std::vector<std::thread> pool;
    for(unsigned j=1;j<workers;j++)pool.emplace_back(thread_main,j);
    for(unsigned t=1;t<=N;t++){
        advance(t);
        boundary(t);
        if(t>=72)collect(t,f);
        if(t%10==0||t==N){std::cerr<<"cap "<<trits<<" at "<<t<<" steps after "<<secs()<<" s\n";f.flush();}
    }
    if(workers>1){
        std::unique_lock<std::mutex> lock(gate);current_t=0;++epoch;lock.unlock();start_cv.notify_all();
        for(auto& th:pool)th.join();
    }
    for(auto& a:row)Vec().swap(a);
    branch(f);
    f.close();check(!f.fail());
}
