/*
 * brute.c -- lemma-free census for small n, from the definition.
 *
 * For every n in [1, X] and every k with 1 <= k, 2k <= n, it decides whether
 * every prime factor of C(n,k) exceeds max(floor(n/k), k).  The only shortcut is
 * p = 2: by Kummer's theorem C(n,k) is odd iff k is a bitwise submask of n, so
 * pairs with k not a submask are skipped (their C(n,k) is even and 2 <= k).
 * k = 1 is handled from the definition: C(n,1) = n has a prime factor <= n = E.
 * All other primes are tested with Legendre's formula, v_p(C(n,k)) =
 * sum_i ( floor(n/p^i) - floor(k/p^i) - floor((n-k)/p^i) ).
 *
 * It also computes, directly from their definitions and without using
 * Lemmas A or B, the fingerprint sets F_A, F_B, F13 of census.c, so the two
 * enumerations of census.c and verify.c can be checked on [1, X].
 *
 * Usage: brute X     Output: number of odd C(n,k) pairs, exceptions, fingerprints.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;

static inline u64 mix64(u64 z) {
    z += 0x9e3779b97f4a7c15ULL;
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}
static inline u64 hpair(u64 n, u64 k) { return mix64(mix64(n) ^ (k * 0xD6E8FEB86659FD93ULL)); }

static unsigned char *isp;   /* isp[x] = 1 iff x prime, x <= LIM */
static u64 LIM;

static int vp_choose(u64 n, u64 k, u64 p) {
    int v = 0;
    for (u64 q = p; q <= n; q *= p) {
        v += (int)(n / q - k / q - (n - k) / q);
        if (q > n / p) break;
    }
    return v;
}

/* (n+2) mod m in {0,1} for every maximal prime power m of k+2 with m >= 3 */
static int lemmaB_residues(u64 n, u64 k) {
    u64 x = k + 2;
    for (u64 p = 2; p * p <= x || x > 1; p++) {
        if (p * p > x) p = x;          /* remaining x is prime */
        if (x % p) continue;
        u64 m = 1;
        while (x % p == 0) { x /= p; m *= p; }
        if (m >= 3 && (n + 2) % m > 1) return 0;
        if (x == 1) break;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: brute X\n"); return 1; }
    u64 X = strtoull(argv[1], 0, 10);
    LIM = X + 3;
    isp = malloc(LIM + 1);
    memset(isp, 1, LIM + 1);
    isp[0] = isp[1] = 0;
    for (u64 i = 2; i * i <= LIM; i++) if (isp[i]) for (u64 j = i * i; j <= LIM; j += i) isp[j] = 0;

    u64 odd_pairs = 0, odd_pairs_k1 = 0, nexc = 0;
    u64 cnt[3] = {0, 0, 0}, hs[3] = {0, 0, 0};
    for (u64 n = 2; n <= X; n++) {
        /* k = 1 never qualifies: C(n,1) = n, and n's prime factors are <= n = E */
        for (u64 k = (n - 1) & n; k; k = (k - 1) & n) {   /* nonzero submasks of n, below n */
            if (2 * k > n) continue;
            odd_pairs++;
            if (k == 1) { odd_pairs_k1++; continue; }
            u64 E = n / k; if (E < k) E = k;
            int ok3 = vp_choose(n, k, 3) == 0;
            /* fingerprint membership, from the definitions */
            int inA = 0, inB = 0;
            int kp1prime = isp[k + 1];
            if ((!kp1prime || n >= k * (k + 1)) && (n + 1) % (k + 1) == 0) inA = 1;
            if (kp1prime && n < k * (k + 1) && lemmaB_residues(n, k)) inB = 1;
            if (ok3 && (inA || inB)) {
                u64 h = hpair(n, k);
                int w = inA ? 0 : 1;
                cnt[w]++; hs[w] += h;
                int ok13 = 1;
                for (u64 p = 5; p <= 13 && p <= E; p++)
                    if (isp[p] && vp_choose(n, k, p)) { ok13 = 0; break; }
                if (ok13) { cnt[2]++; hs[2] += h; }
            }
            if (!ok3 && E >= 3) continue;
            int exc = 1;
            for (u64 p = 5; p <= E; p++)
                if (isp[p] && vp_choose(n, k, p)) { exc = 0; break; }
            if (exc) {
                nexc++;
                printf("exception %llu %llu%s\n", (unsigned long long)n, (unsigned long long)k,
                       (inA || inB) ? "" : "  NOT-COVERED-BY-LEMMAS");
            }
        }
    }
    printf("odd_pairs %llu (of which k=1: %llu)\n", (unsigned long long)odd_pairs, (unsigned long long)odd_pairs_k1);
    printf("total FA %llu %016llx FB %llu %016llx F13 %llu %016llx\n",
           (unsigned long long)cnt[0], (unsigned long long)hs[0], (unsigned long long)cnt[1],
           (unsigned long long)hs[1], (unsigned long long)cnt[2], (unsigned long long)hs[2]);
    printf("exceptions %llu\n", (unsigned long long)nexc);
    return 0;
}
