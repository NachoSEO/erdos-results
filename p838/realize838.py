#!/usr/bin/env python3
"""Try to realize an abstract order type by points (numerical search, exact check).

Minimises sum over triples of relu(delta - s_abc * det(p_a, p_b, p_c))^2 with points
p = tanh(u) in the open square, from random starts (scipy L-BFGS).  Any candidate is
rounded to integers and checked EXACTLY: the integer points must have the prescribed
orientation of every triple.  Only an exact match is reported as a realization.

usage: realize838.py LEVEL_FILE OUT_DIR tries index [index ...]
"""
import sys, os, struct
from itertools import combinations
import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bfp838 import read_level, chirotope


def exact_match(P, m, chi):
    for (a, b, c) in combinations(range(m), 3):
        d = (P[b][0] - P[a][0]) * (P[c][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[c][0] - P[a][0])
        if d == 0 or (1 if d > 0 else -1) != chi[(a, b, c)]:
            return False
    return True


def realize(m, chi, tries, seed=0):
    T = np.array(list(combinations(range(m), 3)))
    S = np.array([chi[tuple(t)] for t in T], dtype=float)
    A, B, C = T[:, 0], T[:, 1], T[:, 2]
    rng = np.random.default_rng(seed)

    def f(u, delta):
        p = np.tanh(u.reshape(m, 2))
        dp = 1 - p * p
        xa, ya = p[A, 0], p[A, 1]; xb, yb = p[B, 0], p[B, 1]; xc, yc = p[C, 0], p[C, 1]
        det = (xb - xa) * (yc - ya) - (yb - ya) * (xc - xa)
        r = np.maximum(0.0, delta - S * det)
        val = (r * r).sum()
        g = -2 * r * S  # d val / d det
        G = np.zeros((m, 2))
        # partial derivatives of det
        np.add.at(G[:, 0], A, g * (-(yc - ya) + (yb - ya)))
        np.add.at(G[:, 1], A, g * (-(xb - xa) + (xc - xa)))
        np.add.at(G[:, 0], B, g * (yc - ya))
        np.add.at(G[:, 1], B, g * (-(xc - xa)))
        np.add.at(G[:, 0], C, g * (-(yb - ya)))
        np.add.at(G[:, 1], C, g * (xb - xa))
        return val, (G * dp).ravel()

    best = None
    for t in range(tries):
        u = rng.normal(size=2 * m) * 0.8
        for delta in (1e-2, 1e-3, 1e-4):
            res = minimize(f, u, args=(delta,), jac=True, method='L-BFGS-B', options={'maxiter': 3000})
            u = res.x
        p = np.tanh(u.reshape(m, 2))
        for scale in (10 ** 4, 10 ** 6, 10 ** 8):
            P = [(int(round(x * scale)), int(round(y * scale))) for x, y in p]
            if exact_match(P, m, chi):
                return P, t
        nbad = int((S * ((p[B, 0] - p[A, 0]) * (p[C, 1] - p[A, 1]) - (p[B, 1] - p[A, 1]) * (p[C, 0] - p[A, 0])) <= 0).sum())
        if best is None or nbad < best:
            best = nbad
    return None, best


def main():
    lvl, outdir, tries = sys.argv[1], sys.argv[2], int(sys.argv[3])
    m, N, K, bud, recs = read_level(lvl)
    os.makedirs(outdir, exist_ok=True)
    for r in [int(x) for x in sys.argv[4:]]:
        chi = chirotope(m, recs[r][0])
        P, info = realize(m, chi, tries, seed=r)
        if P is None:
            print(f"pattern {r}: no realization found in {tries} starts (least number of wrong triples {info})", flush=True)
        else:
            fn = os.path.join(outdir, f"real_{r}.txt")
            with open(fn, 'w') as f:
                f.write(f"# realization of pattern {r} of {os.path.basename(lvl)} (found at start {info})\n")
                for x, y in P:
                    f.write(f"{x} {y}\n")
            print(f"pattern {r}: REALIZED -> {fn}", flush=True)


if __name__ == '__main__':
    main()
