// Integer counts for (533), (542), (546) and (570), with the original prefix.
// clang++ -std=c++17 -O3 -pthread mass.cpp -o mass
// mass max_N threads output.csv
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <thread>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;
void guard(bool ok) {
    if(!ok) {std::cerr << "Failed: input, count or orbit bound\n"; std::abort();}
}
U step(U x) {
    if(!(x&1)) return x/2;
    W r=(3*W(x)+1)/2;
    guard(!(r>>64));
    return U(r);
}
constexpr int B=12;
struct Jump {U slope{},offset{};} jump[1<<B];
U advance(U y, int len) {
    while(len>=B) {
        const auto& j=jump[y&((1<<B)-1)];
        W z=W(j.slope)*(y>>B)+j.offset;
        guard(!(z>>64));
        y=U(z);
        len-=B;
    }
    for(int i=0;i<len;++i) y=step(y);
    return y;
}
struct Count {
    U main{},main2{},later{},later2{},diag{},eq{},one{},two{},window{};
    void add(const Count& b) {
        main+=b.main; main2+=b.main2; later+=b.later; later2+=b.later2;
        diag+=b.diag; eq+=b.eq; one+=b.one; two+=b.two; window+=b.window;
    }
};
struct Cell {U y{};unsigned now{},one{},two{},window{};};
struct Table {
    U mask;
    std::vector<Cell> a;
    std::vector<U> used;
    explicit Table(U size) : mask(size-1),a(size) {
        guard(!(size&mask));
        used.reserve(size);
    }
    Cell& entry(U y) {
        U x=y*U(0x9e3779b97f4a7c15ULL);
        U index=(x^(x>>32))&mask;
        while(a[index].y && a[index].y!=y) index=(index+1)&mask;
        if(!a[index].y) {
            a[index].y=y; used.push_back(index);
        }
        return a[index];
    }
    void finish(Count& s) {
        for(U j:used) {
            auto& c=a[j];
            s.eq+=U(c.now)*c.now;
            s.one+=U(c.now)*c.one;
            s.two+=U(c.now)*c.two;
            s.window+=U(c.window)*c.window;
            c=Cell();
        }
        used.clear();
    }
};
int main(int argc,char** argv) {
    guard(argc==4);
    int cap=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    guard(cap>=1 && cap<=30 && threads>=1 && threads<=16);
    for(unsigned a=0;a<(1<<B);++a) {
        U z=a,m=1;
        for(int j=0;j<B;++j) {if(z&1) m*=3;z=step(z);}
        jump[a]={m,z};
    }
    std::ofstream file(argv[3],std::ios::binary);
    guard(bool(file));
    file<<"N,k,n,R,w,sources,pairs,hit,both,hit5,both5,diag,equal,one,two,window\n";
    for(int N=1;N<=cap;++N) {
        int i=N+1,k=13*i/25;
        for(int a=1;a*a<=i;++a) ++k;
        int n=481884*i/100000,R=int(std::sqrt(double(n)));
        int w=1+int(2*std::sqrt(double(n))/std::log(n+2.0));
        k=std::min(k,N);
        guard(n-2>=k && n<5*i && 1<=w && w<=R && w+2<=16);
        U classes=U(1)<<k,J=U(1)<<(N-k);
        guard(J<=65536);
        std::vector<Count> partial(threads);
        std::vector<std::thread> workers;
        for(int wkr=0;wkr<threads;++wkr) workers.emplace_back([&,wkr](){
            Count all;
            Table table(32*J);
            for(U c=wkr+1;c<=classes;c+=threads) {
                U root=c,m=1;
                for(int h=0;h<k;++h) {if(root&1) m*=3;root=step(root);}
                U hits=0,late=0;
                for(U t=0;t<J;++t) {
                    W start=W(m)*t+root;
                    guard(!(start>>64));
                    U x=advance(U(start),n-2-k);
                    if(x>=3) table.entry(x).two++;
                    x=step(x);
                    if(x>=3) table.entry(x).one++;
                    else ++hits;
                    // H <= t iff T^(t-1) is on {1,2}, for t >= 1.
                    late+=advance(x,5*i-n)<=2;
                    x=step(x);
                    if(x>=3) {
                        table.entry(x).now++;
                        all.diag++;
                        for(int j=0;j<w && x>=3;++j) {
                            table.entry(x).window++;
                            x=step(x);
                        }
                    }
                }
                guard(hits<=late && late<=J);
                all.main+=hits; all.main2+=hits*hits;
                all.later+=late; all.later2+=late*late;
                table.finish(all);
            }
            partial[wkr]=all;
        });
        for(auto& thread:workers) thread.join();
        Count sum;
        for(auto s:partial) sum.add(s);
        U X=U(1)<<N,pairs=X*J;
        guard(sum.main2<=pairs && sum.later2<=pairs && sum.diag<=sum.eq);
        guard(sum.eq<=sum.diag*J && sum.window>=sum.eq && sum.window<=pairs*w*w);
        file<<N<<','<<k<<','<<n<<','<<R<<','<<w<<','<<X<<','<<pairs<<','<<sum.main<<','
            <<sum.main2<<','<<sum.later<<','<<sum.later2<<','<<sum.diag<<','<<sum.eq<<','
            <<sum.one<<','<<sum.two<<','<<sum.window<<'\n';
        if(N>=20) {std::cerr<<"N="<<N<<" done\n";file.flush();}
    }
    file.close();guard(bool(file));
}
