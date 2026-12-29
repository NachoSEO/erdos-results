// search236_big.c -- search for n with many representations n = p + 2^k at large n (Erdos #236).
//
// f(n) = #{k >= 0 : 2^k < n, n - 2^k prime}.
// Family: n = M*t, M = product of the odd primes <= B, t odd, 2^(L-1) < n < 2^L.
// Then every n - 2^k (k >= 1) is odd and coprime to all primes <= B.
// The numbers n - 2^k are sieved by the primes B < p <= P (residues of t updated
// incrementally), and the survivors are tested with a base-2 strong probable-prime test
// (GMP), with early abort. This is a heuristic search: it finds witnesses, it proves
// nothing about minimality. For every reported n, f(n) is recomputed over ALL k with
// mpz_probab_prime_p(m, 40) (BPSW plus 16 Miller-Rabin rounds); final certification is
// done separately by Pratt certificates (make_certs.py / verify.py).
//
// usage: search236_big L B P T t_start count [abort_after abort_min]
//   scans the odd t in [t_start, t_start + 2*count) (t_start made odd), prints
//   "HIT n f" for every n found with f(n) >= T.
#include <gmp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXK 256

static int is_small_prime(int p) {
    if (p < 2) return 0;
    for (int d = 2; d * d <= p; d++)
        if (p % d == 0) return 0;
    return 1;
}

typedef struct { uint64_t w[4]; } mask_t;

int main(int argc, char **argv) {
    if (argc < 7) {
        fprintf(stderr, "usage: %s L B P T t_start count [abort_after abort_min]\n", argv[0]);
        return 1;
    }
    int L = atoi(argv[1]), B = atoi(argv[2]), P = atoi(argv[3]), T = atoi(argv[4]);
    uint64_t tstart = strtoull(argv[5], 0, 10);
    uint64_t count = strtoull(argv[6], 0, 10);
    int abort_after = argc > 7 ? atoi(argv[7]) : 1000;
    int abort_min = argc > 8 ? atoi(argv[8]) : 0;
    if (L > MAXK) return 1;
    if ((tstart & 1) == 0) tstart++;

    mpz_t M, n, m, two, d, r, lo, hi, pw[MAXK];
    mpz_inits(M, n, m, two, d, r, lo, hi, NULL);
    mpz_set_ui(M, 1);
    for (int p = 3; p <= B; p++)
        if (is_small_prime(p)) mpz_mul_ui(M, M, p);
    mpz_set_ui(two, 2);
    for (int k = 0; k < L; k++) {
        mpz_init(pw[k]);
        mpz_ui_pow_ui(pw[k], 2, k);
    }
    mpz_ui_pow_ui(lo, 2, L - 1);
    mpz_ui_pow_ui(hi, 2, L);

    // sieve primes B < p <= P with kill masks over k = 0..L-1
    int np = 0;
    int *sp = malloc(sizeof(int) * P);
    uint32_t *res = malloc(sizeof(uint32_t) * P), *step = malloc(sizeof(uint32_t) * P);
    mask_t **kill = malloc(sizeof(mask_t *) * P);
    for (int p = B + 1; p <= P; p++) {
        if (!is_small_prime(p)) continue;
        sp[np] = p;
        kill[np] = calloc(p, sizeof(mask_t));
        uint64_t x = 1;
        for (int k = 0; k < L; k++) {
            kill[np][x].w[k >> 6] |= (uint64_t)1 << (k & 63);
            x = x * 2 % p;
        }
        uint64_t Mp = mpz_fdiv_ui(M, p);
        res[np] = (uint32_t)(Mp * (tstart % p) % p);  // n mod p for t = tstart
        step[np] = (uint32_t)(2 * Mp % p);           // t -> t + 2
        np++;
    }
    // valid k: 1..L-1 (n odd and > 2^(L-1) + 1, so n - 2^k > 1 and k = 0 gives an even number)
    mask_t valid = {{0, 0, 0, 0}};
    for (int k = 1; k < L; k++) valid.w[k >> 6] |= (uint64_t)1 << (k & 63);

    fprintf(stderr, "L=%d B=%d (log2 M = %zu) P=%d sieve primes=%d T=%d t_start=%llu count=%llu\n", L, B,
            mpz_sizeinbase(M, 2), P, np, T, (unsigned long long)tstart, (unsigned long long)count);

    uint64_t npass = 0, nhit = 0, ntests = 0;
    for (uint64_t c = 0; c < count; c++) {
        uint64_t t = tstart + 2 * c;
        mask_t mk = {{0, 0, 0, 0}};
        for (int i = 0; i < np; i++) {
            const mask_t *km = &kill[i][res[i]];
            mk.w[0] |= km->w[0]; mk.w[1] |= km->w[1]; mk.w[2] |= km->w[2]; mk.w[3] |= km->w[3];
            uint32_t rr = res[i] + step[i];
            if (rr >= (uint32_t)sp[i]) rr -= sp[i];
            res[i] = rr;
        }
        int ns = 0;
        mask_t sv;
        for (int w = 0; w < 4; w++) { sv.w[w] = valid.w[w] & ~mk.w[w]; ns += __builtin_popcountll(sv.w[w]); }
        if (ns < T) continue;
        mpz_mul_ui(n, M, t);
        if (mpz_cmp(n, lo) <= 0 || mpz_cmp(n, hi) >= 0) continue;
        npass++;
        int primes = 0, left = ns, done = 0;
        for (int w = 0; w < 4 && !done; w++) {
            uint64_t bits = sv.w[w];
            while (bits) {
                int k = w * 64 + __builtin_ctzll(bits);
                bits &= bits - 1;
                left--;
                mpz_sub(m, n, pw[k]);
                // base-2 strong probable-prime test
                mpz_sub_ui(d, m, 1);
                int s = mpz_scan1(d, 0);
                mpz_tdiv_q_2exp(d, d, s);
                mpz_powm(r, two, d, m);
                int prp = 0;
                if (mpz_cmp_ui(r, 1) == 0) prp = 1;
                else {
                    mpz_add_ui(r, r, 1);
                    if (mpz_cmp(r, m) == 0) prp = 1;
                    else {
                        mpz_sub_ui(r, r, 1);
                        for (int j = 1; j < s; j++) {
                            mpz_mul(r, r, r);
                            mpz_mod(r, r, m);
                            mpz_add_ui(r, r, 1);
                            if (mpz_cmp(r, m) == 0) { prp = 1; break; }
                            mpz_sub_ui(r, r, 1);
                            if (mpz_cmp_ui(r, 1) == 0) break;
                        }
                    }
                }
                ntests++;
                primes += prp;
                int tested = ns - left;
                if (primes + left < T || (tested == abort_after && primes < abort_min)) { done = 1; break; }
            }
        }
        if (primes >= T) {
            int f = 0;
            for (int k = 0; k < L; k++) {
                if (mpz_cmp(pw[k], n) >= 0) break;
                mpz_sub(m, n, pw[k]);
                if (mpz_probab_prime_p(m, 40)) f++;
            }
            gmp_printf("HIT %Zd %d\n", n, f);
            fflush(stdout);
            nhit++;
        }
        if ((c & 0xFFFFF) == 0xFFFFF)
            fprintf(stderr, "progress c=%llu passed=%llu tests=%llu hits=%llu\n", (unsigned long long)(c + 1),
                    (unsigned long long)npass, (unsigned long long)ntests, (unsigned long long)nhit);
    }
    fprintf(stderr, "done: count=%llu passed=%llu tests=%llu hits=%llu\n", (unsigned long long)count,
            (unsigned long long)npass, (unsigned long long)ntests, (unsigned long long)nhit);
    return 0;
}
