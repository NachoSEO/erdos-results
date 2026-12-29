/*
 * search828.c -- complete list of pairs (a, n) with 1 <= a <= A, 1 <= n <= N
 * and phi(n) | n + a  (Erdos problem #828), by the reduction in README.md:
 *
 *   Let n >= 2, q = P(n) its largest prime factor, n = m * q^e with q not | m.
 *   (L1) if p^e || n with e >= 2 then p^(e-1) | a.
 *   (L2) if e = 1, put g = phi(m).  Then phi(n) | n + a  iff  there is an
 *        integer k with d := k*g - m >= 1, d | m + a and q = 1 + (m + a)/d.
 *   (L3) if e >= 2, then phi(n) | n + a iff q^(e-1) | a and m*q is a solution
 *        for the shift a / q^(e-1).
 *
 * So every solution is found by enumerating m (any m with m*(P(m)+1) <= N
 * whose prime powers p^e satisfy p^(e-1) <= A), then for each m the few
 * k with 1 <= k*g - m <= (m + A)/P(m), then the a = -m mod d, testing
 * q = 1 + (m + a)/d for primality, then lifting by (L3).
 *
 * A subtree of the enumeration (m times primes >= r) is skipped only when
 * no integer k can satisfy the inequality for any m' in it (see README,
 * "pruning"); the test is conservative.  --no-prune disables it.
 *
 * Output: one line "a n phi(n) k" per pair, sorted by (a, n).
 *
 * usage: search828 N A outfile [--no-prune]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

typedef uint64_t u64;
typedef unsigned __int128 u128;

static u64 N, A;
static int prune = 1;
static uint32_t *primes;
static int nprimes;
static u64 nodes = 0, mr_calls = 0;

typedef struct { u64 a, n, phi; } hit_t;
static hit_t *hits;
static size_t nhits = 0, caphits = 0;

static void record(u64 a, u64 n, u64 phi) {
    if (nhits == caphits) {
        caphits = caphits ? 2 * caphits : 1 << 16;
        hits = realloc(hits, caphits * sizeof(hit_t));
        if (!hits) { fprintf(stderr, "out of memory\n"); exit(1); }
    }
    hits[nhits].a = a; hits[nhits].n = n; hits[nhits].phi = phi;
    nhits++;
}

static u64 mulmod(u64 x, u64 y, u64 m) { return (u64)((u128)x * y % m); }
static u64 powmod(u64 b, u64 e, u64 m) {
    u64 r = 1; b %= m;
    while (e) { if (e & 1) r = mulmod(r, b, m); b = mulmod(b, b, m); e >>= 1; }
    return r;
}
/* deterministic Miller-Rabin; bases 2..37 are enough for n < 3.3e24 */
static int is_prime(u64 n) {
    static const u64 sp[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    mr_calls++;
    if (n < 2) return 0;
    for (int i = 0; i < 12; i++) { if (n % sp[i] == 0) return n == sp[i]; }
    if (n < 1369) return 1;
    u64 d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    for (int i = 0; i < 12; i++) {
        u64 x = powmod(sp[i], d, n);
        if (x == 1 || x == n - 1) continue;
        int comp = 1;
        for (int r = 1; r < s; r++) {
            x = mulmod(x, x, n);
            if (x == n - 1) { comp = 0; break; }
        }
        if (comp) return 0;
    }
    return 1;
}

/* base solutions n = m*q, q prime, q > P (P = largest prime of m, 1 if m = 1) */
static void process(u64 m, u64 g, u64 P) {
    nodes++;
    u64 qmax = N / m;
    if (qmax <= P) return;
    u64 dmax = (m + A) / P;
    for (u64 k = m / g + 1;; k++) {
        u64 d = k * g - m;                 /* >= 1 */
        if (d > dmax) break;
        u64 a = (d - m % d) % d;
        if (a == 0) a = d;
        for (; a <= A; a += d) {
            u64 t = (m + a) / d;           /* exact */
            if (t < P) continue;
            u64 q = t + 1;
            if (q > qmax) break;
            if (!is_prime(q)) continue;
            u64 n = m * q, ph = g * (q - 1), ae = a;
            record(ae, n, ph);
            /* (L3) lifts n*q^j for shift a*q^j */
            while (ae <= A / q && n <= N / q) {
                ae *= q; n *= q; ph *= q;
                record(ae, n, ph);
            }
        }
    }
}

static void dfs(u64 m, u64 g, long double rho, int pidx) {
    u64 kmin = m / g + 1;   /* floor(m/phi(m)) + 1, exact */
    for (int i = pidx + 1; i < nprimes; i++) {
        u64 r = primes[i];
        if (m > N / r / (r + 1)) break;           /* need m*r*(r+1) <= N */
        if (prune) {
            /* jmax = max j with m * r^j * (r+1) <= N  (j >= 1 here) */
            int j = 0; u64 t = m * (r + 1);
            while (t <= N / r) { t *= r; j++; }
            long double rmax = rho * powl((long double)r / (long double)(r - 1), (long double)j);
            long double ub = rmax * (1.0L + (1.0L + (long double)A / ((long double)m * (long double)r)) / (long double)r);
            if ((long double)kmin > ub * (1.0L + 1e-9L)) break;
        }
        u64 mm = m * r, gg = g * (r - 1), rpow = 1;
        long double rr = rho * (long double)r / (long double)(r - 1);
        for (;;) {
            process(mm, gg, r);
            dfs(mm, gg, rr, i);
            if (rpow > A / r) break;               /* next exponent e+1 needs r^e <= A */
            rpow *= r;
            if (mm > N / r) break;
            mm *= r; gg *= r;
            if (mm > N / (r + 1)) break;
        }
    }
}

static int cmp_hit(const void *x, const void *y) {
    const hit_t *p = x, *q = y;
    if (p->a != q->a) return p->a < q->a ? -1 : 1;
    if (p->n != q->n) return p->n < q->n ? -1 : 1;
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s N A outfile [--no-prune]\n", argv[0]); return 2; }
    N = strtoull(argv[1], 0, 10); A = strtoull(argv[2], 0, 10);
    if (argc > 4 && !strcmp(argv[4], "--no-prune")) prune = 0;
    if (N < 2 || N > 4000000000000000000ULL || A < 1 || A > 1000000) { fprintf(stderr, "bad N or A\n"); return 2; }
    /* primes up to L >= sqrt(N) + 2 (odd-only bit sieve).  Every prime r
       used in dfs satisfies r*(r+1) <= N, so r < sqrt(N) <= L. */
    u64 L = (u64)sqrtl((long double)N) + 3;
    u64 nodd = L / 2 + 1;                       /* bit i <-> 2i+1 */
    uint8_t *comp = calloc(nodd / 8 + 1, 1);
    size_t cap = (size_t)(1.3 * L / log((double)L)) + 1000;
    primes = malloc(sizeof(uint32_t) * cap);
    primes[nprimes++] = 2;
    for (u64 i = 1; i < nodd; i++) {
        if (comp[i >> 3] & (1u << (i & 7))) continue;
        u64 p = 2 * i + 1;
        if (p > L) break;
        if ((size_t)nprimes >= cap) { fprintf(stderr, "prime table overflow\n"); return 1; }
        primes[nprimes++] = (uint32_t)p;
        for (u64 j = (p * p) / 2; j < nodd; j += p) comp[j >> 3] |= (uint8_t)(1u << (j & 7));
    }
    free(comp);
    if (L > 4294967295ULL || (u128)L * L <= N) { fprintf(stderr, "prime bound\n"); return 1; }
    /* n = 1: phi(1) = 1 divides every 1 + a */
    for (u64 a = 1; a <= A; a++) record(a, 1, 1);
    process(1, 1, 1);           /* n = q^e */
    dfs(1, 1, 1.0L, -1);
    qsort(hits, nhits, sizeof(hit_t), cmp_hit);
    for (size_t i = 1; i < nhits; i++)
        if (hits[i].a == hits[i - 1].a && hits[i].n == hits[i - 1].n) { fprintf(stderr, "duplicate hit\n"); return 1; }
    FILE *f = fopen(argv[3], "w");
    if (!f) { perror("fopen"); return 1; }
    for (size_t i = 0; i < nhits; i++) {
        /* (n + a) / phi(n) without overflow: n + a < 2^64 since N <= 4e18 */
        u64 s = hits[i].n + hits[i].a;
        if (s % hits[i].phi) { fprintf(stderr, "internal error: not a hit\n"); return 1; }
        fprintf(f, "%llu %llu %llu %llu\n", (unsigned long long)hits[i].a, (unsigned long long)hits[i].n,
                (unsigned long long)hits[i].phi, (unsigned long long)(s / hits[i].phi));
    }
    fclose(f);
    fprintf(stderr, "N=%llu A=%llu prune=%d nodes=%llu mr=%llu hits=%zu\n",
            (unsigned long long)N, (unsigned long long)A, prune,
            (unsigned long long)nodes, (unsigned long long)mr_calls, nhits);
    return 0;
}
