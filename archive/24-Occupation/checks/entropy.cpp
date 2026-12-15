// Exact per-class encounter counts. clang-cl /O2 /EHsc /std:c++17
// entropy max_N threads result.csv
#include <algorithm>
#include <string>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>
using U=std::uint64_t;
void guard(bool ok){if(!ok){std::cerr<<"range or count failure\n";std::abort();}}
#include <array>
#include <atomic>
#include <map>
#include <cmath>
#include <thread>

namespace {
using ID=unsigned;
constexpr ID windows=3;
struct Stats { U n{},small{},larger{},late{},miss{},unseen{},scaled{},anchor{},threshold{},beyond{}; };
using Key=std::array<ID,3>;
using Tally=std::map<Key,Stats>;
struct CellH {
    U value{};
    ID hits{},last{};
};
struct Sample {
    std::array<ID,windows> index;
    std::array<U,windows> low;
    ID first_one{};
    std::array<bool,windows> before,after;
};
struct Window {
    ID t,D,T0;
    std::vector<CellH> table;
    std::vector<U> values;
    Window(ID t_,ID D_,ID T0_,ID J):t(t_),D(D_),T0(T0_),table(J*4),values(J*(2*D+1)){
        guard(t>D && t+3<=1000 && J>0 && !(J&(J-1)));
    }
    void reset(){std::fill(table.begin(),table.end(),CellH{});}
    ID locate(U v){
        U m=table.size()-1;
        U s=((v*0x9e3779b97f4a7c15ULL)>>35)&m;
        while(table[s].value && table[s].value!=v) s=(s+1)&m;
        return ID(s);
    }
    void count(ID size){
        ID width=2*D+1;
        for(ID x=0;x<size;x++){
            for(ID r=x*width;r<(x+1)*width;r++){
                auto& cell=table[locate(values[r])];
                if(cell.value && cell.last!=x+1){cell.last=x+1;cell.hits++;}
            }
        }
    }
};
struct Task {
    int offset;
    ID n,k;
};
void record(const Task& q, ID threads,std::ofstream& out){
    const ID N=q.n,k=q.k,J=ID(1)<<(N-k),classes=ID(1)<<k;
    const int d=q.offset;
    const double b=1/(1-std::log2(3.)*0.5),sigma=std::log2(3.)*0.5*b*std::sqrt(b);
    ID D=1;
    while(U(D)*D*D*D*D<U(N)*N*N) ++D;
    const ID T0=ID(std::ceil(b*N+2*D));
    const std::array<ID,windows> t={ID(b*N),ID(b*N+sigma*std::sqrt(N*std::log(std::log(N+3.)))),
                                    ID(b*N+sigma*std::sqrt(N*std::log(double(N))))};
    const ID stop=std::max(T0,t.back()+D);
    guard(t[0]<t[1] && t[1]<t[2] && stop>=t[2]+3 && stop<=1000);
    std::vector<Tally> records(threads);
    std::atomic<ID> cursor(1);
    auto work=[&](ID tid){
        auto& hist=records[tid];
        std::vector<Window> batch;
        for(auto time:t) batch.emplace_back(time,D,T0,J);
        std::vector<Sample> items(J);
        std::array<U,1001> path{},low{};
        for(;;){
            const ID head=cursor.fetch_add(64);
            if(head>classes)break;
            for(ID c=head;c<=classes && c<head+64;c++){
                for(auto& w:batch) w.reset();
                ID size=0,odd53=0,odd85=0;
                std::array<ID,windows> anchor{};
                for(ID x=c;x<=ID(1)<<N;x+=classes){
                    if(d>1 && x%ID(d)==0) continue;
                    U y=x,m=x;
                    ID first_odd=0,first_one=stop+1;
                    for(ID i=0;i<=stop;i++){
                        path[i]=y;
                        if(y<m)m=y;
                        low[i]=m;
                        if(i<=T0 && !first_odd && (y&1) && y<=85) first_odd=ID(y);
                        if(y==1 && first_one>i) first_one=i;
                        if(y&1){
                            guard(y< (U(1)<<62));
                            y=(d<0?3*y-1:3*y+ID(d))/2;
                        }else y>>=1;
                    }
                    if(first_odd==53)odd53++;
                    if(first_odd==85)odd85++;
                    auto& a=items[size];
                    a.first_one=first_one;
                    for(ID j=0;j<windows;j++){
                        auto& w=batch[j];ID u=t[j],width=2*D+1;
                        a.index[j]=w.locate(path[u]);
                        w.table[a.index[j]].value=path[u];
                        a.low[j]=low[u];
                        a.before[j]=path[u]<=2;a.after[j]=path[u+D]<=2;
                        anchor[j]+=a.before[j];
                        std::copy(path.data()+u-D,path.data()+u+D+1,w.values.data()+width*size);
                    }
                    ++size;
                }
                const ID witness=std::min(odd53,odd85);
                for(ID j=0;j<windows;j++){
                    auto& w=batch[j];w.count(size);
                    for(ID x=0;x<size;x++){
                        const auto& a=items[x];
                        ID h=w.table[a.index[j]].hits;
                        guard(h && h<=size);
                        Stats& r=hist[{j,size,h}];
                        r.n++;r.small+=a.low[j]<=N;r.larger+=a.low[j]<=U(N)*N*N;
                        r.late+=a.first_one>t[j]+3;
                        if(d==1){
                            guard(a.first_one<=t[j]+3 || size-h>=witness);
                            guard(a.after[j] || size-h>=anchor[j]);
                            r.anchor+=a.before[j];r.threshold+=size-h>=anchor[j];
                            r.beyond+=!a.after[j];
                            r.unseen+=!witness;
                            if(!witness || size-h>=witness){r.miss++;r.scaled+=U(1)<<32;}
                            else r.scaled+=(U(size-h)<<32)/witness;
                        }
                    }
                }
            }
        }
    };
    std::vector<std::thread> workers;
    for(ID i=0;i<threads;i++)workers.emplace_back(work,i);
    for(auto& job:workers)job.join();
    Tally bins;
    for(const auto& hist:records)for(const auto& [key,r]:hist){
        auto& h=bins[key];h.n+=r.n;h.small+=r.small;h.larger+=r.larger;
        h.late+=r.late;h.miss+=r.miss;h.unseen+=r.unseen;h.scaled+=r.scaled;
        h.anchor+=r.anchor;h.threshold+=r.threshold;h.beyond+=r.beyond;
    }
    std::array<U,windows> total{};
    for(const auto& [key,v]:bins){
        auto [j,count,hit]=key;
        total[j]+=v.n;
        out<<d<<','<<N<<','<<k<<','<<j<<','<<t[j]<<','<<D<<','<<T0<<','<<count<<','<<hit<<','
           <<v.n<<','<<v.small<<','<<v.larger<<','<<v.late<<','<<v.miss<<','<<v.unseen<<','<<v.scaled<<','<<v.anchor<<','<<v.threshold<<','<<v.beyond<<"\n";
    }
    for(auto z:total)guard(z==(U(1)<<N)-(d>1?(U(1)<<N)/ID(d):0));
    out.flush();guard(bool(out));
    std::cerr<<"offset "<<d<<" N "<<N<<" k "<<k<<"\n";
}
}
int main(int argc,char**argv){
    guard(argc==4);
    ID cap=std::stoul(argv[1]),threads=std::stoul(argv[2]);
    guard(cap>=10 && cap<=26 && threads>=1 && threads<=16);
    std::ofstream out(argv[3],std::ios::binary);
    guard(bool(out));
    out<<"offset,N,k,clock,t,D,T0,size,hit,count,minimum_N,minimum_cube,H_above_t3,full_loss,no_witness,loss_q32,anchor,threshold,beyond\n";
    for(ID N=10;N<=cap;N+=2){
        ID k=13*(N+1)/25;
        for(ID i=1;i*i<=N+1;i++)k++;
        for(int d:{1,-1,5,7237})record({d,N,k},threads,out);
        if(N==16 || N==20)record({1,N,N/3},threads,out);
    }
    out.close();guard(bool(out));
    return 0;
}
