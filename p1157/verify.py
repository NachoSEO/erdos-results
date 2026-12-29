#!/usr/bin/env python3
"""Checks for the Erdos #1157 result f_3(16; 7, 5) = 36.

f_3(n; k, s) is the largest number of triples on n points such that no k points
contain s or more of the triples (Formal Conjectures:
Hypergraph.configurationExtremalNumber n 3 k s, with ContainsSubgraph m k :=
"some m vertices span at least k edges").

Data files hold one triple system per line, "m t1 t2 ... tm", each triple
written as three hex digits (points 0..f).

Modes:

  verify.py --witness FILE [--n 16] [--no-maximal]
      Standard library only. For every system in FILE: distinct triples on
      points 0..n-1, m as stated, and no 7-subset (all C(n,7) are tried)
      contains 5 or more triples; unless --no-maximal, also that adding any
      missing triple breaks the property. Then checks, with an explicit
      backtracking isomorphism test, that the listed systems are pairwise
      non-isomorphic.

  verify.py --bound
      Standard library only. Prints the averaging bound
      f(16) <= floor(16 f(15) / 13) = 36 from f(15; 7, 5) = 30.

  verify.py --sat-unique FILE15 --ref FILE16
      Needs python-sat. FILE15 lists the 30-triple (7,5)-good systems on 15
      points. For each, a SAT solver (CaDiCaL) enumerates every way to add a
      16th point lying in at least 6 triples; each solution is rebuilt, checked
      from the definition and tested for isomorphism with the systems in
      FILE16. Prints the number of solutions and whether all are isomorphic to
      a system of FILE16.

  verify.py --describe FILE
      Degrees, pairs in no triple, and the most triples inside k points
      (k = 3..9) of each system in FILE.

  verify.py --self-test
      Negative controls (see self_test below).
"""
import argparse
import itertools
import os
import sys

K, S = 7, 5


def parse_line(line):
    parts = line.split()
    m = int(parts[0])
    tris = [tuple(int(c, 16) for c in w) for w in parts[1:]]
    return m, tris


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
    f15 = 30
    b = (16 * f15) // 13
    print("Averaging: each triple of a system on 16 points survives in 13 of the 16 one-point")
    print(f"deletions, each of which has at most f(15;7,5) = {f15} triples, so 13 m <= 16 * {f15},")
    print(f"m <= {16 * f15}/13, i.e. f(16;7,5) <= {b}.")
    return b == 36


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
        print(f"pairs in no triple ({len(leave)}): {leave}")
        for k in range(3, 10):
            best = 0
            for X in itertools.combinations(range(n), k):
                xm = sum(1 << x for x in X)
                best = max(best, sum(1 for t in masks if t & xm == t))
            print(f"  most triples inside {k} points: {best}")
    return True


# ---------------- SAT: all ways to add a 16th point ----------------

def link_solutions(n_old, tris, extra):
    """All sets of >= extra pairs {a,b} such that adding {a,b,v} (v new) keeps goodness."""
    from pysat.card import CardEnc, EncType
    from pysat.formula import IDPool
    from pysat.solvers import Solver

    pool = IDPool()
    pairs = list(itertools.combinations(range(n_old), 2))
    var = {p: pool.id(("x", p)) for p in pairs}
    clauses = []
    sets = [frozenset(t) for t in tris]
    # a 7-set through v is Y + v, Y a 6-set of old points: old triples inside Y
    # plus chosen pairs inside Y must be at most 4
    for Y in itertools.combinations(range(n_old), K - 1):
        Ys = set(Y)
        cap = S - 1 - sum(1 for t in sets if t <= Ys)
        lits = [var[p] for p in itertools.combinations(Y, 2)]
        if cap < 0:
            return []
        if cap < len(lits):
            clauses.extend(CardEnc.atmost(lits=lits, bound=cap, vpool=pool,
                                          encoding=EncType.seqcounter).clauses)
    clauses.extend(CardEnc.atleast(lits=list(var.values()), bound=extra, vpool=pool,
                                   encoding=EncType.seqcounter).clauses)
    sols = []
    with Solver(name="cadical153", bootstrap_with=clauses) as sv:
        while sv.solve():
            model = set(l for l in sv.get_model() if l > 0)
            chosen = [p for p in pairs if var[p] in model]
            sols.append(chosen)
            sv.add_clause([-var[p] for p in chosen])   # block this link (and its supersets)
    return sols


def sat_unique(path15, path16, extra=6):
    refs = [t for _, t in read_systems(path16)]
    total = 0
    for i, (m, tris) in enumerate(read_systems(path15), 1):
        n_old = 15
        for link in link_solutions(n_old, tris, extra):
            total += 1
            new = tris + [(a, b, n_old) for a, b in link]
            if not good(16, new):
                print(f"{path15}: system {i}: SAT solution is not good (encoding error)")
                return False
            if not any(isomorphic(16, new, r) for r in refs):
                print(f"{path15}: system {i}: extension with {len(new)} triples NOT isomorphic to {path16}")
                return False
    print(f"{path15}: OK: {total} ways in all to add a point of degree >= {extra}; "
          f"every resulting system is isomorphic to one in {path16}")
    return True


# ---------------- negative controls ----------------

def self_test():
    ok = True
    here = os.path.dirname(os.path.abspath(__file__))
    m, tris = read_systems(os.path.join(here, "data", "extremal_16_36.txt"))[0]
    if check_system(16, m, tris, maximal=True):
        print("self-test FAIL: the stored witness should pass"); ok = False
    have = {frozenset(t) for t in tris}
    extra = next(t for t in itertools.combinations(range(16), 3) if frozenset(t) not in have)
    if not check_system(16, m + 1, tris + [extra], maximal=False):
        print("self-test FAIL: witness plus a triple accepted"); ok = False
    if not check_system(16, m, tris[:-1] + [tris[0]], maximal=False):
        print("self-test FAIL: repeated triple accepted"); ok = False
    if good(16, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6)]):
        print("self-test FAIL: 5 triples on 7 points accepted"); ok = False
    if not check_system(16, m + 1, tris, maximal=False):
        print("self-test FAIL: wrong stated count accepted"); ok = False
    if not check_system(16, m - 1, tris[:-1], maximal=True):
        print("self-test FAIL: non-maximal system (witness minus a triple) passed as maximal"); ok = False
    perm = [(5 * p + 3) % 16 for p in range(16)]
    relab = [tuple(perm[x] for x in t) for t in tris]
    if not isomorphic(16, tris, relab):
        print("self-test FAIL: relabelled copy not recognised as isomorphic"); ok = False
    if isomorphic(16, tris, tris[:-1] + [extra]):
        print("self-test FAIL: a different system recognised as isomorphic"); ok = False
    try:
        import pysat  # noqa: F401
        # the witness minus a point w of degree 6 must extend back, and only by links
        # that give systems isomorphic to the witness
        w = next(p for p in range(16) if sum(1 for t in tris if p in t) == 6)
        relabel = {p: (p if p < w else p - 1) for p in range(16) if p != w}
        relabel[w] = 15
        sub = [tuple(relabel[x] for x in t) for t in tris if w not in t]
        sols = link_solutions(15, sub, 6)
        if not sols:
            print("self-test FAIL: SAT missed a known extension"); ok = False
        if len(sols) != 1 or link_solutions(15, sub, 7):
            print("self-test FAIL: the witness minus a degree-6 point should extend back in exactly"
                  " one way with 6 triples and in none with 7"); ok = False
        # elementary case: a new point over 7 old points and no old triples. Every 6 old
        # points may carry at most 4 link pairs, so e - deg(u) <= 4 for each of the 7
        # points u, hence 5e <= 28 and e <= 5; e = 5 is reached by a path on 3 points
        # plus two disjoint pairs. So degree 6 is UNSAT and degree 5 is SAT.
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
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--no-maximal", action="store_true")
    ap.add_argument("--bound", action="store_true")
    ap.add_argument("--sat-unique")
    ap.add_argument("--ref")
    ap.add_argument("--extra", type=int, default=6)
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
    if a.sat_unique:
        ok &= sat_unique(a.sat_unique, a.ref, a.extra)
    if a.describe:
        ok &= describe(a.describe, a.n)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
