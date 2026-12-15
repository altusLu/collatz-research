// C++17. A finite verification of the complementary-offset potential.
// Leaves mathematical asymptotics and all external inputs to the proof.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
using U = uint64_t;
const double rho = (1+sqrt(3.0))/(2*sqrt(2.0));
const double tau = sqrt(.75);
const double K = 1/sqrt(2.0);
const double G = 1+K*(1+.25/(1-tau))/(1-rho);
struct State{
 int s=0; double c=0, d=0;
 double sum() const {return sqrt(c)+sqrt(d);}
 double prod() const {return sqrt(c*d);}
 double phi() const {return sum()+prod();}
};
State state(unsigned a, int j){
 U x=a;
 State t;
 for(int i=0;i<j;i++){
  if(x&1){x=(3*x+1)/2;t.s++;t.c=(3*t.c+1)/2;t.d/=2;}
  else{x/=2;t.c/=2;t.d=(3*t.d+1)/2;}
 }
 return t;
}
U pow3(int t){ U b=1;while(t-->0)b*=3;return b;}
int ceilLog2(U v){int n=0;v--;while(v){v/=2;n++;}return n;}
int main(int argc,char**argv){
 const int top=argc>1 ? stoi(argv[1]):27;
 if(top<10||top>28)return 1;
 const U N=U(1)<<top;
 vector<uint16_t> D(N+1);
 for(U n=3;n<=N;n++){
  U x=n; unsigned d=0;
  while(x>=n){
   if(x&1){assert(x<=(numeric_limits<U>::max()-1)/3);x=(3*x+1)/2;}
   else{x/=2;++d;}
  }
  assert(d+D[x]<65536); D[n]=d+D[x];
 }
 ofstream outliers("outliers.csv");
 outliers<<"L,n,D\n";
 ofstream summary("summary.csv"),energy("energy.csv"),transport("transport.csv");
 for(auto p:{&summary,&energy,&transport}) *p<<setprecision(16);
 summary<<"rate,L,J,cutoff,count,delta,V,B,Q,mean_phi,phi_max,psi_start,node_tests,uncompensated_increases\n";
 energy<<"rate,L,j,mean_phi,mean_weight,mean_conditional_variance,mean_psi,max_weight_violation,max_joint_violation\n";
 transport<<"rate,L,t_minus_s,eligible_labels,eligible_positives,D_identity_errors,implication_errors\n";
 U nodes=0,bad=0;
 for(int L=10;L<=top;L++){
  const int J=L/2, q=1<<J,R=L-J;
  const U nmax=1u<<L;
  for(int twice:{5,6,8,16}){
   int cutoff=twice*L/2;
   vector<unsigned> counts(q);
   U total=0;
   for(unsigned n=1;n<=nmax;n++) if(D[n]>cutoff){counts[(n-1)%q]++;total++;if(twice==16)outliers<<L<<","<<n<<","<<D[n]<<"\n";}
   double delta=ldexp((double)total,-L);
   vector<double> nextphi,nextpsi,nextv,nextweight;
   double ac=1,bc=1,cc=1;
   double B=0,Q=0,M=0,F=0,rootpsi=0;
   U checked=0,raw_growth=0;
   for(int j=J;j>=0;j--){
    int m=1<<j;
    vector<double> phi(m),psi(m),v(m),weight(m);
    double totalphi=0,totalweight=0,totalV=0,totalPsi=0,d1=0,d2=0;
    for(int a=0;a<m;a++){
     State st=state(a+1,j);
     phi[a]=st.phi();
     double p=ldexp((double)counts[a],j-L);
     v[a]=p*(1-p);
     double w=ac*st.sum()+bc*st.prod()+cc; weight[a]=w;
     psi[a]=sqrt(w*v[a]);
     totalphi+=phi[a];totalweight+=w;totalV+=v[a];totalPsi+=psi[a];
     if(j==J) F=max(F,phi[a]);
     else {
      double drift=(nextweight[a]+nextweight[a+m])*.5-w;
      double post=(nextpsi[a]+nextpsi[a+m])*.5;
      double exact=sqrt(w*(nextv[a]+nextv[a+m])*.5);
      d1=max(d1,drift);d2=max(d2,post-exact);
      assert(drift<1e-10 && post-exact<1e-10 && exact-psi[a]<1e-10);
      double raw=(sqrt((1+nextphi[a])*nextv[a])+sqrt((1+nextphi[a+m])*nextv[a+m]))/2;
      if(raw>sqrt((1+phi[a])*v[a])+1e-12)raw_growth++;
      checked++;
     }
    }
    energy<<twice/2.<<","<<L<<","<<j<<","<<totalphi/m<<","<<totalweight/m<<","<<totalV/m<<","<<totalPsi/m<<","<<d1<<","<<d2<<"\n";
    if(j==J){ B=totalV/m;Q=totalPsi/m;M=totalphi/m;}
    if(j==0)rootpsi=psi[0];
    if(j>0)for(int a=0;a<m/2;a++)counts[a]+=counts[a+m/2];
    nextphi=move(phi);nextpsi=move(psi);nextv=move(v);nextweight=move(weight);
    cc+=K*ac; ac=rho*ac+bc/4; bc*=tau;
   }
   assert(Q+1e-11>=2*B && Q<=sqrt(G*B)+1e-11);
   assert(Q<=rootpsi+1e-11);
   nodes+=checked;bad+=raw_growth;
   summary<<twice/2.<<","<<L<<","<<J<<","<<cutoff<<","<<total<<","<<delta<<","<<delta*(1-delta)<<","<<B<<","<<Q<<","<<M<<","<<F<<","<<rootpsi<<","<<checked<<","<<raw_growth<<"\n";
   // Spot-check the exact implication before the asymptotic bounds,
   // including r=0 and r=1, on a smaller complete grid.
   if(L>22 || (twice!=5 && twice!=16))continue;
   for(int r=0;r<2;r++){
    U lab=0,pos=0,mismatch=0,lost=0;
    for(int a=1;a<=q;a++){
     State st=state(a,J); int s=st.s,t=s+r;
     U g=pow3(t);int m=R+ceilLog2(g);
     if(g>U(q)||m>=L||cutoff-J+t<twice*m/2)continue;
     U lim=U(1)<<R;
     for(U u=2;u<lim;u++){
      U n=q*u+a,y=(g*n+q-1)/q; assert(y>0 && y<=(U(1)<<m));
      bool e=D[y]!=D[n]-J+t, p=D[n]>cutoff, l=p && (D[y]<=twice*m/2);
      assert(!l||e);
      mismatch+=e;pos+=p;lost+=l;lab++;
     }
     // Prefix distribution for Y includes the two endpoints.
     unsigned small=1u<<(m/2);vector<unsigned> cnt(small);
     for(U u=0;u<lim;u++)cnt[(g*u+(g*a+q-1)/q)%small]++;
     for(auto c:cnt)assert(c==lim/small);
    }
    transport<<twice/2.<<","<<L<<","<<r<<","<<lab<<","<<pos<<","<<mismatch<<","<<lost<<"\n";
   }
  }
 }
 cout<<setprecision(15)<<"rho="<<rho<<" tau="<<tau<<" Gamma="<<G<<"\n";
 cout<<"nonleaf tests="<<nodes<<", positive raw mean increments="<<bad<<"\n";
}
