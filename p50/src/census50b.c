/*
 * census50b.c -- method B for the phi(n)/n census (Erdos problem #50).  Written separately from method A.
 *
 * Computes phi(n) exactly, as an integer, for every n in (lo, hi], then decides every threshold with
 * integer arithmetic only:
 *   J(n) = floor(1000*phi(n)/n) + 1,   [3 phi(n) < n],   [3 phi(n) < 2n].
 *
 * Method B:
 *   - rem[n] starts at n and ph[n] at 1.  For each prime p <= sqrt(hi), at each multiple of p,
 *     p is divided out of rem[n] completely (exact division by multiplying with p^{-1} mod 2^64,
 *     with the divisibility test x*p^{-1} <= (2^64-1)/p), and ph[n] is multiplied by (p-1) p^{e-1}.
 *     p = 2 is done with a trailing-zero count.
 *   - afterwards rem[n] is 1 or a prime q > sqrt(hi) (q^2 > hi >= n), and ph[n] *= (q - 1).
 *   - It also accumulates S = sum of phi(n) (128-bit), which can be compared with OEIS A064018
 *     (sum of phi(k), k <= 10^m) as an external check of the phi values themselves.
 *
 * Output, one line per interval (a, b] between the same cut points as method A:
 *   I a b S_hi S_lo c13 c23 h[1] ... h[1001]       (S = S_hi*2^64 + S_lo)
 *
 * usage: census50b lo hi        (0 <= lo < hi <= 4e12)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define SEG (1u << 18)
#define NB 1002

static uint32_t *pr; static size_t np;

static void sieve_primes(uint64_t lim) {
    /* odd-only Eratosthenes, independent of method A's sieve */
    uint64_t half = lim / 2 + 1;
    unsigned char *comp = calloc(half, 1);
    pr = malloc(sizeof(uint32_t) * (half + 2)); np = 0;
    if (lim >= 2) pr[np++] = 2;
    for (uint64_t i = 1; 2 * i + 1 <= lim; i++) {
        if (comp[i]) continue;
        uint64_t p = 2 * i + 1;
        pr[np++] = (uint32_t)p;
        for (uint64_t j = (p * p) / 2; 2 * j + 1 <= lim; j += p) comp[j] = 1;
    }
    free(comp);
}

static uint64_t inv64(uint64_t a) { /* a odd: Newton iteration for a^{-1} mod 2^64 */
    uint64_t x = a; /* correct to 3 bits */
    for (int i = 0; i < 6; i++) x *= 2 - a * x;
    return x;
}

static void print_u128(unsigned __int128 v, uint64_t *hi_, uint64_t *lo_) {
    *hi_ = (uint64_t)(v >> 64); *lo_ = (uint64_t)v;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s lo hi\n", argv[0]); return 2; }
    uint64_t lo = strtoull(argv[1], 0, 10), hi = strtoull(argv[2], 0, 10);
    if (!(lo < hi) || hi > 4000000000000ULL) { fprintf(stderr, "bad range\n"); return 2; }
    uint64_t sq = 1; while ((sq + 1) * (sq + 1) <= hi) sq++;
    sieve_primes(sq);

    uint64_t *inv = malloc(np * 8), *lim = malloc(np * 8), *nxt = malloc(np * 8);
    uint64_t first = lo + 1;
    for (size_t i = 0; i < np; i++) {
        uint64_t p = pr[i];
        inv[i] = (p & 1) ? inv64(p) : 0;
        lim[i] = UINT64_MAX / p;
        uint64_t m = first % p ? first + (p - first % p) : first;
        nxt[i] = m;
    }

    /* cut points: 10^k, 2*10^k, 5*10^k, multiples of 10^9, and hi (sorted, distinct) */
    static uint64_t cut[6000]; size_t nc = 0;
    for (uint64_t t = 1000000000ULL; t <= 4000000000000ULL; t += 1000000000ULL) cut[nc++] = t;
    for (uint64_t t = 10; t < 1000000000ULL; t *= 10) { cut[nc++] = t; cut[nc++] = 2 * t; cut[nc++] = 5 * t; }
    cut[nc++] = hi;
    /* insertion sort + dedupe (small list) */
    for (size_t i = 1; i < nc; i++) { uint64_t v = cut[i]; size_t j = i; while (j && cut[j - 1] > v) { cut[j] = cut[j - 1]; j--; } cut[j] = v; }
    { size_t w = 0; for (size_t i = 0; i < nc; i++) if (!w || cut[i] != cut[w - 1]) cut[w++] = cut[i]; nc = w; }
    size_t ci = 0; while (ci < nc && cut[ci] <= lo) ci++;

    uint64_t *rem = malloc(SEG * 8), *ph = malloc(SEG * 8);
    uint64_t hist[NB], c13 = 0, c23 = 0, a = lo;
    unsigned __int128 S = 0;
    memset(hist, 0, sizeof hist);

    for (uint64_t base = first; base <= hi; base += SEG) {
        uint64_t top = base + SEG - 1; if (top > hi) top = hi;
        uint32_t cnt = (uint32_t)(top - base + 1);
        for (uint32_t k = 0; k < cnt; k++) { rem[k] = base + k; ph[k] = 1; }
        /* p = 2 */
        if (np && pr[0] == 2) {
            uint64_t m = nxt[0];
            for (; m <= top; m += 2) {
                uint32_t k = (uint32_t)(m - base);
                int t = __builtin_ctzll(rem[k]);
                rem[k] >>= t; ph[k] <<= (t - 1);
            }
            nxt[0] = m;
        }
        for (size_t i = 1; i < np; i++) {
            uint64_t p = pr[i], ip = inv[i], L = lim[i], pm1 = p - 1, m = nxt[i];
            for (; m <= top; m += p) {
                uint32_t k = (uint32_t)(m - base);
                uint64_t x = rem[k] * ip, y = ph[k] * pm1;
                uint64_t z;
                while ((z = x * ip) <= L) { x = z; y *= p; }
                rem[k] = x; ph[k] = y;
            }
            nxt[i] = m;
        }
        for (uint32_t k = 0; k < cnt; k++) {
            uint64_t n = base + k, f = ph[k];
            if (rem[k] > 1) f *= rem[k] - 1;
            S += f;
            uint64_t num = 1000 * f;            /* <= 4e15 */
            uint64_t j = num / n;               /* floor(1000 phi / n) */
            hist[j + 1]++;
            c13 += (3 * f < n); c23 += (3 * f < 2 * n);
            if (n == cut[ci]) {
                uint64_t sh, sl; print_u128(S, &sh, &sl);
                printf("I %llu %llu %llu %llu %llu %llu", (unsigned long long)a, (unsigned long long)n,
                       (unsigned long long)sh, (unsigned long long)sl, (unsigned long long)c13, (unsigned long long)c23);
                for (int t = 1; t < NB; t++) printf(" %llu", (unsigned long long)hist[t]);
                printf("\n"); fflush(stdout);
                memset(hist, 0, sizeof hist); c13 = c23 = 0; S = 0; a = n; ci++;
            }
        }
    }
    return 0;
}
