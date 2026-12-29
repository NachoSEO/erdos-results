/* Strong chromatic index check for Erdos #149, Delta = 4.
   Reads graph6 from stdin (e.g. geng output). For each graph with maximum degree exactly 4:
   builds the conflict graph on edges (two edges conflict iff they share a vertex or some edge joins them,
   i.e. adjacency in L(G)^2), then decides col <= 19 (DSATUR greedy, then exact DSATUR branch and bound),
   and if not, col <= 20 (exact). A graph needing > 20 is a counterexample and is printed.
   Output: counts of graphs by class, and every graph with sq = 20 is written to stdout if -p.
   Exact search: classic DSATUR backtracking with a colour bound K (colouring exists iff search succeeds). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 64
#define MAXE 160
typedef unsigned __int128 u128;
static int n, m, eu[MAXE], ev[MAXE];
static u128 conf[MAXE];
static int colr[MAXE];
static u128 usedmask[MAXE]; /* not used */
static long long nodes;

static int parse(const char *s, uint64_t *adj) {
    int k = 0; n = s[k++] - 63; if (n > 62) return -1;
    memset(adj, 0, sizeof(uint64_t) * n);
    int bit = 0, val = 0, left = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (left == 0) { val = s[k++] - 63; left = 6; }
        left--; if ((val >> left) & 1) { adj[i] |= 1ULL << j; adj[j] |= 1ULL << i; }
    }
    (void)bit; return 0;
}
/* sat[e]: bitmask of colours (<=32) used by coloured conflict-neighbours */
static int K;
static int dsatur_rec(int ncol, uint32_t *sat, int depth) {
    nodes++;
    if (depth == m) return 1;
    int best = -1, bs = -1, bd = -1;
    for (int e = 0; e < m; e++) if (colr[e] < 0) {
        int s = __builtin_popcount(sat[e]);
        if (s > bs || (s == bs && 0)) { bs = s; best = e; }
    }
    if (bs >= K) return 0;
    (void)bd;
    int e = best;
    int lim = ncol < K ? ncol + 1 : K;      /* symmetry: at most one new colour */
    for (int c = 0; c < lim; c++) if (!((sat[e] >> c) & 1)) {
        colr[e] = c;
        uint32_t saved[MAXE]; memcpy(saved, sat, sizeof(uint32_t) * m);
        for (int f = 0; f < m; f++) if (colr[f] < 0 && ((conf[e] >> f) & 1)) sat[f] |= 1u << c;
        if (dsatur_rec(c == ncol ? ncol + 1 : ncol, sat, depth + 1)) return 1;
        memcpy(sat, saved, sizeof(uint32_t) * m);
        colr[e] = -1;
    }
    return 0;
}
static int colourable(int k) { K = k; uint32_t sat[MAXE] = {0}; for (int e = 0; e < m; e++) colr[e] = -1; return dsatur_rec(0, sat, 0); }
static int greedy(void) { /* DSATUR greedy, returns colours used */
    uint32_t sat[MAXE] = {0}; int used = 0;
    for (int e = 0; e < m; e++) colr[e] = -1;
    for (int t = 0; t < m; t++) {
        int best = -1, bs = -1;
        for (int e = 0; e < m; e++) if (colr[e] < 0) { int s = __builtin_popcount(sat[e]); if (s > bs) { bs = s; best = e; } }
        int c = 0; while ((sat[best] >> c) & 1) c++;
        if (c >= 32) return 99;
        colr[best] = c; if (c + 1 > used) used = c + 1;
        for (int f = 0; f < m; f++) if (colr[f] < 0 && ((conf[best] >> f) & 1)) sat[f] |= 1u << c;
    }
    return used;
}
static int check_colouring(int k) { /* verify colr is a proper strong colouring with < k colours */
    for (int e = 0; e < m; e++) { if (colr[e] < 0 || colr[e] >= k) return 0;
        for (int f = e + 1; f < m; f++) if (((conf[e] >> f) & 1) && colr[e] == colr[f]) return 0; }
    return 1;
}
int main(int argc, char **argv) {
    int printall = argc > 1 && !strcmp(argv[1], "-p"); int exactmode = argc > 1 && !strcmp(argv[1], "-x"); long long hist[64] = {0};
    char line[512]; uint64_t adj[MAXN];
    long long total = 0, skipped = 0, le19 = 0, eq20 = 0, gt20 = 0, exact = 0, maxgreedy = 0;
    while (fgets(line, sizeof line, stdin)) {
        size_t L = strlen(line); while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
        if (!L || line[0] == '>') continue;
        if (parse(line, adj)) { fprintf(stderr, "bad %s\n", line); return 2; }
        total++;
        int D = 0; for (int i = 0; i < n; i++) { int d = __builtin_popcountll(adj[i]); if (d > D) D = d; }
        if (D != 4) { skipped++; continue; }
        m = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if ((adj[i] >> j) & 1) { eu[m] = i; ev[m] = j; m++; }
        if (m > 128) { fprintf(stderr, "too many edges\n"); return 2; }
        for (int e = 0; e < m; e++) { conf[e] = 0;
            uint64_t ce = adj[eu[e]] | adj[ev[e]] | (1ULL << eu[e]) | (1ULL << ev[e]);   /* closed nbhd of edge e */
            for (int f = 0; f < m; f++) if (f != e && (((ce >> eu[f]) & 1) || ((ce >> ev[f]) & 1))) conf[e] |= (u128)1 << f; }
        /* f conflicts with e iff an endpoint of f is in N[u] or N[v]: shares a vertex or joined by an edge */
        int g = greedy(); if (g > maxgreedy) maxgreedy = g;
        if (exactmode) { int k = g; while (k > 1 && colourable(k - 1)) k--; if (!colourable(k) || !check_colouring(k)) { fprintf(stderr, "BUG x\n"); return 3; } hist[k]++; continue; }
        if (g <= 19) { if (!check_colouring(19)) { fprintf(stderr, "BUG greedy %s\n", line); return 3; } le19++; continue; }
        exact++;
        if (colourable(19)) { if (!check_colouring(19)) { fprintf(stderr, "BUG exact %s\n", line); return 3; } le19++; continue; }
        if (colourable(20)) { if (!check_colouring(20)) { fprintf(stderr, "BUG exact20 %s\n", line); return 3; } eq20++; if (printall) printf("SQ20 %s\n", line); continue; }
        gt20++; printf("COUNTEREXAMPLE %s\n", line); fflush(stdout);
    }
    if (exactmode) { for (int k = 0; k < 64; k++) if (hist[k]) fprintf(stderr, "sq=%d: %lld\n", k, hist[k]); }
    fprintf(stderr, "total %lld skipped(D!=4) %lld  sq<=19 %lld  sq=20 %lld  sq>20 %lld  exact_calls %lld  max_greedy %lld  nodes %lld\n",
            total, skipped, le19, eq20, gt20, exact, maxgreedy, nodes);
    return 0;
}
