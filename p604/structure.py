#!/usr/bin/env python3
"""Describes each set of data/sets.json as a lattice disc minus some points (exact rational arithmetic).

For each set: (a) the smallest disc around the centroid of the set (mean of its points) that contains
it, and how many lattice points of that disc are missing; (b) the same for the best symmetric centre
(a lattice point, the centroid of a unit triangle, or the midpoint of a unit edge) near the centroid.
Squared distances are a^2 + ab + b^2 in axial coordinates. Informational only; the claims do not use it.
"""
import json, os
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
SYM = {(Fr(0), Fr(0)): "lattice point", (Fr(1, 3), Fr(1, 3)): "triangle centroid", (Fr(2, 3), Fr(2, 3)): "triangle centroid",
       (Fr(1, 2), Fr(0)): "edge midpoint", (Fr(0), Fr(1, 2)): "edge midpoint", (Fr(1, 2), Fr(1, 2)): "edge midpoint"}

def norm(a, b):
    return a * a + a * b + b * b

def disc_fit(pts, c):
    radius2 = max(norm(p[0] - c[0], p[1] - c[1]) for p in pts)
    span = int(float(radius2) ** 0.5) + 4
    q0, r0 = int(c[0]), int(c[1])
    disc = {(q, r) for q in range(q0 - span, q0 + span + 1) for r in range(r0 - span, r0 + span + 1)
            if norm(q - c[0], r - c[1]) <= radius2}
    assert set(pts) <= disc
    return len(disc) - len(pts), len(disc), radius2

for e in json.load(open(os.path.join(HERE, "data", "sets.json"))):
    pts = [tuple(p) for p in e["points"]]
    mean = (Fr(sum(p[0] for p in pts), len(pts)), Fr(sum(p[1] for p in pts), len(pts)))
    miss, size, _ = disc_fit(pts, mean)
    best = min((disc_fit(pts, (q0 + o[0], r0 + o[1])) + (name,)
                for q0 in range(int(mean[0]) - 2, int(mean[0]) + 3) for r0 in range(int(mean[1]) - 2, int(mean[1]) + 3)
                for o, name in SYM.items()), key=lambda t: (t[0], t[2]))
    exact = " (exact disc)" if miss == 0 else ""
    print(f"k={e['k']:2d} n={e['n']:3d}: around its centroid, the {size}-point disc minus {miss}{exact}; "
          f"best symmetric centre: {best[1]}-point disc, squared radius {best[2]}, around {"an" if best[3][0] in "aeiou" else "a"} {best[3]}, minus {best[0]}")
