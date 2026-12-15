// Capped weak components and shortest-window minima for the four systems.
// Usage: height BITS FILE.csv. C++17, integer arithmetic only.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
using U=unsigned long long;
constexpr U P=U(1)<<59;
std::vector<int> parent;
int b,B;
int root(int x) {
    assert(x>0 && x<=B && parent[x]);
    while(x!=parent[x]) {
        parent[x]=parent[parent[x]];
        x=parent[x];
    }
    return x;
}
int inverse(int y,int k,int &seen) {
    ++seen;
    int best=y;
    if(k) {
        if(2*y<=B) best=inverse(2*y,k-1,seen);
        int w=2*y-b;
        if(w>0 && w%3==0) best=std::min(best,inverse(w/3,k-1,seen));
    }
    return std::min(y,best);
}
void collect(std::FILE *fp,int k,int units,const std::vector<int>& loops) {
    int components=0,second=B+1,exit_count=0,seen=0,strict=0,first=B+1;
    U omega=0,short_w=0,cycles=0,sinks=0;
    for(int m=1;m<=B;++m) if(parent[m]==m) {
        omega+=P/m;
        ++components;
        if(m>1 && second>B) second=m;
    }
    for(auto x:loops) cycles+=P/root(x);
    for(int y=1;y<=B;y+=2) if(3*y+b>2*B && parent[y]) {
        ++exit_count;
        int m=root(y);
        int u=inverse(y,k,seen);
        assert(m<=u && root(u)==m);
        short_w+=P/u;
        sinks+=P/m;
        if(m<u) {
            ++strict;
            first=std::min(m,first);
        }
    }
    assert(seen<=units && components==exit_count+int(loops.size()));
    assert(omega==cycles+sinks && sinks>=short_w);
    std::fprintf(fp,"%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%llu,%llu,%llu\n",
        b,k,units,components,second,exit_count,int(loops.size()),seen,strict,first,
        omega,short_w,cycles);
}
void compute(std::FILE *fp,int bits) {
    int units=0;
    std::vector<int> loops;
    int d=std::abs(b);
    std::vector<char> unit(d);
    for(int i=0;i<d;++i) unit[i]=char(std::gcd(i,d)==1);
    for(int k=0;k<=bits;++k) {
        B=1<<k;
        for(int x=B/2+1;x<=B;++x) {
            if(!unit[x%d]) {parent[x]=0; continue;}
            ++units;
            parent[x]=(x&1 ? x : x/2);
            int w=2*x-b;
            if(w>0 && w%3==0) {
                assert(w/3<=x && (w/3)%2==1);
                int u=root(x),v=root(w/3);
                if(u==v) loops.push_back(x);
                else parent[std::max(u,v)]=std::min(u,v);
            }
        }
        collect(fp,k,units,loops);
        std::fflush(fp);
    }
    std::printf("b=%d checked to %d bits\n",b,bits);
    std::fflush(stdout);
}
int main(int argc,char**argv) {
    if(argc!=3) return 1;
    int bits=std::atoi(argv[1]);
    if(bits<0 || bits>28) return 2;
    std::FILE* fp=nullptr;
#ifdef _MSC_VER
    fopen_s(&fp,argv[2],"w");
#else
    fp=std::fopen(argv[2],"w");
#endif
    if(!fp) return 3;
    parent.resize((1<<bits)+1);
    std::fprintf(fp,"b,k,units,components,second,exits,cycles,seen,strict,first,omega,short,loop\n");
    for(int a:{1,-1,5,7237}) {b=a;compute(fp,bits);}
    return std::fclose(fp) ? 4 : 0;
}
