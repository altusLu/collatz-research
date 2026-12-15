// C++17. Exact counts, long double summaries.  Run without -DNDEBUG.
#include <cassert>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
U step(U n, int sign){
    if(!(n%2)) return n/2;
    assert(n<=(numeric_limits<U>::max()-1)/3);
    return sign>0?(3*n+1)/2:(3*n-1)/2;
}
vector<unsigned> dual(int j){
    unsigned m=1u<<j;
    vector<unsigned> w(m), id(m,m), comp(m);
    for(unsigned a=0;a<m;++a){
        U x=a+1; unsigned r=0;
        for(int b=0;b<j;++b){ r|=(x&1)<<b; x=step(x,1); }
        assert(id[r]==m); id[r]=a; w[a]=r;
    }
    for(unsigned a=0;a<m;++a) comp[a]=id[(m-1)^w[a]];
    for(unsigned a=0;a<m;++a)assert(comp[comp[a]]==a && comp[a]!=a);
    // For -1 and +11 the induced complement differs. Compute by scaling.
    return comp;
}
void emit(ofstream &out,int A,int L,const vector<unsigned>& counts,
          const array<U,11>& congr){
    int j=L/2;unsigned m=1u<<j; U size=U(1)<<L, R=size/m;
    vector<unsigned> c=dual(j);
    // r -> A*r mod 2^j conjugates +1 to +A. r uses 1-based representatives.
    auto toA=[&](unsigned a){return unsigned((static_cast<int64_t>(a+1)*A-1)&(m-1));};
    U tot=0, sumv=0, sumdiff=0, opposed=0;
    for(unsigned a=0;a<m;++a){
        U x=counts[toA(a)],y=counts[toA(c[a])];
        tot+=x; sumv+=x*(R-x); sumdiff+=(max(x,y)-min(x,y))*(max(x,y)-min(x,y));
        opposed+=x*(R-y)+y*(R-x);
        if(A==11) assert(R-x <= (R+10)/11);
    }
    assert(opposed==2*sumv+sumdiff);
    long double d=(long double)tot/size, v=d*(1-d), b=(long double)sumv/(R*size);
    long double lo=1,hi=0;
    for(unsigned a=0;a<11;++a){
        long double p=(long double)congr[a]/((size+10-a)/11);
        lo=min(lo,p);hi=max(hi,p);
    }
    if(A==11)assert(b+1e-15L>=(1-((R+10)/11)/(long double)R)*(1-d));
    out<<A<<","<<L<<","<<tot<<","<<d<<","<<v<<","<<b<<","<<2*b<<","
        <<(long double)opposed/(R*size)<<","<<(long double)sumdiff/(R*size)<<","
        <<(v>0?b/v:0)<<","<<hi-lo<<"\n";
}
int main(int argc, char**argv){
    int top=argc>1?stoi(argv[1]):24;
    if(top<10||top>28)return 1;
    const U N=U(1)<<top;
    ofstream out("prefix.csv");out<<setprecision(16);
    out<<"A,L,high_count,delta,V,B,within_disagreement,opposite_disagreement,odd_component_sq,B_over_V,mod11_range\n";
    {
        vector<uint16_t> D(N+1);
        for(U n=3;n<=N;++n){
            U x=n; unsigned d=0;
            for(unsigned i=0;x>=n;++i){
                assert(i<100000); d+=!(x&1); x=step(x,1);
            }
            assert(d+D[x]<65536); D[n]=d+D[x];
        }
        for(int L=10;L<=top;++L)for(int A:{1,11}){
            unsigned m=1u<<(L/2);vector<unsigned> ct(m);array<U,11> mod{};
            for(U n=1;n<=(U(1)<<L);++n){
                bool high=A==1?D[n]>8*L:(n%11!=0||D[n/11]>8*L);
                if(high){ ++ct[(n-1)%m];++mod[(n-1)%11]; }
            }
            emit(out,A,L,ct,mod);
        }
    }
    {
        vector<uint8_t> basin(N+1);
        basin[1]=1;basin[5]=2;basin[17]=3;
        for(U n=2;n<=N;++n){
            if(basin[n])continue;
            U x=n;
            for(unsigned i=0;x>=n&&x!=5&&x!=17;++i){
                assert(i<100000); x=step(x,-1);
            }
            assert(x<=N&&basin[x]);basin[n]=basin[x];
        }
        for(int L=10;L<=top;++L){
            unsigned m=1u<<(L/2);vector<unsigned> ct(m);array<U,11> mod{};
            for(U n=1;n<=(U(1)<<L);++n)
                if(basin[n]!=1){++ct[(n-1)%m];++mod[(n-1)%11];}
            emit(out,-1,L,ct,mod);
        }
        for(U start:{1,5,17}){
            U x=start;unsigned count=0;
            do{ x=step(x,-1);assert(x>=start&&++count<=100); }while(x!=start);
            cout<<"negative offset cycle minimum="<<start<<", length="<<count<<"\n";
        }
    }
    cout<<"Enumerated integers 1 to "<<N<<" for +1 and -1. Scaled height classification for +11.\n";
}
