// Uniform upper bound for the sum of R/x over the odd inputs of any high segment.
// clang++ -O3 -std=c++17 -pthread price.cpp -o price
// price BITS PER_THOUSAND THREADS OUTPUT.csv [half|prune]
// `prune` uses the enlarged radius and requires every tested state, including
// its inverse ancestors, to be above that radius (see T490).
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <cstdlib>
#include <thread>
#include <vector>

using U=std::uint64_t;
using W=unsigned __int128;
constexpr U Q=U(1)<<24;
constexpr int DEPTH=58, CUT=17, LIMIT=1024;
static int bits, rate;
constexpr int TRITS=13, SHIFT=20;
static std::vector<unsigned> best[TRITS+1];
static U modulus;
static U R,factor,D[DEPTH+1][DEPTH+1],target[LIMIT+1];
static W power[DEPTH+1];
static void check(bool ok) { if(!ok) throw std::runtime_error("high price check"); }
static W step(W y) { return (y&1)?(3*y+1)>>1:y>>1; }
struct Node { int j,a; U x,sum,lo,hi; W y; U r; };
struct Row {
    U fork=0, cost=0, empty=0, leaf=0, drop=0, done=0, first=0;
    void add(const Row& o) {
        fork+=o.fork;cost+=o.cost;empty+=o.empty;leaf+=o.leaf;
        drop+=o.drop;done+=o.done;
        if(o.first && (!first || first>o.first)) first=o.first;
    }
};
struct Stats {
    Row rows[LIMIT+1]{};
    void add(const Stats& o) {for(int j=0;j<=LIMIT;j++)rows[j].add(o.rows[j]);}
};
static std::vector<Node> jobs;
static void setup(bool half, bool prune) {
    R=half?U(3)<<(bits-1):U(1)<<bits;
    factor=R>>(bits-30);
    power[0]=1;
    for(int a=1;a<=DEPTH;a++)power[a]=3*power[a-1];
    for(int j=0;j<=DEPTH;j++)for(int a=0;a<=j;a++) {
        U l=0,h=8*Q;
        while(l+1<h) {
            U m=(l+h)/2;
            if(m*power[a]>=(W(Q)<<j))h=m;else l=m;
        }
        D[j][a]=h;
    }
    if(prune) {
        // Lower dyadic approximation to the best inverse slope with <=d odds.
        best[0].push_back(1u<<SHIFT);
        for(int d=1;d<=TRITS;d++){
            U m=U(power[d]);
            best[d].resize(m,1u<<SHIFT);
            for(U i=1;i<m;i++)if(i%3){
                unsigned q=1u<<SHIFT;
                U z=i;
                for(unsigned e=1;e<=unsigned(2*d);e++){
                    z+=z;
                    if(z>=m)z-=m;
                    if(z%3==1)q=std::max(q,unsigned((3ull*best[d-1][z/3])>>e));
                }
                best[d][i]=q;
            }
        }
        modulus=U(power[TRITS]);
    }
    for(int i=0;i<=LIMIT;i++)target[i]=U(rate)*Q*i/1000;
}

static void single(int j,U x,W y,U sum,Stats& o) {
    U denom=x>>(bits-30);
    U v=((sum*factor)+denom-1)/denom;
    while(v>target[j] && y>R) {
        if(j==LIMIT || y>=(W(1)<<124)){
            std::cerr<<"unresolved input "<<x<<" after "<<j<<"\n";
            std::abort();
        }
        if(y&1) {
            U w=1;
            if(y<(W(Q)*R)) {
                U d=U(y>>(bits-30));
                w=1+((Q*factor)-1)/d;
            }
            v+=w;
        }
        y=step(y);
        ++j;
    }
    Row& t=o.rows[j];
    if(y<=R)++t.drop;else ++t.done;
    if(!t.first || t.first>x)t.first=x;
}

template<bool Prune>
static void walk(const Node& n,Stats& o,bool initial) {
    if(initial && n.j==CUT) {jobs.push_back(n);return;}
    int j=n.j+1;
    auto& t=o.rows[j];
    U mask=(U(1)<<j)-1;
    for(unsigned e=0;e<2;e++) {
        W z=n.y+(e?power[n.a]:0);
        bool odd=z&1;
        int a=n.a+odd;
        U sum=n.sum+(odd?D[n.j][n.a]:0);
        U hi=std::min(n.hi,1000*sum/U(rate*j));
        U r=0, adj=D[j][a];
        if constexpr(Prune) {
            // y is known modulo 3^min(a,TRITS). After saturation, the
            // high-bit correction is 0 modulo 3^TRITS on both children.
            if(n.a<TRITS){
                r=U(step(z))%U(power[a]);
            }else{
                r=odd?3*n.r+1:n.r;
                if(r&1)r+=modulus;
                r>>=1;
                if(r>=modulus)r-=modulus;
            }
            adj=((D[j][a]-1)*best[std::min(a,TRITS)][r])>>SHIFT;
        }
        U lo=std::max(n.lo,std::max(adj,U(2))-2);
        if(hi<lo) {++t.cost;continue;}
        U low=lo*(R>>24)+1,high=(hi+1)*(R>>24)-1;
        U x=n.x+(U(e)<<n.j);
        U q=low+((x-low)&mask);
        if(q>high) {++t.empty;continue;}
        if(q+mask>=high) {
            ++t.leaf;
            single(j,q,step(z)+power[a]*(q>>j),sum,o);
        } else {
            if(j==DEPTH)std::abort();
            ++t.fork;
            walk<Prune>({j,a,x,sum,lo,hi,step(z),r},o,initial);
        }
    }
}

int main(int argc,char**argv) {
    const bool prune=argc==6 && std::string(argv[5])=="prune";
    check(argc==5 || (argc==6 && std::string(argv[5])=="half") || prune);
    bits=std::stoi(argv[1]);rate=std::stoi(argv[2]);
    int threads=std::stoi(argv[3]);
    check(bits>=32 && bits<=53 && rate>=160 && rate<=600 && threads>=1 && threads<=16);
    setup(argc==6,prune);
    auto start=std::chrono::steady_clock::now();
    Stats summary;
    summary.rows[0].fork=1;
    const Node root{0,0,0,0,Q,7*Q,0,0};
    if(prune)walk<true>(root,summary,true);
    else walk<false>(root,summary,true);
    std::vector<Stats> stats(threads);
    std::atomic<int> index{0};
    std::vector<std::thread> workers;
    for(int t=0;t<threads;t++)workers.emplace_back([&,t]{
        for(;;) {
            int i=index++;
            if(i>=int(jobs.size()))return;
            if(prune)walk<true>(jobs[i],stats[t],false);
            else walk<false>(jobs[i],stats[t],false);
            if(i && i%2048==0)std::cerr<<i<<" / "<<jobs.size()<<" at "
              <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" s\n";
        }
    });
    for(auto& w:workers)w.join();
    for(auto& s:stats)summary.add(s);
    int last=LIMIT;
    while(last>0 && !summary.rows[last].first && !summary.rows[last-1].fork)--last;
    U count=0,leaves=0,stopped=0;
    std::ofstream f(argv[4]);
    f<<"bits,rate,j,fork,cost,empty,leaf,drop,done,first\n";
    for(int j=0;j<=last;j++) {
        const auto& r=summary.rows[j];
        if(j)check(r.cost+r.empty+r.fork+r.leaf==2*summary.rows[j-1].fork);
        count+=r.fork;leaves+=r.leaf;stopped+=r.drop+r.done;
        f<<bits<<','<<rate<<','<<j<<','<<r.fork<<','<<r.cost<<','<<r.empty<<','
          <<r.leaf<<','<<r.drop<<','<<r.done<<','<<r.first<<'\n';
    }
    check(leaves==stopped);
    f.close();check(bool(f));
    std::cerr<<bits<<" "<<rate<<" nodes "<<count<<" leaves "<<leaves<<" last "<<last<<" x "<<summary.rows[last].first<<" in "
      <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" s\n";
}
