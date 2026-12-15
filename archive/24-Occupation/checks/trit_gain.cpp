// Prefix gain for the upper tail. Usage: trit_gain H FILE.csv.
// Traverse trits. At a node keep the decreasing thresholds of improving maxima.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <string>
#include <vector>
using U=uint64_t;
using W=unsigned __int128;
using S=int64_t;
constexpr int MAX=37, DIM=MAX+1;
struct Item { S x; int h,d; };
struct Step { int d; U val; };
using Row=std::vector<Item>;
Row child[DIM][3];
std::vector<Step> top[DIM+1];
std::vector<U> band;
U power[DIM],height[DIM][DIM];
int upto[DIM][DIM],k;
W means[DIM][DIM*DIM];
U kept[DIM][DIM*DIM],count_item[DIM];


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
    power[0]=1;
    for(int a=1;a<=k;++a) power[a]=3*power[a-1];
    for(int h=0;h<=k;++h) for(int a=0;a<=h;++a) {
        U v=power[a]<<(k-h);
        height[a][h]=v;
        if(v<=(U(1)<<k)) band.push_back(v);
    }
    std::sort(band.begin(),band.end());
    for(int h=0;h<=k;++h) for(int a=0;a<=h;++a)
        upto[a][h]=int(std::upper_bound(band.begin(),band.end(),height[a][h])-band.begin())-1;
}

U query(const std::vector<Step>& f,int d) {
    for(size_t i=f.size();i>0;--i) if(f[i-1].d>=d) return f[i-1].val;
    return 0;
}

void put(std::vector<Step>& f,int d,U v) {
    size_t p=0;
    while(p<f.size() && f[p].d>d) ++p;
    if((p && f[p-1].val>=v) || (p<f.size() && f[p].d==d && f[p].val>=v)) return;
    size_t q=p;
    while(q<f.size() && f[q].val<=v) ++q;
    if(q==p) f.insert(f.begin()+p,{d,v});
    else {
        f[p]={d,v};
        f.erase(f.begin()+p+1,f.begin()+q);
    }
}

void scan(int a, Row& row) {
    count_item[a]+=row.size();
    auto &f=top[a+1];
    f=top[a];
    if(row.size()>1) std::sort(row.begin(),row.end(),[](Item x,Item y){return x.h<y.h;});
    for(size_t p=0,q;p<row.size();p=q) {
        int h=row[p].h;
        U val=height[a][h];
        int d=row[p].d;
        // Equal lengths at equal odd counts never reduce one another's gain.
        for(q=p;q<row.size() && row[q].h==h;++q) {
            int e=row[q].d;
            U prev=query(f,e);
            if(val>prev) {
                ++kept[h][e];
                means[h][e]+=W(val-prev)*power[k-a];
            }
            d=std::max(d,e);
        }
        put(f,d,val);
    }
    if(a==k) return;
    for(auto &r:child[a]) r.clear();
    for(auto w:row) {
        S u=w.x;
        for(int h=w.h+1;h<=k;++h) {
            int d=std::min(w.d,upto[a][h-1]);
            if(power[a+1+k-h]<=query(f,d)) break;
            u*=2;
            S base=S(1)<<h;
            int digit=int(((1-u)*(h&1 ? -1:1)%3+3)%3);
            S v=u+digit*base-1;
            assert(v%3==0 && -3*base<=v && v<3*base);
            child[a][digit].push_back({v/3,h,d});
        }
    }
    for(auto &r:child[a]) if(!r.empty()) scan(a+1,r);
}

int main(int argc,char** argv) {
    if(argc!=3) return 1;
    k=std::atoi(argv[1]);
    if(k<1 || k>MAX) return 2;
    init();
    Row root{{0,0,int(band.size())-1}};
    scan(0,root);
    std::FILE* fp=nullptr;
#ifdef _MSC_VER
    fopen_s(&fp,argv[2],"w");
#else
    fp=std::fopen(argv[2],"w");
#endif
    if(!fp) return 3;
    std::fprintf(fp,"kind,k,index,threshold,count,mass\n");
    for(int h=0;h<=k;++h) {
        for(size_t i=0;i<band.size();++i) if(means[h][i])
            std::fprintf(fp,"gain,%d,%d,%llu,%llu,%s\n",k,h,
                   (unsigned long long)band[i],(unsigned long long)kept[h][i],
                   decimal(means[h][i]).c_str());
        std::fprintf(fp,"depth,%d,%d,0,%llu,0\n",k,h,(unsigned long long)count_item[h]);
    }
    if(std::fclose(fp)) return 4;
    std::printf("H=%d, %.3f seconds\n",k,double(std::clock())/CLOCKS_PER_SEC);
    return 0;
}
