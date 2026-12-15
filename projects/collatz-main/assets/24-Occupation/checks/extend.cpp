// Dyadic lifting with a second table of admissible suffixes.
// Covers (2^40, 2^p] for 41 <= p <= 48. See cycles.md for the integer inequalities.
// clang++ -O3 -std=c++17 extend.cpp -o extend
// extend p prefix jump workers output.csv
#define main range40_program
#include "descent.cpp"
#undef main

struct Gate {std::uint32_t z,mul,add;};
struct Prefix {std::uint32_t c,p;U y;};
using PrefixList=std::vector<Prefix>;
struct Counters {U skipped=0,standard=0,large=0,maximum=0,who=0,wide=0;};

// Test a fixed number of post-sieve jumps on the actual integer.
// On the fast branch the input to the jump is less than 2^53.
// No successful return is based on a reduced residue alone.
void check_one(U x,W y,const std::vector<Jump>& table,unsigned k,Counters& s) {
    U iter=0;
    const U mask=table.size()-1;
    for(;;) {
        if(y<x) break;
        if(++iter>1024) {std::cerr<<"unresolved "<<x<<"\n";std::abort();}
        auto j=table[U(y)&mask];
        if(y<(W(1)<<53)) y=(U(y)>>k)*j.mul+j.add;
        else {
            s.wide++;
            W q=y>>k;
            if(q>(maximum>>32)) {std::cerr<<"overflow guard "<<x<<"\n";std::abort();}
            y=q*j.mul+j.add;
        }
    }
    if(iter>s.maximum || (iter==s.maximum && (!s.who || x<s.who))) {
        s.maximum=iter; s.who=x;
    }
}
void combine(Counters& a,const Counters& b) {
    a.skipped+=b.skipped; a.standard+=b.standard; a.large+=b.large;a.wide+=b.wide;
    if(b.who && (b.maximum>a.maximum ||
            (b.maximum==a.maximum && (!a.who || b.who<a.who)))) {
        a.maximum=b.maximum;a.who=b.who;
    }
}

int main(int argc,char** argv) {
    check(argc==6);
    unsigned p=std::stoul(argv[1]), b=std::stoul(argv[2]), k=std::stoul(argv[3]);
    unsigned threads=std::stoul(argv[4]);
    check(p>=41 && p<=48 && b<=28 && b+22>=p && b<p && k>0 && k<=16 &&
          threads>0 && threads<=16);
    const unsigned t=p-b;
    U L=U(1)<<t, low=U(1)<<(40-b);
    U d=U(1)<<b;
    std::vector<W> powers(p+1,1);
    for(unsigned a=1;a<=p;a++) powers[a]=powers[a-1]*3;
    // If the 3^a/2^j slope drops below one then every x>2^40 descends.
    // The product is tested without logarithms. (3/2)^30-1 < 200000.
    for(unsigned j=1;j<=p;j++) for(unsigned a=0;a<=j;a++)
        if(powers[a]<(W(1)<<j)) {
            check(a<=30);
            check(((W(1)<<j)-powers[a])*(W(1)<<40)>(W(200000)<<j));
        }
    check(powers[30]<(W(200001)<<30));
    std::ofstream out(argv[5],std::ios::binary); check(bool(out));
    out<<"odd,prefixes,suffixes,smaller,short,wide_input,wide_steps,max_jumps,witness\n";
    // Generate all slope-surviving length b representatives, including 2^b
    // if it survives. The residue is represented by c in [1,2^b].
    std::vector<State> current={{1,1,1}};
    for(unsigned j=1;j<=b;j++) {
        std::vector<State> next;
        next.reserve(current.size()*2);
        for(auto s:current) for(unsigned h=0;h<2;h++) {
            U x=s.x+(U(h)<<(j-1)),y=s.y+h*s.a,m=s.a;
            if(y&1) {y=(3*y+1)/2;m*=3;} else y/=2;
            if(m>(U(1)<<j)) next.push_back({x,y,m});
        }
        current.swap(next);
    }
    std::vector<PrefixList> groups(b+1);
    for(auto s:current) {
        unsigned a=0;
        while(a<b && powers[a]<s.a) a++;
        check(powers[a]==s.a && s.x<=d && s.y<=s.a);
        // Modular inverse of 3^a modulo 2^t, via doubling the valid low bits.
        U inv=1;
        for(int j=0;j<6;j++) inv*=2-s.a*inv;
        U rot=(inv*s.y)&(L-1);
        check((s.a*rot-s.y)%L==0);
        groups[a].push_back({std::uint32_t(s.x),std::uint32_t(rot),s.y});
    }
    std::vector<State>().swap(current);
    const auto tab=table(k);
    for(unsigned a=0;a<=b;a++) {
        const auto& prefixes=groups[a];
        if(prefixes.empty()) continue;
        const U mul=U(powers[a]);
        std::vector<Gate> gate[3];
        for(U z=0;z<L;z++) {
            U y=(mul*z)&(L-1), m=1;
            bool ok=true;
            for(unsigned r=1;r<=t;r++) {
                if(y&1) {y=(3*y+1)/2;m*=3;} else y/=2;
                if(W(m)*mul<(W(1)<<(b+r))) {ok=false;break;}
            }
            if(ok) {
                check(m<(U(1)<<32) && y<(U(1)<<32));
                gate[z%3].push_back({std::uint32_t(z),std::uint32_t(m),std::uint32_t(y)});
            }
        }
        U size=gate[0].size()+gate[1].size()+gate[2].size();
        std::atomic<std::size_t> cursor(0);
        std::vector<Counters> stats(threads);
        auto worker=[&](unsigned index){
            Counters total;
            for(;;) {
                auto j=cursor.fetch_add(1);
                if(j>=prefixes.size()) break;
                auto h=prefixes[j];
                // z = (rot+q) mod L. Take the two sorted subranges for low <= q < L.
                for(int w=0;w<=1;w++) {
                    U first=w ? (h.p+low>L ? h.p+low-L:0) : h.p+low;
                    U last=w ? h.p:L;
                    if(first>=last) continue;
                    for(U r=0;r<3;r++) {
                        auto& g=gate[r];
                        auto cmp=[](const Gate& x,U val){return x.z<val;};
                        auto head=std::lower_bound(g.begin(),g.end(),first,cmp);
                        auto tail=std::lower_bound(head,g.end(),last,cmp);
                        if(head==tail) continue;
                        U init=h.c+d*(U(head->z)+w*L-h.p);
                        if(init%3==2) {total.skipped+=tail-head; continue;}
                        if(a<28) total.standard+=tail-head; else total.large+=tail-head;
                        for(auto it=head;it!=tail;it++) {
                            U q=U(it->z)+w*L-h.p;
                            U x=h.c+(q<<b);
                            // Working modulo L is sufficient above. Here reconstruct exactly.
                            W y=((W(mul)*q+h.y)>>t)*it->mul+it->add;
                            check_one(x,y,tab,k,total);
                        }
                    }
                }
            }
            stats[index]=total;
        };
        std::vector<std::thread> jobs;
        for(unsigned j=0;j<threads;j++) jobs.emplace_back(worker,j);
        for(auto& j:jobs) j.join();
        Counters all;
        for(auto& s:stats) combine(all,s);
        U kept=all.standard+all.large+all.skipped;
        check(kept<=prefixes.size()*size &&
              kept+prefixes.size()*low>=prefixes.size()*size);
        out<<a<<','<<prefixes.size()<<','<<size<<','<<all.skipped<<','<<all.standard
           <<','<<all.large<<','<<all.wide<<','<<all.maximum<<','<<all.who<<'\n';
        out.flush();
        std::cerr<<"prefix odd "<<a<<" visited "<<kept<<" candidates\n";
    }
    out.close();check(!out.fail());
    return 0;
}
