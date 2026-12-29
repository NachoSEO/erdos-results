/*
 * gen2.c -- second, separately written generator for Erdos #1157 (r = 3).
 *
 * Same mathematical ladder as gen.c (delete a point of minimum degree), but a
 * different algorithm and different code for every step:
 *   - isomorph rejection by canonical deletion (McKay's canonical construction
 *     path): a child H built from parent G by adding point v is kept only if v
 *     is in the Aut(H)-orbit of the canonically first minimum-degree point of H;
 *     children of one parent are then deduplicated in a per-parent table. There
 *     is no global table, so a class found from two different parents would be
 *     counted twice and the level counts would disagree with gen.c;
 *   - goodness of the new point v is tested on the (K-1)-sets Y of old points:
 *     the parent triples inside Y are m - |union of the incidence masks of the
 *     old points outside Y|, and chosen link pairs inside Y are counted;
 *   - the link of the new point is enumerated with the new degree d fixed,
 *     over a per-parent arrangement of the pairs visited from the top down.
 *
 * Usage: gen2 K S N M [outprefix]   (same meaning and output format as gen.c)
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

#define NP 18
#define NE 64

static int K, S, NTOP, MTOP, T[NP + 1];

typedef struct { int m; uint8_t a[NE], b[NE], c[NE]; } Hyp;     /* triples a<b<c */

/* ---- storage of a level: canonical triple lists packed as bytes ---- */
typedef struct { Hyp *v; long long len, cap; } List;
static void list_push(List *L, const Hyp *h) {
    if (L->len == L->cap) { L->cap = L->cap ? 2 * L->cap : 1024; L->v = realloc(L->v, sizeof(Hyp) * L->cap); }
    L->v[L->len++] = *h;
}

/* ---- nauty: canonical labelling of the incidence graph, with orbits ---- */
static int c_lab[NP + NE], c_orb[NP + NE];
static void nauty_canon(const Hyp *h, int n, Hyp *out) {
    int nv = n + h->m, mw = SETWORDSNEEDED(nv);
    static setword g[(NP + NE) * 4], cg[(NP + NE) * 4];
    int ptn[NP + NE];
    static DEFAULTOPTIONS_GRAPH(opt);
    statsblk st;
    opt.getcanon = TRUE; opt.defaultptn = FALSE;
    EMPTYGRAPH(g, mw, nv);
    for (int e = 0; e < h->m; e++) {
        ADDONEEDGE(g, h->a[e], n + e, mw);
        ADDONEEDGE(g, h->b[e], n + e, mw);
        ADDONEEDGE(g, h->c[e], n + e, mw);
    }
    for (int i = 0; i < nv; i++) { c_lab[i] = i; ptn[i] = 1; }
    ptn[n - 1] = 0; ptn[nv - 1] = 0;
    densenauty(g, c_lab, ptn, c_orb, &opt, &st, mw, nv, cg);
    int pos[NP];
    for (int i = 0; i < n; i++) pos[c_lab[i]] = i;
    /* canonical form: relabelled triples, sorted lexicographically */
    int key[NE];
    for (int e = 0; e < h->m; e++) {
        int x = pos[h->a[e]], y = pos[h->b[e]], z = pos[h->c[e]], t;
        if (x > y) { t = x; x = y; y = t; }
        if (x > z) { t = x; x = z; z = t; }
        if (y > z) { t = y; y = z; z = t; }
        key[e] = (x << 10) | (y << 5) | z;
    }
    for (int i = 1; i < h->m; i++) {          /* insertion sort */
        int k = key[i], j = i - 1;
        while (j >= 0 && key[j] > k) { key[j + 1] = key[j]; j--; }
        key[j + 1] = k;
    }
    out->m = h->m;
    for (int e = 0; e < h->m; e++) { out->a[e] = key[e] >> 10; out->b[e] = (key[e] >> 5) & 31; out->c[e] = key[e] & 31; }
}

/* ---- per-parent dedup table (small) ---- */
#define LT (1 << 16)
static Hyp *loc[LT]; static int loc_used[LT], nloc;
static Hyp locpool[LT / 2];
static uint64_t hhash(const Hyp *h) {
    uint64_t x = 0x9E3779B97F4A7C15ULL * (uint64_t)(h->m + 1);
    for (int e = 0; e < h->m; e++) { x ^= (uint64_t)((h->a[e] << 10) | (h->b[e] << 5) | h->c[e]); x *= 0xff51afd7ed558ccdULL; x ^= x >> 29; }
    return x;
}
static int hyp_eq(const Hyp *p, const Hyp *q) {
    if (p->m != q->m) return 0;
    for (int e = 0; e < p->m; e++) if (p->a[e] != q->a[e] || p->b[e] != q->b[e] || p->c[e] != q->c[e]) return 0;
    return 1;
}
static int loc_slots[LT / 2], nslots;
static void loc_clear(void) { for (int i = 0; i < nslots; i++) loc_used[loc_slots[i]] = 0; nslots = 0; nloc = 0; }
static int loc_insert_tracked(const Hyp *h) {
    if (nloc >= LT / 2) { fprintf(stderr, "local table full\n"); exit(2); }
    uint64_t i = hhash(h) & (LT - 1);
    while (loc_used[i]) { if (hyp_eq(loc[i], h)) return 0; i = (i + 1) & (LT - 1); }
    locpool[nloc] = *h; loc[i] = &locpool[nloc]; loc_used[i] = 1; loc_slots[nslots++] = (int)i; nloc++;
    return 1;
}

/* ---- the extension step ---- */
static int n_cur, v_new;
static Hyp child;
static uint64_t inc[NP];       /* inc[p]: bit e set iff triple e contains p */
static int dg[NP];
static int pa[NP * NP], pb[NP * NP], npair;
static int dtarget, npicked;
static List *outlist;
static long long n_accepted;

/* Tables for the goodness test of the new point v: a K-set containing v is
 * Y + v with Y a (K-1)-subset of the old points. ys[] lists those Y (bitmasks,
 * lexicographic order); ylist[pair] lists the Y containing that pair. Per parent,
 * slack[y] = S-1 - (parent triples inside Y), found from incidence masks; while
 * the link of v is built, used[y] counts chosen pairs inside Y. */
static uint32_t *ys; static int nys, ys_level = -1;
static int *ylist[NP * NP], ylen[NP * NP];
static int *slack, *used;

static void build_ys_rec(int start, int left, uint32_t mask) {
    if (left == 0) { ys[nys++] = mask; return; }
    for (int p = start; p <= v_new - left; p++) build_ys_rec(p + 1, left - 1, mask | (1u << p));
}
static long long choose(int a, int b) { long long r = 1; if (b < 0 || b > a) return 0; for (int i = 0; i < b; i++) r = r * (a - i) / (i + 1); return r; }
static void build_ys(void) {
    if (ys_level == n_cur) return;
    ys_level = n_cur;
    free(ys); free(slack); free(used);
    for (int i = 0; i < NP * NP; i++) { free(ylist[i]); ylist[i] = NULL; ylen[i] = 0; }
    nys = 0;
    if (n_cur < K) { ys = NULL; slack = used = NULL; return; }
    long long tot = choose(v_new, K - 1);
    ys = malloc(sizeof(uint32_t) * tot); slack = malloc(sizeof(int) * tot); used = calloc(tot, sizeof(int));
    build_ys_rec(0, K - 1, 0);
    for (int i = 0; i < npair; i++) ylist[i] = malloc(sizeof(int) * choose(v_new - 2, K - 3));
    for (int y = 0; y < nys; y++)
        for (int i = 0; i < npair; i++)
            if (((ys[y] >> pa[i]) & 1) && ((ys[y] >> pb[i]) & 1)) ylist[i][ylen[i]++] = y;
}
static void parent_slack(void) {
    for (int y = 0; y < nys; y++) {
        uint64_t u = 0;
        for (int p = 0; p < v_new; p++) if (!((ys[y] >> p) & 1)) u |= inc[p];
        int in = child.m - __builtin_popcountll(u);
        slack[y] = S - 1 - in;
        used[y] = 0;
    }
}
static int add_pair_ok(int i) {
    if (n_cur < K) return child.m + 1 <= S - 1;
    int *L = ylist[i];
    for (int j = 0; j < ylen[i]; j++) if (used[L[j]] >= slack[L[j]]) return 0;
    for (int j = 0; j < ylen[i]; j++) used[L[j]]++;
    return 1;
}
static void remove_pair(int i) {
    if (n_cur < K) return;
    int *L = ylist[i];
    for (int j = 0; j < ylen[i]; j++) used[L[j]]--;
}

static void consider(void) {
    /* child is complete: v_new has degree dtarget <= every degree */
    Hyp can;
    nauty_canon(&child, n_cur, &can);
    int mind = 1 << 30;
    for (int p = 0; p < n_cur; p++) if (dg[p] < mind) mind = dg[p];
    int w = -1;
    for (int i = 0; i < n_cur; i++) if (dg[c_lab[i]] == mind) { w = c_lab[i]; break; }
    if (c_orb[w] != c_orb[v_new]) return;           /* not the canonical deletion */
    if (loc_insert_tracked(&can)) { list_push(outlist, &can); n_accepted++; }
}

/* Link search. Positions 0..npair-1 hold pair indices ord[]; they are visited
 * from the top down, and grow() puts the pairs whose two ends are short of
 * degree dtarget ("short" points) at the top, then pairs with one short end.
 * Cuts, each of which only drops branches where a short point cannot reach
 * degree dtarget: the total shortfall must fit in 2 per remaining pick; with
 * positions 0..i left, at most 2*k2 + k1 shortfall can still be removed (k2,
 * k1 from the counts of two-short and one-short pairs at positions <= i, as
 * classified at the start; points only gain degree); each short point must
 * still lie in enough pairs at positions <= i; and a pick must leave the
 * shortfall within 2 per remaining pick. */
static int ord[NP * NP], two_le[NP * NP], one_le[NP * NP], avail_le[NP * NP][NP];

static void search(int q) {
    int left = dtarget - npicked;
    int need = 0, shortp[NP], nshort = 0;
    for (int p = 0; p < v_new; p++) {
        int s = dtarget - dg[p];
        if (s > left) return;
        if (s > 0) { need += s; shortp[nshort++] = p; }
    }
    if (need > 2 * left) return;
    if (left == 0) { consider(); return; }
    for (int pos = q; pos >= left - 1; pos--) {     /* top-down over positions */
        int k2 = two_le[pos] < left ? two_le[pos] : left;
        int k1 = one_le[pos] < left - k2 ? one_le[pos] : left - k2;
        if (2 * k2 + k1 < need) return;
        for (int j = 0; j < nshort; j++) if (dtarget - dg[shortp[j]] > avail_le[pos][shortp[j]]) return;
        int i = ord[pos];
        int a = pa[i], b = pb[i];
        int cov = (dg[a] < dtarget) + (dg[b] < dtarget);
        if (need - cov > 2 * (left - 1)) continue;
        if (!add_pair_ok(i)) continue;
        int e = child.m;
        child.a[e] = a; child.b[e] = b; child.c[e] = v_new; child.m++;
        dg[a]++; dg[b]++; dg[v_new]++; npicked++;
        search(pos - 1);
        npicked--; dg[a]--; dg[b]--; dg[v_new]--;
        child.m--;
        remove_pair(i);
    }
}

static void arrange(const int *base_deg, int d) {
    int k = 0;
    for (int want = 0; want <= 2; want++)          /* bottom: no short end; top: two */
        for (int i = 0; i < npair; i++)
            if ((base_deg[pa[i]] < d) + (base_deg[pb[i]] < d) == want) ord[k++] = i;
    for (int pos = 0; pos < npair; pos++) {
        int i = ord[pos], c = (base_deg[pa[i]] < d) + (base_deg[pb[i]] < d);
        two_le[pos] = (pos ? two_le[pos - 1] : 0) + (c == 2);
        one_le[pos] = (pos ? one_le[pos - 1] : 0) + (c == 1);
        for (int p = 0; p < v_new; p++)
            avail_le[pos][p] = (pos ? avail_le[pos - 1][p] : 0) + (pa[i] == p || pb[i] == p);
    }
}

static void grow(const Hyp *par, int n) {
    n_cur = n; v_new = n - 1;
    npair = 0;
    for (int a = 0; a < v_new; a++) for (int b = a + 1; b < v_new; b++) { pa[npair] = a; pb[npair] = b; npair++; }
    int base_deg[NP] = {0};
    for (int e = 0; e < par->m; e++) { base_deg[par->a[e]]++; base_deg[par->b[e]]++; base_deg[par->c[e]]++; }
    int dmin = T[n] - par->m; if (dmin < 0) dmin = 0;
    loc_clear();
    build_ys();
    child = *par;
    memset(inc, 0, sizeof inc);
    for (int e = 0; e < par->m; e++) { inc[par->a[e]] |= 1ULL << e; inc[par->b[e]] |= 1ULL << e; inc[par->c[e]] |= 1ULL << e; }
    parent_slack();
    for (int d = dmin; d <= npair; d++) {
        int feasible = 1;
        for (int p = 0; p < v_new; p++) if (base_deg[p] + (v_new - 1) < d) feasible = 0;
        if (!feasible) break;
        child = *par;
        memcpy(dg, base_deg, sizeof dg); dg[v_new] = 0;
        dtarget = d; npicked = 0;
        arrange(base_deg, d);
        search(npair - 1);
    }
}

static void dump(const char *prefix, int n, List *L) {
    if (!prefix) return;
    char fn[512]; snprintf(fn, sizeof fn, "%s_n%d.txt", prefix, n);
    FILE *f = fopen(fn, "w");
    for (long long j = 0; j < L->len; j++) {
        fprintf(f, "%d", L->v[j].m);
        for (int e = 0; e < L->v[j].m; e++) fprintf(f, " %c%c%c", DIG[L->v[j].a[e]], DIG[L->v[j].b[e]], DIG[L->v[j].c[e]]);
        fprintf(f, "\n");
    }
    fclose(f);
}

static void summary(int n, List *L) {
    long long by[NE + 1] = {0}; int mx = -1;
    for (long long j = 0; j < L->len; j++) { by[L->v[j].m]++; if (L->v[j].m > mx) mx = L->v[j].m; }
    printf("n=%d T=%d classes=%lld max=%d  by m:", n, T[n], L->len, mx);
    for (int m = 0; m <= NE; m++) if (by[m]) printf(" %d:%lld", m, by[m]);
    printf("\n"); fflush(stdout);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: gen2 K S N M [outprefix]\n"); return 1; }
    K = atoi(argv[1]); S = atoi(argv[2]); NTOP = atoi(argv[3]); MTOP = atoi(argv[4]);
    const char *prefix = argc > 5 ? argv[5] : NULL;
    if (NTOP > 17 || K < 3 || K > NTOP + 8) { fprintf(stderr, "bad params\n"); return 1; }
    T[NTOP] = MTOP;
    for (int n = NTOP; n > 3; n--) { int t = T[n] - (3 * T[n]) / n; T[n - 1] = t < 0 ? 0 : t; }
    printf("gen2 K=%d S=%d N=%d M=%d thresholds:", K, S, NTOP, MTOP);
    for (int n = 3; n <= NTOP; n++) printf(" T%d=%d", n, T[n]);
    printf("\n");
    List cur = {0};
    int n0 = 3;
    const char *start = getenv("START");
    if (start) {
        /* START=file STARTN=n0: begin from a stored list of pairwise non-isomorphic
           systems of level n0 ("m t1 ... tm", triples as three characters of DIG) */
        n0 = atoi(getenv("STARTN") ? getenv("STARTN") : "0");
        if (n0 < 3 || n0 >= NTOP) { fprintf(stderr, "bad STARTN\n"); return 1; }
        FILE *f = fopen(start, "r");
        if (!f) { fprintf(stderr, "cannot open %s\n", start); return 1; }
        int m;
        while (fscanf(f, "%d", &m) == 1) {
            Hyp h = {0}; h.m = m; char w[8];
            if (m > NE) { fprintf(stderr, "too many triples\n"); return 1; }
            for (int e = 0; e < m; e++) {
                int p[3];
                if (fscanf(f, "%7s", w) != 1 || strlen(w) != 3) { fprintf(stderr, "bad line\n"); return 1; }
                for (int i = 0; i < 3; i++) {
                    const char *q = strchr(DIG, w[i]);
                    if (!q || q - DIG >= n0) { fprintf(stderr, "bad point\n"); return 1; }
                    p[i] = (int)(q - DIG);
                }
                for (int i = 0; i < 2; i++) for (int j = 0; j < 2 - i; j++)
                    if (p[j] > p[j + 1]) { int t = p[j]; p[j] = p[j + 1]; p[j + 1] = t; }
                h.a[e] = p[0]; h.b[e] = p[1]; h.c[e] = p[2];
            }
            if (m < T[n0]) continue;
            Hyp c; nauty_canon(&h, n0, &c);
            list_push(&cur, &c);
        }
        fclose(f);
        printf("start: %lld systems of level %d read from %s\n", cur.len, n0, start);
        summary(n0, &cur);
    } else {
    for (int m = 0; m <= 1; m++) {                       /* level 3 */
        if (m < T[3] || m > S - 1) continue;
        Hyp h = {0}; h.m = m; h.a[0] = 0; h.b[0] = 1; h.c[0] = 2;
        list_push(&cur, &h);
    }
    summary(3, &cur); dump(prefix, 3, &cur);
    }
    for (int n = n0 + 1; n <= NTOP; n++) {
        List nxt = {0}; outlist = &nxt; n_accepted = 0;
        for (long long j = 0; j < cur.len; j++) grow(&cur.v[j], n);
        summary(n, &nxt); dump(prefix, n, &nxt);
        free(cur.v); cur = nxt;
    }
    return 0;
}
