// Upper probabilities on a dyadic grid. No floating point used.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
const int K=715, R=512, layers=512;
const U W=U(1)<<62;
static void add(U& a,U b){
    assert(a<=W && b<=W-a); a+=b;
}
// q=a*R+(m-R) represents m*2^a/R, R<=m<2R.
// Units r=1,2 after a positive charge. r = sigma*x mod 3.
int main(){
    ofstream out("grid.csv");
    out<<"k,survival_ceiling_units\n";
    const int th[3]={0,R,R+3*R/4}; // values 2 and 7/2
    const int size=3*R*(K+8);
    vector<U> p(size),z(size);
    for(int i=0;i<layers;i++){
        // virtual first odd image (23-9*i/layers)/4
        int num=23*layers-9*i, den=4*layers;
        int a=(num>=4*den?2:1);
        int m=(num*R+(den<<a)-1)/(den<<a);
        int q=a*R+m-R;
        assert(q>th[2] && q<3*R);
        add(p[3*q+2],W/(2*layers)); // odd first bit, uniform layers
    }
    U prev=W;
    for(int k=1;k<=K;k++){
        U total=0;
        int top=(k+4)*R;
        for(int q=R+1;q<top;q++){
            if(!p[3*q+1] && !p[3*q+2])continue;
            int a=q/R,m=R+q%R;
            // ceil((3*m+R/2^a)/2), then renormalize if needed.
            int extra=(a>=9?1:(R>>a));
            int v=(3*m+extra+1)/2;
            int qo=(v>=2*R)?(a+1)*R+(v+1)/2-R:a*R+v-R;
            assert(qo<top+R);
            for(int r=1;r<=2;r++){
                U w=p[3*q+r]; if(!w)continue;
                assert(q>th[r]);
                add(total,w);
                U half=(w+1)/2;
                if(q-R>th[3-r])add(z[3*(q-R)+3-r],half);
                if(qo>th[2])add(z[3*qo+2],half);
            }
        }
        if(k==1)assert(total==W/2);
        assert(total<=W);
        if(k<=25)assert(total<=prev);
        prev=total;
        out<<k<<","<<total<<"\n";
        p.swap(z);
        fill(z.begin(),z.begin()+3*top,0);
    }
    assert(out);
    cout<<"R="<<R<<", layers="<<layers<<", mass units="<<W<<", depth="<<K<<"\n";
}
