// Integral arithmetic for the odd preimage potential and its one-step defect.
// clang++ -O3 -std=c++17 history.cpp -o history
// history 14 history.csv
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using U=std::uint64_t;
constexpr U S=U(1)<<30;
constexpr int B=128;
static void check(bool ok){if(!ok)throw std::runtime_error("history invariant");}
struct Row{U count=0,weight=0;};

int main(int argc,char** argv){
    check(argc==3);
    int dmax=std::stoi(argv[1]);
    check(1<=dmax&&dmax<=15);
    std::ofstream out(argv[2],std::ios::binary);
    out<<"depth,bin,count,sum\n";
    std::vector<U> grid;
    for(int v=0;v<B;v++)grid.push_back(v);
    for(int i=0;i<=39;i++)for(int j=B;j<2*B;j++)grid.push_back(U(j)<<i);
    std::vector<U> p{0,S,S};
    unsigned m=3;
    for(int d=1;d<=dmax;d++){
        unsigned n=3*m;
        std::vector<U> next(n);
        std::vector<Row> table(grid.size());
        U total=0,peak=0;
        for(unsigned z=1;z<n;z++)if(z%3){
            int e=z%3==2?1:2;
            unsigned x=(z<<e)%n;
            U a=0;
            for(;e<=16;e+=2,x=x*4%n)if((x/3)%3){
                check(x%3==1);
                U gain=(3*p[x/3])>>e;
                if(gain>a)a=gain;
            }
            U r=S+a;
            check(r>=p[z%m]&&r<2048*S&&a>=3*S/16);
            next[z]=r;
            U w=r-p[z%m]+2;
            check(w<2048*S);
            // First grid point g with 256*g >= 375*w.
            auto it=std::lower_bound(grid.begin(),grid.end(),(375*w+255)/256);
            check(it!=grid.end());
            auto& row=table[it-grid.begin()];
            check(row.weight<=std::numeric_limits<U>::max()-w);
            row.count++;row.weight+=w;peak=std::max(peak,w);total++;
        }
        check(total==2*m);
        for(unsigned j=0;j<table.size();j++){
            const auto& r=table[j];
            if(r.count)out<<d<<','<<j<<','<<r.count<<','<<r.weight<<'\n';
        }
        std::cerr<<d<<" "<<total<<" "<<peak<<"\n";
        m=n;p.swap(next);
    }
    out.close();check(!out.fail());
}
