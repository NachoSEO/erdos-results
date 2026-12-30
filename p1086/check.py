#!/usr/bin/env python3
"""Verifier 1 for the Erdos #1086 lower-bound witnesses (standard library only).

For every line "n D count x,y x,y ..." of data/witnesses.txt it checks, with exact
integer arithmetic, that
  * there are exactly n points, all distinct, with integer coordinates;
  * exactly `count` of the C(n,3) triples have |det(q-p, r-p)| = D (doubled area D);
  * no other positive doubled area occurs more often (so `count` is the best single-area
    count of the set, as a lower bound for g(n) needs only the first check);
and that the table of counts agrees with data/table.txt.

Usage:
  python3 check.py                 check data/witnesses.txt and data/table.txt
  python3 check.py --self-test     negative controls (each must be rejected) and known values
"""
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse_line(line):
    parts = line.split()
    n, d, count = int(parts[0]), int(parts[1]), int(parts[2])
    pts = []
    for tok in parts[3:]:
        xs, ys = tok.split(",")
        pts.append((int(xs), int(ys)))
    return n, d, count, pts


def area_histogram(pts):
    hist = Counter()
    for (ax, ay), (bx, by), (cx, cy) in combinations(pts, 3):
        det = abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay))
        if det:
            hist[det] += 1
    return hist


def check_witness(n, d, count, pts):
    """Return None if the witness is valid, else a reason string."""
    if len(pts) != n:
        return f"expected {n} points, got {len(pts)}"
    if len(set(pts)) != n:
        return "repeated point"
    if d <= 0:
        return "doubled area must be positive"
    hist = area_histogram(pts)
    if hist[d] != count:
        return f"doubled area {d} occurs {hist[d]} times, not {count}"
    top = max(hist.values())
    if top != count:
        return f"another area occurs more often ({top} > {count})"
    return None


def load(path):
    rows = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            rows.append(parse_line(line))
    return rows


def load_table(path):
    table = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            n, value = line.split()[:2]
            table[int(n)] = int(value)
    return table


def main_check():
    rows = load(HERE / "data" / "witnesses.txt")
    table = load_table(HERE / "data" / "table.txt")
    bad = 0
    seen = {}
    for n, d, count, pts in rows:
        why = check_witness(n, d, count, pts)
        if why:
            print(f"FAIL n={n}: {why}")
            bad += 1
        else:
            print(f"ok   n={n:3d}  D={d:2d}  {count} of {n*(n-1)*(n-2)//6} triples")
        seen[n] = count
    if seen != table:
        print("FAIL: witnesses and data/table.txt disagree")
        bad += 1
    print(f"{len(rows)} witnesses, {bad} failures")
    return 1 if bad else 0


# Known configurations used as controls (public values, see README).
GRID_3x3_MINUS_CENTRE = [(x, y) for x in range(3) for y in range(3) if (x, y) != (1, 1)]  # 28 = g(8)
MARQUARDT_12 = [(2, 0), (0, 1), (1, 1), (2, 1), (0, 2), (2, 2), (0, 3), (1, 3), (2, 3), (0, 4), (2, 4), (1, 5)]  # 74 = g(12)


def self_test():
    failures = 0

    def expect(cond, label):
        nonlocal failures
        print(("pass " if cond else "FAIL ") + label)
        if not cond:
            failures += 1

    expect(check_witness(8, 2, 28, GRID_3x3_MINUS_CENTRE) is None, "3x3 grid minus centre: 28 triangles of doubled area 2 (g(8) = 28)")
    expect(check_witness(12, 2, 74, MARQUARDT_12) is None, "Marquardt's 12-point set: 74 (g(12) = 74)")
    expect(check_witness(12, 2, 75, MARQUARDT_12) is not None, "control: claiming 75 for that set is rejected")
    grid4x3 = [(x, y) for x in range(4) for y in range(3)]
    expect(check_witness(12, 2, 70, grid4x3) is None, "4x3 grid: 70")

    rows = load(HERE / "data" / "witnesses.txt")
    n, d, count, pts = rows[len(rows) // 2]
    expect(check_witness(n, d, count, pts) is None, f"shipped witness n={n} accepted")
    expect(check_witness(n, d, count + 1, pts) is not None, "control: count + 1 rejected")
    expect(check_witness(n, d, count - 1, pts) is not None, "control: count - 1 rejected")
    expect(check_witness(n, d + 1, count, pts) is not None, "control: wrong area rejected")
    dup = pts[:-1] + [pts[0]]
    expect(check_witness(n, d, count, dup) is not None, "control: repeated point rejected")
    expect(check_witness(n + 1, d, count, pts) is not None, "control: wrong n rejected")
    moved = list(pts)
    moved[0] = (moved[0][0] + 1000, moved[0][1] + 1)
    expect(check_witness(n, d, count, moved) is not None, "control: one point moved far away rejected")
    line = [(i, 0) for i in range(n)]
    expect(not area_histogram(line), "control: collinear set has no positive area")
    # affine invariance: a unimodular map and a translation keep the count
    mapped = [(2 * x + y + 7, x + y - 3) for x, y in pts]
    expect(check_witness(n, d, count, mapped) is None, "unimodular image of a witness gives the same count")
    sheared = [(x, 3 * y) for x, y in pts]
    expect(check_witness(n, 3 * d, count, sheared) is None, "scaling y by 3 multiplies the doubled area by 3")
    print(f"self-test: {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        sys.exit(self_test())
    sys.exit(main_check())
