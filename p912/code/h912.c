/*
 * h912.c - consecutive census of h(n) = number of distinct exponents in the prime
 * factorisation of n!  (OEIS A071626, Erdos problem #912).
 *
 * Method (see README.md, "Method"):
 *   h(n) = pi(isqrt n) + #{ v >= 1 : some prime p with p*p > n has floor(n/p) = v }.
 *   State: cnt[v] = number of primes p with p*p > n and floor(n/p) = v,
 *          D = #{v : cnt[v] > 0},  Ps = pi(isqrt n).
 *   Step n-1 -> m = n:
 *     - if m = k*Q with Q prime, Q*Q > m (then Q is unique): Q moves from value k-1 to k
 *       (for k = 1, Q = m is a new prime entering with value 1);
 *     - if m = q*q with q prime: q leaves the large side (it had value q-1), Ps += 1;
 *     - otherwise nothing changes (only primes <= sqrt(m) divide m).
 *   The state at the start x0 = LO-1 is built from prime counts pi(floor(x0/i))
 *   (Lucy_Hedgehog), so a range can be started anywhere.
 *
 * Usage: h912 LO HI ALO AHI OUTPREFIX
 *   computes h(n) for x0 = LO-1 <= n <= HI; steps m in [LO, HI].
 *   Statistics, runs and first occurrences are attributed only to the range [ALO, AHI]
 *   (a run is attributed by its first element). A run is reported only if both of its
 *   ends are inside the computed range.
 *
 * Output files:
 *   OUT.summary     key=value lines (counts, sums, hashes, timing)
 *   OUT.ckpt        "n h(n)" at n = 10^j, every multiple of 10^8, and listed special points
 *   OUT.runs        every maximal strictly increasing run of length >= 5 and strictly
 *                   decreasing run of length >= 6: "inc|dec start length h(start-1) .. h(end+1)"
 *   OUT.first_inc   "L s": least start s (in ALO..AHI) of a maximal strictly increasing run of length L
 *   OUT.first_dec   same for strictly decreasing runs
 *   OUT.first_eq    same for maximal runs of equal values
 *   OUT.first_val   "v n": least n in ALO..AHI with h(n) = v
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

typedef uint64_t u64;
typedef int64_t i64;

static u64 isqrt_u64(u64 x) {
    u64 r = 0;
    if (x == 0) return 0;
    r = (u64)__builtin_sqrtl((long double)x);
    while (r * r > x) r--;
    while ((r + 1) * (r + 1) <= x) r++;
    return r;
}

/* ---------- Lucy_Hedgehog prime counting at all floor(x/i) ---------- */
static i64 *Llo, *Lhi; /* Llo[v] = pi(v) for v <= r ; Lhi[i] = pi(x/i) for i <= r */
static u64 Lx, Lr;
static void lucy(u64 x) {
    Lx = x; Lr = isqrt_u64(x);
    u64 r = Lr;
    Llo = calloc(r + 2, sizeof(i64));
    Lhi = calloc(r + 2, sizeof(i64));
    for (u64 v = 1; v <= r; v++) Llo[v] = (i64)v - 1;
    for (u64 i = 1; i <= r; i++) Lhi[i] = (i64)(x / i) - 1;
    for (u64 p = 2; p <= r; p++) {
        if (Llo[p] == Llo[p - 1]) continue;
        i64 sp = Llo[p - 1];
        u64 p2 = p * p;
        u64 imax = x / p2; if (imax > r) imax = r;
        for (u64 i = 1; i <= imax; i++) {
            u64 d = i * p;
            if (d <= r) Lhi[i] -= Lhi[d] - sp;
            else Lhi[i] -= Llo[x / d] - sp;
        }
        if (p2 <= r)
            for (u64 v = r; v >= p2; v--) Llo[v] -= Llo[v / p] - sp;
    }
}
/* pi(y) for y of the form floor(Lx/i) or y <= Lr */
static i64 PI(u64 y) {
    if (y <= Lr) return Llo[y];
    return Lhi[Lx / y];
}

/* ---------- small primes ---------- */
static uint32_t *primes; static u64 nprimes;
static void small_sieve(u64 lim) {
    char *c = calloc(lim + 1, 1);
    primes = malloc(sizeof(uint32_t) * (lim / 2 + 10));
    nprimes = 0;
    for (u64 i = 2; i <= lim; i++) {
        if (c[i]) continue;
        primes[nprimes++] = (uint32_t)i;
        for (u64 j = i * i; j <= lim; j += i) c[j] = 1;
    }
    free(c);
}

/* ---------- state ---------- */
static uint32_t *cnt; static u64 cntsz;
static i64 D = 0, Ps = 0;

static void init_state(u64 x0) {
    D = 0; Ps = 0;
    if (x0 < 2) return; /* h(1) = 0, nothing on the large side */
    lucy(x0);
    u64 s = isqrt_u64(x0);
    Ps = PI(s);
    for (u64 v = 1;; v++) {
        u64 a = x0 / v;
        if (a <= s) break;
        u64 b = x0 / (v + 1); if (b < s) b = s;
        i64 c = PI(a) - PI(b);
        if (v >= cntsz) { fprintf(stderr, "cnt overflow\n"); exit(2); }
        cnt[v] = (uint32_t)c;
        if (c > 0) D++;
    }
    free(Llo); free(Lhi);
}

/* ---------- special checkpoints ---------- */
static const u64 special[] = { /* sorted */
    10, 100, 1000, 10000, 100000,
    991433ULL, 991434ULL, 991435ULL, 991436ULL, 991437ULL, 991438ULL, 991439ULL, 1000000,
    8419584ULL, 8419585ULL, 8419590ULL, 8419591ULL, 10000000,
    1784800611ULL, 1784800612ULL, 1784800613ULL, 1784800614ULL, 1784800615ULL,
    1784800616ULL, 1784800617ULL, 1784800618ULL, 1784800619ULL,
    165493254305ULL, 165493254306ULL, 165493254313ULL, 165493254314ULL, 165493254315ULL,
    170000000000ULL, 172750000000ULL, 179943064653ULL, 180000000000ULL,
    200000000000ULL, 250000000000ULL
};

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: h912 LO HI ALO AHI OUTPREFIX\n"); return 1; }
    u64 LO = strtoull(argv[1], 0, 10), HI = strtoull(argv[2], 0, 10);
    u64 ALO = strtoull(argv[3], 0, 10), AHI = strtoull(argv[4], 0, 10);
    const char *out = argv[5];
    FILE *fdump = argc > 6 ? fopen(argv[6], "w") : NULL; /* optional: every "n h(n)" (small ranges only) */
    if (LO < 2) LO = 2;
    u64 x0 = LO - 1;
    clock_t t0 = clock();

    u64 sq = isqrt_u64(HI) + 2;
    small_sieve(sq + 10);
    cntsz = sq + 10;
    cnt = calloc(cntsz, sizeof(uint32_t));
    init_state(x0);
    double t_init = (double)(clock() - t0) / CLOCKS_PER_SEC;

    char fn[1024];
    snprintf(fn, sizeof fn, "%s.ckpt", out); FILE *fck = fopen(fn, "w");
    snprintf(fn, sizeof fn, "%s.runs", out); FILE *fru = fopen(fn, "w");
    i64 h0 = Ps + D;
    fprintf(fck, "%llu %lld init\n", (unsigned long long)x0, (long long)h0);

    /* first-occurrence tables */
    const u64 MAXL = 1u << 20;
    u64 *f_inc = calloc(MAXL, 8), *f_dec = calloc(MAXL, 8), *f_eq = calloc(MAXL, 8);
    u64 maxv = 4 * sq + 1000;
    u64 *f_val = calloc(maxv, 8);

    /* run state: start of current maximal run of each type; valid flag */
    u64 cs_inc = x0, cs_dec = x0, cs_eq = x0;
    int ok_inc = (x0 == 1), ok_dec = (x0 == 1), ok_eq = (x0 == 1);
    /* ring buffer of recent h values for printing run neighbourhoods */
    enum { RB = 64 };
    i64 ring[RB]; u64 ringn[RB];
    for (int i = 0; i < RB; i++) { ring[i] = -1; ringn[i] = 0; }
    ring[x0 % RB] = h0; ringn[x0 % RB] = x0;

    u64 n_up = 0, n_down = 0, n_zero = 0, n_bad = 0;
    unsigned __int128 sum_h = 0;
    u64 fp_hn = 0, fp_h2 = 0; /* sum of h(n)*n and h(n)^2 over [ALO, AHI], mod 2^64 */
    i64 hmax_val = -1; u64 hmax_at = 0;
    u64 longest_eq = 0, longest_eq_at = 0;
    if (x0 >= ALO && x0 <= AHI) {
        sum_h += (u64)h0; fp_hn += (u64)h0 * x0; fp_h2 += (u64)h0 * (u64)h0;
        if ((u64)h0 < maxv && f_val[h0] == 0) f_val[h0] = x0;
    }
    i64 hprev = h0;

    const u64 S = 1u << 18;
    u64 *prod = malloc(S * sizeof(u64));
    uint32_t *aux = calloc(S, sizeof(uint32_t));
    u64 si = 0;
    u64 next_ck = 100000000ULL;
    while (next_ck <= x0) next_ck += 100000000ULL;
    const u64 nspecial = sizeof(special) / sizeof(special[0]);
    while (si < nspecial && special[si] < LO) si++;
    u64 next_sp = si < nspecial ? special[si] : ~0ULL;

    for (u64 lo = LO; lo <= HI; lo += S) {
        u64 hi = lo + S; if (hi > HI + 1) hi = HI + 1;
        u64 len = hi - lo;
        u64 P = isqrt_u64(hi - 1);
        for (u64 j = 0; j < len; j++) { u64 m = lo + j; prod[j] = m & (~m + 1); }
        /* odd primes p <= P: multiply prod by p for each power of p dividing m */
        for (u64 t = 1; t < nprimes && primes[t] <= P; t++) {
            u64 p = primes[t];
            u64 st = (lo + p - 1) / p * p;
            for (u64 j = st - lo; j < len; j += p) prod[j] *= p;
            u64 pe = p * p;
            while (pe < hi) {
                u64 s2 = (lo + pe - 1) / pe * pe;
                for (u64 j = s2 - lo; j < len; j += pe) prod[j] *= p;
                if (pe > (HI + 1) / p) break;
                pe *= p;
            }
        }
        /* primes p <= P with p*p > lo: their multiples m < p*p have p as the large prime.
           primes q with q*q in [lo, hi): prime-square events.  */
        for (u64 t = 0; t < nprimes && primes[t] <= P; t++) {
            u64 p = primes[t];
            u64 p2 = p * p;
            if (p2 >= lo && p2 < hi) aux[p2 - lo] = 1; /* square marker (p >= 2, so 1 is free) */
            if (p2 > lo) {
                u64 st = (lo + p - 1) / p * p;
                u64 en = p2 < hi ? p2 : hi;
                for (u64 m = st; m < en; m += p) aux[m - lo] = (uint32_t)p;
            }
        }
        for (u64 j = 0; j < len; j++) {
            u64 m = lo + j;
            u64 pr = prod[j];
            u64 k = 0;
            if (pr != m) k = pr;                         /* large prime Q = m/pr > sqrt(m) */
            else if (aux[j] > 1) k = m / aux[j];         /* large prime in (sqrt(lo), P] */
            if (k) {
#ifndef MUT_NOLEAVE  /* negative control: forget that Q leaves its old value */
                if (k >= 2) { if (--cnt[k - 1] == 0) D--; }
#endif
                if (cnt[k]++ == 0) D++;
            } else if (aux[j] == 1) {                    /* m = q^2 */
#ifndef MUT_NOSQ     /* negative control: ignore prime squares */
                u64 q = isqrt_u64(m);
                if (--cnt[q - 1] == 0) D--;
                Ps++;
#endif
            }
            aux[j] = 0;
            i64 h = Ps + D;
            i64 d = h - hprev;
            ring[m % RB] = h; ringn[m % RB] = m;
            int attr_step = (m >= ALO && m <= AHI);
            if (d == 1) { if (attr_step) n_up++; }
            else if (d == -1) { if (attr_step) n_down++; }
            else if (d == 0) { if (attr_step) n_zero++; }
            else { n_bad++; fprintf(stderr, "BAD STEP at %llu: %lld\n", (unsigned long long)m, (long long)d); }

            /* close runs */
            if (d != 1) {
                u64 L = m - cs_inc;
                if (ok_inc && cs_inc >= ALO && cs_inc <= AHI) {
                    if (L < MAXL && f_inc[L] == 0) f_inc[L] = cs_inc;
                    if (L >= 5) {
                        fprintf(fru, "inc %llu %llu", (unsigned long long)cs_inc, (unsigned long long)L);
                        for (u64 z = cs_inc - 1; z <= m; z++) fprintf(fru, " %lld", (long long)(ringn[z % RB] == z ? ring[z % RB] : -1));
                        fprintf(fru, "\n");
                    }
                }
                cs_inc = m; ok_inc = 1;
            }
            if (d != -1) {
                u64 L = m - cs_dec;
                if (ok_dec && cs_dec >= ALO && cs_dec <= AHI) {
                    if (L < MAXL && f_dec[L] == 0) f_dec[L] = cs_dec;
                    if (L >= 6) {
                        fprintf(fru, "dec %llu %llu", (unsigned long long)cs_dec, (unsigned long long)L);
                        for (u64 z = cs_dec - 1; z <= m; z++) fprintf(fru, " %lld", (long long)(ringn[z % RB] == z ? ring[z % RB] : -1));
                        fprintf(fru, "\n");
                    }
                }
                cs_dec = m; ok_dec = 1;
            }
            if (d != 0) {
                u64 L = m - cs_eq;
                if (ok_eq && cs_eq >= ALO && cs_eq <= AHI) {
                    if (L < MAXL && f_eq[L] == 0) f_eq[L] = cs_eq;
                    if (L > longest_eq) { longest_eq = L; longest_eq_at = cs_eq; }
                }
                cs_eq = m; ok_eq = 1;
            }
            if (m >= ALO && m <= AHI) {
                sum_h += (u64)h; fp_hn += (u64)h * m; fp_h2 += (u64)h * (u64)h;
                if ((u64)h < maxv && f_val[h] == 0) f_val[h] = m;
                if (h > hmax_val) { hmax_val = h; hmax_at = m; }
            }
            if (m == next_ck) { fprintf(fck, "%llu %lld\n", (unsigned long long)m, (long long)h); next_ck += 100000000ULL; }
            else if (m == next_sp) { fprintf(fck, "%llu %lld\n", (unsigned long long)m, (long long)h); }
            if (m == next_sp) { si++; next_sp = si < nspecial ? special[si] : ~0ULL; }
            if (fdump) fprintf(fdump, "%llu %lld\n", (unsigned long long)m, (long long)h);
            hprev = h;
        }
    }
    double t_all = (double)(clock() - t0) / CLOCKS_PER_SEC;

    /* write tables */
    snprintf(fn, sizeof fn, "%s.first_inc", out); FILE *f = fopen(fn, "w");
    for (u64 L = 1; L < MAXL; L++) if (f_inc[L]) fprintf(f, "%llu %llu\n", (unsigned long long)L, (unsigned long long)f_inc[L]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.first_dec", out); f = fopen(fn, "w");
    for (u64 L = 1; L < MAXL; L++) if (f_dec[L]) fprintf(f, "%llu %llu\n", (unsigned long long)L, (unsigned long long)f_dec[L]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.first_eq", out); f = fopen(fn, "w");
    for (u64 L = 1; L < MAXL; L++) if (f_eq[L]) fprintf(f, "%llu %llu\n", (unsigned long long)L, (unsigned long long)f_eq[L]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.first_val", out); f = fopen(fn, "w");
    for (u64 v = 0; v < maxv; v++) if (f_val[v]) fprintf(f, "%llu %llu\n", (unsigned long long)v, (unsigned long long)f_val[v]);
    fclose(f);
    snprintf(fn, sizeof fn, "%s.summary", out); f = fopen(fn, "w");
    fprintf(f, "LO=%llu\nHI=%llu\nALO=%llu\nAHI=%llu\n", (unsigned long long)LO, (unsigned long long)HI,
            (unsigned long long)ALO, (unsigned long long)AHI);
    fprintf(f, "h_init=%lld at %llu\nh_end=%lld at %llu\n", (long long)h0, (unsigned long long)x0, (long long)hprev, (unsigned long long)HI);
    fprintf(f, "up=%llu\ndown=%llu\nzero=%llu\nbad_steps=%llu\n", (unsigned long long)n_up, (unsigned long long)n_down,
            (unsigned long long)n_zero, (unsigned long long)n_bad);
    fprintf(f, "sum_h_hi=%llu\nsum_h_lo=%llu\n", (unsigned long long)(sum_h >> 64), (unsigned long long)(u64)sum_h);
    fprintf(f, "fp_hn=%016llx\nfp_h2=%016llx\n", (unsigned long long)fp_hn, (unsigned long long)fp_h2);
    fprintf(f, "max_h=%lld first_at=%llu\n", (long long)hmax_val, (unsigned long long)hmax_at);
    fprintf(f, "longest_eq_run=%llu at %llu\n", (unsigned long long)longest_eq, (unsigned long long)longest_eq_at);
    fprintf(f, "open_runs inc=%llu dec=%llu eq=%llu\n", (unsigned long long)cs_inc, (unsigned long long)cs_dec, (unsigned long long)cs_eq);
    fprintf(f, "t_init=%.2f\nt_total=%.2f\n", t_init, t_all);
    fclose(f);
    fclose(fck); fclose(fru);
    return n_bad ? 3 : 0;
}
