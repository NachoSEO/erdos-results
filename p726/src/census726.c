// census726.c -- exhaustive census of S(n), H(n), R(n)=2S/H, D(n)=S-H/2 for Erdos #726.
//
//   S(n) = sum_{p <= n, 2 (n mod p) > p} 1/p,   H(n) = sum_{p <= n} 1/p.
//
// Incremental identity (checked against the definition for n <= 3000 in verify.py):
//   S(n) - S(n-1) = sum_{p | 2n-1, p <= n-1} 1/p  -  sum_{p | n, 3 <= p <= n-1} 1/p,
// because for p <= n-1 the indicator 1[2(n mod p) > p] switches on exactly when n = (p+1)/2 mod p
// (p | 2n-1) and off exactly when n = 0 mod p (from residue p-1, which is selected for p >= 3),
// and a new prime p = n enters with residue 0 (not selected).
//
// Exactness. Every prime p is represented by the integer F(p) = floor(2^60 / p) (exact integer
// division). A prime switched on and later off adds and removes the same integer, so after step n
// the running integer W(n) equals the sum of F(p) over the primes selected at n, and c(n) counts
// them. Hence  W <= 2^60 S(n) <= W + c  (no accumulation of rounding), and likewise
// B <= 2^60 H(n) <= B + K with K = pi(n). All extremes are decided by exact integer comparisons
// (128-bit cross-multiplication); a double-precision pre-filter with a 1e-12 relative margin only
// skips values that are certainly not new extremes.
//
// The m-th step needs the distinct prime factors of m and of t = 2m-1. A segmented sieve over m
// marks, for each odd prime p <= sqrt(2*N1), the progressions m = 0 (mod p) and m = (p+1)/2 (mod p)
// (the latter is p | 2m-1), and the same for prime powers (to recover the full small-prime part).
// The cofactor left after removing all small prime powers is 1 or a single prime > sqrt(2*N1);
// it is obtained by a double division that is exact (operands < 2^53, quotient an integer).
// Progressions with step > segment length go through a bucket ring (one bucket per segment).
//
// Usage: census726 N0 N1 [W c B K] [-L log2seg] [-k checkpointfile] [-o outfile]
//   (W,c,B,K) is the exact state at n = N0 (default N0 = 0 and the zero state).
//   Processes n = N0+1 .. N1; writes checkpoint states, the final state and decade statistics.
// Negative controls only: build with -DPLANTED_FAULT=1 (drop the large prime factor of 2n-1) or
// -DPLANTED_FAULT=2 (never switch p = 3 off). The default build has PLANTED_FAULT = 0.
#ifndef PLANTED_FAULT
#define PLANTED_FAULT 0
#endif
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

typedef __int128 i128;
static const uint64_t TWO60 = (uint64_t)1 << 60;

typedef struct { uint64_t n; int64_t W, c, B, K; } State;

typedef struct {
    int used; uint64_t count;
    State minR, maxR, minD, maxD;            // witnesses (full exact state)
    int h2minR, h2maxR, h2minD, h2maxD;      // second best (other n) exists
    uint64_t minR2_n, maxR2_n, minD2_n, maxD2_n;
    int64_t minR2_num, minR2_den, maxR2_num, maxR2_den, minD2_v, maxD2_v;
    double thr_minR, thr_maxR;               // double approx of the current second-best R values
    uint64_t lt_half, gt_half, amb_half, lt_one, gt_one, amb_one;
    double sumD2;
} Dec;

#define NDEC 20
static Dec dec[NDEC];

static inline int frac_lt(int64_t a, int64_t b, int64_t c, int64_t d) { return (i128)a * d < (i128)c * b; }

static void slow_minR(Dec *D, const State *s, int64_t num, int64_t den) {
    int64_t bnum = 2 * D->minR.W, bden = D->minR.B + D->minR.K;
    if (frac_lt(num, den, bnum, bden)) {
        D->h2minR = 1; D->minR2_n = D->minR.n; D->minR2_num = bnum; D->minR2_den = bden; D->minR = *s;
    } else if (!D->h2minR || frac_lt(num, den, D->minR2_num, D->minR2_den)) {
        D->h2minR = 1; D->minR2_n = s->n; D->minR2_num = num; D->minR2_den = den;
    }
    D->thr_minR = (double)D->minR2_num / (double)D->minR2_den;
}
static void slow_maxR(Dec *D, const State *s, int64_t num, int64_t den) {
    int64_t bnum = 2 * (D->maxR.W + D->maxR.c), bden = D->maxR.B;
    if (frac_lt(bnum, bden, num, den)) {
        D->h2maxR = 1; D->maxR2_n = D->maxR.n; D->maxR2_num = bnum; D->maxR2_den = bden; D->maxR = *s;
    } else if (!D->h2maxR || frac_lt(D->maxR2_num, D->maxR2_den, num, den)) {
        D->h2maxR = 1; D->maxR2_n = s->n; D->maxR2_num = num; D->maxR2_den = den;
    }
    D->thr_maxR = (double)D->maxR2_num / (double)D->maxR2_den;
}

static inline void update(Dec *D, const State *s) {
    int64_t W = s->W, c = s->c, B = s->B, K = s->K;
    if (!D->used) {
        D->used = 1; D->minR = D->maxR = D->minD = D->maxD = *s;
        D->thr_minR = INFINITY; D->thr_maxR = -INFINITY;
    } else {
        int64_t num = 2 * W, den = B + K;
        if ((double)num / (double)den < D->thr_minR * (1 + 1e-12)) slow_minR(D, s, num, den);
        num = 2 * (W + c); den = B;
        if ((double)num / (double)den > D->thr_maxR * (1 - 1e-12)) slow_maxR(D, s, num, den);
        int64_t v = 2 * W - B - K;
        if (!D->h2minD || v < D->minD2_v) {
            int64_t bv = 2 * D->minD.W - D->minD.B - D->minD.K;
            if (v < bv) { D->h2minD = 1; D->minD2_n = D->minD.n; D->minD2_v = bv; D->minD = *s; }
            else { D->h2minD = 1; D->minD2_n = s->n; D->minD2_v = v; }
        }
        v = 2 * W + 2 * c - B;
        if (!D->h2maxD || v > D->maxD2_v) {
            int64_t bv = 2 * D->maxD.W + 2 * D->maxD.c - D->maxD.B;
            if (v > bv) { D->h2maxD = 1; D->maxD2_n = D->maxD.n; D->maxD2_v = bv; D->maxD = *s; }
            else { D->h2maxD = 1; D->maxD2_n = s->n; D->maxD2_v = v; }
        }
    }
    D->count++;
    // R < 1/2 <=> 4S < H: certified if 4(W+c) < B, i.e. W+c <= (B-1)/4 ; certified > if 4W > B+K
    { int lt = (W + c <= (B - 1) >> 2), gt = (W > (B + K) >> 2); D->lt_half += lt; D->gt_half += gt; D->amb_half += !(lt | gt); }
    // R < 1 <=> 2S < H
    { int lt = (W + c <= (B - 1) >> 1), gt = (W > (B + K) >> 1); D->lt_one += lt; D->gt_one += gt; D->amb_one += !(lt | gt); }
    double dm = ((double)(2 * W + c) - (double)B - 0.5 * (double)K) * 0x1p-61;  // midpoint of D
    D->sumD2 += dm * dm;
}

typedef struct { uint64_t step, next; int64_t F; uint32_t p; int32_t kind; } Prog;
// kind 2: m-array prime (acc -= F, cnt--, pm *= p); 1: t-array prime (acc += F, cnt++, pt *= p)
// kind 0: m-array prime power (pm *= p); 3: t-array prime power (pt *= p)

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: census726 N0 N1 [W c B K] [-L log2seg] [-k ckfile] [-o out]\n"); return 1; }
    uint64_t N0 = strtoull(argv[1], 0, 10), N1 = strtoull(argv[2], 0, 10);
    State st = {N0, 0, 0, 0, 0};
    int ai = 3;
    if (argc >= 7 && argv[3][0] != '-') {
        st.W = strtoll(argv[3], 0, 10); st.c = strtoll(argv[4], 0, 10);
        st.B = strtoll(argv[5], 0, 10); st.K = strtoll(argv[6], 0, 10); ai = 7;
    }
    if (N0 == 0 && (st.W || st.c || st.B || st.K)) { fprintf(stderr, "bad init\n"); return 1; }
    int logL = 16; const char *ckf = 0, *outf = 0;
    for (; ai < argc; ai++) {
        if (!strcmp(argv[ai], "-L")) logL = atoi(argv[++ai]);
        else if (!strcmp(argv[ai], "-k")) ckf = argv[++ai];
        else if (!strcmp(argv[ai], "-o")) outf = argv[++ai];
    }
    if (N1 > 200000000000ULL || N1 <= N0) { fprintf(stderr, "need N0 < N1 <= 2e11\n"); return 1; }
    FILE *out = outf ? fopen(outf, "w") : stdout;
    uint64_t *ck = 0; size_t nck = 0, ick = 0;
    if (ckf) {
        FILE *f = fopen(ckf, "r"); if (!f) { perror(ckf); return 1; }
        size_t cp = 1024; ck = malloc(cp * 8); unsigned long long x;
        while (fscanf(f, "%llu", &x) == 1) { if (nck == cp) { cp *= 2; ck = realloc(ck, cp * 8); } ck[nck++] = x; }
        fclose(f);
        for (size_t i = 1; i < nck; i++) if (ck[i] <= ck[i - 1]) { fprintf(stderr, "checkpoints must increase\n"); return 1; }
        while (ick < nck && ck[ick] <= N0) ick++;
    }
    // small primes up to P, P*P > 2*N1
    uint64_t P = (uint64_t)sqrt((double)(2 * N1));
    while (P * P <= 2 * N1) P++;
    char *comp = calloc(P + 1, 1);
    for (uint64_t i = 2; i * i <= P; i++) if (!comp[i]) for (uint64_t j = i * i; j <= P; j += i) comp[j] = 1;
    const uint64_t L = (uint64_t)1 << logL;
    const uint64_t start = N0 + 1;
    size_t cap = 1 << 16, np = 0; Prog *pr = malloc(cap * sizeof(Prog));
    #define FIRST(lo, r, s) ((lo) <= (r) ? (r) : (r) + (((lo) - (r) + (s) - 1) / (s)) * (s))
    #define PUSH(...) do { if (np == cap) { cap *= 2; pr = realloc(pr, cap * sizeof(Prog)); } pr[np++] = (Prog){__VA_ARGS__}; } while (0)
    for (uint64_t p = 3; p <= P; p += 2) {
        if (comp[p]) continue;
        int64_t F = (int64_t)(TWO60 / p);
        for (uint64_t q = p;; q *= p) {
            int base = (q == p);
            if (q <= N1) {   // m = 0 (mod q), m >= 2p
                uint64_t lo = start > 2 * p ? start : 2 * p;
                int kd = base ? 2 : 0;
                if (PLANTED_FAULT == 2 && p == 3) kd = 0;
                PUSH(q, FIRST(lo, q, q), base ? F : 0, (uint32_t)p, kd);
            }
            {                // 2m-1 = 0 (mod q) <=> m = (q+1)/2 (mod q), and t = 2m-1 >= 3p
                uint64_t r = (q + 1) / 2, lo = start > (3 * p + 1) / 2 ? start : (3 * p + 1) / 2;
                PUSH(q, FIRST(lo, r, q), base ? F : 0, (uint32_t)p, base ? 1 : 3);
            }
            if (q > (2 * N1) / p) break;
        }
    }
    free(comp);
    // split: small-step progressions (step <= L) scanned every segment; others in a bucket ring
    size_t nsmall = 0;
    for (size_t j = 0; j < np; j++) if (pr[j].step <= L) { Prog t = pr[nsmall]; pr[nsmall] = pr[j]; pr[j] = t; nsmall++; }
    uint64_t nseg = (N1 - start) / L + 1;
    uint64_t maxstep = 0; for (size_t j = nsmall; j < np; j++) if (pr[j].step > maxstep) maxstep = pr[j].step;
    uint64_t RING = (maxstep + 2 * P) / L + 3; if (RING > nseg + 1) RING = nseg + 1;
    int32_t *head = malloc(RING * sizeof(int32_t)); for (uint64_t i = 0; i < RING; i++) head[i] = -1;
    int32_t *link = malloc(np * sizeof(int32_t));
    for (size_t j = nsmall; j < np; j++) {
        uint64_t sidx = (pr[j].next - start) >> logL;
        if (pr[j].next > N1) continue;                      // never hits
        uint64_t b = sidx % RING; link[j] = head[b]; head[b] = (int32_t)j;
    }
    typedef struct { int64_t acc; uint64_t pm, pt; int64_t cnt; } Cell;   // one cache line holds two cells
    Cell *cell = aligned_alloc(64, L * sizeof(Cell));
    memset(dec, 0, sizeof dec);
    time_t t0 = time(0);
    int curdec = 0; uint64_t nextpow = 10;
    while (nextpow <= start) { nextpow *= 10; curdec++; }
    fprintf(out, "# census726 N0=%llu N1=%llu P=%llu progressions=%zu small=%zu ring=%llu L=2^%d\n",
            (unsigned long long)N0, (unsigned long long)N1, (unsigned long long)P, np, nsmall,
            (unsigned long long)RING, logL);
    for (uint64_t si = 0; si < nseg; si++) {
        uint64_t lo = start + si * L, hi = lo + L; if (hi > N1 + 1) hi = N1 + 1;
        uint64_t len = hi - lo;
        for (uint64_t i = 0; i < len; i++) cell[i] = (Cell){0, 1, 1, 0};
        for (size_t j = 0; j < nsmall; j++) {
            Prog *g = &pr[j];
            uint64_t x = g->next; if (x >= hi) continue;
            const uint64_t s = g->step, p = g->p; const int64_t F = g->F;
            switch (g->kind) {
            case 2: for (; x < hi; x += s) { Cell *e = &cell[x - lo]; e->acc -= F; e->cnt--; e->pm *= p; } break;
            case 1: for (; x < hi; x += s) { Cell *e = &cell[x - lo]; e->acc += F; e->cnt++; e->pt *= p; } break;
            case 0: for (; x < hi; x += s) cell[x - lo].pm *= p; break;
            default: for (; x < hi; x += s) cell[x - lo].pt *= p; break;
            }
            g->next = x;
        }
        {   // bucket for this segment: each entry hits exactly once here (step > L)
            uint64_t b = si % RING; int32_t j = head[b]; head[b] = -1;
            while (j >= 0) {
                int32_t nx = link[j];
                Prog *g = &pr[j];
                uint64_t i = g->next - lo;
                switch (g->kind) {
                case 2: cell[i].acc -= g->F; cell[i].cnt--; cell[i].pm *= g->p; break;
                case 1: cell[i].acc += g->F; cell[i].cnt++; cell[i].pt *= g->p; break;
                case 0: cell[i].pm *= g->p; break;
                default: cell[i].pt *= g->p; break;
                }
                g->next += g->step;
                if (g->next <= N1) {
                    uint64_t bb = ((g->next - start) >> logL) % RING;
                    link[j] = head[bb]; head[bb] = j;
                }
                j = nx;
            }
        }
        for (uint64_t i = 0; i < len; i++) {
            uint64_t m = lo + i;
            int64_t a = cell[i].acc, cc = cell[i].cnt;
            // branch-free: every quotient below is exact (operands < 2^53, divisor divides dividend)
            uint64_t prod = cell[i].pm;
            uint64_t mo = m >> __builtin_ctzll(m);
            uint64_t qm = (uint64_t)((double)mo / (double)prod);
            uint64_t Fm = TWO60 / qm;
            int mprime = (int)(m & 1) & (prod == 1) & (m > 1);       // odd prime (m = 2 handled below)
            int mbig = (qm > 1) & !mprime;                          // composite m with a prime factor > P
            st.B += mprime ? (int64_t)Fm : 0; st.K += mprime;
            a -= mbig ? (int64_t)Fm : 0; cc -= mbig;
            if (__builtin_expect(m == 2, 0)) { st.B += (int64_t)(TWO60 / 2); st.K++; }
            uint64_t t = 2 * m - 1, prt = cell[i].pt;
            uint64_t qt = (uint64_t)((double)t / (double)prt);
            uint64_t Ft = TWO60 / qt;
            int tbig = (prt != 1) & (qt > 1) & (PLANTED_FAULT != 1); // composite t with a prime factor > P
            a += tbig ? (int64_t)Ft : 0; cc += tbig;
            st.W += a; st.c += cc; st.n = m;
            if (m == nextpow) { nextpow *= 10; curdec++; }
            if (m >= 100) update(&dec[curdec], &st);
            if (ick < nck && ck[ick] == m) {
                fprintf(out, "CK %llu %lld %lld %lld %lld\n", (unsigned long long)m, (long long)st.W,
                        (long long)st.c, (long long)st.B, (long long)st.K);
                fflush(out); ick++;
            }
        }
        if ((si & 65535) == 65535)
            fprintf(stderr, "n=%llu elapsed=%lds\n", (unsigned long long)(hi - 1), (long)(time(0) - t0));
    }
    fprintf(out, "FINAL %llu %lld %lld %lld %lld\n", (unsigned long long)st.n, (long long)st.W, (long long)st.c,
            (long long)st.B, (long long)st.K);
    for (int d = 0; d < NDEC; d++) {
        Dec *D = &dec[d]; if (!D->used) continue;
        #define PS(tag, s) fprintf(out, " %s %llu %lld %lld %lld %lld", tag, (unsigned long long)(s).n, (long long)(s).W, (long long)(s).c, (long long)(s).B, (long long)(s).K)
        fprintf(out, "DEC %d count %llu", d, (unsigned long long)D->count);
        PS("minR", D->minR); PS("maxR", D->maxR); PS("minD", D->minD); PS("maxD", D->maxD);
        fprintf(out, " minR2 %llu %lld %lld", (unsigned long long)(D->h2minR ? D->minR2_n : 0), (long long)D->minR2_num, (long long)D->minR2_den);
        fprintf(out, " maxR2 %llu %lld %lld", (unsigned long long)(D->h2maxR ? D->maxR2_n : 0), (long long)D->maxR2_num, (long long)D->maxR2_den);
        fprintf(out, " minD2 %llu %lld", (unsigned long long)(D->h2minD ? D->minD2_n : 0), (long long)D->minD2_v);
        fprintf(out, " maxD2 %llu %lld", (unsigned long long)(D->h2maxD ? D->maxD2_n : 0), (long long)D->maxD2_v);
        fprintf(out, " half %llu %llu %llu one %llu %llu %llu sumD2 %.12e\n",
                (unsigned long long)D->lt_half, (unsigned long long)D->gt_half, (unsigned long long)D->amb_half,
                (unsigned long long)D->lt_one, (unsigned long long)D->gt_one, (unsigned long long)D->amb_one, D->sumD2);
    }
    fprintf(out, "# elapsed %ld s\n", (long)(time(0) - t0));
    if (outf) fclose(out);
    return 0;
}
