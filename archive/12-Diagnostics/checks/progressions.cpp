/* Compressed positive-map check. No assumptions on eventual convergence.
   At most 2*R*3^s states for each selected slice. C++17. */
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <unordered_set>
#include <vector>
using U=std::uint64_t;
using I=std::uint32_t;
using Vec=std::vector<U>;
U step(U x){
    if(!(x&1)) return x/2;
    if(x>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("orbit");
    return (3*x+1)/2;
}

// Compute multiplicity of T^k(r)=c over r in [1,2^k], split by odd count.
Vec masses(int k,int s){
    std::vector<Vec> dp(s+1);
    dp[0]={0,1};
    for(int i=0;i<k;i++){
        std::vector<Vec> next(s+1);
        I p=1;
        for(int j=0;j<=s;j++,p*=3) next[j].assign(p+1,0);
        p=1;
        for(int j=0;j<=std::min(i,s);j++,p*=3){
            for(I c=1;c<=p;++c) if(dp[j][c]){
                for(I x:{c,c+p}){
                    int odd=j+(x%2?1:0);
                    if(odd<=s) next[odd].at(static_cast<I>(step(x)))+=dp[j][c];
                }
            }
        }
        dp.swap(next);
    }
    return dp[s];
}

// Mark each terminal segment once. For large i check the window end using
// C08. At i<=28 compare actual state sets without knowing any later clocks.
void run(int L,int k,int s){
    Vec mass=masses(k,s);
    I P=I(mass.size()-1),R=1u<<(L-k-1);
    U bound=U(P)*R*2;
    if(bound>100000000) throw std::length_error("clock memory cap");
    const I a=5*L-k,b=8*L-k;
    std::vector<std::uint16_t> K(bound+1);
    for(I x=2;x<=bound;++x){
        U z=x;
        I t=0;
        while(z>=x && t<=b){z=step(z); ++t;}
        if(t<=b) t+=K[z];
        K[x]=std::uint16_t(std::min(t,b+1));
    }
    U groups=0,nclasses=0,fast=0,late=0,empty=0,ontime_absent=0,miss=0,badclasses=0;
    U first_c=0,first_q=0;
    U unit_misses[3]{},unrealized_misses=0,unit_empty=0;
    std::vector<U> stamped; // window endpoints, sorted and deduplicated
    std::vector<U> slow;
    std::vector<I> good;
    std::unordered_set<U> common;
    for(I c=1;c<P;++c){
        U weight=mass[c];
        if(c%3==0){
            if(weight) throw std::logic_error("non-unit");
            continue;
        }
        groups+=(weight!=0); nclasses+=weight;
        good.clear(); slow.clear();
        for(I q=0;q<R;++q){
            I v=c+P*q, u=v+P*R;
            if(K[u]<=a) good.push_back(u);
            if(K[v]>b) slow.push_back(v);
        }
        fast+=weight*good.size(); late+=weight*slow.size();
        if(good.empty()){
            empty+=weight; ontime_absent+=weight*(R-slow.size());
            miss+=weight*slow.size(); badclasses+=weight!=0;
            unit_misses[c%3]+=R; ++unit_empty;
            if(!weight) unrealized_misses+=R;
            if(weight && !first_c) first_c=c;
            continue;
        }
        if(slow.empty()) continue;
        common.clear();
        if(L<=28){
            for(U x:good){
                while(common.insert(x).second && x!=1) x=step(x);
            }
        }else{
            stamped.clear();
            for(U x:slow){
                for(I t=0;t<b;++t) x=step(x);
                stamped.push_back(x);
            }
            // Dense window labels are unnecessary. Only mark target states seen
            // in at least one fast path. A fixed filter rejects most lookups.
            static std::vector<I> tag(1<<20);
            static I epoch=0;
            ++epoch;
            for(U t:stamped) tag[t&(tag.size()-1)]=epoch;
            for(U x:good){
                while(x!=1){
                    if(tag[x&(tag.size()-1)]==epoch) common.insert(x);
                    x=step(x);
                }
            }
        }
        bool bad=false;
        for(I j=0;j<slow.size();++j){
            bool met=false;
            if(L<=28){
                U x=slow[j];
                for(I t=0;t<=b;++t){
                    if(common.count(x)){met=true; break;}
                    x=step(x);
                }
            }else met=common.count(stamped[j])!=0;
            if(!met){
                bad=true; miss+=weight;
                ++unit_misses[c%3]; unrealized_misses+=weight==0;
                if(weight && !first_c){first_c=c; first_q=(slow[j]-c)/P;}
            }
        }
        badclasses+=bad && weight;
    }
    std::cout<<L<<','<<k<<','<<s<<','<<P<<','<<R<<','<<bound<<','<<groups<<','
             <<nclasses<<','<<fast<<','<<late<<','<<empty<<','<<ontime_absent<<','
             <<miss<<','<<miss+ontime_absent<<','<<badclasses<<','<<first_c<<','<<first_q<<','
             <<unit_misses[1]<<','<<unit_misses[2]<<','<<unrealized_misses<<','<<unit_empty<<std::endl;
}
int main(){
    std::cout<<"L,k,odd,P,R,clock_cap,states,classes,fast,late,empty_classes,ontime_no_fast,"
                "late_missed,uncovered,bad_states,first_c,first_q,"
                "unit_miss1,unit_miss2,unrealized_misses,empty_units\n";
    for(int L=10;L<=36;L++){
        int root=0;
        while((root+1)*(root+1)<=L) ++root;
        int k=L*13/25+root;
        for(int s=1;s<=k/2;++s) if(4*s>=k && (k-2*s)*(k-2*s)<=4*s){
            run(L,k,s);break;
        }
    }
}
