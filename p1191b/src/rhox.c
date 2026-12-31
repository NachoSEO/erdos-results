/* rhox: randomised-restart depth-first search for Golomb rulers 0 = b_0 < ... < b_n whose
   marks stay under a quadratic cap, with an automatically tightening cap.

   Cap: b_k <= floor(A k^2 / B) for 1 <= k <= n (A/B from -P/-Q). After every ruler found, the
   cap becomes "strictly below the ruler's own max_k b_k/k^2" and the search goes on, so the
   program walks the cap down until the time limit. Optionally a per-k profile file lowers
   individual caps further (lines "k c": b_k <= c).

   Pruning: b_j - b_i >= G(j - i + 1), with G(m) the optimal Golomb ruler length for m <= 28
   marks (OEIS A003022), extended by G(a + b - 1) >= G(a) + G(b); and
   b_k <= min_{j >= k} (cap_j - G(j - k + 1)).

   Candidate order at each node: smallest first, perturbed by uniform noise in [0, noise)
   (noise 0 = deterministic smallest-first). An optional guide ruler (-g) is tried first at each
   depth k <= gmax where its mark is a valid candidate; marks 1..m of the guide can be frozen (-m).
   -strict 1 starts with the cap strictly below A/B (only improvements are printed).
   -mlo a -mhi c: each restart freezes the first M guide marks, M uniform in [a, c].
   -walk 1: every ruler found becomes the new guide.  -first 1: stop after the first ruler.

   Every ruler printed is checked again before printing (differences distinct, caps met).
   Heuristic only: a failed search excludes nothing.

   Usage: rhox -n N -P A -Q B [-noise X] [-per KNODES] [-time SEC] [-seed S]
               [-g guidefile] [-m M] [-gmax K] [-strict 0|1] [-prof file]                                          */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXN 256
#define WORDS 2048 /* bitmap of differences: up to 131072 */
static const int OGR[29] = {0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585};
static int n, noise = 0, M = 0, nguide = 0, gmax = 1 << 30, mlo = -1, mhi = -1, walk = 0, first = 0;
static long long A, B; static int strict = 0;
static int cap[MAXN], ub[MAXN], G[MAXN], prof[MAXN], guide[MAXN];
static int b[MAXN];
static uint64_t D[WORDS + 4];
static long long nodes, limit, totalnodes;
static uint64_t rs;
static double t0, tlimit;

static inline uint64_t rng(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline int getd(int d) { return (D[d >> 6] >> (d & 63)) & 1; }
static inline void setd(int d) { D[d >> 6] |= 1ULL << (d & 63); }
static inline void clrd(int d) { D[d >> 6] &= ~(1ULL << (d & 63)); }
static inline uint64_t ext64(int pos) { /* bits pos..pos+63 of D */
    int w = pos >> 6, s = pos & 63;
    return s ? (D[w] >> s) | (D[w + 1] << (64 - s)) : D[w];
}
static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }

static void setcaps(void) {
    for (int k = 1; k <= n; k++) {
        long long c = strict ? (A * k * k - 1) / B : (A * k * k) / B;
        if (prof[k] > 0 && prof[k] < c) c = prof[k];
        cap[k] = (int)c;
    }
    for (int k = 1; k <= n; k++) {
        int u = cap[k];
        for (int j = k; j <= n; j++) { int v = cap[j] - G[j - k + 1]; if (v < u) u = v; }
        ub[k] = u;
    }
}

static int cands[MAXN][4096]; static int keys[MAXN][4096];
static int dfs(int k) {
    if (++nodes > limit) return -1;
    if ((nodes & 0xFFFFF) == 0 && now() - t0 > tlimit) return -2;
    if (k > n) return 1;
    if (k <= M) { /* frozen guide mark */
        int v = guide[k];
        if (v <= b[k - 1] || v > cap[k]) return 0;
        for (int i = 0; i < k; i++) if (getd(v - b[i])) return 0;
        for (int i = 0; i < k; i++) setd(v - b[i]);
        b[k] = v;
        int r = dfs(k + 1);
        if (r <= 0) for (int i = 0; i < k; i++) clrd(v - b[i]);
        return r;
    }
    int lo = b[k - 1] + 1;
    for (int i = 0; i < k - 1; i++) { int need = b[i] + G[k - i + 1]; if (need > lo) lo = need; }
    int hi = ub[k];
    if (hi < lo) return 0;
    if (hi - lo + 1 > 4096) hi = lo + 4095;
    int nw = (hi - lo + 64) >> 6;
    uint64_t F[66];
    for (int w = 0; w < nw; w++) F[w] = 0;
    for (int i = 0; i < k; i++) { int base = lo - b[i]; for (int w = 0; w < nw; w++) F[w] |= ext64(base + 64 * w); }
    int *cand = cands[k], *key = keys[k], nc = 0;
    int g = (k < nguide && k <= gmax) ? guide[k] : -1;
    for (int w = 0; w < nw; w++) {
        uint64_t free = ~F[w];
        while (free) {
            int bit = __builtin_ctzll(free); free &= free - 1;
            int v = lo + 64 * w + bit;
            if (v > hi) break;
            cand[nc] = v;
            key[nc] = (v == g) ? -1 : v + (noise ? (int)(rng() % noise) : 0);
            nc++;
        }
    }
    for (int i = 1; i < nc; i++) { int c = cand[i], kk = key[i], j = i - 1; while (j >= 0 && key[j] > kk) { key[j + 1] = key[j]; cand[j + 1] = cand[j]; j--; } key[j + 1] = kk; cand[j + 1] = c; }
    for (int c = 0; c < nc; c++) {
        int v = cand[c];
        if (v > ub[k]) continue; /* cap may have tightened */
        for (int i = 0; i < k; i++) setd(v - b[i]);
        b[k] = v;
        int r = dfs(k + 1);
        if (r) { if (r < 0) for (int i = 0; i < k; i++) clrd(v - b[i]); return r; }
        for (int i = 0; i < k; i++) clrd(v - b[i]);
    }
    return 0;
}

static long long gcdll(long long x, long long y) { while (y) { long long t = x % y; x = y; y = t; } return x; }
static int check_and_print(void) {
    static unsigned char seen[1 << 17]; memset(seen, 0, sizeof seen);
    if (b[0] != 0) return 0;
    for (int j = 1; j <= n; j++) {
        if (b[j] <= b[j - 1]) return 0;
        for (int i = 0; i < j; i++) { int d = b[j] - b[i]; if (seen[d]) return 0; seen[d] = 1; }
    }
    long long bp = b[1], bq = 1; /* max b_k/k^2 */
    for (int k = 1; k <= n; k++) if ((long long)b[k] * bq > bp * (long long)k * k) { bp = b[k]; bq = (long long)k * k; }
    long long g = gcdll(bp, bq); bp /= g; bq /= g;
    printf("FOUND n=%d max=%lld/%lld (%.6f) nodes=%lld t=%.1f\nruler:", n, bp, bq, (double)bp / bq, totalnodes + nodes, now() - t0);
    for (int k = 0; k <= n; k++) printf(" %d", b[k]);
    printf("\n"); fflush(stdout);
    A = bp; B = bq; strict = 1; return 1;
}

static void readints(const char *fn, int *dst, int *cnt) {
    FILE *f = fopen(fn, "r"); if (!f) { perror(fn); exit(1); }
    int x; *cnt = 0; while (fscanf(f, "%d%*[, \n\t]", &x) == 1 && *cnt < MAXN) dst[(*cnt)++] = x; fclose(f);
}

int main(int argc, char **argv) {
    long long per = 1000000; long long seed = 1; tlimit = 60;
    const char *gf = 0, *pf = 0;
    for (int i = 1; i + 1 < argc; i += 2) {
        const char *o = argv[i], *v = argv[i + 1];
        if (!strcmp(o, "-n")) n = atoi(v);
        else if (!strcmp(o, "-P")) A = atoll(v);
        else if (!strcmp(o, "-Q")) B = atoll(v);
        else if (!strcmp(o, "-noise")) noise = atoi(v);
        else if (!strcmp(o, "-per")) per = atoll(v) * 1000LL;
        else if (!strcmp(o, "-time")) tlimit = atof(v);
        else if (!strcmp(o, "-seed")) seed = atoll(v);
        else if (!strcmp(o, "-g")) gf = v;
        else if (!strcmp(o, "-m")) M = atoi(v);
        else if (!strcmp(o, "-prof")) pf = v;
        else if (!strcmp(o, "-gmax")) gmax = atoi(v);
        else if (!strcmp(o, "-strict")) strict = atoi(v);
        else if (!strcmp(o, "-mlo")) mlo = atoi(v);
        else if (!strcmp(o, "-mhi")) mhi = atoi(v);
        else if (!strcmp(o, "-walk")) walk = atoi(v);
        else if (!strcmp(o, "-first")) first = atoi(v);
        else { fprintf(stderr, "unknown option %s\n", o); return 1; }
    }
    if (n < 1 || n >= MAXN - 1 || A <= 0 || B <= 0) { fprintf(stderr, "bad args\n"); return 1; }
    rs = (uint64_t)seed * 0x9E3779B97F4A7C15ULL + 12345;
    for (int m = 0; m < MAXN; m++) G[m] = m <= 28 ? OGR[m] : m * (m - 1) / 2;
    for (int m = 29; m < MAXN; m++) { G[m] = 0; for (int a = 2; a < m; a++) { int v = G[a] + G[m - a + 1]; if (v > G[m]) G[m] = v; } }
    memset(prof, 0, sizeof prof);
    if (pf) { FILE *f = fopen(pf, "r"); int k, c; while (f && fscanf(f, "%d %d", &k, &c) == 2) if (k > 0 && k < MAXN) prof[k] = c; if (f) fclose(f); }
    if (gf) readints(gf, guide, &nguide);
    if (M >= nguide) M = nguide - 1;
    if (M < 0) M = 0;
    setcaps();
    t0 = now(); totalnodes = 0;
    long long restarts = 0;
    while (now() - t0 < tlimit) {
        memset(D, 0, sizeof D); b[0] = 0; nodes = 0; limit = per;
        if (mlo >= 0 && mhi >= mlo && nguide > 1) {
            M = mlo + (int)(rng() % (uint64_t)(mhi - mlo + 1));
            if (M >= nguide) M = nguide - 1;
            for (int k = 1; k <= M; k++) if (guide[k] > ub[k]) { M = k - 1; break; } /* freeze only valid marks */
        }
        int r = dfs(1);
        if (r == 1) {
            check_and_print(); setcaps();
            if (walk) { for (int k = 0; k <= n; k++) guide[k] = b[k]; nguide = n + 1; }
            if (first) { totalnodes += nodes; break; }
        }
        totalnodes += nodes; restarts++;
        if (r == -2) break;
        if (r == 0 && noise == 0) break; /* deterministic search ended */
    }
    printf("END n=%d best=%lld/%lld strict=%d nodes=%lld restarts=%lld t=%.1f\n", n, A, B, strict, totalnodes, restarts, now() - t0);
    return 0;
}
