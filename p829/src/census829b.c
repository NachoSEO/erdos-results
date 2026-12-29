/*
 * census829b.c -- second, independently written census of n = a^3 + b^3
 * (1 <= b <= a), n <= X.
 *
 * Program B (hash-based).  Differences from program A on purpose:
 *  - windows are equal slices of each decade [10^k, 10^(k+1)) (A uses a
 *    density formula and pointers that persist between windows);
 *  - the loop is b-outer, a-inner, with the a-range found by exact integer
 *    cube roots (binary search, no floating point);
 *  - equal sums are found with an open-addressing hash table, not a sort;
 *  - threads take windows round-robin (A splits [1, X] into blocks).
 * Output: the same CP lines as program A, so the two can be compared with
 * diff.  With -l FILE writes the n with r(n) >= 2 as "n r" lines, sorted.
 *
 * Usage: census829b X [-t threads] [-l listfile]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>

typedef uint64_t u64;
typedef unsigned __int128 u128;

static u64 X;
#define MAXCP 64
static int ncp;
static u64 cpv[MAXCP];

/* floor cube root by binary search on exact 128-bit cubes */
static u64 fcbrt(u64 n) {
    u64 lo = 0, hi = 2097152;           /* 2^21, (2^21)^3 = 2^63 > any n used */
    while (hi - lo > 1) {
        u64 m = (lo + hi) / 2;
        if ((u128)m * m * m <= n) lo = m; else hi = m;
    }
    return lo;
}
/* least c >= 0 with c^3 >= n */
static u64 ccbrt(u64 n) {
    u64 f = fcbrt(n);
    return ((u128)f * f * f == n) ? f : f + 1;
}

static inline u64 hpair(u64 n, u64 r) {  /* same digest definition as program A */
    u64 z = n * 0x9e3779b97f4a7c15ULL + r * 0xd1b54a32d192ed03ULL + 0x632be59bd9b4e019ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

typedef struct { u64 lo, hi; } win_t;
static win_t *W; static size_t nwin;

typedef struct {
    int id, T;
    /* per window results, written by the owning thread */
} targ_t;

typedef struct {
    u64 cnt[MAXCP][8];   /* counts of n in this window with n <= cp: [0]=pairs [1..5]=r==k [6]=r>=6 [7]=distinct */
    u64 dig[MAXCP];
    u64 *big; size_t nbig;   /* (n, r) pairs with r >= 2, sorted */
} wres_t;
static wres_t *R;

static void *worker(void *arg) {
    targ_t *A = (targ_t *)arg;
    size_t tbits = 25, tsize = (size_t)1 << tbits;
    u64 *key = malloc(sizeof(u64) * tsize);
    uint8_t *val = malloc(tsize);
    for (size_t w = A->id; w < nwin; w += A->T) {
        u64 lo = W[w].lo, hi = W[w].hi;     /* sums in [lo, hi) */
        memset(key, 0, sizeof(u64) * tsize);
        memset(val, 0, tsize);
        size_t used = 0;
        u64 bmax = fcbrt((hi - 1) / 2);
        for (u64 b = 1; b <= bmax; b++) {
            u64 b3 = b * b * b;
            u64 amin = (lo > b3) ? ccbrt(lo - b3) : 1;
            if (amin < b) amin = b;
            u64 amax = fcbrt(hi - 1 - b3);
            for (u64 a = amin; a <= amax; a++) {
                u64 n = a * a * a + b3;
                u64 h = (n * 0x9e3779b97f4a7c15ULL) >> (64 - tbits);
                while (key[h] != 0 && key[h] != n) h = (h + 1) & (tsize - 1);
                if (key[h] == 0) {
                    key[h] = n; used++;
                    if (used * 10 > tsize * 7) { fprintf(stderr, "hash table too full\n"); exit(2); }
                }
                val[h]++;
            }
        }
        wres_t *res = &R[w];
        memset(res->cnt, 0, sizeof(res->cnt));
        memset(res->dig, 0, sizeof(res->dig));
        size_t cap = 1024; res->big = malloc(sizeof(u64) * 2 * cap); res->nbig = 0;
        /* checkpoints strictly inside the window need a partial count; others get 0 or the total */
        int inside[MAXCP], nin = 0;
        for (int c = 0; c < ncp; c++) if (cpv[c] >= lo && cpv[c] < hi - 1) inside[nin++] = c;
        u64 tot[8] = {0}, tdig = 0;
        for (size_t h = 0; h < tsize; h++) {
            if (!key[h]) continue;
            u64 n = key[h], r = val[h];
            tot[0] += r; tot[7]++; tot[r >= 6 ? 6 : r]++;
            if (r >= 2) tdig += hpair(n, r);
            for (int k = 0; k < nin; k++) {
                int c = inside[k];
                if (n > cpv[c]) continue;
                res->cnt[c][0] += r; res->cnt[c][7]++;
                res->cnt[c][r >= 6 ? 6 : r]++;
                if (r >= 2) res->dig[c] += hpair(n, r);
            }
            if (r >= 2) {
                if (res->nbig == cap) { cap *= 2; res->big = realloc(res->big, sizeof(u64) * 2 * cap); }
                res->big[2 * res->nbig] = n; res->big[2 * res->nbig + 1] = r; res->nbig++;
            }
        }
        for (int c = 0; c < ncp; c++) if (cpv[c] >= hi - 1) { memcpy(res->cnt[c], tot, sizeof(tot)); res->dig[c] = tdig; }
    }
    free(key); free(val);
    return NULL;
}

static int cmp2(const void *x, const void *y) {
    u64 a = *(const u64 *)x, b = *(const u64 *)y;
    return a < b ? -1 : a > b;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s X [-t T] [-l list]\n", argv[0]); return 1; }
    X = strtoull(argv[1], NULL, 10);
    int T = 1; const char *list = NULL;
    for (int i = 2; i < argc; i++) {
        if (!strcmp(argv[i], "-t") && i + 1 < argc) T = atoi(argv[++i]);
        else if (!strcmp(argv[i], "-l") && i + 1 < argc) list = argv[++i];
    }
    if (X < 2 || X > 4000000000000000000ULL) { fprintf(stderr, "X out of range\n"); return 1; }
    for (u64 c = 10; c < X; c *= 10) cpv[ncp++] = c;
    cpv[ncp++] = X;
    /* windows: [1,10) then each decade [10^k, 10^(k+1)) ∩ [1, X+1) cut into m equal slices,
       m chosen so a slice has at most ~2^23 pairs (pairs in a decade < 0.45 * (10^(k+1))^(2/3)) */
    size_t capw = 1024; W = malloc(sizeof(win_t) * capw); nwin = 0;
    W[nwin].lo = 1; W[nwin].hi = (X + 1 < 10) ? X + 1 : 10; nwin++;
    for (u64 d = 10; d <= X; ) {
        u64 dend = (d > (u64)4e18 / 10) ? X + 1 : d * 10;
        if (dend > X + 1) dend = X + 1;
        /* pairs in [d, dend) <= (number of pairs below dend) <= 0.45 * dend^(2/3) + 2 */
        long double pe = 0.45L; u64 t = dend; long double v = 1;
        { /* v = dend^(2/3) computed via cube root */
            u64 c = fcbrt(t) + 1; v = (long double)c * c; }
        size_t m = (size_t)(pe * v / 8388608.0L) + 1;
        u64 width = (dend - d + m - 1) / m;
        for (u64 s = d; s < dend; s += width) {
            if (nwin == capw) { capw *= 2; W = realloc(W, sizeof(win_t) * capw); }
            W[nwin].lo = s; W[nwin].hi = (s + width < dend) ? s + width : dend; nwin++;
        }
        if (dend == X + 1) break;
        d = dend;
    }
    R = calloc(nwin, sizeof(wres_t));
    pthread_t *th = malloc(sizeof(pthread_t) * T);
    targ_t *ta = malloc(sizeof(targ_t) * T);
    for (int t = 0; t < T; t++) { ta[t].id = t; ta[t].T = T; pthread_create(&th[t], NULL, worker, &ta[t]); }
    for (int t = 0; t < T; t++) pthread_join(th[t], NULL);
    for (int c = 0; c < ncp; c++) {
        u64 acc[8] = {0}, dg = 0;
        for (size_t w = 0; w < nwin; w++) { for (int k = 0; k < 8; k++) acc[k] += R[w].cnt[c][k]; dg += R[w].dig[c]; }
        printf("CP %llu pairs %llu distinct %llu r1 %llu r2 %llu r3 %llu r4 %llu r5 %llu r6+ %llu digest %016llx\n",
               (unsigned long long)cpv[c], (unsigned long long)acc[0], (unsigned long long)acc[7],
               (unsigned long long)acc[1], (unsigned long long)acc[2], (unsigned long long)acc[3],
               (unsigned long long)acc[4], (unsigned long long)acc[5], (unsigned long long)acc[6],
               (unsigned long long)dg);
    }
    if (list) {
        FILE *f = fopen(list, "w");
        if (!f) { perror("list"); return 1; }
        for (size_t w = 0; w < nwin; w++) {
            qsort(R[w].big, R[w].nbig, 2 * sizeof(u64), cmp2);
            for (size_t i = 0; i < R[w].nbig; i++)
                fprintf(f, "%llu %llu\n", (unsigned long long)R[w].big[2 * i], (unsigned long long)R[w].big[2 * i + 1]);
        }
        fclose(f);
    }
    return 0;
}
