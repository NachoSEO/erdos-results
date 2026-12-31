"""Generate exclusion certificates for Erdős #688: primes in [7, n] cannot cover {1..n}.

A certificate is a tree. Each internal node fixes the residue class of the smallest prime
not yet fixed, with one child per residue a mod p. Each leaf carries integer weights w(x) >= 0
on the still-uncovered points x with
    sum_{remaining primes p} max_a sum_{x uncovered, x = a mod p} w(x)  <  sum_{x uncovered} w(x),
which proves that the remaining primes cannot cover the remaining points (Farkas / LP duality,
here only its trivial direction is used: one class per prime covers at most max_a weight).

The LP (max 1 - sum_p t_p, sum w = 1, class weight <= t_p) is solved in floating point
(OR-Tools GLOP, one model per n, re-solved with changed bounds at each node); weights are then rounded to integers and the leaf
inequality is re-checked in exact integer arithmetic. Only the integers are stored.
Search code; the proof is the certificate file, checked by verify.py.
"""
import json, sys, time
from ortools.linear_solver import pywraplp


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def integer_slack(weights, uncovered, primes):
    """Exact: total - sum_p max class weight (positive means the leaf is closed)."""
    total = sum(weights.get(x, 0) for x in uncovered)
    used = 0
    for p in primes:
        best = {}
        for x in uncovered:
            wx = weights.get(x, 0)
            if wx:
                best[x % p] = best.get(x % p, 0) + wx
        used += max(best.values()) if best else 0
    return total - used


def round_weights(wf, uncovered, primes):
    for scale in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7, 10 ** 8):
        wi = {x: int(round(v * scale)) for x, v in wf.items() if round(v * scale) > 0}
        s = integer_slack(wi, uncovered, primes)
        if s > 0:
            return wi, s
    return None, None


class LPModel:
    """One GLOP model per (n, q); nodes only change bounds and objective (warm re-solve)."""

    def __init__(self, n, primes):
        self.n, self.primes = n, primes
        self.solver = solver = pywraplp.Solver.CreateSolver("GLOP")
        inf = solver.infinity()
        self.w = {x: solver.NumVar(0, inf, "") for x in range(1, n + 1)}
        self.t = {p: solver.NumVar(0, inf, "") for p in primes}
        norm = solver.Constraint(1, 1)
        for x in range(1, n + 1):
            norm.SetCoefficient(self.w[x], 1)
        for p in primes:
            classes = {}
            for x in range(1, n + 1):
                classes.setdefault(x % p, []).append(x)
            for xs in classes.values():
                row = solver.Constraint(-inf, 0)
                for x in xs:
                    row.SetCoefficient(self.w[x], 1)
                row.SetCoefficient(self.t[p], -1)
        self.obj = solver.Objective()
        self.obj.SetOffset(1)
        self.obj.SetMaximization()

    def solve(self, covered, fixed_primes):
        inf = self.solver.infinity()
        for x, v in self.w.items():
            v.SetUb(0 if x in covered else inf)
        for p, v in self.t.items():
            self.obj.SetCoefficient(v, 0 if p in fixed_primes else -1)
        if self.solver.Solve() != pywraplp.Solver.OPTIMAL:
            return None, None
        return self.obj.Value(), {x: v.solution_value() for x, v in self.w.items() if x not in covered}


MODEL = {}
stats = {"lp": 0}
import os
SKIP_ROOT = os.environ.get("SKIP_ROOT") == "1"
USE_MIRROR = os.environ.get("USE_MIRROR") == "1"
PROGRESS = os.environ.get("PROGRESS") == "1"


def build(n, primes_all, fixed, covered, max_depth):
    """Return a certificate node for the subproblem, or None if not closed within max_depth."""
    remaining = [p for p in primes_all if p not in {p for p, _ in fixed}]
    uncovered = [x for x in range(1, n + 1) if x not in covered]
    value = None
    if not (SKIP_ROOT and not fixed):
        stats["lp"] += 1
        if PROGRESS and stats["lp"] % 50 == 0:  # PROGRESS=1 was set for the depth-5 runs
            print(f"  progress n={n}: {stats['lp']} LPs, path {fixed}", flush=True)
        model = MODEL.get((n, primes_all[0]))
        if model is None:
            model = MODEL[(n, primes_all[0])] = LPModel(n, primes_all)
        value, wf = model.solve(covered, {p for p, _ in fixed})
    if value is not None and value > 1e-9:
        wi, slack = round_weights(wf, uncovered, remaining)
        if wi is not None:
            return {"leaf": {str(x): wi[x] for x in sorted(wi)}, "slack": slack}
    if len(fixed) >= max_depth:
        return None
    p = remaining[0]
    residues = list(range(p))
    mirror = False
    if not fixed and USE_MIRROR:
        # x -> n+1-x maps a covering with a_p to one with (n+1-a_p) mod p, so at the root
        # it suffices to exclude one residue from each pair {a, (n+1-a) mod p}.
        residues = [a for a in range(p) if a <= (n + 1 - a) % p]
        mirror = True
    children = []
    for a in residues:
        newcov = covered | {x for x in range(1, n + 1) if x % p == a}
        child = build(n, primes_all, fixed + [(p, a)], newcov, max_depth)
        if child is None:
            return None
        children.append(child)
    return {"branch": p, "residues": residues, "mirror": mirror, "children": children}


def count(node):
    if "leaf" in node:
        return 0, 1
    i, l = 1, 0
    for c in node["children"]:
        ci, cl = count(c)
        i += ci; l += cl
    return i, l


if __name__ == "__main__":
    q = int(sys.argv[1]); max_depth = int(sys.argv[2]); out = sys.argv[3]
    ns = [int(a) for a in sys.argv[4:]]
    try:
        certs = json.load(open(out))
    except FileNotFoundError:
        certs = {}
    for n in ns:
        key = f"{n}_{q}"
        if key in certs:
            continue
        t0 = time.time(); stats["lp"] = 0
        primes_all = [p for p in primes_upto(n) if p >= q]
        node = build(n, primes_all, [], frozenset(), max_depth)
        dt = time.time() - t0
        if node is None:
            print(f"n={n} q={q}: NOT closed at depth {max_depth} ({stats['lp']} LPs, {dt:.1f}s)", flush=True)
            continue
        i, l = count(node)
        print(f"n={n} q={q}: closed, {i} internal, {l} leaves, {stats['lp']} LPs, {dt:.1f}s", flush=True)
        certs[key] = {"n": n, "q": q, "tree": node}
        json.dump(certs, open(out, "w"))
