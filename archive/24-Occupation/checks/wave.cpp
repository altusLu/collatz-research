// Lower harmonic tables, with optional continuation at the next input shell.
// clang++ -O3 -std=c++17 -pthread wave.cpp -o wave
// wave BITS THREADS OUTPUT.csv [INPUT.bin|- [OUTPUT.bin]]
// 6 <= BITS <= 46.  The binary checkpoint is local scratch only.
// Use the three-argument form to regenerate the entire CSV.
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using U=std::uint64_t;
using W=unsigned __int128;
constexpr int D=30,SM=18,K=21,J=12,FIRST=72,COUNT=6,END=126,LOW=36;
constexpr U P=U(1)<<D,Z=U(1)<<K,MASK=(U(1)<<J)-1,S=U(1)<<59;
static inline void check(bool ok){if(!ok)throw std::runtime_error("wave invariant failed");}
static std::string decimal(W a){
    std::string s;
    do{s+=char('0'+a%10);a/=10;}while(a);
    std::reverse(s.begin(),s.end());
    return s;
}
static inline W step(W y){return (y&1)?(3*y+1)/2:y/2;}
struct Jump{unsigned mul,off;};
static Jump jumps[1u<<J],mini[64];
static U power[D+1];
static void init(){
    for(unsigned x=0;x<=MASK;x++){
        U y=x,mul=1;
        for(int j=0;j<J;j++){
            if(y&1)mul*=3;
            y=U(step(y));
            if(j==5&&x<64)mini[x]={unsigned(mul),unsigned(y)};
        }
        jumps[x]={unsigned(mul),unsigned(y)};
    }
    power[0]=1;
    for(unsigned i=1;i<=D;i++)power[i]=3*power[i-1];
}

// For x=q 2^d+c a record at (a,u) counts low inputs c with affine
// image q 3^a+u, and keeps the sum of c. The list is sorted in u.
struct Record{U u,sum,count;};
using List=std::vector<Record>;
struct Stream{
    const List& data;
    U m,half;
    std::size_t i=0;
    int bit=0;
    bool odd;
    Stream(const List& a,U b,U c,bool d):data(a),m(b),half(c),odd(d){}
    Record next(){
        for(;bit<2;++bit,i=0)while(i<data.size()){
            Record r=data[i++];
            U v=r.u+bit*m;
            if((v&1)!=odd)continue;
            return {U(step(v)),r.sum+bit*half*r.count,r.count};
        }
        return {~U(0),0,0};
    }
};
static void combine(List& dst,int d,int a,const List& even,const List& odd){
    Stream left(even,power[a],U(1)<<(d-1),false);
    Stream right(odd,power[a?a-1:0],U(1)<<(d-1),true);
    Record l=left.next(),r=right.next();
    dst.reserve(even.size()+odd.size());
    U total=0;
    while(l.count||r.count){
        U u=std::min(l.u,r.u),sum=0,count=0;
        if(l.u==u){sum+=l.sum;count+=l.count;l=left.next();}
        if(r.u==u){sum+=r.sum;count+=r.count;r=right.next();}
        check(u<power[a]&&(dst.empty()||dst.back().u<u)&&sum<(count<<d));
        total+=count;
        dst.push_back({u,sum,count});
    }
    U choose=1;
    for(int i=1;i<=a;i++)choose=choose*(d-i+1)/i;
    check(total==choose);
}
static std::vector<List> build(){
    std::vector<List> state(D+1);
    state[0].push_back({0,0,1});
    List empty;
    // Descending a keeps both source lists intact.
    for(int d=1;d<=D;d++)for(int a=d;a>=0;a--){
        List next;
        combine(next,d,a,state[a],a?state[a-1]:empty);
        state[a].swap(next);
    }
    return state;
}
struct Seed{U mul,u;unsigned c;};
static std::vector<Seed> seeds;
static std::vector<unsigned> ends;
static void small_init(){
    constexpr unsigned BASE=1u<<SM;
    seeds.reserve(BASE);
    for(unsigned c=0;c<BASE;c++){
        U y=c,m=1;
        for(int i=0;i<SM;i++){
            if(y&1)m*=3;
            y=U(step(y));
        }
        seeds.push_back({m,y,c});
    }
    std::sort(seeds.begin(),seeds.end(),[](const Seed& a,const Seed& b){
        if(a.mul!=b.mul)return a.mul<b.mul;
        return a.u<b.u;
    });
    ends.push_back(0);
    for(unsigned i=1;i<BASE;i++)if(seeds[i].mul!=seeds[i-1].mul||seeds[i].u!=seeds[i-1].u)ends.push_back(i);
    ends.push_back(BASE);
}
struct Term{U base,slope;};
static std::vector<Term> coarse;
static void large_init(int bits){
    U top=U(1)<<(bits-D);
    constexpr U F=(S/P)<<10;
    for(U q=0;q<top;q++)coarse.push_back({F/(q+1),F/((q+1)*(q+1))});
}
struct Tables{
    std::vector<U> levels[COUNT];
    U records=0,count=0;
    Tables(){for(auto& t:levels)t.resize(Z);}
    void merge(const Tables& b){
        for(int t=0;t<COUNT;t++)for(U i=0;i<Z;i++)levels[t][i]+=b.levels[t][i];
        records+=b.records;count+=b.count;
    }
    void finish_wide(W y,U weight,int time){
        for(int j=time;j<FIRST+(COUNT-1)*J;j+=J){
            if(j>=FIRST&&y<Z){levels[(j-FIRST)/J][U(y)]+=weight;return;}
            Jump a=jumps[U(y)&MASK];
            y=(y>>J)*a.mul+a.off;
        }
        levels[COUNT-1][U(y)&(Z-1)]+=weight;
    }
    template<int d> inline void add(U y,U weight){
        // At most (3/2)^6 2^46 (3/2)^30 < 2^68, so guard the six-step hop.
        if(y>=(U(1)<<60)){
            Jump a=mini[y&63];
            finish_wide(W(y>>6)*a.mul+a.off,weight,d+6);
            return;
        }
        Jump b=mini[y&63];
        y=(y>>6)*b.mul+b.off;
        for(int j=d+6;j<FIRST;j+=J){
            if(y>=(U(1)<<56)){finish_wide(y,weight,j);return;}
            Jump a=jumps[y&MASK];
            y=(y>>J)*a.mul+a.off;
        }
        for(int t=0;t<COUNT-1;t++){
            if(y<Z){levels[t][y]+=weight;return;}
            if(y>=(U(1)<<56)){finish_wide(y,weight,FIRST+t*J);return;}
            Jump a=jumps[y&MASK];
            y=(y>>J)*a.mul+a.off;
        }
        levels[COUNT-1][y&(Z-1)]+=weight;
    }
    void singleton(U x){
        W y=x;
        for(int j=0;j<FIRST;j++)y=step(y);
        finish_wide(y,S/x,FIRST);
        count++;records++;
    }
    void low(unsigned i,int bits){
        U lim=U(1)<<(bits-SM),u=seeds[ends[i]].u,m=seeds[ends[i]].mul;
        for(U q=0;q<lim;q++,u+=m){
            U weight=0;
            for(unsigned j=ends[i];j<ends[i+1];j++){
                U x=(q<<SM)+seeds[j].c;
                if(x>=2)weight+=S/x;
            }
            if(weight)add<SM>(u,weight);
        }
        count+=(ends[i+1]-ends[i])*lim;
        records+=lim;
    }
    void high(const Record& r,U m,U q0,U q1){
        U n=r.count,l=((n<<D)-r.sum)>>(D-14);
        check(n<=(U(1)<<22)&&l<=(n<<14)&&q0>=64);
        count+=n*(q1-q0);
        records+=q1-q0;
        // For m=3^30 and bits=46 even the largest affine image is below 2^64.
        U y=m*q0+r.u;
        for(U q=q0;q<q1;q++,y+=m){
            auto v=coarse[q];
            U weight=(n*v.base+((l*v.slope)>>14))>>10;
            add<D>(y,weight);
        }
    }
    void save(const char* name,int bits)const{
        std::ofstream out(name,std::ios::binary);
        U header[4]={0x574156450002ULL,U(bits),records,count};
        out.write(reinterpret_cast<const char*>(header),sizeof header);
        for(const auto& v:levels)out.write(reinterpret_cast<const char*>(v.data()),Z*sizeof(U));
        out.close();check(!out.fail());
    }
    int load(const char* name){
        std::ifstream src(name,std::ios::binary);
        U header[4]{};
        src.read(reinterpret_cast<char*>(header),sizeof header);
        check(src&&header[0]==0x574156450002ULL&&header[1]>=LOW&&header[1]<=46);
        records=header[2];count=header[3];
        check(count==(U(1)<<header[1])-2);
        for(auto& v:levels)src.read(reinterpret_cast<char*>(v.data()),Z*sizeof(U));
        check(src&&src.peek()==std::char_traits<char>::eof());
        return int(header[1]);
    }
};
struct Cell{U x,w;};
static void push(std::vector<Cell>& a,std::vector<Cell>& b){
    b.clear();
    std::size_t i=0,j=0;
    for(;;){
        while(i<a.size()&&(a[i].x&1))i++;
        while(j<a.size()&&!(a[j].x&1))j++;
        if(i==a.size()&&j==a.size())break;
        const U top=~U(0);
        U l=(i<a.size()?a[i].x/2:top);
        U r=(j<a.size()?U(step(a[j].x)):top);
        U x=std::min(l,r),w=0;
        if(l==x)w+=a[i++].w;
        if(r==x)w+=a[j++].w;
        if(x>=3)b.push_back({x,w});
    }
    a.swap(b);
}
static void inject(std::vector<Cell>& a,std::vector<Cell>& b,const std::vector<U>& h){
    b.clear();
    std::size_t i=0;
    for(U y=3;y<Z;y++){
        U z=h[y];
        if(i<a.size()&&a[i].x==y)z+=a[i++].w;
        if(z)b.push_back({y,z});
    }
    b.insert(b.end(),a.begin()+i,a.end());
    a.swap(b);
}
static void summarize(const Tables& data,int bits,const char* path){
    std::ofstream out(path,std::ios::binary);
    check(out&&data.count==(U(1)<<bits)-2);
    out<<"kind,bits,n,h,cells,mass,sq,zero,one,two\n";
    out<<"input,"<<bits<<",0,0,"<<data.count<<','<<data.records<<",0,0,0,0\n";
    W total=0;
    for(int t=0;t<COUNT;t++){
        const auto& tab=data.levels[t];
        U h=0,cells=0;
        W sq=0;
        for(U w:tab){h+=w;cells+=w>0;sq+=W(w)*w;}
        check(t==COUNT-1||tab[0]==0);
        check(t==0||t==COUNT-1||(!tab[1]&&!tab[2]));
        total+=h;
        out<<"cut,"<<bits<<','<<FIRST+t*J<<",0,"<<cells<<','<<h<<','<<decimal(sq)
           <<','<<tab[0]<<','<<tab[1]<<','<<tab[2]<<'\n';
    }
    check(total<W(32)*S);
    std::vector<Cell>a,b;
    a.reserve(Z*2);b.reserve(Z*2);
    U previous=0;
    for(int n=FIRST;n<=END;n++){
        int t=(n-FIRST)/J;
        if(n==FIRST+t*J)inject(a,b,data.levels[t]);
        U sum=0,off=0;
        std::size_t i=0;
        for(int k=1;k<=53;k++){
            U cnt=0,mass=0,peak=0;
            W sq=0;
            while(i<a.size()&&a[i].x<(U(2)<<k)){
                const auto e=a[i++];
                check(e.x>off&&e.x>=3&&e.w>0);
                off=e.x;
                sum+=e.w;
                mass+=e.w;sq+=W(e.w)*e.w;
                peak=std::max(peak,e.w);
                cnt++;
            }
            if(cnt)out<<"row,"<<bits<<','<<n<<','<<k<<','<<cnt<<','<<mass<<','<<decimal(sq)<<','<<peak<<",0,0\n";
        }
        check(i==a.size());
        if(n!=FIRST+t*J)check(sum<=previous);
        previous=sum;
        if(n<END)push(a,b);
    }
    out.close();check(!out.fail());
}
static auto start=std::chrono::steady_clock::now();
static double seconds(){
    return std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
}
template<class Fn> static void dispatch(unsigned size,int threads,Fn task){
    std::vector<std::thread> pool;
    std::atomic<unsigned> next{0};
    for(int tid=0;tid<threads;tid++)pool.emplace_back([&,tid](){
        for(;;){
            unsigned i=next.fetch_add(1);
            if(i>=size)break;
            task(i,tid);
        }
    });
    for(auto& t:pool)t.join();
}
int main(int argc,char** argv){
    check(argc>=4&&argc<=6);
    int bits=std::stoi(argv[1]),threads=std::stoi(argv[2]);
    check(bits>=6&&bits<=46&&threads>=1&&threads<=24);
    init();
    std::vector<Tables> local(bits<SM?1:threads);
    int prev=0;
    if(argc>=5&&std::string(argv[4])!="-")prev=local[0].load(argv[4]);
    check(prev<bits);
    if(bits<SM){
        for(U x=2;x<(U(1)<<bits);x++)local[0].singleton(x);
    }else if(!prev){
        small_init();
        dispatch(unsigned(ends.size()-1),threads,[&](unsigned i,int tid){local[tid].low(i,std::min(LOW,bits));});
        local[0].count-=2;
        std::cerr<<"low in "<<seconds()<<" s\n";
    }
    if(bits>LOW){
        auto state=build();
        large_init(bits);
        U q0=U(1)<<(std::max(prev,LOW)-D),q1=U(1)<<(bits-D);
        U total=0,done=0;
        for(const auto& v:state)total+=v.size();
        std::cerr<<total<<" groups x "<<q1-q0<<" in "<<seconds()<<" s\n";
        for(int a=0;a<=D;a++){
            const auto& v=state[a];
            std::size_t size=v.size();
            dispatch(unsigned((size+63)/64),threads,[&](unsigned i,int tid){
                std::size_t stop=std::min(std::size_t(i+1)*64,size);
                for(std::size_t j=std::size_t(i)*64;j<stop;j++)local[tid].high(v[j],power[a],q0,q1);
            });
            done+=size;
            std::cerr<<a<<" "<<done<<"/"<<total<<" in "<<seconds()<<" s\n";
        }
    }
    for(std::size_t t=1;t<local.size();t++)local[0].merge(local[t]);
    if(argc==6){check(bits>=LOW);local[0].save(argv[5],bits);}
    summarize(local[0],bits,argv[3]);
    std::cerr<<bits<<" bits, "<<local[0].records<<" records, "<<seconds()<<" s\n";
}
