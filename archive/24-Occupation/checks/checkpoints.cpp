// Verified lower table for the full harmonic energy. No randomization.
// clang++ -O3 -std=c++17 -pthread checkpoints.cpp -o checkpoints
// checkpoints BITS THREADS OUTPUT.csv   6 <= BITS <= 43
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
constexpr int D=22,K=21,J=12,FIRST=D+4*J,COUNT=4,END=FIRST+(COUNT-1)*J;
constexpr U P=U(1)<<D,Z=U(1)<<K,MASK=(U(1)<<J)-1,S=U(1)<<58,COARSE=4096;
static inline void check(bool ok){if(!ok)throw std::runtime_error("checkpoint invariant failed");}
static std::string decimal(W a){
    std::string s;
    do{s+=char('0'+a%10);a/=10;}while(a);
    std::reverse(s.begin(),s.end());
    return s;
}
static inline W step(W y){return (y&1)?(3*y+1)/2:y/2;}
struct Seed{U mul,off;unsigned r;};
struct Group{U mul,off;unsigned lo,hi;};
struct Jump{unsigned mul,off;};
static Jump jumps[1u<<J];
static std::vector<Seed> seeds;
static std::vector<Group> groups;
static std::vector<U> coarse;
static void init(int bits){
    for(unsigned x=0;x<(1u<<J);x++){
        U u=x,mul=1;
        for(int j=0;j<J;j++){
            if(u&1)mul*=3;
            u=U(step(u));
        }
        jumps[x]={unsigned(mul),unsigned(u)};
    }
    if(bits<D)return;
    seeds.reserve(P);
    for(unsigned x=0;x<P;x++){
        U u=x,mul=1;
        for(int j=0;j<D;j++){
            if(u&1)mul*=3;
            u=U(step(u));
        }
        seeds.push_back({mul,u,x});
    }
    std::sort(seeds.begin(),seeds.end(),[](const Seed& a,const Seed& b){
        if(a.mul!=b.mul)return a.mul<b.mul;
        if(a.off!=b.off)return a.off<b.off;
        return a.r<b.r;
    });
    for(unsigned i=0;i<P;){
        unsigned h=i+1;
        while(h<P&&seeds[i].mul==seeds[h].mul&&seeds[i].off==seeds[h].off)h++;
        groups.push_back({seeds[i].mul,seeds[i].off,i,h});
        i=h;
    }
    U lim=U(1)<<(bits-D);
    coarse.resize(lim);
    for(U q=0;q<lim;q++)coarse[q]=S/((q+1)*P);
}

struct Row{U hits[4]{},mass[4]{};};
struct Tables{
    std::vector<U> levels[COUNT];
    Row bins[44]{};
    U extra=0;
    Tables(){for(auto& t:levels)t.resize(Z);}
    void merge(const Tables& b){
        for(int t=0;t<COUNT;t++)for(U i=0;i<Z;i++)levels[t][i]+=b.levels[t][i];
        for(int j=0;j<44;j++)for(int i=0;i<4;i++){
            bins[j].hits[i]+=b.bins[j].hits[i];
            bins[j].mass[i]+=b.bins[j].mass[i];
        }
        extra+=b.extra;
    }
    void finish_wide(W y,U weight,U count,int l,int from){
        // At most 106 steps, and every original x <= 2^43.
        for(int j=0;j<(4-from)*J;j++)y=step(y);
        if(l>=0){
            bins[l].hits[U(y)&3]+=count;
            bins[l].mass[U(y)&3]+=weight;
        }else extra+=weight;
        for(int t=0;t<COUNT-1;t++){
            if(y<Z){levels[t][U(y)]+=weight;return;}
            for(int j=0;j<J;j++)y=step(y);
        }
        levels[COUNT-1][U(y)&(Z-1)]+=weight;
    }
    // Called only after D steps.
    inline void add(U y,U weight,U count,Row& bin,int l){
        for(int j=0;j<4;j++){
            if(y>=(U(1)<<55)){finish_wide(y,weight,count,l,j);return;}
            Jump a=jumps[y&MASK];
            y=(y>>J)*a.mul+a.off;
        }
        bin.hits[y&3]+=count;
        bin.mass[y&3]+=weight;
        for(int t=0;t<COUNT-1;t++){
            if(y<Z){levels[t][y]+=weight;return;}
            if(y>=(U(1)<<55)){
                W h=y;
                for(int r=t+1;r<COUNT;r++){
                    for(int j=0;j<J;j++)h=step(h);
                    if(h<Z||r==COUNT-1){levels[r][U(h)&(Z-1)]+=weight;return;}
                }
            }
            Jump a=jumps[y&MASK];
            y=(y>>J)*a.mul+a.off;
        }
        levels[COUNT-1][y&(Z-1)]+=weight;
    }
    void singleton(U x,int l){
        W y=x;
        for(int j=0;j<D;j++)y=step(y);
        finish_wide(y,S/x,1,l,0);
    }
    void work(const Group& g,int bits){
        U mul=g.hi-g.lo,y=g.off;
        for(unsigned i=g.lo;i<g.hi;i++){
            U x=seeds[i].r;
            if(!x)continue;
            int l=0;
            while((U(2)<<l)<=x)l++;
            add(y,S/x,1,bins[l],l);
        }
        for(int l=D;l<bits;l++){
            U q0=U(1)<<(l-D),q1=2*q0;
            auto& bin=bins[l];
            if(q0<COARSE){
                for(U q=q0;q<q1;q++){
                    U weight=0;
                    for(unsigned i=g.lo;i<g.hi;i++)weight+=S/(q*P+seeds[i].r);
                    y+=g.mul;
                    add(y,weight,mul,bin,l);
                }
            }else{
                for(U q=q0;q<q1;q++){
                    y+=g.mul;
                    add(y,coarse[q]*mul,mul,bin,l);
                }
            }
        }
    }
};
struct Cell{U x,w;};
static void push(std::vector<Cell>& a,std::vector<Cell>& b){
    b.clear();
    std::size_t i=0,j=0;
    for(;;){
        while(i<a.size()&&(a[i].x&1))i++;
        while(j<a.size()&&!(a[j].x&1))j++;
        if(i==a.size()&&j==a.size())break;
        const U top=~U(0);
        U l=(i<a.size()?a[i].x/2:top);
        U r=(j<a.size()?U(step(a[j].x)):top);
        U x=std::min(l,r),w=0;
        if(l==x)w+=a[i++].w;
        if(r==x)w+=a[j++].w;
        if(x>=3)b.push_back({x,w});
    }
    a.swap(b);
}
static void inject(std::vector<Cell>& a,std::vector<Cell>& b,const std::vector<U>& h){
    b.clear();
    std::size_t i=0;
    for(U y=3;y<Z;y++){
        U z=h[y];
        if(i<a.size()&&a[i].x==y)z+=a[i++].w;
        if(z)b.push_back({y,z});
    }
    b.insert(b.end(),a.begin()+i,a.end());
    a.swap(b);
}
static void summarize(const Tables& data,int bits,std::ofstream& out){
    U mass=data.extra,total=0;
    check(mass==(S>>bits));
    out<<"kind,bits,index,a,b,c,d,e,f,g,h\n";
    for(int l=0;l<bits;l++){
        const auto& z=data.bins[l];
        U count=0;
        out<<"bin,"<<bits<<','<<l;
        for(U v:z.hits){out<<','<<v;count+=v;}
        for(U v:z.mass){out<<','<<v;mass+=v;}
        out<<'\n';
        check(count==U(1)<<l);
    }
    for(int t=0;t<COUNT;t++){
        const auto& tab=data.levels[t];
        U h=0,cells=0;
        W sq=0;
        for(U w:tab){h+=w;cells+=w>0;sq+=W(w)*w;}
        check(t==COUNT-1||tab[0]==0);
        check(t==0||t==COUNT-1||(!tab[1]&&!tab[2]));
        total+=h;
        out<<"cut,"<<bits<<','<<FIRST+t*J<<','<<cells<<','<<h<<','<<decimal(sq)
           <<','<<tab[0]<<','<<tab[1]<<','<<tab[2]<<",0,0\n";
    }
    check(mass==total&&mass<31*S);
    std::vector<Cell>a,b;
    a.reserve(Z*2);b.reserve(Z*2);
    U previous=0;
    for(int n=FIRST;n<=END;n++){
        int t=std::min((n-FIRST)/J,COUNT-2);
        if(n==FIRST+t*J)inject(a,b,data.levels[t]);
        U min=Z>>(n-FIRST-t*J);
        W sq=0,tail=0;
        U sum=0,off=0;
        for(const auto& e:a){
            check(e.x>off&&e.x>=3&&e.x<(U(1)<<50));
            off=e.x;sum+=e.w;sq+=W(e.w)*e.w;
            if(e.x>=min)tail+=W(e.w)*e.w;
        }
        if(n!=FIRST+t*J)check(sum<=previous);
        previous=sum;
        out<<"row,"<<bits<<','<<n<<','<<a.size()<<','<<sum<<','<<decimal(sq)
           <<','<<min<<','<<decimal(tail)<<','<<off<<",0,0\n";
        if(n<END)push(a,b);
    }
    check(bool(out));
}

int main(int argc,char** argv){
    check(argc==4);
    int bits=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(bits>=6&&bits<=43&&threads>=1&&threads<=16);
    auto start=std::chrono::steady_clock::now();
    std::ofstream out(argv[3],std::ios::binary);
    check(bool(out));
    init(bits);
    std::vector<Tables> local(bits<D?1:threads);
    if(bits<D){
        for(int l=0;l<bits;l++)for(U x=U(1)<<l;x<(U(2)<<l);x++)local[0].singleton(x,l);
    }else{
        std::vector<std::thread> pool;
        std::atomic<unsigned> id{0};
        for(int tid=0;tid<threads;tid++)pool.emplace_back([&,tid](){
            auto& part=local[tid];
            for(;;){
                unsigned i=id.fetch_add(1);
                if(i>=groups.size())break;
                part.work(groups[i],bits);
                if(tid==0 && i/32768!=(i+16)/32768)
                    std::cerr<<i<<" groups, "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
            }
        });
        for(auto& t:pool)t.join();
        for(int tid=1;tid<threads;tid++)local[0].merge(local[tid]);
    }
    local[0].singleton(U(1)<<bits,-1);
    summarize(local[0],bits,out);
    out.close();check(!out.fail());
    std::cerr<<groups.size()<<" groups, "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" seconds\n";
}
