#!/usr/bin/env python3
"""Verifier 2 (written separately from verify.py, by the same agent).

Works in Cartesian coordinates. The axial point (q, r) is the plane point
(x, y) = (q + r/2, r*sqrt(3)/2). Put X = 2q + r and Y = r, so x = X/2 and y = (sqrt 3/2) Y.
Then |P - P'|^2 = ((X - X')^2 + 3 (Y - Y')^2) / 4, which is compared as the exact integer
4|P - P'|^2. As a third, floating-point cross-check, the distances are also computed with
math.hypot and grouped with a tolerance; the two groupings must agree.
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def run(sets):
    for e in sets:
        P = [(2 * q + r, r) for q, r in e["points"]]
        assert len(set(P)) == len(P) == e["n"], "size or duplicates"
        worst = 0
        allv = set()
        for i, (X, Y) in enumerate(P):
            seen = set()
            fl = []
            for j, (X2, Y2) in enumerate(P):
                if i == j:
                    continue
                v = (X - X2) ** 2 + 3 * (Y - Y2) ** 2   # = 4 * squared distance
                seen.add(v)
                fl.append(math.hypot((X - X2) / 2, (Y - Y2) * math.sqrt(3) / 2))
            fl.sort()
            groups = 1 + sum(1 for a, b in zip(fl, fl[1:]) if b - a > 1e-9)
            assert groups == len(seen), "float and exact groupings disagree"
            worst = max(worst, len(seen))
            allv |= seen
        assert worst <= e["k"], f"k={e['k']} n={e['n']}: a point sees {worst} distances"
        print(f"[verify2] n={e['n']:3d}: every point sees <= {worst} distances (claimed k={e['k']}); "
              f"{len(allv)} distances in total")

if __name__ == "__main__":
    sets = json.load(open(os.path.join(HERE, "data", "sets.json")))
    run(sets)
    run([json.load(open(os.path.join(HERE, "data", "as2013_g20_figure.json")))])   # baseline figure, k = 19
    if "--self-test" in sys.argv:
        bad = [dict(e, k=e["k"] - 1) for e in sets]
        rejected = 0
        for b in bad:
            try:
                run([b])
            except AssertionError:
                rejected += 1
        assert rejected == len(bad), "a control with k-1 was accepted"
        print(f"[verify2] self-test: {rejected}/{len(bad)} controls with k-1 rejected")
    print("[verify2] PASS")
