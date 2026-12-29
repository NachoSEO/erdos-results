/*
 * sieve828.c -- second, direct method: for every n <= X compute phi(n) with a
 * segmented factorisation sieve, then list every a in [1, A] with
 * phi(n) | n + a (that is a == -n mod phi(n)).  No use of the reduction.
 *
 * Output: "a n phi(n) k" lines, NOT sorted (sort -n -k1,1 -k2,2 afterwards).
 * usage: sieve828 X A outfile
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef uint64_t u64;

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s X A outfile\n", argv[0]); return 2; }
    u64 X = strtoull(argv[1], 0, 10), A = strtoull(argv[2], 0, 10);
    FILE *f = fopen(argv[3], "w");
    if (!f) { perror("fopen"); return 1; }
    u64 L = (u64)sqrtl((long double)X) + 2;
    char *comp = calloc(L + 1, 1);
    u64 *pr = malloc(sizeof(u64) * (L / 2 + 10)); size_t np = 0;
    for (u64 i = 2; i <= L; i++) {
        if (comp[i]) continue;
        pr[np++] = i;
        for (u64 j = i * i; j <= L; j += i) comp[j] = 1;
    }
    free(comp);
    const u64 B = 1 << 20;
    u64 *rem = malloc(B * sizeof(u64)), *ph = malloc(B * sizeof(u64));
    u64 count = 0;
    for (u64 lo = 1; lo <= X; lo += B) {
        u64 hi = lo + B - 1; if (hi > X) hi = X;
        u64 len = hi - lo + 1;
        for (u64 i = 0; i < len; i++) { rem[i] = lo + i; ph[i] = lo + i; }
        for (size_t j = 0; j < np; j++) {
            u64 p = pr[j];
            if (p * p > hi) break;
            u64 start = ((lo + p - 1) / p) * p;
            for (u64 x = start; x <= hi; x += p) {
                u64 i = x - lo;
                ph[i] = ph[i] / p * (p - 1);
                do rem[i] /= p; while (rem[i] % p == 0);
            }
        }
        for (u64 i = 0; i < len; i++) {
            u64 n = lo + i;
            if (rem[i] > 1) ph[i] = ph[i] / rem[i] * (rem[i] - 1);
            u64 phi = ph[i];
            u64 a = (phi - n % phi) % phi;
            if (a == 0) a = phi;
            for (; a <= A; a += phi) {
                fprintf(f, "%llu %llu %llu %llu\n", (unsigned long long)a, (unsigned long long)n,
                        (unsigned long long)phi, (unsigned long long)((n + a) / phi));
                count++;
            }
        }
    }
    fclose(f);
    fprintf(stderr, "X=%llu A=%llu hits=%llu\n", (unsigned long long)X, (unsigned long long)A, (unsigned long long)count);
    return 0;
}
