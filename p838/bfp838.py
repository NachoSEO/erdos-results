#!/usr/bin/env python3
"""Find biquadratic-final-polynomial (BFP) certificates of non-realizability.

For points p_i = (x_i, y_i, 1) the brackets [abc] = det(p_a, p_b, p_c) satisfy the
3-term Grassmann-Pluecker identity
        [abc][ade] - [abd][ace] + [abe][acd] = 0 .
If the chirotope fixes the signs of the three terms and one of them (T_k) has the sign
opposite to the other two (T_i, T_j), then |T_k| = |T_i| + |T_j|, hence |T_k| > |T_i| and
|T_k| > |T_j|.  Writing L(abc) = log|[abc]|, every such inequality is linear in L.  A
nonnegative combination of these inequalities whose left-hand sides cancel identically
gives 0 > 0, so the chirotope has no realization.  (Bokowski and Richter-Gebert.)

This script searches for such a combination with a linear program (scipy/HiGHS), then
recomputes the multipliers EXACTLY (rational null vector on the support) and writes a
certificate that verify_bfp.py checks with integer arithmetic only.

With --gp4 the 4-term relations sum_i (-1)^i [x1 x2 y_i][y_0..^y_i..y_3] = 0 are used as well
(when one term has the sign opposite to the other three, it is larger in absolute value than each).

usage: bfp838.py [--gp4] LEVEL_FILE OUT_DIR [index ...]
       bfp838.py [--gp4] --points POINTS_FILE        (negative control on a real point set)
"""
import sys, os, struct, json
from fractions import Fraction
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def read_level(fn):
    with open(fn, 'rb') as f:
        m, N, K, cnt = struct.unpack('4i', f.read(16))
        (bud,) = struct.unpack('q', f.read(8))
        recs = []
        for _ in range(cnt):
            buf = f.read(104)
            words = struct.unpack('8Q', buf[:64])
            counts = struct.unpack('17H', buf[64:98])
            recs.append((words, counts))
    return m, N, K, bud, recs


def chirotope(m, words):
    """dict (a,b,c) sorted -> +1/-1 ; [0 y z] = +1, others from the bit string."""
    chi = {}
    idx = 0
    for x in range(m):
        for y in range(x + 1, m):
            for z in range(y + 1, m):
                if x == 0:
                    v = 1
                else:
                    v = 1 if (words[idx >> 6] >> (idx & 63)) & 1 else -1
                    idx += 1
                chi[(x, y, z)] = v
    return chi


def sgn(chi, a, b, c):
    """sign of [a b c] for distinct a, b, c in any order."""
    t = [a, b, c]
    inv = 0
    for i in range(3):
        for j in range(i + 1, 3):
            if t[i] > t[j]:
                inv += 1
    s = chi[tuple(sorted(t))]
    return s if inv % 2 == 0 else -s


def inequalities(m, chi, gp4=False):
    """list of (big, small): big, small are pairs of sorted triples; |T_big| > |T_small|."""
    out = []
    for a in range(m):
        others = [x for x in range(m) if x != a]
        for b, c, d, e in combinations(others, 4):
            T = [((a, b, c), (a, d, e)), ((a, b, d), (a, c, e)), ((a, b, e), (a, c, d))]
            s = [sgn(chi, *T[0][0]) * sgn(chi, *T[0][1]),
                 -sgn(chi, *T[1][0]) * sgn(chi, *T[1][1]),
                 sgn(chi, *T[2][0]) * sgn(chi, *T[2][1])]
            if s[0] == s[1] == s[2]:
                raise ValueError("not a chirotope: GP relation violated")
            k = [i for i in range(3) if s[i] != s[(i + 1) % 3] and s[i] != s[(i + 2) % 3]][0]
            for i in range(3):
                if i != k:
                    out.append(((a, b, c, d, e), k, i,
                                tuple(tuple(sorted(x)) for x in T[k]),
                                tuple(tuple(sorted(x)) for x in T[i])))
    if gp4:
        out += inequalities4(m, chi)
    return out


def inequalities4(m, chi):
    """4-term relations  sum_i (-1)^i [x1 x2 y_i][Y - y_i] = 0  (x1<x2, y0<..<y3, disjoint).
    When one term has the sign opposite to the other three, it is larger than each of them."""
    out = []
    for x1, x2 in combinations(range(m), 2):
        rest = [v for v in range(m) if v != x1 and v != x2]
        for Y in combinations(rest, 4):
            T = []
            s = []
            for i in range(4):
                Yi = tuple(Y[j] for j in range(4) if j != i)
                T.append(((x1, x2, Y[i]), Yi))
                s.append((-1) ** i * sgn(chi, x1, x2, Y[i]) * chi[Yi])
            pos = [i for i in range(4) if s[i] > 0]
            if len(pos) == 0 or len(pos) == 4:
                raise ValueError("not a chirotope: 4-term GP relation violated")
            if len(pos) == 2:
                continue
            k = pos[0] if len(pos) == 1 else [i for i in range(4) if s[i] < 0][0]
            for i in range(4):
                if i != k:
                    out.append(((x1, x2) + Y, k, i,
                                tuple(tuple(sorted(x)) for x in T[k]),
                                tuple(tuple(sorted(x)) for x in T[i])))
    return out


def exact_null(rows_cols, support, nvar):
    """exact rational vector mu >= 0 on support with sum_e mu_e a_e = 0, or None."""
    # build matrix M (nvar x |support|) with integer entries
    cols = []
    for e in support:
        cols.append(rows_cols[e])
    # Gaussian elimination over Fractions on M (rows = variables)
    nrow = nvar
    ncol = len(support)
    M = [[0] * ncol for _ in range(nrow)]
    for j, col in enumerate(cols):
        for v, c in col.items():
            M[v][j] += c
    M = [r for r in M if any(r)]
    M = [[Fraction(x) for x in r] for r in M]
    piv_cols = []
    r = 0
    for c in range(ncol):
        p = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv_cols.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncol) if c not in piv_cols]
    if len(free) != 1:
        return None
    fc = free[0]
    mu = [Fraction(0)] * ncol
    mu[fc] = Fraction(1)
    for i, c in enumerate(piv_cols):
        mu[c] = -M[i][fc]
    if all(x > 0 for x in mu) or all(x < 0 for x in mu):
        if mu[0] < 0:
            mu = [-x for x in mu]
        return mu
    return None


def convex_total(m, chi):
    """number of convex subsets (all sizes) of the abstract order type, 4-point test."""
    def conv4(a, b, c, d):
        p = (a, b, c, d)
        for i in range(4):
            q = [p[j] for j in range(4) if j != i]
            o = sgn(chi, q[0], q[1], q[2])
            if (sgn(chi, q[0], q[1], p[i]) == o and sgn(chi, q[1], q[2], p[i]) == o
                    and sgn(chi, q[2], q[0], p[i]) == o):
                return False
        return True
    c4 = {}
    for q in combinations(range(m), 4):
        c4[q] = conv4(*q)
    total = 0
    stack = [((), 0)]
    while stack:
        cur, start = stack.pop()
        total += 1
        for x in range(start, m):
            ok = True
            for t in combinations(cur, 3):
                if not c4[t + (x,)]:
                    ok = False
                    break
            if ok:
                stack.append((cur + (x,), x + 1))
    return total


def find_certificate(m, chi, gp4=False):
    ineq = inequalities(m, chi, gp4)
    trip = {t: i for i, t in enumerate(combinations(range(m), 3))}
    nvar = len(trip)
    rows_cols = []
    data, ri, ci = [], [], []
    for e, (_, _, _, big, small) in enumerate(ineq):
        col = {}
        for t in big:
            col[trip[t]] = col.get(trip[t], 0) + 1
        for t in small:
            col[trip[t]] = col.get(trip[t], 0) - 1
        col = {k: v for k, v in col.items() if v != 0}
        rows_cols.append(col)
        for v, c in col.items():
            ri.append(v); ci.append(e); data.append(c)
    E = len(ineq)
    A = coo_matrix((data, (ri, ci)), shape=(nvar, E)).tocsr()
    # quick classification: if some x has A^T x >= 1 (dual simplex finds it fast), there is
    # no certificate.  Only an exact certificate is ever used as a proof.
    pre = linprog(np.zeros(nvar), A_ub=-A.T.tocsr(), b_ub=-np.ones(E), bounds=(None, None), method='highs-ds')
    if pre.status == 0:
        return None, ineq
    # lambda >= 0, A lambda = 0, sum lambda = 1 ; minimise number-ish via sum (any feasible)
    ones = coo_matrix((np.ones(E), (np.zeros(E, dtype=int), np.arange(E))), shape=(1, E))
    from scipy.sparse import vstack
    Aeq = vstack([A, ones]).tocsr()
    beq = np.zeros(nvar + 1); beq[-1] = 1.0
    res = linprog(np.zeros(E), A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs-ds')
    if res.status != 0:
        return None, ineq
    lam = res.x
    support = [e for e in range(E) if lam[e] > 1e-9]
    mu = exact_null(rows_cols, support, nvar)
    if mu is None:
        # retry: minimise support heuristically by re-solving with random costs
        rng = np.random.default_rng(1)
        for _ in range(5):
            res = linprog(rng.random(E), A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs-ds')
            if res.status != 0:
                continue
            support = [e for e in range(E) if res.x[e] > 1e-9]
            mu = exact_null(rows_cols, support, nvar)
            if mu is not None:
                break
    if mu is None:
        return 'lp-feasible-but-no-exact', ineq
    # scale to integers
    from math import lcm
    L = 1
    for x in mu:
        L = lcm(L, x.denominator)
    cert = []
    for e, x in zip(support, mu):
        rel, k, i, big, small = ineq[e]
        cert.append({'relation': list(rel), 'k': k, 'i': i, 'mult': int(x * L)})
    return cert, ineq


def chirotope_from_points(fn):
    pts = []
    for line in open(fn):
        line = line.strip()
        if line and not line.startswith('#'):
            x, y = line.split(); pts.append((int(x), int(y)))
    m = len(pts)
    chi = {}
    for a, b, c in combinations(range(m), 3):
        (xa, ya), (xb, yb), (xc, yc) = pts[a], pts[b], pts[c]
        d = (xb - xa) * (yc - ya) - (yb - ya) * (xc - xa)
        assert d != 0
        chi[(a, b, c)] = 1 if d > 0 else -1
    return m, chi


def main():
    gp4 = False
    if sys.argv[1] == '--gp4':
        gp4 = True
        del sys.argv[1]
    if sys.argv[1] == '--points':
        # negative control: a realizable configuration must not get a certificate
        m, chi = chirotope_from_points(sys.argv[2])
        cert, _ = find_certificate(m, chi, gp4)
        print(f"{sys.argv[2]}: total {convex_total(m, chi)}:",
              "LP feasible (no BFP certificate), as it must be for a realizable set" if cert is None else "CERTIFICATE FOUND (error)")
        sys.exit(0 if cert is None else 1)
    lvl, outdir = sys.argv[1], sys.argv[2]
    m, N, K, bud, recs = read_level(lvl)
    idxs = [int(x) for x in sys.argv[3:]] if len(sys.argv) > 3 else range(len(recs))
    os.makedirs(outdir, exist_ok=True)
    for r in idxs:
        words, counts = recs[r]
        chi = chirotope(m, words)
        tot = convex_total(m, chi)
        cert, ineq = find_certificate(m, chi, gp4)
        if cert is None:
            print(f"pattern {r}: total {tot}: LP feasible (no BFP certificate)", flush=True)
            continue
        if isinstance(cert, str):
            print(f"pattern {r}: total {tot}: {cert}", flush=True)
            continue
        fn = os.path.join(outdir, f"cert_{r}.json")
        with open(fn, 'w') as f:
            json.dump({'m': m, 'gp4': gp4, 'level_file': os.path.basename(lvl), 'index': r, 'total': tot,
                       'words': [str(w) for w in words], 'certificate': cert}, f)
        print(f"pattern {r}: total {tot}: certificate with {len(cert)} inequalities -> {fn}", flush=True)


if __name__ == '__main__':
    main()
