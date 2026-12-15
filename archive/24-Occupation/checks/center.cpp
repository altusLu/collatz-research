// Exact forward census for (902) and (895).
// clang++ -O3 -std=c++17 -pthread center.cpp -o center
// center MAX_M THREADS OUTPUT.csv   (complete shells only)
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
constexpr int MAX_M=102,K=18,J=12,BITS=19;
constexpr U SMALL=U(1)<<BITS;
constexpr U boundary[]={

1ULL,1ULL,1ULL,2ULL,3ULL,4ULL,5ULL,
7ULL,9ULL,13ULL,17ULL,23ULL,31ULL,42ULL,
56ULL,74ULL,99ULL,133ULL,177ULL,236ULL,315ULL,
420ULL,560ULL,747ULL,996ULL,1328ULL,1771ULL,2362ULL,
3149ULL,4199ULL,5599ULL,7466ULL,9954ULL,13273ULL,17697ULL,
23596ULL,31462ULL,41950ULL,55933ULL,74577ULL,99437ULL,132583ULL,
176777ULL,235703ULL,314271ULL,419028ULL,558704ULL,744938ULL,993251ULL,
1324335ULL,1765780ULL,2354374ULL,3139166ULL,4185554ULL,5580739ULL,7440986ULL,
9921315ULL,13228420ULL,17637893ULL,23517191ULL,31356255ULL,41808340ULL,55744454ULL,
74325939ULL,99101252ULL,132135003ULL,176180004ULL,234906672ULL,313208896ULL,417611861ULL,
556815815ULL,742421087ULL,989894783ULL,1319859711ULL,1759812949ULL,2346417265ULL,3128556353ULL,
4171408471ULL,5561877962ULL,7415837283ULL,9887783044ULL,13183710726ULL,17578280968ULL,23437707957ULL,
31250277276ULL,41667036369ULL,55556048492ULL,74074731322ULL,98766308430ULL,131688411240ULL,175584548321ULL,
234112731094ULL,312150308126ULL,416200410835ULL,554933881113ULL,739911841484ULL,986549121979ULL,1315398829306ULL,
1753865105741ULL,2338486807655ULL,3117982410207ULL,4157309880277ULL,5543079840369ULL
};
static inline void check(bool p){if(!p)throw std::runtime_error("center arithmetic failure");}
static std::string dec(W t){
    std::string s;
    do{s.push_back(char('0'+t%10));t/=10;}while(t);
    std::reverse(s.begin(),s.end());
    return s;
}
static inline W step(W x){return (x&1)?(3*x+1)/2:x/2;}
static inline W reciprocal(U x){
    // x < 2^43, so (remainder << 21) fits in 64 bits.
    U q=(U(1)<<63)/x,r=(U(1)<<63)-x*q;
    return (W(q)<<21)+((r<<21)/x);
}
struct Block{unsigned mul,off;short sum,min;};
struct Suffix{short len,sum,min;};
struct Seed{U mul,off;unsigned residue;short sum,min;};
struct Group{U mul,off;unsigned first,end;int sum;};
static Block table[1u<<J];
static Suffix low[SMALL+1];
static std::vector<Seed> seeds;
static std::vector<Group> groups;
static void build(){
    for(unsigned p=0;p<(1u<<J);p++){
        unsigned mul=1,y=p;
        short s=0,m=0;
        for(int j=0;j<J;j++){
            if(y&1)mul*=3;
            s+=2*int(y&1)-1;y=unsigned(step(y));m=std::min(s,m);
        }
        table[p]={mul,y,s,m};
    }
    low[1]={0,0,0};
    for(unsigned p=2;p<=SMALL;p++){
        W y=p;
        int n=0,s=0,m=1;
        do{
            check(++n<4096 && y<(W(1)<<110));
            s+=2*int(y&1)-1;y=step(y);m=std::min(s,m);
        }while(y>=p);
        auto t=low[U(y)];
        n+=t.len;check(n<32767);
        low[p]={short(n),short(s+t.sum),short(std::min(m,s+t.min))};
    }
    for(unsigned x=1;x<(1u<<K);x+=2){
        U mul=1,y=x;
        short s=0,m=1;
        for(int j=0;j<K;j++){
            if(y&1)mul*=3;
            s+=2*int(y&1)-1;y=U(step(y));m=std::min(m,s);
        }
        seeds.push_back({mul,y,x,s,m});
    }
    std::sort(seeds.begin(),seeds.end(),[](Seed a,Seed b){
        if(a.mul!=b.mul)return a.mul<b.mul;
        if(a.off!=b.off)return a.off<b.off;
        return a.residue<b.residue;
    });
    for(unsigned i=0;i<seeds.size();){
        unsigned e=i+1;
        while(e<seeds.size() && seeds[e].mul==seeds[i].mul && seeds[e].off==seeds[i].off)++e;
        groups.push_back({seeds[i].mul,seeds[i].off,i,e,seeds[i].sum});i=e;
    }
}
struct Bin{
    U count=0,odd=0,un=0,rise=0,fall=0;
    W mass=0,om=0,um=0,up=0,down=0;
    void merge(const Bin& t){
        count+=t.count;odd+=t.odd;un+=t.un;rise+=t.rise;fall+=t.fall;
        mass+=t.mass;om+=t.om;um+=t.um;up+=t.up;down+=t.down;
    }
};
struct Result{
    Bin bins[MAX_M+1]{};
    int M,last,cut;
    explicit Result(int m):M(m),last(0){
        while((last+1)*(last+1)+2<=M)++last;
        cut=2*M+8*last+7;
    }
    void add_center(U z,int s,int m){
        check(s<43 && z<=(boundary[m]>>s));
        U x=z<<s;
        check(2*x>boundary[m] && x<=(U(1)<<43)-1);
        auto& a=bins[m];W w=reciprocal(x);
        ++a.count;a.mass+=w;
        if(!s){++a.odd;a.om+=w;}
        if(z%3){++a.un;a.um+=w;}
    }
    void add_positive(U x,int h,int s){
        int j=last;
        while(j && x<=boundary[j*j])--j;
        if(j && x<=boundary[j*j+2] && s<=2*j){
            check(s>0 && h<=2*j*j+8*j+7);
            auto& a=bins[j];
            if(x<=boundary[j*j+1]){++a.rise;a.up+=reciprocal(x);}
            else{++a.fall;a.down+=reciprocal(x);}
        }
    }
    void base(){
        for(U x=3;x<=std::min(boundary[M],U(1)<<K);x+=2){
            auto a=low[x];
            int m=(a.len+a.sum)/2;
            if(a.sum>=0 && m<=M)add_center(x,a.sum,m);
            if(a.min>0)add_positive(x,a.len,a.sum);
        }
    }
    void finish(W y,int n,int s,int lo,U q,const Group& g){
        while(y>SMALL){
            if(n>=cut)return;
            auto b=table[U(y)&((1<<J)-1)];
            check(y<(W(1)<<106));
            lo=std::min(lo,s+b.min);s+=b.sum;
            y=(y>>J)*b.mul+b.off;n+=J;
        }
        auto t=low[U(y)];
        lo=std::min(lo,s+t.min);s+=t.sum;n+=t.len;
        if(s<0)return;
        int m=(n+s)/2;
        bool first=m<=M;
        bool second=lo>0 && s<=2*last && (q<<K)<=boundary[last*last+2];
        if(!first && !second)return;
        for(unsigned p=g.first;p<g.end;p++){
            U z=(q<<K)+seeds[p].residue;
            if(z>boundary[M])break;
            if(first)add_center(z,s,m);
            if(second && seeds[p].min>0)add_positive(z,n,s);
        }
    }
    void scan(const Group& g,U start,U end){
        // T^K(2^K q+r)=mul*q+off.  Each group shares the exact suffix.
        U y0=g.mul*start+g.off;
        for(U q=start;q<end;++q,y0+=g.mul){
            U y=y0;
            int n=K,s=g.sum,lo=s;
            while(y>SMALL && y<(U(1)<<54) && n<cut){
                auto b=table[y&((1<<J)-1)];
                lo=std::min(lo,s+b.min);s+=b.sum;
                y=(y>>J)*b.mul+b.off;n+=J;
            }
            if(n<=cut)finish(y,n,s,lo,q,g);
        }
    }
};
int main(int argc,char** argv){
    check(argc==4);
    int m=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(4<=m && m<=MAX_M && 1<=threads && threads<=16);
    auto start=std::chrono::steady_clock::now();
    Result total(m);build();total.base();
    U end=(boundary[m]>>K)+1;
    std::vector<Result> local(threads,Result(m));
    std::vector<std::thread> pool;
    std::atomic<unsigned> ix{0};
    std::cerr<<groups.size()<<" groups, "<<end-1<<" nonzero high quotients\n";
    for(int t=0;t<threads;t++)pool.emplace_back([&,t](){
        for(;;){
            auto i=ix.fetch_add(1,std::memory_order_relaxed);
            if(i>=groups.size())break;
            local[t].scan(groups[i],1,end);
            if((i+1)%4096==0)std::cerr<<i+1<<" groups, "
                   <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
        }
    });
    for(auto& t:pool)t.join();
    std::ofstream file(argv[3],std::ios::binary);check(bool(file));
    file<<"m,X_floor,count,weight,odd,odd_weight,unit,unit_weight,rise,rise_weight,fall,fall_weight\n";
    for(int j=1;j<=m;j++){
        auto& a=total.bins[j];
        for(const auto& r:local)a.merge(r.bins[j]);
        file<<j<<','<<boundary[j]<<','<<a.count<<','<<dec(a.mass)<<','<<a.odd<<','<<dec(a.om)
            <<','<<a.un<<','<<dec(a.um)<<','<<a.rise<<','<<dec(a.up)<<','<<a.fall<<','<<dec(a.down)<<'\n';
    }
    file.close();check(!file.fail());
    std::cerr<<m<<" rows, "<<total.bins[m].count<<" final points, "
          <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
}
