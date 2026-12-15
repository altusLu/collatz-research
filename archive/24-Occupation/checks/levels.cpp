// First hit of 1, grouped by V = maximum of the reversed walk.
// clang++ -O3 -std=c++17 -pthread levels.cpp -o levels
// levels MAX_N THREADS OUTPUT.csv
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr int MAX_N=96;
constexpr W SCALE=W(1)<<96;
static void check(bool ok){if(!ok)throw std::runtime_error("level range failure");}
static std::string dec(W t){
    std::string s;
    do{s.push_back(char('0'+t%10));t/=10;}while(t);
    std::reverse(s.begin(),s.end());
    return s;
}
// Exact floor of 2^96/x. Keep the variable division inside uint64 or
// a single 128-by-64 divide. The high limb is strictly less than x.
static inline W reciprocal(W x) {
    if(!(x>>64)) {
        U den=U(x),hi=U(1)<<32,top=0;
        if(den<=hi){top=hi/den;hi%=den;}
#if defined(__x86_64__) && defined(__clang__)
        U bot,rem;
        __asm__("divq %4" : "=a"(bot),"=d"(rem) : "a"(U(0)),"d"(hi),"r"(den) : "cc");
        (void)rem;
        return (W(top)<<64)|bot;
#else
        return (W(top)<<64)|((W(hi)<<64)/den);
#endif
    }
    U q=(U(1)<<63)/U(x>>33);
    while(q*x>SCALE)--q;
    return q;
}
struct Cell {
    W weights=0, gw=0, slopes=0, gs=0;
    U count=0, gsum=0;
    void add(W recip,W slope,int g) {
        weights+=recip; gw+=W(g)*recip; slopes+=slope; gs+=W(g)*slope;
        ++count; gsum+=U(g);
        check(gsum>=U(g) && count);
    }
    void merge(const Cell& b) {
        weights+=b.weights; gw+=b.gw; slopes+=b.slopes; gs+=b.gs;
        count+=b.count; gsum+=b.gsum;
        check(count>=b.count && gsum>=b.gsum);
    }
};
struct Task{W x,recip,slope;int s,v;};
struct Table{
    Cell c[MAX_N+1][MAX_N+1]{};
    void visit(int i,int end, Task a, std::vector<Task>* split=nullptr) {
        while(true) {
            if(split && i==end){split->push_back(a);return;}
            c[i][a.v].add(a.recip,a.slope,a.v-a.s);
            if(i==end)return;
            if(a.x%3==2){
                W child=(2*a.x-1)/3;
                visit(i+1,end,{child,reciprocal(child),3*a.slope,a.s+1,std::max(a.v,a.s+1)},split);
            }
            ++i;
            a.x*=2;a.recip>>=1;--a.s;
        }
    }
};
int main(int argc,char** argv){
    check(argc==4);
    int n=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(2<=n && n<=MAX_N && 1<=threads && threads<=16);
    auto start=std::chrono::steady_clock::now();
    auto result=std::make_unique<Table>();
    result->c[0][0].add(SCALE,1,0);
    result->c[1][0].add(SCALE/2,1,1);
    std::vector<Task> work;
    int cut=std::min(n,36);
    // A second 1 after two steps must never be admitted.
    result->visit(2,cut,{4,SCALE/4,1,-2,0},&work);
    std::atomic<std::size_t> next{0};
    std::vector<std::unique_ptr<Table>> local;
    std::vector<std::thread> pool;
    for(int i=0;i<threads;++i)local.emplace_back(std::make_unique<Table>());
    for(int i=0;i<threads;++i)pool.emplace_back([&,i](){
        for(;;){
            auto id=next.fetch_add(1,std::memory_order_relaxed);
            if(id>=work.size())break;
            local[i]->visit(cut,n,work[id]);
        }
    });
    for(auto& t:pool)t.join();
    std::ofstream file(argv[3],std::ios::binary);check(bool(file));
    file<<"n,v,count,g_sum,floor_sum,floor_g_sum,slope_sum,slope_g_sum\n";
    U last=0;
    for(int i=0;i<=n;++i)for(int v=0;v<=i;++v){
        auto& x=result->c[i][v];
        for(const auto& tab:local)x.merge(tab->c[i][v]);
        if(!x.count)continue;
        if(i==n){last+=x.count;check(last>=x.count);}
        file<<i<<','<<v<<','<<x.count<<','<<x.gsum<<','<<dec(x.weights)
            <<','<<dec(x.gw)<<','<<dec(x.slopes)<<','<<dec(x.gs)<<'\n';
    }
    file.close();check(!file.fail());
    std::cerr<<n<<" steps, "<<last<<" first hits, "
          <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
          <<" seconds\n";
}
