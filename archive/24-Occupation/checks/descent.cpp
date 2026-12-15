// Positive shortcut map only. Verify "no least counterexample <= 2^p".
// No external table of converged orbits is used.
// clang++ -O3 -std=c++17 descent.cpp -o descent
// descent p b jump threads output.csv
#include <algorithm>
#include <atomic>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr W maximum=~W(0);
struct State {U x,y,a;}; // a denotes 3^(number of odd inputs)
struct Jump {std::uint32_t mul,add;};
void check(bool ok){
    if(!ok) throw std::runtime_error("invalid input or failed arithmetic check");
}

std::vector<State> candidates(unsigned b,unsigned p,std::ostream& out) {
    std::vector<State> v={{1,1,1}};
    U count=0;
    for(unsigned j=1;j<=b;j++) {
        U down=0;
        std::vector<State> next;
        next.reserve(2*v.size());
        for(auto s:v) for(unsigned lift=0;lift<=1;lift++) {
            U x=s.x+(U(lift)<<(j-1));
            U y=s.y+s.a*lift, a=s.a;
            if(y&1) { y=(3*y+1)/2; a*=3; }
            else y/=2;
            if(y<x) {down++; continue;}
            next.push_back({x,y,a});
        }
        std::sort(next.begin(),next.end(),[](State x,State y){
            if(x.a!=y.a) return x.a<y.a;
            if(x.y!=y.y) return x.y<y.y;
            return x.x<y.x;
        });
        auto newend=std::unique(next.begin(),next.end(),[](State x,State y){
            return x.a==y.a && x.y==y.y;
        });
        U shared=U(next.end()-newend);
        next.erase(newend,next.end());
        check(down+shared+next.size()==2*v.size());
        count+=(down+shared)<<(p-j);
        check(count+(U(next.size())<<(p-j))==(U(1)<<p));
        v.swap(next);
        out<<"lift,"<<j<<','<<down<<','<<shared<<','<<v.size()<<','<<count<<"\n";
    }
    return v;
}

std::vector<Jump> table(unsigned k){
    std::vector<Jump> a(U(1)<<k);
    for(U r=0;r<a.size();r++) {
        U y=r,m=1;
        for(unsigned j=0;j<k;j++) {
            if(y&1) {y=(3*y+1)/2; m*=3;}
            else y/=2;
        }
        check(m<(U(1)<<32) && y<(U(1)<<32));
        a[r]={std::uint32_t(m),std::uint32_t(y)};
    }
    return a;
}
struct Totals {
    U one=0,small=0,total=0,wide=0;
    std::vector<U> histogram=std::vector<U>(1025);
    U maxx=0,longest=0;
};
void inspect(U x,W y,const std::vector<Jump>& t,unsigned k,Totals& s) {
    if(x==1) { s.one++;return; }
    // T((2x-1)/3)=x in this class. The earlier point is positive and smaller.
    if(x%3==2) { s.small++;return; }
    U j=0,mask=t.size()-1;
    while(y>=x) {
        if(++j>1024) {
            std::cerr<<"unresolved "<<x<<"\n"; std::abort();
        }
        auto v=t[U(y)&mask];
        // (3/2)^16<657. For y<2^53, the whole jump is <2^64.
        if(y<(W(1)<<53)) {
            y=(U(y)>>k)*v.mul+v.add;
        } else {
            s.wide++;
            W u=y>>k;
            if(u>(maximum>>32)) {std::cerr<<"overflow guard "<<x<<"\n"; std::abort();}
            y=u*v.mul+v.add;
        }
    }
    s.total++;
    s.histogram[j]++;
    if(s.longest<j || (s.longest==j && (!s.maxx || x<s.maxx))) {
        s.longest=j; s.maxx=x;
    }
}
int main(int argc,char** argv) {
    check(argc==6);
    const unsigned p=std::stoul(argv[1]), b=std::stoul(argv[2]);
    const unsigned k=std::stoul(argv[3]), threads=std::stoul(argv[4]);
    check(1<=b && b<=30 && b<=p && p<=50 && 1<=k && k<=16 && threads>=1 && threads<=16);
    std::ofstream out(argv[5],std::ios::binary);
    check(bool(out));
    out<<"type,level,down_or_one,shared_or_small,remaining_or_direct,covered_or_wide\n";
    auto v=candidates(b,p,out);
    std::cerr<<"remaining prefixes "<<v.size()<<" of "<<(U(1)<<b)<<"\n";
    auto t=table(k);
    U count=U(1)<<(p-b);
    std::vector<Totals> stats(threads);
    std::atomic<std::size_t> cursor(0);
    auto worker=[&](unsigned id){
        Totals local;
        for(;;) {
            auto start=cursor.fetch_add(32);
            if(start>=v.size()) break;
            auto end=std::min(v.size(),start+32);
            for(std::size_t i=start;i<end;i++) {
                const State& s=v[i];
                U x=s.x;
                W y=s.y;
                for(U r=0;r<count;r++,x+=U(1)<<b,y+=s.a)
                    inspect(x,y,t,k,local);
            }
        }
        stats[id]=local;
    };
    std::vector<std::thread> jobs;
    for(unsigned i=0;i<threads;i++) jobs.emplace_back(worker,i);
    for(auto &j:jobs) j.join();
    Totals all;
    for(auto& s:stats) {
        all.one+=s.one; all.small+=s.small; all.total+=s.total; all.wide+=s.wide;
        for(unsigned i=0;i<s.histogram.size();i++) all.histogram[i]+=s.histogram[i];
        if(s.maxx && (s.longest>all.longest ||
          (s.longest==all.longest && (!all.maxx || s.maxx<all.maxx)))) {
            all.maxx=s.maxx; all.longest=s.longest;
        }
    }
    check(all.one==1 && all.one+all.small+all.total==count*v.size());
    out<<"finish,"<<p<<','<<all.one<<','<<all.small<<','<<all.total<<','<<all.wide<<"\n";
    U sum=0;
    for(unsigned i=0;i<=all.longest;i++) {
        out<<"jump,"<<i<<",0,0,"<<all.histogram[i]<<",0\n";
        sum+=all.histogram[i];
    }
    check(sum==all.total);
    out<<"last,"<<b+k*all.longest<<",0,0,"<<all.maxx<<','<<(U(1)<<p)<<"\n";
    out.close();
    check(!out.fail());
    std::cerr<<"covered "<<(U(1)<<p)<<" integers. Longest sampled witness "
             <<all.maxx<<" at "<<b+k*all.longest<<" steps\n";
    return 0;
}
