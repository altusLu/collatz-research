// One exact odd count. Each positive source contributes at most once.
// clang++ -std=c++17 -O3 -pthread middle.cpp -o middle
// middle N_MAX THREADS FILE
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
constexpr int SIDE=19, BLOCK=12;
constexpr U ends[]={0,2,12,79,798,13288,377551,18540700,1585620038,237306793071ULL};
static void check(bool ok){ if(!ok)throw std::runtime_error("middle check"); }

struct Jump { unsigned slope,base,odds; };
static Jump tab[BLOCK+1][1<<BLOCK];
static void init(){
    for(int k=1;k<=BLOCK;k++)for(unsigned r=0;r<(1u<<k);r++){
        unsigned x=r,p=1,a=0;
        for(int i=0;i<k;i++){
            if(x&1){x=3*x+1;p*=3;++a;}
            x>>=1;
        }
        check(x<=p && p<=531441);
        tab[k][r]={p,x,a};
    }
}
struct Row {
    U count=0,first=0,last=0;
    W mass=0;
    void add(U x){
        if(!first)first=x;
        last=x;++count;
        U v=U(1)<<61;
        mass+=(W(v/x)<<20)+((v%x)<<20)/x;
    }
    void include(const Row& r) {
        count+=r.count;mass+=r.mass;
        if(r.first && (!first || first>r.first))first=r.first;
        last=std::max(last,r.last);
    }
};
using Rows=std::array<Row,SIDE>;
struct Counts {
    Rows hits{};
    U main=0,over=0,shortage=0,large=0,wide=0;
    void join(const Counts& q){
        for(int i=0;i<SIDE;i++)hits[i].include(q.hits[i]);
        main+=q.main;over+=q.over;shortage+=q.shortage;large+=q.large;wide+=q.wide;
    }
};
static void trace(U x,int m,Counts& o) {
    const unsigned want=unsigned(m*m);
    unsigned a=0,k=2*want;
    U y=x;
    do {
        unsigned l=std::min(k,unsigned(BLOCK));
        const auto& r=tab[l][y&((1u<<l)-1)];
        k-=l;a+=r.odds;
        if(a>want){++o.over;return;}
        if(a+k<want){++o.shortage;return;}
        if(y>=(U(1)<<55)){
            ++o.wide;
            W z=W(y>>l)*r.slope+r.base;
            // The exceptional case is intentionally scalar, including all remaining steps.
            while(k) {
                if(z&1){++a;z=3*z+1;}
                z>>=1;--k;
                if(a>want){++o.over;return;}
            }
            if(a!=want){++o.shortage;return;}
            if(z>2u*unsigned(m)){++o.large;return;}
            y=U(z);
        } else y=(y>>l)*r.slope+r.base;
        if(y<=2){++o.main;return;}
    } while(k);
    check(a==want);
    if(y>2u*unsigned(m))++o.large;
    else o.hits[y].add(x);
}
static std::string decimal(W v){
    std::string out;
    do{out+=char('0'+v%10);v/=10;}while(v);
    std::reverse(out.begin(),out.end());return out;
}
int main(int argc,char**argv) {
    check(argc==4);
    int to=std::stoi(argv[1]),t=std::stoi(argv[2]);
    check(to>=3 && to<=9 && t>0 && t<=16);
    std::ofstream file(argv[3],std::ios::binary);
    file<<"n,y,count,lower,first,last,main,over,shortage,large,wide\n";
    init();
    auto start=std::chrono::steady_clock::now();
    for(int m=3;m<=to;m++) {
        std::vector<std::thread> work;
        std::vector<Counts> counts(t);
        for(int i=0;i<t;i++)work.emplace_back([&,i]{
            Counts slot;
            U low=ends[m]*i/t,high=ends[m]*(i+1)/t;
            for(U x=low+1;x<=high;x++)trace(x,m,slot);
            counts[i]=slot;
        });
        for(auto &z:work)z.join();
        Counts o;
        for(const Counts& v:counts)o.join(v);
        U total=o.main+o.over+o.shortage+o.large;
        for(int y=3;y<=2*m;y++){
            auto r=o.hits[y];
            file<<m<<','<<y<<','<<r.count<<','<<decimal(r.mass)<<','<<r.first<<','<<r.last;
            if(y==3)file<<','<<o.main<<','<<o.over<<','<<o.shortage<<','<<o.large<<','<<o.wide;
            else file<<",0,0,0,0,0";
            file<<'\n';total+=r.count;
        }
        check(total==ends[m]);
        file.flush();check(bool(file));
        std::cerr<<m<<" through "<<total<<" in "
          <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" s\n";
    }
    file.close();check(bool(file));
}
