// Exact finite census. Only stores the first-passage clock, not a trajectory per n.
// Build with C++17. Writes cell histograms to stdout, without touching Work data.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using U = std::uint64_t;

static U step(U x) {
    if (!(x & 1)) return x / 2;
    if (x > (std::numeric_limits<U>::max() - 1) / 3)
        throw std::overflow_error("odd step");
    return (3 * x + 1) / 2;
}

struct Jump {
    U scale = 1, shift = 0;
};
static std::array<Jump, 256> table;
static void init() {
    for (unsigned i = 0; i < table.size(); ++i) {
        U x = i;
        for (int j = 0; j < 8; ++j) {
            if (x % 2) table[i].scale *= 3;
            x = step(x);
        }
        table[i].shift = x;
    }
}
static U advance_by(U x, int n) {
    for (; n >= 8; n -= 8) {
        const auto& v = table[x & 255];
        // scale <= 6561 and shift <= 6561. Safety margin covers the addition.
        if ((x >> 8) > std::numeric_limits<U>::max() / 6562)
            throw std::overflow_error("shortcut block");
        x = v.scale * (x >> 8) + v.shift;
    }
    while (n-- > 0) x = step(x);
    return x;
}

struct Count {
    U cells = 0, mid = 0, cross_met = 0, slow_disjoint = 0;
};
struct Slow { int pos, k; U endpoint; };

// Each bucket has size floor(N/M) or ceil(N/M). Within a bucket, pairs are unordered.
// x is the point with the smaller clock. At K(y)-t remaining steps from 1,
// x must already be on y's trajectory if their windows overlap (and conversely).
static void census(const std::vector<std::uint16_t>& K, int L, int s, int max_k) {
    const int n = 1 << L, t = 8 * L;
    int mod = 1 << (52 * L / 100 + s);
    for (int i = 0; i < s; ++i) mod *= 3;
    int groups = std::min(n, mod), base = n / groups;
    std::vector<std::vector<Count>> counts(2, std::vector<Count>(base + 2));
    std::vector<Slow> late;
    late.reserve(base + 1);
    for (int first = 1; first <= groups; ++first) {
        int size = base + (first <= (n % groups)), mid = 0;
        late.clear();
        for (int x = first; x <= n; x += mod) {
            int k = K[x];
            if (k <= t) continue;
            mid += k <= 2*t;
            late.push_back({x, k, size > 1 ? advance_by(x, t) : 0});
        }
        auto& c = counts[size - base][late.size()];
        ++c.cells;
        c.mid += mid;
        if (size == 1) continue;
        for (const auto& y : late) {
            for (int x = first; x <= n; x += mod) {
                int k = K[x];
                if (k > y.k || (k == y.k && x >= y.pos)) continue;
                int j = t - (y.k - k);
                // The source window continues 1 -> 2 -> 1. For x > 1 it has
                // already visited 2 before 1. Only x = 1 adds a new value.
                bool met = (j >= 0 && advance_by(x, j) == y.endpoint)
                           || (x == 1 && y.k == t + 1);
                if (k <= t) c.cross_met += met;
                else c.slow_disjoint += !met;
            }
        }
    }
    for (int i = 0; i < 2; ++i)
        for (int b = 0; b <= base + i; ++b) {
            const auto& c = counts[i][b];
            if (!c.cells) continue;
            std::cout << L << ',' << s << ',' << mod << ',' << max_k << ','
                      << base + i << ',' << b << ',' << c.cells << ',' << c.mid << ','
                      << c.cross_met << ',' << c.slow_disjoint << '\n';
        }
    std::cout.flush();
}

int main(int argc, char** argv) {
    int cap = argc > 1 ? std::stoi(argv[1]) : 28;
    if (cap < 1 || cap > 28) return 2;
    init();
    std::vector<std::uint16_t> K((1 << cap) + 1, 0);
    int max_k = 0;
    std::cout << "L,s,modulus,max_K,size,slow,cells,mid,cross_met,slow_disjoint\n";
    for (int L = 1; L <= cap; ++L) {
        for (int x = (1 << (L-1)) + 1; x <= (1 << L); ++x) {
            U y = x;
            int k = 0;
            while (y >= U(x)) {
                if (++k > 10000) throw std::runtime_error("unresolved descent");
                y = step(y);
            }
            k += K[y];
            if (k > 65535) throw std::overflow_error("clock");
            K[x] = std::uint16_t(k);
            max_k = std::max(max_k, k);
        }
        int s = int(std::sqrt(L));
        if (s > 1 && (L <= 20 || L == 24)) census(K, L, 1, max_k);
        census(K, L, s, max_k);
        std::cerr << "L=" << L << " max K=" << max_k << '\n';
    }
}
