#!/usr/bin/env python3
"""Verifier 1 for the #604 locally k-distance sets (exact integer arithmetic, axial coordinates).

A point (q, r) of data/sets.json is q*(1,0) + r*(1/2, sqrt(3)/2). The squared distance of a
difference (a, b) is a*a + a*b + b*b, an integer, and distinct integers mean distinct distances.
For every set the script checks: the points are distinct, every point sees at most k distinct
nonzero distances (and exactly k at some point), and the size n is as stated. It then rebuilds the
f(n) upper-bound table from the sets and data/baseline.json and compares it with data/table.json.

  python3 verify.py             check everything
  python3 verify.py --self-test also run negative controls (each must be rejected)
"""
import json, sys, copy, os

HERE = os.path.dirname(os.path.abspath(__file__))

def sqd(p, q):
    a, b = p[0] - q[0], p[1] - q[1]
    return a * a + a * b + b * b

def pin_counts(points):
    return [len({sqd(p, q) for q in points if q != p}) for p in points]

def check_set(entry):
    pts = [tuple(p) for p in entry["points"]]
    if len(pts) != entry["n"]:
        raise ValueError(f"k={entry['k']}: size {len(pts)} != stated n={entry['n']}")
    if len(set(pts)) != len(pts):
        raise ValueError(f"k={entry['k']}: repeated point")
    pc = pin_counts(pts)
    if max(pc) != entry["k"]:
        raise ValueError(f"k={entry['k']}: max pin count is {max(pc)}, not {entry['k']}")
    tot = len({sqd(p, q) for i, p in enumerate(pts) for q in pts[i + 1:]})
    if tot != entry["total_distances"]:
        raise ValueError(f"k={entry['k']}: total distances {tot} != stated {entry['total_distances']}")
    return max(pc), tot

def build_table(sets, baseline, nmax):
    best = {}  # k -> largest known locally k-distance set
    for k, n in baseline.items():
        best[int(k)] = max(best.get(int(k), 0), n)
    old = dict(best)
    for e in sets:
        best[e["k"]] = max(best.get(e["k"], 0), e["n"])
    def L(b, k):  # monotone in k: a locally k'-distance set with k' <= k is locally k-distance
        return max(v for kk, v in b.items() if kk <= k)
    ks = sorted(best)
    rows = []
    for n in range(min(e["n"] for e in sets) - 1, nmax + 1):
        new = next((k for k in ks if L(best, k) >= n), None)
        prev = next((k for k in ks if L(old, k) >= n), None)
        rows.append([n, new, prev])
    return rows

def main(self_test=False):
    sets = json.load(open(os.path.join(HERE, "data", "sets.json")))
    base = json.load(open(os.path.join(HERE, "data", "baseline.json")))["L_lower_bound"]
    for e in sets:
        mx, tot = check_set(e)
        prev = max(v for kk, v in base.items() if int(kk) <= e["k"])
        if e["n"] <= prev:
            raise ValueError(f"k={e['k']}: n={e['n']} does not beat the baseline {prev}")
        print(f"k={e['k']:2d} n={e['n']:3d}  max pin={mx}  total distances={tot}  baseline L(k)>={prev}  OK")
    # the baseline value L(19) >= 49 comes from a published figure whose pin count we checked
    fig = json.load(open(os.path.join(HERE, "data", "as2013_g20_figure.json")))
    mx, tot = check_set(fig)
    if base[str(fig["k"])] != fig["n"]:
        raise ValueError("baseline.json does not use the Ahmed-Snevily g(20) figure at k=19")
    print(f"baseline: Ahmed-Snevily g(20) figure, n={fig['n']}: max pin={mx}, total distances={tot}, so L(19)>=49  OK")
    tab = json.load(open(os.path.join(HERE, "data", "table.json")))
    rows = build_table(sets, base, tab["nmax"])
    if rows != tab["rows"]:
        raise ValueError("f(n) table does not match data/table.json")
    imp = [r for r in rows if r[1] < r[2]]
    print(f"table n={rows[0][0]}..{rows[-1][0]} rebuilt; {len(imp)} values of n improved: "
          + ", ".join(f"{r[0]}" for r in imp))
    if self_test:
        controls = 0
        for e in sets:
            bad = copy.deepcopy(e); bad["k"] -= 1               # claim one distance fewer
            try: check_set(bad)
            except ValueError: controls += 1
            else: raise SystemExit("control not rejected (k-1)")
            bad = copy.deepcopy(e); bad["points"][0] = bad["points"][1]   # duplicate point
            try: check_set(bad)
            except ValueError: controls += 1
            else: raise SystemExit("control not rejected (duplicate)")
            # pin-count control: add a lattice point next to the set; the pin count must be
            # recomputed and must now exceed k (this tests the counting, not the bookkeeping)
            pts = [tuple(p) for p in e["points"]]
            cand = sorted({(p[0] + a, p[1] + b) for p in pts for a in (-1, 0, 1) for b in (-1, 0, 1)} - set(pts))
            grown = [c for c in cand if max(pin_counts(pts + [c])) > e["k"]]
            if not grown:
                raise SystemExit(f"k={e['k']}: no neighbouring point raises the pin count")
            controls += 1
        print(f"self-test: {controls} negative controls rejected")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main("--self-test" in sys.argv)
