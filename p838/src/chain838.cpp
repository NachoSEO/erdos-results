// chain838.cpp -- exhaustive "light deletion chain" search over abstract order types.
//
// Erdos problem 838: f(N) = least number of convex subsets (empty set, points and pairs
// included) of N points in the plane, no three collinear.
//
// Lower-bound method (deletion averaging):
//   For a point set M of size m put  W_m(M) = sum_{k=4..K} C(N,k)/C(m,k) * c_k(M),
//   c_k = number of convex k-subsets.  Averaging over the m one-point deletions of M gives
//   avg W_{m-1}(M - v) = W_m(M) exactly, so some deletion has W_{m-1} <= W_m(M).
//   If an N-set P has at most T convex subsets then W_N(P) <= B := T - (1+N+C(N,2)+C(N,3)),
//   so P contains a chain M_3 < M_4 < ... < M_N = P with W_m(M_m) <= B for all m.
//   We generate, level by level, every abstract order type (acyclic uniform rank-3
//   oriented matroid, up to relabelling and reflection) that is an extension of a kept
//   pattern of the previous level and has W <= B.  If level N is empty, f(N) >= T+1.
//   If it is not empty, every N-point set with W_N <= B is among the survivors, and we
//   report the full convex-subset totals of the survivors.
//
// Patterns are abstract: some may not be realizable.  That only weakens the pruning.
//
// Extension step (new point t added to m old points):
//   * at each old point i the contraction is a rank-2 oriented matroid (the cyclic order
//     of the 2(m-1) rays +-(j - i)); t must lie in one of the 2(m-1) sectors, which fixes
//     the row R_i = { j : [i t j] > 0 }.
//   * antisymmetry: j in R_i  xor  i in R_j.
//   * acyclicity of every 4-subset {i,j,k,t}.
//   * the contraction at t must be a rank-2 oriented matroid (checked on complete rows).
//   Together these are exactly the axioms of an acyclic uniform rank-3 oriented matroid
//   restricted to the subsets that contain t (3-term Grassmann-Pluecker relations with
//   every possible common element, and acyclicity of 4-subsets).
//
// Usage: chain838 N B K threads outprefix
//   N   target size (<= 16)
//   B   budget for W (integer; W is compared exactly in integers); B < 0 means no budget
//   K   largest subset size in W (4..N)
//   threads
//   outprefix: if not "-", the kept patterns of each level are written to
//              outprefix_m<m>.bin  (header + records)
//
// All arithmetic is integer.  Written for Erdos #838 pipeline (Claude, Anthropic).

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_set>
#include <thread>
#include <atomic>
#include <mutex>
#include <string>
#include <chrono>
#include <functional>

typedef uint32_t mask_t;  // masks over up to 16 points (bits 0..15); 32-bit for convenience
static const int MAXP = 16;
static const int WORDS = 8; // 455 bits for triples (x<y<z), x>=1, m=16

static int N_TARGET, KMAX;
static long long BUDGET; // <0 : none
static int NTHREADS;

static inline int popc(uint32_t x) { return __builtin_popcount(x); }

static long long binom(int n, int k) {
    if (k < 0 || k > n) return 0;
    long long r = 1;
    for (int i = 1; i <= k; i++) r = r * (n - k + i) / i;
    return r;
}
static long long gcdll(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }

// coefficient tables: for level size m, W_m * L_m = sum_k coef[m][k] * c_k, bound = B * L_m
static long long COEF[MAXP + 1][MAXP + 1];
static long long LM[MAXP + 1];

static void init_coef() {
    for (int m = 3; m <= MAXP; m++) {
        long long L = 1;
        for (int k = 4; k <= KMAX && k <= m; k++) { long long c = binom(m, k); L = L / gcdll(L, c) * c; }
        LM[m] = L;
        for (int k = 0; k <= MAXP; k++) COEF[m][k] = 0;
        for (int k = 4; k <= KMAX && k <= m; k++) COEF[m][k] = binom(N_TARGET, k) * (L / binom(m, k));
    }
}

// triple index for (x<y<z), 1<=x : lexicographic rank among triples of {1..m-1}
// we use a fixed 16-point indexing so that records of every level use the same layout
static int TIDX[MAXP][MAXP][MAXP];
static void init_tidx(int m) {
    int idx = 0;
    for (int x = 1; x < m; x++) for (int y = x + 1; y < m; y++) for (int z = y + 1; z < m; z++) TIDX[x][y][z] = idx++;
}

struct Rec {
    uint64_t w[WORDS];
    uint16_t c[MAXP + 1]; // c[k] for k=4..KMAX (others 0)
};
struct RecHash { size_t operator()(const Rec& r) const {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < WORDS; i++) { h ^= r.w[i]; h *= 1099511628211ULL; h ^= h >> 29; }
    return (size_t)h; } };
struct RecEq { bool operator()(const Rec& a, const Rec& b) const { return memcmp(a.w, b.w, sizeof(a.w)) == 0; } };

// ccw[a][b] bit c  <=>  [a b c] > 0
struct Chi {
    int m;
    mask_t ccw[MAXP][MAXP];
};

static void decode(const Rec& r, int m, Chi& X) {
    X.m = m;
    memset(X.ccw, 0, sizeof(X.ccw));
    // ordering of triples x<y<z with x>=1 follows the m-point lexicographic order; we
    // recompute indices on the fly for the given m.
    int idx = 0;
    for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) for (int z = y + 1; z < m; z++) {
        int s;
        if (x == 0) s = 1; else { s = (r.w[idx >> 6] >> (idx & 63)) & 1; idx++; }
        if (s) {
            X.ccw[x][y] |= 1u << z; X.ccw[y][z] |= 1u << x; X.ccw[z][x] |= 1u << y;
        } else {
            X.ccw[y][x] |= 1u << z; X.ccw[z][y] |= 1u << x; X.ccw[x][z] |= 1u << y;
        }
    }
}

// canonical form: least sign string over (hull vertex h as label 0, others in angular order
// around h) x (two orientations).  Returns bits in out (cleared beyond length).
static void canonical(const Chi& X, uint64_t* out) {
    const int m = X.m;
    int nb = 0; // number of triple bits
    nb = (int)binom(m - 1, 3);
    uint64_t best[WORDS]; bool have = false;
    uint64_t cand[WORDS];
    int inv[MAXP];
    for (int h = 0; h < m; h++) {
        for (int o = 0; o < 2; o++) {
            uint32_t seen = 0; bool ok = true;
            for (int a = 0; a < m; a++) {
                if (a == h) continue;
                int pc = popc(X.ccw[h][a]);
                int r = (o == 0) ? (m - 2 - pc) : pc;
                if (r < 0 || r > m - 2 || (seen >> r & 1)) { ok = false; break; }
                seen |= 1u << r;
                inv[1 + r] = a;
            }
            if (!ok) break; // h is not a hull vertex (same for both orientations)
            inv[0] = h;
            // generate bits with early abort
            int state = have ? 0 : 1; // 0 equal-so-far, 1 smaller (writing)
            memset(cand, 0, sizeof(cand));
            int idx = 0; bool abort_ = false;
            for (int x = 1; x < m && !abort_; x++) for (int y = x + 1; y < m && !abort_; y++) {
                mask_t row = X.ccw[inv[x]][inv[y]];
                for (int z = y + 1; z < m; z++) {
                    int s = (row >> inv[z]) & 1;
                    if (o) s ^= 1;
                    if (state == 0) {
                        int b = (best[idx >> 6] >> (idx & 63)) & 1;
                        if (s < b) state = 1; else if (s > b) { abort_ = true; break; }
                    }
                    if (s) cand[idx >> 6] |= 1ULL << (idx & 63);
                    idx++;
                }
            }
            if (abort_) continue;
            if (state == 1) { memcpy(best, cand, sizeof(best)); have = true; }
        }
    }
    (void)nb;
    memcpy(out, best, sizeof(best));
}

// rows at old point i: 2(m-1) masks
static int build_rows(const Chi& X, int i, mask_t* rows) {
    const int m = X.m;
    mask_t all = ((1u << m) - 1) & ~(1u << i);
    int j0 = (i == 0) ? 1 : 0;
    mask_t others = all & ~(1u << j0);
    mask_t U = X.ccw[i][j0] & others;  // upper half: [i j0 j] > 0
    mask_t D = others & ~U;
    // upper-half rays: +j (j in U), -j (j in D); sorted by angle
    int nup = m - 2;
    int order[MAXP]; int sgn[MAXP];
    for (int j = 0; j < m; j++) {
        if (j == i || j == j0) continue;
        mask_t P = X.ccw[i][j] & others & ~(1u << j);
        int r;
        if (U >> j & 1) r = popc(U & ~P & ~(1u << j)) + popc(D & P);
        else            r = popc(U & P) + popc(D & ~P & ~(1u << j));
        if (r < 0 || r >= nup) return -1;
        order[r] = j; sgn[r] = (U >> j & 1) ? +1 : -1;
    }
    // ray sequence: +j0, upper[0..nup-1], -j0, lower = negated upper in same order
    // sector s lies after ray s; R_0 = U; crossing ray +j removes j, crossing -j adds j.
    int nr = 2 * (m - 1);
    std::vector<int> rj(nr), rs(nr);
    rj[0] = j0; rs[0] = +1;
    for (int r = 0; r < nup; r++) { rj[1 + r] = order[r]; rs[1 + r] = sgn[r]; }
    rj[1 + nup] = j0; rs[1 + nup] = -1;
    for (int r = 0; r < nup; r++) { rj[2 + nup + r] = order[r]; rs[2 + nup + r] = -sgn[r]; }
    mask_t R = U;
    rows[0] = R;
    for (int s = 1; s < nr; s++) {
        int j = rj[s];
        if (rs[s] > 0) R &= ~(1u << j); else R |= (1u << j);
        rows[s] = R;
    }
    // after a full turn we must be back: crossing ray 0 (+j0) from the last sector removes j0
    // (j0 is not in U, and the last sector has j0 added by -j0 ... consistency check)
    return nr;
}

// exactly two of four bits set, bitwise
static inline mask_t exactly2(mask_t a, mask_t b, mask_t c, mask_t d) {
    mask_t s1 = a ^ b, c1 = a & b;
    mask_t s2 = c ^ d, c2 = c & d;
    // count = (s1 + 2c1) + (s2 + 2c2); exactly 2 <=> (s1&s2 & ~c1&~c2) | (c1 ^ c2) & ~s1 & ~s2 ... enumerate
    // cases: c1=1,c2=0,s1=0,s2=0 ; c1=0,c2=1,s1=0,s2=0 ; c1=0,c2=0,s1=1,s2=1
    return ((c1 ^ c2) & ~s1 & ~s2 & ~(c1 & c2)) | (s1 & s2 & ~c1 & ~c2);
}

struct Stats { long long nodes = 0, complete = 0, badT = 0, kept = 0; };

struct Worker {
    const Chi* X; int m; const Rec* parent;
    mask_t rows[MAXP][2 * MAXP];
    int nrows[MAXP];
    mask_t conv4[MAXP][MAXP][MAXP]; // for a<b<c: mask of d with {a,b,c,d} convex (old)
    mask_t R[MAXP];
    mask_t forced[MAXP + 1];
    mask_t tqp[MAXP][MAXP]; // partial: for a<b, bits c>b with {t,a,b,c} convex
    // per-row quadrilateral contribution g_i(R) (exact identity: new quads = sum_i g_i(R_i))
    int gval[MAXP][2 * MAXP];
    int gmin[MAXP];
    // pentagon edges: old convex quad h,i,j,k (ccw); t between i and j gives a convex
    // pentagon iff j in R_i, h in R_i, k not in R_j.  Grouped by max(i,j).
    struct Edge { uint8_t i, j, h, k; };
    std::vector<Edge> edges[MAXP];
    // the same edges grouped by their smaller endpoint o: once R_o is fixed, the edge's
    // condition is a test on the candidate row of r = max(i,j), given as a candidate bitset
    struct PEdge { uint8_t r, type, x, y, z; }; // type 0: r==j, need x(=j),y(=h) in R_o, cands with z(=k) clear
                                                // type 1: r==i, need z(=k) not in R_o, cands with x(=j),y(=h) set
    std::vector<PEdge> pedges[MAXP];
    uint32_t candbits[MAXP][MAXP]; // candbits[r][x]: candidates s of row r whose row contains x
    uint32_t allc[MAXP];
    int accS[MAXP + 1][MAXP][2 * MAXP];
    uint32_t consS[MAXP + 1][MAXP]; // consS[b][j]: candidates of row j consistent with rows < b
    long long gqFinal, epFinal;
    long long Wbase, Bs, c4, c5;
    int newsize;
    Stats st;
    std::unordered_set<Rec, RecHash, RecEq>* out;

    void prep() {
        for (int i = 0; i < m; i++) { nrows[i] = build_rows(*X, i, rows[i]); if (nrows[i] < 0) { fprintf(stderr, "bad rows\n"); exit(1); } }
        mask_t full = (1u << m) - 1;
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++) {
            // d ranges over all other points; convex iff exactly two of
            // ([b c d]>0, [a c d]<0, [a b d]>0, [a b c]<0)  (order a,b,c,d)
            mask_t ex = full & ~((1u << a) | (1u << b) | (1u << c));
            mask_t X1 = X->ccw[b][c], X2 = ~X->ccw[a][c], X3 = X->ccw[a][b];
            mask_t X4 = (X->ccw[a][b] >> c & 1) ? 0u : 0xFFFFFFFFu;
            mask_t cv = exactly2(X1, X2, X3, X4) & ex;
            conv4[a][b][c] = cv;
        }
        // g values
        for (int i = 0; i < m; i++) {
            int mn = 1 << 30;
            for (int r = 0; r < nrows[i]; r++) {
                mask_t Rr = rows[i][r];
                int pc = popc(Rr);
                int g = pc * (pc - 1) / 2;
                mask_t rr = Rr;
                while (rr) { int a = __builtin_ctz(rr); rr &= rr - 1; g -= popc(X->ccw[i][a] & ~Rr & full & ~(1u << i)); }
                gval[i][r] = g; if (g < mn) mn = g;
            }
            gmin[i] = mn;
        }
        for (int i = 0; i < m; i++) { edges[i].clear(); pedges[i].clear(); }
        for (int r = 0; r < m; r++) {
            allc[r] = (nrows[r] >= 32) ? 0xFFFFFFFFu : ((1u << nrows[r]) - 1);
            for (int x = 0; x < m; x++) {
                uint32_t bs = 0;
                for (int q = 0; q < nrows[r]; q++) if ((rows[r][q] >> x) & 1) bs |= 1u << q;
                candbits[r][x] = bs;
            }
        }
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++) {
            mask_t cv = conv4[a][b][c] & ~((2u << c) - 1);
            while (cv) {
                int d = __builtin_ctz(cv); cv &= cv - 1;
                int pts[4] = {a, b, c, d};
                int ord[4]; bool found = false;
                int perm[6][3] = {{1,2,3},{1,3,2},{2,1,3},{2,3,1},{3,1,2},{3,2,1}};
                for (int q = 0; q < 6 && !found; q++) {
                    int p0 = pts[0], p1 = pts[perm[q][0]], p2 = pts[perm[q][1]], p3 = pts[perm[q][2]];
                    auto pos = [&](int x, int y, int z) { return (X->ccw[x][y] >> z) & 1; };
                    if (pos(p0,p1,p2) && pos(p1,p2,p3) && pos(p2,p3,p0) && pos(p3,p0,p1)) {
                        ord[0]=p0; ord[1]=p1; ord[2]=p2; ord[3]=p3; found = true;
                    }
                }
                if (!found) { fprintf(stderr, "convex quad without ccw order\n"); exit(2); }
                for (int e = 0; e < 4; e++) {
                    Edge E; E.h = ord[e]; E.i = ord[(e+1)&3]; E.j = ord[(e+2)&3]; E.k = ord[(e+3)&3];
                    edges[std::max(E.i, E.j)].push_back(E);
                    PEdge P;
                    if (E.j > E.i) { P.r = E.j; P.type = 0; P.x = E.j; P.y = E.h; P.z = E.k; pedges[E.i].push_back(P); }
                    else           { P.r = E.i; P.type = 1; P.x = E.j; P.y = E.h; P.z = E.k; pedges[E.j].push_back(P); }
                }
            }
        }
        newsize = m + 1;
        Wbase = 0;
        for (int k = 4; k <= KMAX && k <= newsize; k++) Wbase += COEF[newsize][k] * parent->c[k];
        Bs = (BUDGET < 0) ? (1LL << 62) : BUDGET * LM[newsize];
        c4 = COEF[newsize][4]; c5 = COEF[newsize][5];
    }

    // gq: sum of g over decided rows (exact quads at the end);
    // ep: pentagons on edges whose two rows are decided (exact pentagons at the end).
    // accS[b][r][s]: pentagons on edges with larger endpoint r whose smaller endpoint is
    // decided (< b), if row r takes candidate s.
    void dfs(int b, long long gq, long long ep) {
        st.nodes++;
        if (b == m) { gqFinal = gq; epFinal = ep; complete(); return; }
        mask_t low1 = (2u << b) - 1;
        mask_t above = ((1u << m) - 1) & ~low1;
        long long gminrest = 0;
        for (int j = b + 1; j < m; j++) gminrest += gmin[j];
        uint32_t cands = consS[b][b];
        while (cands) {
            int s = __builtin_ctz(cands); cands &= cands - 1;
            mask_t Rb = rows[b][s];
            // acyclicity for triples a<b<c
            mask_t notRb = ~Rb;
            bool bad = false;
            for (int a = 0; a < b && !bad; a++) {
                mask_t Ra = R[a];
                int sab = !((Ra >> b) & 1); // sigma(a,b) = [a b t] > 0
                mask_t v;
                if (sab) v = notRb & Ra & ~X->ccw[a][b];
                else     v = Rb & ~Ra & X->ccw[a][b];
                if (v & above) bad = true;
            }
            if (bad) continue;
            R[b] = Rb;
            long long gq2 = gq + gval[b][s];
            long long ep2 = ep + accS[b][b][s];
            if (Wbase + c4 * (gq2 + gminrest) + c5 * ep2 > Bs) continue;
            // antisymmetry: bit b of R_j (j>b) must be 1 iff j not in R_b
            bool dead = false;
            for (int j = b + 1; j < m; j++) {
                uint32_t cs = consS[b][j];
                if ((Rb >> j) & 1) cs &= ~candbits[j][b]; else cs &= candbits[j][b];
                consS[b + 1][j] = cs;
                if (!cs) { dead = true; break; }
            }
            if (dead) continue;
            // pentagon accumulators for the next level
            for (int r = b + 1; r < m; r++) memcpy(accS[b + 1][r], accS[b][r], sizeof(int) * nrows[r]);
            for (const PEdge& P : pedges[b]) {
                uint32_t bs;
                if (P.type == 0) {
                    if (!((Rb >> P.x) & 1) || !((Rb >> P.y) & 1)) continue;
                    bs = ~candbits[P.r][P.z];
                } else {
                    if ((Rb >> P.z) & 1) continue;
                    bs = candbits[P.r][P.x] & candbits[P.r][P.y];
                }
                bs &= consS[b + 1][P.r];
                int* A = accS[b + 1][P.r];
                while (bs) { int q = __builtin_ctz(bs); bs &= bs - 1; A[q]++; }
            }
            // refined bound: per undecided row, min over consistent candidates of
            // c4*g + c5*(pentagons on its edges with decided smaller endpoint)
            long long ref = 0;
            for (int j = b + 1; j < m; j++) {
                uint32_t cs = consS[b + 1][j];
                const int* A = accS[b + 1][j];
                int q = __builtin_ctz(cs); cs &= cs - 1;
                long long mn = c4 * gval[j][q] + c5 * A[q];
                while (cs) { q = __builtin_ctz(cs); cs &= cs - 1; long long v = c4 * gval[j][q] + c5 * A[q]; if (v < mn) mn = v; }
                ref += mn;
            }
            if (Wbase + c4 * gq2 + c5 * ep2 + ref > Bs) continue;
            dfs(b + 1, gq2, ep2);
        }
    }

    void complete() {
        st.complete++;
        // contraction at t: T_b = { c : [t b c] > 0 } = old points not in R_b
        mask_t full = (1u << m) - 1;
        mask_t A = (~R[0]) & full & ~1u; // [t 0 b] > 0
        mask_t F = full & ~A & ~1u;       // flipped
        uint32_t seen = 0;
        for (int b = 0; b < m; b++) {
            mask_t Tb = (~R[b]) & full & ~(1u << b);
            mask_t nb = full & ~(1u << b);
            int sc;
            if (!((F >> b) & 1)) sc = popc(Tb & ~F) + popc(nb & ~Tb & F);
            else                 sc = popc(nb & ~Tb & ~F) + popc(Tb & F);
            if (sc >= m || ((seen >> sc) & 1)) { st.badT++; return; }
            seen |= 1u << sc;
        }
        // full tq masks (symmetric) for convex 4-sets containing t
        static thread_local mask_t tq[MAXP][MAXP];
        long long directQ = 0;
        for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) tq[a][b] = 0;
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++) {
            int sab = !((R[a] >> b) & 1), sac = !((R[a] >> c) & 1), sbc = !((R[b] >> c) & 1);
            int abc = (X->ccw[a][b] >> c) & 1;
            int cnt = sbc + (!sac) + sab + (!abc);
            if (cnt == 2) {
                directQ++;
                tq[a][b] |= 1u << c; tq[b][a] |= 1u << c;
                tq[a][c] |= 1u << b; tq[c][a] |= 1u << b;
                tq[b][c] |= 1u << a; tq[c][b] |= 1u << a;
            }
        }
        // enumerate convex sets {t} u T, |T| >= 3, by size up to KMAX-1 (set size up to KMAX)
        long long newc[MAXP + 2]; for (int k = 0; k <= MAXP + 1; k++) newc[k] = 0;
        int T[MAXP];
        enumerate(T, 0, full, tq, newc);
        if (directQ != gqFinal || newc[4] != gqFinal || (KMAX >= 5 && newc[5] != epFinal)) {
            fprintf(stderr, "count identity mismatch: direct quads %lld, enumerated %lld, g-sum %lld; pentagons %lld vs %lld\n",
                    directQ, newc[4], gqFinal, newc[5], epFinal);
            exit(3);
        }
        long long W = Wbase;
        for (int k = 4; k <= KMAX && k <= newsize; k++) W += COEF[newsize][k] * newc[k];
        if (W > Bs) return;
        st.kept++;
        // build new chirotope with t = m
        Chi Y; Y.m = m + 1;
        memcpy(Y.ccw, X->ccw, sizeof(Y.ccw));
        int t = m;
        for (int i = 0; i < m; i++) {
            Y.ccw[i][t] = R[i] & full & ~(1u << i);                 // [i t c] > 0
            Y.ccw[t][i] = (~R[i]) & full & ~(1u << i);              // [t i c] > 0 <=> [i t c] < 0
            for (int c = 0; c < m; c++) {
                if (c == i) continue;
                // [i c t] > 0 <=> [t i c] > 0 <=> c not in R_i
                if (!((R[i] >> c) & 1)) Y.ccw[i][c] |= 1u << t; else Y.ccw[i][c] &= ~(1u << t);
            }
        }
        Rec r; memset(&r, 0, sizeof(r));
        canonical(Y, r.w);
        for (int k = 4; k <= KMAX && k <= MAXP; k++) r.c[k] = (uint16_t)(parent->c[k] + newc[k]);
        out->insert(r);
    }

    void enumerate(int* T, int depth, mask_t cand, mask_t tq[MAXP][MAXP], long long* newc) {
        // T[0..depth-1] chosen (increasing); cand = old points y > T[depth-1] with {t}uTu{y} convex
        // count set {t} u T  (size depth+1)
        if (depth + 1 >= 4) newc[depth + 1]++;
        if (depth + 1 >= KMAX) return;
        mask_t c = cand;
        while (c) {
            int x = __builtin_ctz(c); c &= c - 1;
            mask_t nc = cand & ~((2u << x) - 1);
            for (int i = 0; i < depth; i++) nc &= tq[x][T[i]];
            for (int i = 0; i < depth && nc; i++) for (int j = i + 1; j < depth; j++) {
                int u = T[i], v = T[j]; // u<v<x
                nc &= conv4[u][v][x];
            }
            T[depth] = x;
            enumerate(T, depth + 1, nc, tq, newc);
        }
    }

    void run(const Chi& Xr, const Rec& par) {
        X = &Xr; m = Xr.m; parent = &par;
        prep();
        for (int j = 0; j <= m; j++) forced[j] = 0;
        for (int r = 0; r < m; r++) { for (int q = 0; q < nrows[r]; q++) accS[0][r][q] = 0; consS[0][r] = allc[r]; }
        dfs(0, 0, 0);
    }
};

// full convex-subset counts of a pattern (all k), used for survivors
static void full_counts(const Chi& X, long long* cnt) {
    const int m = X.m;
    mask_t full = (1u << m) - 1;
    static mask_t conv4[MAXP][MAXP][MAXP];
    for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++) {
        mask_t ex = full & ~((1u << a) | (1u << b) | (1u << c));
        mask_t X1 = X.ccw[b][c], X2 = ~X.ccw[a][c], X3 = X.ccw[a][b];
        mask_t X4 = (X.ccw[a][b] >> c & 1) ? 0u : 0xFFFFFFFFu;
        conv4[a][b][c] = exactly2(X1, X2, X3, X4) & ex;
    }
    for (int k = 0; k <= MAXP; k++) cnt[k] = 0;
    // DFS over increasing sequences
    std::vector<int> T;
    std::function<void(mask_t)> rec = [&](mask_t cand) {
        cnt[T.size()]++;
        mask_t c = cand;
        while (c) {
            int x = __builtin_ctz(c); c &= c - 1;
            mask_t nc = cand & ~((2u << x) - 1);
            int d = (int)T.size();
            for (int i = 0; i < d && nc; i++) for (int j = i + 1; j < d; j++) nc &= conv4[T[i]][T[j]][x];
            T.push_back(x); rec(nc); T.pop_back();
        }
    };
    rec(full);
}

int main(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "usage: chain838 N B K threads outprefix [resume_level_file]\n"); return 1; }
    N_TARGET = atoi(argv[1]); BUDGET = atoll(argv[2]); KMAX = atoi(argv[3]); NTHREADS = atoi(argv[4]);
    std::string outp = argv[5];
    if (N_TARGET > MAXP || N_TARGET < 4 || KMAX < 4 || KMAX > N_TARGET) { fprintf(stderr, "bad args\n"); return 1; }
    init_coef();
    printf("chain838 N=%d B=%lld K=%d threads=%d\n", N_TARGET, BUDGET, KMAX, NTHREADS);
    for (int m = 4; m <= N_TARGET; m++) {
        printf("  m=%d L=%lld coef:", m, LM[m]);
        for (int k = 4; k <= KMAX && k <= m; k++) printf(" %lld", COEF[m][k]);
        printf("\n");
    }
    // level 3: triangle (0,1,2) positive; or resume from a level file (argv[6])
    std::vector<Rec> level;
    int mstart = 3;
    if (argc > 6) {
        FILE* f = fopen(argv[6], "rb");
        if (!f) { fprintf(stderr, "cannot open %s\n", argv[6]); return 1; }
        int hdr[4]; long long bb;
        if (fread(hdr, sizeof(int), 4, f) != 4 || fread(&bb, sizeof bb, 1, f) != 1) { fprintf(stderr, "bad header\n"); return 1; }
        if (hdr[1] != N_TARGET || hdr[2] != KMAX || bb != BUDGET) { fprintf(stderr, "level file parameters differ\n"); return 1; }
        mstart = hdr[0];
        level.resize(hdr[3]);
        if (fread(level.data(), sizeof(Rec), hdr[3], f) != (size_t)hdr[3]) { fprintf(stderr, "short file\n"); return 1; }
        fclose(f);
        printf("resumed from %s: level %d, %zu patterns\n", argv[6], mstart, level.size());
    } else { Rec r; memset(&r, 0, sizeof(r)); level.push_back(r); }
    auto t0 = std::chrono::steady_clock::now();
    for (int m = mstart; m < N_TARGET; m++) {
        std::vector<std::unordered_set<Rec, RecHash, RecEq>> outs(NTHREADS);
        std::vector<Stats> stats(NTHREADS);
        std::atomic<size_t> next(0);
        auto work = [&](int tid) {
            Worker* W = new Worker();
            W->out = &outs[tid];
            Chi X;
            while (true) {
                size_t i = next.fetch_add(1);
                if (i >= level.size()) break;
                decode(level[i], m, X);
                W->run(X, level[i]);
            }
            stats[tid] = W->st;
            delete W;
        };
        std::vector<std::thread> th;
        for (int t = 0; t < NTHREADS; t++) th.emplace_back(work, t);
        for (auto& t : th) t.join();
        std::unordered_set<Rec, RecHash, RecEq> merged;
        Stats tot;
        for (int t = 0; t < NTHREADS; t++) {
            for (auto& r : outs[t]) merged.insert(r);
            outs[t].clear();
            tot.nodes += stats[t].nodes; tot.complete += stats[t].complete; tot.badT += stats[t].badT; tot.kept += stats[t].kept;
        }
        std::vector<Rec> nxt(merged.begin(), merged.end());
        std::sort(nxt.begin(), nxt.end(), [](const Rec& a, const Rec& b) { return memcmp(a.w, b.w, sizeof(a.w)) < 0; });
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
        printf("level %2d: patterns %zu  (nodes %lld, complete %lld, badT %lld, kept-with-dups %lld)  t=%.1fs\n",
               m + 1, nxt.size(), tot.nodes, tot.complete, tot.badT, tot.kept, el);
        fflush(stdout);
        if (outp != "-") {
            char fn[512]; snprintf(fn, sizeof fn, "%s_m%d.bin", outp.c_str(), m + 1);
            FILE* f = fopen(fn, "wb");
            int hdr[4] = {m + 1, N_TARGET, KMAX, (int)nxt.size()};
            long long bb = BUDGET;
            fwrite(hdr, sizeof(int), 4, f); fwrite(&bb, sizeof(bb), 1, f);
            for (auto& r : nxt) fwrite(&r, sizeof(Rec), 1, f);
            fclose(f);
        }
        level.swap(nxt);
        if (level.empty()) break;
    }
    if (!level.empty() && (int)level.size() > 0) {
        // survivors at level N: full totals
        int m = N_TARGET;
        long long mintot = -1;
        std::vector<long long> tots;
        for (auto& r : level) {
            Chi X; decode(r, m, X);
            long long cnt[MAXP + 1]; full_counts(X, cnt);
            long long tot = 0; for (int k = 0; k <= m; k++) tot += cnt[k];
            tots.push_back(tot);
            if (mintot < 0 || tot < mintot) mintot = tot;
        }
        std::sort(tots.begin(), tots.end());
        printf("survivors at N=%d: %zu ; min full total %lld\n", m, level.size(), mintot);
        int show = std::min<size_t>(tots.size(), 30);
        printf("smallest totals:"); for (int i = 0; i < show; i++) printf(" %lld", tots[i]); printf("\n");
    }
    return 0;
}
