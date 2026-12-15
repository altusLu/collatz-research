/* Lower-half labels on ALL starts, i=10..30.  No classification by timeout.
   Requires C++17 and about 290 MiB. Stop if a clock is unknown or overflows. */
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using I = std::uint32_t;
using Code = std::uint16_t;
constexpr I memo_limit = 1u << 27, last = 30;
constexpr Code five = 65534, seventeen = 65535;

struct Orbits {
    int sign;
    std::vector<Code> K;
    explicit Orbits(int s) : sign(s), K(memo_limit+1) {
        for(I x=2; x<=memo_limit; ++x) {
            if(s<0 && x==5) K[x]=five;
            else if(s<0 && x==17) K[x]=seventeen;
            else K[x]=descend(x,x-1);
        }
    }
    Code descend(U z, I cap) const {
        I steps=0;
        while(z>cap) {
            if(++steps>10000) throw std::runtime_error("unclassified path");
            if(z&1) {
                if(z>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("path");
                z=(sign>0 ? 3*z+1 : 3*z-1)/2;
            } else z/=2;
        }
        Code n=K[z];
        if(n>=five) return n;
        if(n+steps>=five) throw std::overflow_error("clock");
        return Code(n+steps);
    }
    Code get(I x) const {return x<=memo_limit ? K[x] : descend(x,memo_limit);}
};

struct Cell {
    I b5=0, b17=0;
    I slow[4]{};
};
struct Row {
    U late=0, mixed=0, minority=0, variance=0, late_fast=0, basin_fast=0;
    U basin_late=0, v5=0, v17=0, within_permanent=0, mixed_permanent=0;
};

static void group(const Orbits& data, I i) {
    I j=0;
    while((j+1)*(j+1)<=i) ++j;
    I k=13*i/25+j, P=1u<<k, M=1u<<(i-1), R=M/P;
    const std::array<I,4> T{5*i,8*i,12*i,i*i};
    std::vector<Cell> cells(P);
    U sum=0, square=0, b5=0, b17=0;
    I longest=0, witness=0;
    for(I x=1; x<=M; ++x) {
        Code d=data.get(x);
        Cell& g=cells[(x-1)&(P-1)];
        if(d==five){++g.b5;++b5;}
        else if(d==seventeen){++g.b17;++b17;}
        else {
            sum+=d; square+=U(d)*d;
            if(d>longest){longest=d;witness=x;}
            for(I a=0; a<4; ++a) g.slow[a]+=d>T[a];
        }
    }
    for(I a=0; a<4; ++a) {
        Row z;
        for(auto const& g:cells) {
            U b=g.b5+g.b17, l=g.slow[a], f=R-b-l;
            z.late+=l;
            z.mixed+=(b+l>0 && f>0);
            z.minority+=std::min(b+l,f);
            z.variance+=(b+l)*f;
            z.late_fast+=l*f;
            z.basin_fast+=b*f;
            z.basin_late+=b*l;
            z.v5+=g.b5*(f+l);
            z.v17+=g.b17*(f+l);
            z.within_permanent+=b*(f+l);
            z.mixed_permanent+=(b>0 && b<R);
        }
        if(z.variance!=z.late_fast+z.basin_fast ||
           z.within_permanent!=z.v5+z.v17 ||
           z.within_permanent!=z.basin_fast+z.basin_late) throw std::logic_error("split");
        std::cout<<data.sign<<','<<i<<','<<k<<','<<P<<','<<R<<','<<M<<','<<a<<','<<T[a]
          <<','<<U(M)*R<<','<<b5<<','<<b17<<','<<z.late<<','<<z.mixed<<','<<z.minority
          <<','<<z.variance<<','<<z.late_fast<<','<<z.basin_fast<<','<<z.basin_late
          <<','<<z.v5<<','<<z.v17<<','<<z.within_permanent<<','<<z.mixed_permanent
          <<','<<sum<<','<<square<<','<<longest<<','<<witness<<'\n';
    }
}

int main() {
    std::cout<<"sign,i,k,P,R,M,rule,T,den,b5,b17,finite_late,mixed,minority,within,"
               "late_fast,basin_fast,basin_late,v5,v17,permanent,mixed_permanent,"
               "finite_sum,finite_squares,max_K,first_max\n";
    for(int s:{1,-1}) {
        Orbits data(s);
        for(I i=10;i<=last;++i) group(data,i);
    }
}
