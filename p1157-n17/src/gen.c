/*
 * gen.c -- exhaustive generation of "good" 3-graphs for Erdos #1157.
 *
 * A 3-graph H on n points is (K,S)-good if no K points span S or more triples
 * (for n < K: H has at most S-1 triples). f(n;K,S) is the largest number of
 * triples of a (K,S)-good 3-graph on n points.
 *
 * Usage: gen K S N M [outprefix]
 *   Lists, up to isomorphism, every (K,S)-good 3-graph on N points with at
 *   least M triples, by adding one point at a time.
 *
 * Method (minimum-degree ladder). If H is good on n points with m >= T(n)
 * triples and w is a point of minimum degree, then deg(w) <= floor(3m/n), so
 * H - w is good on n-1 points with m - deg(w) >= T(n) - floor(3T(n)/n) =: T(n-1)
 * triples (m - floor(3m/n) is non-decreasing in m). So every such H arises from
 * some class G of level n-1 (>= T(n-1) triples) by adding a point v whose degree
 * d is at most the new degree of every old point. Children are deduplicated by
 * a canonical form computed with nauty on the point/triple incidence graph.
 *
 * Output: per level, the number of classes by number of triples; with an
 * outprefix, the class list of each level is written to <outprefix>_n<n>.txt,
 * one class per line: "m t1 t2 ... tm", each triple as three hex digits.
 *
 * Restart from a stored level (added for f_3(17;7,5)): with the environment
 * variables START=<file> and STARTN=<n0>, the program reads the systems of
 * level n0 from <file> (same format as the output, one system per line,
 * pairwise non-isomorphic), keeps those with at least T(n0) triples, and
 * extends from there; nothing else changes.
 * Output points are written with the characters 0-9a-z (point 16 is 'g').
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "nauty/nauty.h"

/* point labels: 0-9 then a-z (points 0..17 use 0-9a-h; for n <= 16 this is plain hex) */
static const char DIG[] = "0123456789abcdefghijklmnopqrstuvwxyz";

#define PMAXN 18          /* points */
#define PMAXM 80          /* triples */
#define MAXT 816         /* C(18,3) */

static int K, S, NTOP, MTOP;
static int T[PMAXN + 1];
static long long binom_[40][40];
static long long binom(int a, int b) { return (b < 0 || a < 0 || b > a) ? 0 : binom_[a][b]; }

/* triple index (colex) <-> points */
static int tri_pts[MAXT][3];
static int tri_idx[PMAXN][PMAXN][PMAXN];
static int ntri;

/* for each triple, the colex ranks of the K-subsets of [0,PMAXN) containing it, sorted */
static int *sup_list[MAXT];
static int sup_len[MAXT];

static void init_tables(void) {
    for (int a = 0; a < 40; a++) {
        binom_[a][0] = 1;
        for (int b = 1; b <= a; b++) binom_[a][b] = binom_[a - 1][b - 1] + (b <= a - 1 ? binom_[a - 1][b] : 0);
    }
    ntri = 0;
    for (int c = 2; c < PMAXN; c++)
        for (int b = 1; b < c; b++)
            for (int a = 0; a < b; a++) {
                tri_pts[ntri][0] = a; tri_pts[ntri][1] = b; tri_pts[ntri][2] = c;
                tri_idx[a][b][c] = ntri;
                ntri++;
            }
    /* enumerate K-subsets of [0,PMAXN) in colex order; rank = sum C(c_i, i+1) */
    if (K < 3) return;
    int comb[32];
    for (int i = 0; i < K; i++) comb[i] = i;
    long long total = binom(PMAXN, K);
    for (int t = 0; t < ntri; t++) { sup_len[t] = 0; sup_list[t] = malloc(sizeof(int) * binom(PMAXN - 3, K - 3)); }
    for (long long r = 0; r < total; r++) {
        long long rank = 0;
        for (int i = 0; i < K; i++) rank += binom(comb[i], i + 1);
        if (rank != r) { fprintf(stderr, "rank mismatch\n"); exit(1); }
        for (int i = 0; i < K; i++)
            for (int j = i + 1; j < K; j++)
                for (int l = j + 1; l < K; l++) {
                    int t = tri_idx[comb[i]][comb[j]][comb[l]];
                    sup_list[t][sup_len[t]++] = (int)r;
                }
        /* next combination in colex order */
        int i = 0;
        while (i < K - 1 && comb[i] + 1 == comb[i + 1]) { comb[i] = i; i++; }
        comb[i]++;
    }
}

/* ---------- class storage and hash set ---------- */
typedef struct { int m; uint16_t t[PMAXM]; } Cls;   /* sorted triple indices */

typedef struct {
    Cls *v; long long len, cap;
    long long *tab; long long tabsz;
} Level;

static uint64_t hash_cls(const Cls *c) {
    uint64_t h = 1469598103934665603ULL ^ (uint64_t)c->m;
    for (int i = 0; i < c->m; i++) { h ^= c->t[i]; h *= 1099511628211ULL; }
    return h;
}

static void level_init(Level *L) {
    L->len = 0; L->cap = 1024; L->v = malloc(sizeof(Cls) * L->cap);
    L->tabsz = 1 << 12; L->tab = malloc(sizeof(long long) * L->tabsz);
    for (long long i = 0; i < L->tabsz; i++) L->tab[i] = -1;
}

static void level_rehash(Level *L) {
    long long nsz = L->tabsz * 2;
    long long *nt = malloc(sizeof(long long) * nsz);
    for (long long i = 0; i < nsz; i++) nt[i] = -1;
    for (long long j = 0; j < L->len; j++) {
        uint64_t h = hash_cls(&L->v[j]) & (nsz - 1);
        while (nt[h] >= 0) h = (h + 1) & (nsz - 1);
        nt[h] = j;
    }
    free(L->tab); L->tab = nt; L->tabsz = nsz;
}

static int level_insert(Level *L, const Cls *c) {
    if (2 * (L->len + 1) > L->tabsz) level_rehash(L);
    uint64_t h = hash_cls(c) & (L->tabsz - 1);
    while (L->tab[h] >= 0) {
        Cls *o = &L->v[L->tab[h]];
        if (o->m == c->m && memcmp(o->t, c->t, sizeof(uint16_t) * c->m) == 0) return 0;
        h = (h + 1) & (L->tabsz - 1);
    }
    if (L->len == L->cap) { L->cap *= 2; L->v = realloc(L->v, sizeof(Cls) * L->cap); }
    L->v[L->len] = *c;
    L->tab[h] = L->len;
    L->len++;
    return 1;
}

/* ---------- canonical form via nauty ---------- */
static int cmp_u16(const void *a, const void *b) { return (int)*(const uint16_t *)a - (int)*(const uint16_t *)b; }

static void canon(int n, int m, int tris[][3], Cls *out) {
    int nv = n + m;
    int mw = SETWORDSNEEDED(nv);
    static graph g[PMAXN + PMAXM + 4][4], cg[PMAXN + PMAXM + 4][4];
    graph *G = (graph *)g, *CG = (graph *)cg;
    int lab[PMAXN + PMAXM + 4], ptn[PMAXN + PMAXM + 4], orb[PMAXN + PMAXM + 4];
    static DEFAULTOPTIONS_GRAPH(opt);
    statsblk st;
    opt.getcanon = TRUE; opt.defaultptn = FALSE;
    nauty_check(WORDSIZE, mw, nv, NAUTYVERSIONID);
    EMPTYGRAPH(G, mw, nv);
    for (int e = 0; e < m; e++)
        for (int j = 0; j < 3; j++) ADDONEEDGE(G, tris[e][j], n + e, mw);
    for (int i = 0; i < nv; i++) { lab[i] = i; ptn[i] = 1; }
    ptn[n - 1] = 0; if (m > 0) ptn[nv - 1] = 0;
    densenauty(G, lab, ptn, orb, &opt, &st, mw, nv, CG);
    int newlab[PMAXN];
    for (int i = 0; i < n; i++) newlab[lab[i]] = i;
    out->m = m;
    for (int e = 0; e < m; e++) {
        int x = newlab[tris[e][0]], y = newlab[tris[e][1]], z = newlab[tris[e][2]], tmp;
        if (x > y) { tmp = x; x = y; y = tmp; }
        if (y > z) { tmp = y; y = z; z = tmp; }
        if (x > y) { tmp = x; x = y; y = tmp; }
        out->t[e] = (uint16_t)tri_idx[x][y][z];
    }
    qsort(out->t, m, sizeof(uint16_t), cmp_u16);
}

/* ---------- extension search ---------- */
static int cur_n;            /* child size; new point v = cur_n - 1 */
static int pm;               /* parent triples */
static int ptris[PMAXM][3];
static int deg[PMAXN];        /* current degrees in child (old points) */
static int cnt[48620];       /* triples inside each K-set of the child's point set; C(18,9) = 48620 is the largest C(PMAXN,K) */
static int pairs[200][2], npairs;
static int chosen[PMAXN * PMAXN], nchosen;
static int target_d;
static Level *outL;
static long long leaves;

static int kset_limit(void) { return (int)binom(cur_n, K); }

static int try_add(int t) {  /* returns 1 and updates counters if the triple keeps goodness */
    if (cur_n < K) { return (pm + nchosen + 1 <= S - 1); }
    int lim = kset_limit();
    int *L = sup_list[t];
    for (int i = 0; i < sup_len[t] && L[i] < lim; i++) if (cnt[L[i]] + 1 > S - 1) return 0;
    for (int i = 0; i < sup_len[t] && L[i] < lim; i++) cnt[L[i]]++;
    return 1;
}
static void undo_add(int t) {
    if (cur_n < K) return;
    int lim = kset_limit();
    int *L = sup_list[t];
    for (int i = 0; i < sup_len[t] && L[i] < lim; i++) cnt[L[i]]--;
}

static void emit(void) {
    int n = cur_n, m = pm + nchosen;
    int tris[PMAXM][3];
    for (int e = 0; e < pm; e++) memcpy(tris[e], ptris[e], sizeof(int) * 3);
    for (int i = 0; i < nchosen; i++) {
        tris[pm + i][0] = pairs[chosen[i]][0]; tris[pm + i][1] = pairs[chosen[i]][1]; tris[pm + i][2] = n - 1;
    }
    Cls c; canon(n, m, tris, &c);
    level_insert(outL, &c);
    leaves++;
}

/* Search for the link of the new point v with exactly target_d pairs.
 * An old point u is "needy" if deg[u] < target_d; it must end with degree
 * >= target_d. Pairs are ordered per (parent, d): both ends needy at the start,
 * then one, then none. The three prunings below only cut branches in which some
 * needy point cannot reach degree target_d, so no admissible link is lost:
 *  (1) total need > 2 * (picks left);
 *  (2) with only pairs q.. available, at most 2*min(r, n2[q]) + min(rest, n1[q])
 *      units of need can still be covered (n2, n1: pairs from q on with two or
 *      one ends needy at the start; a point never becomes needy later);
 *  (3) a needy point needs more pairs than contain it from q on (rem[q][u]);
 *  (4) a pick covering c needy ends must leave need - c <= 2 * (r - 1). */
static int rem[200][PMAXN], n2[201], n1[201];

static void dfs(int p) {
    int v = cur_n - 1;
    int r = target_d - nchosen;          /* picks left */
    int need = 0, needy[PMAXN], nneedy = 0;
    for (int u = 0; u < v; u++) {
        int nd = target_d - deg[u];
        if (nd > 0) { if (nd > r) return; need += nd; needy[nneedy++] = u; }
    }
    if (need > 2 * r) return;                                            /* (1) */
    if (r == 0) { emit(); return; }
    for (int q = p; q < npairs; q++) {
        if (npairs - q < r) return;
        int x = r < n2[q] ? r : n2[q], y = r - x < n1[q] ? r - x : n1[q];
        if (2 * x + y < need) return;                                    /* (2) */
        for (int i = 0; i < nneedy; i++)
            if (target_d - deg[needy[i]] > rem[q][needy[i]]) return;     /* (3) */
        int a = pairs[q][0], b = pairs[q][1];
        int c = (deg[a] < target_d) + (deg[b] < target_d);
        if (need - c > 2 * (r - 1)) continue;                            /* (4) */
        int t = tri_idx[a][b][v];
        if (!try_add(t)) continue;
        deg[a]++; deg[b]++;
        chosen[nchosen++] = q;
        dfs(q + 1);
        nchosen--;
        deg[a]--; deg[b]--;
        undo_add(t);
    }
}

static void order_pairs(const int *pdeg, int v, int d) {
    npairs = 0;
    for (int cls = 2; cls >= 0; cls--)
        for (int b = 1; b < v; b++)
            for (int a = 0; a < b; a++)
                if ((pdeg[a] < d) + (pdeg[b] < d) == cls) { pairs[npairs][0] = a; pairs[npairs][1] = b; npairs++; }
    for (int u = 0; u < v; u++) rem[npairs][u] = 0;
    n2[npairs] = n1[npairs] = 0;
    for (int q = npairs - 1; q >= 0; q--) {
        for (int u = 0; u < v; u++) rem[q][u] = rem[q + 1][u] + (pairs[q][0] == u || pairs[q][1] == u);
        int c = (pdeg[pairs[q][0]] < d) + (pdeg[pairs[q][1]] < d);
        n2[q] = n2[q + 1] + (c == 2);
        n1[q] = n1[q + 1] + (c == 1);
    }
}

static void extend(const Cls *par, int n) {
    cur_n = n;
    pm = par->m;
    for (int e = 0; e < pm; e++) memcpy(ptris[e], tri_pts[par->t[e]], sizeof(int) * 3);
    int v = n - 1;
    npairs = 0;
    for (int b = 1; b < v; b++) for (int a = 0; a < b; a++) { pairs[npairs][0] = a; pairs[npairs][1] = b; npairs++; }
    int pdeg[PMAXN] = {0};
    for (int e = 0; e < pm; e++) for (int j = 0; j < 3; j++) pdeg[ptris[e][j]]++;
    if (n >= K) {
        int lim = kset_limit();
        memset(cnt, 0, sizeof(int) * lim);
        for (int e = 0; e < pm; e++) {
            int t = par->t[e]; int *L = sup_list[t];
            for (int i = 0; i < sup_len[t] && L[i] < lim; i++) cnt[L[i]]++;
        }
    }
    int dlo = T[n] - pm; if (dlo < 0) dlo = 0;
    int dmax = npairs;
    for (int d = dlo; d <= dmax; d++) {
        /* the new point must have minimum degree: d <= deg of every old point after adding,
           and an old point gains at most min(d, v-1) */
        int ok = 1;
        for (int u = 0; u < v; u++) if (pdeg[u] + (d < v - 1 ? d : v - 1) < d) { ok = 0; break; }
        if (!ok) break;   /* larger d only harder */
        for (int u = 0; u < v; u++) deg[u] = pdeg[u];
        order_pairs(pdeg, v, d);
        target_d = d; nchosen = 0;
        dfs(0);
    }
}

static void write_level(const char *prefix, int n, Level *L) {
    if (!prefix) return;
    char fn[512]; snprintf(fn, sizeof fn, "%s_n%d.txt", prefix, n);
    FILE *f = fopen(fn, "w");
    for (long long j = 0; j < L->len; j++) {
        Cls *c = &L->v[j];
        fprintf(f, "%d", c->m);
        for (int e = 0; e < c->m; e++) {
            int *p = tri_pts[c->t[e]];
            fprintf(f, " %c%c%c", DIG[p[0]], DIG[p[1]], DIG[p[2]]);
        }
        fprintf(f, "\n");
    }
    fclose(f);
}

static void report(int n, Level *L) {
    long long byM[PMAXM + 1] = {0}; int mx = -1;
    for (long long j = 0; j < L->len; j++) { byM[L->v[j].m]++; if (L->v[j].m > mx) mx = L->v[j].m; }
    printf("n=%d T=%d classes=%lld max=%d  by m:", n, T[n], L->len, mx);
    for (int m = 0; m <= PMAXM; m++) if (byM[m]) printf(" %d:%lld", m, byM[m]);
    printf("\n"); fflush(stdout);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: gen K S N M [outprefix]\n"); return 1; }
    K = atoi(argv[1]); S = atoi(argv[2]); NTOP = atoi(argv[3]); MTOP = atoi(argv[4]);
    const char *prefix = argc > 5 ? argv[5] : NULL;
    if (NTOP > PMAXN || K > 16 || K < 3) { fprintf(stderr, "bad params\n"); return 1; }
    init_tables();
    T[NTOP] = MTOP;
    for (int n = NTOP; n > 3; n--) { T[n - 1] = T[n] - (3 * T[n]) / n; if (T[n - 1] < 0) T[n - 1] = 0; }
    printf("gen K=%d S=%d N=%d M=%d thresholds:", K, S, NTOP, MTOP);
    for (int n = 3; n <= NTOP; n++) printf(" T%d=%d", n, T[n]);
    printf("\n");
    Level prev; level_init(&prev);
    int n0 = 3;
    const char *start = getenv("START");
    if (start) {
        /* START=file STARTN=n0: begin from a stored class list of level n0
           (one system per line, "m t1 ... tm", triples as three characters of DIG) */
        n0 = atoi(getenv("STARTN") ? getenv("STARTN") : "0");
        if (n0 < 3 || n0 >= NTOP) { fprintf(stderr, "bad STARTN\n"); return 1; }
        FILE *f = fopen(start, "r");
        if (!f) { fprintf(stderr, "cannot open %s\n", start); return 1; }
        int m;
        while (fscanf(f, "%d", &m) == 1) {
            int tris[PMAXM][3]; char w[8];
            for (int e = 0; e < m; e++) {
                if (fscanf(f, "%7s", w) != 1 || strlen(w) != 3) { fprintf(stderr, "bad line\n"); return 1; }
                for (int i = 0; i < 3; i++) {
                    const char *q = strchr(DIG, w[i]);
                    if (!q || q - DIG >= n0) { fprintf(stderr, "bad point\n"); return 1; }
                    tris[e][i] = (int)(q - DIG);
                }
                /* sort the triple */
                for (int i = 0; i < 2; i++) for (int j = 0; j < 2 - i; j++)
                    if (tris[e][j] > tris[e][j + 1]) { int t = tris[e][j]; tris[e][j] = tris[e][j + 1]; tris[e][j + 1] = t; }
            }
            if (m < T[n0]) continue;
            Cls c; canon(n0, m, tris, &c); level_insert(&prev, &c);
        }
        fclose(f);
        printf("start: %lld classes of level %d read from %s\n", prev.len, n0, start);
        report(n0, &prev);
    } else {
    /* level 3: empty or one triple */
    for (int m = 0; m <= 1; m++) {
        if (m < T[3]) continue;
        if (m > S - 1) continue;
        int tris[1][3] = {{0, 1, 2}};
        Cls c; canon(3, m, tris, &c); level_insert(&prev, &c);
    }
    report(3, &prev); write_level(prefix, 3, &prev);
    }
    for (int n = n0 + 1; n <= NTOP; n++) {
        Level cur; level_init(&cur); outL = &cur; leaves = 0;
        for (long long j = 0; j < prev.len; j++) extend(&prev.v[j], n);
        report(n, &cur);
        printf("   (extensions tried: %lld)\n", leaves);
        write_level(prefix, n, &cur);
        free(prev.v); free(prev.tab);
        prev = cur;
    }
    return 0;
}
