/* Randomised-restart DFS for Golomb rulers 0=b_0<...<b_n with b_k <= floor(P k^2 / Q).
   Each restart orders the candidates at every node by v + U[0,noise) and stops after
   `per` nodes.  Prints the first ruler found.  Heuristic: failure excludes nothing.
   Usage: rhors n P Q noise per_restart_thousands restarts seed [prefix_file]
   prefix_file: optional comma-separated marks b_0..b_p kept fixed (seed ruler). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const int OGR[29] = {0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585};
static int n, noise; static long long P, Q; static int cap[400], ub[400], G[400];
static int b[400]; static uint64_t D[1024]; static long long nodes, limit; static int pre[400], npre = 0;
static uint64_t rs;
static inline uint64_t rng(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline int getd(int d){ return (D[d>>6]>>(d&63))&1; }
static inline void setd(int d){ D[d>>6] |= 1ULL<<(d&63); }
static inline void clrd(int d){ D[d>>6] &= ~(1ULL<<(d&63)); }
static int dfs(int k) {
    if (++nodes > limit) return -1;
    if (k > n) return 1;
    int lo = b[k-1] + 1;
    for (int i = 0; i < k - 1; i++) { int need = b[i] + G[k - i + 1]; if (need > lo) lo = need; }
    int hi = ub[k];
    if (hi - lo + 1 > 8192) hi = lo + 8191;
    static int candbuf[400][8192]; static int keybuf[400][8192];
    int *cand = candbuf[k], *key = keybuf[k]; int nc = 0;
    for (int v = lo; v <= hi; v++) {
        int ok = 1;
        for (int i = k - 1; i >= 0; i--) if (getd(v - b[i])) { ok = 0; break; }
        if (ok) { cand[nc] = v; key[nc] = v + (noise ? (int)(rng() % noise) : 0); nc++; }
    }
    /* insertion sort by key (nc is small) */
    for (int i = 1; i < nc; i++) { int c = cand[i], kk = key[i], j = i - 1; while (j >= 0 && key[j] > kk) { key[j+1] = key[j]; cand[j+1] = cand[j]; j--; } key[j+1] = kk; cand[j+1] = c; }
    for (int c = 0; c < nc; c++) {
        int v = cand[c];
        for (int i = 0; i < k; i++) setd(v - b[i]);
        b[k] = v;
        int r = dfs(k + 1);
        if (r) { if (r < 0) for (int i = 0; i < k; i++) clrd(v - b[i]); return r; }
        for (int i = 0; i < k; i++) clrd(v - b[i]);
    }
    return 0;
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); P = atoll(argv[2]); Q = atoll(argv[3]); noise = atoi(argv[4]);
    long long per = atoll(argv[5]) * 1000LL; long long R = atoll(argv[6]);
    rs = strtoull(argv[7],0,10)*0x9E3779B97F4A7C15ULL + 1;
    for (int m = 0; m < 400; m++) G[m] = m <= 28 ? OGR[m] : m*(m-1)/2;
    for (int m = 29; m < 400; m++) for (int a = 2; a < m; a++) { int v = G[a] + G[m-a+1]; if (v > G[m]) G[m] = v; }
    if (argc > 8) { FILE *f = fopen(argv[8], "r"); int x; while (fscanf(f, "%d,", &x) == 1) pre[npre++] = x; fclose(f); }
    for (int k = 1; k <= n; k++) cap[k] = (int)((P * k * k) / Q);
    for (int k = 1; k <= n; k++) { int u = cap[k]; for (int j = k; j <= n; j++) { int v = cap[j] - G[j-k+1]; if (v < u) u = v; } ub[k] = u; }
    long long total = 0;
    for (long long t = 0; t < R; t++) {
        memset(D, 0, sizeof D); b[0] = 0; nodes = 0; limit = per;
        for (int k = 1; k < npre; k++) { b[k] = pre[k]; for (int i = 0; i < k; i++) setd(b[k] - b[i]); }
        int r = dfs(npre > 0 ? npre : 1); total += nodes;
        if (r > 0) {
            printf("n=%d rho=%lld/%lld FOUND restart=%lld nodes=%lld\nruler:", n, P, Q, t, total);
            for (int k = 0; k <= n; k++) printf(" %d", b[k]);
            printf("\n"); return 0;
        }
        if (r == 0 && noise == 0) break; /* deterministic complete search ended */
    }
    printf("n=%d rho=%lld/%lld NOTFOUND nodes=%lld\n", n, P, Q, total);
    return 0;
}
