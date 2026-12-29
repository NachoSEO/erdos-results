/* DFS for Golomb rulers 0=b_0<...<b_n with b_k <= floor(P*k^2/Q) for all k (first solution).
   Pruning: b_j - b_i >= G(j-i+1 marks) using optimal Golomb ruler lengths (marks <= 28), and
   b_k <= min_{j>=k} (cap_j - G(j-k+1)).  Usage: rhodfs n P Q [node_limit_millions] [mode] [seed]
   mode 0: smallest-first; mode 1: randomized order (seeded by argv[6]). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const int OGR[29] = {0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585};
static int n; static long long P, Q; static int cap[200], ub[200], G[200];
static int b[200]; static uint64_t D[1024]; static long long nodes, limit; static int mode; static uint64_t rs;
static inline int getd(int d){ return (D[d>>6]>>(d&63))&1; }
static inline void setd(int d){ D[d>>6] |= 1ULL<<(d&63); }
static inline void clrd(int d){ D[d>>6] &= ~(1ULL<<(d&63)); }
static inline uint64_t rng(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int dfs(int k) { /* place b_k */
    nodes++; if (limit && nodes > limit) return -1;
    if (k > n) return 1;
    int lo = b[k-1] + 1;
    for (int i = 0; i < k - 1 && i < k; i++) { int need = b[i] + G[k - i + 1]; if (need > lo) lo = need; }
    int hi = ub[k];
    int cand[4096]; int nc = 0;
    for (int v = lo; v <= hi; v++) {
        int ok = 1;
        for (int i = k - 1; i >= 0; i--) { if (getd(v - b[i])) { ok = 0; break; } }
        if (ok) cand[nc++] = v;
    }
    if (mode == 1) for (int i = nc - 1; i > 0; i--) { int j = rng() % (i + 1); int t = cand[i]; cand[i] = cand[j]; cand[j] = t; }
    for (int c = 0; c < nc; c++) {
        int v = cand[c];
        /* differences v - b_i must also be mutually distinct: automatically, since b_i distinct */
        for (int i = 0; i < k; i++) setd(v - b[i]);
        b[k] = v;
        int r = dfs(k + 1);
        if (r) { if (r < 0) { for (int i = 0; i < k; i++) clrd(v - b[i]); } return r; }
        for (int i = 0; i < k; i++) clrd(v - b[i]);
    }
    return 0;
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); P = atoll(argv[2]); Q = atoll(argv[3]);
    limit = argc > 4 ? atoll(argv[4]) * 1000000LL : 0; mode = argc > 5 ? atoi(argv[5]) : 0;
    rs = argc > 6 ? strtoull(argv[6],0,10)*0x9E3779B97F4A7C15ULL+1 : 88172645463325252ULL;
    for (int m = 0; m < 200; m++) G[m] = m <= 28 ? OGR[m] : m*(m-1)/2; /* m marks */
    for (int m = 29; m < 200; m++) { for (int a = 2; a < m; a++) { int v = G[a] + G[m-a+1]; if (v > G[m]) G[m] = v; } }
    for (int k = 1; k <= n; k++) cap[k] = (int)((P * k * k) / Q);
    for (int k = 1; k <= n; k++) { int u = cap[k]; for (int j = k; j <= n; j++) { int v = cap[j] - G[j - k + 1]; if (v < u) u = v; } ub[k] = u; }
    memset(D, 0, sizeof D); b[0] = 0;
    int r = dfs(1);
    printf("n=%d rho=%lld/%lld result=%s nodes=%lld\n", n, P, Q, r > 0 ? "FOUND" : (r < 0 ? "LIMIT" : "UNSAT"), nodes);
    if (r > 0) { printf("ruler:"); for (int k = 0; k <= n; k++) printf(" %d", b[k]); printf("\n"); }
    return 0;
}
