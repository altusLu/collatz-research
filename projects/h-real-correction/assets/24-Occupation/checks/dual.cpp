// Fast forward sweep with alternative preimages and an induction rate of 1/96.
// clang++ -O3 -std=c++17 -pthread dual.cpp -o dual
// dual 41|53 THREADS OUTPUT.csv [half]
#include <algorithm>
#include <array>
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
constexpr int D=10,J=12,MAXJ=120,UNIT=1<<20,STEP=654686;
constexpr unsigned caps41[]={12478287,11442640,10492947,9622075,8823482,8091168,7419634,6803834};
constexpr unsigned caps53[]={11442640,10492947,9622075,8823482,8091168,7419634,6803834,6239143};
static void check(bool ok){if(!ok)throw std::runtime_error("dual clock check");}
static inline U next(U y){return (y&1)?(3*y+1)/2:y/2;}
struct Jump{unsigned m,c;};
struct Gate{unsigned z,m,c;};
struct Prefix{U x,y;unsigned rot;};
struct Level{U slope=0,other=0,live=0;};
struct Stats{
    U skipped=0,walked=0,work=0,wide=0,witness=0,checksum=0,bins[MAXJ+1]{};
    int limit=-1;
    void add(const Stats& o){
        skipped+=o.skipped;walked+=o.walked;
        work+=o.work;wide+=o.wide;checksum+=o.checksum;
        if(o.limit>limit || (o.limit==limit && o.witness<witness)){
            limit=o.limit;witness=o.witness;
        }
        for(int i=0;i<=MAXJ;i++)bins[i]+=o.bins[i];
    }
};
static Jump jump[1<<J];
static unsigned caps[MAXJ+1];
static U pow3[34];
static std::vector<int> best[D+1];
static int top,bits,t;
static unsigned length,low;
static std::vector<Prefix> group[34];
static Level counts[34];

static void setup(){
    pow3[0]=1;
    for(int i=1;i<=33;i++)pow3[i]=3*pow3[i-1];
    for(unsigned x=0;x<(1u<<J);x++){
        U y=x;
        int a=0;
        for(int j=0;j<J;j++){a+=int(y&1);y=next(y);}
        jump[x]={unsigned(pow3[a]),unsigned(y)};
    }
    for(int j=0;j<=MAXJ;j++){
        caps[j]=(top==53?caps53:caps41)[j%8]>>(j/8);
        check(caps[j]>0);
    }
    for(int r=0;r<=D;r++)best[r].resize(pow3[r]);
    // All positive representatives of a 16-bit word. A shorter prefix is
    // repeated, which has no effect on the maximum at its ternary address.
    for(unsigned x=1;x<=(1u<<16);x++){
        U y=x;
        int r=0;
        for(int j=1;j<=16;j++){
            r+=int(y&1);y=next(y);
            if(r>D)break;
            int v=r*UNIT-j*STEP;
            auto& b=best[r][y%pow3[r]];
            if(v>b)b=v;
        }
    }
    for(int r=1;r<=D;r++)for(unsigned z=0;z<best[r].size();z++){
        auto& e=best[r][z];
        e=std::max(e,best[r-1][z%pow3[r-1]]);
    }
}
static inline bool other(U y,int allowed,int score){
    int d=std::min(allowed,D);
    return score<best[d][y%pow3[d]];
}

static void prefix(int i,U x,U y,int a){
    if(i==bits){
        U inv=1;
        for(int j=0;j<6;j++)inv*=2-pow3[a]*inv;
        unsigned shift=unsigned(inv*y)&(length-1);
        check(!((pow3[a]*shift-y)&(length-1)) && y<=pow3[a]);
        group[a].push_back({x,y,shift});
        return;
    }
    for(int h=0;h<2;h++){
        U z=y+(h?pow3[a]:0);
        int b=a+int(z&1),score=b*UNIT-(i+1)*STEP;
        z=next(z);
        if(score<=0){counts[i+1].slope++;continue;}
        if(other(z,b,score)){counts[i+1].other++;continue;}
        counts[i+1].live++;
        prefix(i+1,x+(U(h)<<i),z,b);
    }
}
static inline void trace(U x,W y,Stats& o){
    int i=0;
    while(y>((W(x)*caps[i])>>24)){
        if(i==MAXJ || y>=(W(1)<<118)){
            std::cerr<<"undecided "<<x<<" block "<<i<<"\n";
            std::abort();
        }
        Jump s=jump[U(y)&4095];
        // y grows by a factor below 2^8 in a single 12-step block.
        if(y<(U(1)<<56))y=(U(y)>>J)*s.m+s.c;
        else {y=(y>>J)*s.m+s.c;o.wide++;}
        ++i;
    }
    o.work+=i;o.bins[i]++;o.checksum+=x;
    if(i>o.limit || (i==o.limit && x<o.witness)){o.limit=i;o.witness=x;}
}
static void save(std::ofstream& f,const char* kind,int i,U a=0,U b=0,U c=0,U d=0,U e=0,U g=0,U h=0,U j=0,U k=0){
    f<<kind<<','<<i<<','<<a<<','<<b<<','<<c<<','<<d<<','<<e<<','<<g<<','<<h<<','<<j<<','<<k<<'\n';
}
int main(int argc,char** argv){
    check(argc==4 || (argc==5 && std::string(argv[4])=="half"));
    bool half=argc==5;
    top=std::stoi(argv[1]);int threads=std::stoi(argv[2]);
    check((top==41 || top==53) && threads>=1 && threads<=28);
    bits=top==53?33:25;
    t=top-bits;
    length=1u<<t;low=1u<<((top==53?48:40)-bits);
    const unsigned base=half?length:0,beginQ=half?0:low,endQ=half?length/2:length;
    auto start=std::chrono::steady_clock::now();
    auto secs=[&](){return std::chrono::duration<double>(
                       std::chrono::steady_clock::now()-start).count();};
    setup();
    std::ofstream f(argv[3],std::ios::binary);
    check(bool(f));
    f<<"kind,idx,a,b,c,d,e,f,g,h,i\n";
    prefix(0,0,0,0);
    for(int j=1;j<=bits;j++)save(f,"lift",j,counts[j].slope,counts[j].other,counts[j].live);
    f.flush();
    std::cerr<<counts[bits].live<<" live prefixes, "<<secs()<<" s\n";
    for(int a=1;a<=bits;a++){
        const auto& list=group[a];
        if(list.empty())continue;
        std::vector<Gate> g[9];
        U m=pow3[a],failed=0,shorter=0;
        for(unsigned z=0;z<length;z++){
            U v=(z*m)&(length-1);
            bool good=true;
            int b=0;
            for(int j=1;j<=t;j++){
                b+=int(v&1);v=next(v);
                int score=(a+b)*UNIT-(bits+j)*STEP;
                if(score<=0){++failed;good=false;break;}
                if(other(v,b,score)){++shorter;good=false;break;}
            }
            if(good){
                check(pow3[b]<(U(1)<<32) && v<=pow3[b]);
                g[z%9].push_back({z,unsigned(pow3[b]),unsigned(v)});
            }
        }
        auto size=length-failed-shorter;
        save(f,"tail",a,failed,shorter,size);
        std::cerr<<"a="<<a<<" "<<list.size()<<" prefixes, "<<size<<" suffixes, "<<secs()<<" s\n";
        std::atomic<std::size_t> cursor{0};
        std::vector<Stats> totals(threads);
        std::vector<std::thread> pool;
        for(int w=0;w<threads;w++)pool.emplace_back([&,w](){
            Stats s;
            for(;;){
                std::size_t j=cursor.fetch_add(1,std::memory_order_relaxed);
                if(j>=list.size())break;
                if(j && j%1048576==0)std::cerr<<"a="<<a<<" "<<j<<"/"<<list.size()<<" "<<secs()<<" s\n";
                auto p=list[j];
                for(unsigned wrap=0;wrap<2;wrap++){
                    unsigned left=std::max(p.rot+beginQ,wrap*length);
                    unsigned right=std::min(p.rot+endQ,(wrap+1)*length);
                    if(left>=right)continue;
                    unsigned lo=left-wrap*length,hi=right-wrap*length;
                    for(auto& v:g){
                        auto less=[](const Gate& h,unsigned u){return h.z<u;};
                        auto begin=std::lower_bound(v.begin(),v.end(),lo,less);
                        auto end=std::lower_bound(begin,v.end(),hi,less);
                        if(begin==end)continue;
                        U first=p.x+((U(begin->z)+wrap*length-p.rot+base)<<bits);
                        if(first%3==2 || first%9==4){s.skipped+=end-begin;continue;}
                        s.walked+=end-begin;
                        for(auto it=begin;it!=end;it++){
                            U q=U(it->z)+wrap*length-p.rot+base;
                            U x=p.x+(q<<bits);
                            W y=((W(q)*m+p.y)>>t)*it->m+it->c;
                            trace(x,y,s);
                        }
                    }
                }
            }
            totals[w]=s;
        });
        for(auto& th:pool)th.join();
        Stats s;
        for(auto& h:totals)s.add(h);
        check(s.skipped+s.walked<=size*list.size() && s.limit>=0);
        save(f,"row",a,list.size(),size,s.skipped,s.walked,s.work,s.wide,U(s.limit),s.witness,s.checksum);
        for(int j=0;j<=s.limit;j++)if(s.bins[j])save(f,"jumps",a,j,s.bins[j]);
        f.flush();check(bool(f));
        std::cerr<<"a="<<a<<" traced "<<s.walked<<" arguments, "<<secs()<<" s\n";
    }
    f.close();check(!f.fail());
}
