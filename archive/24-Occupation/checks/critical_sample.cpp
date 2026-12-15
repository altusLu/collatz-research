// Exact dyadic samples of (884) and (889), with the *actual* speed test.
// clang++ -O3 -std=c++17 -pthread critical_sample.cpp -o critical_sample
// critical_sample TOP_BITS THREADS output.csv
#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <chrono>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr int BASE=16,J=12,NMAX=40;
constexpr unsigned SMALL=1u<<BASE;
constexpr U ONE=U(1)<<32,SLOPE=2688652168ULL;
// floor(2^(60-j/128)), j=0,...,20. Independently checked with integer powers.
constexpr U threshold[]={
1152921504606846976ULL,1146695063803852932ULL,1140502249370840087ULL,
1134342879706024388ULL,1128216774188376115ULL,1122123753172323239ULL,
1116063637982483387ULL,1110036250908424262ULL,1104041415199452354ULL,
1098078955059429797ULL,1092148695641619219ULL,1086250463043556432ULL,
1080384084301950812ULL,1074549387387613221ULL,1068746201200411320ULL,
1062974355564252125ULL,1057233681222091666ULL,1051524009830971589ULL,
1045845173957082566ULL,1040197007070854370ULL,1034579343542072458ULL};
static inline void check(bool p){if(!p)throw std::runtime_error("critical sample range failure");}
static inline W next(W x){return (x&1)?(3*x+1)/2:x/2;}
static inline int bits(W x){
    return x>>64?128-__builtin_clzll(U(x>>64)):64-__builtin_clzll(U(x));
}
struct Block{
    U need;
    int mul,off,low,delta,odd;
};
struct End{
    int len=0,sum=0,low=0,lag=0,first=0;
    bool active=false;
};
static Block jump[1<<J];
static End small[SMALL+1];
struct Movement{W x;int j,s;};
struct Start{unsigned x;int s;U end,mul;};
static void build_jumps(){
    for(int p=0;p<(1<<J);p++){
        W y=p;
        int s=0,a=0,mul=1,lo=0;
        U need=0;
        for(int j=1;j<=J;j++){
            if(y&1){++a;mul*=3;}
            s+=2*int(y&1)-1;
            y=next(y);
            lo=std::min(lo,s);
            if(U(j)*SLOPE>a*ONE)need=std::max(need,U(j)*SLOPE-a*ONE);
        }
        jump[p]={need,mul,int(y),lo,s,a};
    }
}
static inline W apply(const Block& b,W x){
    check(x<(W(1)<<104));
    return (x>>J)*b.mul+b.off;
}
static int below(unsigned x,int limit){
    W y=x;
    for(int j=1;j<=limit;j++){
        y=next(y);
        W q=W(x)*threshold[j],p=y<<60;
        if(p<=q)return j;
        check(p>=q+x);
    }
    return 0;
}
static Movement balance(W x){
    int s=0,j=0;
    do{
        check(++j<3000 && x<(W(1)<<104));
        s+=2*int(x&1)-1;
        x=next(x);
    }while(s>0);
    return {x,j,s};
}
static void base_table(){
    for(unsigned x=2;x<=SMALL;x++){
        auto& a=small[x];
        W y=x;
        int lo=1;
        while(y!=1){
            a.sum+=2*int(y&1)-1;
            y=next(y);
            check(++a.len<2000 && y<(W(1)<<104));
            lo=std::min(lo,a.sum);
        }
        a.active=lo>0;
        a.low=std::min(0,lo);
        int n=bits(x-1);
        int h=below(x,n+n/5);
        if(!h && a.active)continue;
        Movement m;
        if(!h)m=balance(x);
        else{
            y=x;int s=0;
            for(int j=0;j<h;j++){s+=2*int(y&1)-1;y=next(y);}
            m={y,h,s};
        }
        check(m.x<x);
        a.lag=m.j+small[U(m.x)].lag;
        a.first=m.s+small[U(m.x)].first;
    }
}
// Nonzero s and j mean we already verified a strictly positive prefix.
static inline bool is_positive(W x,int& j,int& s){
    while(x>SMALL){
        const auto& b=jump[U(x)&4095];
        // At the beginning of an empty prefix the zero at time 0 is allowed.
        if(!j){
            if(!(x&1))return false;
            x=next(x);j=1;s=1;
            continue;
        }
        if(s+b.low<=0)return false;
        s+=b.delta;j+=J;
        check(j<3000);
        x=apply(b,x);
    }
    const auto& a=small[U(x)];
    if((!j && !a.active) || (j && s+a.low<=0))return false;
    j+=a.len;s+=a.sum;
    return true;
}
static Movement stop(W x){
    int n=bits(x-1),limit=n+n/5;
    check(n<=104 && limit<=128);
    int j=0,s=0;
    U margin=0;
    W y=x;
    while(j<limit){
        const auto& b=jump[U(y)&4095];
        if(j+J<=limit && margin>b.need){
            margin=margin+ONE*b.odd-SLOPE*J;
            s+=b.delta;j+=J;y=apply(b,y);
        }else{
            for(int z=0;z<J && j<limit;z++){
                ++j;
                s+=2*int(y&1)-1;
                if(y&1)margin+=ONE;
                check(y<(W(1)<<104));
                y=next(y);
                if(margin<=SLOPE)return {y,j,s};
                margin-=SLOPE;
            }
        }
    }
    int t=0,l=0;
    if(is_positive(x,t,l))return {x,0,0};
    return balance(x);
}
static inline Movement gate(W x){
    int s=0,j=0;
    while(x>SMALL){
        Movement m=stop(x);
        if(!m.j)return {x,j,s};
        check(m.x<x);
        x=m.x;s+=m.s;j+=m.j;
    }
    return {0,j+small[U(x)].lag,s+small[U(x)].first};
}
struct Counts{
    U active=0,selected=0,late=0,main=0,at_gate=0,unresolved=0,early=0;
    U sumH=0,sumV=0,sumR=0,sumT=0;
    void observe(W x,int h,int v,int l){
        auto m=gate(x);
        int t=m.j,r=m.s;
        check(0<=r && r<=v && t<=h && v>0 && h<3000);
        active++;sumH+=h;sumV+=v;sumT+=t;sumR+=r;
        at_gate+=(t==0);
        if(r<=l){
            ++selected;
            if(v>l)++late;
            else ++main;
            if(t<h)++unresolved;
        }
        early+=(v<=l);
    }
    void merge(const Counts& a){
        active+=a.active;selected+=a.selected;late+=a.late;
        main+=a.main;at_gate+=a.at_gate;unresolved+=a.unresolved;early+=a.early;
        sumH+=a.sumH;sumV+=a.sumV;sumR+=a.sumR;sumT+=a.sumT;
    }
};
int main(int argc,char** argv){
    check(argc==4);
    int bits_top=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(19<=bits_top && bits_top<=NMAX && 1<=threads && threads<=16);
    auto start=std::chrono::steady_clock::now();
    build_jumps();base_table();
    constexpr int lowbits=18;
    std::vector<Start> seeds;
    for(unsigned x=1;x<(1u<<lowbits);x+=4){
        unsigned r=x+2;
        W y=r;int s=0,a=0;U mul=1;
        for(int j=1;j<=lowbits;j++){
            if(y&1){++a;mul*=3;}
            s+=2*int(y&1)-1;
            if(s<=0)break;
            y=next(y);
        }
        if(s>0){check(2*a-lowbits==s);seeds.push_back({r,s,U(y),mul});}
    }
    check(seeds.size()==24310);
    std::ofstream file(argv[3],std::ios::binary);check(bool(file));
    file<<"N,L,active,selected,late,main,at_gate,unresolved,early,sum_H,sum_V,sum_r,sum_tau\n";
    for(int N=8;N<bits_top;N++){
        int L=0;
        while((L+1)*(L+1)<=5*N)++L;
        Counts total;
        if(N<lowbits){
            for(U x=(U(1)<<N)+3;x<(U(1)<<(N+1));x+=4){
                int j=0,s=0;
                if(is_positive(x,j,s))total.observe(x,j,s,L);
            }
        }else{
            std::atomic<std::size_t> id{0};
            std::vector<Counts> local(threads);
            std::vector<std::thread> pool;
            for(int t=0;t<threads;t++)pool.emplace_back([&,t](){
                Counts c;
                for(;;){
                    auto i=id.fetch_add(1,std::memory_order_relaxed);
                    if(i>=seeds.size())break;
                    const auto& z=seeds[i];
                    U q0=U(1)<<(N-lowbits);
                    for(U q=q0;q<2*q0;q++){
                        int j=lowbits,s=z.s;
                        W y=z.end+W(q)*z.mul;
                        if(is_positive(y,j,s))c.observe((q<<lowbits)+z.x,j,s,L);
                    }
                }
                local[t]=c;
            });
            for(auto& thread:pool)thread.join();
            for(const auto& c:local)total.merge(c);
        }
        check(total.active<(U(1)<<N) && total.main==total.early && total.main+total.late==total.selected);
        file<<N<<','<<L<<','<<total.active<<','<<total.selected<<','<<total.late
            <<','<<total.main<<','<<total.at_gate<<','<<total.unresolved<<','<<total.early
            <<','<<total.sumH<<','<<total.sumV<<','<<total.sumR<<','<<total.sumT<<'\n';
        file.flush();
        std::cerr<<N<<' '<<total.active<<" active, "
            <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
    }
    file.close();check(!file.fail());
}
