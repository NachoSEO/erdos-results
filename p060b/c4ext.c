/* c4ext: one extension step of the min-degree generator for C4-free graphs, by canonical construction path.

   Class C(n,e,k): C4-free graphs on n vertices with e edges such that either min degree >= k+1, or min degree == k
   and the vertices of degree k are at most k+1 and pairwise have no common neighbour. Max degree <= DMAX in addition.

   Mode "ext":  c4ext ext d k DMAX  < level(n-1, f) > level(n, f+d) [the graphs of C(n, f+d, k) with min degree d]
     For every input graph H (isomorph-free, all of C(n-1, f, d-1)) and every set S of d vertices with
       - S contains every vertex of degree d-1 in H (so the new vertex x has minimum degree),
       - no two vertices of S have a common neighbour in H (no 4-cycle through x),
       - every vertex keeps degree <= DMAX,
     the graph G = H + x (N(x) = S) is output iff it lies in C(n, f+d, k) and x is in the orbit of the canonical
     deletion vertex of G: among vertices of minimum degree, those with the largest invariant, then the first one in
     nauty's canonical order. Children of the same H are deduplicated by canonical form when Aut(H) is nontrivial.
   Mode "filter": c4ext filter k DMAX [allow] < graphs > graphs in C(n,e,k) with max degree <= DMAX (used on geng output).
   Optional allow file: the list of permitted degree vectors (c_0 .. c_DMAX) for the output level (see reach.py); graphs
   whose degree vector is not listed are dropped.
   Mode "stat": prints number of graphs and min/max degree histogram.
   Graphs are graph6, n <= 64. */
#define WORDSIZE 64
#define MAXN WORDSIZE
#include <nauty/nauty.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
static int N;              /* vertices of H */
static u64 adj[64];
static int deg[64];

static int g6_decode(const char *s, u64 *a) {
    int n = s[0] - 63;
    for (int i = 0; i < n; i++) a[i] = 0;
    int k = 0; const char *p = s + 1; int bitpos = 6, cur = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            if (bitpos == 6) { cur = *p++ - 63; bitpos = 0; }
            if ((cur >> (5 - bitpos)) & 1) { a[i] |= 1ULL << j; a[j] |= 1ULL << i; }
            bitpos++; k++;
        }
    return n;
}
static void g6_write(int n, const u64 *a, FILE *f) {
    char buf[1024]; int pos = 0; buf[pos++] = (char)(n + 63);
    int cur = 0, cnt = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            cur = (cur << 1) | (int)((a[i] >> j) & 1); cnt++;
            if (cnt == 6) { buf[pos++] = (char)(cur + 63); cur = 0; cnt = 0; }
        }
    if (cnt) { cur <<= (6 - cnt); buf[pos++] = (char)(cur + 63); }
    buf[pos++] = '\n'; fwrite(buf, 1, pos, f);
}

static u64 W[65];          /* random weights for the degree-multiset invariant */
static u64 inv_of(int v, const u64 *a, const int *dg) {
    u64 s = 0, m = a[v];
    while (m) { int u = __builtin_ctzll(m); m &= m - 1; s += W[dg[u]] * (u64)(1 + __builtin_popcountll(a[u] & a[v])); }
    return s;
}

/* class test: G (n vertices, adjacency a, degrees dg) in C(n,e,k) with max degree <= dmax */
static int in_class(int n, const u64 *a, const int *dg, int k, int dmax) {
    int mn = 99, mx = 0;
    for (int i = 0; i < n; i++) { if (dg[i] < mn) mn = dg[i]; if (dg[i] > mx) mx = dg[i]; }
    if (mx > dmax || mn < k) return 0;
    if (mn > k) return 1;
    int L[64], nl = 0;
    for (int i = 0; i < n; i++) if (dg[i] == k) { L[nl++] = i; if (nl > k + 1) return 0; }
    for (int i = 0; i < nl; i++) for (int j = i + 1; j < nl; j++) if (a[L[i]] & a[L[j]]) return 0;
    return 1;
}

/* allowed degree vectors (counts of vertices of degree 0..DMAX), 6 bits per entry; nallow < 0 means no filter */
static u64 *allow = NULL; static long nallow = -1;
static int cmpu64(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }
static void load_allow(const char *fn, int dmax) {
    if (dmax > 9) { fprintf(stderr, "c4ext: degree-vector keys need DMAX <= 9\n"); exit(2); }
    FILE *f = fopen(fn, "r"); if (!f) { perror(fn); exit(2); }
    long cap = 1024; allow = malloc(sizeof(u64) * cap); nallow = 0;
    for (;;) {
        u64 key = 0; int ok = 1;
        for (int t = 0; t <= dmax; t++) { int x; if (fscanf(f, "%d", &x) != 1) { ok = 0; break; } key |= (u64)x << (6 * t); }
        if (!ok) break;
        if (nallow == cap) { cap *= 2; allow = realloc(allow, sizeof(u64) * cap); }
        allow[nallow++] = key;
    }
    fclose(f); qsort(allow, nallow, sizeof(u64), cmpu64);
}
static int vec_ok(int n, const int *dg, int dmax) {
    if (nallow < 0) return 1;
    int c[65] = {0};
    for (int i = 0; i < n; i++) c[dg[i]]++;
    u64 key = 0;
    for (int t = 0; t <= dmax; t++) key |= (u64)c[t] << (6 * t);
    return bsearch(&key, allow, nallow, sizeof(u64), cmpu64) != NULL;
}

static graph ng[MAXN], cg[MAXN];
static int lab[MAXN], ptn[MAXN], orb[MAXN];
static long long nauty_calls = 0;
static void to_nauty(int n, const u64 *a, graph *g) {
    for (int i = 0; i < n; i++) {
        setword w = 0; u64 m = a[i];
        while (m) { int j = __builtin_ctzll(m); m &= m - 1; w |= BITT[j]; }
        g[i] = w;
    }
}
static void run_nauty(int n, const u64 *a, int canon) {
    static DEFAULTOPTIONS_GRAPH(opt); statsblk st;
    opt.getcanon = canon; opt.defaultptn = TRUE;
    to_nauty(n, a, ng);
    densenauty(ng, lab, ptn, orb, &opt, &st, 1, n, cg);
    nauty_calls++;
}
static int aut_trivial(int n, const u64 *a) {
    static DEFAULTOPTIONS_GRAPH(opt); statsblk st;
    opt.getcanon = FALSE; opt.defaultptn = TRUE;
    to_nauty(n, a, ng);
    densenauty(ng, lab, ptn, orb, &opt, &st, 1, n, cg);
    nauty_calls++;
    return st.grpsize1 == 1.0 && st.grpsize2 == 0;
}

/* sibling store */
static graph *sib = NULL; static int nsib = 0, capsib = 0;

static int D, K, DMAX;
static long long n_in = 0, n_out = 0, n_cand = 0;
static int H_trivial;
static u64 Gadj[64]; static int Gdeg[64];
static u64 comp[64];

static void try_set(u64 S) {
    int n = N + 1, x = N;
    n_cand++;
    memcpy(Gadj, adj, sizeof(u64) * N); memcpy(Gdeg, deg, sizeof(int) * N);
    Gadj[x] = S; Gdeg[x] = D;
    u64 m = S;
    while (m) { int u = __builtin_ctzll(m); m &= m - 1; Gadj[u] |= 1ULL << x; Gdeg[u]++; }
    if (!in_class(n, Gadj, Gdeg, K, DMAX)) return;
    if (!vec_ok(n, Gdeg, DMAX)) return;
    /* min degree of G is D (x has degree D, all others >= D). Canonical deletion among degree-D vertices. */
    u64 best = 0; int nbest = 0; u64 M = 0;
    for (int v = 0; v < n; v++) if (Gdeg[v] == D) {
        u64 iv = inv_of(v, Gadj, Gdeg);
        if (nbest == 0 || iv > best) { best = iv; nbest = 1; M = 1ULL << v; }
        else if (iv == best) { nbest++; M |= 1ULL << v; }
    }
    if (!((M >> x) & 1)) return;
    int need_canon = (nbest > 1) || !H_trivial;
    if (need_canon) {
        run_nauty(n, Gadj, TRUE);
        int c = -1;
        for (int i = 0; i < n; i++) if ((M >> lab[i]) & 1) { c = lab[i]; break; }
        if (orb[c] != orb[x]) return;
        if (!H_trivial) {
            for (int s = 0; s < nsib; s++) if (memcmp(sib + (size_t)s * n, cg, sizeof(graph) * n) == 0) return;
            if (nsib == capsib) { capsib = capsib ? 2 * capsib : 64; sib = realloc(sib, sizeof(graph) * 64 * capsib); }
            memcpy(sib + (size_t)nsib * n, cg, sizeof(graph) * n); nsib++;
        }
    }
    g6_write(n, Gadj, stdout); n_out++;
}

static void rec(u64 chosen, u64 avail, int need) {
    if (need == 0) { try_set(chosen); return; }
    while (avail) {
        if (__builtin_popcountll(avail) < need) return;
        int v = __builtin_ctzll(avail); avail &= avail - 1;
        rec(chosen | (1ULL << v), avail & comp[v], need - 1);
    }
}

static void process_ext(void) {
    int mn = 99;
    for (int i = 0; i < N; i++) { deg[i] = __builtin_popcountll(adj[i]); if (deg[i] < mn) mn = deg[i]; }
    if (mn < D - 1) return;
    for (int i = 0; i < N; i++) {
        u64 c = 0;
        for (int j = 0; j < N; j++) if (j != i && (adj[i] & adj[j]) == 0) c |= 1ULL << j;
        comp[i] = c;
    }
    u64 must = 0, cand = 0;
    for (int i = 0; i < N; i++) {
        if (deg[i] == D - 1) must |= 1ULL << i;
        else if (deg[i] + 1 <= DMAX) cand |= 1ULL << i;
    }
    int nm = __builtin_popcountll(must);
    if (nm > D) return;
    u64 m = must;
    while (m) { int u = __builtin_ctzll(m); m &= m - 1; if ((must & ~(1ULL << u)) & ~comp[u]) return; cand &= comp[u]; }
    if (D > DMAX) return;
    H_trivial = aut_trivial(N, adj);
    nsib = 0;
    rec(must, cand, D - nm);
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: c4ext ext d k dmax [part nparts [allowfile]] | filter k dmax [allowfile] | stat\n"); return 1; }
    u64 seed = 0x9E3779B97F4A7C15ULL;
    for (int i = 0; i < 65; i++) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; W[i] = seed | 1; }
    static char line[4096];
    if (strcmp(argv[1], "ext") == 0) {
        D = atoi(argv[2]); K = atoi(argv[3]); DMAX = atoi(argv[4]);
        long long part = argc > 6 ? atoll(argv[5]) : 0, nparts = argc > 6 ? atoll(argv[6]) : 1, idx = -1;
        if (argc > 7) load_allow(argv[7], DMAX);
        while (fgets(line, sizeof line, stdin)) {
            if (line[0] < 63) continue;
            if (++idx % nparts != part) continue;
            N = g6_decode(line, adj); n_in++;
            process_ext();
        }
        fprintf(stderr, "ext d=%d k=%d dmax=%d: in %lld cand %lld out %lld nauty %lld\n", D, K, DMAX, n_in, n_cand, n_out, nauty_calls);
    } else if (strcmp(argv[1], "filter") == 0) {
        K = atoi(argv[2]); DMAX = atoi(argv[3]);
        if (argc > 4) load_allow(argv[4], DMAX);
        long long cnt = 0, kept = 0;
        while (fgets(line, sizeof line, stdin)) {
            if (line[0] < 63) continue;
            int n = g6_decode(line, adj); cnt++;
            for (int i = 0; i < n; i++) deg[i] = __builtin_popcountll(adj[i]);
            if (in_class(n, adj, deg, K, DMAX) && vec_ok(n, deg, DMAX)) { fputs(line, stdout); kept++; }
        }
        fprintf(stderr, "filter k=%d dmax=%d: in %lld kept %lld\n", K, DMAX, cnt, kept);
    } else if (strcmp(argv[1], "stat") == 0) {
        long long cnt = 0, hmin[65] = {0}, hmax[65] = {0};
        while (fgets(line, sizeof line, stdin)) {
            if (line[0] < 63) continue;
            int n = g6_decode(line, adj); cnt++; int mn = 99, mx = 0;
            for (int i = 0; i < n; i++) { int d = __builtin_popcountll(adj[i]); if (d < mn) mn = d; if (d > mx) mx = d; }
            hmin[mn]++; hmax[mx]++;
        }
        printf("%lld graphs; mindeg:", cnt);
        for (int i = 0; i < 65; i++) if (hmin[i]) printf(" %d:%lld", i, hmin[i]);
        printf("; maxdeg:");
        for (int i = 0; i < 65; i++) if (hmax[i]) printf(" %d:%lld", i, hmax[i]);
        printf("\n");
    }
    return 0;
}
