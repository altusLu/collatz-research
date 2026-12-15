/* Sufficient statistics for the exact variance decomposition. stdout only.
   Build with C++17. At cap 28 memory stays below 600 MiB. */
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
using I=std::uint32_t;

U next_step(U n) {
    if (!(n&1)) return n/2;
    if (n>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("trajectory");
    return (3*n+1)/2;
}

struct Row {
    U classes=0,hit=0,square=0,between=0;
};

struct Cell {I n[2]={0,0};};

int main(int argc, char **argv) {
    const int cap=argc>1?std::stoi(argv[1]):28;
    if(cap<10||cap>28) return 2;
    std::vector<std::uint16_t> K((1u<<cap)+1);
    std::cout<<"L,k,t,a,classes,hit,square,split_product\n";
    for (int L=1;L<=cap;L++){
        const I N=1u<<L;
        for(I i=N/2+1;i<=N;i++){
            U z=i;
            int h=0;
            while(z>=i){
                z=next_step(z);
                if(++h>=10000) throw std::runtime_error("unresolved");
            }
            h+=K[z];
            if(h>65535) throw std::overflow_error("clock");
            K[i]=std::uint16_t(h);
        }
        if(L<10||L%2) continue;
        int b=L*13/25+int(std::sqrt(L));
        std::set<int,std::greater<int>> ks={L/4,L*13/25,b,3*L/4};
        int top=*ks.begin()+1;
        I mask=(1u<<top)-1;
        std::vector<Cell> cells(std::size_t{1}<<top);
        // The companion script checks the floor by exact integer powers.
        int cut[2]={int(2*L/std::log2(4./3)),8*L};
        for(I x=1;x<=N;x++){
            auto& c=cells[x&mask];
            c.n[0]+=K[x]<=cut[0];
            c.n[1]+=K[x]<=cut[1];
        }
        for(int k:ks){
            const I B=1u<<k;
            while(top>k+1){
                I half=1u<<(--top);
                for(I i=0;i<half;i++) for(int w=0;w<2;w++)
                    cells[i].n[w]+=cells[i+half].n[w];
            }
            std::array<std::array<Row,32>,2> tab{};
            for(I r=0;r<B;r++){
                U z=r;
                int a=0;
                for(int j=0;j<k;j++){a+=z&1; z=next_step(z);}
                for(int w=0;w<2;w++){
                    U l=cells[r].n[w], h=cells[r+B].n[w];
                    Row& v=tab[w][a];
                    v.classes++;
                    v.hit+=l+h;
                    v.square+=(l+h)*(l+h);
                    v.between+=l*h;
                }
            }
            for(int w=0;w<2;w++) for(int a=0;a<=k;a++){
                const auto& v=tab[w][a];
                std::cout<<L<<','<<k<<','<<cut[w]<<','<<a<<','<<v.classes<<','
                         <<v.hit<<','<<v.square<<','<<v.between<<'\n';
            }
        }
        std::cerr<<"Completed L="<<L<<'\n';
    }
}
