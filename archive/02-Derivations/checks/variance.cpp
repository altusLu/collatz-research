#include <iostream>
#include <vector>
#include <cstdint>
#include <iomanip>
#include <fstream>
#include <algorithm>
#include <cmath>
#include <cassert>
using namespace std;
typedef unsigned long long u64;
int main(int argc, char** argv){
 const int Lmax = argc > 1 ? stoi(argv[1]) : 27;
 if (Lmax<6 || Lmax>27) return 1;
 const int N=(1<<Lmax);
 vector<unsigned short> D(N+1);
 u64 maxorbit=0;
 // First strict descent suffices because D has already been computed below n.
 for(int n=3;n<=N;n++){
  u64 x=n; int d=0;
  while(x>=u64(n)){
   if(x%2){assert(x<(~u64(0))/3-1);x=(3*x+1)/2;} else{x/=2;++d;}
   maxorbit=max(maxorbit,x);
  }
  assert(d+D[x]<65000);
  D[n]=d+D[x];
 }
 cerr<<"max orbit = "<<maxorbit<<"\n";
 ofstream hits("slow.csv"); hits<<"L,n,D,cutoff\n";
 ofstream file("variance.csv");file << setprecision(13);
 file<<"L,over_d,total,Dmax,delta,variance,J,V_J,relative,V_within_counts,V_counts,e_last1,e_last2,e_last3,v_quarter,v_three_quarters\n";
 for(int L=6;L<=Lmax;++L) {
   int N=1<<L, d=8*L;
   int J=L/2;
   int M=1<<J, R=1<<(L-J);
   int fail=0;
   int maxD=0;
   // Index by n mod 2^L. Pair opposite halves for each coarser modulus.
   vector<unsigned> f(N);
   for(int n=1;n<=N;++n){f[n%N]=(D[n]>d); fail+=f[n%N];maxD=max(maxD,int(D[n])); if(D[n]>d)hits<<L<<","<<n<<","<<D[n]<<","<<d<<"\n";}
   double p=fail*1.0/N;
   vector<double> v(L+1);
   double cntvar=0;
   for(int j=L;j>=0;--j) {
     int m=1<<j;
     u64 sumsq=0;
     for(int n=0;n<m;++n)sumsq+=(u64)f[n]*f[n];
     v[j]=ldexp((double)sumsq,j-2*L)-p*p;
     if(j==J) {
       vector<int> h(J+1),cnt(J+1);
       for(int a=0;a<M;++a) {
         u64 x=a;
         int s=0;
         for(int i=0;i<J;++i) {if(x&1){s++;x=(3*x+1)/2;}else x/=2;}
         h[s]+=f[a];cnt[s]+=R;
       }
       for(int i=0;i<=J;++i)cntvar+=cnt[i]*1.0/N*pow(h[i]*1.0/cnt[i]-p,2);
     }
     if(j>0)for(int n=0;n<m/2;++n)f[n]+=f[n+m/2];
   }
   assert(abs(v[L]-p*(1-p))<1e-12 && abs(v[0])<1e-12);
   file<<L<<","<<fail<<","<<N<<","<<maxD<<","<<p<<","<<v[L]<<","<<J<<","<<v[J]<<","<<(v[L]>0?v[J]/v[L]:0)<<","<<v[J]-cntvar<<","<<cntvar<<","<<v[L]-v[L-1]<<","<<v[L-1]-v[L-2]<<","<<v[L-2]-v[L-3]<<","<<v[L/4]<<","<<v[3*L/4]<<"\n";
   file.flush();
 }
}
