// Suffix correction along actual trajectories. clang++ -O3 -std=c++17 -pthread
// suffix BITS THREADS OUTPUT.csv, 18 <= BITS <= 38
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
constexpr unsigned TOP=38, K=24, J=12, LOW=19, DEPTH=966, MIN=200;
constexpr unsigned SCALE=56, SMALL=1u<<LOW, MASK=(1u<<J)-1, SIZE=1u<<K;
constexpr U UNIT=U(1)<<SCALE;
static const unsigned cut[TOP+1]={
    0,201,201,201,201,201,201,201,201,201,201,
    201,201,201,201,201,201,201,201,201,201,
    201,201,201,201,201,209,232,257,282,307,
    333,359,386,412,438,465,491,519
};
static void check(bool ok){if(!ok)throw std::runtime_error("suffix check");}
static W step(W x){return (x&1)?(3*x+1)/2:x/2;}
struct Block{unsigned m,v;};
static Block jumps[1<<J];
static unsigned short direct[SMALL];
static U baseline[DEPTH+1];

static inline U jump(U n){
    Block c=jumps[n&MASK];
    return (n>>J)*c.m+c.v;
}
static unsigned hit(U n, unsigned t){
    while(n>=SMALL){
        if(n<(U(1)<<55) && t+J<=DEPTH){
            t+=J;n=jump(n);
        }else{
            W x=n;
            do{
                check(t<DEPTH && x<(W(1)<<120));
                x=step(x);t++;
            }while(x>=SMALL);
            n=U(x);
        }
    }
    return t+direct[n];
}
static void init(unsigned b){
    for(unsigned i=0;i<=MASK;i++){
        unsigned m=1,v=i;
        for(unsigned j=0;j<J;j++){
            if(v&1)m*=3;
            v=unsigned(step(v));
        }
        jumps[i]={m,v};
    }
    for(unsigned i=2;i<SMALL;i++){
        W z=i;
        unsigned t=0;
        do{check(z<(W(1)<<120) && t<DEPTH);z=step(z);t++;}while(z>=i);
        check(t+direct[U(z)]<=DEPTH);direct[i]=static_cast<unsigned short>(t+direct[U(z)]);
    }
    for(unsigned j=DEPTH;j>MIN;j--){
        unsigned l=b;
        while(l && cut[l]>j)--l;
        check(l>=18);
        baseline[j-1]=baseline[j]+(UNIT>>l);
    }
}

struct Seed{U slope, value;unsigned r;};
struct Family{U slope,value;unsigned start,end;};
static std::vector<Seed> members;
static std::vector<Family> classes;
static void group(){
    static_assert(K==2*J);
    members.reserve(SIZE);
    for(unsigned r=0;r<SIZE;r++){
        U w=jump(r);
        members.push_back({U(jumps[r&MASK].m)*jumps[w&MASK].m,jump(w),r});
    }
    std::sort(members.begin(),members.end(),[](const Seed& a,const Seed& b){
        return a.slope<b.slope || (a.slope==b.slope && a.value<b.value);
    });
    for(unsigned i=0;i<SIZE;){
        unsigned k=i+1;
        while(k<SIZE && members[k].slope==members[i].slope && members[k].value==members[i].value)k++;
        classes.push_back({members[i].slope,members[i].value,i,k});
        i=k;
    }
}
struct Best{
    U weight=0,value=0;
    unsigned height=0;
    void use(U w,U v,unsigned h){
        if(w>weight || (w==weight && v<value)){weight=w;value=v;height=h;}
    }
};
struct State{
    U number[TOP+1][DEPTH+1]={};
    Best peak[DEPTH+1];
    State(){
        for(unsigned j=MIN;j<=DEPTH;j++)peak[j].weight=baseline[j];
    }
    void trace(U v,unsigned s){
        W y=v;
        U p=baseline[s];
        for(unsigned j=s;j>MIN;j--){
            check(y>=4096 && y<(W(1)<<120));
            if(y&1)p+=y>=UNIT?1:(UNIT-1)/U(y)+1;
            peak[j-1].use(p,v,s);
            y=step(y);
        }
    }
    void scan(const Family& g,unsigned b){
        U y=g.value;
        for(unsigned l=K+1;l<=b;l++){
            unsigned end=1u<<(l-K);
            for(unsigned q=end/2;q<end;q++){
                y+=g.slope;
                unsigned s=hit(y,K);check(s<=DEPTH);
                number[l][s]+=g.end-g.start;
                if(s>=cut[l]){
                    U offset=U(q)<<K;
                    for(unsigned i=g.start;i<g.end;i++)trace(offset+members[i].r,s);
                }
            }
        }
    }
    void merge(const State& other){
        for(unsigned l=1;l<=TOP;l++)for(unsigned j=0;j<=DEPTH;j++)
            number[l][j]+=other.number[l][j];
        for(unsigned j=MIN;j<=DEPTH;j++){
            const auto& v=other.peak[j];peak[j].use(v.weight,v.value,v.height);
        }
    }
};
int main(int argc,char** argv){
    check(argc==4);
    unsigned b=std::stoul(argv[1]),w=std::stoul(argv[2]);
    check(b>=18 && b<=TOP && w>=1 && w<=16);
    auto begin=std::chrono::steady_clock::now();
    auto seconds=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();};
    init(b);
    std::vector<State> bins(w);
    auto& all=bins[0];
    for(unsigned x=1;x<(1u<<std::min(K,b));x++){
        unsigned s=hit(x,0),l=32-__builtin_clz(x);
        check(s<=DEPTH);all.number[l][s]++;
        if(s>=cut[l])all.trace(x,s);
    }
    if(b>K){
        group();
        std::cerr<<classes.size()<<" groups after "<<seconds()<<" seconds\n";
        std::atomic<unsigned> job{0};
        std::vector<std::thread> pool;
        for(unsigned id=0;id<w;id++)pool.emplace_back([&,id](){
            for(;;){
                unsigned i=job.fetch_add(1);
                if(i>=classes.size())return;
                bins[id].scan(classes[i],b);
                if(i%131072==0)std::cerr<<i<<" groups after "<<seconds()<<" seconds\n";
            }
        });
        for(auto& th:pool)th.join();
        for(unsigned id=1;id<w;id++)all.merge(bins[id]);
    }
    std::ofstream f(argv[3],std::ios::binary);
    f<<"kind,index,h,count_or_baseline,peak,witness\n";
    for(unsigned l=1;l<=b;l++){
        U total=0;
        for(unsigned j=0;j<=DEPTH;j++){
            U n=all.number[l][j];
            total+=n;
            if(n && j>=cut[l])f<<"selected,"<<l<<','<<j<<','<<n<<",0,0\n";
        }
        check(total==(U(1)<<(l-1)));
    }
    for(unsigned j=MIN;j<=DEPTH;j++){
        Best v=all.peak[j];
        f<<"tail,"<<j<<','<<v.height<<','<<baseline[j]<<','<<v.weight<<','<<v.value<<'\n';
    }
    f.close();check(!f.fail());
    std::cerr<<b<<" bits after "<<seconds()<<" seconds\n";
}
