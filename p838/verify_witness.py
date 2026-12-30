#!/usr/bin/env python3
"""Independent exact check of an upper-bound witness for Erdos problem 838.

f(n) = least number of convex subsets of n points in the plane, no three collinear,
counting the empty set, single points and pairs (the Formal Conjectures convention).

Given integer points, this script
  1. checks that no three are collinear (all C(n,3) determinants nonzero),
  2. counts the subsets in convex position by brute force over all 2^n subsets,
     testing each subset with Andrew's monotone-chain hull (exact integers): a subset is
     convex iff every one of its points is a vertex of its hull,
  3. compares the total with the claimed value.
This method is different from the one used in the search programs (which use the
4-point criterion and clique enumeration).

usage: verify_witness.py POINTS_FILE CLAIMED_TOTAL
       verify_witness.py --self-test
"""
import sys
from itertools import combinations


def read_points(path):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            x, y = line.split()
            pts.append((int(x), int(y)))
    return pts


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def no_three_collinear(pts):
    for a, b, c in combinations(pts, 3):
        if cross(a, b, c) == 0:
            return False
    return True


def hull_size(sub):
    """Number of vertices of the convex hull (strict: no collinear points assumed)."""
    p = sorted(sub)
    if len(p) <= 2:
        return len(p)
    lower = []
    for q in p:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], q) <= 0:
            lower.pop()
        lower.append(q)
    upper = []
    for q in reversed(p):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], q) <= 0:
            upper.pop()
        upper.append(q)
    return len(lower) + len(upper) - 2


def count_convex(pts):
    n = len(pts)
    by_size = [0] * (n + 1)
    for mask in range(1 << n):
        sub = [pts[i] for i in range(n) if mask >> i & 1]
        if hull_size(sub) == len(sub):
            by_size[len(sub)] += 1
    return by_size


def check(pts, claimed, verbose=True):
    if len(set(pts)) != len(pts):
        if verbose:
            print("FAIL: repeated point")
        return False
    if not no_three_collinear(pts):
        if verbose:
            print("FAIL: three collinear points")
        return False
    by_size = count_convex(pts)
    total = sum(by_size)
    if verbose:
        print(f"n = {len(pts)}; convex subsets by size: {by_size}; total = {total}")
    if total != claimed:
        if verbose:
            print(f"FAIL: claimed {claimed}, counted {total}")
        return False
    if verbose:
        print(f"OK: f({len(pts)}) <= {total}")
    return True


def self_test():
    ok = True
    # square: all 16 subsets convex
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    ok &= check(sq, 16, verbose=False)
    # triangle plus interior point: 16 - 1 = 15 (the 4-set is not convex)
    tri = [(0, 0), (4, 0), (0, 4), (1, 1)]
    ok &= check(tri, 15, verbose=False)
    # negative controls: wrong total, collinear triple
    ok &= not check(tri, 16, verbose=False)
    ok &= not check([(0, 0), (1, 1), (2, 2), (5, 0)], 15, verbose=False)
    # 5 points in convex position: 32 convex subsets
    pent = [(0, 0), (4, 0), (5, 3), (2, 5), (-1, 3)]
    ok &= check(pent, 32, verbose=False)
    print("self-test", "PASSED" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        sys.exit(0 if self_test() else 1)
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    pts = read_points(sys.argv[1])
    sys.exit(0 if check(pts, int(sys.argv[2])) else 1)
