/* Two lower-half points, one clock per scale.  C++17, about 260 MiB.
   A capped clock means strictly later than the largest tested window. */
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using U=std::uint64_t;
using I=std::uint32_t;
using S=std::int64_t;
constexpr I LAST=28, CAP=5*LAST+1;
static S sq(S x){return x*x;}

void run(int sign){
    std::vector<std::uint8_t> K((1u<<LAST)+1);
    for(I x=2;x<K.size();++x){
        U y=x;
        I j=0;
        while(y>=x && j<CAP){
            if(y&1){
                if(y>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("orbit");
                y=(sign==1 ? 3*y+1 : 3*y-1)/2;
            } else y/=2;
            ++j;
        }
        K[x]=std::uint8_t(j==CAP ? CAP : std::min(CAP,j+K[y]));
    }
    for(I i=10;i<=LAST;++i){
        I k=i*13/25,j=0;
        while((j+1)*(j+1)<=i) ++j;
        k+=j;
        const I M=1u<<(i-1),P=1u<<k,R=M/P;
        std::vector<S> g(P),u(P),r(P),raw(P);
        S flip=0,small=0,late=0,top=0,changed=0;
        // x walks through odd/even pairs. ell is the least number
        // of doublings into (M,2M], so the clock on 1 is handled too.
        I ell=i;
        for(I x=1;x<=2*M;x+=2){
            while(x>(2*M>>ell)) --ell;
            bool a=K[x]+ell>5*i;
            if(x+1>(2*M>>ell)) --ell;
            bool b=K[x+1]+ell>5*i;
            I c=(x-1)&(P-1);
            auto& group=x<=M ? g : u;
            group[c]+=a;
            group[c+1]+=b;
            r[c]+=int(a)-int(b);
            flip+=(a!=b);
            if(x<=M){
                raw[c]+=K[x]>5*i;
                raw[c+1]+=K[x+1]>5*i;
                small+=(a!=b);
                late+=int(a)+int(b);
                changed+=(a && K[x]<=5*i)+(b && K[x+1]<=5*i);
            } else top+=int(a)+int(b);
        }
        S D=0,V=0,energy=0,corr=0,rawV=0,rawD=0;
        for(I c=0;c<P;++c){
            S a=g[c/2],b=g[c/2+P/2];
            if(g[c]+u[c]!=a+b+r[c]) throw std::logic_error("doubling");
            D+=g[c]*(R-u[c]);
            V+=g[c]*(R-g[c]);
            energy+=sq(g[c]-a)+sq(g[c]-b);
            corr+=g[c]*r[c];
            rawV+=raw[c]*(R-raw[c]);
            rawD+=raw[c]*(R-u[c]);
        }
        if(energy%2 || D!=V+energy/2-corr || energy/2>3*V+small*R ||
            D>4*V+(small+flip)*R || D<V-flip*R ||
            rawV>V+changed*R || V>rawV+changed*R || rawD>D || D-rawD>changed*R)
            throw std::logic_error("variance");
        std::cout<<sign<<','<<i<<','<<k<<','<<R<<','<<M<<','<<S(M)*R<<','
                 <<late<<','<<top<<','<<changed<<','<<V<<','<<energy/2<<','<<corr
                 <<','<<D<<','<<small<<','<<flip<<','<<rawV<<','<<rawD<<'\n';
    }
}
int main(){
    std::cout<<"sign,i,k,R,M,den,lower_slow,upper_slow,changed,within,doubling,correction,directional,flip_lower,flip_all,raw_within,raw_directional\n";
    run(1);
    run(-1);
}
