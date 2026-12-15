/* Rebuild the positive-map uncovered cases, then measure each first entry
   into the entire union of fast paths. No inference from a timeout to infinity.
   C++17, <250 MiB. Exit on an unknown clock or overflow. */
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <unordered_set>
#include <vector>
using U=std::uint64_t;
using I=std::uint32_t;
using Mark=std::unordered_set<U>;

static U T(U x){
    if(!(x&1)) return x/2;
    if(x>(std::numeric_limits<U>::max()-1)/3) throw std::overflow_error("orbit");
    return (3*x+1)/2;
}

struct Block {
    U m[13][4096]{},c[13][4096]{};
    Block(){
        for(I x=0;x<4096;++x){
            U z=x,p=1;
            for(int i=0;i<=12;++i){
                m[i][x]=p; c[i][x]=z;
                if(z&1) p*=3;
                z=T(z);
            }
        }
    }
    // Only used within trajectories already tested for overflow, including
    // every intermediate state. Partial blocks use the lower j bits only.
    U at(U x,I steps) const {
        while(steps){
            I j=std::min(steps,12u),r=I(x)&((1u<<j)-1);
            x=(x>>j)*m[j][r]+c[j][r];
            steps-=j;
        }
        return x;
    }
};
const Block block;

struct Case {I v,d; U endpoint;};
void run(I i, const std::vector<std::uint16_t>& K){
    I k=i*13/25,j=0;
    while((j+1)*(j+1)<=i) ++j;
    k+=j;
    I s=1,P=3;
    while(4*s<k || (k-2*s)*(k-2*s)>4*s){ ++s; P*=3; }
    I R=1u<<(i-k-1),a=5*i-k,t=8*i-k,M=P*R;
    if(2*M>=K.size()) throw std::logic_error("clock range");
    std::vector<I> fast;
    std::vector<Case> candidates,missing;
    Mark tree;
    for(I c=1;c<P;++c){
        if(c%3==0) continue;
        fast.clear(); candidates.clear(); missing.clear();
        I max_k=0;
        for(I v=c;v<M;v+=P){
            const I u=v+M;
            if(K[u]<=a){
                fast.push_back(u);
                max_k=std::max(max_k,I(K[u]));
            }
            if(K[v]>t) candidates.push_back({v,K[v]-t,block.at(v,t)});
        }
        if(fast.empty()) throw std::runtime_error("unexpected empty class at i>=23");
        if(candidates.empty()) continue;
        for(const auto& b:candidates){
            bool met=false;
            for(I u:fast){
                // A state y can only occur at position K(u)-K(y).
                if(K[u]>=b.d && block.at(u,K[u]-b.d)==b.endpoint){met=true;break;}
            }
            if(!met) missing.push_back(b);
        }
        if(missing.empty()) continue;
        tree.clear();
        for(U x:fast) while(tree.insert(x).second && x!=1) x=T(x);
        for(auto b:missing){
            U z=b.v;
            I first=0;
            while(tree.count(z)==0){
                z=T(z);
                if(++first>K[b.v]) throw std::logic_error("tree must include 1");
            }
            if(first<=t || b.d!=K[b.v]-t) throw std::logic_error("wrong miss");
            std::cout<<i<<','<<k<<','<<s<<','<<c<<','<<(b.v-c)/P<<','<<b.v<<','
                     <<t<<','<<a<<','<<fast.size()<<','<<max_k<<','<<b.endpoint<<','
                     <<K[b.v]<<','<<b.d<<','<<first-t<<','<<z<<'\n';
        }
    }
}
int main(){
    // Maximum of 2*3^s*R over the selected historical groups through i=36.
    const I limit=80621568;
    std::vector<std::uint16_t> K(limit+1);
    for(I x=2;x<=limit;++x){
        U z=x; I t=0;
        while(z>=x){
            z=T(z);
            if(++t>=10000) throw std::runtime_error("unresolved");
        }
        t+=K[z];
        if(t>=65535) throw std::overflow_error("clock");
        K[x]=std::uint16_t(t);
    }
    std::cout<<"i,k,s,c,q,v,t,a,fast,max_fast,endpoint,K,remaining,extra,first_join\n";
    for(I i=23;i<=36;++i) run(i,K);
}
