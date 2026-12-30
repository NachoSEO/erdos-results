/* star: rebuild C4-free graphs G with N vertices, E edges and maximum degree D from R = G - N[v], v of degree D.

   Let v have degree D = max degree, Y = N(v) = {y_1..y_D}, R = G - N[v] (r = N-1-D vertices). In a C4-free graph:
     - Y spans a matching (m edges, m <= D/2): a vertex of Y with two neighbours in Y closes a C4 through v;
     - every vertex of R has at most one neighbour in Y (two would close a C4 through v);
   so with A_i = N(y_i) ∩ R the sets A_i are pairwise disjoint, and E = D + m + sum|A_i| + e(R).
   The 4-cycles of G that meet Y are exactly: two vertices of some A_i with a common neighbour in R; and, for a matched
   pair y_i y_j, an edge of R between A_i and A_j.  (A vertex of R in two A_i's, or a vertex of Y adjacent to two others,
   is already excluded.)  Degrees: deg(y_i) = 1 + [y_i matched] + |A_i|, deg(u) = deg_R(u) + [u in some A_i] for u in R;
   all must lie in [DMIN, D].

   usage: star N E D DMIN < R-graphs (graph6, r vertices)  > G graphs (graph6, N vertices), one per solution found
   (solutions are found up to the symmetries of Y: matched pairs are used in order, unmatched vertices in order;
   duplicates up to isomorphism remain and are removed afterwards with labelg).
   Every output graph is re-checked: N vertices, E edges, no 4-cycle, degrees in [DMIN, D]. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;

static int NN, EE, DD, DMIN;
static int r; static u64 radj[64]; static int rdeg[64];
static u64 conflict[64];     /* u's conflicts: vertices sharing a neighbour with u in R */
static int m;                /* matching size: pairs (0,1),(2,3),...,(2m-2,2m-1) */
static u64 A[16]; static u64 F[16]; static int cap[16], lo[16];
static int need_total, order[64];
static long long nsol = 0, nodes = 0, nin = 0;

static int g6_decode(const char *s, u64 *a) {
    int n = s[0] - 63;
    for (int i = 0; i < n; i++) a[i] = 0;
    const char *p = s + 1; int bitpos = 6, cur = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            if (bitpos == 6) { cur = *p++ - 63; bitpos = 0; }
            if ((cur >> (5 - bitpos)) & 1) { a[i] |= 1ULL << j; a[j] |= 1ULL << i; }
            bitpos++;
        }
    return n;
}
static void g6_write(int n, const u64 *a) {
    char buf[1024]; int pos = 0; buf[pos++] = (char)(n + 63);
    int cur = 0, cnt = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            cur = (cur << 1) | (int)((a[i] >> j) & 1); cnt++;
            if (cnt == 6) { buf[pos++] = (char)(cur + 63); cur = 0; cnt = 0; }
        }
    if (cnt) { cur <<= (6 - cnt); buf[pos++] = (char)(cur + 63); }
    buf[pos++] = '\n'; fwrite(buf, 1, pos, stdout);
}

static void emit(void) {
    /* vertices: 0..r-1 = R, r = v, r+1+i = y_i */
    int n = NN; u64 g[64]; memset(g, 0, sizeof g);
    for (int u = 0; u < r; u++) g[u] = radj[u];
    int v = r;
    for (int i = 0; i < DD; i++) { int y = r + 1 + i; g[v] |= 1ULL << y; g[y] |= 1ULL << v; }
    for (int p = 0; p < m; p++) { int a = r + 1 + 2 * p, b = a + 1; g[a] |= 1ULL << b; g[b] |= 1ULL << a; }
    for (int i = 0; i < DD; i++) {
        int y = r + 1 + i; u64 s = A[i];
        while (s) { int u = __builtin_ctzll(s); s &= s - 1; g[y] |= 1ULL << u; g[u] |= 1ULL << y; }
    }
    long e2 = 0;
    for (int i = 0; i < n; i++) {
        int d = __builtin_popcountll(g[i]); e2 += d;
        if (d < DMIN || d > DD) { fprintf(stderr, "BUG degree\n"); exit(3); }
        for (int j = i + 1; j < n; j++) if (__builtin_popcountll(g[i] & g[j]) > 1) { fprintf(stderr, "BUG C4\n"); exit(3); }
    }
    if (e2 != 2L * EE) { fprintf(stderr, "BUG edges %ld\n", e2 / 2); exit(3); }
    g6_write(n, g); nsol++;
}

/* assign R-vertices order[idx..] to a class 0..DD-1 or to none; left = how many more must be assigned */
static void dfs(int idx, int left) {
    nodes++;
    if (left < 0) return;
    if (idx == r) {
        if (left) return;
        for (int i = 0; i < DD; i++) if (__builtin_popcountll(A[i]) < lo[i]) return;
        emit(); return;
    }
    if (r - idx < left) return;
    /* capacity check: total remaining room in classes */
    int room = 0, deficit = 0;
    for (int i = 0; i < DD; i++) { int c = __builtin_popcountll(A[i]); room += cap[i] - c; if (c < lo[i]) deficit += lo[i] - c; }
    if (room < left || deficit > left) return;
    int u = order[idx];
    int forced = (rdeg[u] == DMIN - 1), banned = (rdeg[u] >= DD);
    /* symmetry: matched pairs used in order of first use, first member first; unmatched vertices in order */
    int first_empty_pair_done = 0, first_empty_single_done = 0;
    for (int i = 0; i < DD && !banned; i++) {
        int matched = i < 2 * m;
        if (matched) {
            int p = i / 2, a = 2 * p, b = a + 1;
            int ea = A[a] == 0, eb = A[b] == 0;
            if (ea && eb) { if (i != a || first_empty_pair_done) continue; first_empty_pair_done = 1; }
            else if (ea && !eb) { /* cannot happen: first member is used first */ }
        } else {
            if (A[i] == 0) { if (first_empty_single_done) continue; first_empty_single_done = 1; }
        }
        if ((F[i] >> u) & 1) continue;
        if (__builtin_popcountll(A[i]) >= cap[i]) continue;
        u64 sA = A[i], sF = F[i], pF = 0; int partner = -1;
        A[i] |= 1ULL << u; F[i] |= conflict[u] | (1ULL << u);
        if (matched) { partner = i ^ 1; pF = F[partner]; F[partner] |= radj[u]; }
        dfs(idx + 1, left - 1);
        A[i] = sA; F[i] = sF; if (partner >= 0) F[partner] = pF;
    }
    if (!forced) dfs(idx + 1, left);
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: star N E D DMIN < R\n"); return 1; }
    NN = atoi(argv[1]); EE = atoi(argv[2]); DD = atoi(argv[3]); DMIN = atoi(argv[4]);
    static char line[4096];
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] < 63) continue;
        if (DD > 16 || NN > 62) { fprintf(stderr, "star: needs D <= 16 and N <= 62\n"); return 2; }
        r = g6_decode(line, radj); nin++;
        if (r != NN - 1 - DD) { fprintf(stderr, "wrong order %d\n", r); return 2; }
        int eR = 0, bad = 0;
        for (int u = 0; u < r; u++) { rdeg[u] = __builtin_popcountll(radj[u]); eR += rdeg[u]; if (rdeg[u] < DMIN - 1 || rdeg[u] > DD) bad = 1; }
        eR /= 2;
        if (bad) continue;
        for (int u = 0; u < r; u++) {
            u64 c = 0;
            for (int w = 0; w < r; w++) if (w != u && (radj[u] & radj[w])) c |= 1ULL << w;
            conflict[u] = c;
        }
        /* order: forced vertices (degree DMIN-1) first, then by decreasing number of conflicts */
        int k = 0;
        for (int pass = 0; pass < 2; pass++)
            for (int u = 0; u < r; u++) if ((rdeg[u] == DMIN - 1) == (pass == 0)) order[k++] = u;
        for (m = 0; 2 * m <= DD; m++) {
            int tot = EE - DD - m - eR;           /* sum |A_i| */
            if (tot < 0 || tot > r) continue;
            for (int i = 0; i < DD; i++) {
                int matched = i < 2 * m;
                cap[i] = DD - 1 - matched; lo[i] = DMIN - 1 - matched; if (lo[i] < 0) lo[i] = 0;
                A[i] = 0; F[i] = 0;
            }
            need_total = tot;
            dfs(0, tot);
        }
    }
    fprintf(stderr, "star N=%d E=%d D=%d DMIN=%d: R in %lld, nodes %lld, solutions %lld\n", NN, EE, DD, DMIN, nin, nodes, nsol);
    return 0;
}
