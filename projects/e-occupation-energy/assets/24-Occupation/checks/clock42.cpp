// Refine the low part of the 48-bit certificate using slope 1/16.
// Compile as a separate C++17 translation unit.
#define main old_descent_for_types
#include "descent.cpp"
#undef main

static constexpr unsigned p=42, base_bits=24, jump=12;
static constexpr U base=U(1)<<base_bits;
static constexpr unsigned need[] = {0,1,2,2,3,3,4,5,5,6,6,7,8,8,9,9,10,11,11,12,12,13,14,14,15,15,16,16,17,18,18,19,19,20,21,21,22,22,23,24,24,25,25};

struct Report {
    U low=0, earlier=0, fast=0, direct=0, fall=0, wide=0;
    U max_due=0, who=0, when=0, last=0;
    void update(U value,U x,U t,U y){
        if(value>max_due || (value && value==max_due && x<who)) {
            max_due=value;who=x;when=t;last=y;
        }
    }
    void merge(const Report& r){
        low+=r.low; earlier+=r.earlier; fast+=r.fast; direct+=r.direct;
        fall+=r.fall; wide+=r.wide;
        update(r.max_due,r.who,r.when,r.last);
    }
};

struct End {std::uint32_t z,m,y;};
struct Head {U x,y;};
std::vector<std::uint16_t> heights(base+1);
std::vector<Jump> tails;

void make_base(){
    U mx=0,who=0,sum=0,excess=0,witness=0;
    unsigned m=0;
    for(U x=2;x<=base;x++){
        while(x>(U(1)<<m)) m++;
        U y=x,h=0;
        while(y>=x){
            check(y<(U(1)<<62) && h<512);
            y=(y&1)?(3*y+1)/2:y/2;
            h++;
        }
        h+=heights[y];
        check(h<=441);
        if(h>mx) { mx=h;who=x; }
        if(h>m*m+excess){ excess=h-m*m;witness=x; }
        sum+=h;
        heights[x]=std::uint16_t(h);
    }
    check(mx==441 && who==15733191 && sum==1800259677);
    check(excess==45 && witness==27);
    // The piecewise real bounds in this check switch at 2^26.
    unsigned high=0;
    for(U x=base+1;x<=(U(1)<<26);x++) {
        U y=x;
        unsigned j=0;
        while(y>base) {
            check(y<(U(1)<<61) && j<900);
            y=(y&1)?(3*y+1)/2:y/2;
            j++;
        }
        high=std::max(high,j+heights[y]);
    }
    check(high<=670);
    std::cerr<<"max through 2^26: "<<std::max(U(high),mx)<<"\n";
}

inline void verify(U x,W y,unsigned credit,Report& r){
    for(unsigned t=p;;t+=jump){
        if(y<=base){
            if(t+441<=473+credit) r.fast++;
            else {
                r.direct++;
                const U h=t+heights[U(y)];
                if(h>credit) r.update(h-credit,x,t,U(y));
            }
            return;
        }
        // A coarse bit shift is a sufficient comparison in this branch.
        if(t<=16*(p+1-base_bits) && y<=(x>>((t+15)/16))){
            r.fall++;return;
        }
        if(t>1200){ std::cerr<<"unresolved "<<x<<"\n";std::abort(); }
        const auto h=tails[U(y)&4095];
        if(y<(W(1)<<53)) y=(U(y)>>jump)*h.mul+h.add;
        else {
            r.wide++;
            const W q=y>>jump;
            if(q>(maximum>>32)){std::cerr<<"width guard "<<x<<"\n";std::abort();}
            y=q*h.mul+h.add;
        }
    }
}

int main(int argc,char** argv){
    check(argc==5);
    const unsigned layer=std::stoul(argv[4]);
    check(layer<=1);
    const unsigned b=std::stoul(argv[1]), workers=std::stoul(argv[2]);
    check(b>=24 && b<=27 && workers>=1 && workers<=16);
    const unsigned s=p-b;
    const U stride=U(1)<<b, size=U(1)<<s,mask=size-1;
    std::ofstream out(argv[3],std::ios::binary);check(bool(out));
    out<<"bits,odd,heads,ends,base,earlier,fast,direct,fall,wide,surcharge,x,t,y\n";
    make_base();tails=table(jump);
    std::vector<std::vector<Head>> groups(b+1);
    for(U x=1;x<=stride;x++){
        U y=x;
        unsigned a=0;
        for(unsigned j=1;j<=b;j++){
            a+=unsigned(y&1);
            if(a<need[j]) break;
            y=(y&1)?(3*y+1)/2:y/2;
            if(j==b) groups[a].push_back({x,y});
        }
    }
    std::vector<unsigned> credit(size);
    for(U q=1;q<size;q++){
        unsigned u=b-base_bits;
        for(U k=q;k>1;k>>=1) u++;
        credit[q]=16*u;
    }
    U mul=1;
    for(unsigned a=0;a<=b;a++){
        if(a) mul*=3;
        const auto& heads=groups[a];
        if(heads.empty()) continue;
        U inv=1;
        for(unsigned j=0;j<6;j++) inv*=2-mul*inv;
        inv&=mask;
        check(((mul*inv)&mask)==1);
        std::vector<End> ends;
        for(U z=0;z<size;z++){
            U y=z,m=1;
            unsigned h=a;
            for(unsigned j=b+1;j<=p;j++){
                if(y&1){y=(3*y+1)/2;h++;m*=3;} else y/=2;
                if(h<need[j])break;
                if(j==p){
                    check(m<(U(1)<<32) && y<(U(1)<<32));
                    ends.push_back({std::uint32_t(z),std::uint32_t(m),std::uint32_t(y)});
                }
            }
        }
        std::atomic<std::size_t> cursor(0);
        std::vector<Report> all(workers);
        auto work=[&](unsigned id){
            Report r;
            for(;;){
                std::size_t i=cursor.fetch_add(1);
                if(i>=heads.size())break;
                const auto c=heads[i];
                for(auto e:ends){
                    U j=((U(e.z)-c.y)*inv)&mask;
                    U q=j+layer*size;
                    const U x=c.x+(q<<b);
                    if(x<=base){r.low++;continue;}
                    if(x%3==2 || x%9==4){r.earlier++;continue;}
                    U high=(mul*q+c.y)>>s;
                    W y=W(high)*e.m+e.y;
                    verify(x,y,layer?16*(p-base_bits):credit[j],r);
                }
            }
            all[id]=r;
        };
        std::vector<std::thread> jobs;
        for(unsigned i=0;i<workers;i++)jobs.emplace_back(work,i);
        for(auto& t:jobs)t.join();
        Report r;
        for(const auto& u:all)r.merge(u);
        check(r.low+r.earlier+r.fast+r.direct+r.fall==heads.size()*ends.size());
        out<<b<<','<<a<<','<<heads.size()<<','<<ends.size()<<','<<r.low<<','<<r.earlier
           <<','<<r.fast<<','<<r.direct<<','<<r.fall<<','<<r.wide<<','<<r.max_due
           <<','<<r.who<<','<<r.when<<','<<r.last<<"\n";
        out.flush();
        std::cerr<<"odd "<<a<<" checked "<<r.fast+r.direct+r.fall<<" due "<<r.max_due<<"\n";
    }
    out.close();check(!out.fail());
    return 0;
}
