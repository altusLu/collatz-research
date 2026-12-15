// Complete dyadic-source collision counts. No trajectory is cut off because of height.
// clang++ -O3 -std=c++17 critical.cpp -o critical
// Usage: critical MAX_M TABLE.csv
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
using R=std::vector<U>;
constexpr U top=std::numeric_limits<U>::max();
void check(bool b) {if(!b) throw std::runtime_error("range or invariant");}
U step(U x,int d) {
    if(!(x&1)) return x/2;
    W z=(d==-1 ? W(3)*x-1 : W(3)*x+unsigned(d))/2;
    check(z>=1 && z<top);
    return U(z);
}
R cycle(U x,int d) {
    std::map<U,std::size_t> where;
    R seq;
    while(where.emplace(x,seq.size()).second) {
        seq.push_back(x);
        x=step(x,d);
        check(seq.size()<10000);
    }
    seq.erase(seq.begin(),seq.begin()+where.at(x));
    std::sort(seq.begin(),seq.end());
    return seq;
}
struct Cell {U y,w;};
using Row=std::vector<Cell>;
Row push(const Row& a,int d) {
    Row b;
    b.reserve(a.size());
    std::size_t e=0,o=0,size=a.size();
    for (;;) {
        while(e<size && (a[e].y&1)) e++;
        while(o<size && !(a[o].y&1)) o++;
        if(o==size && e==size) break;
        U even=e<size ? a[e].y/2 : top, odd=o<size ? step(a[o].y,d) : top;
        U y=std::min(even,odd),w=0;
        if(even==y) w+=a[e++].w;
        if(odd==y) w+=a[o++].w;
        check(b.empty() || b.back().y<y);
        b.push_back({y,w});
    }
    return b;
}
void experiment(int d,int max_m,std::ostream& f) {
    R main=cycle(1,d), second;
    if(d!=1) second=cycle(d==-1? 5 : d==5 ? 19 : 119,d);
    for(int m=1;m<=max_m;m++) {
        U X=U(1)<<m;
        // Use a rational approximation only to locate the clock. The Python verifier
        // checks each chosen n by comparing integer powers.
        int n=m*481884/100000+1;
        Row a;
        a.reserve(X);
        for(U x=1;x<=X;x++) if(d<=1 || x%d!=0) a.push_back({x,1});
        U initial=a.size();
        for(int j=0;j<n;j++) a=push(a,d);
        U primary=0,others=0,collisions=0,other_cycle=0,secondary_pairs=0;
        U target=0,peak=0,cells=0;
        for(auto p:a) {
            if(std::binary_search(main.begin(),main.end(),p.y)) {
                primary+=p.w;
                continue;
            }
            cells++;
            others+=p.w;
            collisions+=p.w*p.w;
            if(p.w>peak) {target=p.y;peak=p.w;}
            if(std::binary_search(second.begin(),second.end(),p.y)) {
                other_cycle+=p.w;
                secondary_pairs+=p.w*p.w;
            }
        }
        check(primary+others==initial && collisions<=initial*initial);
        f<<d<<','<<m<<','<<n<<','<<initial<<','<<main.front()<<','<<main.size()<<','
         <<others<<','<<cells<<','<<collisions<<','<<target<<','<<peak<<','
         <<(second.empty()?0:second.front())<<','<<second.size()<<','
         <<other_cycle<<','<<secondary_pairs<<'\n';
        if(m%4==0 || m>=24) std::cerr<<d<<" m="<<m<<" n="<<n<<" P="<<collisions<<"\n";
    }
}
int main(int argc,char** argv) {
    if(argc!=3) return 2;
    int max_m=std::stoi(argv[1]);
    check(max_m>=1 && max_m<=28);
    std::ofstream f(argv[2],std::ios::binary);
    check(bool(f));
    f<<"d,m,n,sources,principal,length,remaining,endpoints,pairs,peak_at,peak,"
        "second,period,second_mass,second_pairs\n";
    for(int d:{1,-1,5,7237}) experiment(d,max_m,f);
    f.close();
    check(!f.fail());
}
