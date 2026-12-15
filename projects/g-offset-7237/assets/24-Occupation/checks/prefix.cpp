// First visits and cycle labels for original same-prefix samples.
// clang++ -O3 -std=c++17 prefix.cpp -o prefix
// prefix max_N output.csv
#include <algorithm>
#include <string>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;
using Byte = unsigned char;
struct Cell {std::uint32_t n{},a{},b{};};
void guard(bool x) {
    if (!x) {std::cerr<<"range, orbit or count assertion failed\n";std::abort();}
}
W step(W x, int d) {
    guard(x && !(x>>125));
    if(!(x&1)) return x/2;
    return (d==-1 ? 3*x-1 : 3*x+unsigned(d))/2;
}
// For +1 classify visits to 5 (1) versus arrival at 1 without 5 (2).
// In controls classify by the two supplied cycle minima or another component.
Byte find_label(U x, int d, U a, U b, const std::vector<Byte>& known) {
    W y=x, saved=x;
    for (unsigned j=1; j<=100000; ++j) {
        if (y==a) return 1;
        if (y==b) return 2;
        if (y<x) {
            guard(known[U(y)]!=0);
            return known[U(y)];
        }
        if ((j&(j-1))==0) saved=y;
        y=step(y,d);
        if(y==saved) {
            // A complete repeat segment has avoided a and b.
            guard(d!=1);
            return 3;
        }
    }
    guard(false);
    return 0;
}
int main(int argc, char** argv) {
    guard(argc==3);
    int cap=std::stoi(argv[1]);
    guard(6<=cap && cap<=30);
    std::ofstream f(argv[2],std::ios::binary);
    guard(bool(f));
    f<<"d,N,k,population,a,b,pairs,ap,bp,aa,ab,bb,minimum,maximum,alt_pop,alt_a,alt_b\n";
    for(int d:{1,-1,5,7237}) {
        U a=d==1?5:(d==7237?125:1), b=d==1?1:(d==-1?5:(d==5?19:119));
        std::vector<Byte> known((U(1)<<cap)+1);
        U last=0;
        for(int N=1;N<=cap;++N) {
            U hi=U(1)<<N;
            int i=N+1, k=13*i/25;
            for(int j=1;j*j<=i;++j) ++k;
            k=std::min(k,N);
            U classes=U(1)<<k;
            std::vector<Cell> cells(classes);
            for(U x=1;x<=hi;++x) {
                if(d>1 && x%unsigned(d)==0) continue;
                if(x>last) known[x]=find_label(x,d,a,b,known);
                Byte r=known[x];
                guard(r==1 || r==2 || r==3);
                Cell& c=cells[(x-1)&(classes-1)];
                c.n++;c.a+=r==1;c.b+=r==2;
            }
            last=hi;
            U pop=0,na=0,nb=0,pairs=0,ap=0,bp=0,aa=0,ab=0,bb=0;
            U loCount=hi,hiCount=0;
            for(const auto& c:cells) {
                U size=c.n,l=c.a,r=c.b;
                guard(size>=l+r);
                pop+=size;na+=l;nb+=r;
                pairs+=size*size;ap+=l*size;bp+=r*size;
                aa+=l*l;ab+=l*r;bb+=r*r;
                loCount=std::min(loCount,size);
                hiCount=std::max(hiCount,size);
            }
            guard(pop==hi-(d>1?hi/unsigned(d):0));
            guard(hiCount<=loCount+1 && aa+ab<=ap && bb+ab<=bp);
            guard(W(aa)*pairs>=W(ap)*ap && W(bb)*pairs>=W(bp)*bp);
            const auto& alt=cells.front();
            f<<d<<','<<N<<','<<k<<','<<pop<<','<<na<<','<<nb<<','<<pairs<<','<<ap<<','
             <<bp<<','<<aa<<','<<ab<<','<<bb<<','<<loCount<<','<<hiCount<<','
             <<alt.n<<','<<alt.a<<','<<alt.b<<'\n';
            if(N>=20) {std::cerr<<d<<" "<<N<<" ok\n";f.flush();}
        }
    }
    f.close();guard(bool(f));
}
