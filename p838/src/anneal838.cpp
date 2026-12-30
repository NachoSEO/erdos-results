// anneal838.cpp -- simulated annealing for point sets with few convex subsets (Erdos #838).
// Counts ALL convex subsets (empty set, points and pairs included), exactly, with integer
// orientation tests.  Points are int64 coordinates; no three collinear is enforced.
//
// usage: anneal838 n iters seed [init_file|-] [out_file] [R]
//   init_file: n lines "x y" (optional, "-" = random start)
// Prints the best total found and writes the best point set to out_file.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <random>
#include <string>
#include <algorithm>

typedef long long ll;
typedef uint32_t mask_t;
static int n;
static ll X[32], Y[32];

static inline int orient(int a, int b, int c) {
    __int128 v = (__int128)(X[b] - X[a]) * (Y[c] - Y[a]) - (__int128)(Y[b] - Y[a]) * (X[c] - X[a]);
    return (v > 0) - (v < 0);
}

static mask_t ccw[32][32];
static mask_t conv4[32][32][32];
static ll cnt[33];

static bool build() {
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) ccw[a][b] = 0;
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
        int o = orient(a, b, c);
        if (o == 0) return false;
        if (o > 0) { ccw[a][b] |= 1u << c; ccw[b][c] |= 1u << a; ccw[c][a] |= 1u << b; }
        else { ccw[b][a] |= 1u << c; ccw[c][b] |= 1u << a; ccw[a][c] |= 1u << b; }
    }
    mask_t full = (n == 32) ? 0xFFFFFFFFu : ((1u << n) - 1);
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
        mask_t ex = full & ~((1u << a) | (1u << b) | (1u << c));
        mask_t X1 = ccw[b][c], X2 = ~ccw[a][c], X3 = ccw[a][b];
        mask_t X4 = (ccw[a][b] >> c & 1) ? 0u : 0xFFFFFFFFu;
        mask_t s1 = X1 ^ X2, c1 = X1 & X2, s2 = X3 ^ X4, c2 = X3 & X4;
        mask_t e2 = ((c1 ^ c2) & ~s1 & ~s2) | (s1 & s2 & ~c1 & ~c2);
        conv4[a][b][c] = e2 & ex & ~((2u << c) - 1); // only d > c needed for enumeration
    }
    return true;
}

static int T[32];
static void rec(int depth, mask_t cand) {
    cnt[depth]++;
    mask_t c = cand;
    while (c) {
        int x = __builtin_ctz(c); c &= c - 1;
        mask_t nc = cand & ~((2u << x) - 1);
        for (int i = 0; i < depth && nc; i++) for (int j = i + 1; j < depth; j++) nc &= conv4[T[i]][T[j]][x] | ((2u << x) - 1);
        T[depth] = x;
        rec(depth + 1, nc);
    }
}

static ll total() {
    if (!build()) return -1;
    for (int k = 0; k <= n; k++) cnt[k] = 0;
    mask_t full = (1u << n) - 1;
    rec(0, full);
    ll t = 0; for (int k = 0; k <= n; k++) t += cnt[k];
    return t;
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: anneal838 n iters seed [init|-] [out] [R]\n"); return 1; }
    n = atoi(argv[1]); ll iters = atoll(argv[2]); unsigned seed = (unsigned)atoll(argv[3]);
    std::string init = argc > 4 ? argv[4] : "-";
    std::string outf = argc > 5 ? argv[5] : "";
    ll R = argc > 6 ? atoll(argv[6]) : 4000000;
    std::mt19937_64 rng(seed);
    auto uni = [&](double a, double b) { return std::uniform_real_distribution<double>(a, b)(rng); };
    if (init != "-") {
        FILE* f = fopen(init.c_str(), "r");
        int k = 0; ll x, y;
        while (k < n && fscanf(f, "%lld %lld", &x, &y) == 2) { X[k] = x; Y[k] = y; k++; }
        fclose(f);
        // extra points if file shorter
        for (; k < n; k++) { do { X[k] = (ll)uni(-R, R); Y[k] = (ll)uni(-R, R); } while (0); }
    } else {
        for (int k = 0; k < n; k++) { X[k] = (ll)uni(-R, R); Y[k] = (ll)uni(-R, R); }
    }
    ll cur = total();
    while (cur < 0) { int k = rng() % n; X[k] += (ll)uni(-10, 10); Y[k] += (ll)uni(-10, 10); cur = total(); }
    ll best = cur; ll BX[32], BY[32]; memcpy(BX, X, sizeof X); memcpy(BY, Y, sizeof Y);
    double T0 = 30.0, T1 = 0.3;
    for (ll it = 0; it < iters; it++) {
        double frac = (double)it / iters;
        double temp = T0 * pow(T1 / T0, frac);
        int k = rng() % n;
        ll ox = X[k], oy = Y[k];
        int mv = rng() % 10;
        if (mv < 8) {
            double sc = exp(uni(0.0, log((double)R)));
            X[k] += (ll)llround(uni(-sc, sc)); Y[k] += (ll)llround(uni(-sc, sc));
        } else {
            int j = rng() % n; if (j == k) j = (j + 1) % n;
            double sc = exp(uni(0.0, log((double)R) - 2));
            X[k] = X[j] + (ll)llround(uni(-sc, sc)); Y[k] = Y[j] + (ll)llround(uni(-sc, sc));
        }
        if (X[k] > R || X[k] < -R || Y[k] > R || Y[k] < -R) { X[k] = ox; Y[k] = oy; continue; }
        ll nv = total();
        if (nv < 0) { X[k] = ox; Y[k] = oy; continue; }
        if (nv <= cur || uni(0, 1) < exp((cur - nv) / temp)) {
            cur = nv;
            if (cur < best) { best = cur; memcpy(BX, X, sizeof X); memcpy(BY, Y, sizeof Y); }
        } else { X[k] = ox; Y[k] = oy; }
    }
    memcpy(X, BX, sizeof X); memcpy(Y, BY, sizeof Y);
    ll chk = total();
    printf("n=%d best=%lld (recheck %lld) counts:", n, best, chk);
    for (int k = 0; k <= n; k++) printf(" %lld", cnt[k]);
    printf("\n");
    if (!outf.empty()) {
        FILE* f = fopen(outf.c_str(), "w");
        for (int k = 0; k < n; k++) fprintf(f, "%lld %lld\n", X[k], Y[k]);
        fclose(f);
    }
    return 0;
}
