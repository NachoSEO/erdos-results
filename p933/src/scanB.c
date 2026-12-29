/*
 * scanB.c -- Erdos #933 record search, implementation B (written separately from scanA.c).
 *
 * Same output contract as scanA (one line per maximal run of equal bits of
 * W_l = 3^(-l) mod 2^(K+1) with length >= t0, top bit b < K, approximate f >= fmin and
 * 3 not dividing s), but computed differently:
 *   - l runs UPWARD: W_{l+1} = W_l / 3 in the 2-adic integers (Hensel division,
 *     limb by limb from the least significant end), no GMP in the loop;
 *   - several l-streams are interleaved in one loop to hide the carry latency;
 *   - starting values W_{l0} = (3^{l0})^(-1) mod 2^(K+1) via mpz_ui_pow_ui + mpz_invert;
 *   - runs are found from the transition word y_i = bit_i XOR bit_{i+1}:
 *     a maximal run [a,b] is a gap between consecutive transitions, and a run of
 *     length >= 32 leaves >= 31 consecutive zero bits in y, which contain an aligned
 *     zero 16-bit lane of y (for t0 >= 32; 8-bit lanes for 16 <= t0 < 32).
 *
 * Output lines:  l k case a len log10n log10f
 * Build: cc -O3 -o scanB scanB.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
 * Usage: scanB D t0 l_lo l_hi fmin streams out.txt
 */
#include <gmp.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64;
#define INV3 0xAAAAAAAAAAAAAAABULL   /* 3 * INV3 = 1 mod 2^64 */
#define TH1 0x5555555555555556ULL    /* 3q >= 2^64   iff q >= TH1 */
#define TH2 0xAAAAAAAAAAAAAAABULL    /* 3q >= 2^65   iff q >= TH2 */

static long NB;       /* number of valid bits = K+1 */
static long NL;       /* limbs */
static long KK;

/* transition word for limb i: bit j set iff bit(64i+j) != bit(64i+j+1), restricted to valid pairs */
static inline u64 trans(const u64 *w, long i) {
    u64 nxt = (i + 1 < NL) ? w[i + 1] : 0;
    u64 y = w[i] ^ ((w[i] >> 1) | (nxt << 63));
    return y;
}

/* highest transition index < p (or -1) ; transitions are positions j with bit j != bit j+1 */
static long prev_trans(const u64 *w, long p) {
    if (p <= 0) return -1;
    long q = p - 1;
    long i = q >> 6;
    int off = (int)(q & 63);
    u64 y = trans(w, i);
    u64 m = (off == 63) ? y : (y & ((((u64)2) << off) - 1));
    if (m) return (i << 6) + 63 - __builtin_clzll(m);
    for (i--; i >= 0; i--) {
        y = trans(w, i);
        if (y) return (i << 6) + 63 - __builtin_clzll(y);
    }
    return -1;
}

/* lowest transition index >= p, or KK if none below KK (bit KK is the last valid bit) */
static long next_trans(const u64 *w, long p) {
    long i = p >> 6;
    int off = (int)(p & 63);
    u64 y = trans(w, i) & (~(u64)0 << off);
    for (;;) {
        if (y) {
            long t = (i << 6) + __builtin_ctzll(y);
            return t < KK ? t : KK;
        }
        i++;
        if (i >= NL) return KK;
        y = trans(w, i);
    }
}

static int bitv(const u64 *w, long p) { return (int)((w[p >> 6] >> (p & 63)) & 1); }

/* value of bits [lo, lo+63] (bits past the end read as 0) */
static u64 bits64(const u64 *w, long lo) {
    long i = lo >> 6;
    int off = (int)(lo & 63);
    u64 r = w[i] >> off;
    if (off && i + 1 < NL) r |= w[i + 1] << (64 - off);
    return r;
}

/* (w mod 2^a) mod 3, computed with 32-bit halves (2^32 = 1 mod 3) */
static int lowmod3(const u64 *w, long a) {
    u64 acc = 0;
    long full = a >> 6;
    for (long i = 0; i < full; i++) {
        acc += (w[i] & 0xffffffffULL) + (w[i] >> 32);
        if (acc >> 60) acc %= 3;
    }
    int r = (int)(a & 63);
    if (r) {
        u64 x = w[full] & ((((u64)1) << r) - 1);
        acc += (x & 0xffffffffULL) + (x >> 32);
    }
    return (int)(acc % 3);
}

typedef struct { long l_cur, l_end; u64 *w; } stream_t;

int main(int argc, char **argv) {
    if (argc != 8) { fprintf(stderr, "usage: %s D t0 l_lo l_hi fmin streams out.txt\n", argv[0]); return 2; }
    long D = atol(argv[1]);
    int t0 = atoi(argv[2]);
    long l_lo = atol(argv[3]), l_hi = atol(argv[4]);
    double fmin = atof(argv[5]);
    int S = atoi(argv[6]);
    FILE *out = fopen(argv[7], "w");
    if (!out || S < 1 || S > 8 || t0 < 16) { fprintf(stderr, "bad args\n"); return 2; }

    mpz_t X1, p3, md, z;
    mpz_inits(X1, p3, md, z, NULL);
    mpz_ui_pow_ui(X1, 10, (unsigned long)D);
    mpz_add_ui(X1, X1, 1);
    KK = (long)mpz_sizeinbase(X1, 2) - 1;
    /* L by repeated multiplication check around the float estimate */
    long L = (long)(D * 2.0959032742893846) - 2;   /* log(10)/log(3) */
    if (L < 0) L = 0;
    mpz_ui_pow_ui(p3, 3, (unsigned long)L);
    while (mpz_cmp(p3, X1) > 0) { mpz_divexact_ui(p3, p3, 3); L--; }
    mpz_mul_ui(z, p3, 3);
    while (mpz_cmp(z, X1) <= 0) { L++; mpz_mul_ui(z, z, 3); }
    if (l_lo < 0) l_lo = 0;
    if (l_hi > L) l_hi = L;
    NB = KK + 1;
    NL = (NB + 63) / 64;
    u64 top = (NB & 63) ? ((((u64)1) << (NB & 63)) - 1) : ~(u64)0;
    mpz_set_ui(md, 1);
    mpz_mul_2exp(md, md, (mp_bitcnt_t)NB);

    long total = l_hi - l_lo + 1;
    if (total < S) S = (int)(total > 0 ? total : 1);
    stream_t st[8];
    long per = (total + S - 1) / S;
    for (int j = 0; j < S; j++) {
        st[j].l_cur = l_lo + j * per;
        st[j].l_end = l_lo + (j + 1) * per - 1;
        if (st[j].l_end > l_hi) st[j].l_end = l_hi;
        st[j].w = (u64 *)calloc((size_t)NL + 1, sizeof(u64));
        mpz_ui_pow_ui(p3, 3, (unsigned long)st[j].l_cur);
        if (!mpz_invert(z, p3, md)) { fprintf(stderr, "invert failed\n"); return 3; }
        size_t cnt = 0;
        mpz_export(st[j].w, &cnt, -1, 8, 0, 0, z);
    }
    fprintf(out, "# scanB D=%ld K=%ld L=%ld t0=%d l=[%ld,%ld] fmin=%.6g streams=%d\n", D, KK, L, t0, l_lo, l_hi, fmin, S);

    int lw = (t0 >= 32) ? 16 : 8;
    u64 ONES = (lw == 16) ? 0x0001000100010001ULL : 0x0101010101010101ULL;
    u64 HIGHS = ONES << (lw - 1);
    double lf0 = log10(fmin) - 0.02;
    long nruns = 0, nout = 0;
    clock_t c0 = clock();

    for (;;) {
        int active = 0;
        for (int j = 0; j < S; j++) if (st[j].l_cur <= st[j].l_end) active++;
        if (!active) break;
        /* scan every active stream at its current l */
        for (int j = 0; j < S; j++) {
            if (st[j].l_cur > st[j].l_end) continue;
            const u64 *w = st[j].w;
            long l = st[j].l_cur;
            long done_to = -1;   /* runs ending at or below this index already handled */
            for (long i = 0; i < NL; i++) {
                u64 y = trans(w, i);
                if (i == NL - 1) {   /* transitions at or above KK are not pairs of valid bits */
                    long rem = KK - (i << 6);   /* index of bit KK inside limb */
                    if (rem < 63) y &= ((((u64)1) << (rem)) - 1);
                    /* also force a transition at KK so the scan stops there */
                    y |= ((u64)1) << (rem < 64 ? rem : 63);
                }
                if (!((y - ONES) & ~y & HIGHS)) continue;
                for (int q = 0; q < 64 / lw; q++) {
                    long p = (i << 6) + (long)q * lw;
                    if (p <= done_to) continue;
                    u64 lane = (y >> (q * lw)) & ((((u64)1) << lw) - 1);
                    if (lane) continue;
                    if (p > KK) break;
                    long tb = prev_trans(w, p);     /* run starts at tb+1 */
                    long te = next_trans(w, p);     /* run ends at te (bit te != bit te+1) */
                    long a = tb + 1, b = te;
                    done_to = b;
                    long len = b - a + 1;
                    if (len < t0) continue;
                    nruns++;
                    if (b >= KK) continue;
                    int v = bitv(w, a);
                    long k = b + 1;
                    double l2s;
                    if (v == 0) {
                        if (a == 0) { fprintf(stderr, "W even\n"); return 4; }
                        if (a <= 64) l2s = log2((double)(bits64(w, 0) & (a == 64 ? ~(u64)0 : ((((u64)1) << a) - 1))));
                        else l2s = log2((double)bits64(w, a - 64)) + (double)(a - 64);
                    } else {
                        if (a == 0) l2s = 0.0;
                        else if (a < 64) l2s = log2((double)((((u64)1) << a) - (bits64(w, 0) & ((((u64)1) << a) - 1))));
                        else l2s = log2(18446744073709551616.0 - (double)bits64(w, a - 64)) + (double)(a - 64);
                    }
                    double lgn = (l2s + (double)l * 1.5849625007211561815) * 0.30102999566398119521;
                    if (lgn < 0.30) continue;
                    if (lgn > (double)D + 1e-9) continue;
                    double lgf = ((double)k - l2s) * 0.30102999566398119521 - log10(lgn * 2.30258509299404568402);
                    if (lgf < lf0) continue;
                    int m3;
                    if (v == 0) m3 = lowmod3(w, a);
                    else { int pa = (a & 1) ? 2 : 1; m3 = (a == 0) ? 1 : (pa + 3 - lowmod3(w, a)) % 3; }
                    if (m3 == 0) continue;
                    fprintf(out, "%ld %ld %c %ld %ld %.12f %.12f%s\n", l, k, v ? 'B' : 'A', a, len, lgn, lgf,
                            (lgn > (double)D - 1e-6) ? " EDGE" : "");
                    nout++;
                }
            }
        }
        /* advance: Hensel division by 3 of every active stream, interleaved limb by limb */
        u64 c[8] = {0};
        int act[8];
        int na = 0;
        for (int j = 0; j < S; j++) if (st[j].l_cur < st[j].l_end) act[na++] = j;
        for (long i = 0; i < NL; i++) {
            for (int u = 0; u < na; u++) {
                u64 *w = st[act[u]].w;
                u64 s = w[i];
                u64 t = s - c[u];
                u64 brw = (s < c[u]);
                u64 q = t * INV3;
                c[u] = (q >= TH1) + (q >= TH2) + brw;
                w[i] = q;
            }
        }
        for (int u = 0; u < na; u++) st[act[u]].w[NL - 1] &= top;
        for (int j = 0; j < S; j++) st[j].l_cur++;
    }
    double secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
    fprintf(out, "# done runs>=t0:%ld printed:%ld cpu_s:%.1f\n", nruns, nout, secs);
    fclose(out);
    fprintf(stderr, "scanB D=%ld l=[%ld,%ld] runs>=t0 %ld printed %ld cpu %.1fs\n", D, l_lo, l_hi, nruns, nout, secs);
    return 0;
}
