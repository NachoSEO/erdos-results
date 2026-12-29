/* beam.c - search for small primes of each Erdos-Selfridge class r (the "+" classes of
 * OEIS A005113 and of Formal Conjectures Erdos1055.IsOfClass), level by level.
 *
 * Level r holds primes of class exactly r: the complete census list up to X0 (census.c)
 * plus the K smallest primes > X0 found of the form p = m*q - 1, where q is a node of
 * level r-1, m is even, m <= MLIM, and every prime factor of m has class <= r-1. Then
 * p+1 = m*q has largest class exactly r-1, so p has class exactly r. The candidates m*q
 * are visited in increasing order with a heap (one cursor per q), so the found set is
 * the K smallest primes of this form. This is a search: the least prime found in a class
 * is an upper bound for the least prime of that class, not claimed to be least.
 * Every reported prime comes with its chain (q, m) down to a census prime; the separate
 * verify1055.py checks those chains with exact arithmetic and primality certificates.
 *
 * Usage: beam CENSUSFILE X0 CFIRST R KSCHED OUTPREFIX [MLIM]
 *   CENSUSFILE: lines "class prime", complete for classes >= CFIRST up to X0, increasing;
 *   a line "BOUND c X" says the list of class c is complete up to X instead.
 *   Level CFIRST is census only; levels CFIRST+1..R get K generated nodes each, where
 *   KSCHED = "r1:K1,r2:K2,..." gives K = K1 for levels <= r1, K2 for levels <= r2, ...
 *   (a plain number means the same K everywhere).
 * Environment: BEAM_DUMP=D also writes every node of the levels <= D to OUTPREFIX.level<c>.txt.
 * Output: OUTPREFIX.levels.tsv (one row per level), OUTPREFIX.chains.txt (the least
 *   prime found in each level with its chain), OUTPREFIX.lowend.txt (20 smallest nodes
 *   of each level with multiplier and parent).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <gmp.h>

#define NSP 54
static uint32_t SP[NSP];
static uint8_t *mcls;               /* class of each prime <= MLIM */
static uint64_t MLIM;

/* per level, kept for all levels: parent index and multiplier.
 * Census nodes have mul = 0 and par = index into cval (their value). */
typedef struct { int32_t *par; uint32_t *mul; int n, cap; } level;
static level *Lv;
static uint64_t *cval; static int ncval, capcval;

static void lv_push(level *L, int32_t par, uint32_t mul) {
    if (L->n == L->cap) { L->cap = L->cap ? 2 * L->cap : 1024;
        L->par = realloc(L->par, sizeof(int32_t) * L->cap); L->mul = realloc(L->mul, sizeof(uint32_t) * L->cap); }
    L->par[L->n] = par; L->mul[L->n] = mul; L->n++;
}

static int maxcls_m(uint64_t m) {   /* max class of the prime factors of m (m <= MLIM) */
    int mc = 0;
    for (uint64_t l = 2; l * l <= m; l++)
        if (m % l == 0) { if (mcls[l] > mc) mc = mcls[l]; while (m % l == 0) m /= l; }
    if (m > 1 && mcls[m] > mc) mc = mcls[m];
    return mc;
}

typedef struct { double key; int32_t i; uint32_t m; } hent;
static hent *H; static int hn;
static void hpush(hent e) { int k = hn++; while (k > 0) { int p = (k - 1) / 2; if (H[p].key <= e.key) break; H[k] = H[p]; k = p; } H[k] = e; }
static hent hpop(void) { hent top = H[0], last = H[--hn]; int k = 0;
    for (;;) { int c = 2 * k + 1; if (c >= hn) break; if (c + 1 < hn && H[c + 1].key < H[c].key) c++; if (H[c].key >= last.key) break; H[k] = H[c]; k = c; }
    H[k] = last; return top; }

static uint64_t *HS; static uint64_t HSN;  /* fingerprints of accepted values (duplicates) */
static int hs_insert(uint64_t x) { if (!x) x = 1; uint64_t h = (x * 0x9E3779B97F4A7C15ULL) & (HSN - 1);
    while (HS[h]) { if (HS[h] == x) return 0; h = (h + 1) & (HSN - 1); } HS[h] = x; return 1; }

static int nks; static int ksr[64], ksk[64];
static int kfor(int r) { for (int i = 0; i < nks; i++) if (r <= ksr[i]) return ksk[i]; return ksk[nks - 1]; }

static mpz_t *sortv; static int cmpidx(const void *a, const void *b) { return mpz_cmp(sortv[*(const int *)a], sortv[*(const int *)b]); }

/* value of node (lev, i), recomputed from its chain */
static void node_value(mpz_t out, int lev, int i) {
    if (Lv[lev].mul[i] == 0) { mpz_set_ui(out, cval[Lv[lev].par[i]]); return; }
    node_value(out, lev - 1, Lv[lev].par[i]);
    mpz_mul_ui(out, out, Lv[lev].mul[i]); mpz_sub_ui(out, out, 1);
}
static void print_chain(FILE *ch, int lev, int i) {
    mpz_t v; mpz_init(v);
    node_value(v, lev, i);
    fprintf(ch, "ENTRY %d ", lev); mpz_out_str(ch, 10, v); fprintf(ch, "\n");
    while (1) {
        node_value(v, lev, i);
        fprintf(ch, "  %d ", lev); mpz_out_str(ch, 10, v); fprintf(ch, " %u\n", Lv[lev].mul[i]);
        if (Lv[lev].mul[i] == 0) break;
        i = Lv[lev].par[i]; lev--;
    }
    mpz_clear(v);
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: beam CENSUS X0 CFIRST R KSCHED OUTPREFIX [MLIM]\n"); return 1; }
    const char *cf = argv[1]; uint64_t X0 = strtoull(argv[2], 0, 10);
    int CF = atoi(argv[3]), R = atoi(argv[4]); const char *op = argv[6];
    { char *ks = strdup(argv[5]), *tok = strtok(ks, ",");
      while (tok) { char *c2 = strchr(tok, ':');
        if (c2) { *c2 = 0; ksr[nks] = atoi(tok); ksk[nks] = atoi(c2 + 1); } else { ksr[nks] = 1 << 30; ksk[nks] = atoi(tok); }
        nks++; tok = strtok(0, ","); } }
    int KMAX = 0; for (int i = 0; i < nks; i++) if (ksk[i] > KMAX) KMAX = ksk[i];
    MLIM = argc > 7 ? strtoull(argv[7], 0, 10) : 10000000ULL;
    { int k = 0; for (uint32_t p = 3; k < NSP; p += 2) { int ok = 1; for (uint32_t d = 3; d * d <= p; d += 2) if (p % d == 0) { ok = 0; break; } if (ok) SP[k++] = p; } }
    /* classes of primes <= MLIM, smallest-prime-factor sieve, increasing order */
    uint32_t *spf = calloc(MLIM + 2, sizeof(uint32_t)); mcls = calloc(MLIM + 2, 1);
    for (uint64_t i = 2; i <= MLIM + 1; i++) if (!spf[i]) { spf[i] = (uint32_t)i; if (i * i <= MLIM + 1) for (uint64_t j = i * i; j <= MLIM + 1; j += i) if (!spf[j]) spf[j] = (uint32_t)i; }
    for (uint64_t p = 2; p <= MLIM; p++) if (spf[p] == p) {
        uint64_t n = p + 1; int mc = 0;
        while (n > 1) { uint32_t l = spf[n]; if (l >= 5 && mcls[l] > mc) mc = mcls[l]; while (n % l == 0) n /= l; }
        mcls[p] = (uint8_t)(mc == 0 ? 1 : mc + 1);
    }
    free(spf);
    Lv = calloc(R + 2, sizeof(level));
    /* seed lists: lines "class prime" (increasing within a class), complete up to X0 unless a
       line "BOUND class X" gives another completeness bound for that class */
    uint64_t *bound = calloc(R + 2, sizeof(uint64_t)); int *hasb = calloc(R + 2, sizeof(int));
    { FILE *f = fopen(cf, "r"); char line[256];
      while (fgets(line, sizeof line, f)) {
          int c; unsigned long long p;
          if (sscanf(line, "BOUND %d %llu", &c, &p) == 2) { if (c <= R) { bound[c] = p; hasb[c] = 1; } continue; }
          if (sscanf(line, "%d %llu", &c, &p) != 2 || c < CF || c > R) continue;
          if (ncval == capcval) { capcval = capcval ? 2 * capcval : 1 << 16; cval = realloc(cval, sizeof(uint64_t) * capcval); }
          cval[ncval] = p; lv_push(&Lv[c], ncval, 0); ncval++; if (!hasb[c]) bound[c] = X0; }
      fclose(f); }
    HSN = 1; while (HSN < (uint64_t)4 * (KMAX + 1000)) HSN <<= 1; HS = malloc(HSN * 8);
    char fn[512];
    snprintf(fn, sizeof fn, "%s.levels.tsv", op); FILE *lo = fopen(fn, "w");
    fprintf(lo, "class\tnodes\tcensus\tK\ttests\tmin_log10\tmin_root\tmax_log10\n");
    snprintf(fn, sizeof fn, "%s.chains.txt", op); FILE *ch = fopen(fn, "w");
    snprintf(fn, sizeof fn, "%s.lowend.txt", op); FILE *le = fopen(fn, "w");
    /* current Q level: values, residues, log2 */
    int qn = Lv[CF].n; mpz_t *qv = malloc(sizeof(mpz_t) * qn); uint8_t *qres = malloc((size_t)qn * NSP); double *qlg = malloc(sizeof(double) * qn);
    for (int i = 0; i < qn; i++) { mpz_init_set_ui(qv[i], cval[Lv[CF].par[i]]); }
    print_chain(ch, CF, 0);
    mpz_t cand; mpz_init(cand);
    for (int r = CF; r < R; r++) {
        for (int i = 0; i < qn; i++) { long e; double d = mpz_get_d_2exp(&e, qv[i]); qlg[i] = log2(d) + (double)e;
            for (int j = 0; j < NSP; j++) qres[(size_t)i * NSP + j] = (uint8_t)mpz_fdiv_ui(qv[i], SP[j]); }
        level *N = &Lv[r + 1];
        int ncens = N->n, Kr = kfor(r + 1);
        int nn_cap = ncens + Kr; mpz_t *nv = malloc(sizeof(mpz_t) * nn_cap);
        for (int i = 0; i < ncens; i++) mpz_init_set_ui(nv[i], cval[N->par[i]]);
        H = malloc(sizeof(hent) * (qn + 1)); hn = 0;
        for (int i = 0; i < qn; i++) {
            uint64_t m0 = 2, XB = bound[r + 1];   /* first even m with m*q - 1 > XB (seeds cover <= XB) */
            if (XB && mpz_cmp_ui(qv[i], XB) <= 0) { uint64_t q = mpz_get_ui(qv[i]); m0 = (XB + 1) / q + 1; if (m0 & 1) m0++; }
            if (m0 <= MLIM) { hent e = { qlg[i] + log2((double)m0), i, (uint32_t)m0 }; hpush(e); }
        }
        memset(HS, 0, HSN * 8);
        uint64_t tests = 0; int got = 0;
        while (got < Kr && hn > 0) {
            hent e = hpop();
            if ((uint64_t)e.m + 2 <= MLIM) { hent e2 = { qlg[e.i] + log2((double)(e.m + 2)), e.i, e.m + 2 }; hpush(e2); }
            const uint8_t *res = qres + (size_t)e.i * NSP; int bad = 0;
            for (int j = 0; j < NSP; j++) if (((e.m % SP[j]) * res[j]) % SP[j] == 1) { bad = 1; break; }
            if (bad) continue;
            if (maxcls_m(e.m) > r) continue;
            mpz_mul_ui(cand, qv[e.i], e.m); mpz_sub_ui(cand, cand, 1);
            tests++;
            if (!mpz_probab_prime_p(cand, 24)) continue;
            uint64_t fp = mpz_get_ui(cand) ^ ((uint64_t)mpz_fdiv_ui(cand, 4294967291UL) << 1);
            if (!hs_insert(fp)) continue;
            mpz_init_set(nv[ncens + got], cand); lv_push(N, e.i, e.m); got++;
        }
        free(H);
        /* sort level r+1 by value; indices are final from here on */
        int nn = N->n; int *perm = malloc(sizeof(int) * nn); for (int i = 0; i < nn; i++) perm[i] = i;
        sortv = nv; qsort(perm, nn, sizeof(int), cmpidx);
        int32_t *np = malloc(sizeof(int32_t) * nn); uint32_t *nm = malloc(sizeof(uint32_t) * nn); mpz_t *sv = malloc(sizeof(mpz_t) * nn);
        for (int i = 0; i < nn; i++) { np[i] = N->par[perm[i]]; nm[i] = N->mul[perm[i]]; sv[i][0] = nv[perm[i]][0]; }
        free(N->par); free(N->mul); N->par = np; N->mul = nm; N->cap = nn; free(nv); free(perm);
        /* report */
        long e; double d = mpz_get_d_2exp(&e, sv[0]); double l10 = (log2(d) + e) * log10(2.0);
        d = mpz_get_d_2exp(&e, sv[nn - 1]); double h10 = (log2(d) + e) * log10(2.0);
        fprintf(lo, "%d\t%d\t%d\t%d\t%llu\t%.4f\t%.4f\t%.4f\n", r + 1, nn, ncens, Kr, (unsigned long long)tests, l10, pow(10.0, l10 / (r + 1)), h10);
        fflush(lo);
        fprintf(stderr, "class %d: nodes %d (census %d) tests %llu min 10^%.3f root %.4f\n", r + 1, nn, ncens, (unsigned long long)tests, l10, pow(10.0, l10 / (r + 1)));
        print_chain(ch, r + 1, 0); fflush(ch);
        for (int i = 0; i < nn && i < 20; i++) {
            fprintf(le, "%d %d ", r + 1, i); mpz_out_str(le, 10, sv[i]);
            if (N->mul[i]) { fprintf(le, " %u ", N->mul[i]); mpz_out_str(le, 10, qv[N->par[i]]); } else fprintf(le, " 0 census");
            fprintf(le, "\n");
        }
        fflush(le);
        if (getenv("BEAM_DUMP") && r + 1 <= atoi(getenv("BEAM_DUMP"))) {   /* optional: all nodes of low levels */
            char dn[600]; snprintf(dn, sizeof dn, "%s.level%d.txt", op, r + 1); FILE *dm = fopen(dn, "w");
            for (int i = 0; i < nn; i++) { mpz_out_str(dm, 10, sv[i]); fputc('\n', dm); }
            fclose(dm);
        }
        for (int i = 0; i < qn; i++) mpz_clear(qv[i]);
        free(qv); free(qres); free(qlg);
        qv = sv; qn = nn; qres = malloc((size_t)qn * NSP); qlg = malloc(sizeof(double) * qn);
    }
    fclose(lo); fclose(ch); fclose(le);
    return 0;
}
