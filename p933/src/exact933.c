/*
 * exact933.c -- exact check of candidate rows "l k case ..." (Erdos #933).
 *
 * For each row it builds n exactly from (l, k, case):
 *   case A: r = 3^(-l) mod 2^k (least positive), n = r*3^l - 1   (2^k | n, 3^l | n+1)
 *   case B: r = 3^(-l) mod 2^k, n = (2^k - r)*3^l               (3^l | n, 2^k | n+1)
 * and checks from n itself: v2 of the even one of n, n+1 is exactly k; the 3-part of
 * n(n+1) is exactly 3^l (3^l divides the stated one of n, n+1 and 3^(l+1) does not,
 * and 3 does not divide the other); n <= 10^D. It prints
 *   l k case digits log10n f(n)  (f to ~15 significant digits, from an exact integer ratio)
 * Exit code 1 if any row fails.
 *
 * Build: cc -O2 -o exact933 exact933.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
 * Usage: exact933 D < rows.txt
 */
#include <gmp.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: %s D < rows\n", argv[0]); return 2; }
    long D = atol(argv[1]);
    mpz_t X, m2, r, p3, n, n1, even, three_side, other, q, t, num;
    mpz_inits(X, m2, r, p3, n, n1, even, three_side, other, q, t, num, NULL);
    mpz_ui_pow_ui(X, 10, (unsigned long)D);
    char line[4096];
    int bad = 0;
    long rows = 0;
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        long l, k;
        char c;
        if (sscanf(line, "%ld %ld %c", &l, &k, &c) != 3) continue;
        rows++;
        mpz_set_ui(m2, 1);
        mpz_mul_2exp(m2, m2, (mp_bitcnt_t)k);            /* 2^k */
        mpz_ui_pow_ui(p3, 3, (unsigned long)l);           /* 3^l */
        if (!mpz_invert(r, p3, m2)) {
            if (k == 0) mpz_set_ui(r, 0); else { printf("FAIL %ld %ld %c: no inverse\n", l, k, c); bad = 1; continue; }
        }
        if (c == 'A') { mpz_mul(n, r, p3); mpz_sub_ui(n, n, 1); }
        else { mpz_sub(t, m2, r); mpz_mul(n, t, p3); }
        mpz_add_ui(n1, n, 1);
        if (c == 'A') { mpz_set(even, n); mpz_set(three_side, n1); mpz_set(other, n); }
        else { mpz_set(even, n1); mpz_set(three_side, n); mpz_set(other, n1); }
        int ok = 1;
        if (mpz_cmp_ui(n, 2) < 0 || mpz_cmp(n, X) > 0) ok = 0;
        if (ok && mpz_scan1(even, 0) != (mp_bitcnt_t)k) ok = 0;                  /* v2 exactly k */
        if (ok && !mpz_divisible_p(three_side, p3)) ok = 0;                        /* 3^l | side */
        if (ok) { mpz_divexact(q, three_side, p3); if (mpz_divisible_ui_p(q, 3)) ok = 0; } /* not 3^(l+1) */
        if (ok && mpz_divisible_ui_p(other, 3)) ok = 0;                            /* 3 does not divide other side */
        if (ok && c == 'A' && mpz_odd_p(n)) ok = 0;
        if (ok && c == 'B' && mpz_odd_p(n1)) ok = 0;
        if (!ok) { printf("FAIL %ld %ld %c\n", l, k, c); bad = 1; continue; }
        /* ratio R = 2^k 3^l / n as a double with exponent: compute floor(2^(k+200) 3^l / n) */
        mpz_mul(num, m2, p3);
        mpz_mul_2exp(num, num, 200);
        mpz_tdiv_q(q, num, n);
        long e1;
        double d1 = mpz_get_d_2exp(&e1, q);
        double lnR = log(d1) + ((double)e1 - 200.0) * log(2.0);
        long e2;
        double d2 = mpz_get_d_2exp(&e2, n);
        double lnn = log(d2) + (double)e2 * log(2.0);
        double lnf = lnR - log(lnn);
        size_t digits = mpz_sizeinbase(n, 10);
        printf("%ld %ld %c %zu %.9f %.12e\n", l, k, c, digits, lnn / log(10.0), exp(lnf));
    }
    fprintf(stderr, "exact933: %ld rows, %s\n", rows, bad ? "SOME FAILED" : "all ok");
    return bad;
}
