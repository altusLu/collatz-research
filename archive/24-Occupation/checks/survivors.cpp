// Find the first failed tilted coefficient test for every survivor at depth p.
// clang-cl /O2 /std:c++17 /EHsc survivors.cpp
// survivors p lowbits threads result.csv
#define main descent_for_common_types
#include "descent.cpp"
#undef main
#include <array>

namespace {
constexpr U scale=U(1)<<32, slope=2688652168ULL;
constexpr unsigned jump=12, limit=2800;
struct Transition { U demand; std::int64_t delta; std::uint32_t mul,add,flags; };
struct Start { U z; std::uint32_t x,rotate; };
struct End { std::uint32_t shift,mul,add,odd; };
struct Bin {
    U count=0,small=0,unit=0,first=0;
    void see(U x){
        count++;
        if(!small || x<small) small=x;
        if(x%3){unit++;if(!first || x<first) first=x;}
    }
    void merge(const Bin& r){
        count+=r.count; unit+=r.unit;
        if(r.small && (!small || r.small<small)) small=r.small;
        if(r.first && (!first || r.first<first)) first=r.first;
    }
};
using Profile=std::array<Bin,limit+1>;

std::vector<Transition> transitions(){
    std::vector<Transition> tab(U(1)<<jump);
    for(U x=0;x<tab.size();x++){
        U v=x,odd=0,mul=1,demand=0,flags=0;
        for(unsigned j=1;j<=jump;j++){
            if(v&1){v=(3*v+1)/2;odd++;mul*=3;flags|=U(1)<<(j-1);}
            else v/=2;
            if(j*slope>odd*scale+demand) demand=j*slope-odd*scale;
        }
        check(v<=mul && mul<(U(1)<<20));
        tab[x]={demand,std::int64_t(odd*scale)-std::int64_t(jump*slope),
                std::uint32_t(mul),std::uint32_t(v),std::uint32_t(flags)};
    }
    return tab;
}

inline unsigned fail_time(W y,unsigned t,U excess,const Transition* tab){
    for(;;){
        const auto& a=tab[U(y)&4095];
        if(excess<=a.demand){
            for(unsigned j=1;j<=jump;j++){
                if((a.flags>>(j-1))&1) excess+=scale;
                if(excess<=slope){check(t+j<=limit);return t+j;}
                excess-=slope;
            }
            std::abort();
        }
        excess=U(std::int64_t(excess)+a.delta);
        t+=jump;
        if(t>=limit) std::abort();
        if(y<(W(1)<<56)) y=(U(y)>>jump)*a.mul+a.add;
        else{
            if(y>=(W(1)<<120)) std::abort();
            y=(y>>jump)*a.mul+a.add;
        }
    }
}
}

int main(int argc,char** argv){
    check(argc==5);
    const unsigned p=std::stoul(argv[1]),b=std::stoul(argv[2]),threads=std::stoul(argv[3]);
    check(2<=b && b<=28 && p>b && p<=48 && p-b<=20 && threads>=1 && threads<=16);
    const unsigned t=p-b;
    const U span=U(1)<<t,mask=span-1;
    auto tab=transitions();
    std::ofstream out(argv[4],std::ios::binary);
    check(bool(out));
    out<<"depth,lowbits,odd,prefixes,suffixes,failed_at,count,minimum,unit_count,unit_minimum\n";
    std::vector<State> active={{1,1,0}};
    for(unsigned j=1;j<=b;j++){
        std::vector<State> next;
        // During the lift a is an odd count, not a multiplier.
        U pow3[29]={1};
        for(unsigned i=1;i<=b;i++) pow3[i]=3*pow3[i-1];
        for(auto s:active) for(unsigned u=0;u<2;u++){
            U x=s.x+(U(u)<<(j-1)),v=s.y+u*pow3[s.a],a=s.a;
            if(v&1){v=(3*v+1)/2;a++;}else v/=2;
            if(a*scale>j*slope) next.push_back({x,v,a});
        }
        active.swap(next);
    }
    std::vector<std::vector<Start>> grouped(b+1);
    U pow3[29]={1};
    for(unsigned j=1;j<=b;j++) pow3[j]=3*pow3[j-1];
    for(auto s:active){
        const U m=pow3[s.a];
        U inv=1;
        for(unsigned i=0;i<6;i++) inv*=2-m*inv;
        const U rot=(inv*s.y)&mask;
        check((m*rot-s.y)%span==0 && s.y<=m && 0<s.x && s.x<=(U(1)<<b));
        grouped[s.a].push_back({s.y,std::uint32_t(s.x),std::uint32_t(rot)});
    }
    std::vector<State>().swap(active);
    for(unsigned a=0;a<=b;a++){
        const auto& group=grouped[a];
        if(group.empty())continue;
        const U m=pow3[a];
        std::vector<End> ends;
        for(U z=0;z<span;z++){
            U y=(z*m)&mask,mul=1,odd=a;
            bool valid=true;
            for(unsigned j=1;j<=t;j++){
                if(y&1){y=(3*y+1)/2;mul*=3;odd++;}else y/=2;
                if(odd*scale<=(b+j)*slope){valid=false;break;}
            }
            if(valid){
                check(y<=mul && mul<scale);
                ends.push_back({std::uint32_t(z),std::uint32_t(mul),std::uint32_t(y),std::uint32_t(odd)});
            }
        }
        std::atomic<std::size_t> cursor(0);
        std::vector<Profile> records(threads);
        auto work=[&](unsigned id){
            auto& hist=records[id];
            for(;;){
                const auto k=cursor.fetch_add(1);
                if(k>=group.size())break;
                const auto s=group[k];
                for(const auto& e:ends){
                    U q=(U(e.shift)-s.rotate)&mask;
                    U x=s.x+(q<<b);
                    W y=((W(q)*m+s.z)>>t)*e.mul+e.add;
                    unsigned j=fail_time(y,p,e.odd*scale-p*slope,tab.data());
                    hist[j].see(x);
                }
            }
        };
        std::vector<std::thread> workers;
        for(unsigned i=0;i<threads;i++) workers.emplace_back(work,i);
        for(auto& job:workers)job.join();
        U count=0; unsigned latest=0;
        for(unsigned j=p+1;j<=limit;j++){
            Bin h;
            for(const auto& hist:records) h.merge(hist[j]);
            if(!h.count)continue;
            count+=h.count;latest=j;
            out<<p<<','<<b<<','<<a<<','<<group.size()<<','<<ends.size()<<','<<j<<','
               <<h.count<<','<<h.small<<','<<h.unit<<','<<h.first<<"\n";
        }
        check(count==group.size()*ends.size());
        out.flush();
        std::cerr<<"prefix odd "<<a<<" scanned "<<count<<" last "<<latest<<"\n";
    }
    out.close();check(!out.fail());
    return 0;
}
