/* Exact TOP pairs with separated clocks. C++17, < 600 MiB for L=28.
   The clock cache contains first hitting times for the shortcut map. */
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Count = std::uint64_t;
using Index = std::uint32_t;
struct Cell {
    Index fast[2]{};
    Index late[2]{};
};

static Count advance_clock(Count x) {
    if (!(x & 1)) return x / 2;
    if (x > (std::numeric_limits<Count>::max()-1)/3)
        throw std::overflow_error("trajectory");
    return (3*x+1)/2;
}

// T^12(2^12 q+r)=3^(number of odd steps of r) q+T^12(r).
// T^s(x) is computed only along already checked trajectories.
struct Jump {
    Count m[13][4096]{}, c[13][4096]{};
    Jump() {
        for (int r=0; r<4096; ++r) {
            Count z=r, scale=1;
            for (int j=0; j<=12; ++j) {
                m[j][r]=scale;
                c[j][r]=z;
                if (z&1) scale*=3;
                z=advance_clock(z);
            }
        }
    }
    Count operator()(Count z, int n) const {
        while (n>0) {
            int s=n>=12 ? 12 : n;
            int r=int(z&((1u<<s)-1));
            z=(z>>s)*m[s][r]+c[s][r];
            n-=s;
        }
        return z;
    }
};
static const Jump jump;

int main(int argc, char** argv) {
    const int cap = argc > 1 ? std::stoi(argv[1]) : 28;
    if (cap < 10 || cap > 28) return 2;
    std::vector<std::uint16_t> K((1u << cap)+1);
    std::cout << "L,k,fast_cut,late_cut,half_per_class,fast_lower,fast_upper,"
                 "late_lower,late_upper,band_lower_upper,band_upper_lower,"
                 "raw_lower_upper,raw_upper_lower,miss8,band_miss8,raw12,miss12,"
                 "fast5_upper,band5,miss5_8\n";
    for (int L=1; L<=cap; ++L) {
        const Index N = 1u << L;
        for (Index x=N/2+1; x<=N; ++x) {
            Count z = x;
            int h = 0;
            while (z>=x) {
                z = advance_clock(z);
                if (++h >= 10000) throw std::runtime_error("unresolved");
            }
            h += K[z];
            if (h > 65535) throw std::overflow_error("clock");
            K[x] = static_cast<std::uint16_t>(h);
        }
        if (L < 10) continue;
        int root=0;
        while ((root+1)*(root+1)<=L) ++root;
        const int k=13*L/25+root, a=77*L/10, b=8*L;
        const Index B=1u<<k, R=N/(2*B);
        std::vector<Cell> cells(B);
        for (Index x=1; x<=N; ++x) {
            auto& c = cells[(x-1)&(B-1)];
            const int h = x>N/2;
            c.fast[h] += K[x]<=a;
            c.late[h] += K[x]>b;
        }
        Count fast[2]{},late[2]{},band[2]{},raw[2]{};
        for (const auto& c: cells) for (int h=0; h<2; ++h) {
            fast[h] += c.fast[h];
            late[h] += c.late[h];
            band[h] += Count(c.fast[h])*c.late[1-h];
            raw[h] += Count(R-c.late[h])*c.late[1-h];
        }
        // U is upper, V is lower. If K(U)<=t<K(V), a meeting is
        // equivalent to seeing T^t(V) on U at time K(U)-(K(V)-t) >= k.
        Count miss8=0, band_miss8=0, raw12=0, miss12=0, fast5=0, band5=0, miss5=0;
        for (Index u=N/2+1; u<=N; ++u) fast5+=K[u]<=5*L;
        for (Index v=1; v<=N/2; ++v) {
            if (K[v]<=b) continue;
            const Index start=N/2+1+((v-1)&(B-1));
            for (int t: {b,12*L}) {
                const int d=K[v]-t;
                if (d<=0) continue;
                const Count target=jump(v,t);
                for (Index u=start; u<=N; u+=B) {
                    if (K[u]>t) continue;
                    if (t!=b) ++raw12;
                    else band5+=K[u]<=5*L;
                    const int pos=K[u]-d;
                    if (pos>=k && jump(u,pos)==target) continue;
                    if (t==b) {
                        ++miss8;
                        band_miss8+=K[u]<=a;
                        miss5+=K[u]<=5*L;
                    } else ++miss12;
                }
            }
        }
        std::cout << L << ',' << k << ',' << a << ',' << b << ',' << R;
        for (const auto* v: {fast,late,band,raw}) std::cout << ',' << v[0] << ',' << v[1];
        std::cout << ',' << miss8 << ',' << band_miss8 << ',' << raw12 << ',' << miss12
                  << ',' << fast5 << ',' << band5 << ',' << miss5 << '\n';
    }
}
