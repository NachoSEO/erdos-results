/*
 * census829a.c -- census of n = a^3 + b^3 (1 <= b <= a) for n <= X.
 *
 * Program A (sort-based).  The range [1, X] is cut into value windows
 * [lo, hi).  For each a, a pointer nb[a] remembers the next b whose sum has
 * not been emitted yet; a window emits every pair with lo <= a^3+b^3 < hi.
 * The sums of a window are sorted with an LSD radix sort and runs of equal
 * values give r(n), the number of unordered representations.
 *
 * Output (stdout): checkpoint lines
 *   CP <C> pairs <P> distinct <D> r1 <c1> r2 <c2> r3 <c3> r4 <c4> r5 <c5> r6+ <c6> digest <h>
 * for every checkpoint C (10^1 .. 10^k and X), cumulative over n <= C; h is
 * the sum mod 2^64 of hpair(n, r(n)) over the n <= C with r(n) >= 2.
 * With -l FILE, thread t writes its n with r(n) >= 2 as "n r" lines to
 * FILE.partTT (increasing); concatenating the parts in order gives the list.
 *
 * Usage: census829a X [-t threads] [-l listfile]
 * X must satisfy 2 <= X <= 4e18 (a^3 + b^3 fits in uint64).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <math.h>

typedef uint64_t u64;
typedef unsigned __int128 u128;

static u64 X;
static u64 AMAX;            /* largest a with a^3 + 1 <= X */
static u64 *cube;           /* cube[i] = i^3, i <= AMAX+1 */
#define MAXCP 64
static int ncp;
static u64 cpv[MAXCP];

typedef struct {
    u64 lo, hi;             /* thread handles sums in [lo, hi) */
    u64 cnt[MAXCP][8];      /* per checkpoint: [0]=pairs, [1..5]=r==k, [6]=r>=6, [7]=distinct */
    u64 digest[MAXCP];
    char listname[512];
    int id;
} job_t;

static u64 icbrt(u64 n) {   /* floor(n^(1/3)) */
    u64 r = (u64)cbrt((double)n);
    while (r > 0 && (u128)r * r * r > n) r--;
    while ((u128)(r + 1) * (r + 1) * (r + 1) <= n) r++;
    return r;
}

static inline u64 hpair(u64 n, u64 r) {  /* splitmix64-style hash of (n, r) */
    u64 z = n * 0x9e3779b97f4a7c15ULL + r * 0xd1b54a32d192ed03ULL + 0x632be59bd9b4e019ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static void radix_sort(u64 *a, u64 *tmp, size_t n, u64 base, int bits) {
    /* sort keys a[i]-base (< 2^bits) using 11-bit digits */
    const int D = 11, B = 1 << D;
    size_t *c = malloc(sizeof(size_t) * B);
    u64 *src = a, *dst = tmp;
    for (int sh = 0; sh < bits; sh += D) {
        memset(c, 0, sizeof(size_t) * B);
        for (size_t i = 0; i < n; i++) c[((src[i] - base) >> sh) & (B - 1)]++;
        size_t s = 0;
        for (int k = 0; k < B; k++) { size_t t = c[k]; c[k] = s; s += t; }
        for (size_t i = 0; i < n; i++) dst[c[((src[i] - base) >> sh) & (B - 1)]++] = src[i];
        u64 *t = src; src = dst; dst = t;
    }
    if (src != a) memcpy(a, src, n * sizeof(u64));
    free(c);
}

static void *worker(void *arg) {
    job_t *J = (job_t *)arg;
    u64 lo0 = J->lo, hi0 = J->hi;
    /* nb[a]: next b for a, valid for a with sums >= lo0 */
    u64 *nb = malloc(sizeof(u64) * (AMAX + 2));
    for (u64 a = 1; a <= AMAX; a++) {
        /* smallest b >= 1 with a^3 + b^3 >= lo0 */
        if (cube[a] + 1 >= lo0) nb[a] = 1;
        else {
            u64 b = icbrt(lo0 - cube[a] - 1) + 1;   /* b^3 >= lo0 - a^3 */
            nb[a] = b;
        }
    }
    FILE *lf = NULL;
    if (J->listname[0]) { lf = fopen(J->listname, "w"); if (!lf) { perror("list"); exit(1); } }
    size_t cap = (size_t)1 << 25;
    u64 *buf = malloc(sizeof(u64) * cap), *tmp = malloc(sizeof(u64) * cap);
    memset(J->cnt, 0, sizeof(J->cnt));
    memset(J->digest, 0, sizeof(J->digest));
    int cpi = 0;
    while (cpi < ncp && cpv[cpi] < lo0) cpi++;   /* checkpoints below lo0 belong to earlier jobs */
    u64 run_d = 0;           /* running digest */
    u64 run[8] = {0};
    u64 lo = lo0;
    while (lo < hi0) {
        /* window width targeting ~2^24 pairs: density ~ 0.294 * v^(-1/3) */
        double dens = 0.294 / cbrt((double)lo + 1.0);
        double w = 16777216.0 / dens;
        if (w < 1048576.0) w = 1048576.0;
        u64 hi = lo + (u64)w;
        if (hi > hi0 || hi < lo) hi = hi0;
        /* active a: a^3 + 1 < hi and 2 a^3 >= lo */
        u64 a_lo = icbrt(lo / 2); if (a_lo < 1) a_lo = 1;
        while (a_lo > 1 && 2 * cube[a_lo - 1] >= lo) a_lo--;
        while (2 * cube[a_lo] < lo) a_lo++;
        size_t n = 0;
        for (u64 a = a_lo; a <= AMAX && cube[a] + 1 < hi; a++) {
            u64 b = nb[a], ca = cube[a];
            while (b <= a && ca + cube[b] < hi) {
                if (n == cap) {
                    cap *= 2;
                    buf = realloc(buf, sizeof(u64) * cap);
                    tmp = realloc(tmp, sizeof(u64) * cap);
                }
                buf[n++] = ca + cube[b];
                b++;
            }
            nb[a] = b;
        }
        int bits = 0; while (bits < 64 && ((hi - lo) >> bits)) bits++;
        radix_sort(buf, tmp, n, lo, bits);
        size_t i = 0;
        while (i < n) {
            size_t j = i + 1;
            while (j < n && buf[j] == buf[i]) j++;
            u64 v = buf[i], r = j - i;
            while (cpi < ncp && cpv[cpi] < v) {   /* close checkpoints below v */
                memcpy(J->cnt[cpi], run, sizeof(run));
                J->digest[cpi] = run_d;
                cpi++;
            }
            run[0] += r; run[7]++;
            run[r >= 6 ? 6 : r]++;
            if (r >= 2) {
                run_d += hpair(v, r);   /* additive, so jobs combine by addition */
                if (lf) fprintf(lf, "%llu %llu\n", (unsigned long long)v, (unsigned long long)r);
            }
            i = j;
        }
        lo = hi;
    }
    while (cpi < ncp) {      /* checkpoints at or above the end of this job: its totals */
        memcpy(J->cnt[cpi], run, sizeof(run));
        J->digest[cpi] = run_d;
        cpi++;
    }
    if (lf) fclose(lf);
    free(buf); free(tmp); free(nb);
    return NULL;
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
    AMAX = icbrt(X - 1);
    cube = malloc(sizeof(u64) * (AMAX + 3));
    for (u64 i = 0; i <= AMAX + 2; i++) cube[i] = i * i * i;
    for (u64 c = 10; c < X; c *= 10) cpv[ncp++] = c;
    cpv[ncp++] = X;
    /* split [1, X+1) into T jobs with roughly equal pair counts: P(v) ~ v^(2/3) */
    job_t *J = calloc(T, sizeof(job_t));
    double tot = pow((double)X, 2.0 / 3.0);
    u64 prev = 1;
    for (int t = 0; t < T; t++) {
        J[t].id = t;
        J[t].lo = prev;
        u64 hi = (t == T - 1) ? X + 1 : (u64)pow(tot * (t + 1) / T, 1.5);
        if (hi <= prev) hi = prev + 1;
        if (hi > X + 1) hi = X + 1;
        J[t].hi = hi; prev = hi;
        if (list) snprintf(J[t].listname, sizeof(J[t].listname), "%s.part%02d", list, t);
    }
    pthread_t *th = malloc(sizeof(pthread_t) * T);
    for (int t = 0; t < T; t++) pthread_create(&th[t], NULL, worker, &J[t]);
    for (int t = 0; t < T; t++) pthread_join(th[t], NULL);
    /* combine: each job holds counts restricted to its own range, so add them */
    for (int c = 0; c < ncp; c++) {
        u64 acc[8] = {0}; u64 dg = 0;
        for (int t = 0; t < T; t++) {
            for (int k = 0; k < 8; k++) acc[k] += J[t].cnt[c][k];
            dg += J[t].digest[c];
        }
        printf("CP %llu pairs %llu distinct %llu r1 %llu r2 %llu r3 %llu r4 %llu r5 %llu r6+ %llu digest %016llx\n",
               (unsigned long long)cpv[c], (unsigned long long)acc[0], (unsigned long long)acc[7],
               (unsigned long long)acc[1], (unsigned long long)acc[2], (unsigned long long)acc[3],
               (unsigned long long)acc[4], (unsigned long long)acc[5], (unsigned long long)acc[6],
               (unsigned long long)dg);
    }
    return 0;
}
