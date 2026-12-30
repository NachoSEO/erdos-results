#!/usr/bin/env python3
"""Verifier 2 for the Erdos #1086 witnesses, written separately from check.py.

It does not use determinants of integer vectors directly. Coordinates are read as exact
rationals (fractions.Fraction), areas are computed with the shoelace formula, and triangles
are counted through pairs: for every unordered pair {p, q} it tallies the areas of the
triangles pqr over the other points r. Each triangle is seen once from each of its three
sides, so every tally must be divisible by 3, and tally / 3 is the number of triangles of
that area. The claim "n points with `count` triangles of area D/2" is accepted only if the
tally for area D/2 equals 3 * count and no other positive area has a larger tally.

Usage:
  python3 verify2.py               check data/witnesses.txt
  python3 verify2.py --self-test   negative controls
"""
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_witnesses(path):
    out = []
    for raw in Path(path).read_text().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        fields = raw.split()
        pts = [tuple(Fraction(c) for c in f.split(",")) for f in fields[3:]]
        out.append((int(fields[0]), Fraction(int(fields[1]), 2), int(fields[2]), pts))
    return out


def shoelace(p, q, r):
    return abs(p[0] * (q[1] - r[1]) + q[0] * (r[1] - p[1]) + r[0] * (p[1] - q[1])) / 2


def side_tally(pts):
    tally = Counter()
    m = len(pts)
    for i in range(m):
        for j in range(i + 1, m):
            p, q = pts[i], pts[j]
            for k in range(m):
                if k != i and k != j:
                    a = shoelace(p, q, pts[k])
                    if a > 0:
                        tally[a] += 1
    return tally


def verdict(n, area, count, pts):
    if len(pts) != n or len(set(pts)) != n:
        return "wrong number of distinct points"
    tally = side_tally(pts)
    if any(v % 3 for v in tally.values()):
        return "tally not divisible by 3 (internal error)"
    if tally[area] != 3 * count:
        return f"area {area}: {tally[area] // 3} triangles, claimed {count}"
    if max(tally.values()) > 3 * count:
        return "a different area is more frequent"
    return None


def run():
    rows = read_witnesses(HERE / "data" / "witnesses.txt")
    bad = 0
    for n, area, count, pts in rows:
        v = verdict(n, area, count, pts)
        print(f"{'FAIL' if v else 'ok  '} n={n} area={area} count={count}" + (f": {v}" if v else ""))
        bad += v is not None
    print(f"verify2: {len(rows)} witnesses, {bad} rejected")
    return 1 if bad else 0


def self_test():
    rows = read_witnesses(HERE / "data" / "witnesses.txt")
    n, area, count, pts = rows[0]
    trials = [
        ("shipped witness", (n, area, count, pts), True),
        ("count off by one", (n, area, count + 1, pts), False),
        ("half the area", (n, area / 2, count, pts), False),
        ("point dropped", (n, area, count, pts[1:]), False),
        ("point duplicated", (n, area, count, pts[1:] + [pts[1]]), False),
        ("one point perturbed by 1/7", (n, area, count, [(pts[0][0] + Fraction(1, 7), pts[0][1])] + pts[1:]), False),
        # an affine map of determinant 1/2 halves every area: same count at half the area
        ("affine image, det 1/2", (n, area / 2, count, [(x / 2 + y / 3, y) for x, y in pts]), True),
    ]
    fails = 0
    for label, args, should_pass in trials:
        ok = verdict(*args) is None
        good = ok == should_pass
        fails += not good
        print(f"{'pass' if good else 'FAIL'} {label}: {'accepted' if ok else 'rejected'}")
    print(f"verify2 self-test: {fails} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv[1:] else run())
