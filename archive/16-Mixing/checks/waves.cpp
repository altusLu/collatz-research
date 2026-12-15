// Prefix-conditioned, ordered pairs (with replacement), then restrict both starts.
// All counters are integer. Terminal components are certified by explicit cycles.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>
using I = int;
using Z = std::int64_t;
using U = std::uint64_t;
constexpr I bound=1<<20, cap=2*26*26, nc=6;
struct Rec { I steps=0, num=0, alt=0, id=-1; };
struct Tail { I num=0, alt=0, last=0; };
struct Point { I id,steps,a,b,score; };
struct Map {
    I d, denom, roots[nc]{}, rate[nc]{};
    std::vector<Rec> memo;
    std::vector<Tail> post;
    U next(U y) const {
        if(!(y&1)) return y/2;
        if(y>(std::numeric_limits<U>::max()-5)/3) throw std::overflow_error("path");
        return (d<0 ? 3*y-1 : 3*y+U(d))/2;
    }
    Rec climb(U z,I known) const {
        I t=0,a=0,b=0;
        // A small start can flow to a larger minimum, e.g. 3 under +5.
        while(z>U(known) && !(z<=347 && memo[std::size_t(z)].id>=0)) {
            I e=I(z%2); a+=e; b+=(t&1)? -e:e;
            z=next(z);
            if(++t>20000) {
                std::cerr<<"unclassified d="<<d<<" target at most "<<known<<" state "<<z<<'\n';
                throw std::runtime_error("unclassified trajectory");
            }
        }
        auto v=memo[std::size_t(z)];
        if(v.id<0) throw std::runtime_error("memo");
        return {t+v.steps,a+v.num,b+((t&1)?-v.alt:v.alt),v.id};
    }
    explicit Map(I offset):d(offset),denom(d==1?2:d==-1?33:270),
                         memo(bound+1),post(nc*(cap+1)) {
        std::vector<I> values=d==1?std::vector<I>{1}:d==-1?
             std::vector<I>{1,5,17}:std::vector<I>{1,5,19,23,187,347};
        for(I id=0;id<I(values.size());++id) {
            I root=values[id]; roots[id]=root; memo[root].id=id;
            I a=0,b=0; U z=U(root);
            for(I t=0;t<=cap;++t) {
                post[id*(cap+1)+t]={a,b,I(z%2)};
                if(t && !rate[id] && z==U(root)) {
                    if(a*denom%t) throw std::runtime_error("period");
                    rate[id]=a*denom/t;
                }
                I e=I(z%2); a+=e; b+=(t&1)?-e:e;
                z=next(z);
            }
            if(!rate[id]) throw std::runtime_error("cycle");
        }
        for(I x=1;x<=bound;++x) if(memo[x].id<0) memo[x]=climb(U(x),x-1);
    }
    Point get(I x, I h) const {
        auto v=x<=bound ? memo[x]:climb(U(x),bound);
        I a=0,b=0,end=0;
        if(v.steps>h) {
            U z=U(x);
            for(I u=0;u<h;++u) {
                I e=I(z%2); a+=e; b+=(u&1)?-e:e; z=next(z);
            }
            end=I(z%2);
        } else {
            auto e=post[v.id*(cap+1)+h-v.steps];
            a=v.num+e.num; b=v.alt+((v.steps&1)?-e.alt:e.alt);
            end=e.last;
        }
        if(a<0 || a>h || b < -h/2 || b>h/2) throw std::logic_error("count");
        return {v.id,v.steps,a,b,2*a-h-(x%2)+end};
    }
};
struct Moments {
    Z n=0,s=0,t=0;
    void add(I x){++n; s+=x; t+=Z(x)*x;}
    Z gap() const {return 2*(n*t-s*s);}
};
struct Group {
    Moments dc,pi,limit,by[nc];
    void add(const Point& p, I l){
        dc.add(p.a); pi.add(p.b); limit.add(l); by[p.id].add(p.a);
    }
};
struct Row {
    Z starts=0,pairs=0,nt=0,maxd=0,odd=0,score=0,ss=0,alt=0,asym=0;
    Z same=0,cross=0,eq=0,flat=0,mass=0,err=0;
    void point(const Point& p, I l, I den,I h){
        ++starts; nt+=p.steps>h; maxd=std::max(maxd,Z(p.steps));
        odd+=p.a; score+=p.score;
        Z diff=Z(den)*p.a-Z(h)*l; err+=diff*diff;
    }
    void finish(const Group& g,const Map& map) {
        Z n=g.dc.n; if(!n) return;
        pairs+=n*n; ss+=g.dc.gap(); alt+=g.pi.gap(); asym+=g.limit.gap();
        mass+=n*g.limit.s;
        for(I a=0;a<nc;++a) {
            auto u=g.by[a]; if(!u.n) continue;
            same+=u.gap(); cross+=u.n*(n-u.n);
            for(I b=0;b<a;++b) if(map.rate[a]==map.rate[b]){
                auto v=g.by[b]; eq+=2*u.n*v.n;
                flat+=2*(u.n*v.t+v.n*u.t-2*u.s*v.s);
            }
        }
    }
};
static void run(const Map& map,I r,I j) {
    I h=2*r*r,q=0;
    while((q+1)*(q+1)<=j)++q;
    I k=13*j/25+q,M=1<<(j-1),P=1<<k;
    Row rows[6]; I size=map.d==5?6:1;
    for(I c=1;c<=P;++c) {
        Group g[6];
        for(I x=c;x<=M;x+=P) {
            auto p=map.get(x,h);
            I l=map.rate[p.id];
            auto add=[&](I idx){g[idx].add(p,l); rows[idx].point(p,l,map.denom,h);};
            add(0);
            if(map.d==5 && x%5){add(1);add(1+x%5);}
        }
        for(I a=0;a<size;++a) rows[a].finish(g[a],map);
    }
    for(I id=0;id<size;++id) {
        auto& v=rows[id];
        if(v.ss<v.same+v.flat || v.cross>v.pairs || v.eq>v.cross ||
           v.ss+v.alt>v.pairs*h*h/2) throw std::logic_error("moments");
        std::cout<<map.d<<','<<r<<','<<j<<','<<k<<','<<h<<','<<id<<','<<map.denom
          <<','<<v.starts<<','<<v.pairs<<','<<v.nt<<','<<v.maxd<<','<<v.odd
          <<','<<v.score<<','<<v.ss<<','<<v.alt<<','<<v.asym<<','<<v.same<<','
          <<v.cross<<','<<v.eq<<','<<v.flat<<','<<v.mass<<','<<v.err<<'\n';
    }
}
int main() try {
    std::cout<<"bias,r,j,k,h,filter,unit,starts,pairs,after_h,max_entry,odds,score,dc_sq,"
               "pi_sq,cycle_sq,same_sq,cross,flat_pairs,flat_sq,cycle_sum,point_err\n";
    for(I d:{1,-1,5}){
        Map map(d);
        for(I r:{12,16,20,24,26}) {
            run(map,r,r);
            run(map,r,89*r/100);
        }
    }
} catch(const std::exception& ex) {
    std::cerr<<ex.what()<<'\n'; return 2;
}
