#!/usr/bin/env python3
"""Compare the witnesses with the public-type baseline and check the structural remarks.

1. Every set in data/baseline_sets.txt is recounted exactly (check.check_witness: n distinct
   points, `count` triangles of doubled area D, no positive area more frequent), and its family
   is checked: "section" sets satisfy Z^2 ∩ conv(S) = S; the "grid" set is the 7x7 grid minus 8
   points; "greedy15" lines start from a 15-point set with 128 triangles of doubled area 2 and
   each adds one point to the line before.
2. It prints n, L(n), D, B*(n), the family of the B* set, L(n) - B*(n), our first baseline
   (max of grid, lattice hexagon and greedy-30 from data/baseline.txt) and the averaging upper
   bound u(n) = floor(n u(n-1) / (n-3)) started from g(12) = 74.
3. Kagome remark: every witness with D = 4 misses exactly one class of Z^2 mod 2, and the
   script lists those that are not convex within that set (K ∩ conv(S) = S, K = Z^2 minus the class).
4. The n = 80 witness lies in x + y odd and (x, y) -> ((x+y-1)/2, (x-y-1)/2) maps it to a full
   convex section of Z^2 with the same count at doubled area D/2.
Exit status 1 if any check fails.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True  # keep the repository free of __pycache__
sys.path.insert(0, str(HERE))
from check import area_histogram, check_witness, load, load_table  # noqa: E402


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(pts):
    pts = sorted(set(pts))
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def full_section(pts, keep=lambda p: True):
    """True if {p in Z^2 : keep(p)} ∩ conv(pts) = pts (exact integer test)."""
    poly = hull(pts)
    m = len(poly)
    inside = set()
    for x in range(min(p[0] for p in pts), max(p[0] for p in pts) + 1):
        for y in range(min(p[1] for p in pts), max(p[1] for p in pts) + 1):
            if keep((x, y)) and all(cross(poly[i], poly[(i + 1) % m], (x, y)) >= 0 for i in range(m)):
                inside.add((x, y))
    return inside == set(pts)


def load_baseline_sets(path):
    rows = {}
    for line in path.read_text().splitlines():
        f = line.split()
        if f and not f[0].startswith("#"):
            pts = [tuple(int(c) for c in t.split(",")) for t in f[4:]]
            rows[int(f[0])] = (int(f[1]), int(f[2]), f[3], pts)
    return rows


def first_baseline():
    grid, hexa, greedy = {}, {}, {}
    for line in (HERE / "data" / "baseline.txt").read_text().splitlines():
        m = re.match(r"n=(\d+) grid=(\d+)\S* hex=(\d+)", line)
        if m:
            n, g, h = map(int, m.groups())
            grid[n], hexa[n] = g, h
        m = re.match(r"greedy n=(\d+) count=(\d+)", line)
        if m:
            greedy[int(m.group(1))] = int(m.group(2))
    return {n: max(grid.get(n, 0), hexa.get(n, 0), greedy.get(n, 0)) for n in set(grid) | set(greedy)}


def main():
    bad = 0
    table = load_table(HERE / "data" / "table.txt")
    witnesses = {n: (d, c, pts) for n, d, c, pts in load(HERE / "data" / "witnesses.txt")}
    base = load_baseline_sets(HERE / "data" / "baseline_sets.txt")
    first = first_baseline()

    prev = None
    for n in sorted(base):
        d, c, fam, pts = base[n]
        why = check_witness(n, d, c, pts)
        if fam == "section" and not full_section(pts):
            why = "not a full convex lattice section"
        if fam == "grid":
            grid = {(x, y) for x in range(7) for y in range(7)}
            if not (set(pts) <= grid and len(grid - set(pts)) == 8):
                why = "not the 7x7 grid minus 8 points"
        if fam == "greedy15":
            if prev is None:
                start = pts[:15]
                hist = area_histogram(start)
                if hist[2] != 128 or max(hist.values()) != 128:
                    why = "start set does not have 128 triangles of doubled area 2"
            elif pts[:-1] != prev:
                why = "not the previous greedy set plus one point"
            prev = pts
        if why:
            print(f"FAIL baseline n={n}: {why}")
            bad += 1

    upper = {12: 74}
    for n in range(13, max(table) + 1):
        upper[n] = n * upper[n - 1] // (n - 3)
    print(f"{'n':>3} {'L(n)':>5} {'D':>2} {'B*':>5} {'family':>8} {'L-B*':>4} {'first':>5} {'upper':>6}")
    claimed = []
    for n in sorted(table):
        d = witnesses[n][0]
        b_d, b, fam, _ = base[n]
        margin = table[n] - b
        if margin > 0 and n != 80:
            claimed.append(n)
        print(f"{n:>3} {table[n]:>5} {d:>2} {b:>5} {fam:>8} {margin:>4} {first.get(n, 0):>5} {upper[n]:>6}")
        if margin < 0 or first.get(n, 0) > b:
            print(f"FAIL n={n}: baseline ordering")
            bad += 1
    print(f"L(n) > B*(n) for {len(claimed)} values: n = {claimed[0]}..{claimed[-1]}"
          f"{'' if claimed == list(range(claimed[0], claimed[-1] + 1)) else ' (with gaps)'}; n = 80 is set aside (see 4.)")

    not_convex = []
    d4 = [n for n in sorted(witnesses) if witnesses[n][0] == 4]
    for n in d4:
        pts = witnesses[n][2]
        missing = {(a, b) for a in range(2) for b in range(2)} - {(x % 2, y % 2) for x, y in pts}
        if len(missing) != 1:
            print(f"FAIL n={n}: misses {len(missing)} classes mod 2, not 1")
            bad += 1
            continue
        cls = missing.pop()
        if not full_section(pts, lambda p: (p[0] % 2, p[1] % 2) != cls):
            not_convex.append(n)
    print(f"{len(d4)} witnesses with D = 4, each missing exactly one class mod 2; "
          f"{len(d4) - len(not_convex)} convex within that set, not convex: {not_convex}")

    d80, c80, w80 = witnesses[80]
    if all((x + y) % 2 == 1 for x, y in w80):
        image = [((x + y - 1) // 2, (x - y - 1) // 2) for x, y in w80]
        why = check_witness(80, d80 // 2, c80, image)
        ok = why is None and full_section(image)
        print(f"n = 80: image under (x,y) -> ((x+y-1)/2, (x-y-1)/2) has {c80} triangles of doubled area "
              f"{d80 // 2} and is a full convex section of Z^2: {ok}")
        bad += not ok
    else:
        print("FAIL n=80: witness not in x + y odd")
        bad += 1
    print(f"compare: {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
