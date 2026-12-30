/* Second, separately written checker for the Erdos #1204 bounds (C99, no dependencies).
 *
 * Reads data/bounds_269_371.tsv: one line per k, "k <TAB> sum <TAB> e1,e2,...,ek".
 * Reads data/prior_best.tsv: "k <TAB> best earlier bound <TAB> source ...".
 * For each line it checks: k elements, strictly increasing, non-negative, the stated sum, and
 * admissibility against EVERY prime p <= (largest element + 1), not only p <= k: for each p it
 * marks the residues hit and fails if all p are hit. Then it checks sum < prior bound.
 *
 * build: cc -O2 -o verify2 verify2.c     run: ./verify2 data/bounds_269_371.tsv data/prior_best.tsv
 * ./verify2 --planted FILE PRIOR : same, but first corrupts one row in memory (moves an element
 * into the missed class mod 5 of the first row) and must report a failure.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXK 2000
#define MAXV 200000

static char isprime[MAXV + 2];
static long long prior[MAXK + 1];

static int admissible(const long *e, int k, int *badp) {
    long top = e[k - 1] + 1;
    static char hit[MAXV + 2];
    for (long p = 2; p <= top && p <= MAXV; p++) {
        if (!isprime[p]) continue;
        memset(hit, 0, p);
        long cnt = 0;
        for (int i = 0; i < k; i++) { long r = e[i] % p; if (!hit[r]) { hit[r] = 1; cnt++; } }
        if (cnt == p) { *badp = (int)p; return 0; }
    }
    /* primes p > largest element + 1: the k distinct elements are distinct residues < p, and k < p */
    return 1;
}

int main(int argc, char **argv) {
    int planted = 0, ai = 1;
    if (argc > 1 && strcmp(argv[1], "--planted") == 0) { planted = 1; ai = 2; }
    if (argc - ai < 2) { fprintf(stderr, "usage: verify2 [--planted] bounds.tsv prior.tsv\n"); return 2; }
    for (long i = 2; i <= MAXV; i++) isprime[i] = 1;
    for (long i = 2; i * i <= MAXV; i++) if (isprime[i]) for (long j = i * i; j <= MAXV; j += i) isprime[j] = 0;

    FILE *fp = fopen(argv[ai + 1], "r");
    if (!fp) { perror("prior"); return 2; }
    char line[1 << 16];
    for (int i = 0; i <= MAXK; i++) prior[i] = -1;
    while (fgets(line, sizeof line, fp)) {
        if (line[0] == '#') continue;
        int k; long long b;
        if (sscanf(line, "%d\t%lld", &k, &b) == 2 && k >= 0 && k <= MAXK) prior[k] = b;
    }
    fclose(fp);

    FILE *fb = fopen(argv[ai], "r");
    if (!fb) { perror("bounds"); return 2; }
    static char big[1 << 20];
    static long e[MAXK];
    int rows = 0, fails = 0, first = 1;
    long long mingain = -1, maxgain = -1;
    while (fgets(big, sizeof big, fb)) {
        if (big[0] == '#' || big[0] == '\n') continue;
        int k; long long s;
        char *p = big;
        k = (int)strtol(p, &p, 10);
        s = strtoll(p, &p, 10);
        while (*p == '\t' || *p == ' ') p++;
        int n = 0;
        while (*p && *p != '\n') {
            if (n >= MAXK) break;
            e[n++] = strtol(p, &p, 10);
            if (*p == ',') p++;
        }
        if (planted && first) {
            /* corrupt: replace the last element by the smallest larger number in the missed class
               mod 5 that stays inside classes already used mod 2 and mod 3, so only p = 5 breaks */
            int hit[5] = {0}, hit2[2] = {0}, hit3[3] = {0};
            for (int i = 0; i < n; i++) { hit[e[i] % 5] = 1; hit2[e[i] % 2] = 1; hit3[e[i] % 3] = 1; }
            int miss = -1;
            for (int r = 0; r < 5; r++) if (!hit[r]) miss = r;
            long x = e[n - 1] + 1;
            while (x % 5 != miss || !hit2[x % 2] || !hit3[x % 3]) x++;
            e[n - 1] = x;
            long long t = 0; for (int i = 0; i < n; i++) t += e[i];
            s = t;
        }
        first = 0;
        rows++;
        const char *why = NULL; int badp = 0;
        if (n != k) why = "wrong number of elements";
        for (int i = 0; !why && i < n; i++) {
            if (e[i] < 0) why = "negative element";
            if (i && e[i] <= e[i - 1]) why = "not strictly increasing";
        }
        long long t = 0;
        for (int i = 0; i < n; i++) t += e[i];
        if (!why && t != s) why = "sum mismatch";
        if (!why && !admissible(e, n, &badp)) why = "not admissible";
        if (!why && (k > MAXK || prior[k] < 0)) why = "no prior entry";
        if (!why && !(s < prior[k])) why = "does not beat prior";
        if (why) {
            fails++;
            printf("FAIL k=%d: %s", k, why);
            if (badp) printf(" (all classes mod %d hit)", badp);
            printf("\n");
        } else {
            long long g = prior[k] - s;
            if (mingain < 0 || g < mingain) mingain = g;
            if (g > maxgain) maxgain = g;
        }
    }
    fclose(fb);
    if (fails) { printf("verify2: %d of %d rows FAILED\n", fails, rows); return 1; }
    printf("verify2: all %d rows admissible, sums correct, every bound beats the prior (gain %lld..%lld)\n",
           rows, mingain, maxgain);
    return 0;
}
