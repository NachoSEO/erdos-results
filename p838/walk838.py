#!/usr/bin/env python3
"""Completeness probe: random walk through real 15-point sets with at most T convex subsets.

Starting from a point set, repeatedly move one point by a random integer offset and accept
the move if the set stays in general position and has at most T convex subsets (exact
integer arithmetic).  Every visited set's order type is written in chain838's record format,
so that `second838 canon` can compare it with the search output: each of them must be one of
the level-15 survivors, otherwise the search would be incomplete.

usage: walk838.py START_POINTS T steps seed OUT_LEVEL_FILE [POINTS_DIR]
       (with POINTS_DIR, the first point set met for each labelled order type is saved there)
"""
import sys, os, struct, random, math
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bfp838 import convex_total


def read_points(fn):
    pts = []
    for line in open(fn):
        line = line.strip()
        if line and not line.startswith('#'):
            x, y = line.split(); pts.append((int(x), int(y)))
    return pts


def det(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def chi_of(pts):
    m = len(pts)
    chi = {}
    for a, b, c in combinations(range(m), 3):
        d = det(pts[a], pts[b], pts[c])
        if d == 0:
            return None
        chi[(a, b, c)] = 1 if d > 0 else -1
    return chi


def record(pts, counts, N, K):
    """relabel: 0 = lowest point (a hull vertex), others by angle; pack as chain838 Rec."""
    o = min(range(len(pts)), key=lambda i: (pts[i][1], pts[i][0]))
    others = sorted((i for i in range(len(pts)) if i != o),
                    key=lambda i: math.atan2(pts[i][1] - pts[o][1], pts[i][0] - pts[o][0]))
    P = [pts[o]] + [pts[i] for i in others]
    m = len(P)
    words = [0] * 8
    idx = 0
    for x in range(m):
        for y in range(x + 1, m):
            for z in range(y + 1, m):
                d = det(P[x], P[y], P[z])
                if x == 0:
                    assert d > 0
                    continue
                if d > 0:
                    words[idx >> 6] |= 1 << (idx & 63)
                idx += 1
    c = list(counts[:17]) + [0] * (17 - len(counts[:17]))
    return struct.pack('8Q', *words) + struct.pack('17H', *c) + b'\0' * 6


def counts_by_size(pts, chi):
    m = len(pts)
    def sg(a, b, c):
        return 1 if det(pts[a], pts[b], pts[c]) > 0 else -1
    def conv4(q):
        for i in range(4):
            t = [q[j] for j in range(4) if j != i]
            o = sg(*t)
            if sg(t[0], t[1], q[i]) == o and sg(t[1], t[2], q[i]) == o and sg(t[2], t[0], q[i]) == o:
                return False
        return True
    c4 = {q: conv4(q) for q in combinations(range(m), 4)}
    cnt = [0] * (m + 1)
    stack = [((), 0)]
    while stack:
        cur, s = stack.pop()
        cnt[len(cur)] += 1
        for x in range(s, m):
            if all(c4[t + (x,)] for t in combinations(cur, 3)):
                stack.append((cur + (x,), x + 1))
    return cnt


def main():
    start, T, steps, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    rng = random.Random(seed)
    pts = [(x * 100, y * 100) for x, y in read_points(start)]
    m = len(pts)
    seen = {}
    acc = 0
    for step in range(steps):
        i = rng.randrange(m)
        s = 10 ** rng.uniform(1, 5.5)
        q = list(pts)
        q[i] = (pts[i][0] + int(rng.gauss(0, s)), pts[i][1] + int(rng.gauss(0, s)))
        chi = chi_of(q)
        if chi is None:
            continue
        if convex_total(m, chi) <= T:
            pts = q
            acc += 1
            cnt = counts_by_size(pts, chi)
            rec = record(pts, cnt, 15, 8)
            if rec[:64] not in seen and len(sys.argv) > 6:
                os.makedirs(sys.argv[6], exist_ok=True)
                with open(os.path.join(sys.argv[6], f"walk_{seed}_{len(seen)}.txt"), 'w') as f:
                    f.write(f"# walk from {os.path.basename(start)}, seed {seed}, step {step}, total {sum(cnt)}\n")
                    for x, y in pts:
                        f.write(f"{x} {y}\n")
            seen[rec[:64]] = rec
    with open(out, 'wb') as f:
        f.write(struct.pack('4i', m, 15, 8, len(seen)))
        f.write(struct.pack('q', T - 576))
        for rec in seen.values():
            f.write(rec)
    print(f"{start}: {acc} accepted moves, {len(seen)} distinct labelled order types written to {out}")


if __name__ == '__main__':
    main()
