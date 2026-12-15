// Equal-time, unfiltered integer census for (924), (932) and (936).
// clang++ -std=c++17 -O3 -pthread shell.cpp -o shell
// shell MAX_M THREADS OUTPUT.csv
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
constexpr int J=12,K=18,MAX_M=9;
constexpr unsigned CUT=1u<<18,MOD=262139u;
constexpr U SCALE=U(1)<<62;
static inline void check(bool p){if(!p)throw std::runtime_error("shell range failure");}
static std::string dec(W v){
    std::string s;do{s.push_back(char('0'+v%10));v/=10;}while(v);
    std::reverse(s.begin(),s.end());return s;
}
static inline W step(W x){return (x&1)?(3*x+1)/2:x/2;}
struct Interval{U lo,two,three,nine,f;};
static Interval ranges[]={
{0,0,0,0,0},
{1ULL,2ULL,4ULL,12ULL,3458764513820540928ULL},
{3ULL,6ULL,9ULL,28ULL,1459166279268040704ULL},
{13ULL,26ULL,39ULL,119ULL,346266997912240128ULL},
{99ULL,199ULL,299ULL,897ULL,46221064723759104ULL},
{1328ULL,2657ULL,3986ULL,11959ULL,3470494144278528ULL},
{31462ULL,62925ULL,94387ULL,283163ULL,146576792282225ULL},
{1324335ULL,2648671ULL,3973007ULL,11919021ULL,3482263553168ULL},
{99101252ULL,198202504ULL,297303757ULL,891911271ULL,46535093219ULL},
{13183710726ULL,26367421452ULL,39551132178ULL,118653396535ULL,349801820ULL}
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
// For each input the signed error, in units of 2^-62, is below 3.
static inline U fixed_weight(U x,const Interval& a){
    U r=SCALE/x;
    if(x<=a.three)return (a.f-r)/2;
    return 9*r>a.f?(9*r-a.f)/6:0;
}
static inline unsigned bin(W y){
    if(y<CUT)return unsigned(y);
    constexpr U lift=U((W(1)<<64)%MOD);
    return CUT+unsigned((U(y)%MOD+(U(y>>64)%MOD)*lift)%MOD);
}
struct Cell{U ordinary=0,w=0,v=0;};
struct Counts{
    std::vector<Cell> b;
    U total=0,odd=0,mod3=0,mod0=0;
    Counts():b(CUT+MOD){}
    void add(W y,W z,U num,U w,U count){
        total+=count;
        if(y&1)odd+=w;
        if((y&3)==3)mod3+=w;
        if(!(y&3))mod0+=w;
        auto& e=b[bin(y)];
        e.ordinary+=num;e.w+=w;
        b[bin(z)].v+=w;
    }
    void scan(const Group& g,int m){
        const auto& a=ranges[m];
        for(U q=a.lo>>K;q<=(a.nine>>K);q++){
            U count=0,w=0,ordinary=0;
            for(unsigned h=g.l;h<g.h;h++){
                U x=(q<<K)+seeds[h].r;
                if(x<=a.lo || x>a.nine)continue;
                ++count;ordinary+=x<=a.two;
                w+=fixed_weight(x,a);
            }
            if(!count)continue;
            W y=forward(g.mul*q+g.off,2*m*m-K);
            add(y,slow(y,m/2),ordinary,w,count);
        }
    }
    void merge(const Counts& c){
        for(unsigned i=0;i<b.size();i++){
            b[i].ordinary+=c.b[i].ordinary;
            b[i].w+=c.b[i].w;b[i].v+=c.b[i].v;
        }
        total+=c.total;odd+=c.odd;mod3+=c.mod3;mod0+=c.mod0;
    }
};
static void report(int m,const Counts& a,std::ofstream& f){
    check(a.total==ranges[m].nine-ranges[m].lo);
    f<<m<<','<<a.total<<','<<a.odd<<','<<a.mod3<<','<<a.mod0;
    for(int k=0;k<3;k++){
        U all=0,hi=0,one=0,two=0;
        W s=0,s_high=0;
        for(unsigned j=1;j<a.b.size();j++){
            auto x=a.b[j];
            U v=k==0?x.ordinary:(k==1?x.w:x.v);
            all+=v;check(all>=v && all<2*SCALE);
            if(j==1)one=v;
            else if(j==2)two=v;
            else if(j<CUT)s+=W(v)*v;
            else{hi+=v;s_high+=W(v)*v;}
        }
        if(!k)check(all==ranges[m].two-ranges[m].lo);
        f<<','<<all<<','<<one<<','<<two<<','<<hi<<','<<dec(s)<<','<<dec(s_high);
    }
    f<<'\n';f.flush();check(bool(f));
}
int main(int argc,char** argv){
    check(argc==4);
    int M=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(1<=M && M<=MAX_M && 1<=threads && threads<=16);
    auto start=std::chrono::steady_clock::now();
    init();
    std::ofstream file(argv[3],std::ios::binary);
    check(bool(file));
    file<<"m,count,odd,three,zero";
    for(std::string k:{"i","w","q"})
        for(std::string v:{"sum","one","two","tail","low2","hash2"})
            file<<','<<k<<'_'<<v;
    file<<'\n';
    std::cerr<<groups.size()<<" groups\n";
    for(int m=1;m<=M;m++){
        Counts total;
        if(m<7){
            auto& a=ranges[m];
            for(U x=a.lo+1;x<=a.nine;x++){
                W y=slow(x,2*m*m);
                total.add(y,slow(y,m/2),x<=a.two,fixed_weight(x,a),1);
            }
        }else{
            std::vector<Counts> local(threads);
            std::vector<std::thread> pool;
            std::atomic<unsigned> id{0};
            for(int t=0;t<threads;t++)pool.emplace_back([&,t](){
                for(;;){
                    auto i=id.fetch_add(1,std::memory_order_relaxed);
                    if(i>=groups.size())break;
                    local[t].scan(groups[i],m);
                    if(m==9 && (i+1)%16384==0)std::cerr<<i+1<<" groups, "
                         <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
                }
            });
            for(auto& t:pool)t.join();
            for(const auto& a:local)total.merge(a);
        }
        report(m,total,file);
        std::cerr<<"m = "<<m<<", "<<total.total<<" integers, "
              <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
    }
    file.close();check(!file.fail());
}
