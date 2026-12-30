/* Local search for small-sum admissible k-sets (Erdos 1204).
 * A k-set is admissible iff it misses a residue class mod every prime p <= k
 * (primes p > k are automatic). For a choice of one forbidden residue r_p per prime p <= k,
 * the k smallest non-negative integers avoiding every forbidden class form an admissible set,
 * and every admissible set is dominated by one of these. We minimise the sum over r.
 *
 * usage: sa1204 k L iters seed T0 [init_file]
 *   init_file: lines "p r" giving initial forbidden residues (missing primes get r = 0 tried greedily)
 * output: best sum, then "R p r" lines, then the tuple.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static int primes[2000], np = 0;
static int *cover; /* cover[x] = number of primes whose forbidden class contains x */
static int L, K;

static unsigned long long rng_state = 88172645463325252ULL;
static unsigned long long rnd(void) {
    rng_state ^= rng_state << 13; rng_state ^= rng_state >> 7; rng_state ^= rng_state << 17;
    return rng_state;
}
static double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static long long eval_sum(void) {
    long long s = 0; int c = 0;
    for (int x = 0; x < L && c < K; x++) if (!cover[x]) { s += x; c++; }
    if (c < K) return (long long)4e18;
    return s;
}

static void apply(int p, int r, int delta) {
    for (int x = r; x < L; x += p) cover[x] += delta;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage\n"); return 1; }
    K = atoi(argv[1]); L = atoi(argv[2]);
    long long iters = atoll(argv[3]);
    rng_state ^= (unsigned long long)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL;
    double T0 = atof(argv[5]);
    for (int n = 2; n <= K; n++) {
        int ok = 1;
        for (int d = 2; d * d <= n; d++) if (n % d == 0) { ok = 0; break; }
        if (ok) primes[np++] = n;
    }
    int *res = calloc(np, sizeof(int)), *have = calloc(np, sizeof(int));
    cover = calloc(L, sizeof(int));
    if (argc > 6) {
        FILE *f = fopen(argv[6], "r"); int p, r;
        while (f && fscanf(f, "%d %d", &p, &r) == 2)
            for (int i = 0; i < np; i++) if (primes[i] == p) { res[i] = ((r % p) + p) % p; have[i] = 1; }
        if (f) fclose(f);
    }
    for (int i = 0; i < np; i++) if (have[i]) apply(primes[i], res[i], 1);
    /* greedy choice for primes without an initial residue, smallest first */
    for (int i = 0; i < np; i++) if (!have[i]) {
        int p = primes[i], bestr = 0; long long best = (long long)9e18;
        for (int r = 0; r < p; r++) {
            apply(p, r, 1); long long s = eval_sum(); apply(p, r, -1);
            if (s < best) { best = s; bestr = r; }
        }
        res[i] = bestr; have[i] = 1; apply(p, bestr, 1);
    }
    long long cur = eval_sum(), best = cur;
    int *bestres = malloc(np * sizeof(int)); memcpy(bestres, res, np * sizeof(int));
    for (long long it = 0; it < iters; it++) {
        double T = T0 * (1.0 - (double)it / iters);
        int i = rnd() % np, p = primes[i];
        int r = rnd() % p; if (r == res[i]) continue;
        apply(p, res[i], -1); apply(p, r, 1);
        long long s = eval_sum();
        if (s <= cur || (T > 0 && urand() < exp((double)(cur - s) / T))) {
            res[i] = r; cur = s;
            if (s < best) { best = s; memcpy(bestres, res, np * sizeof(int)); }
        } else { apply(p, r, -1); apply(p, res[i], 1); }
    }
    /* final coordinate descent from best */
    memset(cover, 0, L * sizeof(int));
    for (int i = 0; i < np; i++) { res[i] = bestres[i]; apply(primes[i], res[i], 1); }
    cur = eval_sum();
    for (int improved = 1; improved;) {
        improved = 0;
        for (int i = 0; i < np; i++) {
            int p = primes[i];
            for (int r = 0; r < p; r++) {
                if (r == res[i]) continue;
                apply(p, res[i], -1); apply(p, r, 1);
                long long s = eval_sum();
                if (s < cur) { cur = s; res[i] = r; improved = 1; }
                else { apply(p, r, -1); apply(p, res[i], 1); }
            }
        }
    }
    printf("SUM %lld\n", cur);
    for (int i = 0; i < np; i++) printf("R %d %d\n", primes[i], res[i]);
    printf("T");
    int c = 0;
    for (int x = 0; x < L && c < K; x++) if (!cover[x]) { printf(" %d", x); c++; }
    printf("\n");
    return 0;
}
