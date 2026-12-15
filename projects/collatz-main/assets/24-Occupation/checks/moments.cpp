// Exact moments at the first shortcut hit of 1. Up to depth 62, degrees 0..9.
// clang++ -std=c++17 -O3 moments.cpp -o moments
// moments MAX_N OUTPUT.csv
#include <array>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr int J=9;
using Big=std::array<U,J+2>;
using Vector=std::array<Big,J+1>;
std::array<Vector,63> data{};
std::array<U,63> counts{},peak{},witness{};
void check(bool ok){if(!ok) throw std::runtime_error("moment range failure");}

template<int R>
inline void accumulate(Vector& sums,Big& value,U u) {
    // On entry: value = A * u^R < 2^(62*(R+1)).
    U carry=0;
    for(int j=0;j<=R;j++) {
        W z=W(sums[R][j])+value[j]+carry;
        sums[R][j]=U(z);carry=U(z>>64);
    }
    // At most 2^n first hits at this layer. No overflow into limb R+2.
    sums[R][R+1]+=carry;
    if constexpr(R<J) {
        carry=0;
        for(int j=0;j<=R;j++) {
            W z=W(value[j])*u+carry;
            value[j]=U(z);carry=U(z>>64);
        }
        value[R+1]=carry;
        accumulate<R+1>(sums,value,u);
    }
}
void visit(int n,int max_n,U x,U A) {
    check(n<=62 && W(A)*x<=(U(1)<<n));
    U u=(U(1)<<n)-A*x;
    check(81*W(u)<=32*(W(1)<<n));
    if(!counts[n] || u>peak[n]) {peak[n]=u;witness[n]=x;}
    counts[n]++;
    Big v{};
    v[0]=A;
    accumulate<0>(data[n],v,u);
    if(n==max_n) return;
    visit(n+1,max_n,2*x,A);
    if(x%3==2) visit(n+1,max_n,(2*x-1)/3,3*A);
}
int main(int argc,char** argv) {
    check(argc==3);
    int n=std::stoi(argv[1]);check(n>=2 && n<=62);
    std::ofstream file(argv[2],std::ios::binary);check(bool(file));
    file<<"n,count,largest_numerator,witness";
    for(int j=0;j<=J;j++) file<<",m"<<j<<"_hex";
    file<<'\n';
    // First hit at depth 1 comes from 2. For depth >=2 the final three
    // states must be 4,2,1. Starting at 4 excludes all cycle repetitions.
    visit(1,1,2,1);
    visit(2,n,4,1);
    for(int i=1;i<=n;i++) {
        file<<std::dec<<i<<','<<counts[i]<<','<<peak[i]<<','<<witness[i];
        for(int j=0;j<=J;j++){
            file<<',';
            int k=j+1;
            while(k>0 && !data[i][j][k]) k--;
            file<<std::hex<<data[i][j][k--];
            while(k>=0) file<<std::setfill('0')<<std::setw(16)<<data[i][j][k--];
        }
        file<<'\n';
    }
    file.close();check(!file.fail());
    std::cerr<<"depth "<<n<<" first hits "<<counts[n]<<"\n";
}
