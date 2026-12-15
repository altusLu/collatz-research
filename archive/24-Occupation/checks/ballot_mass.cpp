// Simultaneous exact binary screens and harmonic inverse sums, T277 and T281.
// ballot_mass max_depth threads output.csv
#define main unused_descent_runner
#include "descent.cpp"
#undef main

namespace {
constexpr unsigned levels=28;
constexpr unsigned logfloor[]={0,202,405,608,811,1014,1217,1420,1623,1825,2028,2231,2434,2637,2840,3043,3246,3448,3651,3854,4057,4260,4463,4666,4869,5071,5274,5477,5680};
constexpr unsigned c[]={75,2,2,24};
inline W inv80(U z){
#if defined(__clang__) && defined(_M_X64)
    const U a=U(1)<<16;
    const U hi=z>a?0:a/z;
    U low,rem;
    __asm__("divq %4" : "=a"(low), "=d"(rem) : "a"(U(0)), "d"(a-hi*z), "r"(z));
    return (W(hi)<<64)|low;
#else
    return (W(1)<<80)/z;
#endif
}

struct Line {
    U points=0,units=0,least=0,leaves=0,top=0;
    W recip=0,mass=0,high=0;
    void add(U x,W z){
        points++;
        if(x%3){
            units++;
            if(!least || x<least) least=x;
            recip+=z;
        }
    }
    void hit(W z,bool upper){
        mass+=z;leaves++;
        if(upper){high+=z;top++;}
    }
    void merge(const Line& r){
        points+=r.points;units+=r.units;leaves+=r.leaves;top+=r.top;
        if(r.least && (!least || r.least<least)) least=r.least;
        recip+=r.recip;mass+=r.mass;high+=r.high;
    }
};

struct Reports {
    Line data[2][levels+1];
    void extend(U z,unsigned j,unsigned a,unsigned gap,unsigned lo,unsigned plain,unsigned score){
        if(j){
            if(logfloor[a]>=127*j) plain=0;
            if(logfloor[a]>=gap) score=0;
            bool keep0=j<=plain,keep1=j<=score;
            if(!keep0 && !keep1)return;
            if(j>=lo){
                const W mass=inv80(z);
                if(keep0)data[0][j].hit(mass,j==lo);
                if(keep1)data[1][j].hit(mass,j==lo);
            }
            if(j>=plain && j>=score)return;
        }
        const U m=2*z;
        extend(m,j+1,a,gap+128-c[m%4],lo,plain,score);
        if(z%3==2){
            const U x=(m-1)/3;
            extend(x,j+1,a+1,gap+128-c[x%4],lo,plain,score);
        }
    }
    void start(U b,unsigned lo,unsigned stop){
        U y=b;
        unsigned a=0,gap=0,plain=stop,score=stop;
        for(unsigned j=1;j<=stop;j++){
            a+=unsigned(y&1);
            gap+=128-c[y%4];
            if(plain==stop && logfloor[a]<127*j) plain=j-1;
            if(logfloor[a]<gap){score=j-1;break;}
            y=(y&1)?(3*y+1)/2:y/2;
        }
        if(score<lo)return;
        const W inv=inv80(b);
        for(unsigned j=lo;j<=plain;j++)data[0][j].add(b,inv);
        for(unsigned j=lo;j<=score;j++)data[1][j].add(b,inv);
        extend(b,0,0,0,lo,plain,score);
    }
};

void pair_out(std::ostream& file,W z){
    file<<','<<U(z>>64)<<','<<U(z);
}
}

int main(int argc,char** argv){
    check(argc==4);
    unsigned n=std::stoul(argv[1]),threads=std::stoul(argv[2]);
    check(n>=8 && n<=levels && threads>0 && threads<=16);
    std::vector<Reports> groups(threads);
    std::atomic<U> pos(128);
    const U end=U(1)<<n,block=256;
    auto work=[&](unsigned id){
        for(;;){
            U k=pos.fetch_add(block);
            if(k>=end)break;
            for(U b=k+1;b<=std::min(end,k+block);b+=2){
                const unsigned lo=64-unsigned(__builtin_clzll(b-1));
                groups[id].start(b,lo,n);
            }
        }
    };
    std::vector<std::thread> jobs;
    for(unsigned id=0;id<threads;id++)jobs.emplace_back(work,id);
    for(auto& j:jobs)j.join();
    std::ofstream out(argv[3],std::ios::binary);
    check(bool(out));
    out<<"score,depth,points,units,minimum,leaves,top_leaves,D_hi,D_lo,mass_hi,mass_lo,top_hi,top_lo\n";
    for(unsigned sharp=0;sharp<2;sharp++) for(unsigned j=8;j<=n;j++){
        Line h;
        for(const auto& r:groups) h.merge(r.data[sharp][j]);
        out<<sharp<<','<<j<<','<<h.points<<','<<h.units<<','<<h.least<<','<<h.leaves<<','<<h.top;
        pair_out(out,h.recip); pair_out(out,h.mass); pair_out(out,h.high);
        out<<"\n";
    }
    out.close();check(!out.fail());
    return 0;
}
