// An upper certificate on the correction up to the first visit to 1.
// clang++ -O3 -std=c++17 primary.cpp -o primary
// primary MAX_POWER OUTPUT.csv
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
constexpr U scale=U(1)<<32;
void check(bool ok){if(!ok) throw std::runtime_error("range or coverage failure");}
int main(int argc,char** argv){
    check(argc==3);
    int p=std::stoi(argv[1]);check(1<=p && p<=28);
    std::ofstream file(argv[2],std::ios::binary);check(bool(file));
    std::vector<std::uint32_t> a(U(1)<<(p-1));
    U peak=0,who=1,x=3;
    file<<"bits,odd_count,upper_units,witness\n";
    for(int m=1;m<=p;m++) {
        const U end=U(1)<<m;
        for(;x<end;x+=2) {
            U y=x,z=0,it=0;
            while(y>=x) {
                check(++it<4096 && y<(std::numeric_limits<U>::max()-scale)/3);
                z+=(scale+3*y-1)/(3*y);
                y=(3*y+1)/2;
                while(y%2==0)y/=2;
            }
            z+=a[y/2];check(z<scale);
            a[x/2]=std::uint32_t(z);
            if(z>peak) {peak=z;who=x;}
        }
        file<<m<<','<<(end/2)<<','<<peak<<','<<who<<'\n';
    }
    file.close();check(!file.fail());
    std::cerr<<"up to 2^"<<p<<": upper "<<peak<<"/2^32 at "<<who<<"\n";
}
