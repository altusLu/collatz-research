// Check clock48's entire mod-9 split by forward parity scans & moving sums.
// No inverse of a prefix, no rotation variable, and no division by a power of 3.
#define main old_sieve_entry
#include "sieve.cpp"
#undef main

struct Input { I residue, mod9, small; };
int main(int argc,char** argv) {
    check(argc==2);
    std::ofstream file(argv[1],std::ios::binary);check(bool(file));
    file<<"odd,prefixes,suffixes,in_base,earlier,traced\n";
    const std::array<U,p+1> cutoff={0,1,2,2,3,4,4,5,6,6,7,7,8,9,9,10,11,11,12,12,13,14,14,15,16,16,17,17,18,19,19,20,21,21,22,22,23,24,24,25,26,26,27,27,28,29,29,30,31};
    std::array<std::vector<Input>,b+1> groups;
    for(U x=1;x<=B;x++) {
        U y=x,h=0;
        for(unsigned j=1;j<=b;j++){
            h+=y&1;
            if(h<cutoff[j]) break;
            y=(y&1)?(3*y+1)/2:y/2;
            if(j==b) groups[h].push_back({I(y%L),I(x%9),I(x<=(U(1)<<24))});
        }
    }
    U mul=1;
    for(unsigned a=0;a<=b;a++){
        if(a) mul*=3;
        if(groups[a].empty()) continue;
        std::vector<unsigned char> f(L);
        U alive=0;
        for(U v=0;v<L;v++){
            U y=v,h=a;
            for(unsigned j=b+1;j<=p;j++){
                h+=y&1;
                if(h<cutoff[j]) break;
                y=(y&1)?(3*y+1)/2:y/2;
                if(j==p) {f[v]=1;alive++;}
            }
        }
        std::array<std::vector<I>,9> split;
        for(U r=0;r<9;r++) split[r]=counts(f,mul,r,9);
        U small=0,drop=0,test=0;
        for(auto x:groups[a]){
            U s=0;
            for(U r=0;r<9;r++){
                U n=split[r][x.residue];
                s+=n;
                if(!r && x.small && f[x.residue]){check(n>0); n--; small++;}
                U z=(x.mod9+(B%9)*r)%9;
                if(z%3==2 || z==4) drop+=n; else test+=n;
            }
            check(s==alive);
        }
        check(small+drop+test==alive*groups[a].size());
        file<<a<<','<<groups[a].size()<<','<<alive<<','<<small<<','<<drop<<','<<test<<'\n';
    }
    file.close();check(!file.fail());
    return 0;
}
