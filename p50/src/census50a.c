/*
 * census50a.c -- method A for the phi(n)/n census (Erdos problem #50).
 *
 * For every n in (lo, hi] it computes the bucket J(n) = floor(1000*phi(n)/n) + 1 and the two flags
 * phi(n)/n < 1/3, phi(n)/n < 2/3.  Since phi(n) < (j/1000) n  <=>  J(n) <= j, the cumulative sums of the
 * bucket histogram give #{n : phi(n) < (j/1000) n} for every j = 1..1000 (this includes all c = k/20).
 *
 * Method A (this file):
 *   - segmented sieve; one pass per prime p <= sqrt(hi) multiplies prod[n] by p and r[n] by (1 - 1/p);
 *     one pass per prime power p^k <= hi (k >= 2) multiplies prod[n] by p.  So prod[n] is the part of n
 *     composed of primes <= sqrt(hi), and r[n] is the double product of (1 - 1/p) over those primes.
 *   - if prod[n] < n the cofactor q = n/prod[n] is a single prime > sqrt(hi) and r *= (n - prod)/n.
 *   - the bucket is read from r in double precision.  Whenever r lies within 1e-12 of a bucket boundary
 *     j/1000 or of 1/3 or 2/3, n is refactored by trial division and decided with exact integers.
 *     (The double product has relative error below 2e-15, so every other decision is exact.)
 *
 * Output: one line per interval (a, b] between consecutive cut points (powers of ten, 2*10^k, 5*10^k,
 * multiples of 10^9) that meet (lo, hi]:
 *   I a b rechecks c13 c23 h[1] ... h[1001]
 * where h[J] = #{n in (a,b] : J(n) = J}; n = 1 has J = 1001.
 *
 * usage: census50a lo hi        (0 <= lo < hi <= 4e12)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

#define SEG (1u << 18)
#define NB 1002
#define EPS 1e-9 /* in units of 1/1000, i.e. 1e-12 in r */

static uint64_t isqrt64(uint64_t x) {
    uint64_t s = (uint64_t)sqrt((double)x);
    while (s * s > x) s--;
    while ((s + 1) * (s + 1) <= x) s++;
    return s;
}

static uint32_t *primes; static size_t nprimes;

static void make_primes(uint64_t lim) {
    char *c = calloc(lim + 1, 1);
    primes = malloc(sizeof(uint32_t) * (lim / 2 + 10)); nprimes = 0;
    for (uint64_t i = 2; i <= lim; i++) {
        if (c[i]) continue;
        primes[nprimes++] = (uint32_t)i;
        for (uint64_t j = i * i; j <= lim; j += i) c[j] = 1;
    }
    free(c);
}

/* exact phi(n) by trial division (n <= hi, primes cover sqrt(hi)) */
static uint64_t phi_exact(uint64_t n) {
    uint64_t m = n, ph = 1;
    for (size_t i = 0; i < nprimes; i++) {
        uint64_t p = primes[i];
        if (p * p > m) break;
        if (m % p == 0) {
            m /= p; ph *= p - 1;
            while (m % p == 0) { m /= p; ph *= p; }
        }
    }
    if (m > 1) ph *= m - 1;
    return ph;
}

static int cmpu64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return x < y ? -1 : x > y;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s lo hi\n", argv[0]); return 2; }
    uint64_t lo = strtoull(argv[1], 0, 10), hi = strtoull(argv[2], 0, 10);
    if (!(lo < hi) || hi > 4000000000000ULL) { fprintf(stderr, "bad range\n"); return 2; }
    uint64_t sq = isqrt64(hi);
    make_primes(sq + 1);
    while (nprimes && primes[nprimes - 1] > sq) nprimes--;

    /* prime powers p^k <= hi, k >= 2 */
    size_t npk = 0, cap = 1024;
    uint64_t *pk = malloc(cap * sizeof(uint64_t)); uint32_t *pkp = malloc(cap * sizeof(uint32_t));
    for (size_t i = 0; i < nprimes; i++) {
        uint64_t p = primes[i], q = p * p;
        while (q <= hi) {
            if (npk == cap) { cap *= 2; pk = realloc(pk, cap * 8); pkp = realloc(pkp, cap * 4); }
            pk[npk] = q; pkp[npk] = (uint32_t)p; npk++;
            if (q > hi / p) break;
            q *= p;
        }
    }
    uint64_t *nx = malloc(nprimes * 8), *nxk = malloc(npk * 8);
    double *omp = malloc(nprimes * sizeof(double));
    uint64_t start = lo + 1;
    for (size_t i = 0; i < nprimes; i++) {
        uint64_t p = primes[i];
        nx[i] = ((start + p - 1) / p) * p;
        omp[i] = 1.0 - 1.0 / (double)p;
    }
    for (size_t i = 0; i < npk; i++) nxk[i] = ((start + pk[i] - 1) / pk[i]) * pk[i];

    /* cut points */
    size_t ncut = 0; uint64_t cuts[5000];
    for (uint64_t t = 10; t <= 4000000000000ULL; t *= 10) {
        cuts[ncut++] = t; cuts[ncut++] = 2 * t; cuts[ncut++] = 5 * t;
    }
    for (uint64_t t = 1000000000ULL; t <= 4000000000000ULL && ncut < 4990; t += 1000000000ULL) cuts[ncut++] = t;
    cuts[ncut++] = hi;
    qsort(cuts, ncut, 8, cmpu64);
    { size_t w = 0; for (size_t i = 0; i < ncut; i++) if (w == 0 || cuts[i] != cuts[w - 1]) cuts[w++] = cuts[i]; ncut = w; }

    uint64_t *prod = malloc(SEG * 8); double *r = malloc(SEG * sizeof(double));
    uint64_t h[NB]; uint64_t c13 = 0, c23 = 0, rech = 0;
    memset(h, 0, sizeof h);
    size_t ci = 0;
    while (ci < ncut && cuts[ci] <= lo) ci++;
    uint64_t ia = lo; /* current interval is (ia, cuts[ci]] */
    const double third = 1.0 / 3.0, twothird = 2.0 / 3.0;

    for (uint64_t s = start; s <= hi; s += SEG) {
        uint64_t e = s + SEG - 1; if (e > hi) e = hi;
        uint32_t len = (uint32_t)(e - s + 1);
        for (uint32_t k = 0; k < len; k++) { prod[k] = 1; r[k] = 1.0; }
        for (size_t i = 0; i < nprimes; i++) {
            uint64_t p = primes[i], m = nx[i];
            double f = omp[i];
            for (; m <= e; m += p) { uint32_t k = (uint32_t)(m - s); prod[k] *= p; r[k] *= f; }
            nx[i] = m;
        }
        for (size_t i = 0; i < npk; i++) {
            uint64_t q = pk[i], m = nxk[i], p = pkp[i];
            for (; m <= e; m += q) prod[m - s] *= p;
            nxk[i] = m;
        }
        for (uint32_t k = 0; k < len; k++) {
            uint64_t n = s + k;
            double x = r[k];
            if (prod[k] != n) x *= (double)(n - prod[k]) / (double)n;
            double y = x * 1000.0;
            int j = (int)y;
            int J; int l13, l23;
            if (y - j < EPS || (j + 1) - y < EPS || fabs(x - third) < 1e-12 || fabs(x - twothird) < 1e-12) {
                uint64_t ph = phi_exact(n);
                J = (int)((1000 * ph) / n) + 1;
                l13 = 3 * ph < n; l23 = 3 * ph < 2 * n;
                rech++;
            } else {
                J = j + 1; l13 = x < third; l23 = x < twothird;
            }
            h[J]++; c13 += l13; c23 += l23;
            if (n == cuts[ci]) {
                printf("I %llu %llu %llu %llu %llu", (unsigned long long)ia, (unsigned long long)n,
                       (unsigned long long)rech, (unsigned long long)c13, (unsigned long long)c23);
                for (int t = 1; t < NB; t++) printf(" %llu", (unsigned long long)h[t]);
                printf("\n"); fflush(stdout);
                memset(h, 0, sizeof h); c13 = c23 = rech = 0; ia = n; ci++;
            }
        }
    }
    return 0;
}
