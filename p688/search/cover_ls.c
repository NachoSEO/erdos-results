/* Local search for Erdős #688 coverings: choose a_p for each prime q <= p <= P so that every
 * x in [1, m] satisfies x = a_p (mod p) for some p. Search code only; the output covering is the
 * proof and is checked by verify.py.
 * Usage: cover_ls m q P seed max_iters [init_file]
 *   -> prints "p a" lines on success, exit 0; exit 1 otherwise.
 *   init_file (optional): lines "p a" giving a starting class for some primes (e.g. a shifted
 *   earlier covering); the other primes start greedily.
 * Method: greedy start (largest new coverage per prime, ascending), then tabu/min-conflict moves:
 * pick an uncovered x, consider all primes p and move a_p to x mod p, take the best delta
 * (ties random), forbidding recently moved primes; occasional random walk. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned long long rng;
static unsigned rnd(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return (unsigned)(rng >> 11); }

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage\n"); return 2; }
    int m = atoi(argv[1]), q = atoi(argv[2]), P = atoi(argv[3]);
    rng = 0x9E3779B97F4A7C15ULL ^ (unsigned long long)atoll(argv[4]) * 1000003ULL;
    long long maxit = atoll(argv[5]);
    int primes[2000], np = 0;
    for (int p = q; p <= P; p++) { int ok = p > 1; for (int d = 2; d * d <= p; d++) if (p % d == 0) { ok = 0; break; } if (ok) primes[np++] = p; }
    int *cov = calloc(m + 1, sizeof(int));
    int a[2000]; long long tabu[2000];
    int init[20000]; for (int i = 0; i < 20000; i++) init[i] = -1;
    if (argc > 6) { FILE *f = fopen(argv[6], "r"); int p, r; while (f && fscanf(f, "%d %d", &p, &r) == 2) if (p < 20000) init[p] = r; if (f) fclose(f); }
    for (int i = 0; i < np; i++) if (init[primes[i]] >= 0) { int p = primes[i], r = init[p] % p; a[i] = r; for (int x = (r == 0 ? p : r); x <= m; x += p) cov[x]++; }
    /* greedy start for the others */
    for (int i = 0; i < np; i++) {
        if (init[primes[i]] >= 0) { tabu[i] = -1; continue; }
        int p = primes[i], best = -1, bestc = -1;
        for (int r = 0; r < p; r++) { int c = 0; for (int x = (r == 0 ? p : r); x <= m; x += p) if (!cov[x]) c++; if (c > bestc || (c == bestc && rnd() % 2)) { bestc = c; best = r; } }
        a[i] = best; for (int x = (best == 0 ? p : best); x <= m; x += p) cov[x]++;
        tabu[i] = -1;
    }
    int unc = 0; for (int x = 1; x <= m; x++) if (!cov[x]) unc++;
    int *ulist = malloc((m + 1) * sizeof(int));
    int bestunc = unc;
    for (long long it = 0; it < maxit && unc > 0; it++) {
        int k = 0; for (int x = 1; x <= m; x++) if (!cov[x]) ulist[k++] = x;
        int x0 = ulist[rnd() % k];
        int bi = -1, bd = 1 << 30, nt = 0;
        for (int i = 0; i < np; i++) {
            int p = primes[i], r = x0 % p; if (r == a[i]) continue;
            if (tabu[i] > it) continue;
            int loss = 0, gain = 0;
            for (int x = (a[i] == 0 ? p : a[i]); x <= m; x += p) if (cov[x] == 1) loss++;
            for (int x = (r == 0 ? p : r); x <= m; x += p) if (cov[x] == 0) gain++;
            int d = loss - gain;
            if (d < bd) { bd = d; bi = i; nt = 1; } else if (d == bd && rnd() % (++nt) == 0) bi = i;
        }
        if (bi < 0) continue;
        if (rnd() % 100 < 2) bi = rnd() % np; /* noise */
        int p = primes[bi], r = x0 % p;
        for (int x = (a[bi] == 0 ? p : a[bi]); x <= m; x += p) { cov[x]--; if (!cov[x]) unc++; }
        a[bi] = r;
        for (int x = (r == 0 ? p : r); x <= m; x += p) { if (!cov[x]) unc--; cov[x]++; }
        tabu[bi] = it + 3 + rnd() % 8;
        if (unc < bestunc) bestunc = unc;
    }
    if (unc > 0) { fprintf(stderr, "m=%d q=%d P=%d: best %d uncovered\n", m, q, P, bestunc); return 1; }
    for (int i = 0; i < np; i++) printf("%d %d\n", primes[i], a[i]);
    return 0;
}
