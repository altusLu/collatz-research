// Enumerate first arrivals at 1, retaining the last inverse gate index.
// All scaled sums are rounded towards zero at each source.
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <stdexcept>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr unsigned top=76;
constexpr W scale=W(1)<<96;
constexpr U cap[] = {0,
    18347121020861646923ULL,18248035989933441396ULL,18149486075296390216ULL,18051468387014017850ULL,
    17953980050757171828ULL,17857018207719734200ULL,17760580014534788205ULL,17664662643191237676ULL,
    17569263280950876762ULL,17474379130265907513ULL,17380007408696902921ULL,17286145348831213003ULL,
    17192790198201811547ULL,17099939219206581124ULL,17007589689028034012ULL,16915738899553466670ULL,
    16824384157295545430ULL,16733522783313321064ULL,16643152113133669922ULL,16553269496673159336ULL,
    16463872298160334989ULL,16374957896058427985ULL,16286523682988479336ULL,16198567065652879633ULL,
    16111085464759321632ULL,16024076314945163555ULL,15937537064702200864ULL,15851465176301844309ULL,
    15765858125720702065ULL,15680713402566563765ULL,15596028510004784260ULL,15511800964685064948ULL,
    15428028296668630534ULL,15344708049355799071ULL,15261837779413943161ULL,15179415056705840218ULL,
    15097437464218409670ULL,15015902597991835028ULL,14934808067049068737ULL,14854151493325717731ULL,
    14773930511600307665ULL,14694142769424923740ULL,14614785927056226125ULL,14535857657386837922ULL,
    14457355645877103685ULL,14379277590487216476ULL,14301621201609711481ULL,14224384202002324189ULL,
    14147564326721211186ULL,14071159323054531591ULL,13995166950456387186ULL,13919584980481119318ULL,
    13844411196717960624ULL,13769643394726039682ULL,13695279381969736674ULL,13621316977754388158ULL,
    13547754013162339084ULL,13474588330989340155ULL,13401817785681288682ULL,13329440243271311081ULL,
    13257453581317185148ULL,13185855688839100305ULL,13114644466257753963ULL,13043817825332782212ULL,
    12973373689101523008ULL,12903309991818110089ULL,12833624678892895803ULL,12764315706832201103ULL,
    12695381043178390915ULL,12626818666450273140ULL,12558626566083819534ULL,12490802742373206726ULL,
    12423345206412175657ULL,12356251980035707703ULL,12289521095762015785ULL,12223150596734848760ULL
};
struct Bin {U count=0; W floor=0;};
static Bin rows[2][top+1][top+1];
static W path[top+1];
void check(bool ok){ if(!ok)throw std::runtime_error("filtered coverage or overflow"); }

inline bool gate(W x,unsigned j){
    if(!(x&1) || x>(W(1)<<63)) return false;
    unsigned m=64-unsigned(__builtin_clzll(U(x)-1));
    unsigned limit=m+m/5;
    if(limit>=j) return false; // The last state is 1 and j <= 76 < 128 log_2(x).
    for(unsigned t=1;t<=limit;t++){
        W y=path[j-t];
        if(y>=x) continue;
        W left=y<<64;
        W right=x*cap[t];
        if(left<=right) return false;
        if(left<right+x) {
            std::cerr<<"ambiguous interval "<<U(x)<<" at "<<t<<"\n";std::abort();
        }
    }
    return true;
}

inline void add(Bin& b,W v){
    b.count++;
    b.floor+=v;
    if(!b.count || b.floor<v)std::abort();
}

#if defined(__clang__) && defined(_M_X64)
inline U quotient(U hi,U lo,U d){
    U q,r;
    __asm__("divq %4" : "=a"(q), "=d"(r) : "a"(lo), "d"(hi), "r"(d));
    return q;
}
#endif
inline W reciprocal(W x){
#if defined(__clang__) && defined(_M_X64)
    if(!(x>>64)){
        U v=U(x),a=U(1)<<32;
        U hi=a/v;
        U lo=quotient(a-hi*v,0,v);
        return W(hi)<<64|lo;
    }
    U approx=quotient(1,0,U(x>>32));
    W v=approx;
    if(v*x>scale)v--;
    if(v*x>scale || (v+1)*x<=scale)std::abort();
    return v;
#else
    return scale/x;
#endif
}

void visit(unsigned j,unsigned n,W x,unsigned g,unsigned unit){
    if(!x || x>(W(1)<<j))std::abort();
    path[j]=x;
    if(gate(x,j)){
        g=j;
        if(x%3)unit=j;
    }
    W v=reciprocal(x);
    add(rows[0][j][g],v);
    add(rows[1][j][unit],v);
    if(j<n){
        visit(j+1,n,2*x,g,unit);
        if(x%3==2)visit(j+1,n,(2*x-1)/3,g,unit);
    }
}

int main(int argc,char** argv){
    check(argc==3);
    unsigned n=std::stoul(argv[1]);check(n>=2 && n<=top);
    path[0]=1;
    visit(1,1,2,0,0);
    visit(2,n,4,0,0);
    std::ofstream file(argv[2],std::ios::binary);check(bool(file));
    file<<"unit,time,gate,count,high,low\n";
    for(unsigned k=0;k<2;k++)for(unsigned j=1;j<=n;j++){
        U count=0;
        for(unsigned g=0;g<=j;g++){
            auto p=rows[k][j][g];
            if(!p.count)continue;
            count+=p.count;
            file<<k<<','<<j<<','<<g<<','<<p.count<<','<<U(p.floor>>64)<<','<<U(p.floor)<<"\n";
        }
        if(j==n)std::cerr<<"depth "<<j<<" first hits "<<count<<"\n";
    }
    file.close();check(!file.fail());
    return 0;
}
