// direct726.c -- independent direct evaluation of the exact state (W, c, B, K) at given n,
// straight from the definition: loop over every prime p <= n (segmented sieve of Eratosthenes),
//   B += floor(2^60/p), K += 1, and if 2*(n mod p) > p:  W += floor(2^60/p), c += 1.
// It shares no code with census726.c (no factorisation, no incremental identity, integer division
// for floor(2^60/p)). Usage: direct726 n1 n2 ... (any order). Prints "DIRECT n W c B K".
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    int T = argc - 1;
    if (T < 1) { fprintf(stderr, "usage: direct726 n1 [n2 ...]\n"); return 1; }
    uint64_t *n = malloc(T * 8), nmax = 0;
    unsigned long long *W = calloc(T, 8), *c = calloc(T, 8), *B = calloc(T, 8), *K = calloc(T, 8);
    for (int i = 0; i < T; i++) { n[i] = strtoull(argv[i + 1], 0, 10); if (n[i] > nmax) nmax = n[i]; }
    const uint64_t TWO60 = (uint64_t)1 << 60;
    // base primes up to sqrt(nmax)
    uint64_t r = 1; while ((r + 1) * (r + 1) <= nmax) r++;
    char *bc = calloc(r + 2, 1);
    uint32_t *bp = malloc(sizeof(uint32_t) * (r + 2)); size_t nb = 0;
    for (uint64_t i = 2; i <= r; i++) { if (bc[i]) continue; bp[nb++] = (uint32_t)i; for (uint64_t j = i * i; j <= r; j += i) bc[j] = 1; }
    // p = 2 (handled separately; never selected since n mod 2 in {0,1})
    if (nmax >= 2) for (int i = 0; i < T; i++) if (n[i] >= 2) { B[i] += TWO60 / 2; K[i]++; }
    // odd numbers in segments: index j <-> 2j+1
    const uint64_t SEG = (uint64_t)1 << 21;
    uint8_t *s = malloc(SEG);
    uint64_t jmax = (nmax - 1) / 2;   // largest j with 2j+1 <= nmax
    for (uint64_t j0 = 1; j0 <= jmax; j0 += SEG) {
        uint64_t j1 = j0 + SEG; if (j1 > jmax + 1) j1 = jmax + 1;
        memset(s, 1, j1 - j0);
        for (size_t k = 1; k < nb; k++) {        // odd base primes
            uint64_t p = bp[k];
            uint64_t lo = 2 * j0 + 1, hi = 2 * (j1 - 1) + 1;
            uint64_t m = p * p;
            if (m > hi) break;
            if (m < lo) { m = ((lo + p - 1) / p) * p; if ((m & 1) == 0) m += p; }
            for (; m <= hi; m += 2 * p) s[(m - 1) / 2 - j0] = 0;
        }
        for (uint64_t j = j0; j < j1; j++) {
            if (!s[j - j0]) continue;
            uint64_t p = 2 * j + 1;
            uint64_t F = TWO60 / p;
            for (int i = 0; i < T; i++) {
                if (p > n[i]) continue;
                B[i] += F; K[i]++;
                uint64_t rr = n[i] % p;
                if (2 * rr > p) { W[i] += F; c[i]++; }
            }
        }
    }
    for (int i = 0; i < T; i++) printf("DIRECT %llu %llu %llu %llu %llu\n", (unsigned long long)n[i], W[i], c[i], B[i], K[i]);
    return 0;
}
