/*
 * scanA.c -- Erdos #933 record search, implementation A.
 *
 * f(n) = 2^k 3^l / (n ln n), where 2^k || n(n+1) and 3^l || n(n+1).
 *
 * For every l in [l_lo, l_hi] (clipped to [0, L], 3^L <= X+1 < 3^(L+1)) this program
 * forms W_l = 3^(-l) mod 2^(K+1)  (2^K <= X+1 < 2^(K+1)), X = 10^D, and lists every
 * maximal run of equal bits [a, b] of W_l with length b-a+1 >= t0 and b < K.
 * Such a run gives the least element n of a split CRT class with k = b+1:
 *   zero run (case A): 2^k | n, 3^l | n+1, n = s*3^l - 1,  s = W_l mod 2^a
 *   one  run (case B): 3^l | n, 2^k | n+1, n = s*3^l,      s = 2^a - (W_l mod 2^a)
 * and v2 (resp. v2 of n+1) is exactly k because bit k of W_l differs from the run.
 * A candidate is printed when its approximate f is >= fmin and 3 does not divide s
 * (so l is the exact 3-adic valuation; the same n also occurs at smaller l with
 * a smaller value, and those duplicates are dropped).
 *
 * Arithmetic: l runs DOWNWARD, W_{l-1} = 3 * W_l mod 2^(K+1) (GMP mpn_mul_1);
 * the start W_{l_hi} = inv3^{l_hi} mod 2^(K+1) by mpz_powm.
 * Run filter: a run of length >= 2w-1 contains an aligned w-bit lane of equal bits.
 *
 * Output lines:  l k case a len log10n log10f
 *
 * Build: cc -O3 -o scanA scanA.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
 * Usage: scanA D t0 l_lo l_hi fmin out.txt
 */
#include <gmp.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64;

static long K_glob;   /* highest usable bit index */
static long M_glob;   /* limbs */
static u64 *W;



/* lowest a <= pos with bits [a..pos] all equal to v */
static long run_bottom(long pos, int v) {
    long i = pos >> 6;
    int off = (int)(pos & 63);
    u64 d = W[i] ^ (v ? ~(u64)0 : 0);          /* bits != v are 1 */
    u64 below = off ? (d & ((((u64)1) << off) - 1)) : 0;
    if (below) return (i << 6) + (63 - __builtin_clzll(below)) + 1;
    for (i = i - 1; i >= 0; i--) {
        d = W[i] ^ (v ? ~(u64)0 : 0);
        if (d) return (i << 6) + (63 - __builtin_clzll(d)) + 1;
    }
    return 0;
}

/* highest b >= pos with bits [pos..b] all equal to v, clipped to K */
static long run_top(long pos, int v) {
    long i = pos >> 6;
    int off = (int)(pos & 63);
    u64 d = W[i] ^ (v ? ~(u64)0 : 0);
    u64 above = (off == 63) ? 0 : (d & ~((((u64)2) << off) - 1));
    long b;
    if (above) { b = (i << 6) + __builtin_ctzll(above) - 1; return b > K_glob ? K_glob : b; }
    for (i = i + 1; i < M_glob; i++) {
        d = W[i] ^ (v ? ~(u64)0 : 0);
        if (d) { b = (i << 6) + __builtin_ctzll(d) - 1; return b > K_glob ? K_glob : b; }
    }
    return K_glob;
}

/* 64-bit window: bits [a-64, a-1] of W (a >= 64) */
static u64 window_below(long a) {
    long lo = a - 64;
    long i = lo >> 6;
    int off = (int)(lo & 63);
    if (off == 0) return W[i];
    return (W[i] >> off) | (W[i + 1] << (64 - off));
}

/* (W mod 2^a) mod 3 ; 2^64 = 1 mod 3 */
static int low_mod3(long a) {
    long full = a >> 6;
    int rem = (int)(a & 63);
    unsigned __int128 acc = 0;
    for (long i = 0; i < full; i++) acc += W[i] % 3;
    if (rem) acc += (W[full] & ((((u64)1) << rem) - 1)) % 3;
    return (int)(acc % 3);
}

int main(int argc, char **argv) {
    if (argc != 7) {
        fprintf(stderr, "usage: %s D t0 l_lo l_hi fmin out.txt\n", argv[0]);
        return 2;
    }
    long D = atol(argv[1]);
    int t0 = atoi(argv[2]);
    long l_lo = atol(argv[3]), l_hi = atol(argv[4]);
    double fmin = atof(argv[5]);
    FILE *out = fopen(argv[6], "w");
    if (!out) { perror("out"); return 2; }
    if (t0 < 15) { fprintf(stderr, "t0 must be >= 15\n"); return 2; }

    /* X = 10^D, K, L exactly */
    mpz_t X1, t, mod, inv3, w;
    mpz_inits(X1, t, mod, inv3, w, NULL);
    mpz_ui_pow_ui(X1, 10, (unsigned long)D);
    mpz_add_ui(X1, X1, 1);
    long K = (long)mpz_sizeinbase(X1, 2) - 1;           /* 2^K <= X+1 < 2^(K+1) */
    long L = (long)floor((double)D * log(10.0) / log(3.0));
    mpz_ui_pow_ui(t, 3, (unsigned long)L);
    while (mpz_cmp(t, X1) > 0) { L--; mpz_divexact_ui(t, t, 3); }
    for (;;) { mpz_mul_ui(t, t, 3); if (mpz_cmp(t, X1) > 0) break; L++; }
    if (l_lo < 0) l_lo = 0;
    if (l_hi > L) l_hi = L;
    K_glob = K;
    long nbits = K + 1;
    long M = (nbits + 63) / 64;
    M_glob = M;
    u64 topmask = (nbits % 64) ? ((((u64)1) << (nbits % 64)) - 1) : ~(u64)0;

    /* W_{l_hi} = inv3^{l_hi} mod 2^(K+1) */
    mpz_set_ui(mod, 1);
    mpz_mul_2exp(mod, mod, (mp_bitcnt_t)nbits);
    if (!mpz_invert(inv3, (mpz_set_ui(t, 3), t), mod)) { fprintf(stderr, "no inverse\n"); return 3; }
    mpz_powm_ui(w, inv3, (unsigned long)l_hi, mod);
    W = (u64 *)calloc((size_t)M + 1, sizeof(u64));
    {
        size_t cnt = 0;
        mpz_export(W, &cnt, -1, sizeof(u64), 0, 0, w);
        if ((long)cnt > M) { fprintf(stderr, "export size\n"); return 3; }
    }
    fprintf(out, "# scanA D=%ld K=%ld L=%ld t0=%d l=[%ld,%ld] fmin=%.6g\n", D, K, L, t0, l_lo, l_hi, fmin);

    int lw = (t0 >= 31) ? 16 : 8;
    u64 ONES = (lw == 16) ? 0x0001000100010001ULL : 0x0101010101010101ULL;
    u64 HIGHS = ONES << (lw - 1);
    u64 lanemask = (((u64)1) << lw) - 1;
    int lanes = 64 / lw;
    const double LOG10_2 = 0.30102999566398119521, LOG10_3 = 0.47712125471966243730;
    const double LN10 = 2.30258509299404568402;
    double log10fmin = log10(fmin) - 0.02;

    long runs_seen = 0, printed = 0;
    clock_t c0 = clock();
    for (long l = l_hi; l >= l_lo; l--) {
        long last_b = -1;
        for (long i = 0; i < M; i++) {
            u64 x = W[i];
            u64 nx = ~x;
            if (!(((x - ONES) & ~x & HIGHS) | ((nx - ONES) & ~nx & HIGHS))) continue;
            for (int j = 0; j < lanes; j++) {
                long pos = (i << 6) + (long)j * lw;
                if (pos > K) break;
                if (pos <= last_b) continue;
                u64 lane = (x >> (j * lw)) & lanemask;
                if (lane != 0 && lane != lanemask) continue;
                int v = lane ? 1 : 0;
                long a = run_bottom(pos, v);
                long b = run_top(pos, v);
                last_b = b;
                long len = b - a + 1;
                if (len < t0) continue;
                runs_seen++;
                if (b >= K) continue;              /* k = b+1 would exceed K */
                long k = b + 1;
                double log2s;                       /* log2 of s */
                int smod3;
                if (v == 0) {                       /* case A: s = W mod 2^a, bit a-1 = 1 */
                    if (a == 0) { fprintf(stderr, "even W at l=%ld\n", l); return 4; }
                    if (a < 64) log2s = log2((double)(W[0] & ((((u64)1) << a) - 1)));
                    else log2s = log2((double)window_below(a)) + (double)(a - 64);
                } else {                            /* case B: s = 2^a - (W mod 2^a), bit a-1 = 0 */
                    if (a == 0) log2s = 0.0;
                    else if (a < 64) log2s = log2((double)((((u64)1) << a) - (W[0] & ((((u64)1) << a) - 1))));
                    else log2s = log2((double)(~window_below(a)) + 1.0) + (double)(a - 64);
                }
                double log10n = log2s * LOG10_2 + (double)l * LOG10_3;
                if (log10n < 0.30) continue;        /* n < 2 */
                if (log10n > (double)D + 1e-9) continue; /* n > X */
                double lnn = log10n * LN10;
                double log10f = ((double)k - log2s) * LOG10_2 - log10(lnn);
                if (log10f < log10fmin) continue;
                if (v == 0) smod3 = (a == 0) ? 1 : low_mod3(a);
                else {
                    int pa = (a % 2 == 0) ? 1 : 2;  /* 2^a mod 3 */
                    smod3 = (a == 0) ? 1 : ((pa - low_mod3(a)) % 3 + 3) % 3;
                }
                if (smod3 == 0) continue;           /* l not exact: duplicate of a larger l */
                fprintf(out, "%ld %ld %c %ld %ld %.12f %.12f%s\n", l, k, v ? 'B' : 'A', a, len,
                        log10n, log10f, (log10n > (double)D - 1e-6) ? " EDGE" : "");
                printed++;
            }
        }
        if (l > l_lo) {
            mpn_mul_1((mp_limb_t *)W, (const mp_limb_t *)W, (mp_size_t)M, 3);
            W[M - 1] &= topmask;
        }
    }
    double secs = (double)(clock() - c0) / CLOCKS_PER_SEC;
    fprintf(out, "# done runs>=t0:%ld printed:%ld cpu_s:%.1f\n", runs_seen, printed, secs);
    fclose(out);
    fprintf(stderr, "scanA D=%ld l=[%ld,%ld] runs>=t0 %ld printed %ld cpu %.1fs\n", D, l_lo, l_hi,
            runs_seen, printed, secs);
    return 0;
}
