// Deterministic terminal comparisons, with a shared prefix of the two time windows.
// clang++ -O3 -std=c++17 -pthread edges.cpp -o edges
// edges max_bits threads table.csv late.csv
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <thread>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;
constexpr int B=12;
struct Jump {U power, end;};
struct End {W x[2]; bool ring[2];};
struct Row {
    U total=0, first=0, second=0, both=0, sync=0, sync_out=0;
    void add(bool a, bool b, bool eq) {
        total++; first+=a; second+=b; both+=a&&b;
        sync+=eq; sync_out+=eq&&!a;
    }
    void merge(const Row& b) {
        total+=b.total; first+=b.first; second+=b.second;
        both+=b.both; sync+=b.sync; sync_out+=b.sync_out;
    }
};
using Stats=std::array<std::array<Row,2>,2>;
struct Late {int kind; U x,y;};

void guard(bool valid) {if(!valid) {std::cerr<<"range or count assertion failed\n";std::abort();}}
U step(U x,int d) {
    guard(x<(U(1)<<61));
    if(!(x&1)) return x/2;
    return (d<0 ? 3*x-1 : 3*x+unsigned(d))/2;
}
struct System {
    int d;
    std::vector<Jump> jumps[B+1];
    std::vector<unsigned char> on;
    explicit System(int delta):d(delta) {
        for (int j=1;j<=B;j++) for(U i=0;i<(U(1)<<j);i++) {
            U x=i,mul=1;
            for(int t=0;t<j;t++) {if(x&1) mul*=3;x=step(x,d);}
            guard(mul<(U(1)<<20) && x<(U(1)<<32));
            jumps[j].push_back({mul,x});
        }
        U y=1;
        std::map<U,int> seen;
        while(seen.emplace(y,1).second) {
            y=step(y,d);
            guard(y>0 && seen.size()<=10000);
        }
        U start=y;
        do {
            guard(y < (U(1)<<27));
            if(y>=on.size()) on.resize(y+1);
            on[y]=1;
            y=step(y,d);
        } while(y!=start);
    }
    W move_steps(W x,int n) const {
        while(n>0) {
            const int j=std::min(n,B);
            const Jump &v=jumps[j][U(x)&((1u<<j)-1)];
            x>>=j;
            guard((x>>106)==0);
            x=x*v.power+v.end;
            n-=j;
        }
        return x;
    }
    End evaluate(U x,int lo,int hi) const {
        End res;
        res.x[0]=move_steps(x,lo);
        res.x[1]=move_steps(res.x[0],hi-lo);
        for(int i=0;i<2;i++)
            res.ring[i]=res.x[i]<on.size() && on[U(res.x[i])];
        guard(!res.ring[0] || res.ring[1]);
        return res;
    }
    void batch(U begin,U end,int lo,int hi,Stats &stats,std::vector<Late>* late) const {
        for(U x=begin;x<end;x++) {
            if((d>1 && x%unsigned(d)==0) || (d<0 && x==1)) continue;
            End a=evaluate(x,lo,hi);
            for(int j=0;j<2;j++) {
                U y=j ? (d<0 ? 9*x-2 : 9*x+2*unsigned(d)) : (d<0 ? x-1 : x+unsigned(d));
                guard(y>0 && (d<=1 || y%unsigned(d)!=0));
                End z=evaluate(y,lo,hi);
                for(int i=0;i<2;i++)
                    stats[j][i].add(a.ring[i],z.ring[i],a.x[i]==z.x[i]);
                if(late && a.x[1]!=z.x[1] && !(a.ring[1] && z.ring[1]))
                    late->push_back({j,x,y});
            }
        }
    }
};

int first_one(W x) {
    int i=0;
    while(x!=1) {
        guard(i<100000 && x>0 && (x>>125)==0);
        x=(x&1)?(3*x+1)/2:x/2;
        i++;
    }
    return i;
}

int main(int argc,char **argv) {
    guard(argc==5);
    const int M=std::stoi(argv[1]), workers=std::stoi(argv[2]);
    guard(1<=M && M<=31 && 1<=workers && workers<=16);
    std::ofstream out(argv[3],std::ios::binary);
    std::ofstream cert(argv[4],std::ios::binary);
    guard(bool(out) && bool(cert));
    cert<<"pair,t,other,Ht,Hother\n";
    out<<"d,N,pair,n,population,main1,main2,both,equal,equal_out,xor,separate\n";
    for(int d:{1,-1,5,7237}) {
        System sys(d);
        for(int N=1;N<=M;N++) {
            U X=U(1)<<N;
            int t=1;
            while(t*t*t<N*N) t++;
            // The verifier tests the central ceiling with exact integer powers.
            const int center=481884*N/100000+1;
            int lo=center+t, hi=center+16*N;
            int threads=N<17?1:workers;
            std::vector<std::thread> handles;
            std::vector<Stats> counters(threads);
            std::vector<std::vector<Late>> late(threads);
            for(int j=0;j<threads;j++) {
                U a=1+X*j/threads,b=1+X*(j+1)/threads;
                handles.emplace_back([&,a,b,j](){
                    sys.batch(a,b,lo,hi,counters[j],(d==1 && N==M)?&late[j]:nullptr);
                });
            }
            for(auto &h:handles) h.join();
            for(const auto &block:late) for(auto p:block)
                cert<<p.kind<<','<<p.x<<','<<p.y<<','<<first_one(p.x)<<','<<first_one(p.y)<<'\n';
            Stats sums{};
            for(auto &item:counters) for(int j=0;j<2;j++) for(int i=0;i<2;i++)
                sums[j][i].merge(item[j][i]);
            for(int j=0;j<2;j++) for(int i=0;i<2;i++) {
                Row z=sums[j][i];
                U flip=z.first+z.second-2*z.both;
                U apart=z.total-z.both-z.sync_out;
                guard(flip<=apart && apart<=z.total);
                out<<d<<','<<N<<','<<j<<','<<(i?hi:lo)<<','<<z.total<<','
                   <<z.first<<','<<z.second<<','<<z.both<<','<<z.sync<<','
                   <<z.sync_out<<','<<flip<<','<<apart<<'\n';
            }
            if(N>=20) {out.flush();std::cerr<<d<<" "<<N<<" ok\n";}
        }
    }
    out.close();
    cert.close();
    guard(bool(out) && bool(cert));
}
