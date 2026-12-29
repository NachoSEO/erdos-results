#!/usr/bin/env python3
"""
How the all-even witnesses of even_witness.py were found (not part of any proof).

Usage: search_even_cells.py ALPHA_LO ALPHA_HI T_LO T_HI DEPTH DIGITS
Depth-first search over the cells of the arrangement { t*alpha^n = k } in (ln t, ln alpha)
coordinates, keeping only even k, by convex-polygon clipping in mpmath; prints the centre
of the first cell that survives to DEPTH. Example:
  search_even_cells.py 1.5294 1.5296 2.6 3.0 120 130
"""
import mpmath as mp, sys
a0, a1, t0, t1, N, dps = sys.argv[1:7]
mp.mp.dps = int(dps); N = int(N)
a0, a1, t0, t1 = map(mp.mpf, (a0, a1, t0, t1))
def clip(poly, a, b, c):
    out = []
    for i in range(len(poly)):
        P = poly[i]; Q = poly[(i + 1) % len(poly)]
        fP = a * P[0] + b * P[1] - c; fQ = a * Q[0] + b * Q[1] - c
        if fP <= 0: out.append(P)
        if (fP < 0 < fQ) or (fQ < 0 < fP):
            s = fP / (fP - fQ); out.append((P[0] + s * (Q[0] - P[0]), P[1] + s * (Q[1] - P[1])))
    return out
class Found(Exception): pass
best = [0]
def dfs(poly, n, pre):
    if n - 1 > best[0]: best[0] = n - 1
    if n > N: raise Found((pre, poly))
    vals = [mp.e ** (p[0] + n * p[1]) for p in poly]
    for k in range(int(mp.floor(min(vals))), int(mp.floor(max(vals))) + 1):
        if k % 2: continue
        p2 = clip(poly, -1, -n, -mp.log(k))
        if len(p2) < 3: continue
        p2 = clip(p2, 1, n, mp.log(k + 1))
        if len(p2) < 3: continue
        dfs(p2, n + 1, pre + [k])
sys.setrecursionlimit(100000)
poly = [(mp.log(t0), mp.log(a0)), (mp.log(t1), mp.log(a0)), (mp.log(t1), mp.log(a1)), (mp.log(t0), mp.log(a1))]
try:
    dfs(poly, 1, []); print('no path; best depth', best[0])
except Found as f:
    pre, poly = f.args[0]
    cu = sum(p[0] for p in poly) / len(poly); cv = sum(p[1] for p in poly) / len(poly)
    print('found depth', len(pre))
    print('t_center', mp.nstr(mp.e ** cu, int(dps) - 5))
    print('alpha_center', mp.nstr(mp.e ** cv, int(dps) - 5))
    print('first terms', pre[:12], 'last', pre[-1])
