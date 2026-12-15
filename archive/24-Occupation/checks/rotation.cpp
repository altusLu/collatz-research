// Worst possible rotated suffix weights for a whole binary class.
// Usage: rotation R S LAST OUT.csv, R>S, window length 2^S, indexed modulo 2^R.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <utility>
#include <vector>
using U=uint64_t;
constexpr int MAX=28,K=13,D=MAX+1,PARTS=32;
constexpr U P=U(1)<<44;
using Bins=std::array<uint16_t,9>;
using Bag=std::array<U,9>;
struct Choice { int a=0,h=0; };
int R,S,L,N,step_size;
U power[D];
std::vector<Choice> best[K+1];
int idx[D][D];
std::vector<std::pair<int,int>> levels;
std::vector<uint16_t> limit_for;
int lg(int a) { return int((U(1701840526)*a)>>30); }

bool higher(Choice x, Choice y) {return (power[x.a]<<y.h)>(power[y.a]<<x.h);}

void generate(int j,int a,int y,int cap) {
    if(a<=K && j<=lg(a)) {
        auto &v=best[a][y%power[a]];
        if(higher({a,j},v)) v={a,j};
    }
    if(j==cap || a>K) return;
    for(int c=0;c<2;++c) {
        int z=y+int(c*power[a]);
        generate(j+1,a+(z&1),(z&1 ? 3*z+1:z)/2,cap);
    }
}

void words(int h,int b,U y,int x,int record) {
    int g=std::min(b,K);
    auto win=best[g][y%power[g]];
    if(h>=win.h) record=std::max(record,idx[h-win.h][b-win.a]);
    if(h==R) limit_for[x]=uint16_t(record);
    else for(int c=0;c<2;++c) {
        U z=y+c*power[b];
        words(h+1,b+int(z&1),(z&1 ? 3*z+1:z)/2,x+(c<<h),record);
    }
}
void init() {
    L=1<<S;
    N=1<<R;
    step_size=L/PARTS;
    power[0]=1;
    for(int i=1;i<=MAX;++i) power[i]=3*power[i-1];
    for(int i=0;i<=K;++i) best[i].resize(power[i]);
    generate(0,0,0,lg(K));
    for(int i=1;i<=K;++i) for(size_t j=0;j<best[i].size();++j) {
        auto prev=best[i-1][j%power[i-1]];
        auto &v=best[i][j];
        if(higher(prev,v)) v=prev;
    }
    std::vector<std::pair<U,std::pair<int,int>>> order;
    for(int j=0;j<=R;++j) for(int v=0;v<=R;++v)
        if((U(1)<<j)>=power[v]) order.push_back({power[18-v]<<j,{j,v}});
    std::sort(order.begin(),order.end());
    for(auto item:order) {
        auto [u,v]=item.second;
        idx[u][v]=int(levels.size());
        levels.push_back({u,v});
    }
    limit_for.resize(N);
    words(0,0,0,0,0);
}
U allowed(const Bag& t,int p) {
    // Five residues: one full class mod 3, two of the next class.
    U m[3],f[3];
    for(int j=0;j<3;++j) {
        m[j]=t[j]+t[j+3]+t[j+6];
        f[j]=m[j]-std::min({t[j],t[j+3],t[j+6]});
    }
    if(p&1) return std::max({m[0]+f[2],m[1]+f[0],m[2]+f[1]});
    return std::max({m[0]+f[1],m[1]+f[2],m[2]+f[0]});
}
void queries(std::FILE *fp,int a,int last,unsigned jump) {
    int hi=std::min(last-S,lg(a)),lo=std::max({48-S,a,lg(a)-R+1});
    if(lo>hi) return;
    const int count=hi-lo+1;
    int blocks=N/step_size;
    std::vector<Bins> bins(size_t(count)*(blocks+PARTS));
    std::vector<uint8_t> cut;
    for(auto [u,v]:levels) cut.push_back(uint8_t(std::min(count,std::max(0,hi+u-lg(a+v)))));
    int res=0;
    unsigned z=0;
    std::array<U,PARTS+1> w{};
    for(int j=0;j<=PARTS;++j) {
        U lower=L+std::max(0,j-1)*step_size;
        w[j]=(P+lower-1)/lower;
    }
    for(int i=0;i<blocks;++i) {
        Bins freq[D]={};
        for(int j=0;j<step_size;++j) {
            ++freq[cut[limit_for[z]]][res];
            z=(z+jump)&(N-1);
            if(++res==9) res=0;
        }
        Bins cum={};
        for(int j=0;j<count;++j) {
            for(int t=0;t<9;++t) cum[t]+=freq[j][t];
            bins[j*(blocks+PARTS)+i]=cum;
        }
    }
    for(int j=0;j<count;++j) {
        auto row=bins.data()+j*(blocks+PARTS);
        for(int i=0;i<PARTS;++i) for(int t=0;t<9;++t)
            row[blocks+i][(t+res)%9]=row[i][t];
        U peak=0;
        int at=-1;
        for(int i=0;i<blocks;++i) {
            Bag sums{};
            for(int d=0;d<=PARTS;++d)
                for(int t=0;t<9;++t) sums[t]+=w[d]*row[i+d][t];
            U v=allowed(sums,hi-j);
            if(v>peak) {peak=v;at=i;}
        }
        std::fprintf(fp,"%d,%d,%d,%d,%llu,%d\n",R,S,hi-j,a,(unsigned long long)peak,at);
    }
}
int main(int argc,char**argv) {
    if(argc!=5) return 1;
    R=std::atoi(argv[1]);
    S=std::atoi(argv[2]);
    int last=std::atoi(argv[3]);
    if(S<8 || S>20 || R<=S || R>MAX || R-S>14 || last<48 || last>1024) return 2;
    std::FILE *fp=nullptr;
#ifdef _MSC_VER
    fopen_s(&fp,argv[4],"w");
#else
    fp=std::fopen(argv[4],"w");
#endif
    if(!fp) return 3;
    init();
    std::fprintf(fp,"r,s,p,a,upper,block\n");
    unsigned jump=1;
    for(int a=1;a<=last-S;++a) {
        jump=(3*jump)&(N-1);
        queries(fp,a,last,jump);
        if(a%20==0) {
            std::fflush(fp);
            std::printf("a=%d, %.2f s\n",a,double(std::clock())/CLOCKS_PER_SEC);
            std::fflush(stdout);
        }
    }
    return std::fclose(fp) ? 4:0;
}
