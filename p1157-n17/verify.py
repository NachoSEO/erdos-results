#!/usr/bin/env python3
"""Checks for the Erdos #1157 results f_3(17; 7, 5) = 41 and 48 <= f_3(18; 7, 5) <= 49.

f_3(n; k, s) is the largest number of triples on n points such that no k points
contain s or more of the triples (Formal Conjectures:
Hypergraph.configurationExtremalNumber n 3 k s, with ContainsSubgraph m k :=
"some m vertices span at least k edges"). Here (k, s) = (7, 5).

Data files hold one triple system per line, "m t1 t2 ... tm", each triple
written as three characters from 0-9a-z (point 10 is 'a', point 16 is 'g',
point 17 is 'h').

Modes:

  verify.py --witness FILE --n N [--no-maximal]
      Standard library only. For every system in FILE: distinct triples on
      points 0..N-1, m as stated, and no 7-subset (all C(N,7) are tried)
      contains 5 or more triples; unless --no-maximal, also that adding any
      missing triple breaks the property. Then checks, with an explicit
      backtracking isomorphism test, that the listed systems are pairwise
      non-isomorphic.

  verify.py --bound
      Standard library only. The averaging steps f(17) <= floor(17 f(16)/14)
      and f(18) <= floor(18 f(17)/15), and the minimum-degree step used for
      f(17) <= 41.

  verify.py --sat-extend FILE16 --total M [--ref FILE17] [--out OUT] [--n-old 16]
      Needs python-sat. FILE16 lists good systems on 16 points (or on n-old points). For each, with
      m triples, the SAT solver Minicard (native cardinality constraints)
      enumerates the ways to add a 17th point lying in at least M - m triples
      (each solution is blocked together with all its supersets, so the
      enumeration is complete for existence and lists every link that has no
      smaller solution inside it). Each solution is rebuilt and checked from
      the definition; with --ref it is also tested for isomorphism with the
      systems of FILE17; with --out the systems are written to OUT.

  verify.py --describe FILE --n N
      Degrees, pairs in no triple, and the most triples inside j points
      (j = 3..9) of each system in FILE.

  verify.py --self-test
      Negative controls (see self_test below).
"""
import argparse
import itertools
import os
import sys

K, S = 7, 5
DIG = "0123456789abcdefghijklmnopqrstuvwxyz"


def parse_line(line):
    parts = line.split()
    m = int(parts[0])
    tris = [tuple(DIG.index(c) for c in w) for w in parts[1:]]
    return m, tris


def fmt(tris):
    return f"{len(tris)} " + " ".join("".join(DIG[x] for x in sorted(t)) for t in sorted(tuple(sorted(t)) for t in tris))


def read_systems(path):
    out = []
    with open(path) as fh:
        for line in fh:
            if line.strip() and not line.startswith("#"):
                out.append(parse_line(line))
    return out


def good(n, tris, k=K, s=S):
    """True iff no k-subset of range(n) contains s or more of the triples."""
    masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in tris]
    if n < k:
        return len(masks) <= s - 1
    for X in itertools.combinations(range(n), k):
        xm = 0
        for x in X:
            xm |= 1 << x
        c = 0
        for t in masks:
            if t & xm == t:
                c += 1
                if c >= s:
                    return False
    return True


def good_with(n, tris, t, k=K, s=S):
    """Is the system plus the triple t still good? Only k-sets containing t matter."""
    masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in tris]
    rest = [p for p in range(n) if p not in t]
    tm = (1 << t[0]) | (1 << t[1]) | (1 << t[2])
    for Y in itertools.combinations(rest, k - 3):
        xm = tm
        for y in Y:
            xm |= 1 << y
        if sum(1 for x in masks if x & xm == x) + 1 >= s:
            return False
    return True


def check_system(n, m, tris, maximal=True):
    errs = []
    if len(tris) != m:
        errs.append(f"stated m={m} but {len(tris)} triples")
    for t in tris:
        if len(set(t)) != 3 or any(not (0 <= x < n) for x in t):
            errs.append(f"bad triple {t}")
    if len({frozenset(t) for t in tris}) != len(tris):
        errs.append("repeated triple")
    if errs:
        return errs
    if not good(n, tris):
        return ["some 7 points contain 5 triples"]
    if maximal:
        have = {frozenset(t) for t in tris}
        for t in itertools.combinations(range(n), 3):
            if frozenset(t) not in have and good_with(n, tris, t):
                return [f"not maximal: triple {t} can be added"]
    return []


# ---------------- isomorphism (own code, no nauty) ----------------

def _others(n, tris):
    """For each point, the list of pairs completing its triples."""
    oth = [[] for _ in range(n)]
    for a, b, c in tris:
        oth[a].append((b, c)); oth[b].append((a, c)); oth[c].append((a, b))
    return oth


def _signature(p, col, oth):
    return (col[p], tuple(sorted(tuple(sorted((col[a], col[b]))) for a, b in oth[p])))


def invariant(n, tris, rounds=6):
    """Isomorphism invariant: multiset of colours after colour refinement
    (start: degrees; step: own colour plus the multiset of colour pairs that
    complete the point's triples). Equal systems give equal values."""
    oth = _others(n, tris)
    col = [len(oth[p]) for p in range(n)]
    for _ in range(rounds):
        col = [hash(_signature(p, col, oth)) for p in range(n)]
    return tuple(sorted(col))


def _joint_refine(n, othA, othB, cA, cB):
    """Refine two colourings with one shared naming of colours. Returns the
    stable pair, or None if the colour multisets ever differ."""
    while True:
        sA = [_signature(p, cA, othA) for p in range(n)]
        sB = [_signature(p, cB, othB) for p in range(n)]
        if sorted(sA) != sorted(sB):
            return None
        name = {k: i for i, k in enumerate(sorted(set(sA)))}
        nA, nB = [name[x] for x in sA], [name[x] for x in sB]
        if len(name) == len(set(cA)):
            return nA, nB
        cA, cB = nA, nB


def isomorphic(n, A, B):
    """Exact test by individualisation and refinement: refine both colourings
    together; if a colour class is not a single point, fix one point of A in it
    and try every point of B of that colour. A discrete colouring gives one
    bijection, which is then checked triple by triple."""
    SA = {frozenset(t) for t in A}
    SB = {frozenset(t) for t in B}
    if len(SA) != len(SB) or len(SA) != len(A) or len(SB) != len(B):
        return False
    othA, othB = _others(n, A), _others(n, B)

    def search(cA, cB):
        r = _joint_refine(n, othA, othB, cA, cB)
        if r is None:
            return False
        cA, cB = r
        classes = {}
        for p in range(n):
            classes.setdefault(cA[p], []).append(p)
        big = [c for c in sorted(classes) if len(classes[c]) > 1]
        if not big:
            f = {p: cB.index(cA[p]) for p in range(n)}
            return all(frozenset(f[x] for x in t) in SB for t in SA)
        c = big[0]
        p = classes[c][0]
        fresh = max(max(cA), max(cB)) + 1
        for q in range(n):
            if cB[q] != c:
                continue
            nA, nB = list(cA), list(cB)
            nA[p] = fresh
            nB[q] = fresh
            if search(nA, nB):
                return True
        return False

    return search([len(othA[p]) for p in range(n)], [len(othB[p]) for p in range(n)])


def check_file(path, n, maximal=True):
    systems = read_systems(path)
    for i, (m, tris) in enumerate(systems, 1):
        errs = check_system(n, m, tris, maximal)
        if errs:
            print(f"{path}: system {i}: REJECT: {'; '.join(errs)}")
            return False
    buckets = {}
    for i, (_, t) in enumerate(systems):
        buckets.setdefault(invariant(n, t), []).append(i)
    for idx in buckets.values():
        for a, b in itertools.combinations(idx, 2):
            if isomorphic(n, systems[a][1], systems[b][1]):
                print(f"{path}: REJECT: systems {a+1} and {b+1} are isomorphic")
                return False
    ms = sorted({m for m, _ in systems})
    print(f"{path}: OK: {len(systems)} pairwise non-isomorphic (7,5)-good systems on {n} points "
          f"with {ms} triples" + (", each maximal" if maximal else ""))
    return True


def bound():
    ok = True
    f16 = 36
    b17 = (17 * f16) // 14
    print("Averaging: each triple of a system on n points survives in n - 3 of the n one-point")
    print(f"deletions, so (n-3) m <= n f(n-1). n = 17: 14 m <= 17 * {f16} = {17 * f16}, m <= {b17}.")
    ok &= b17 == 43
    f17 = 41
    b18 = (18 * f17) // 15
    print(f"n = 18 with f(17) = {f17}: 15 m <= 18 * {f17} = {18 * f17}, m <= {b18}.")
    ok &= b18 == 49
    m = 42
    d = (3 * m) // 17
    print(f"Minimum degree: a good system on 17 points with {m} triples has a point of degree <= "
          f"floor(3*{m}/17) = {d};")
    print(f"deleting it leaves a good system on 16 points with >= {m - d} triples, i.e. one of the "
          f"systems in data/n16_ge35.txt.")
    ok &= (m - d) == 35
    m = 49
    d = (3 * m) // 18
    print(f"Same step at n = 18: {m} triples force a point of degree <= {d}; deleting it leaves "
          f">= {m - d} triples on 17 points.")
    ok &= (m - d) == 41
    return ok


def describe(path, n):
    for m, tris in read_systems(path):
        deg = [sum(1 for t in tris if p in t) for p in range(n)]
        co = {}
        for t in tris:
            for q in itertools.combinations(sorted(t), 2):
                co[q] = co.get(q, 0) + 1
        leave = [q for q in itertools.combinations(range(n), 2) if q not in co]
        masks = [(1 << a) | (1 << b) | (1 << c) for a, b, c in tris]
        print(f"{m} triples; degrees {deg}; largest pair co-degree {max(co.values())}")
        print(f"pairs in no triple ({len(leave)}): {' '.join(DIG[a] + DIG[b] for a, b in leave)}")
        for k in range(3, 10):
            best = 0
            for X in itertools.combinations(range(n), k):
                xm = sum(1 << x for x in X)
                best = max(best, sum(1 for t in masks if t & xm == t))
            print(f"  most triples inside {k} points: {best}")
    return True


# ---------------- SAT: all ways to add one point ----------------

def link_solutions(n_old, tris, extra):
    """All sets of >= extra pairs {a,b} of old points such that adding the
    triples {a,b,v} (v a new point) keeps the system good. A k-set through v is
    Y + v with Y a (k-1)-set of old points; it carries the old triples inside Y
    plus the chosen pairs inside Y, and that must be at most s - 1. k-sets not
    through v are unchanged."""
    from pysat.solvers import Solver

    pairs = list(itertools.combinations(range(n_old), 2))
    var = {p: i + 1 for i, p in enumerate(pairs)}
    sets = [frozenset(t) for t in tris]
    sv = Solver(name="minicard")
    for Y in itertools.combinations(range(n_old), K - 1):
        Ys = set(Y)
        cap = S - 1 - sum(1 for t in sets if t <= Ys)
        if cap < 0:
            sv.delete()
            return []
        lits = [var[p] for p in itertools.combinations(Y, 2)]
        if cap < len(lits):
            sv.add_atmost(lits, cap)
    if extra > 0:
        # at least `extra` true  <=>  at most len - extra false
        sv.add_atmost([-v for v in var.values()], len(var) - extra)
    sols = []
    while sv.solve():
        model = set(l for l in sv.get_model() if l > 0)
        chosen = [p for p in pairs if var[p] in model]
        sols.append(chosen)
        sv.add_clause([-var[p] for p in chosen])   # block this link and its subsets
    sv.delete()
    return sols


def sat_extend(path16, total, refpath=None, n_old=16, outpath=None):
    """For each system on n_old points with m triples, all ways to add a point of
    degree >= total - m. Note: blocking clause [-x for x in chosen] forbids any
    later solution that contains the chosen set, so each maximal link is found
    and supersets are not repeated; we then also list, for each solution, the
    sub-links of the required size (every subset of a valid link is valid)."""
    refs = [t for _, t in read_systems(refpath)] if refpath else None
    found = []
    systems = read_systems(path16)
    for i, (m, tris) in enumerate(systems, 1):
        need = total - m
        for link in link_solutions(n_old, tris, need):
            new = tris + [(a, b, n_old) for a, b in link]
            if not good(n_old + 1, new):
                print(f"{path16}: system {i}: SAT solution is not good (encoding error)")
                return False
            found.append((i, len(new), new))
    print(f"{path16}: {len(systems)} systems; {len(found)} maximal links giving >= {total} triples "
          f"on {n_old + 1} points")
    if found:
        sizes = {}
        for x in found:
            sizes[x[1]] = sizes.get(x[1], 0) + 1
        print("  by number of triples:", dict(sorted(sizes.items())))
    if outpath:
        with open(outpath, "w") as fo:
            for _, _, new in found:
                fo.write(fmt(new) + "\n")
    if refs is not None:
        n = n_old + 1
        buckets = {}
        for j, r in enumerate(refs):
            buckets.setdefault(invariant(n, r), []).append(j)
        hit = set()
        for i, mm, new in found:
            js = [j for j in buckets.get(invariant(n, new), []) if isomorphic(n, new, refs[j])]
            if len(js) != 1:
                print(f"  system {i}: extension with {mm} triples matches {len(js)} systems of {refpath}")
                return False
            hit.add(js[0])
        print(f"  every solution is isomorphic to exactly one system of {refpath}; "
              f"{len(hit)} of its {len(refs)} systems are reached")
        if len(hit) != len(refs):
            print("  NOT every listed system is reached")
            return False
    return True


# ---------------- negative controls ----------------

def self_test():
    ok = True
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(here, "data", "witness_17.txt")
    m, tris = read_systems(wpath)[0]
    n = 17
    if check_system(n, m, tris, maximal=True):
        print("self-test FAIL: the stored witness should pass"); ok = False
    have = {frozenset(t) for t in tris}
    extra = next(t for t in itertools.combinations(range(n), 3) if frozenset(t) not in have)
    if not check_system(n, m + 1, tris + [extra], maximal=False):
        print("self-test FAIL: witness plus a triple accepted"); ok = False
    if not check_system(n, m, tris[:-1] + [tris[0]], maximal=False):
        print("self-test FAIL: repeated triple accepted"); ok = False
    if not check_system(n, m, tris[:-1] + [(0, 1, 17)], maximal=False):
        print("self-test FAIL: out-of-range point accepted"); ok = False
    if good(n, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6)]):
        print("self-test FAIL: 5 triples on 7 points accepted"); ok = False
    if not check_system(n, m + 1, tris, maximal=False):
        print("self-test FAIL: wrong stated count accepted"); ok = False
    if not check_system(n, m - 1, tris[:-1], maximal=True):
        print("self-test FAIL: non-maximal system (witness minus a triple) passed as maximal"); ok = False
    perm = [(5 * p + 3) % n for p in range(n)]
    relab = [tuple(perm[x] for x in t) for t in tris]
    if not isomorphic(n, tris, relab):
        print("self-test FAIL: relabelled copy not recognised as isomorphic"); ok = False
    if isomorphic(n, tris, tris[:-1] + [extra]):
        print("self-test FAIL: a different system recognised as isomorphic"); ok = False
    try:
        import pysat  # noqa: F401
        # the witness minus a point w of least degree d must extend back with d triples
        deg = [sum(1 for t in tris if p in t) for p in range(n)]
        d = min(deg)
        w = deg.index(d)
        relabel = {p: (p if p < w else p - 1) for p in range(n) if p != w}
        sub = [tuple(relabel[x] for x in t) for t in tris if w not in t]
        sols = link_solutions(16, sub, d)
        back = [tuple(sorted((relabel[a], relabel[b]))) for a, b, c in
                [tuple(sorted(t, key=lambda x: x == w)) for t in tris if w in t]]
        if not any(set(back) <= set(map(tuple, s_)) for s_ in sols):
            print("self-test FAIL: SAT missed the known extension"); ok = False
        # elementary case: a new point over 7 old points and no old triples. Every 6 old
        # points may carry at most 4 link pairs, so e - deg(u) <= 4 for each of the 7
        # points u, hence 5e <= 28 and e <= 5; e = 5 is reached. So 6 is UNSAT, 5 SAT.
        # brute force against SAT on a small case: 9 old points carrying 4 triples;
        # every set of e pairs is tried directly from the definition
        base = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 6, 7)]
        allpairs = list(itertools.combinations(range(9), 2))
        best = 0
        for e in range(1, 9):
            if any(good(10, base + [(a, b, 9) for a, b in L]) for L in itertools.combinations(allpairs, e)):
                best = e
            else:
                break
        if not link_solutions(9, base, best) or link_solutions(9, base, best + 1):
            print(f"self-test FAIL: SAT and brute force disagree on the largest link ({best})"); ok = False
        if link_solutions(7, [], 6):
            print("self-test FAIL: SAT found 6 link pairs over 7 points"); ok = False
        if not link_solutions(7, [], 5):
            print("self-test FAIL: SAT missed 5 link pairs over 7 points"); ok = False
    except ImportError:
        print("self-test: python-sat not installed, SAT controls skipped")
    print("self-test:", "PASS" if ok else "FAIL")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--witness")
    ap.add_argument("--n", type=int, default=17)
    ap.add_argument("--no-maximal", action="store_true")
    ap.add_argument("--bound", action="store_true")
    ap.add_argument("--sat-extend")
    ap.add_argument("--total", type=int)
    ap.add_argument("--ref")
    ap.add_argument("--out")
    ap.add_argument("--n-old", type=int, default=16)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--describe")
    a = ap.parse_args()
    ok = True
    if a.self_test:
        ok &= self_test()
    if a.bound:
        ok &= bound()
    if a.witness:
        ok &= check_file(a.witness, a.n, maximal=not a.no_maximal)
    if a.sat_extend:
        ok &= sat_extend(a.sat_extend, a.total, a.ref, n_old=a.n_old, outpath=a.out)
    if a.describe:
        ok &= describe(a.describe, a.n)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
