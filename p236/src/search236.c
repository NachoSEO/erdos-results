// search236.c -- structured search for n with many representations n = p + 2^k (Erdos #236).
//
// f(n) = #{k >= 0 : 2^k < n, n - 2^k prime}.
// We search n = Q*t with Q a product of odd primes p for which 2 is a primitive root
// (so n = 0 mod p is the only residue that keeps every n - 2^k coprime to p),
// t odd, and n mod p outside the subgroup <2> mod p for the "wheel" primes 7, 17, 23, 31.
// Then n - 2^k is sieved by every prime 37 <= p <= PMAX through precomputed kill masks,
// and only n with at least T unsieved k are tested with a deterministic Miller-Rabin.
// This is a heuristic restriction of the search space: it finds witnesses, it does not
// prove minimality. Every reported n is printed with its exact f(n) computed by
// deterministic Miller-Rabin over ALL k (not only the unsieved ones).
//
// usage: search236 Q nlo nhi T [PMAX]
//   prints lines "HIT n f" for every n in [nlo, nhi] of the searched family with f(n) >= T.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

// ---------- deterministic Miller-Rabin for n < 2^64 (Montgomery form) ----------
static inline uint64_t mont_inv(uint64_t n) {  // -n^{-1} mod 2^64
    uint64_t x = n;  // n*x = 1 mod 2^3 for odd n
    for (int i = 0; i < 5; i++) x *= 2 - n * x;
    return -x;
}
static inline uint64_t mont_mul(uint64_t a, uint64_t b, uint64_t n, uint64_t ninv) {
    u128 t = (u128)a * b;
    uint64_t m = (uint64_t)t * ninv;
    u128 u = t + (u128)m * n;
    uint64_t r = (uint64_t)(u >> 64);
    // handle carry out of the 128-bit addition
    int carry = (u < t);
    if (carry || r >= n) r -= n;
    return r;
}
static int mr_base(uint64_t n, uint64_t a, uint64_t ninv, uint64_t r1, uint64_t r2, uint64_t d, int s) {
    // r1 = R mod n, r2 = R^2 mod n
    a %= n;
    if (a == 0) return 1;
    uint64_t am = mont_mul(a, r2, n, ninv);  // a*R mod n
    uint64_t x = r1;                          // 1 in Montgomery form
    uint64_t e = d;
    uint64_t b = am;
    while (e) {
        if (e & 1) x = mont_mul(x, b, n, ninv);
        b = mont_mul(b, b, n, ninv);
        e >>= 1;
    }
    uint64_t minus1 = n - r1;
    if (x == r1 || x == minus1) return 1;
    for (int i = 1; i < s; i++) {
        x = mont_mul(x, x, n, ninv);
        if (x == minus1) return 1;
        if (x == r1) return 0;
    }
    return 0;
}
static int is_prime_u64(uint64_t n) {
    if (n < 2) return 0;
    static const uint64_t small[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    for (int i = 0; i < 12; i++) {
        if (n == small[i]) return 1;
        if (n % small[i] == 0) return 0;
    }
    uint64_t d = n - 1;
    int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    uint64_t ninv = mont_inv(n);
    uint64_t r1 = (uint64_t)(((u128)1 << 64) % n);
    uint64_t r2 = (uint64_t)(((u128)r1 * r1) % n);
    static const uint64_t bases[] = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
    for (int i = 0; i < 7; i++)
        if (!mr_base(n, bases[i], ninv, r1, r2, d, s)) return 0;
    return 1;
}

static int f_exact(uint64_t n) {
    int c = 0;
    for (int k = 0; k < 64; k++) {
        uint64_t pk = (uint64_t)1 << k;
        if (pk >= n) break;
        if (is_prime_u64(n - pk)) c++;
    }
    return c;
}

// ---------- sieve tables ----------
#define MAXP 8192
static int sp[2000];      // sieve primes
static int nsp = 0;
static uint64_t *kill[2000];  // kill[i][r] = mask of k with 2^k = r mod sp[i]

static int is_small_prime(int p) {
    if (p < 2) return 0;
    for (int d = 2; d * d <= p; d++)
        if (p % d == 0) return 0;
    return 1;
}

int main(int argc, char **argv) {
    if (argc >= 3 && strcmp(argv[1], "f") == 0) {  // f mode: print f(n) for each argument
        for (int i = 2; i < argc; i++) {
            uint64_t n = strtoull(argv[i], 0, 10);
            printf("%llu %d\n", (unsigned long long)n, f_exact(n));
        }
        return 0;
    }
    if (argc < 5) {
        fprintf(stderr, "usage: %s Q nlo nhi T [PMAX]\n", argv[0]);
        return 1;
    }
    uint64_t Q = strtoull(argv[1], 0, 10);
    uint64_t nlo = strtoull(argv[2], 0, 10);
    uint64_t nhi = strtoull(argv[3], 0, 10);
    int T = atoi(argv[4]);
    int PMAX = argc > 5 ? atoi(argv[5]) : 2000;
    if (PMAX > MAXP) PMAX = MAXP;
    const int wheelp[4] = {7, 17, 23, 31};
    uint64_t W = 2ULL * 7 * 17 * 23 * 31;
    // the wheel primes must not divide Q, and Q must be odd
    if (Q % 2 == 0) { fprintf(stderr, "Q must be odd\n"); return 1; }
    for (int i = 0; i < 4; i++)
        if (Q % wheelp[i] == 0) { fprintf(stderr, "Q divisible by wheel prime\n"); return 1; }

    // allowed residues of t mod W: t odd and Q*t mod p not in <2> (mod p) for each wheel prime
    int nw = 0;
    uint32_t *woff = malloc(sizeof(uint32_t) * W);
    for (uint64_t s = 1; s < W; s += 2) {
        int ok = 1;
        for (int i = 0; i < 4 && ok; i++) {
            int p = wheelp[i];
            uint64_t r = (Q % p) * (s % p) % p;
            uint64_t x = 1;
            for (int k = 0; k < p; k++) {
                if (x == r) { ok = 0; break; }
                x = x * 2 % p;
            }
        }
        if (ok) woff[nw++] = (uint32_t)s;
    }

    // sieve primes: 37..PMAX, not dividing Q, not wheel primes
    for (int p = 37; p <= PMAX; p++) {
        if (!is_small_prime(p)) continue;
        if (Q % p == 0) continue;
        sp[nsp] = p;
        kill[nsp] = calloc(p, sizeof(uint64_t));
        uint64_t x = 1;
        for (int k = 0; k < 64; k++) {
            kill[nsp][x] |= (uint64_t)1 << k;
            x = x * 2 % p;
        }
        nsp++;
    }
    // table tab[i][j] = Q*woff[i] mod sp[j]
    uint16_t *tab = malloc(sizeof(uint16_t) * (size_t)nw * nsp);
    for (int i = 0; i < nw; i++)
        for (int j = 0; j < nsp; j++)
            tab[(size_t)i * nsp + j] = (uint16_t)((Q % sp[j]) * (woff[i] % sp[j]) % sp[j]);
    uint32_t *qb = malloc(sizeof(uint32_t) * nsp);
    uint32_t *qw = malloc(sizeof(uint32_t) * nsp);  // Q*W mod p
    for (int j = 0; j < nsp; j++) qw[j] = (uint32_t)((Q % sp[j]) * (W % sp[j]) % sp[j]);

    fprintf(stderr, "Q=%llu W=%llu wheel residues=%d sieve primes=%d (37..%d) T=%d\n",
            (unsigned long long)Q, (unsigned long long)W, nw, nsp, PMAX, T);

    uint64_t tlo = nlo / Q, thi = nhi / Q;
    uint64_t jlo = tlo / W, jhi = thi / W;
    uint64_t ncand = 0, npass = 0, nhit = 0;
    for (uint64_t j = jlo; j <= jhi; j++) {
        if (((j - jlo) & 0xFFFF) == 0)
            fprintf(stderr, "progress n~%llu candidates=%llu passed=%llu hits=%llu\n",
                    (unsigned long long)(Q * (j * W)), (unsigned long long)ncand,
                    (unsigned long long)npass, (unsigned long long)nhit);
        uint64_t B = j * W;  // t = B + woff[i]
        for (int c = 0; c < nsp; c++) qb[c] = (uint32_t)((j % sp[c]) * qw[c] % sp[c]);
        for (int i = 0; i < nw; i++) {
            uint64_t t = B + woff[i];
            if (t < tlo || t > thi) continue;
            uint64_t n = Q * t;
            if (n < nlo || n > nhi) continue;
            ncand++;
            int K = 64 - __builtin_clzll(n);  // 2^(K-1) <= n < 2^K
            // valid k: 1..K-1 with 2^k < n - 1 (k = 0 gives an even number > 2)
            uint64_t valid = 0;
            for (int k = 1; k < K; k++)
                if (((uint64_t)1 << k) < n - 1) valid |= (uint64_t)1 << k;
            uint64_t mask = 0;
            const uint16_t *row = tab + (size_t)i * nsp;
            int ok = 1;
            for (int c = 0; c < nsp; c++) {
                uint32_t r = qb[c] + row[c];
                if (r >= (uint32_t)sp[c]) r -= sp[c];
                mask |= kill[c][r];
                if ((c & 15) == 15) {
                    if (__builtin_popcountll(valid & ~mask) < T) { ok = 0; break; }
                }
            }
            if (!ok) continue;
            uint64_t surv = valid & ~mask;
            int ns = __builtin_popcountll(surv);
            if (ns < T) continue;
            npass++;
            // test survivors from the largest n - 2^k (small k) down; abort when hopeless
            int primes = 0, left = ns;
            uint64_t m = surv;
            while (m) {
                int k = __builtin_ctzll(m);
                m &= m - 1;
                left--;
                if (is_prime_u64(n - ((uint64_t)1 << k))) primes++;
                if (primes + left < T) break;
            }
            if (primes >= T) {
                int fe = f_exact(n);
                printf("HIT %llu %d\n", (unsigned long long)n, fe);
                fflush(stdout);
                nhit++;
            }
        }
    }
    fprintf(stderr, "done: candidates=%llu passed_sieve=%llu hits=%llu\n",
            (unsigned long long)ncand, (unsigned long long)npass, (unsigned long long)nhit);
    return 0;
}
