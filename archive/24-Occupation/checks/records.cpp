// All changes of the maximum inverse slope, ordered by ternary depth.
// No real height cutoff. Usage: records K FILE.csv.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <vector>
using U = unsigned long long;
using W = unsigned __int128;
using S = int64_t;
constexpr int MAX=48,D=MAX+1;
struct Item {S x; int h;};
using Row=std::vector<Item>;
Row child[D][3];
W pow3[D],score[D][D],bound[D][D];
U counts[D][D][D][D];
int cap;
void scan(int a,const Row &row,int prev_a,int prev_h) {
    int shortest=row.front().h;
    for(const auto& w:row) shortest=std::min(shortest,w.h);
    if(score[a][shortest]>score[prev_a][prev_h]) {
        ++counts[prev_a][prev_h][a][shortest];
        prev_a=a;
        prev_h=shortest;
    }
    if(a==cap) return;
    auto &out=child[a];
    for(auto &r:out) r.clear();
    W best=score[prev_a][prev_h];
    for(auto w:row) {
        S u=w.x;
        for(int h=w.h+1;h<=cap && bound[a+1][h]>best;++h) {
            u*=2;
            S base=S(1)<<h;
            int digit=int(((1-u)*(h&1 ? -1:1)%3+3)%3);
            S v=u+digit*base-1;
            assert(v%3==0 && -3*base<=v && v<3*base);
            out[digit].push_back({v/3,h});
        }
    }
    for(auto &r:out) if(!r.empty()) scan(a+1,r,prev_a,prev_h);
}
int main(int argc,char **argv) {
    if(argc!=3) return 1;
    cap=std::atoi(argv[1]);
    if(cap<1 || cap>MAX) return 2;
    pow3[0]=1;
    for(int i=1;i<=cap;++i) pow3[i]=3*pow3[i-1];
    for(int i=0;i<=cap;++i) for(int h=i;h<=cap;++h) {
        score[i][h]=pow3[i]<<(cap-h);
        bound[i][h]=pow3[i+cap-h];
    }
    scan(0,Row{{0,0}},0,0);
    std::FILE* fp=nullptr;
#ifdef _MSC_VER
    fopen_s(&fp,argv[2],"w");
#else
    fp=std::fopen(argv[2],"w");
#endif
    if(!fp) return 3;
    std::fprintf(fp,"k,prev_a,prev_h,a,h,count\n");
    for(int i=0;i<=cap;++i) for(int j=i;j<=cap;++j)
        for(int a=i+1;a<=cap;++a) for(int h=a;h<=cap;++h) if(counts[i][j][a][h])
            std::fprintf(fp,"%d,%d,%d,%d,%d,%llu\n",cap,i,j,a,h,counts[i][j][a][h]);
    if(std::fclose(fp)) return 4;
    std::printf("K=%d, %.3f seconds\n",cap,double(std::clock())/CLOCKS_PER_SEC);
    std::fflush(stdout);
    return 0;
}
