#include <iostream>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cassert>
using namespace std;using U=uint64_t;
int D, EMAX;
U p[30], S[30];
int bmax[30];
struct Best{
 int e=0; U c=0;
};
struct Counts{U tot=0,f=0,pr=0,q=0,w=0;};
vector<Counts> cnt(32);
vector<vector<Best>> bst;
vector<vector<U>> mx;
// B is 2^EMAX times the terminal 3-adic residue, a permutation mod 3^j.
// Enumerate potential rivals first, including words that descend.
void go(int d,int e,U c){
 int r=D-d;
 int t=EMAX-e-r+1;
 for(int v=1;v<=t;v++){
   int E=e+v; U C=3*c+(1ULL<<e);
   int j=d+1;
   U B=((__uint128_t)C*(U(1)<<(EMAX-E)))%p[j]; // scaled endpoint
   auto &y=bst[j][B];
   if(!y.e||y.e>E||(y.e==E&&y.c<C))y={E,C};
   if(E<=bmax[j]) mx[j][B*(bmax[j]-j+1)+E-j]=max(mx[j][B*(bmax[j]-j+1)+E-j],C);
   if(d+1<D)go(d+1,E,C);
 }
}
// Test the surviving growth prefixes, also checking the whole sequence of earlier filters.
void filter(int d,int e,U c,bool pf,bool pq){
 for(int v=1;e+v<=bmax[d+1];v++){
   int E=e+v; U C=3*c+(1ULL<<e);int j=d+1; U B=((__uint128_t)C*(U(1)<<(EMAX-E)))%p[j];
   auto y=bst[j][B];bool f=mx[j][B*(bmax[j]-j+1)+E-j]==C;
   bool q=y.c==C&&y.e==E;
   auto &z=cnt[j];z.tot++;z.f+=f;z.q+=q;z.pr+=pf&&f;z.w+=pq&&q;
   if(j<D)filter(j,E,C,pf&&f,pq&&q);
 }
}
int main(int argc,char**argv){
  D=argc==2?stoi(argv[1]):13; if(D<1||D>13) return 1;
  p[0]=1;
  for(int j=1;j<=D;j++){p[j]=3*p[j-1];bmax[j]=63-__builtin_clzll(p[j]);}
  EMAX=bmax[D]; // maximum total
  bst.resize(D+1);mx.resize(D+1);
  for(int j=1;j<=D;j++){bst[j].resize(p[j]);mx[j].resize(p[j]*(bmax[j]-j+1));}
  go(0,0,0);
  filter(0,0,0,true,true);
  cout<<"d Emax growth tied tied_all_prefixes shortest shortest_all_prefixes\n";
  for(int j=1;j<=D;j++){auto z=cnt[j];cout<<j<<" "<<bmax[j]<<" "<<z.tot<<" "<<z.f<<" "<<z.pr<<" "<<z.q<<" "<<z.w<<"\n";}
}
