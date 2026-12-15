// C++17. Conditional variances and Shannon entropies with exact class sizes.
// D+ stops at {1,2}. D- stops at 1. Non-1 cycles for - have D=infinity.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
const unsigned INF=65535;
const int B=4;
const double lo=.05,hi=.06;
U nextstate(U x,int s){
    if(!(x&1))return x/2;
    assert(x<=(numeric_limits<U>::max()-1)/3);
    return s==1?(3*x+1)/2:(3*x-1)/2;
}
double hbin(double p){
    return (p<=0||p>=1)?0:-p*log2(p)-(1-p)*log2(1-p);
}
struct Cell{
    unsigned size=0,c[B]={};
    double f=0;
    void add(const Cell& b){
        size+=b.size;
        for(int i=0;i<B;i++)c[i]+=b.c[i];
        f+=b.f;
    }
};
struct Result{
    long double var[B+1]={},ent[B]={},unresolved=0;
};
Result stats(const vector<Cell>&cs,unsigned N,long double f2){
    Result out;
    U tot=0;
    for(auto&a:cs){
        if(!a.size)continue;
        tot+=a.size;
        for(int i=0;i<B;i++){
            double p=a.c[i]/double(a.size);
            out.var[i]+=a.c[i]*(1-p);
            out.ent[i]+=a.size*hbin(p);
        }
        // A path through 5 has saturated score and hence is always in the gate.
        assert(a.c[2]<=a.c[3]);
        if(a.c[3])out.unresolved+=a.c[3]*hbin(a.c[2]/double(a.c[3]));
        out.var[B]-=a.f*a.f/a.size;
    }
    assert(tot==N);
    out.var[B]+=f2;
    for(int i=0;i<=B;i++)out.var[i]/=N;
    for(int i=0;i<B;i++)out.ent[i]/=N;
    out.unresolved/=N;
    return out;
}
int main(int argc,char**argv){
    int cap=argc>1?stoi(argv[1]):22;
    if(cap<12||cap>25)return 1;
    unsigned N=1u<<cap;
    ofstream gates("gates.csv");gates<<setprecision(14);
    gates<<"sign,L,k,s,modulus,n_gate,n_hit5,H_hit5_given_modulus,H_hit5_given_gate_and_modulus,gain_from_gate\n";
    ofstream out("information.csv"),scores("scores.csv");
    out<<setprecision(14);
    out<<"sign,L,k,s,modulus,mean_cell,label,mean,V_binary,V_mixed,delta,H_binary,H_mixed,I_bits\n";
    scores<<"sign,L,phi_zero,phi_one,phi_middle,nonunit_cycle,hit5,timeout8L\n";
    for(int sign:{1,-1}){
        vector<uint16_t> D(N+1), len(N+1);
        unsigned worst=0;double closest=1.;
        if(sign>0)len[2]=1;
        vector<double> R(N+1);
        vector<uint8_t> hit(N+1);
        if(sign<0) for(unsigned n:{5,17}){
            U x=n;int k=0,q=0;
            do {++k;q+=x&1;x=nextstate(x,sign);assert(x>=n&&k<50);}while(x!=n);
            assert(q*log(3.)-k*log(2.)>hi);
            D[n]=INF;len[n]=k;R[n]=hi;hit[n]=n==5;
        }
        for(unsigned n=2;n<=N;n++){
            if(sign<0&&(n==5||n==17))continue;
            if(sign==1&&n==2)continue;
            U x=n;unsigned ev=0,steps=0;double r=0;bool via5=false;
            for(int i=0;x>=n && !(sign<0&&(x==5||x==17));i++){
                assert(i<50000);++steps;
                via5|=x==5;
                if(x&1)r+=sign*log1p(sign/(3.*x));
                else ev++;
                x=nextstate(x,sign);
            }
            assert(x<n || (sign<0&&(x==5||x==17)));
            if(D[x]==INF)D[n]=INF;
            else {assert(ev+D[x]<INF);D[n]=ev+D[x];}
            // All points of the two known nonunit cycles have clipped cost hi.
            // This recursively counted length can overcount the two cycles.
            // It still bounds the number of distinct departures before 1 or repetition.
            assert(steps+len[x]<65535);
            len[n]=steps+len[x];worst=max<unsigned>(worst,len[n]);
            if (R[x]<hi)closest=min(closest,abs(r+R[x]-hi));
            R[n]=min(hi,r+R[x]);hit[n]=via5||hit[x];
            if(hit[n])assert(R[n]>=hi);
        }
        cout<<"sign "<<sign<<" simple length <= "<<worst<<", smallest unsaturated-parent distance to 0.06 "<<closest<<"\n";
        assert(closest>1e-12);
        len.clear();len.shrink_to_fit();
        for(int L=10;L<=cap;L++){
            int k=52*L/100,smax=int(sqrt(L));
            unsigned K=1u<<k,top=1u<<L,M=K;
            for(int b=0;b<smax;b++)M*=3;
            vector<Cell> cells(M);
            U zeros=0,ones=0,inf=0;
            long double f2=0;
            for(unsigned n=1;n<=top;n++){
                auto &a=cells[(n-1)%M];a.size++;
                a.c[0]+=D[n]>8*L;a.c[1]+=D[n]>5*L/2;a.c[2]+=hit[n];
                double f=clamp((R[n]-lo)/(hi-lo),0.,1.);
                a.c[3]+=f==1; if(sign==1)assert((f==1)==bool(hit[n]));
                zeros+=f==0;ones+=f==1;inf+=D[n]==INF;
                if(D[n]==INF)assert(f==1);
                a.f+=f;f2+=f*f;
            }
            vector<Result> res(smax+1);
            for(int s=smax;s>=0;s--){
                res[s]=stats(cells,top,f2);
                if(s>0){
                    M/=3;
                    for(unsigned a=0;a<M;a++){
                        cells[a].add(cells[a+M]);
                        cells[a].add(cells[a+2*M]);
                    }
                    cells.resize(M);
                }
            }
            Cell c;for(auto&a:cells)c.add(a);
            assert(c.size==top);
            scores<<sign<<","<<L<<","<<zeros<<","<<ones<<","<<top-zeros-ones<<","<<inf<<","<<c.c[2]<<","<<c.c[0]<<"\n";
            string label[]={"timeout8","timeout2.5","hit5","gate","phi"};
            for(int s=0;s<=smax;s++){
                if(s>0)M*=3;
                auto H5=res[s].ent[2],HH=res[s].unresolved;
                assert(HH<=H5+1e-11);
                gates<<sign<<","<<L<<","<<k<<","<<s<<","<<M<<","<<ones<<","<<c.c[2]<<","<<H5<<","<<HH<<","<<H5-HH<<"\n";
                if(s==0)continue;
                for(int i=0;i<=B;i++){
                    auto V=res[0].var[i],v=res[s].var[i],delta=V-v;
                    assert(delta>=-1.e-11&&res[s-1].var[i]>=v-1.e-11);
                    out<<sign<<","<<L<<","<<k<<","<<s<<","<<M<<","<<double(top)/M<<","<<label[i]<<","<<(i<B?double(c.c[i]):c.f)/top<<","<<V<<","<<v<<","<<delta<<",";
                    if(i<B){
                        auto H=res[0].ent[i],h=res[s].ent[i],gain=H-h;
                        assert(gain>=-1.e-11 && gain <= 2*sqrt(max(0.L,delta))/log(2.)+1.e-10);
                        out<<H<<","<<h<<","<<gain;
                    }else out<<",,";
                    out<<"\n";
                }
            }
        }
        cout<<"sign "<<sign<<", last n="<<N<<". OK\n";
    }
}
