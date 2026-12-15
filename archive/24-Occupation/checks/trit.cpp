// Maximal short inverse slopes. Traverse only the occupied ternary cylinders.
// Usage: trit LENGTH FILE.csv. Clang or GCC with unsigned __int128, C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <string>
#include <vector>
using U = uint64_t;
using W = unsigned __int128;
using S = int64_t;
constexpr int MAX = 47, DIM = MAX+1, NB = 24;
struct Item { S x; int h, d; };
using Row = std::vector<Item>;
using Maxima = std::array<uint16_t, NB>;
std::array<Row,3> child[DIM];
std::vector<W> ranks;
std::vector<U> band;
W pow3[DIM], means[NB], leaves[DIM];
uint16_t rank_of[DIM][DIM], bound[DIM][DIM];
int upto[DIM][DIM], k;
U count_node[DIM], count_item[DIM];

std::string decimal(W v) {
    if (!v) return "0";
    // No 128-bit division on Windows. Convert four 32-bit limbs.
    std::string out;
    while (v) {
        W z=0;
        U carry=0;
        for(int i=3;i>=0;--i) {
            U a=(carry<<32)|uint32_t(v>>(32*i));
            z=(z<<32)|(a/10);
            carry=a%10;
        }
        out.push_back(char('0'+carry));
        v=z;
    }
    std::reverse(out.begin(),out.end());
    return out;
}

void init() {
    pow3[0]=1;
    for(int a=1;a<=k;++a) pow3[a]=3*pow3[a-1];
    ranks.push_back(0);
    for(int h=0;h<=k;++h) for(int a=0;a<=h;++a) {
        W v=pow3[a]<<(k-h);
        ranks.push_back(v);
        if(3*v>(W(2)<<k) && v<=(W(1)<<k)) band.push_back(U(v));
    }
    std::sort(ranks.begin(),ranks.end());
    std::sort(band.begin(),band.end());
    assert(band.size()<=NB && band.back()==(U(1)<<k));
    for(int h=0;h<=k;++h) for(int a=0;a<=h;++a) {
        W v=pow3[a]<<(k-h);
        rank_of[a][h]=uint16_t(std::lower_bound(ranks.begin(),ranks.end(),v)-ranks.begin());
        upto[a][h]=int(std::upper_bound(band.begin(),band.end(),v)-band.begin())-1;
        bound[a][h]=uint16_t(std::lower_bound(ranks.begin(),ranks.end(),pow3[a+k-h])-ranks.begin());
    }
}

// The cylinder is z=r+3^a z', 0<=r<3^a. An item is x+2^h z' after h
// inverse steps ending in an inverse odd step (except for the empty word).
void scan(int a, const Row& row, Maxima f) {
    ++count_node[a];
    count_item[a]+=row.size();
    for(auto w:row) {
        auto val=rank_of[a][w.h];
        for(int i=w.d;i>=0 && val>f[i];--i) {
            W inc=(ranks[val]-ranks[f[i]])*pow3[k-a];
            means[i]+=inc;
            leaves[a]+=inc;
            f[i]=val;
        }
    }
    if(a==k) return;
    auto &out=child[a];
    for(auto &r:out) r.clear();
    for(auto w:row) {
        S u=w.x;
        for(int h=w.h+1;h<=k;++h) {
            int d=std::min(w.d,upto[a][h-1]);
            if(d<0 || bound[a+1][h]<=f[d]) break;
            // h-w.h-1 inverse even steps, then one inverse odd step.
            u*=2;
            S base=S(1)<<h;
            int digit=int(((1-u)*(h&1 ? -1:1)%3+3)%3);
            S v=u+digit*base-1;
            assert(v%3==0 && -3*base<=v && v<3*base);
            out[digit].push_back({v/3,h,d});
        }
    }
    for(auto &r:out) if(!r.empty()) scan(a+1,r,f);
}

int main(int argc, char** argv) {
    if(argc!=3) return 1;
    k=std::atoi(argv[1]);
    if(k<0 || k>MAX) return 2;
    init();
    scan(0,Row{{0,0,int(band.size())-1}},Maxima{});
    std::FILE* fp=nullptr;
#ifdef _MSC_VER
    fopen_s(&fp,argv[2],"w");
#else
    fp=std::fopen(argv[2],"w");
#endif
    if(!fp) return 3;
    std::fprintf(fp,"kind,k,index,first,second,mass\n");
    W t=0,u=0;
    for(int i=0;i<int(band.size());++i) {
        std::fprintf(fp,"band,%d,%d,%llu,%llu,%s\n",k,i,
            (unsigned long long)(i ? band[i-1] : 0),
            (unsigned long long)band[i],decimal(means[i]).c_str());
        t+=means[i];
    }
    for(int a=0;a<=k;++a) {
        std::fprintf(fp,"depth,%d,%d,%llu,%llu,%s\n",k,a,
            (unsigned long long)count_node[a],(unsigned long long)count_item[a],
            decimal(leaves[a]).c_str());
        u+=leaves[a];
    }
    assert(t==u);
    if(std::fclose(fp)) return 4;
    std::printf("k=%d, %d bands, %.3f seconds\n",k,int(band.size()),double(std::clock())/CLOCKS_PER_SEC);
    return 0;
}
