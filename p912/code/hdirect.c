/*
 * hdirect.c - second, independent census of h(n) = number of distinct exponents in n!.
 *
 * Direct method, sharing nothing with h912.c beyond the definition:
 *   every exponent e_p(n!) is stored explicitly and updated by the factorisation of n
 *   (segmented trial-division sieve); a multiset of exponent values is kept, and h(n)
 *   is its number of distinct values. No isolation lemma, no prime counting.
 * Memory: about N bytes (N/2 16-bit exponents) + 256 MB.
 *
 * Usage: hdirect N OUTPREFIX     (N <= 4e9)
 * Writes OUT.summary, OUT.first_inc, OUT.first_dec, OUT.first_eq, OUT.first_val, OUT.ckpt
 * with the same formats as h912.c (attribution range [1, N]).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64;
typedef int64_t i64;

#define VBITS 26
#define VMAX (1ULL << VBITS)
#define SMALLP 65536

static uint32_t *valcount;   /* number of primes with exponent v, for 1 <= v < VMAX */
static i64 distinct = 0;
/* exponents >= VMAX (only primes < N / VMAX): tiny multiset */
static u64 bigv[64]; static u64 bigc[64]; static int nbig = 0;

static void val_add(u64 v) {
    if (v < VMAX) { if (valcount[v]++ == 0) distinct++; return; }
    for (int i = 0; i < nbig; i++) if (bigv[i] == v) { if (bigc[i]++ == 0) distinct++; return; }
    bigv[nbig] = v; bigc[nbig] = 1; nbig++; distinct++;
}
static void val_del(u64 v) {
    if (v < VMAX) { if (--valcount[v] == 0) distinct--; return; }
    for (int i = 0; i < nbig; i++) if (bigv[i] == v) {
        if (--bigc[i] == 0) { distinct--; bigv[i] = bigv[nbig - 1]; bigc[i] = bigc[nbig - 1]; nbig--; }
        return;
    }
    fprintf(stderr, "val_del: missing %llu\n", (unsigned long long)v); exit(4);
}

static u64 esmall[SMALLP];     /* exponents of primes < 65536 */
static uint16_t *elarge;       /* exponents of odd primes >= 65536, index p/2 */

static void bump(u64 p, u64 a) {
    u64 old, nw;
    if (p < SMALLP) { old = esmall[p]; nw = old + a; esmall[p] = nw; }
    else { old = elarge[p >> 1]; nw = old + a; if (nw > 65535) { fprintf(stderr, "u16 overflow\n"); exit(5); } elarge[p >> 1] = (uint16_t)nw; }
    if (old) val_del(old);
    val_add(nw);
}

static u64 isqrt_u64(u64 x) {
    u64 r = (u64)__builtin_sqrtl((long double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: hdirect N OUT\n"); return 1; }
    u64 N = strtoull(argv[1], 0, 10);
    const char *out = argv[2];
    clock_t t0 = clock();
    valcount = calloc(VMAX, sizeof(uint32_t));
    elarge = calloc(N / 2 + 2, sizeof(uint16_t));
    u64 R = isqrt_u64(N) + 1;
    char *c = calloc(R + 1, 1);
    uint32_t *bp = malloc(sizeof(uint32_t) * (R + 1)); u64 nbp = 0;
    for (u64 i = 2; i <= R; i++) { if (c[i]) continue; bp[nbp++] = (uint32_t)i; for (u64 j = i * i; j <= R; j += i) c[j] = 1; }
    free(c);

    const u64 S = 1u << 18, F = 12;
    u64 *rem = malloc(S * 8);
    uint32_t *fp = malloc(S * F * 4); uint8_t *fa = malloc(S * F); uint8_t *nf = malloc(S);

    char fn[1024];
    snprintf(fn, sizeof fn, "%s.ckpt", out); FILE *fck = fopen(fn, "w");
    const u64 MAXL = 1u << 20;
    u64 *f_inc = calloc(MAXL, 8), *f_dec = calloc(MAXL, 8), *f_eq = calloc(MAXL, 8);
    u64 maxv = 4 * R + 1000; u64 *f_val = calloc(maxv, 8);
    f_val[0] = 1; /* h(1) = 0 */
    i64 hprev = 0;
    u64 cs_inc = 1, cs_dec = 1, cs_eq = 1;
    u64 n_up = 0, n_down = 0, n_zero = 0, n_bad = 0;
    unsigned __int128 sum_h = 0; u64 fp_hn = 0, fp_h2 = 0;
    u64 next_ck = 100000000ULL;

    for (u64 lo = 2; lo <= N; lo += S) {
        u64 hi = lo + S; if (hi > N + 1) hi = N + 1;
        u64 len = hi - lo;
        for (u64 j = 0; j < len; j++) { rem[j] = lo + j; nf[j] = 0; }
        for (u64 t = 0; t < nbp; t++) {
            u64 p = bp[t];
            if (p * p > hi - 1) break;
            u64 st = (lo + p - 1) / p * p;
            for (u64 j = st - lo; j < len; j += p) {
                u64 r = rem[j], a = 0;
                do { r /= p; a++; } while (r % p == 0);
                rem[j] = r;
                fp[j * F + nf[j]] = (uint32_t)p; fa[j * F + nf[j]] = (uint8_t)a; nf[j]++;
            }
        }
        for (u64 j = 0; j < len; j++) {
            u64 m = lo + j;
            for (u64 i = 0; i < nf[j]; i++) bump(fp[j * F + i], fa[j * F + i]);
            if (rem[j] > 1) bump(rem[j], 1);
            i64 h = distinct, d = h - hprev;
            if (d == 1) n_up++; else if (d == -1) n_down++; else if (d == 0) n_zero++; else n_bad++;
            if (d != 1) { u64 L = m - cs_inc; if (L < MAXL && !f_inc[L]) f_inc[L] = cs_inc; cs_inc = m; }
            if (d != -1) { u64 L = m - cs_dec; if (L < MAXL && !f_dec[L]) f_dec[L] = cs_dec; cs_dec = m; }
            if (d != 0) { u64 L = m - cs_eq; if (L < MAXL && !f_eq[L]) f_eq[L] = cs_eq; cs_eq = m; }
            sum_h += (u64)h; fp_hn += (u64)h * m; fp_h2 += (u64)h * (u64)h;
            if ((u64)h < maxv && !f_val[h]) f_val[h] = m;
            if (m == next_ck) { fprintf(fck, "%llu %lld\n", (unsigned long long)m, (long long)h); next_ck += 100000000ULL; }
            hprev = h;
        }
    }
    double t_all = (double)(clock() - t0) / CLOCKS_PER_SEC;
    FILE *f;
    snprintf(fn, sizeof fn, "%s.first_inc", out); f = fopen(fn, "w");
    for (u64 L = 1; L < MAXL; L++) if (f_inc[L]) fprintf(f, "%llu %llu\n", (unsigned long long)L, (unsigned long long)f_inc[L]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.first_dec", out); f = fopen(fn, "w");
    for (u64 L = 1; L < MAXL; L++) if (f_dec[L]) fprintf(f, "%llu %llu\n", (unsigned long long)L, (unsigned long long)f_dec[L]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.first_eq", out); f = fopen(fn, "w");
    for (u64 L = 1; L < MAXL; L++) if (f_eq[L]) fprintf(f, "%llu %llu\n", (unsigned long long)L, (unsigned long long)f_eq[L]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.first_val", out); f = fopen(fn, "w");
    for (u64 v = 0; v < maxv; v++) if (f_val[v]) fprintf(f, "%llu %llu\n", (unsigned long long)v, (unsigned long long)f_val[v]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.summary", out); f = fopen(fn, "w");
    fprintf(f, "N=%llu\nh_end=%lld\nup=%llu\ndown=%llu\nzero=%llu\nbad_steps=%llu\n", (unsigned long long)N, (long long)hprev,
            (unsigned long long)n_up, (unsigned long long)n_down, (unsigned long long)n_zero, (unsigned long long)n_bad);
    fprintf(f, "sum_h_hi=%llu\nsum_h_lo=%llu\n", (unsigned long long)(sum_h >> 64), (unsigned long long)(u64)sum_h);
    fprintf(f, "fp_hn=%016llx\nfp_h2=%016llx\n", (unsigned long long)fp_hn, (unsigned long long)fp_h2);
    fprintf(f, "t_total=%.2f\n", t_all);
    fclose(f); fclose(fck);
    return n_bad ? 3 : 0;
}
