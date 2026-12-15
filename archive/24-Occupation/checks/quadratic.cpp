// Quadratic majorants for the full-period ratio <H_d^2/W_k>.
// clang++ -std=c++17 -O3 -pthread quadratic.cpp -o quadratic
// quadratic TRITS START_K EXTRA_STEPS THREADS OUTPUT.csv
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>
using C=std::uint32_t;
using U=std::uint64_t;
using W=unsigned __int128;
constexpr U S=U(1)<<29,SQ=S*S,A=U(1)<<22;
static C units,threads;
static void check(bool ok){if(!ok)throw std::runtime_error("quadratic check");}
static std::string decimal(W a){
    std::string s;
    do{s+=char('0'+a%10);a/=10;}while(a);
    std::reverse(s.begin(),s.end());return s;
}
template<class T> struct Pair{
    std::vector<T> a,b;
    T zero;
    explicit Pair(T u=0):a(units,u),b(units,u),zero(u){}
    T at(C z) const {return z%3==1?a[z/3]:z%3==2?b[z/3]:zero;}
    std::vector<T>& select(C c){return c%3==1?a:b;}
};
struct alignas(64) Result{
    W norm=0,deduct=0;
    U largest=0,weights=0;
    W centers=0;
    void add(const Result& r){
        norm+=r.norm;deduct+=r.deduct;largest=std::max(largest,r.largest);
        centers+=r.centers;weights+=r.weights;
    }
};
template<class Fn> static Result run(Fn fn) {
    std::vector<Result> tally(threads);
    std::vector<std::thread> pool;
    auto work=[&](C t){fn(C(U(t)*units/threads),C(U(t+1)*units/threads),tally[t]);};
    for(C t=1;t<threads;t++)pool.emplace_back(work,t);
    work(0);
    for(auto& t:pool)t.join();
    Result total;
    for(auto& r:tally)total.add(r);
    return total;
}
static inline C round_v(U v){return C(1+(2*SQ-1)/v);}
static C pow2(C e){
    C z=1;
    while(e--)z=2*z%(3*units);
    return z;
}
// Complete numerator 2^m H_m, in coordinates z=2^k y modulo 3^m.
static void exact(Pair<U>& a,Pair<U>& w,C m,C k){
    C c=pow2(k-m);
    for(C j=0;j<m;j++) {
        auto& x=a.select(c);
        auto& out=w.select(c);
        run([&](C lo,C hi,Result&){
            C q=(lo+c/3)%units;
            for(C i=lo;i<hi;i++){
                out[q]=x[q]+3*a.at(i);
                if(++q==units)q=0;
            }
        });
        x.swap(out);
        c=2*c%(3*units);
    }
    U scale=A>>m;
    a.zero=scale;
    for(auto& e:a.a)e*=scale;
    for(auto& e:a.b)e*=scale;
}
static inline W charge(C v,U a){
    check(a<(U(1)<<41) && W(v)*a<(U(1)<<54));
    return W(v*a)*a;
}
static Result norm(Pair<C>& v,Pair<U>& a){
    Result r=run([&](C l,C h,Result& t){
        for(C j=l;j<h;j++){
            t.norm+=charge(v.a[j],a.a[j])+charge(v.b[j],a.b[j]);
            t.largest=std::max(t.largest,std::max(a.a[j],a.b[j]));
            t.weights+=v.a[j]+U(v.b[j]);t.centers+=a.a[j]+a.b[j];
        }
    });
    r.norm+=units*charge(v.zero,a.zero);
    r.largest=std::max(r.largest,a.zero);
    r.weights+=U(units)*v.zero;r.centers+=W(units)*a.zero;
    return r;
}
// Denominator curvature v and center a at the old level. 3i+c indexes the
// odd-inverse parent. The three trit lifts are i, i+units and i+2*units.
template<bool paired>
static Result advance(Pair<C>& v,Pair<C>& w,Pair<U>& a,Pair<U>& y,C c){
    auto& left=v.select(c); auto& right=v.select(3-c%3);
    auto& vl=w.select(c); auto& vr=w.select(3-c%3);
    auto& x=a.select(c); auto& z=a.select(3-c%3);
    auto& al=y.select(c); auto& ar=y.select(3-c%3);
    const C h=units/3;
    const U fixed=9*SQ/(3*U(v.zero));
    Result r=run([&](C lo,C hi,Result& t){
        C q=(lo+c/3)%units;
        for(C i=lo;i<hi;i++){
            U extra=fixed;
            U odd=a.zero;
            if(i%3){
                const auto& vv=v.select(i);
                C l=i/3;
                U v0=vv[l],v1=vv[l+h],v2=vv[l+2*h];
                U u=v0+v1+v2;
                extra=9*SQ/u;
                if constexpr(paired){
                    const auto& aa=a.select(i);
                    U p=v0*aa[l]+v1*aa[l+h]+v2*aa[l+2*h];
                    U d=p/u,rem=p-u*d;
                    t.deduct+=W(d)*(p+rem);
                    odd=d+(rem!=0);
                }
            }
            C vq=round_v(2*S+SQ/left[q]+extra);
            C vi=round_v(2*S+SQ/right[i]);
            vl[q]=vq;vr[i]=vi;
            if constexpr(paired){
                U aq=(x[q]+3*odd+1)>>1,ai=(z[i]+1)>>1;
                al[q]=aq;ar[i]=ai;
                t.norm+=charge(vq,aq)+charge(vi,ai);
                t.largest=std::max(t.largest,std::max(aq,ai));
                t.weights+=vq+U(vi);t.centers+=aq+ai;
            }
            if(++q==units)q=0;
        }
    });
    w.zero=round_v(2*S+SQ/v.zero);
    if constexpr(paired){
        r.deduct+=units*charge(v.zero,a.zero);
        y.zero=(a.zero+1)/2;
        r.norm+=units*charge(w.zero,y.zero);
        r.largest=std::max(r.largest,y.zero);
        r.weights+=U(units)*w.zero;r.centers+=W(units)*y.zero;
        std::swap(a,y);
    }
    std::swap(v,w);
    return r;
}
int main(int argc,char**argv){
    check(argc==6);
    C m=std::stoul(argv[1]),k=std::stoul(argv[2]),steps=std::stoul(argv[3]);
    threads=std::stoul(argv[4]);
    check(m>=2 && m<=19 && k>m && k+U(steps)<=4096 && threads>=1 && threads<=16);
    units=1;
    for(C j=1;j<m;j++)units*=3;
    const C mod=3*units;
    const W den=W(2)*S*A*A*mod;
    std::ofstream out(argv[5],std::ios::binary);
    check(bool(out));
    out<<"m,d,k,weights,centers,max_a,norm,deduct,error,upper\n";
    auto start=std::chrono::steady_clock::now();
    Pair<C> v{C(S)},w;
    Pair<U> a(1),y;
    C c=2;
    for(C j=1;j<k;j++){
        advance<false>(v,w,a,y,c);
        c=2*c%mod;
    }
    exact(a,y,m,k);
    Result r=norm(v,a);
    W lost=0;
    for(C i=0;i<=steps;i++){
        W bound=2*r.norm+lost;
        check(bound<=den && r.largest>0);
        out<<m<<','<<m+i<<','<<k+i<<','<<r.weights<<','<<decimal(r.centers)<<','<<r.largest
           <<','<<decimal(r.norm)<<','<<decimal(r.deduct)<<','<<decimal(lost)<<','<<decimal(bound)<<'\n';
        if(i%64==0||i==steps){
            out.flush();check(bool(out));
            std::cerr<<"m="<<m<<" d="<<m+i<<" k="<<k+i<<" in "
              <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<" s\n";
        }
        if(i==steps)break;
        W prev=r.norm;
        r=advance<true>(v,w,a,y,c);
        c=2*c%mod;
        check(r.deduct<=prev);
        lost+=prev-r.deduct;
    }
    out.close();check(!out.fail());
}
