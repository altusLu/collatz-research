// Read consecutive balanced rows. All starting points below (4/3)^k.
// clang++ -std=c++17 -O3 -pthread middle_count.cpp -o middle_count
// middle_count K_MAX THREADS FILE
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
constexpr int SIDE=82, BLOCK=12;
constexpr U ends[]={
    0,1,1,2,3,4,5,7,
    9,13,17,23,31,42,56,74,
    99,133,177,236,315,420,560,747,
    996,1328,1771,2362,3149,4199,5599,7466,
    9954,13273,17697,23596,31462,41950,55933,74577,
    99437,132583,176777,235703,314271,419028,558704,744938,
    993251,1324335,1765780,2354374,3139166,4185554,5580739,7440986,
    9921315,13228420,17637893,23517191,31356255,41808340,55744454,74325939,
    99101252,132135003,176180004,234906672,313208896,417611861,556815815,742421087,
    989894783,1319859711,1759812949,2346417265,3128556353,4171408471,5561877962,7415837283,
    9887783044,13183710726
};
static void check(bool ok){ if(!ok)throw std::runtime_error("middle_count check"); }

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
constexpr U S=U(1)<<58;
struct Row {
    U total=0,hit=0,to1=0,weight=0,other=0,first=0,last=0,wide=0;
    void add(U x,U w,U y){
        if(!first)first=x;
        last=x;
        ++hit;
        weight+=w;
        if(y==1)++to1;
        else if(y!=2)++other;
    }
    void include(const Row& r) {
        total+=r.total;hit+=r.hit;to1+=r.to1;weight+=r.weight;
        other+=r.other;wide+=r.wide;
        if(r.first && (!first || first>r.first))first=r.first;
        last=std::max(last,r.last);
    }
};
using Rows=std::array<Row,SIDE>;
static inline void simple(W& z,int& a){
    if(z&1) {
        check(z<(W(1)<<124));
        z=3*z+1;
        ++a;
    }
    z>>=1;
}
static inline void trace(U x,int low,int high,Rows& out) {
    U w=S/x;
    out[low].total+=w;
    int a=0,k=2*low;
    U y=x;
    while(k && y<(U(1)<<55)){
        int l=std::min(k,BLOCK);
        const auto& r=tab[l][y&((1u<<l)-1)];
        k-=l;a+=r.odds;
        if(a>high)return;
        y=(y>>l)*r.slope+r.base;
        if(y<=2){a+=k/2;k=0;break;}
    }
    if(k)++out[low].wide;
    W z=y;
    while(k--){simple(z,a);if(a>high)return;}
    for(int j=low;j<=high;++j){
        if(a>high)return;
        if(a==j)out[j].add(x,w,z>2?U(3):U(z));
        if(j<high){simple(z,a);simple(z,a);}
    }
}
int main(int argc,char**argv){
    check(argc==4);
    int top=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(1<=top && top<SIDE && 1<=threads && threads<=16);
    init();
    auto start=std::chrono::steady_clock::now();
    std::vector<std::thread> work;
    std::vector<Rows> parts(threads);
    for(int j=0;j<threads;j++)work.emplace_back([&,j]{
        Rows rows{};
        for(int i=1;i<=top;i++){
            U step=ends[i]-ends[i-1];
            U lo=ends[i-1]+step*j/threads;
            U hi=ends[i-1]+step*(j+1)/threads;
            for(U x=lo+1;x<=hi;x++)trace(x,i,top,rows);
        }
        parts[j]=rows;
    });
    for(auto& w:work)w.join();
    std::ofstream f(argv[3],std::ios::binary);
    f<<"k,end,harmonic,count,weight,to1,other,first,last,wide\n";
    U partial=0;
    for(int i=1;i<=top;i++){
        Row r;
        for(auto& rows:parts)r.include(rows[i]);
        partial+=r.total;
        check(r.to1+r.other<=r.hit && r.hit<=ends[i] && r.weight<=partial);
        f<<i<<','<<ends[i]<<','<<partial<<','<<r.hit<<','<<r.weight<<','<<r.to1
         <<','<<r.other<<','<<r.first<<','<<r.last<<','<<r.wide<<'\n';
    }
    f.close();check(!f.fail());
    std::cerr<<"k="<<top<<" through "<<ends[top]<<" in "
     <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" s\n";
}
