// second838.cpp -- an independent second implementation of one step of the chain search
// for Erdos problem 838, written separately from chain838.cpp.
//
// Differences from chain838.cpp:
//   * the new point t is added by assigning the signs s(a,b) = [a b t] one pair at a time
//     (pairs in lexicographic order), not by choosing sectors;
//   * validity is tested directly on the axioms: every 4-subset {x,y,z,t} must be acyclic
//     ([xyt],[yzt],[zxt] all equal => [xyz] equal to them) and every 5-subset {w,x,y,z,t}
//     must satisfy the five 3-term Grassmann-Pluecker relations;
//   * pruning uses only quadrilaterals and pentagons that are already determined (no
//     row-wise lower bounds, no counting identities);
//   * convex sets are counted at the end by plain subset growth with the 4-point test;
//   * a different canonical form (lexicographically largest colex sign string).
//
// Modes:
//   second838 count N        : number of abstract order types for 4..N points (no budget)
//   second838 step N B K in.bin out.txt [sample_every [offset]]
//       reads parents of size m from a chain838 level file, extends each (or every
//       sample_every-th parent starting at offset) by one point, keeps children with
//       W_{m+1} <= B, and writes their canonical forms (method-2 encoding, hex) to out.txt
//   second838 canon in.bin out.txt
//       re-encodes every pattern of a chain838 level file in the method-2 canonical form
//
// The level-file format of chain838: int32 header {m, N, K, count}, int64 budget, then
// records of 8 uint64 sign words + 17 uint16 counts (with padding, 104 bytes).  The sign
// words list [x y z] > 0 (bit = 1) for 1 <= x < y < z < m in lexicographic order;
// [0 y z] > 0 for all y < z.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <set>
#include <algorithm>

static const int MP = 16;
typedef signed char s8;

struct Chiro {
    int m;
    s8 s[MP][MP][MP]; // s[a][b][c] in {+1,-1} for distinct a,b,c
    void set3(int a, int b, int c, int v) {
        s[a][b][c] = v; s[b][c][a] = v; s[c][a][b] = v;
        s[b][a][c] = -v; s[a][c][b] = -v; s[c][b][a] = -v;
    }
};

static long long C(int n, int k) { if (k < 0 || k > n) return 0; long long r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
static long long G(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }

static int NT, KM; static long long BUD;

// coefficients: W*L = sum_k coef_k c_k
static void coefs(int msz, long long& L, long long* cf) {
    L = 1;
    for (int k = 4; k <= KM && k <= msz; k++) { long long c = C(msz, k); L = L / G(L, c) * c; }
    for (int k = 0; k <= MP; k++) cf[k] = 0;
    for (int k = 4; k <= KM && k <= msz; k++) cf[k] = C(NT, k) * (L / C(msz, k));
}

static bool convex4(const Chiro& X, int a, int b, int c, int d) {
    // non-convex iff some point is inside the triangle of the other three
    int p[4] = {a, b, c, d};
    for (int i = 0; i < 4; i++) {
        int q[3], k = 0;
        for (int j = 0; j < 4; j++) if (j != i) q[k++] = p[j];
        int o = X.s[q[0]][q[1]][q[2]];
        if (X.s[q[0]][q[1]][p[i]] == o && X.s[q[1]][q[2]][p[i]] == o && X.s[q[2]][q[0]][p[i]] == o) return false;
    }
    return true;
}

static bool gp5(const Chiro& X, const int* p) {
    // 3-term GP relations: for each a and the other four b<c<d<e:
    // [abc][ade] - [abd][ace] + [abe][acd] = 0 must be possible
    for (int i = 0; i < 5; i++) {
        int a = p[i], o[4], k = 0;
        for (int j = 0; j < 5; j++) if (j != i) o[k++] = p[j];
        int b = o[0], c = o[1], d = o[2], e = o[3];
        int t1 = X.s[a][b][c] * X.s[a][d][e];
        int t2 = -X.s[a][b][d] * X.s[a][c][e];
        int t3 = X.s[a][b][e] * X.s[a][c][d];
        if (t1 == t2 && t2 == t3) return false;
    }
    return true;
}

static bool acyc4(const Chiro& X, int x, int y, int z, int t) {
    int a = X.s[x][y][t], b = X.s[y][z][t], c = X.s[z][x][t];
    if (a == b && b == c && X.s[x][y][z] != a) return false;
    return true;
}

// method-2 canonical form: over extreme points h and both orientations, label h as 0 and
// the others by angle around h; string = signs of all triples in colex order (z, then y,
// then x), '+' > '-'; take the lexicographically largest string.
static std::string canon2(const Chiro& X) {
    int m = X.m;
    std::string best;
    for (int h = 0; h < m; h++) for (int o = 1; o >= -1; o -= 2) {
        std::vector<int> others;
        for (int a = 0; a < m; a++) if (a != h) others.push_back(a);
        std::sort(others.begin(), others.end(), [&](int a, int b) { return o * X.s[h][a][b] > 0; });
        bool ext = true;
        for (size_t i = 0; i < others.size() && ext; i++) for (size_t j = i + 1; j < others.size(); j++)
            if (o * X.s[h][others[i]][others[j]] <= 0) { ext = false; break; }
        if (!ext) continue;
        std::vector<int> lab(m); lab[0] = h;
        for (size_t i = 0; i < others.size(); i++) lab[i + 1] = others[i];
        std::string str;
        for (int z = 2; z < m; z++) for (int y = 1; y < z; y++) for (int x = 0; x < y; x++)
            str.push_back(o * X.s[lab[x]][lab[y]][lab[z]] > 0 ? '+' : '-');
        if (str > best) best = str;
    }
    return best;
}

static bool read_level(const char* fn, int& m, std::vector<Chiro>& pats) {
    FILE* f = fopen(fn, "rb"); if (!f) return false;
    int hdr[4]; long long bb;
    if (fread(hdr, sizeof(int), 4, f) != 4 || fread(&bb, sizeof bb, 1, f) != 1) { fclose(f); return false; }
    m = hdr[0]; int cnt = hdr[3];
    const int RECSZ = 104;
    std::vector<unsigned char> buf(RECSZ);
    for (int r = 0; r < cnt; r++) {
        if (fread(buf.data(), 1, RECSZ, f) != (size_t)RECSZ) { fclose(f); return false; }
        uint64_t w[8]; memcpy(w, buf.data(), 64);
        Chiro X; X.m = m; memset(X.s, 0, sizeof X.s);
        int idx = 0;
        for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) for (int z = y + 1; z < m; z++) {
            int v;
            if (x == 0) v = 1; else { v = ((w[idx >> 6] >> (idx & 63)) & 1) ? 1 : -1; idx++; }
            X.set3(x, y, z, v);
        }
        pats.push_back(X);
    }
    fclose(f);
    return true;
}

// convex-subset counts by size for a chirotope (all subsets, used for parents)
static void count_all(const Chiro& X, long long* cnt) {
    int m = X.m;
    for (int k = 0; k <= MP; k++) cnt[k] = 0;
    // grow subsets in increasing order; new point x must form convex 4-sets with all triples
    std::vector<int> cur;
    std::vector<std::vector<int>> stack;
    struct Rec { static void go(const Chiro& X, std::vector<int>& cur, int start, long long* cnt) {
        cnt[cur.size()]++;
        for (int x = start; x < X.m; x++) {
            bool ok = true;
            size_t n = cur.size();
            for (size_t i = 0; i < n && ok; i++) for (size_t j = i + 1; j < n && ok; j++) for (size_t k = j + 1; k < n && ok; k++)
                if (!convex4(X, cur[i], cur[j], cur[k], x)) ok = false;
            if (!ok) continue;
            cur.push_back(x); go(X, cur, x + 1, cnt); cur.pop_back();
        }
    } };
    Rec::go(X, cur, 0, cnt);
    (void)m; (void)stack;
}

struct Ext {
    Chiro Y; int m, t;
    std::vector<std::pair<int,int>> pairs;
    long long L, cf[MP + 1], base, bound;
    long long pc[MP + 1];
    std::vector<std::string>* out;
    long long nodes = 0;

    void run(const Chiro& X, std::vector<std::string>& o) {
        out = &o; m = X.m; t = m;
        Y = X; Y.m = m + 1;
        pairs.clear();
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) pairs.push_back({a, b});
        coefs(m + 1, L, cf);
        count_all(X, pc);
        base = 0; for (int k = 4; k <= KM && k <= m + 1; k++) base += cf[k] * pc[k];
        bound = (BUD < 0) ? (1LL << 62) : BUD * L;
        rec(0, 0, 0);
    }

    void rec(size_t pi, long long q, long long p) {
        nodes++;
        if (pi == pairs.size()) { finish(); return; }
        int y = pairs[pi].first, z = pairs[pi].second;
        for (int v = 1; v >= -1; v -= 2) {
            Y.set3(y, z, t, v);
            bool ok = true;
            long long q2 = q, p2 = p;
            // pairs are assigned in lexicographic order; (y,z) completes the triples
            // {x,y,z,t} with x < y and the 5-sets {w,x,y,z,t} with w < x < y
            // ... but only if z is the largest pair index of those sets: for lexicographic
            // order on (a,b) the last pair of {x<y<z} is (y,z).
            for (int x = 0; x < y && ok; x++) {
                if (!acyc4(Y, x, y, z, t)) { ok = false; break; }
                if (convex4(Y, x, y, z, t)) q2++;
            }
            for (int w = 0; w < y && ok; w++) for (int x = w + 1; x < y && ok; x++) {
                int pts[5] = {w, x, y, z, t};
                if (!gp5(Y, pts)) { ok = false; break; }
                if (convex4(Y, w, x, y, z) && convex4(Y, w, x, y, t) && convex4(Y, w, x, z, t) &&
                    convex4(Y, w, y, z, t) && convex4(Y, x, y, z, t)) p2++;
            }
            if (!ok) continue;
            if (base + cf[4] * q2 + cf[5] * p2 > bound) continue;
            rec(pi + 1, q2, p2);
        }
    }

    void finish() {
        // GP relations with t and acyclicity are all checked; count convex sets containing t
        long long nc[MP + 2] = {0};
        std::vector<int> cur;
        grow(cur, 0, nc);
        long long W = base;
        for (int k = 4; k <= KM && k <= m + 1; k++) W += cf[k] * nc[k];
        if (W > bound) return;
        out->push_back(canon2(Y));
    }

    void grow(std::vector<int>& cur, int start, long long* nc) {
        // cur = old points; set = cur + {t}
        int sz = (int)cur.size() + 1;
        nc[sz]++;
        if (sz >= KM) return;
        for (int x = start; x < m; x++) {
            bool ok = true;
            size_t n = cur.size();
            // all 4-subsets containing x: with t and two of cur, or three of cur
            for (size_t i = 0; i < n && ok; i++) for (size_t j = i + 1; j < n && ok; j++) {
                if (!convex4(Y, cur[i], cur[j], x, t)) ok = false;
                for (size_t k = j + 1; k < n && ok; k++) if (!convex4(Y, cur[i], cur[j], cur[k], x)) ok = false;
            }
            if (!ok) continue;
            cur.push_back(x); grow(cur, x + 1, nc); cur.pop_back();
        }
    }
};

static std::string hexs(const std::string& s) {
    // pack '+'=1 '-'=0 into hex
    std::string h; int acc = 0, nb = 0;
    const char* hx = "0123456789abcdef";
    for (char c : s) { acc = acc * 2 + (c == '+'); nb++; if (nb == 4) { h.push_back(hx[acc]); acc = 0; nb = 0; } }
    if (nb) { acc <<= (4 - nb); h.push_back(hx[acc]); }
    return h;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "see source for usage\n"); return 1; }
    std::string mode = argv[1];
    if (mode == "count") {
        NT = atoi(argv[2]); KM = 4; BUD = -1;
        std::vector<Chiro> level(1);
        level[0].m = 3; memset(level[0].s, 0, sizeof level[0].s); level[0].set3(0, 1, 2, 1);
        for (int m = 3; m < NT; m++) {
            std::set<std::string> seen; std::vector<Chiro> nxt;
            Ext E;
            for (auto& X : level) {
                std::vector<std::string> o; E.run(X, o);
                // rebuild children from canonical strings
                for (auto& s : o) if (seen.insert(s).second) {
                    Chiro Z; Z.m = m + 1; memset(Z.s, 0, sizeof Z.s);
                    size_t i = 0;
                    for (int z = 2; z <= m; z++) for (int y = 1; y < z; y++) for (int x = 0; x < y; x++) Z.set3(x, y, z, s[i++] == '+' ? 1 : -1);
                    nxt.push_back(Z);
                }
            }
            printf("order types on %d points: %zu\n", m + 1, nxt.size());
            fflush(stdout);
            level.swap(nxt);
        }
        return 0;
    }
    if (mode == "step") {
        if (argc < 7) { fprintf(stderr, "usage: second838 step N B K in.bin out.txt [every [offset]]\n"); return 1; }
        NT = atoi(argv[2]); BUD = atoll(argv[3]); KM = atoi(argv[4]);
        int every = argc > 7 ? atoi(argv[7]) : 1, off = argc > 8 ? atoi(argv[8]) : 0;
        int m; std::vector<Chiro> pats;
        if (!read_level(argv[5], m, pats)) { fprintf(stderr, "cannot read %s\n", argv[5]); return 1; }
        std::set<std::string> kids; long long parents = 0, nodes = 0;
        Ext E;
        for (size_t i = off; i < pats.size(); i += every) {
            std::vector<std::string> o; E.run(pats[i], o); parents++;
            for (auto& s : o) kids.insert(hexs(s));
        }
        nodes = E.nodes;
        FILE* f = fopen(argv[6], "w");
        for (auto& s : kids) fprintf(f, "%s\n", s.c_str());
        fclose(f);
        printf("parents %lld (m=%d), distinct children %zu, nodes %lld\n", parents, m, kids.size(), nodes);
        return 0;
    }
    if (mode == "canon") {
        int m; std::vector<Chiro> pats;
        if (!read_level(argv[2], m, pats)) { fprintf(stderr, "cannot read\n"); return 1; }
        FILE* f = fopen(argv[3], "w");
        std::set<std::string> all;
        for (auto& X : pats) all.insert(hexs(canon2(X)));
        for (auto& s : all) fprintf(f, "%s\n", s.c_str());
        fclose(f);
        printf("patterns %zu (m=%d), distinct canonical forms %zu\n", pats.size(), m, all.size());
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 1;
}
