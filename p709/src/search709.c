/*
 * search709.c - simulated annealing search for deficient progression
 * configurations (Erdos Problem #709).
 *
 * A configuration of type (k,N) is a list of N pairs (beta_i, delta_i) with
 * pairwise distinct delta_i. Layer j is Y_j = { beta_i + j*delta_i }.
 * It is deficient when |Y_0| + ... + |Y_{k-1}| < N.
 *
 * The search keeps N fixed and minimises S = sum_j |Y_j|. Success: S <= N-1.
 * The search is only a way to find candidates; correctness of an output is
 * established by the separate verifiers, not by this program.
 *
 * usage: search709 k N iters seed T0 T1 [restarts] [outfile] [tour] [props]
 *   tour  : tournament size for choosing the progression to move (default 1)
 *   props : number of sampled replacement lines, best one kept (default 1)
 *   W     : window; every layer value must satisfy |v| < W (default 32767)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define MAXK 16
#define MAXN 200000
#define VOFF (1<<17)
#define VR (2*VOFF)
#define DOFF (1<<16)
#define DR (2*DOFF)

static int k, N;
static int cnt[MAXK][VR];
static int occ[MAXK][VR];
static int posn[MAXK][VR];
static int nocc[MAXK];
static int bet[MAXN], del[MAXN];
static int bbet[MAXN], bdel[MAXN];
static unsigned char dused[DR];
static int S;
static long W = 32767;

static uint64_t rs;
static inline uint64_t rnd64(void) { /* xorshift64* */
    rs ^= rs >> 12; rs ^= rs << 25; rs ^= rs >> 27;
    return rs * 2685821657736338717ULL;
}
static inline int rndint(int n) { return (int)(rnd64() % (uint64_t)n); }
static inline double rnd01(void) { return (rnd64() >> 11) * (1.0 / 9007199254740992.0); }

static inline int inrange(int b, int d) {
    for (int j = 0; j < k; j++) {
        long v = (long)b + (long)j * d;
        if (v <= -W || v >= W) return 0;
    }
    return d > -DOFF + 1 && d < DOFF - 1;
}
static inline void addval(int j, int v) {
    int x = v + VOFF;
    if (cnt[j][x]++ == 0) { posn[j][x] = nocc[j]; occ[j][nocc[j]++] = v; S++; }
}
static inline void remval(int j, int v) {
    int x = v + VOFF;
    if (--cnt[j][x] == 0) {
        int p = posn[j][x]; int last = occ[j][--nocc[j]];
        occ[j][p] = last; posn[j][last + VOFF] = p; S--;
    }
}
static void addpt(int i) { for (int j = 0; j < k; j++) addval(j, bet[i] + j * del[i]); dused[del[i] + DOFF] = 1; }
static void rempt(int i) { for (int j = 0; j < k; j++) remval(j, bet[i] + j * del[i]); dused[del[i] + DOFF] = 0; }
static inline int remgain(int i) {
    int g = 0;
    for (int j = 0; j < k; j++) if (cnt[j][bet[i] + j * del[i] + VOFF] == 1) g++;
    return g;
}
static inline int addcost(int b, int d) {
    int c = 0;
    for (int j = 0; j < k; j++) if (cnt[j][b + j * d + VOFF] == 0) c++;
    return c;
}

/* propose a new point; returns 1 if a valid proposal was written */
static int propose(int *pb, int *pd, int R) {
    double u = rnd01();
    int b, d;
    if (u < 0.85) { /* line through two occupied layer points */
        int a = rndint(k), c = rndint(k - 1); if (c >= a) c++;
        if (a > c) { int t = a; a = c; c = t; }
        if (nocc[a] == 0 || nocc[c] == 0) return 0;
        int ya = occ[a][rndint(nocc[a])], yc = occ[c][rndint(nocc[c])];
        int diff = yc - ya;
        if (diff % (c - a)) return 0;
        d = diff / (c - a); b = ya - a * d;
    } else if (u < 0.97) { /* line through one occupied point, random step */
        int a = rndint(k);
        if (nocc[a] == 0) return 0;
        int ya = occ[a][rndint(nocc[a])];
        d = rndint(2 * R + 1) - R; b = ya - a * d;
    } else {
        d = rndint(2 * R + 1) - R; b = rndint(2 * R + 1) - R;
    }
    if (!inrange(b, d) || dused[d + DOFF]) return 0;
    *pb = b; *pd = d; return 1;
}

static void reset(void) {
    for (int j = 0; j < k; j++) { for (int t = 0; t < nocc[j]; t++) cnt[j][occ[j][t] + VOFF] = 0; nocc[j] = 0; }
    memset(dused, 0, sizeof dused); S = 0;
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: %s k N iters seed T0 T1 [restarts] [outfile]\n", argv[0]); return 1; }
    k = atoi(argv[1]); N = atoi(argv[2]);
    long long iters = atoll(argv[3]); rs = strtoull(argv[4], 0, 10) * 0x9E3779B97F4A7C15ULL + 1;
    double T0 = atof(argv[5]), T1 = atof(argv[6]);
    int restarts = argc > 7 ? atoi(argv[7]) : 1;
    const char *out = argc > 8 ? argv[8] : "found.txt";
    int tour = argc > 9 ? atoi(argv[9]) : 1;
    int props = argc > 10 ? atoi(argv[10]) : 1;
    if (argc > 11) W = atol(argv[11]);
    if (W > VOFF - 2) W = VOFF - 2;
    int R = 3 * N / k + 10;
    if (R < N / 2 + N / 8 + 10) R = N / 2 + N / 8 + 10; /* room for N distinct steps */
    int bestS = 1 << 30;
    for (int rr = 0; rr < restarts; rr++) {
        reset();
        /* random start: distinct steps around 0, betas small */
        for (int i = 0; i < N; i++) {
            int b, d;
            do { d = rndint(2 * R + 1) - R; b = rndint(R + 1); } while (dused[d + DOFF] || !inrange(b, d));
            bet[i] = b; del[i] = d; addpt(i);
        }
        int runbest = S;
        for (long long it = 0; it < iters; it++) {
            double T = T0 * pow(T1 / T0, (double)it / iters);
            int i = rndint(N);
            for (int t = 1; t < tour; t++) { int i2 = rndint(N); if (remgain(i2) > remgain(i)) i = i2; }
            int oldS = S;
            rempt(i);
            int b = 0, d = 0, c = 1 << 20;
            for (int t = 0; t < props; t++) {
                int b2, d2;
                if (!propose(&b2, &d2, R)) continue;
                int c2 = addcost(b2, d2);
                if (c2 < c) { c = c2; b = b2; d = d2; }
            }
            if (c == (1 << 20)) { addpt(i); continue; }
            int dE = S + c - oldS;
            if (dE <= 0 || rnd01() < exp(-dE / T)) {
                bet[i] = b; del[i] = d; addpt(i);
            } else addpt(i);
            if (S < runbest) runbest = S;
            if ((it & ((1LL << 26) - 1)) == 0) { printf("  it=%lld T=%.4f S=%d best=%d\n", it, T, S, runbest); fflush(stdout); }
            if (S < bestS) { bestS = S; memcpy(bbet, bet, N * sizeof(int)); memcpy(bdel, del, N * sizeof(int)); }
            if (S <= N - 1) {
                FILE *f = fopen(out, "w");
                fprintf(f, "# k=%d N=%d S=%d (search709 seed %s restart %d iter %lld)\nk=%d\n", k, N, S, argv[4], rr, it, k);
                for (int t = 0; t < N; t++) fprintf(f, "%d %d\n", bet[t], del[t]);
                fclose(f);
                printf("FOUND k=%d N=%d S=%d restart=%d iter=%lld\n", k, N, S, rr, it);
                return 0;
            }
        }
        printf("restart %d: best S=%d (target %d)\n", rr, runbest, N - 1); fflush(stdout);
    }
    printf("NOTFOUND k=%d N=%d bestS=%d\n", k, N, bestS);
    { /* write the best (non-deficient) state, for product constructions */
        char nm[4096]; snprintf(nm, sizeof nm, "%s.best", out);
        FILE *f = fopen(nm, "w");
        fprintf(f, "# k=%d N=%d S=%d best state (not deficient)\nk=%d\n", k, N, bestS, k);
        for (int t = 0; t < N; t++) fprintf(f, "%d %d\n", bbet[t], bdel[t]);
        fclose(f);
    }
    return 2;
}
