/*
 * loschian_sieve.c -- exact count of Loschian numbers (integers m >= 1 of the form a^2+ab+b^2)
 * up to X, by a segmented sieve.  Erdos #604 explicit package (p604g).
 *
 * m is Loschian iff every prime p == 2 (mod 3) divides m to an even power.
 * Sieve: mark "bad" every m with v_p(m) odd for some prime p == 2 (mod 3), p <= sqrt(X).
 * A number m <= X has at most one prime factor q > sqrt(X), to the first power.  If m is not
 * marked bad, write m' = m / 3^{v_3(m)}; then m' == q (mod 3) if such q exists and m' == 1 otherwise
 * (the 1-mod-3 primes contribute 1, the small 2-mod-3 primes appear to even powers).
 * So: m Loschian  <=>  not bad  and  m' == 1 (mod 3).
 *
 * Output (text):
 *   header lines starting with '#'
 *   "C <x> <B(x)>" checkpoint lines for x = k*STEP (k >= 1) and x = X
 *   "J <value>"   upper bound for J(X) = sum_{1<=m<=X} f(m) log(X/m)/log X (the m = 1 term is 1;
 *                 exact per m in sub-blocks starting at or below SMALLX, blockwise upper bound
 *                 beyond (each sub-block is treated one way only); rounded up, +2 slack)
 *   "MU <lo> <hi>" lower/upper bounds for mu(X) = sum_{m<=X} f(m)/m (blockwise)
 *   "T1 <worst>"  max over x in [2,X] of B(x) sqrt(log x)/x, attained data (blockwise upper bound)
 * Optionally (argv[3] = small limit S): writes every Loschian m <= S, one per line, to the file
 * given as argv[4].
 *
 * usage: loschian_sieve X STEP [S smallfile]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define SEG (1u << 24)
#define SUB 4096u
#define SMALLX 100000000ULL

static uint32_t *pr2; static size_t npr2;

static void small_primes(uint64_t lim) {
    char *c = calloc(lim + 1, 1);
    pr2 = malloc(sizeof(uint32_t) * (lim / 2 + 10)); npr2 = 0;
    for (uint64_t i = 2; i <= lim; i++) {
        if (c[i]) continue;
        if (i % 3 == 2) pr2[npr2++] = (uint32_t)i;
        for (uint64_t j = i * i; j <= lim; j += i) c[j] = 1;
    }
    free(c);
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s X STEP [S smallfile]\n", argv[0]); return 1; }
    uint64_t X = strtoull(argv[1], 0, 10), STEP = strtoull(argv[2], 0, 10);
    uint64_t S = 0; FILE *sf = NULL;
    if (argc >= 5) { S = strtoull(argv[3], 0, 10); sf = fopen(argv[4], "w"); }
    uint64_t r = (uint64_t)sqrtl((long double)X); while (r * r > X) r--; while ((r + 1) * (r + 1) <= X) r++;
    small_primes(r);
    unsigned char *bad = malloc(SEG);
    double LX = log((double)X);
    uint64_t B = 0;               /* B(m-1) running */
    double Jsum = 0.0, Jc = 0.0;  /* Kahan */
    double mulo = 0.0, muhi = 0.0, mus = 0.0, mc = 0.0;
    double t1 = 0.0; uint64_t t1x = 0;
    uint64_t nextcp = STEP;
    printf("# loschian_sieve X=%llu STEP=%llu primes2mod3<=%llu: %zu\n", (unsigned long long)X,
           (unsigned long long)STEP, (unsigned long long)r, npr2);
    for (uint64_t lo = 1; lo <= X; lo += SEG) {
        uint64_t hi = lo + SEG; if (hi > X + 1) hi = X + 1;   /* segment [lo, hi) */
        uint32_t len = (uint32_t)(hi - lo);
        memset(bad, 0, len);
        for (size_t i = 0; i < npr2; i++) {
            uint64_t p = pr2[i];
            uint64_t P = p; int k = 1;
            while (P < hi) {
                if (k & 1) {
                    uint64_t m = (lo + P - 1) / P;           /* first multiple index */
                    uint64_t rm = m % p;
                    for (uint64_t v = m * P; v < hi; v += P) {
                        if (rm) bad[v - lo] = 1;
                        if (++rm == p) rm = 0;
                    }
                }
                if (P > (hi - 1) / p) break;
                P *= p; k++;
            }
        }
        /* classify and accumulate per sub-block */
        uint64_t m = lo;
        uint32_t r3 = (uint32_t)(lo % 3);
        while (m < hi) {
            uint64_t sbhi = m + SUB; if (sbhi > hi) sbhi = hi;
            uint64_t cnt = 0; uint64_t sblo = m;
            for (; m < sbhi; m++) {
                int ok = 0;
                if (!bad[m - lo]) {
                    uint64_t t = m;
                    if (r3 == 0) { do t /= 3; while (t % 3 == 0); ok = (t % 3 == 1); }
                    else ok = (r3 == 1);
                }
                if (ok) {
                    cnt++;
                    if (sblo <= SMALLX) {   /* exact per-m accumulation: whole sub-blocks starting <= SMALLX */
                        double y1 = log((double)X / (double)m) / LX - Jc; double t2 = Jsum + y1; Jc = (t2 - Jsum) - y1; Jsum = t2;
                        double y2 = 1.0 / (double)m - mc; double t3 = mus + y2; mc = (t3 - mus) - y2; mus = t3;
                    }
                    if (sf && m <= S) fprintf(sf, "%llu\n", (unsigned long long)m);
                    if (sblo <= SMALLX && m >= 2) {
                        /* exact check at jump points for small m: B(m) sqrt(log m)/m */
                        double v = (double)(B + cnt) * sqrt(log((double)m)) / (double)m;
                        if (v > t1) { t1 = v; t1x = m; }
                    }
                }
                if (++r3 == 3) r3 = 0;
                if (m == nextcp) {
                    printf("C %llu %llu\n", (unsigned long long)m, (unsigned long long)(B + cnt));
                    nextcp += STEP;
                }
            }
            /* block [sblo, sbhi): f(m) for m in block, cnt of them */
            if (cnt && sblo > SMALLX) {
                double lw = log((double)X / (double)sblo) / LX;   /* upper bound for log(X/m)/log X */
                double y = (double)cnt * lw * (1.0 + 1e-15) - Jc; double tt = Jsum + y; Jc = (tt - Jsum) - y; Jsum = tt;
                mulo += (double)cnt / (double)(sbhi - 1);
                muhi += (double)cnt / (double)sblo;
                if (sblo > SMALLX) {
                    /* B(x) <= B(sbhi-1) for x < sbhi; x/sqrt(log x) >= sblo/sqrt(log sblo) */
                    double v = (double)(B + cnt) * sqrt(log((double)sblo)) / (double)sblo;
                    if (v > t1) { t1 = v; t1x = sblo; }
                }
            }
            B += cnt;
        }
    }
    printf("C %llu %llu\n", (unsigned long long)X, (unsigned long long)B);
    printf("J %.12e\n", Jsum + 1.0e-6 * Jsum + 2.0);
    printf("MU %.12e %.12e\n", (mus + mulo) * (1 - 1e-12), (mus + muhi) * (1 + 1e-12));
    printf("T1 %.12f %llu\n", t1, (unsigned long long)t1x);
    if (sf) fclose(sf);
    return 0;
}
