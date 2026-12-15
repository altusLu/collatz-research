// Independent audit of candidate counts for descent (40,28) and extend (48,28).
// Enumerate representatives in increasing order; use no inverse or gate rotation.
// clang++ -O3 -std=c++17 sieve.cpp -o sieve
// sieve output.csv
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using U=std::uint64_t;
using I=std::uint32_t;
constexpr unsigned b=28, p=48;
constexpr U B=U(1)<<b,L=U(1)<<(p-b),low=U(1)<<(40-b);
void check(bool ok){if(!ok) throw std::runtime_error("count check failed");}
struct Record {I y,omit;};

std::vector<I> counts(const std::vector<unsigned char>& f,U a,U q,U stride) {
    // At y count all q, q+stride, ... < L with f(y+a*q)=1.
    // Multiplication by stride*a (odd) traverses Z/LZ exactly once.
    const U mask=L-1;
    U count=0,past=q;
    for(;past<L;past+=stride) count+=f[(a*past)&mask];
    U m=(a*q)&mask,n=(a*past)&mask,step=(a*stride)&mask;
    std::vector<I> result(L);
    U y=0;
    for(U i=0;i<L;i++) {
        check(count<=L);
        result[y]=I(count);
        count-=f[(y+m)&mask];
        count+=f[(y+n)&mask];
        y=(y+step)&mask;
        if(!y) check(i==L-1);
    }
    check(y==0 && count==result[0]);
    return result;
}

int main(int argc,char** argv) {
    check(argc==2);
    std::ofstream file(argv[1],std::ios::binary);check(bool(file));
    std::array<U,p+1> threshold{};
    U pw=1;
    for(unsigned j=1;j<=p;j++) {
        threshold[j]=threshold[j-1];
        while(pw<=(U(1)<<j)) {pw*=3; ++threshold[j];}
    }
    std::array<std::vector<Record>,b+1> data;
    U base=0,skipped=0;
    for(U c=1;c<=B;++c) {
        U y=c,odd=0,scale=1;
        bool down=false,alive=true;
        for(unsigned j=1;j<=b;j++) {
            odd+=y%2;
            if(y%2) scale*=3;
            y=(y%2 ? 3*y+1 : y)/2;
            // descent.cpp only tests the representative at each level,
            // not the full c until level b. Recover that representative here.
            U q=(c-1)>>j;
            down|=y-scale*q<c-(q<<j);
            alive&=odd>=threshold[j];
            if(down && !alive) break;
        }
        // 2^28=1 (mod 3), so lifts excluded modulo 3 have q=2-c (mod 3).
        I omit=I(2-c%3);
        if(!down) {
            base++;
            skipped+=(low+2-omit)/3;
        }
        if(alive) data[odd].push_back({I(y%L),omit});
    }
    std::cerr<<"base "<<base<<" skipped "<<skipped<<"\n";
    check(base==4287281 && skipped==5853567643ULL);
    file<<"odd,prefixes,suffixes,all_survive,low_survive,smaller,direct\n";
    U D=1;
    for(unsigned a=0;a<=b;a++) {
        if(a) D*=3;
        if(data[a].empty()) continue;
        std::vector<unsigned char> f(L);
        U admissible=0;
        for(U v=0;v<L;v++) {
            U y=v,h=a;
            bool ok=true;
            for(unsigned j=b+1;j<=p;j++) {
                h+=y%2;
                if(h<threshold[j]) {ok=false;break;}
                y=(y%2 ? 3*y+1 : y)/2;
            }
            if(ok) {f[v]=1;admissible++;}
        }
        auto full=counts(f,D,low,1);
        std::array<std::vector<I>,3> drops;
        for(unsigned r=0;r<3;r++) drops[r]=counts(f,D,low+(r+3-low%3)%3,3);
        U included=0,omit=0;
        for(auto u:data[a]) {
            check(full[u.y]>=drops[u.omit][u.y] && full[u.y]<=admissible);
            included+=full[u.y];
            omit+=drops[u.omit][u.y];
        }
        U total=admissible*data[a].size();
        file<<a<<','<<data[a].size()<<','<<admissible<<','<<total<<','
            <<total-included<<','<<omit<<','<<included-omit<<'\n';
    }
    file.close();check(!file.fail());
    std::cerr<<"Independent prefix and surviving-lift counts completed.\n";
    return 0;
}
