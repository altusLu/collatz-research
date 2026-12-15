// Exact lag and scale correlations for the positive map only.
// clang++ -O3 -std=c++17 phase.cpp -o phase
// phase MAX_M OUTPUT.csv
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
constexpr U top=std::numeric_limits<U>::max();
void verify(bool ok) { if(!ok) throw std::runtime_error("integer range or input"); }
struct Cell { U key,count; };
using Row=std::vector<Cell>;
Row initial(U lo,U hi) {
    Row a;
    lo=std::max<U>(lo,2);
    if(hi>lo) {
        a.reserve(hi-lo);
        for(U x=lo+1;x<=hi;x++) a.push_back({x,1});
    }
    return a;
}
Row push(const Row& a) {
    Row s;
    s.reserve(a.size());
    std::size_t i=0,j=0;
    while(true) {
        while(i<a.size() && a[i].key%2) i++;
        while(j<a.size() && a[j].key%2==0) j++;
        if(i==a.size() && j==a.size()) break;
        if(j<a.size()) verify(a[j].key<top/3);
        U u=i<a.size()?a[i].key/2:top;
        U v=j<a.size()?(3*a[j].key+1)/2:top;
        U y=std::min(u,v), count=0;
        if(u==y) count+=a[i++].count;
        if(v==y) count+=a[j++].count;
        verify(count<=(U(1)<<28));
        if(y>=3) s.push_back({y,count});
    }
    return s;
}
Row run(Row a,int n) {
    for(int j=0;j<n;j++) a=push(a);
    return a;
}
U dot(const Row& a,const Row& b) {
    std::size_t i=0,j=0;
    U s=0;
    while(i<a.size() && j<b.size()) {
        if(a[i].key==b[j].key) {
            s+=a[i].count*b[j].count;
            i++; j++;
        } else if(a[i].key<b[j].key) i++;
        else j++;
    }
    verify(s<=(U(1)<<56));
    return s;
}
int clock_for(int m) { return m*481884/100000+1; }

int main(int argc,char** argv) {
    verify(argc==3);
    int p=std::stoi(argv[1]);
    verify(3<=p && p<=28);
    std::ofstream f(argv[2],std::ios::binary);verify(bool(f));
    f<<"m,n,lag,same,earlier,overlap,scale2,scale4,band\n";
    Row last,prior;
    for(int m=1;m<=p;m++) {
        int n=clock_for(m);
        U X=U(1)<<m;
        U scale2=0,scale4=0,band=0;
        if(m>=3) {
            auto a=run(initial(X,9*X/8),n);
            auto b=run(initial(2*X,9*X/4),n);
            band=dot(a,b);
        }
        std::vector<Row> tail;
        Row a=initial(0,X);
        for(int i=0;i<=n;i++) {
            if(m>=2 && i==clock_for(m-1)) scale2=dot(a,last);
            if(m>=3 && i==clock_for(m-2)) scale4=dot(a,prior);
            if(i==n) break;
            auto next=push(a);
            if(i>=n-12) tail.push_back(std::move(a));
            a=std::move(next);
        }
        U same=dot(a,a);
        for(int j=1;j<=std::min(n,12);j++) {
            auto& d=tail[tail.size()-j];
            f<<m<<','<<n<<','<<j<<','<<same<<','<<dot(d,d)<<','<<dot(a,d)<<','
             <<scale2<<','<<scale4<<','<<band<<'\n';
        }
        prior=std::move(last);
        last=std::move(a);
        if(m%4==0 || m>=24) std::cerr<<"m="<<m<<" n="<<n<<" band="<<band<<"\n";
    }
    f.close();verify(!f.fail());
}
