/*
 * reps829.c -- recompute r(n) for every listed n by an algebraic method
 * (no enumeration of pairs), and print the representations.
 *
 * If n = a^3 + b^3 with 1 <= b <= a, put s = a + b.  Then s | n,
 * n / s = a^2 - ab + b^2 = s^2 - 3ab, and n <= s^3 < 4n... precisely
 * s^3 / 4 <= n < s^3.  Conversely, for a divisor s of n with
 * n < s^3 <= 4n, put p = (s^2 - n/s) / 3; the pair is a, b = (s +- d) / 2
 * with d^2 = s^2 - 4p, and it is valid iff 3 | s^2 - n/s, p >= 1, s^2 - 4p is
 * a square d^2 with d == s (mod 2) and (s - d)/2 >= 1.
 * So r(n) = number of divisors s of n that pass these tests.
 *
 * Input lines "n r" (from census829a/b -l).  For each line, factor n
 * (trial division + Pollard rho, Miller-Rabin with fixed bases, exact for
 * n < 3.3e24), count the representations and compare with r.
 * Output: one line per input with r >= MINR (default 3):
 *   n r a1 b1 a2 b2 ...
 * Exit status 1 and a message on stderr if any count disagrees.
 *
 * Usage: reps829 [MINR] < list > reps
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint64_t u64;
typedef unsigned __int128 u128;

static u64 mulmod(u64 a, u64 b, u64 m) { return (u64)((u128)a * b % m); }
static u64 powmod(u64 a, u64 e, u64 m) {
    u64 r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; }
    return r;
}
static int is_prime(u64 n) {
    if (n < 2) return 0;
    static const u64 sp[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    for (int i = 0; i < 12; i++) { if (n % sp[i] == 0) return n == sp[i]; }
    u64 d = n - 1; int s = 0;
    while (!(d & 1)) { d >>= 1; s++; }
    for (int i = 0; i < 12; i++) {
        u64 x = powmod(sp[i], d, n);
        if (x == 1 || x == n - 1) continue;
        int ok = 0;
        for (int r = 1; r < s; r++) { x = mulmod(x, x, n); if (x == n - 1) { ok = 1; break; } }
        if (!ok) return 0;
    }
    return 1;
}
static u64 gcd(u64 a, u64 b) { while (b) { u64 t = a % b; a = b; b = t; } return a; }
static u64 rho(u64 n) {
    if (n % 2 == 0) return 2;
    for (u64 c = 1;; c++) {
        u64 x = 2, y = 2, d = 1, q = 1;
        int it = 0;
        while (d == 1) {
            x = (mulmod(x, x, n) + c) % n;
            y = (mulmod(y, y, n) + c) % n;
            y = (mulmod(y, y, n) + c) % n;
            u64 diff = x > y ? x - y : y - x;
            q = mulmod(q, diff, n);
            if (++it % 64 == 0 || q == 0) { d = gcd(q ? q : diff, n); if (q == 0) break; }
        }
        if (d == 1 || d == n) { d = gcd(x > y ? x - y : y - x, n); }
        if (d != 1 && d != n) return d;
    }
}
static int nf; static u64 fp[64]; static int fe[64];
static void addf(u64 p) {
    for (int i = 0; i < nf; i++) if (fp[i] == p) { fe[i]++; return; }
    fp[nf] = p; fe[nf] = 1; nf++;
}
static void factor_rec(u64 n) {
    if (n == 1) return;
    if (is_prime(n)) { addf(n); return; }
    u64 d = rho(n);
    factor_rec(d); factor_rec(n / d);
}
static void factor(u64 n) {
    nf = 0;
    for (u64 p = 2; p < 1000 && p * p <= n; p++) {
        while (n % p == 0) { addf(p); n /= p; }
    }
    if (n > 1) factor_rec(n);
}
static u64 isqrt(u64 n) {
    u64 r = 0, bit = (u64)1 << 62;
    while (bit > n) bit >>= 2;
    while (bit) {
        if (n >= r + bit) { n -= r + bit; r = (r >> 1) + bit; } else r >>= 1;
        bit >>= 2;
    }
    return r;
}

static u64 N, SMAX; static int nrep; static u64 ra[64], rb[64];
static void try_s(u64 s) {
    if (s > SMAX) return;
    u128 s3 = (u128)s * s * s;
    if (!(s3 > N && s3 <= (u128)4 * N)) return;
    u64 t = N / s;                       /* a^2 - ab + b^2 */
    u128 s2 = (u128)s * s;
    if (s2 < t) return;
    u128 num = s2 - t;
    if (num % 3) return;
    u128 p = num / 3;                    /* ab */
    if (p < 1 || 4 * p > s2) return;
    u64 disc = (u64)(s2 - 4 * p), d = isqrt(disc);
    if ((u128)d * d != disc) return;
    if ((s - d) % 2) return;
    u64 b = (s - d) / 2, a = (s + d) / 2;
    if (b < 1) return;
    if ((u128)a * a * a + (u128)b * b * b != N) { fprintf(stderr, "internal check failed at %llu\n", (unsigned long long)N); exit(3); }
    if (nrep < 64) { ra[nrep] = a; rb[nrep] = b; }
    nrep++;
}
static void divisors(int i, u64 cur) {
    if (i == nf) { try_s(cur); return; }
    u64 m = 1;
    for (int e = 0; e <= fe[i]; e++) {
        u128 v = (u128)cur * m;
        if (v > SMAX) break;                 /* s^3 <= 4n is needed, and the product only grows */
        divisors(i + 1, (u64)v);
        m *= fp[i];
    }
}

int main(int argc, char **argv) {
    int minr = argc > 1 ? atoi(argv[1]) : 3;
    unsigned long long n, r;
    long bad = 0, lines = 0;
    while (scanf("%llu %llu", &n, &r) == 2) {
        lines++;
        N = n; nrep = 0;
        SMAX = (u64)1;
        { u64 lo = 1, hi = 2000000;          /* SMAX = floor((4n)^(1/3)), n < 1e18 */
          while (hi - lo > 1) { u64 m = (lo + hi) / 2; if ((u128)m * m * m <= (u128)4 * n) lo = m; else hi = m; }
          SMAX = lo; }
        factor(n);
        divisors(0, 1);
        if ((u64)nrep != r) {
            fprintf(stderr, "MISMATCH n=%llu listed r=%llu algebraic r=%d\n", n, r, nrep);
            bad++;
        }
        if ((int)r >= minr) {
            /* sort representations by b increasing */
            for (int i = 0; i < nrep; i++) for (int j = i + 1; j < nrep; j++)
                if (rb[j] < rb[i]) { u64 t = ra[i]; ra[i] = ra[j]; ra[j] = t; t = rb[i]; rb[i] = rb[j]; rb[j] = t; }
            printf("%llu %d", n, nrep);
            for (int i = 0; i < nrep && i < 64; i++) printf(" %llu %llu", (unsigned long long)ra[i], (unsigned long long)rb[i]);
            printf("\n");
        }
    }
    fprintf(stderr, "reps829: %ld lines, %ld mismatches\n", lines, bad);
    return bad ? 1 : 0;
}
