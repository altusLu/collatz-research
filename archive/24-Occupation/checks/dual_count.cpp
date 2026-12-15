// Independent count of the finite sweep. No forward preimage table,
// rotated suffix lists, or trajectory evaluation beyond the cut.
// dual_count 41|53 OUTPUT.csv [half]
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;
constexpr unsigned D=10;
constexpr int need[]={0,1,2,2,3,4,4,5,5,6,7,7,8,9,9,10,10,11,12,12,13,14,14,15,15,16,
                     17,17,18,19,19,20,20,21,22,22,23,24,24,25,25,26,27,27,28,29,29,30,30,31,32,32,33,34};
static void check(bool ok){if(!ok)throw std::runtime_error("independent count");}
static U scale[34]={1};
static std::vector<unsigned char> depth[D+1];
static unsigned bits,t,L,start;
struct Block{unsigned y,mod;U c;};
static std::vector<Block> kept[34];
static U counts[34][3];
static void generate(){
    for(unsigned i=1;i<=33;i++)scale[i]=3*scale[i-1];
    depth[0]={0};
    for(unsigned r=1;r<=D;r++){
        auto& d=depth[r];
        d.resize(scale[r],17);
        for(unsigned u=1;u<scale[r];u++){
            unsigned v=u;
            for(int h=1;h<=16;h++){
                v=(2*v)%unsigned(scale[r]);
                if(v%3==1){
                    unsigned prev=(v-1)/3;
                    int cand=h+depth[r-1][prev];
                    if(cand<d[u])d[u]=static_cast<unsigned char>(cand);
                }
            }
        }
    }
}
// 0 for ordinary descent, 1 for an alternative, 2 to retain.
static unsigned decide(int i,int a,U y,unsigned allowed){
    if(a<need[i])return 0;
    unsigned d=std::min(D,allowed);
    unsigned residue=unsigned(y%scale[d]);
    for(unsigned r=d;r;r--){
        int j=depth[r][residue];
        if(j<i && j<=16 && a-int(r)<need[i-j])return 1;
        residue%=unsigned(scale[r-1]);
    }
    return 2;
}
static void split(unsigned i,U c,U y,int a){
    if(i==bits){
        kept[a].push_back({unsigned(y%L),unsigned(c%9),c});
        return;
    }
    // Choose the next parity, then solve for the next bit of c.
    for(unsigned odd=0;odd<=1;odd++){
        U bit=(y&1)^odd, v=y+bit*scale[a];
        U w=odd?v+(v+1)/2:v/2;
        int b=a+int(odd);
        unsigned k=decide(int(i+1),b,w,b);
        counts[i+1][k]++;
        if(k==2)split(i+1,c+(bit<<i),w,b);
    }
}
struct Pair{U n,s;};
int main(int argc,char** argv){
    check(argc==3 || (argc==4 && std::string(argv[3])=="half"));
    bool half=argc==4;
    int p=std::stoi(argv[1]);
    check(p==41 || p==53);
    bits=p==41?25:33;
    t=unsigned(p)-bits;
    L=1u<<t;start=L>>(p==41?1:5);
    const unsigned upper=half?L+L/2:L;
    if(half)start=L;
    generate();split(0,0,0,0);
    std::ofstream f(argv[2],std::ios::binary);
    f<<"kind,idx,a,b,c,d,e\n";
    for(unsigned i=1;i<=bits;i++)
        f<<"lift,"<<i<<','<<counts[i][0]<<','<<counts[i][1]<<','<<counts[i][2]<<",0,0\n";
    std::vector<Pair> lookup(L);
    for(int a=1;a<=int(bits);a++){
        const auto& list=kept[a];
        if(list.empty())continue;
        U tail[3]={},passed=0,rejected=0,total=0;
        std::vector<unsigned char> gate(L);
        for(unsigned w=0;w<L;w++){
            U y=w;int b=0;
            unsigned k=2;
            for(unsigned h=1;h<=t && k==2;h++){
                if(y&1){y+=(y+1)/2;b++;}else y/=2;
                k=decide(int(bits+h),a+b,y,unsigned(b));
            }
            gate[w]=k==2;tail[k]++;
        }
        f<<"tail,"<<a<<','<<tail[0]<<','<<tail[1]<<','<<tail[2]<<",0,0\n";
        unsigned m=unsigned(scale[a]%L),step=(9*m)%L;
        for(unsigned r=0;r<9;r++){
            U n=0,sum=0,lo=start+(r+9-start%9)%9,end=lo;
            while(end<upper){
                if(gate[(end*m)%L]){n++;sum+=end;}
                end+=9;
            }
            U initial=n,initial_sum=sum;
            unsigned y=0,left=unsigned(lo*m%L),right=unsigned(end*m%L);
            for(unsigned k=0;k<L;k++){
                lookup[y]={n,sum};
                n+=gate[right];sum+=end*gate[right];
                n-=gate[left];sum-=lo*gate[left];
                sum-=9*n;
                check(sum<=n*upper && n<=L/9+1);
                y=(y+step)%L;left=(left+step)%L;right=(right+step)%L;
            }
            check(y==0 && n==initial && sum==initial_sum);
            for(auto& c:list){
                unsigned mod=(c.mod+unsigned((U(r)<<bits)%9))%9;
                auto v=lookup[c.y];
                if(mod==2 || mod==4 || mod==5 || mod==8)rejected+=v.n;
                else {passed+=v.n;total+=v.n*c.c+(v.s<<bits);}
            }
        }
        f<<"row,"<<a<<','<<list.size()<<','<<tail[2]<<','<<rejected<<','<<passed<<','<<total<<'\n';
        f.flush();check(bool(f));
        std::cerr<<a<<" scanned "<<passed<<'\n';
    }
    f.close();check(!f.fail());
}
