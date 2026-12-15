// Verify a uniform arrival deadline with a time-dependent descent test.
// Compile from this directory as a separate C++17 translation unit.
#define main descent_program_for_types
#include "descent.cpp"
#undef main

// need[j] and roots[r] are checked by integer exponentiation in clock48.py.
static constexpr unsigned need[] = {0,1,2,2,3,4,4,5,6,6,7,7,8,9,9,10,11,11,12,12,13,14,14,15,16,16,17,17,18,19,19,20,21,21,22,22,23,24,24,25,26,26,27,27,28,29,29,30,31};
static constexpr unsigned roots[] = {32768,32065,31378,30706,30048,29404,28774,28157,27554,26964,26386,25820,25267,24726,24196,23677,23170,22673,22188,21712,21247,20792,20346,19910,19483,19066,18657,18258,17866,17484,17109,16742};
static constexpr U small_limit = U(1)<<24;
static constexpr unsigned bits=28, jump_bits=12, maximum_time=1152;
static constexpr U stride=U(1)<<bits;

struct Record { std::uint32_t c,rotation; U y; };
struct Ending { std::uint32_t z,mul,add; };
struct Report {
    U base=0,skip=0,visited=0,wide=0,max_steps=0,witness=0;
    U bins[97]={};
    void note(U x,unsigned count){
        visited++;
        bins[count]++;
        if(count>max_steps || (count==max_steps && (!witness || x<witness))) {
            max_steps=count; witness=x;
        }
    }
    void take(const Report& b){
        base+=b.base;skip+=b.skip;visited+=b.visited;wide+=b.wide;
        for(unsigned i=0;i<97;i++) bins[i]+=b.bins[i];
        if(b.witness && (!witness || b.max_steps>max_steps ||
           (b.max_steps==max_steps && b.witness<witness))) {
            max_steps=b.max_steps; witness=b.witness;
        }
    }
};

void clock_base(std::ostream& file){
    std::vector<std::uint16_t> times(small_limit+1);
    unsigned maxh=0;
    U who=1,sum=0;
    for(U x=2;x<=small_limit;x++){
        U y=x;
        unsigned t=0;
        while(y>=x) {
            check(y<(U(1)<<62) && t<512);
            y=(y&1)?(3*y+1)/2:y/2;
            t++;
        }
        t+=times[y];
        check(t<=512);
        times[x]=std::uint16_t(t);
        sum+=t;
        if(t>maxh) {maxh=t;who=x;}
        // A coarser sufficient bound for D(x) using dyadic left endpoints.
        if(x<=4096) check(t<256);
    }
    file<<"base,24,"<<maxh<<','<<who<<','<<sum<<",0,0,0,0,0\n";
}

inline void trace(U x,W y,const Jump* tab,const U* cap,unsigned last,Report& rec){
    unsigned i=0;
    for(;;){
        if(y<=((x*cap[i])>>15)) break;
        if(i==last) {std::cerr<<"unresolved "<<x<<"\n";std::abort();}
        const auto h=tab[U(y)&4095];
        if(y<(W(1)<<53)) y=(U(y)>>12)*h.mul+h.add;
        else {
            rec.wide++;
            W q=y>>12;
            if(q>(maximum>>32)){std::cerr<<"overflow guard "<<x<<"\n";std::abort();}
            y=q*h.mul+h.add;
        }
        i++;
    }
    rec.note(x,i);
}

int main(int argc,char** argv){
    check(argc==4);
    const unsigned p=std::stoul(argv[1]), threads=std::stoul(argv[2]);
    check(p>=32 && p<=48 && p%4==0 && threads>0 && threads<=16);
    std::ofstream out(argv[3],std::ios::binary);
    check(bool(out));
    out<<"type,index,a,b,c,d,e,f,g,h\n";
    clock_base(out);
    const unsigned t=p-bits, last=(maximum_time-p)/jump_bits;
    const U size=U(1)<<t;
    U cap[97]={};
    for(unsigned i=0;i<=last;i++){
        unsigned time=p+i*jump_bits;
        cap[i]=roots[(time%128)/4]>>(time/128);
        check(time%4==0 && cap[i]>0 && cap[i]<=32768);
    }
    auto tab=table(jump_bits);
    U powers[bits+1]={1};
    for(unsigned i=1;i<=bits;i++) powers[i]=3*powers[i-1];
    std::vector<State> active={{1,1,1}};
    for(unsigned j=1;j<=bits;j++){
        std::vector<State> next;
        next.reserve(2*active.size());
        for(auto s:active) for(unsigned h=0;h<2;h++) {
            U x=s.x+(U(h)<<(j-1)),y=s.y+h*s.a,m=s.a;
            if(y&1) {y=(3*y+1)/2;m*=3;} else y/=2;
            if(m>=powers[need[j]]) next.push_back({x,y,m});
        }
        active.swap(next);
    }
    std::vector<std::vector<Record>> groups(bits+1);
    for(auto s:active) {
        unsigned a=0;
        while(a<bits && powers[a]<s.a) a++;
        check(powers[a]==s.a && s.y<=s.a && s.x<=stride);
        U inv=1;
        for(int j=0;j<6;j++) inv*=2-s.a*inv;
        U rot=(inv*s.y)&(size-1);
        check((s.a*rot-s.y)%size==0);
        groups[a].push_back({std::uint32_t(s.x),std::uint32_t(rot),s.y});
    }
    std::vector<State>().swap(active);
    for(unsigned a=0;a<=bits;a++){
        const auto& selected=groups[a];
        if(selected.empty()) continue;
        U mul=powers[a];
        std::vector<Ending> gate[9];
        for(U z=0;z<size;z++){
            U y=(mul*z)&(size-1),m=1;
            unsigned odd=a;
            bool keep=true;
            for(unsigned j=1;j<=t;j++){
                if(y&1){y=(3*y+1)/2;m*=3;odd++;} else y/=2;
                if(odd<need[bits+j]){keep=false;break;}
            }
            if(keep){
                check(m<(U(1)<<32) && y<(U(1)<<32));
                gate[z%9].push_back({std::uint32_t(z),std::uint32_t(m),std::uint32_t(y)});
            }
        }
        U count=0;
        for(auto& row:gate) count+=row.size();
        std::atomic<std::size_t> cursor(0);
        std::vector<Report> records(threads);
        auto work=[&](unsigned idx){
            Report total;
            auto cmp=[](const Ending& e,U v){return e.z<v;};
            for(;;){
                const auto id=cursor.fetch_add(1);
                if(id>=selected.size()) break;
                const auto s=selected[id];
                for(U w=0;w<2;w++){
                    const U first=w?0:s.rotation, stop=w?s.rotation:size;
                    if(first==stop) continue;
                    for(auto& row:gate){
                        auto head=w?row.begin():std::lower_bound(row.begin(),row.end(),first,cmp);
                        auto tail=w?std::lower_bound(row.begin(),row.end(),stop,cmp):row.end();
                        if(head==tail) continue;
                        // The base range is checked separately for q=0.
                        if(!w && head->z==s.rotation && s.c<=small_limit) {
                            total.base++; head++;
                            if(head==tail) continue;
                        }
                        const U init=s.c+stride*(U(head->z)+w*size-s.rotation);
                        if(init%3==2 || init%9==4) {total.skip+=tail-head;continue;}
                        for(auto it=head;it!=tail;it++){
                            U q=U(it->z)+w*size-s.rotation;
                            U x=s.c+(q<<bits);
                            W y=((W(mul)*q+s.y)>>t)*it->mul+it->add;
                            trace(x,y,tab.data(),cap,last,total);
                        }
                    }
                }
            }
            records[idx]=total;
        };
        std::vector<std::thread> jobs;
        for(unsigned j=0;j<threads;j++) jobs.emplace_back(work,j);
        for(auto& j:jobs) j.join();
        Report all;
        for(const auto& r:records) all.take(r);
        check(all.base+all.skip+all.visited==count*selected.size());
        out<<"group,"<<a<<','<<selected.size()<<','<<count<<','<<all.base<<','<<all.skip
           <<','<<all.visited<<','<<all.wide<<','<<all.max_steps<<','<<all.witness<<"\n";
        for(unsigned j=0;j<=all.max_steps;j++) out<<"bin,"<<a<<','<<j<<','<<all.bins[j]<<",0,0,0,0,0,0\n";
        out.flush();
        std::cerr<<"p "<<p<<" odd "<<a<<" visited "<<all.visited<<" max_t "<<p+jump_bits*all.max_steps<<"\n";
    }
    out.close();check(!out.fail());
    return 0;
}
