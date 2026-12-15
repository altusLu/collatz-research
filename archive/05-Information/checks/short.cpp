// Negative sign. Count both short-window events by their exact target sets.
#include <cassert>
#include <cstdint>
#include <vector>
#include <iostream>
#include <fstream>
#include <iomanip>
#include <cmath>
using namespace std;
using u64=uint64_t;
static double weight(double a,double b){
 if(!a||!b)return 0;
 return a*log2((a+b)/a)+b*log2((a+b)/b);
}
struct Counts {unsigned old=0,extra=0,rest=0;};
int main(){
 const unsigned Lmax=25,N=1u<<Lmax;
 vector<uint8_t> type(N+1);
 auto label=[](u64 n)->int {return n==85?2:(n==5||n==17||n==3);};
 for(unsigned n=2;n<=N;++n){
   u64 x=n; int steps=0;
   while(x>=n&&!label(x)){
     ++steps;assert(steps<2000&&x<(u64(-1)-1)/3);
     x=(x%2?(3*x-1):x)/2;
   }
   type[n]=label(x)?label(x):type[x];
 }
 ofstream f("short.csv");
 f<<setprecision(14);
 f<<"L,k,s,modulus,n14,n15,n85,H_G14_given_G15_and_mod,H_G15_given_G14_and_mod\n";
 for(int L=10;L<=25;++L){
   unsigned k=52*L/100,s=(unsigned)sqrt(L),M=1u<<k,top=1u<<L;
   for(unsigned j=0;j<s;j++)M*=3;
   vector<Counts> c(M);
   for(unsigned n=1;n<=top;++n){
     auto&v=c[(n-1)%M];
     if(type[n]==1)v.old++;else if(type[n]==2)v.extra++;else v.rest++;
   }
   unsigned a=0,b=0;long double h=0,g=0;
   for(auto&v:c){a+=v.old;b+=v.extra;h+=weight(v.old,v.extra);g+=weight(v.extra,v.rest);}
   f<<L<<','<<k<<','<<s<<','<<M<<','<<a<<','<<a+b<<','<<b<<','<<h/top<<','<<g/top<<'\n';
 }
}
