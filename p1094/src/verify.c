/*
 * verify.c -- independent second census for Erdos #1094, n in [N1, N2].
 *
 * Written separately from census.c and organised differently:
 *   * n-outer.  A segmented sieve factors every v = n + 1.  Case A pairs are
 *     found as divisors d = k + 1 of n + 1 (Lemma A says (k+1) | (n+1)), with
 *     the case-A condition "d composite, or n >= k*d".
 *   * Case B (k + 1 prime, n < k(k+1)) is run when the sieve reaches v = k + 2,
 *     whose factorisation it has just computed; the residues of Lemma B are
 *     built by incremental (Garner) CRT, not the closed formula of census.c.
 *   * Divisibility tests use Legendre's formula v_p(C(n,k)) =
 *     sum_i floor(n/p^i) - floor(k/p^i) - floor((n-k)/p^i)  (for p = 2 the
 *     equivalent s_2(k) + s_2(n-k) - s_2(n)), not base-p digit comparison.
 *   * Primality of the large cofactors uses Miller-Rabin with the 7-base set
 *     {2, 325, 9375, 28178, 450775, 9780504, 1795265022} (deterministic for
 *     64-bit integers), not the 12 prime bases of census.c.
 * It prints the same per-bucket fingerprints F_A, F_B, F13 as census.c.
 *
 * Usage: verify N2 [N1]
 * Author: Claude (Anthropic) for Nacho Mascort, 2026.  MIT licence.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint64_t u64;
typedef uint32_t u32;
typedef __uint128_t u128;

#define SEG (1u << 18)
#define MAXF 16
#define BSHIFT 28
#define NBMAX 4096
#define SPLIM (1u << 24)

static u32 *SP; static u64 NSP;      /* primes up to SPLIM */
static u64 N1, N2;
static u64 cntb[NBMAX][3], hashb[NBMAX][3];
static u64 divvisits, candA, candB, nexc;
static u64 excn[4096], exck[4096];

static inline u64 mix64(u64 z) {
    z += 0x9e3779b97f4a7c15ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline u64 hpair(u64 n, u64 k) { return mix64(mix64(n) ^ (k * 0xD6E8FEB86659FD93ULL)); }

static inline int v2_choose(u64 n, u64 k) {
    return __builtin_popcountll(k) + __builtin_popcountll(n - k) - __builtin_popcountll(n);
}
/* Legendre: v_p(C(n,k)) = sum_{i>=1} t_i with t_i = floor(n/p^i) - floor(k/p^i) - floor((n-k)/p^i).
   Every t_i is 0 or 1, so p | C(n,k) iff some t_i = 1; we stop at the first one.
   floor(x/p^(i+1)) is computed as floor(floor(x/p^i)/p). */
static inline int p_divides(u64 n, u64 k, u64 p) {
    u64 a = n / p, b = k / p, c = (n - k) / p;
    while (a) {
        if (a - b - c) return 1;
        a /= p; b /= p; c /= p;
    }
    return 0;
}
static inline int three_divides(u64 n, u64 k) {          /* same, with constant 3 */
    u64 a = n / 3, b = k / 3, c = (n - k) / 3;
    while (a) {
        if (a - b - c) return 1;
        a /= 3; b /= 3; c /= 3;
    }
    return 0;
}

static u64 mm(u64 a, u64 b, u64 m) { return (u64)((u128)a * b % m); }
static u64 pw(u64 a, u64 e, u64 m) {
    u64 r = 1 % m; a %= m;
    while (e) { if (e & 1) r = mm(r, a, m); a = mm(a, a, m); e >>= 1; }
    return r;
}
static int prime64(u64 n) {
    if (n < 2) return 0;
    static const u64 small[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47};
    for (unsigned i = 0; i < sizeof small / sizeof *small; i++) {
        if (n == small[i]) return 1;
        if (n % small[i] == 0) return 0;
    }
    static const u64 bases[7] = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
    u64 d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    for (int i = 0; i < 7; i++) {
        u64 a = bases[i] % n;
        if (a == 0) continue;
        u64 x = pw(a, d, n);
        if (x == 1 || x == n - 1) continue;
        int r;
        for (r = 1; r < s; r++) { x = mm(x, x, n); if (x == n - 1) break; }
        if (r == s) return 0;
    }
    return 1;
}

/* exact: does some prime p <= E = max(n/k, k) divide C(n,k)?  (2 and 3 already excluded) */
static int no_eligible_prime(u64 n, u64 k, u64 E) {
    u64 a = E < k ? E : k;                 /* primes <= min(k, E) = k: Legendre */
    u64 b = E < 211 ? E : 211;
    u64 top = a > b ? a : b;               /* also primes <= 211 (if <= E): Legendre */
    u64 i;
    for (i = 2; i < NSP && SP[i] <= top; i++)
        if (p_divides(n, k, SP[i])) return 0;
    if (i == NSP && SP[NSP - 1] < top) { fprintf(stderr, "UNRESOLVED n=%llu k=%llu\n", (unsigned long long)n, (unsigned long long)k); exit(3); }
    if (E <= top) return 1;
    /* E > k and E > 211.  A prime p in (k, E] divides C(n,k) iff n mod p < k,
       i.e. iff p divides one of n, n-1, ..., n-k+1.  Remove from each of them the
       primes <= k; the rest r has all prime factors > k, and r <= n < E^2 (because
       floor(n/k) > k), so it has no prime factor in (k, E] iff r = 1 or r is a
       prime greater than E. */
    for (u64 j = 0; j < k; j++) {
        u64 r = n - j;
        for (u64 t = 0; t < NSP && SP[t] <= k; t++) {
            u64 p = SP[t];
            if (r % p == 0) { do r /= p; while (r % p == 0); }
        }
        if (r == 1) continue;
        if (r <= E || !prime64(r)) return 0;
    }
    return 1;
}

static void record(u64 n, u64 k, int which) {
    if (v2_choose(n, k) != 0) return;
    if (three_divides(n, k)) return;
    u64 b = n >> BSHIFT, h = hpair(n, k);
    cntb[b][which]++; hashb[b][which] += h;
    u64 E = n / k; if (E < k) E = k;
    static const u64 q[4] = {5, 7, 11, 13};
    for (int i = 0; i < 4; i++) if (q[i] <= E && p_divides(n, k, q[i])) return;
    cntb[b][2]++; hashb[b][2] += h;
    if (no_eligible_prime(n, k, E)) {
        if (nexc < 4096) { excn[nexc] = n; exck[nexc] = k; }
        nexc++;
    }
}

static long long inverse_mod(long long a, long long m) {
    long long r0 = m, r1 = ((a % m) + m) % m, s0 = 0, s1 = 1;
    while (r1) { long long q = r0 / r1, t = r0 - q * r1; r0 = r1; r1 = t; t = s0 - q * s1; s0 = s1; s1 = t; }
    if (r0 != 1) { fprintf(stderr, "no inverse\n"); exit(4); }
    return ((s0 % m) + m) % m;
}

/* case B for k = v - 2 (k + 1 prime), given the factorisation of v = k + 2 */
static void caseB(u64 k, const u64 *fp, const unsigned char *fe, int nf) {
    u64 lo = 2 * k, hi = N2;
    if (k <= N2 / (k + 1) && k * (k + 1) - 1 < hi) hi = k * (k + 1) - 1;
    if (lo < N1) lo = N1;
    if (lo > hi) return;
    static u64 R[1 << 16], R2[1 << 16];
    int nr = 1; R[0] = 0; u64 M = 1;
    for (int i = 0; i < nf; i++) {
        u64 m = 1; for (int e = 0; e < fe[i]; e++) m *= fp[i];
        if (m < 3) continue;
        u64 Minv = (u64)inverse_mod((long long)(M % m), (long long)m);
        int nr2 = 0;
        for (int j = 0; j < nr; j++) {
            for (u64 t = m - 2; t <= m - 1; t++) {              /* n + 2 = 0 or 1 (mod m) */
                u64 x = R[j];
                u64 diff = (t + m - x % m) % m;
                u64 y = (u64)((u128)diff * Minv % m);
                R2[nr2++] = x + M * y;
            }
        }
        M *= m;
        memcpy(R, R2, sizeof(u64) * nr2); nr = nr2;
    }
    for (int j = 0; j < nr; j++) {
        u64 c = R[j];
        u64 n = c >= lo ? c : c + (lo - c + M - 1) / M * M;
        for (; n <= hi; n += M) { candB++; record(n, k, 1); }
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: verify N2 [N1]\n"); return 1; }
    N2 = strtoull(argv[1], 0, 10);
    N1 = argc > 2 ? strtoull(argv[2], 0, 10) : 1;
    if ((N2 >> BSHIFT) >= NBMAX) { fprintf(stderr, "too large\n"); return 1; }
    {   /* primes up to SPLIM */
        unsigned char *c = calloc(SPLIM + 1, 1);
        SP = malloc(sizeof(u32) * 1100000); NSP = 0;
        for (u64 i = 2; i <= SPLIM; i++) {
            if (c[i]) continue;
            SP[NSP++] = (u32)i;
            for (u64 j = i * i; j <= SPLIM; j += i) c[j] = 1;
        }
        free(c);
    }
    u64 vmax = N2 + 1;
    if ((u64)SP[NSP - 1] * SP[NSP - 1] < vmax) { fprintf(stderr, "sieve primes too small\n"); return 1; }
    u64 caseBmax = N2 / 2 + 2;        /* largest v = k + 2 needed for case B */
    u64 *rem = malloc(sizeof(u64) * SEG);
    u64 (*fp)[MAXF] = malloc(sizeof(u64) * MAXF * SEG);
    unsigned char (*fe)[MAXF] = malloc(MAXF * SEG);
    int *nf = malloc(sizeof(int) * SEG);
    static u64 divs[1 << 16];
    static unsigned char dpr[1 << 16];   /* 1 iff the divisor is a prime */
    int prev_is_prime = 0;            /* is v - 1 prime, for the first v of a segment */
    u64 vstart = 2;
    for (u64 vlo = vstart; vlo <= vmax; vlo += SEG) {
        u64 vhi = vlo + SEG; if (vhi > vmax + 1) vhi = vmax + 1;
        /* skip v ranges needed by neither case (case A needs v-1 in [N1, N2]) */
        int needA = (vhi - 1 >= N1 + 1);
        int needB = (vlo <= caseBmax);
        if (!needA && !needB) {
            /* still need primality of the last v for the next segment: compute directly */
            prev_is_prime = prime64(vhi - 1);
            continue;
        }
        u64 len = vhi - vlo;
        for (u64 i = 0; i < len; i++) { rem[i] = vlo + i; nf[i] = 0; }
        for (u64 t = 0; t < NSP; t++) {
            u64 p = SP[t];
            if (p * p >= vhi) break;
            u64 s = (vlo + p - 1) / p * p;
            for (u64 x = s; x < vhi; x += p) {
                u64 i = x - vlo; unsigned char e = 0;
                do { rem[i] /= p; e++; } while (rem[i] % p == 0);
                fp[i][nf[i]] = p; fe[i][nf[i]] = e; nf[i]++;
            }
        }
        for (u64 i = 0; i < len; i++) if (rem[i] > 1) { fp[i][nf[i]] = rem[i]; fe[i][nf[i]] = 1; nf[i]++; }
        for (u64 i = 0; i < len; i++) {
            u64 v = vlo + i;
            int is_prime = (nf[i] == 1 && fe[i][0] == 1);
            /* case B: k = v - 2, needs k + 1 = v - 1 prime and k >= 2 */
            if (v >= 4 && v <= caseBmax && prev_is_prime) caseB(v - 2, fp[i], fe[i], nf[i]);
            prev_is_prime = is_prime;
            /* case A: n = v - 1, divisors d of v with 3 <= d <= n/2 + 1, k = d - 1 */
            u64 n = v - 1;
            if (n < N1 || n > N2 || n < 4) continue;
            int nd = 1; divs[0] = 1; dpr[0] = 0;
            for (int f = 0; f < nf[i]; f++) {
                int cur = nd; u64 pe = 1;
                for (int e = 1; e <= fe[i][f]; e++) {
                    pe *= fp[i][f];
                    for (int j = 0; j < cur; j++) { divs[nd] = divs[j] * pe; dpr[nd] = (j == 0 && e == 1); nd++; }
                }
            }
            divvisits += nd;
            u64 dmax = n / 2 + 1;
            for (int j = 0; j < nd; j++) {
                u64 d = divs[j];
                if (d < 3 || d > dmax) continue;
                u64 k = d - 1;
                /* d prime: Lemma A applies only when n >= k*d */
                if (dpr[j] && n / d < k) continue;   /* n < k*d  <=>  floor(n/d) < k */
                candA++;
                record(n, k, 0);
            }
        }
    }
    printf("# verify: Erdos #1094 census, n in [%llu, %llu]\n", (unsigned long long)N1, (unsigned long long)N2);
    printf("divisor visits %llu ; case-A pairs %llu ; case-B pairs %llu\n",
           (unsigned long long)divvisits, (unsigned long long)candA, (unsigned long long)candB);
    u64 tc[3] = {0}, th[3] = {0};
    for (u64 b = 0; b <= (N2 >> BSHIFT); b++) {
        printf("bucket %llu FA %llu %016llx FB %llu %016llx F13 %llu %016llx\n", (unsigned long long)b,
               (unsigned long long)cntb[b][0], (unsigned long long)hashb[b][0],
               (unsigned long long)cntb[b][1], (unsigned long long)hashb[b][1],
               (unsigned long long)cntb[b][2], (unsigned long long)hashb[b][2]);
        for (int j = 0; j < 3; j++) { tc[j] += cntb[b][j]; th[j] += hashb[b][j]; }
    }
    printf("total FA %llu %016llx FB %llu %016llx F13 %llu %016llx\n",
           (unsigned long long)tc[0], (unsigned long long)th[0], (unsigned long long)tc[1],
           (unsigned long long)th[1], (unsigned long long)tc[2], (unsigned long long)th[2]);
    printf("exceptions %llu\n", (unsigned long long)nexc);
    for (u64 i = 0; i < nexc && i < 4096; i++)
        printf("exception %llu %llu\n", (unsigned long long)excn[i], (unsigned long long)exck[i]);
    return 0;
}
