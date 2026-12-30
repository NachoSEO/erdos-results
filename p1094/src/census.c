/*
 * census.c -- exceptional pairs of Erdos problem #1094 for n in [N1, N2].
 *
 * (n,k) is exceptional when 1 <= k, 2k <= n and every prime factor of C(n,k)
 * exceeds E = max(floor(n/k), k).  A prime p <= E is called eligible.
 *
 * Method (k-outer).  Kummer: p does not divide C(n,k) iff k mod p^i <= n mod p^i
 * for every i >= 1.
 *   Lemma A: if every prime factor of k+1 is eligible (k+1 composite, or
 *            n >= k(k+1)), an exceptional pair has n = -1 (mod k+1).
 *   Lemma B: if k+1 is prime and n < k(k+1), then k is even, every prime factor
 *            of k+2 is <= k, and an exceptional pair has (n+2) mod m in {0,1}
 *            for every prime power m || k+2 with m >= 3.
 * Every candidate is tested for p = 2 (k bitwise submask of n), p = 3, and then
 * every prime p <= E by base-p digit comparison.
 *
 * Fingerprints (per bucket of n, bucket = n >> 28), defined as sets:
 *   F_A  = case-A candidates (Lemma A residue, case-A range) with 2,3 not dividing C(n,k)
 *   F_B  = case-B candidates (Lemma B residues, case-B range) with 2,3 not dividing C(n,k)
 *   F13  = pairs of F_A u F_B with no prime p <= min(13, E) dividing C(n,k)
 * count and sum of hpair(n,k) mod 2^64.  verify.c computes the same sets by a
 * different enumeration (n-outer over divisors of n+1) and a different test
 * (Legendre's formula).
 *
 * Usage: census N2 [N1]      (default N1 = 1)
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

#define PLIM (1u << 25)        /* primes for the full test, up to 33.5 million */
#define BSHIFT 28
#define NBMAX 4096
#define BLOCK (1u << 18)

static u32 *P;
static u64 NP;
static u64 N1, N2;

typedef struct { u64 cnt[3], hash[3]; } bucket_t;
static bucket_t BK[NBMAX];
static u64 itA, itB, s2A, s2B;
static u64 nexc, excn[4096], exck[4096];

static inline u64 mix64(u64 z) {
    z += 0x9e3779b97f4a7c15ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline u64 hpair(u64 n, u64 k) { return mix64(mix64(n) ^ (k * 0xD6E8FEB86659FD93ULL)); }

/* 1 iff every base-p digit of k is <= the digit of n (p does not divide C(n,k)) */
static inline int dom3(u64 n, u64 k) {
    while (k) { if (k % 3 > n % 3) return 0; k /= 3; n /= 3; }
    return 1;
}
static inline int domp(u64 n, u64 k, u64 p) {
    while (k) { if (k % p > n % p) return 0; k /= p; n /= p; }
    return 1;
}

static void sieve_small(void) {
    unsigned char *c = calloc(PLIM + 1, 1);
    P = malloc(sizeof(u32) * 2200000);
    NP = 0;
    for (u64 i = 2; i <= PLIM; i++) {
        if (c[i]) continue;
        P[NP++] = (u32)i;
        for (u64 j = i * i; j <= PLIM; j += i) c[j] = 1;
    }
    free(c);
}

static inline u64 mulmod(u64 a, u64 b, u64 m) { return (u64)((u128)a * b % m); }
static u64 powmod(u64 a, u64 e, u64 m) {
    u64 r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; }
    return r;
}
/* deterministic Miller-Rabin for u < 2^64 (bases 2..37) */
static int is_prime_u64(u64 u) {
    static const u64 B[12] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    if (u < 2) return 0;
    for (int i = 0; i < 12; i++) { if (u == B[i]) return 1; if (u % B[i] == 0) return 0; }
    u64 d = u - 1; int s = 0;
    while (!(d & 1)) { d >>= 1; s++; }
    for (int i = 0; i < 12; i++) {
        u64 x = powmod(B[i], d, u);
        if (x == 1 || x == u - 1) continue;
        int comp = 1;
        for (int r = 1; r < s; r++) { x = mulmod(x, x, u); if (x == u - 1) { comp = 0; break; } }
        if (comp) return 0;
    }
    return 1;
}

/*
 * Exact test, for a pair already known to have 2,3,5,7,11,13 (those <= E) not
 * dividing C(n,k): returns 1 iff no prime p <= E divides C(n,k).
 * Primes p <= max(k, 200), p <= E: base-p digit test.
 * Primes p in (k, E] (only when E > k, which forces E^2 > n): such p divides
 * C(n,k) iff it divides some m in (n-k, n].  Strip the primes <= k from m,
 * leaving u; since E^2 > n >= m, m has no prime factor in (k, E] iff u = 1 or
 * u is a prime > E.
 */
static int full_test(u64 n, u64 k, u64 E) {
    u64 lim = k > 200 ? k : 200;
    if (lim > E) lim = E;
    for (u64 i = 6; i < NP; i++) {        /* P[6] = 17 */
        u64 p = P[i];
        if (p > lim) break;
        if (!domp(n, k, p)) return 0;
    }
    if (P[NP - 1] < lim) { fprintf(stderr, "UNRESOLVED n=%llu k=%llu: prime table too small\n", (unsigned long long)n, (unsigned long long)k); exit(3); }
    if (E <= lim) return 1;
    /* here E > k and E > 200; window test for primes in (k, E] */
    if (k > P[NP - 1]) { fprintf(stderr, "prime table too small for window\n"); exit(3); }
    for (u64 j = 0; j < k; j++) {
        u64 u = n - j;
        for (u64 i = 0; i < NP; i++) {
            u64 p = P[i];
            if (p > k) break;
            while (u % p == 0) u /= p;
        }
        if (u == 1) continue;
        if (u <= E) return 0;
        if (!is_prime_u64(u)) return 0;
    }
    return 1;
}

/* called for candidates that already pass p = 2 */
static void survivor(u64 n, u64 k, int which) {
    if (!dom3(n, k)) return;
    bucket_t *b = &BK[n >> BSHIFT];
    u64 h = hpair(n, k);
    b->cnt[which]++;
    b->hash[which] += h;
    u64 E = n / k;
    if (E < k) E = k;
    static const u64 sp[4] = {5, 7, 11, 13};
    for (int i = 0; i < 4; i++) {
        if (sp[i] > E) break;
        if (!domp(n, k, sp[i])) return;
    }
    b->cnt[2]++;
    b->hash[2] += h;
    if (full_test(n, k, E)) {
        if (nexc < 4096) { excn[nexc] = n; exck[nexc] = k; }
        nexc++;
    }
}

static void caseA(u64 k, int kp1prime) {
    u64 d = k + 1;
    u64 lo = 2 * k;
    if (kp1prime) {                       /* Lemma A needs n >= k(k+1) */
        if (k > N2 / d) return;
        u64 kk = k * d;
        if (kk > lo) lo = kk;
    }
    if (N1 > lo) lo = N1;
    if (lo > N2) return;
#ifdef MUTANT_A                            /* negative control: wrong residue */
    u64 n = lo - lo % d + (k - 1);
#else
    u64 n = lo - lo % d + k;              /* first n >= lo with n = k (mod d) */
#endif
    if (n < lo) n += d;
    if (n > N2) return;
    itA += (N2 - n) / d + 1;
    for (; n <= N2; n += d)
        if ((n & k) == k) { s2A++; survivor(n, k, 0); }
}

static long long modinv(long long a, long long m) {   /* a^-1 mod m, gcd = 1 */
    long long g = m, x = 0, x1 = 1, a1 = a % m;
    while (a1) {
        long long q = g / a1, t;
        t = g - q * a1; g = a1; a1 = t;
        t = x - q * x1; x = x1; x1 = t;
    }
    if (g != 1) { fprintf(stderr, "modinv failure\n"); exit(4); }
    return ((x % m) + m) % m;
}

/* pp: the maximal prime powers of k+2 (all of them) */
static void caseB(u64 k, const u64 *pp, int npp) {
    u64 hi = N2;
    if (k <= N2 / (k + 1)) { u64 u = k * (k + 1) - 1; if (u < hi) hi = u; }
    u64 lo = 2 * k;
    if (N1 > lo) lo = N1;
    if (lo > hi) return;
    u64 m[24]; int nm = 0;
    for (int i = 0; i < npp; i++) if (pp[i] >= 3) m[nm++] = pp[i];
    if (nm == 0) { fprintf(stderr, "caseB without modulus k=%llu\n", (unsigned long long)k); exit(5); }
    u64 M = 1;
    for (int i = 0; i < nm; i++) M *= m[i];
    u64 e[24];
    for (int i = 0; i < nm; i++) {
        u64 Mi = M / m[i];
        u64 inv = (u64)modinv((long long)(Mi % m[i]), (long long)m[i]);
        e[i] = (u64)((u128)Mi * inv % M);
    }
    for (u64 mask = 0; mask < (1ULL << nm); mask++) {
        u64 c = 0;
        for (int i = 0; i < nm; i++) {
#ifdef MUTANT_B                            /* negative control: n = -1 or -3 (mod m_i) */
            u64 r = m[i] - (((mask >> i) & 1) ? 1 : 3);
#else
            u64 r = m[i] - (((mask >> i) & 1) ? 1 : 2);   /* n = -1 or -2 (mod m_i) */
#endif
            c = (u64)(((u128)c + (u128)r * e[i]) % M);
        }
        u64 n = lo - lo % M + c;
        if (n < lo) n += M;
        if (n > hi) continue;
        itB += (hi - n) / M + 1;
        for (; n <= hi; n += M)
            if ((n & k) == k) { s2B++; survivor(n, k, 1); }
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: census N2 [N1]\n"); return 1; }
    N2 = strtoull(argv[1], 0, 10);
    N1 = argc > 2 ? strtoull(argv[2], 0, 10) : 1;
    if ((N2 >> BSHIFT) >= NBMAX) { fprintf(stderr, "N2 too large\n"); return 1; }
    sieve_small();
    u64 KMAX = N2 / 2;
    u64 sq = (u64)sqrtl((long double)(KMAX + 3)) + 2;
    if (sq >= PLIM) { fprintf(stderr, "N2 too large for prime table\n"); return 1; }

    unsigned char *comp = malloc(BLOCK + 8);
    int *idx = malloc(sizeof(int) * (BLOCK + 8));
    u64 *rem = malloc(sizeof(u64) * (BLOCK + 8));
    u64 (*fac)[24] = malloc(sizeof(u64) * 24 * (BLOCK + 8));
    int *nf = malloc(sizeof(int) * (BLOCK + 8));

    for (u64 klo = 2; klo <= KMAX; klo += BLOCK) {
        u64 khi = klo + BLOCK;
        if (khi > KMAX + 1) khi = KMAX + 1;     /* k in [klo, khi) */
        u64 lo = klo + 1, hi = khi + 2;          /* x in [lo, hi): x = k+1, k+2 */
        u64 len = hi - lo;
        memset(comp, 0, len);
        for (u64 i = 0; i < NP; i++) {
            u64 p = P[i];
            if (p * p >= hi) break;
            u64 s = (lo + p - 1) / p * p;
            if (s < p * p) s = p * p;
            for (u64 x = s; x < hi; x += p) comp[x - lo] = 1;
        }
        int cnt = 0;
        for (u64 i = 0; i < len; i++) idx[i] = -1;
        for (u64 k = klo; k < khi; k++)
            if (!comp[k + 1 - lo]) { idx[k + 2 - lo] = cnt; rem[cnt] = k + 2; nf[cnt] = 0; cnt++; }
        for (u64 i = 0; i < NP; i++) {
            u64 p = P[i];
            if (p * p > hi) break;
            u64 s = (lo + p - 1) / p * p;
            for (u64 x = s; x < hi; x += p) {
                int c = idx[x - lo];
                if (c < 0) continue;
                u64 pe = 1;
                while (rem[c] % p == 0) { rem[c] /= p; pe *= p; }
                fac[c][nf[c]++] = pe;
            }
        }
        for (int c = 0; c < cnt; c++) if (rem[c] > 1) { fac[c][nf[c]++] = rem[c]; rem[c] = 1; }
        for (u64 k = klo; k < khi; k++) {
            int kp1prime = !comp[k + 1 - lo];
            caseA(k, kp1prime);
            if (kp1prime) { int c = idx[k + 2 - lo]; caseB(k, fac[c], nf[c]); }
        }
    }

    printf("# census of Erdos #1094 exceptional pairs, n in [%llu, %llu], all k with 2k <= n\n",
           (unsigned long long)N1, (unsigned long long)N2);
    printf("iterations caseA %llu caseB %llu ; pass p=2: caseA %llu caseB %llu\n",
           (unsigned long long)itA, (unsigned long long)itB,
           (unsigned long long)s2A, (unsigned long long)s2B);
    u64 tc[3] = {0, 0, 0}, th[3] = {0, 0, 0};
    for (u64 b = 0; b <= (N2 >> BSHIFT); b++) {
        printf("bucket %llu FA %llu %016llx FB %llu %016llx F13 %llu %016llx\n", (unsigned long long)b,
               (unsigned long long)BK[b].cnt[0], (unsigned long long)BK[b].hash[0],
               (unsigned long long)BK[b].cnt[1], (unsigned long long)BK[b].hash[1],
               (unsigned long long)BK[b].cnt[2], (unsigned long long)BK[b].hash[2]);
        for (int j = 0; j < 3; j++) { tc[j] += BK[b].cnt[j]; th[j] += BK[b].hash[j]; }
    }
    printf("total FA %llu %016llx FB %llu %016llx F13 %llu %016llx\n",
           (unsigned long long)tc[0], (unsigned long long)th[0], (unsigned long long)tc[1],
           (unsigned long long)th[1], (unsigned long long)tc[2], (unsigned long long)th[2]);
    printf("exceptions %llu\n", (unsigned long long)nexc);
    for (u64 i = 0; i < nexc && i < 4096; i++)
        printf("exception %llu %llu\n", (unsigned long long)excn[i], (unsigned long long)exck[i]);
    return 0;
}
