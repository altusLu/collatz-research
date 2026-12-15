// Integer upper envelope for the harmonic mass with x>2^43, 3<=y<2^20.
// columns TRITS OUTPUT.csv     5 <= TRITS <= 15.  No floating point.
// clang++ -O3 -std=c++17 columns.cpp -o columns
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U=std::uint64_t;
using W=unsigned __int128;
using Vec=std::vector<U>;
constexpr int N=106,L=43,B=20,S=47,A=52;
constexpr U R=U(1)<<B;

static void check(bool ok){if(!ok) throw std::runtime_error("invariant");}
static std::string str(W n){
    std::string s;
    do{s+=char('0'+n%10);n/=10;}while(n);
    std::reverse(s.begin(),s.end());
    return s;
}
static U ceildiv(W v,U d){
    check(d && d<(U(1)<<32) && v<(W(1)<<96));
    U z=U(v>>32),r=((z%d)<<32)+std::uint32_t(v);
    check((z/d)<(U(1)<<31));
    return ((z/d)<<32)+r/d+(r%d!=0);
}
static void next(Vec& tmp,Vec& a,const Vec& prev,U m){
    U u=m/3;
    for(U h=0;h<m;h++)tmp[h]=a[(2*h<m)?2*h:2*h-m];
    for(U j=0;j<u;j++){
        U r=2*j+1;
        if(r>=u)r-=u;
        tmp[3*j+2]+=std::max({prev[r],prev[r+u],prev[r+2*u]});
    }
    tmp.swap(a);
}
static void collect(int k,int t,const Vec& low,std::ofstream& out){
    for(int h=1;h<B;h++){
        W mass=0,sq=0;
        U peak=0;
        for(U y=std::max<U>(3,U(1)<<h);y<(U(2)<<h);y++){
            U z=low[y];
            peak=std::max(peak,z);
            check(z<(U(1)<<54));
            mass+=z;
            sq+=W(z)*z;
        }
        out<<k<<','<<t<<','<<h<<','<<str(mass)<<','<<str(sq)<<','<<peak<<'\n';
    }
}
int main(int argc,char** argv){
    check(argc==3);
    int k=std::stoi(argv[1]);
    check(k>=5&&k<=15);
    std::ofstream out(argv[2],std::ios::binary);
    check(bool(out));
    out<<"trits,n,h,mass,sq,peak\n";
    U m=1;
    for(int i=0;i<k;i++)m*=3;
    auto start=std::chrono::steady_clock::now();
    std::vector<Vec> rows(A+1,Vec(m,0));
    std::fill(rows[0].begin(),rows[0].end(),1);
    Vec tmp(m),low(2*R),work(2*R);
    std::vector<W> sums(R);
    W pow3[A+2];pow3[0]=1;
    for(int i=1;i<=A+1;i++)pow3[i]=3*pow3[i-1];
    // Before every update, low covers [3,R) and the upper boundary [R,2R).
    for(int t=1;t<=N;t++){
        for(U y=3;y<R;y++){
            U z=low[2*y];
            if(y%3==2)z+=low[(2*y-1)/3];
            check(z<(U(1)<<57));
            work[y]=z;
        }
        std::fill(sums.begin(),sums.end(),0);
        // t-th boundary terms.  3^a 2^L < y 2^t is necessary for x>2^L.
        check((pow3[A+1]<<L)>=(W(2*R)<<t));
        int last=0;
        while(last<A&&last<t&&(pow3[last+1]<<L)<(W(2*R)<<t))last++;

        for(int a=std::min(A,t);a>=1;a--)next(tmp,rows[a],rows[a-1],m);
        if(t+1+B>L){
            for(int a=0;a<=last;a++){
                W threshold=(pow3[a]<<L)>>t;
                if(threshold>=2*R-1)continue;
                U y=std::max(R,U(threshold)+1);
                U c=t>=S?U((pow3[a]+(W(1)<<(t-S))-1)>>(t-S)):U(pow3[a]<<(S-t));
                check(c>0&&c<=(U(1)<<25));
                U j=y%m;
                for(;y<2*R;y++){
                    if(j==m)j=0;
                    sums[y-R]+=W(rows[a][j++])*c;
                }
            }
        }
        for(U y=R;y<2*R;y++)work[y]=ceildiv(101*sums[y-R],100*y);
        low.swap(work);
        if(t>=70)collect(k,t,low,out);
        if(!(t%10)||t==N)
            std::cerr<<t<<" steps, "<<std::chrono::duration<double>(
                std::chrono::steady_clock::now()-start).count()<<" seconds\n";
    }
    out.close();check(!out.fail());
}
