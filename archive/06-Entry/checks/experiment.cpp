// Enumerate positive Syracuse histories. All labels computed from actual paths.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t;
U odd(U x){assert(x);return x>>__builtin_ctzll(x);}
U sy(U x){assert((x&1)&&x<=(UINT64_MAX-1)/3);return odd(3*x+1);}
const array<unsigned,6> depth={0,1,2,4,8,16};
const int B=depth.size();
struct Hist{
 unordered_map<U,unsigned> id;
 vector<unsigned> freq;
 vector<unsigned char> hit;
 unsigned add(U x,unsigned w,bool g){
   auto p=id.emplace(x,id.size());
   if(p.second){freq.push_back(0);hit.push_back(g);}
   unsigned j=p.first->second;freq[j]+=w;
   assert(hit[j]==g);
   return j;
 }
 long double entropy(unsigned N){
   long double h=0;unsigned n=0;
   for(auto w:freq){n+=w;h+=w*log2l((long double)N/w);}
   assert(n==N);return h/N;
 }
};
struct Value{long double h,hg;};
Value cell_entropy(vector<unsigned>& a, Hist& ht,unsigned L,unsigned mod,const unsigned short *clocks=nullptr){
 unsigned N=1u<<L;
 vector<unsigned> c(ht.freq.size());vector<unsigned> used;
 long double sum=0,sg=0;
 vector<double> w(N/mod+3);
 for(size_t i=1;i<w.size();i++)w[i]=i*log2(double(i));
 // Arrays store odd sources only. The starting n determines the odd source.
 for(unsigned b=1;b<=min(mod,N);b++){
   unsigned n=0,gs=0;
   for(unsigned x=b;x<=N;x+=mod){
     unsigned j=a[odd(x)/2];if(clocks && clocks[odd(x)/2]+__builtin_ctz(x)>int(8*L))continue;n++;gs+=ht.hit[j];
     if(!(c[j]++))used.push_back(j);
   }
   sum+=w[n];sg+=w[gs]+w[n-gs];
   for(unsigned j:used){sum-=w[c[j]];sg-=w[c[j]];c[j]=0;}
   used.clear();
 }
 return {sum/N,sg/N};
}
// Full gate G and time-limited gate G_i are kept separate.
void timeout_entropy(ostream& out, const vector<unsigned>& a, const Hist& ht, unsigned L, unsigned k, unsigned e, unsigned mod, const vector<unsigned short>& clocks){
 const unsigned N=1u<<L;
 vector<long double> w(N/mod+3);
 for(size_t i=1;i<w.size();i++)w[i]=i*log2l((long double)i);
 auto loss=[&](unsigned x,unsigned y){return w[x+y]-w[x]-w[y];};
 long double J=0, Jfull=0, Jtimed=0; unsigned timeouts=0;
 for(unsigned b=1;b<=min(mod,N);b++){
   unsigned c[2][2]={{0,0},{0,0}};
   for(unsigned x=b;x<=N;x+=mod){
     unsigned u=odd(x)/2;
     unsigned slow=clocks[u]+__builtin_ctz(x)>int(8*L);
     ++c[ht.hit[a[u]]][slow];
   }
   unsigned z=c[0][1]+c[1][1];
   timeouts+=z;
   J+=loss(c[0][0]+c[1][0],z);
   Jfull+=loss(c[0][0],c[0][1])+loss(c[1][0],c[1][1]);
   Jtimed+=loss(c[0][0],z);
 }
 assert(J+1.e-9L>=Jfull && J+1.e-9L>=Jtimed);
 out<<L<<','<<k<<','<<e<<','<<e<<','<<double(N)/mod<<','<<timeouts<<','<<double(timeouts)/N<<','<<J/N<<','<<Jfull/N<<','<<Jtimed/N<<'\n';
}
int main(int argc,char**argv){
 unsigned cap=argc>1?stoi(argv[1]):24;
 assert(cap>=14&&cap<=25);
 ofstream tmo("timeouts.csv");
 tmo<<"L,k,b,s,mean_cell,timeouts,timeout_fraction,J,J_given_full_gate,J_given_timed_gate\n"<<setprecision(14);
 ofstream f("entropy.csv"),g("predict.csv"),h("branches.csv");
 f<<"root,L,d,labels,H,renyi18_19,hit5_count,max_shortcut_to_1\n"<<setprecision(14);
 g<<"root,L,d,k,b,s,mean_cell,H_base,H_extended,info_gain,H_ext_given_gate,success_fraction,H_success_weighted\n"<<setprecision(14);
 h<<"root,L,ray_length,entry_entropy,entry_parent_entropy,sum_branch_bits,hit_gate_count\n"<<setprecision(14);
 for(U root:{1,85,27,837799}){
   unordered_map<U,unsigned> site;
   for(U x=root;;x=sy(x)){
     assert(!site.count(x));site[x]=site.size();if(x==1)break;
   }
   for(unsigned L=14;L<=cap;L+=2){
     unsigned N=1u<<L;
     array<Hist,B> hist;
     vector<unsigned> ids(N/2);
     vector<unsigned> flow(site.size(),0);
     vector<map<U,unsigned>> sides(site.size());
     U path[1200];
     unsigned gates=0,mx=0,success=0;vector<unsigned short> times(root==1?N/2:0);
     for(unsigned n=1;n<=N;n+=2){
       U x=n;unsigned z=0,clock=0,t=99999;bool gate=false;
       while(true){
         assert(z<1199);path[z]=x;
         gate|=x==5;
         if(t==99999 && site.count(x))t=z;
         if(x==1)break;
         U a=sy(x);
         clock+=__builtin_ctzll(3*x+1);x=a;z++;
       }
       assert(t<=z);
       unsigned w=1+(L-(63-__builtin_clzll(n)));
       if(n!=1)w--;
       mx=max(mx,clock+w-1);
       if(root==1){
         assert(clock<65535);times[n/2]=clock;
         for(unsigned r=0;r<w;r++)success+=clock+r<=8*L;
       }
       if(gate)gates+=w;
       unsigned i=site.at(path[t]);
       flow[i]+=w;
       sides[i][t?path[t-1]:0]+=w;
       for(int b=0;b<B;b++){
         unsigned d=depth[b];
         U label=path[t-min(d,t)];
         // For root 1 at d>=1, the history itself determines whether 5 occurs.
         unsigned j=hist[b].add(label,w,b>0&&root==1&&gate);
         if(b==2)ids[n/2]=j;
       }
     }
     
     for(int b=0;b<B;b++){
       long double re=0;
       for(auto cnt:hist[b].freq)re+=powl((long double)cnt/N,18.L/19);
       f<<root<<','<<L<<','<<depth[b]<<','<<hist[b].freq.size()<<','<<hist[b].entropy(N)<<','<<19*log2l(re)<<','<<gates<<','<<mx<<'\n';
     }
     unsigned total=0;long double branches=0;
     for(unsigned i=0;i<flow.size();i++){
       unsigned old=total;total+=flow[i];
       if(!total)continue;
       if(old)branches+=old*log2l((long double)total/old);
       for(auto &e:sides[i])branches+=e.second*log2l((long double)total/e.second);
     }
     assert(total==N);
     branches/=N;
     assert(abs(branches-hist[1].entropy(N))<1e-9);
     h<<root<<','<<L<<','<<site.size()<<','<<hist[0].entropy(N)<<','<<hist[1].entropy(N)<<','<<branches<<','<<gates<<'\n';
     if(root==1){
       unsigned k=L*52/100, s=int(sqrt(L));
       auto base=cell_entropy(ids,hist[2],L,1u<<k);
       for(unsigned e:{0u,1u,s}){
         unsigned mod=1u<<(k+e);
         for(unsigned j=0;j<e;j++)mod*=3;
         timeout_entropy(tmo,ids,hist[2],L,k,e,mod,times);
         auto ex=cell_entropy(ids,hist[2],L,mod);
         assert(base.h+1e-8>=ex.h&&ex.h+1e-8>=ex.hg);
         g<<root<<','<<L<<",2,"<<k<<','<<e<<','<<e<<','<<double(N)/mod<<','<<base.h<<','<<ex.h<<','<<base.h-ex.h<<','<<ex.hg<<','<<double(success)/N<<','<<cell_entropy(ids,hist[2],L,mod,times.data()).hg<<'\n';
       }
     }
     cout<<"root "<<root<<" L "<<L<<" max shortcut clock "<<mx<<endl;
   }
 }
}
