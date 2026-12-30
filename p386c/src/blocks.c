/* Block search for Erdos #386, fixed k.
 *
 * Enumerates every block B = {all primes p with pa <= p <= pb}, pa <= A, whose log-sum
 * theta(B) = sum ln p is <= k ln N (+1e-6).  By the balance lemma (README) every solution
 * C(n,k) = prod B with 2k <= n <= N is such a block.  For each block it tests the exact necessary
 * condition
 *        k! * T  mod q  lies in  V_q = { x(x-1)...(x-k+1) mod q : x in Z/qZ }
 * for NQ fixed primes q (T = prod B).  A block failing any test is not C(n,k) for any n.
 * (If q happens to lie in B the test is passed automatically, since 0 is in V_q: no loss.)
 * Blocks passing all NQ tests go through NQ2 = 24 further tests (residues recomputed from scratch).
 * Survivors are written out and checked exactly (big integers) by src/exact.py.
 * The filter primes q are spaced 100000 apart above 2^20, so a block (span < 100000) contains
 * at most one of them.
 *
 * usage: blocks k D A outfile [NQ]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

static uint32_t *primes; static size_t nprimes;

static void sieve(uint64_t n) {
    uint8_t *c = calloc(n + 1, 1);
    for (uint64_t i = 2; i * i <= n; i++) if (!c[i]) for (uint64_t j = i * i; j <= n; j += i) c[j] = 1;
    size_t cnt = 0; for (uint64_t i = 2; i <= n; i++) if (!c[i]) cnt++;
    primes = malloc(cnt * sizeof(uint32_t)); nprimes = 0;
    for (uint64_t i = 2; i <= n; i++) if (!c[i]) primes[nprimes++] = (uint32_t)i;
    free(c);
}
static int isprime_small(uint64_t q) { if (q < 2) return 0; for (uint64_t d = 2; d * d <= q; d++) if (q % d == 0) return 0; return 1; }

/* Lemire fastmod for 32-bit operands */
static inline uint32_t fmod32(uint32_t a, uint64_t M, uint32_t q) {
    uint64_t lowbits = M * a; return (uint32_t)(((__uint128_t)lowbits * q) >> 64);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: blocks k D A outfile [NQ]\n"); return 1; }
    int k = atoi(argv[1]); int D = atoi(argv[2]); uint64_t A = strtoull(argv[3], 0, 10);
    const char *outf = argv[4]; int NQ = argc > 5 ? atoi(argv[5]) : 20;
    double lim = k * D * log(10.0) + 1e-6;
    uint64_t PMAX = A + (uint64_t)(3.0 * lim) + 100000;
    if (3.0 * lim + 1000 > 100000) { fprintf(stderr, "span too large for q spacing\n"); return 3; }
    sieve(PMAX);
    double *lnp = malloc(nprimes * sizeof(double));
    for (size_t i = 0; i < nprimes; i++) lnp[i] = log((double)primes[i]);
    uint32_t q[64]; uint64_t Mq[64]; uint8_t *V[64]; uint32_t kf[64];
    int nq = 0; double frac_prod = 1.0;
    for (int j = 0; nq < NQ; j++) {
        uint64_t c = (1u << 20) + (uint64_t)j * 100000; while (!isprime_small(c)) c++;
        q[nq] = (uint32_t)c; Mq[nq] = UINT64_C(0xFFFFFFFFFFFFFFFF) / c + 1;
        V[nq] = calloc(c, 1);
        for (uint64_t x = 0; x < c; x++) {
            uint64_t f = 1; for (int i = 0; i < k; i++) f = f * ((x + c - (uint64_t)i) % c) % c;
            V[nq][f] = 1;
        }
        uint64_t f = 1; for (int i = 2; i <= k; i++) f = f * i % c; kf[nq] = (uint32_t)f;
        size_t img = 0; for (uint64_t x = 0; x < c; x++) img += V[nq][x];
        frac_prod *= (double)img / c;
        nq++;
    }
    /* second-stage primes: spaced 100000 apart above 2^21 */
    int NQ2 = 24; uint32_t q2[64]; uint8_t *V2[64]; uint64_t kf2[64]; int nq2 = 0;
    for (int j = 0; nq2 < NQ2; j++) {
        uint64_t c = (1u << 21) + (uint64_t)j * 100000; while (!isprime_small(c)) c++;
        q2[nq2] = (uint32_t)c; V2[nq2] = calloc(c, 1);
        for (uint64_t x = 0; x < c; x++) {
            uint64_t f = 1; for (int i = 0; i < k; i++) f = f * ((x + c - (uint64_t)i) % c) % c;
            V2[nq2][f] = 1;
        }
        uint64_t f = 1; for (int i = 2; i <= k; i++) f = f * i % c; kf2[nq2] = f;
        nq2++;
    }
    uint64_t nstage1 = 0;
    FILE *fo = fopen(outf, "w");
    fprintf(fo, "# k=%d D=%d A=%llu NQ=%d q0=%u expected_pass_fraction=%.3e\n", k, D, (unsigned long long)A, nq, q[0], frac_prod);
    uint64_t nblocks = 0, nsurv = 0; uint32_t maxpb = 0; size_t na = 0;
    for (size_t a = 0; a < nprimes && primes[a] <= A; a++) {
        na++;
        uint32_t r[64]; for (int j = 0; j < nq; j++) r[j] = 1;
        double th = 0;
        for (size_t b = a; ; b++) {
            if (b >= nprimes) { fprintf(stderr, "PMAX too small\n"); return 2; }
            th += lnp[b];
            if (th > lim) break;
            nblocks++;
            uint32_t p = primes[b];
            if (p > maxpb) maxpb = p;
            int pass = 1;
            for (int j = 0; j < nq; j++) {
                uint32_t pm = fmod32(p, Mq[j], q[j]);
                r[j] = fmod32((uint32_t)(((uint64_t)r[j] * pm) % q[j]), Mq[j], q[j]);
            }
            for (int j = 0; j < nq; j++) {
                uint32_t t = (uint32_t)(((uint64_t)kf[j] * r[j]) % q[j]);
                if (!V[j][t]) { pass = 0; break; }
            }
            if (pass) {
                nstage1++;
                /* second stage: NQ2 more primes q2, T mod q2 recomputed from scratch over the block */
                for (int j = 0; j < nq2 && pass; j++) {
                    uint64_t t = 1;
                    for (size_t c = a; c <= b; c++) t = t * (primes[c] % q2[j]) % q2[j];
                    t = t * kf2[j] % q2[j];
                    if (!V2[j][t]) pass = 0;
                }
            }
            if (pass) { nsurv++; fprintf(fo, "%u %u %.6f\n", primes[a], p, th); }
        }
    }
    fprintf(fo, "# done k=%d starts=%zu blocks=%llu stage1=%llu survivors=%llu max_pb=%u lim=%.6f\n", k, na,
            (unsigned long long)nblocks, (unsigned long long)nstage1, (unsigned long long)nsurv, maxpb, lim);
    fclose(fo);
    printf("k=%d D=%d A=%llu starts=%zu blocks=%llu stage1=%llu survivors=%llu max_pb=%u expected_frac=%.2e\n", k, D,
           (unsigned long long)A, na, (unsigned long long)nblocks, (unsigned long long)nstage1, (unsigned long long)nsurv, maxpb, frac_prod);
    return 0;
}
