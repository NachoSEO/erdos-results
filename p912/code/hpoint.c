/*
 * hpoint.c - independent point evaluation of h(n) = #{ v_p(n!) : p prime, p <= n }.
 *
 * Shares no code or method with h912.c (no prime counting, no incremental state):
 *   - primes p <= sqrt(n): v_p(n!) by Legendre's formula, sum of floor(n/p^i);
 *   - primes p > sqrt(n): v_p(n!) = floor(n/p) (a single Legendre term, since p^2 > n).
 *     The value v occurs iff the interval (max(sqrt n, n/(v+1)), n/v] contains a prime;
 *     this is decided by scanning the interval downwards with a deterministic
 *     Miller-Rabin test (exact for all 64-bit integers).
 *   h(n) is the number of distinct values in the union; nothing assumes the two
 *   groups are disjoint.
 * Usage: hpoint n1 [n2 ...]   prints "n h(n)" per argument.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
typedef unsigned __int128 u128;

static u64 isqrt_u64(u64 x) {
    u64 r = (u64)__builtin_sqrtl((long double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}
static u64 mulmod(u64 a, u64 b, u64 m) { return (u64)((u128)a * b % m); }
static u64 powmod(u64 a, u64 e, u64 m) {
    u64 r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; }
    return r;
}
static int is_prime(u64 n) {
    static const u64 sp[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    if (n < 2) return 0;
    for (int i = 0; i < 12; i++) { if (n == sp[i]) return 1; if (n % sp[i] == 0) return 0; }
    u64 d = n - 1; int s = 0;
    while ((d & 1) == 0) { d >>= 1; s++; }
    static const u64 bases[] = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
    for (int i = 0; i < 7; i++) {
        u64 a = bases[i] % n;
        if (a == 0) continue;
        u64 x = powmod(a, d, n);
        if (x == 1 || x == n - 1) continue;
        int comp = 1;
        for (int r = 1; r < s; r++) { x = mulmod(x, x, n); if (x == n - 1) { comp = 0; break; } }
        if (comp) return 0;
    }
    return 1;
}
static int cmp_u64(const void *a, const void *b) {
    u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y;
}

static u64 h_of(u64 n) {
    if (n < 2) return 0;
    u64 s = isqrt_u64(n);
    /* values list */
    u64 cap = 4 * s + 64, nv = 0;
    u64 *vals = malloc(cap * sizeof(u64));
    /* small primes by trial division sieve up to s */
    char *c = calloc(s + 1, 1);
    for (u64 p = 2; p <= s; p++) {
        if (c[p]) continue;
        for (u64 j = p * p; j <= s; j += p) c[j] = 1;
        u64 e = 0, q = n;
        while (q) { q /= p; e += q; }
        vals[nv++] = e;
    }
    free(c);
    /* large primes p in (s, n]: value floor(n/p) */
    for (u64 v = 1;; v++) {
        u64 top = n / v;
        if (top <= s) break;
        u64 bot = n / (v + 1); if (bot < s) bot = s;   /* interval (bot, top] */
        for (u64 x = top; x > bot; x--) {
            if (is_prime(x)) { vals[nv++] = v; break; }
        }
        if (nv + 2 >= cap) { cap *= 2; vals = realloc(vals, cap * sizeof(u64)); }
    }
    qsort(vals, nv, sizeof(u64), cmp_u64);
    u64 h = 0;
    for (u64 i = 0; i < nv; i++) if (i == 0 || vals[i] != vals[i - 1]) h++;
    free(vals);
    return h;
}

int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) {
        u64 n = strtoull(argv[i], 0, 10);
        printf("%llu %llu\n", (unsigned long long)n, (unsigned long long)h_of(n));
        fflush(stdout);
    }
    return 0;
}
