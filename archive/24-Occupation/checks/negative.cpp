// Exact count of the moving negative tail using the first-hit tree of 4.
// negative MAX_BITS THREADS OUTPUT.csv.  No assumption about eventual entry.
// clang++ -O3 -std=c++17 -pthread negative.cpp -o negative
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

using U=std::uint64_t;
using W=unsigned __int128;
using Row=std::vector<std::uint32_t>;
constexpr int CAP=63, TRITS=16, SHORT=44, HMAX=111, AMAX=30;
constexpr int times[]={0,4,9,14,19,24,28,33,38,43,48,53,57,62,67,72,77,81,86,91,96,101,106,110,115,120,125,130,134,139,144,149,154,159,163,168,173,178,183,187,192,197,202,207,212,216,221,226,231,236,240,245,250,255,260,265,269,274,279,284,289,293,298,303};
static void check(bool p){if(!p)throw std::runtime_error("negative tail invariant");}
static U pw[AMAX+1];
struct Compact{
    std::vector<std::uint8_t> v8;
    std::vector<std::uint16_t> v16;
    Row v32;
    void assign(const Row& v){
        auto high=*std::max_element(v.begin(),v.end());
        if(high<256)v8.assign(v.begin(),v.end());
        else if(high<65536)v16.assign(v.begin(),v.end());
        else v32=v;
    }
    inline U get(U i)const{
        if(!v8.empty())return v8[i];
        if(!v16.empty())return v16[i];
        return v32[i];
    }
};
static Compact counts[SHORT+1][TRITS+1];
static void build(){
    pw[0]=1;
    for(int i=1;i<=AMAX;i++)pw[i]=3*pw[i-1];
    Row prev[TRITS+1];
    prev[0]={1};
    for(int t=1;t<=SHORT;t++){
        for(int a=std::min(t,TRITS);a>=1;a--){
            U m=pw[a],l=pw[a-1];
            Row row(m);
            if(a<t){
                const Row& v=prev[a];
                for(U i=0;i<m;i++)row[i]=v[2*i<m?2*i:2*i-m];
            }
            const Row& lower=prev[a-1];
            for(U i=0;i<l;i++){
                U j=2*i+1;
                row[3*i+2]+=lower[j<l?j:j-l];
            }
            counts[t][a].assign(row);
            prev[a].swap(row);
        }
    }
}
// Query a specific odd count, after d steps, for all sources <= 2^l.
// Split only while more steps or more odd inputs are required.
static inline U trit(W z,U m){
    if(!(z>>64))return U(z)%m;
    return (((U(z>>64)%m)*((U(0)-m)%m))%m+U(z)%m)%m;
}
static U solve(int l,int d,int a,W z){
    if(d<a)return 0;
    if(d<=l && z>(W(pw[a])<<(l-d)))return 0;
    if(a==0)return d<=l && z<=(W(1)<<(l-d));
    if(d<=l && d<=SHORT && a<=TRITS)
        return counts[d][a].get(trit(z,pw[a]));
    U total=0;
    // Locate the first odd predecessor in the remaining inverse word.
    // z=0 mod 3 has no such predecessor.
    unsigned c=unsigned(z%3);
    if(!c)return 0;
    int g=(c==2)?1:2;
    for(;g<=d-a+1;g+=2){
        W child=((z<<g)-1)/3;
        total+=solve(l,d-g,a-1,child);
    }
    return total;
}

struct Query{int l,n,r,h,a;U answer;};
int main(int argc,char** argv){
    check(argc==4);
    int L=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(1<=L&&L<=CAP&&1<=threads&&threads<=16);
    auto start=std::chrono::steady_clock::now();
    build();
    std::vector<Query> work;
    for(int l=1;l<=L;l++){
        int n=times[l],q=0;
        while((2<<q)<=n)q++;
        int r=1;while(r*r<n*q)r++;
        int k=(n-r)/2;
        work.push_back({l,n,r,0,0,U((n+1)/2<=k)});
        work.push_back({l,n,r,1,0,U(n/2<=k)});
        for(int h=2;h<=std::min(HMAX,n);h++){
            int top=std::min(h-2,k-(n-h+1)/2);
            for(int a=0;a<=std::min(top,AMAX);a++)
                if((W(81)<<h)<W(121)*(W(pw[a])<<l))
                    work.push_back({l,n,r,h,a,0});
        }
    }
    std::atomic<int> id{int(work.size())-1};
    std::vector<std::thread> pool;
    std::cerr<<work.size()<<" rows, "<<std::chrono::duration<double>(
        std::chrono::steady_clock::now()-start).count()<<" s precompute\n";
    for(int i=0;i<threads;i++)pool.emplace_back([&](){
        for(;;){
            int pos=id.fetch_sub(1);
            if(pos<0)break;
            auto& v=work[pos];
            if(v.h>=2)v.answer=solve(v.l,v.h-2,v.a,4);
            if(!(pos%256))std::cerr<<pos<<" rows left, "<<std::chrono::duration<double>(
                std::chrono::steady_clock::now()-start).count()<<" s\n";
        }
    });
    for(auto& t:pool)t.join();
    std::ofstream out(argv[3],std::ios::binary);
    check(bool(out));
    out<<"bits,n,r,h,odd,count\n";
    for(const auto& v:work)out<<v.l<<','<<v.n<<','<<v.r<<','<<v.h<<','<<v.a<<','<<v.answer<<'\n';
    out.close();check(!out.fail());
    std::cerr<<L<<" bits, "<<std::chrono::duration<double>(
        std::chrono::steady_clock::now()-start).count()<<" seconds\n";
}
