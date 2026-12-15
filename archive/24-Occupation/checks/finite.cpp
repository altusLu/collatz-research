// Exact integer summaries. No floating point, no random sampling.
// clang++ -std=c++17 -O3 finite.cpp -o finite
// Modes are "source log2(X) N file", "fibre b file", "inverse Ylo Yhi N log2(X) file"
// and "middle log2(X) N depth log2(Z) metadata file".
// In source mode k indexes [2^k,2^(k+1)) with the main cycle omitted.
// In inverse mode the target interval is [Ylo,Yhi).
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using u = std::uint64_t;
using wide = unsigned __int128;
constexpr u unit = u(1) << 58;
constexpr u top = std::numeric_limits<u>::max();
struct Cell {u key, mass;};
using List = std::vector<Cell>;

void insist(bool ok) {
    if (!ok) throw std::runtime_error("Invalid input, invariant or integer range");
}
u cast(wide a) {
    insist(a <= top);
    return u(a);
}
// y<2^32, a/y<2^64. Keep the halves explicit for Windows toolchains
// whose compiler runtime does not supply arbitrary 128-bit division.
u quotient(wide a,u y) {
    u high=cast(a>>32);
    u upper=high/y;
    insist(upper<(u(1)<<32));
    return (upper<<32)+(((high%y)<<32)+std::uint32_t(a))/y;
}
std::string decimal(wide a) {
    std::string s;
    do { s += char('0'+a%10); a/=10; } while(a);
    std::reverse(s.begin(),s.end());
    return s;
}
int readnum(const char* s) {
    std::size_t end = 0;
    int n = std::stoi(s,&end);
    insist(s[end]=='\0' && n >= 0);
    return n;
}

// Sorted even and odd subsequences have sorted images. Ignore 1,2 at every level.
// A final weight is a sum of floor(unit/x) over all retained starting points.
u inject(List& v,int b,int d,int z,std::ostream& meta);
void sources(int b, int n, std::ostream& out, int d=-1,int z=0,std::ostream* meta=nullptr) {
    insist(b>=3 && b<=28 && n<=160);
    const u X=u(1)<<b;
    List a;
    a.reserve(X-2);
    u original=0;
    for (u i=3;i<=X;i++) {
        u w=unit/i;
        a.push_back({i,w});
        original=cast(wide(original)+w);
    }
    out<<"b,n,k,cells,mass,square\n";
    u lost=0;
    for (int j=0;j<=n;j++) {
        if(j==d) original=cast(wide(original)+inject(a,b,d,z,*meta));
        wide check=lost;
        std::size_t l=0;
        int k=1;
        while(l<a.size()) {
            u count=0,sum=0;
            wide square=0;
            while(l<a.size() && (a[l].key>>k)<2) {
                const auto &v=a[l++];
                insist(v.key>=3 && (v.key>>k)==1 && (l==1 || v.key>a[l-2].key));
                count++;
                sum=cast(wide(sum)+v.mass);
                square+=wide(v.mass)*v.mass;
            }
            if(count) out<<b<<','<<j<<','<<k<<','<<count<<','<<sum<<','<<decimal(square)<<'\n';
            check+=sum;
            k++;
            insist(k<64 || l==a.size());
        }
        insist(check==original);
        if (j==n || (a.empty() && j>=d)) break;
        List c;
        c.reserve(a.size());
        std::size_t e=0,o=0,N=a.size();
        while(true) {
            while(e<N && (a[e].key&1)) e++;
            while(o<N && !(a[o].key&1)) o++;
            if (e==N && o==N) break;
            u ve=(e<N ? a[e].key/2 : top);
            u vo=(o<N ? cast((3*wide(a[o].key)+1)/2) : top);
            insist(o==N || vo<top);
            u id=std::min(ve,vo), w=0;
            if(ve==id) w=a[e++].mass;
            if(vo==id) w=cast(wide(w)+a[o++].mass);
            if(id>=3) c.push_back({id,w});
            else lost=cast(wide(lost)+w);
        }
        a.swap(c);
        if(j%10==0) std::cerr<<"source "<<j+1<<" live "<<a.size()<<"\n";
    }
}

// Every length b word is represented by one c in [1,2^b]. Store the multiplicity
// for each (a,T^b c), where a is the odd count. Key range is [1,3^a].
List extend(const List& old, u modulus, bool odd) {
    List v;
    v.reserve(old.size());
    for(int shift=0;shift<=1;shift++) {
        for(auto p:old) if(((p.key+shift)&1)==unsigned(odd)) {
            u t=p.key+shift*modulus;
            v.push_back({odd ? (3*t+1)/2 : t/2,p.mass});
        }
    }
    insist(v.size()==old.size());
    return v;
}
List add_sorted(const List& left,const List& right) {
    List v;
    v.reserve(left.size()+right.size());
    std::size_t i=0,j=0;
    while(i<left.size() || j<right.size()) {
        u a=i<left.size()?left[i].key:top;
        u b=j<right.size()?right[j].key:top;
        u key=std::min(a,b);
        wide w=0;
        if (a==key) w+=left[i++].mass;
        if (b==key) w+=right[j++].mass;
        v.push_back({key,cast(w)});
    }
    return v;
}
// Push a positive-residue list at modulus 3*m down to modulus m.
List collapse(const List& v,u m) {
    std::array<std::size_t,4> index{};
    index[3]=v.size();
    for(int i=1;i<=2;i++)
        index[i]=std::upper_bound(v.begin(),v.end(),i*m,
            [](u a,const Cell& b){return a<b.key;})-v.begin();
    List ans;
    ans.reserve(std::min<std::size_t>(v.size(),m));
    auto pos=index;
    while(true) {
        u key=top;
        for(int j=0;j<3;j++) if(pos[j]<index[j+1])
            key=std::min(key,v[pos[j]].key-j*m);
        if(key==top) break;
        wide w=0;
        for(int j=0;j<3;j++) if(pos[j]<index[j+1] && v[pos[j]].key-j*m==key)
            w+=v[pos[j]++].mass;
        ans.push_back({key,cast(w)});
    }
    return ans;
}
void grow(std::vector<List>& hist,const std::vector<u>& pow3,int b) {
    for(int a=b;a>=0;a--) {
        List even=extend(hist[a],pow3[a],false);
        List odd=a?extend(hist[a-1],pow3[a-1],true):List{};
        hist[a]=add_sorted(even,odd);
    }
}
void fibres(int B,std::ostream& out) {
    insist(B>=0 && B<=28);
    std::vector<u> pow3(B+1,1);
    for(int i=0;i<B;i++) pow3[i+1]=pow3[i]*3;
    std::vector<List> hist(B+1);
    hist[0]={{1,1}};
    out<<"b,a,words,cells,diag,above_scaled\n";
    for(int b=0;b<=B;b++) {
        if(b) grow(hist,pow3,b);
        List taller;
        u count=0;
        for(int a=b;a>=0;a--) {
            const auto& row=hist[a];
            u prev=0,number=0;
            wide diag=0,cross=0;
            std::size_t j=0;
            List joined;
            joined.reserve(row.size());
            for(auto p:row) {
                insist(prev<p.key && p.key<=pow3[a]);
                prev=p.key;
                number+=p.mass;
                diag+=wide(p.mass)*p.mass;
                while(j<taller.size() && taller[j].key<p.key) j++;
                if(j<taller.size() && taller[j].key==p.key)
                    cross+=wide(p.mass)*taller[j].mass;
                if(a) joined.push_back({p.key,cast(wide(p.mass)*pow3[b-a])});
            }
            count+=number;
            out<<b<<','<<a<<','<<number<<','<<row.size()<<','
               <<decimal(diag)<<','<<decimal(cross)<<'\n';
            if(a) taller=collapse(add_sorted(joined,taller),pow3[a-1]);
        }
        insist(count==(u(1)<<b));
        if(b%4==0 || b>=24) std::cerr<<"fibre "<<b<<"\n";
    }
}

// At time d add certified lower masses for the omitted sources x>X at z=3..Z.
// The metadata also records the exact pair counts and an upper bound on the
// squared rounding/shift error at these endpoints, all in integer units.
u inject(List& v,int b,int d,int z,std::ostream& meta) {
    insist(b>=d && d>=4 && z>=4 && z<=27 && b<=28);
    u Z=u(1)<<z, H=u(1)<<(b-d);
    std::vector<u> pow3(d+1,1);
    for(int i=0;i<d;i++) pow3[i+1]=3*pow3[i];
    std::vector<List> hist(d+1);
    hist[0]={{1,1}};
    for(int j=1;j<=d;j++) grow(hist,pow3,j);
    meta<<"a,c,pairs\n";
    for(int a=d;a>=0;a--) {
        List higher=hist[a];
        for(int c=a;c>=0;c--) {
            std::size_t i=0;
            wide count=0;
            for(auto p:higher) {
                while(i<hist[c].size() && hist[c][i].key<p.key) i++;
                if(i<hist[c].size() && hist[c][i].key==p.key)
                    count+=wide(p.mass)*hist[c][i].mass;
            }
            meta<<a<<','<<c<<','<<decimal(count)<<'\n';
            if(c) higher=collapse(higher,pow3[c-1]);
        }
        if(H*pow3[a]>=Z) List().swap(hist[a]);
    }
    // Exact m_{d,a}(y), 0 <= a <= floor(log_3((Z-1)/H)).
    std::vector<std::vector<u>> mult;
    for(int a=0;a<=d && H*pow3[a]<Z;a++) {
        mult.emplace_back(pow3[a],0);
        for(auto p:hist[a]) mult.back()[p.key%pow3[a]]=p.mass;
        List().swap(hist[a]);
    }
    List result;
    result.reserve(Z+v.size());
    std::size_t j=0;
    u total=0;
    wide error=0;
    constexpr int chunk=16384;
    std::vector<u> low(chunk),slack(chunk);
    constexpr u scale=u(1)<<18;
    for(u start=3;start<=Z;start+=chunk) {
        u end=std::min(start+chunk,Z+1);
        std::fill(low.begin(),low.end(),0);
        std::fill(slack.begin(),slack.end(),0);
        for(std::size_t a=0;a<mult.size();a++) {
            u period=pow3[a];
            u first=std::max(start,H*period+1);
            if(first>=end) break;
            u idx=first%period;
            // For a>=1, the relative excess over the homogeneous lower
            // mass is <= 1/(H*2^a-1). For a=0 the excess is zero.
            u den=(H<<a)-1;
            u factor=a ? (scale+den-1)/den : 0;
            for(u y=first;y<end;y++) {
                u w=mult[a][idx]*period;
                low[y-start]+=w;
                // Round UP after scaling, so a 64-bit accumulator suffices.
                slack[y-start]+=cast((wide(w)*factor+scale-1)/scale);
                if(++idx==period) idx=0;
            }
        }
        for(u y=start;y<end;y++) {
            u mass=quotient(wide(low[y-start])<<(58-d),y);
            u err=quotient(wide(slack[y-start])<<(58-d),y)+1;
            wide e=wide(err)*err;
            insist(error+e>=error);
            error+=e;
            total=cast(wide(total)+mass);
            if(j<v.size() && v[j].key==y) mass=cast(wide(mass)+v[j++].mass);
            if(mass) result.push_back({y,mass});
        }
    }
    result.insert(result.end(),v.begin()+j,v.end());
    v.swap(result);
    meta<<"-1,-1,"<<decimal(error)<<"\n";
    std::cerr<<"inserted masses through endpoint "<<Z<<" at depth "<<d<<"\n";
    return total;
}

// All depths for a target in one traversal. Store separately x<=X and x>X
// so that the known part of a squared tail can be subtracted safely.
struct Bin { u sum=0, count=0, tail=0, ntail=0; };
using Table=std::array<Bin,65>;
void visit(u x,int j,int n,u X,Table& table) {
    // x <= (Yhi-1)*2^n < 2^64, and sum <= unit*(1+64 ln 2).
    for(;;) {
        auto& b=table[j];
        u w=unit/x;
        b.sum+=w; b.count++;
        if(x>X) { b.tail+=w; b.ntail++; }
        if(j==n) return;
        if(x%3==2) visit((x/3)*2+1,j+1,n,X,table);
        x*=2; j++;
    }
}
void inverse(int lo,int hi,int n,int b,std::ostream& out) {
    insist(3<=lo && lo<hi && n<=63 && b<=28 && (wide(hi-1)<<n)<=top);
    u X=u(1)<<b;
    out<<"b,n,y,count,mass,tail_count,tail_mass\n";
    for(int y=lo;y<hi;y++) {
        Table table{};
        visit(y,0,n,X,table);
        for(int j=0;j<=n;j++) {
            auto v=table[j];
            out<<b<<','<<j<<','<<y<<','<<v.count<<','<<v.sum<<','<<v.ntail<<','<<v.tail<<'\n';
        }
    }
}
int main(int argc,char** argv) {
    try {
        insist(argc>=4);
        std::string mode(argv[1]);
        std::ofstream out(argv[argc-1],std::ios::binary);
        insist(out.good());
        if(mode=="source" && argc==5) sources(readnum(argv[2]),readnum(argv[3]),out);
        else if(mode=="fibre" && argc==4) fibres(readnum(argv[2]),out);
        else if(mode=="inverse" && argc==7)
            inverse(readnum(argv[2]),readnum(argv[3]),readnum(argv[4]),readnum(argv[5]),out);
        else if(mode=="middle" && argc==8) {
            std::ofstream meta(argv[6],std::ios::binary);
            insist(meta.good() && readnum(argv[4])<=readnum(argv[3]));
            sources(readnum(argv[2]),readnum(argv[3]),out,readnum(argv[4]),
                    readnum(argv[5]),&meta);
            meta.close();insist(meta.good());
        }
        else throw std::runtime_error("bad command");
        out.close(); insist(out.good());
    } catch(const std::exception& e) {
        std::cerr<<e.what()<<'\n';return 1;
    }
}
