/* census.c - Erdos-Selfridge class (the "+" classification, as in OEIS A005113 and
 * Formal Conjectures Erdos1055.IsOfClass) of every prime p <= X0.
 *   class(p) = 1 if p+1 has no prime factor other than 2 and 3,
 *   class(p) = 1 + max class of the prime factors of p+1 otherwise.
 * Method: segmented sieve over n = p+1. Small primes (<= sqrt(X0+1)) are divided out
 * of n; what is left is 1 or one prime l <= n/2 < p, whose class was stored earlier.
 * Output: per-class counts and least primes (stdout), and the full list of primes of
 * class >= CMIN (file argv[3]), one "class prime" per line, increasing within the file.
 * Usage: census X0 CMIN outfile
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

static uint8_t *nib;            /* class of odd n, 4 bits, for odd n <= HALF */
static uint64_t HALF;
static inline void setcls(uint64_t n, int c) {      /* n odd */
    uint64_t i = n >> 1; if (n > HALF) return;
    if (i & 1) nib[i >> 1] = (nib[i >> 1] & 0x0F) | (uint8_t)(c << 4);
    else       nib[i >> 1] = (nib[i >> 1] & 0xF0) | (uint8_t)c;
}
static inline int getcls(uint64_t n) {
    if (n == 2) return 1;
    uint64_t i = n >> 1;
    return (i & 1) ? (nib[i >> 1] >> 4) : (nib[i >> 1] & 0x0F);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: census X0 CMIN outfile\n"); return 1; }
    uint64_t X0 = strtoull(argv[1], 0, 10);
    int CMIN = atoi(argv[2]);
    FILE *out = fopen(argv[3], "w");
    HALF = X0 / 2 + 2;
    nib = calloc(HALF / 4 + 2, 1);
    uint64_t SQ = (uint64_t)sqrt((double)(X0 + 1)) + 2;
    /* small primes by simple sieve */
    char *sm = calloc(SQ + 1, 1);
    uint32_t *sp = malloc(sizeof(uint32_t) * (SQ + 1)); int nsp = 0;
    for (uint64_t i = 2; i <= SQ; i++) if (!sm[i]) { sp[nsp++] = (uint32_t)i; for (uint64_t j = i * i; j <= SQ; j += i) sm[j] = 1; }
    /* classes of small primes by trial division (increasing order, so factors are known) */
    uint8_t *scl = calloc(SQ + 1, 1);
    for (int k = 0; k < nsp; k++) {
        uint64_t p = sp[k], n = p + 1; int mc = 0;
        for (int j = 0; j < nsp && (uint64_t)sp[j] * sp[j] <= n; j++) {
            uint64_t l = sp[j];
            if (n % l == 0) { if (l >= 5 && scl[l] > mc) mc = scl[l]; while (n % l == 0) n /= l; }
        }
        if (n > 1 && n >= 5 && scl[n] > mc) mc = scl[n];
        scl[p] = (uint8_t)(mc == 0 ? 1 : mc + 1);
        if (p & 1) setcls(p, scl[p]);
    }
    uint64_t cnt[32] = {0}, least[32] = {0};
    const uint64_t S = 1 << 22;
    uint32_t *rem = malloc(sizeof(uint32_t) * S);
    uint8_t *mcs = malloc(S), *isc = malloc(S + 2);
    /* primes p in [L-1, L+S-1): n = p+1 in [L, L+S) */
    for (uint64_t L = 2; L <= X0 + 1; L += S) {
        uint64_t E = L + S; if (E > X0 + 2) E = X0 + 2;   /* n < E, so p <= X0 */
        uint64_t len = E - L;
        for (uint64_t i = 0; i < len; i++) { rem[i] = (uint32_t)(L + i); mcs[i] = 0; }
        memset(isc, 1, len);
        for (int k = 0; k < nsp; k++) {
            uint64_t l = sp[k];
            uint64_t st = ((L + l - 1) / l) * l;
            int c = (l >= 5) ? scl[l] : 0;
            for (uint64_t n = st; n < E; n += l) {
                uint32_t r = rem[n - L];
                do r /= (uint32_t)l; while (r % l == 0);
                rem[n - L] = r;
                if (c > mcs[n - L]) mcs[n - L] = (uint8_t)c;
            }
            /* composite marks for p = n-1 in [L-1, E-1) */
            uint64_t lo = L - 1, s2 = l * l; if (s2 < lo) s2 = ((lo + l - 1) / l) * l;
            for (uint64_t m = s2; m < E - 1; m += l) isc[m - lo] = 0;
        }
        for (uint64_t i = 0; i < len; i++) {
            uint64_t p = L - 1 + i;
            if (p < 2 || !isc[i]) continue;
            int c;
            if (p <= SQ) c = scl[p];
            else {
                uint32_t r = rem[i]; int mc = mcs[i];
                if (r > 1) { int rc = getcls(r); if (rc == 0) { fprintf(stderr, "missing class for %u\n", r); return 2; } if (rc > mc) mc = rc; }
                c = (mc == 0) ? 1 : mc + 1;
                if (p & 1) setcls(p, c);
            }
            cnt[c]++; if (!least[c]) least[c] = p;
            if (c >= CMIN) fprintf(out, "%d %llu\n", c, (unsigned long long)p);
        }
    }
    fclose(out);
    uint64_t tot = 0;
    for (int c = 1; c < 32; c++) if (cnt[c]) { printf("class %2d count %12llu least %llu\n", c, (unsigned long long)cnt[c], (unsigned long long)least[c]); tot += cnt[c]; }
    printf("total primes <= %llu: %llu\n", (unsigned long long)X0, (unsigned long long)tot);
    return 0;
}
