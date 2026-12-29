#!/usr/bin/env python3
"""Generator for exact values of f_3(N) (Erdos #856, k = 3) with checkable certificates.

f_3(N) = max sum_{n in A} 1/n over A subset of {1..N} with no three distinct elements
having the same pairwise lcm.  Equivalently f_3(N) = H_N - min w(R), where R ranges over
the sets that meet every "equal-lcm triple" inside {1..N} and w(R) = sum_{r in R} 1/r.

For each N the generator writes one certificate line:
  {"N": N, "type": "extend"}            if A*(N-1) + {N} is admissible
                                        (then f(N) = f(N-1) + 1/N, see README)
  {"N": N, "type": "tree", "removed": [...], "cuts": [[...]...], "tree": [...]}
where "tree" is a branch-and-bound tree whose leaves carry exact lower bounds.
The solvers (SCIP, GLOP from OR-tools) are used only to FIND the optimum and the
dual multipliers; nothing they print is trusted: verify856.py rechecks everything
in exact integer arithmetic.
"""
import sys, json, gzip, time, argparse, itertools
from math import lcm
from ortools.linear_solver import pywraplp

SCALE_EXP = 50          # dual multipliers are stored as integers / 2**SCALE_EXP
SCALE = 1 << SCALE_EXP


def factorizations(N):
    spf = list(range(N + 1))
    for i in range(2, int(N ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    fac = [dict() for _ in range(N + 1)]
    for n in range(2, N + 1):
        m, d = n, {}
        while m > 1:
            p = spf[m]
            d[p] = d.get(p, 0) + 1
            m //= p
        fac[n] = d
    return fac


def all_triples(X):
    """Equal-lcm triples a<b<c<=X, by the prime-exponent rule: given a<b with L=lcm(a,b),
    c must carry the full exponent of L at every prime where a or b is deficient, and
    any exponent at primes where a and b agree."""
    fac = factorizations(X)
    out = []
    for a in range(2, X + 1):
        fa = fac[a]
        for b in range(a + 1, X + 1):
            fb = fac[b]
            M, free = 1, []
            for p in set(fa) | set(fb):
                ea, eb = fa.get(p, 0), fb.get(p, 0)
                if ea == eb:
                    free.append((p, ea))
                else:
                    M *= p ** max(ea, eb)
            if M > X:
                continue
            cands = [M]
            for p, e in free:
                cands = [c * p ** j for c in cands for j in range(e + 1) if c * p ** j <= X]
            for c in cands:
                if c > b:
                    out.append((a, b, c))
    out.sort(key=lambda t: (t[2], t[0], t[1]))
    return out


def clique_cuts(triples_N, N):
    """For L = lcm of a triple: pick, for each prime p | L, one element <= N that is deficient
    exactly at p (full exponent elsewhere); together with L itself (if L <= N) every three of
    them form an equal-lcm triple, so at most two can be kept.  Keep cliques of size >= 4."""
    Ls = sorted({lcm(a, b) for a, b, c in triples_N})
    cuts = set()
    for L in Ls:
        m, d, p = L, {}, 2
        while p * p <= m:
            while m % p == 0:
                d[p] = d.get(p, 0) + 1
                m //= p
            p += 1
        if m > 1:
            d[m] = d.get(m, 0) + 1
        groups = []
        for p, e in sorted(d.items()):
            base = L // p ** e
            opts = [base * p ** j for j in range(e) if base * p ** j <= N]
            if opts:
                groups.append(opts)
        hasL = L <= N
        if len(groups) + hasL < 4:
            continue
        combos = itertools.product(*groups)
        for k, cmb in enumerate(combos):
            if k >= 16:
                break
            cuts.add(tuple(sorted(list(cmb) + ([L] if hasL else []))))
    return sorted(cuts)


class Solver:
    def __init__(self, N, triples, cuts):
        self.N = N
        self.V = sorted({i for t in triples for i in t})
        self.cons = [list(t) for t in triples] + [list(S) for S in cuts]
        self.rhs = [1] * len(triples) + [len(S) - 2 for S in cuts]
        self.D = 1
        for i in self.V:
            self.D = lcm(self.D, i)
        self.lp = pywraplp.Solver.CreateSolver('GLOP')
        self.y = {i: self.lp.NumVar(0, 1, f'y{i}') for i in self.V}
        self.rows = []
        for c, b in zip(self.cons, self.rhs):
            self.rows.append(self.lp.Add(sum(self.y[i] for i in c) >= b))
        self.lp.Minimize(sum(self.y[i] * (1.0 / i) for i in self.V))
        self.contains = {i: [] for i in self.V}
        for k, c in enumerate(self.cons):
            for i in c:
                self.contains[i].append(k)

    def solve_lp(self, fix):
        for i in self.V:
            if i in fix:
                self.y[i].SetBounds(fix[i], fix[i])
            else:
                self.y[i].SetBounds(0, 1)
        st = self.lp.Solve()
        if st != pywraplp.Solver.OPTIMAL:
            return None
        sol = {i: self.y[i].solution_value() for i in self.V}
        duals = [max(0.0, r.dual_value()) for r in self.rows]
        return self.lp.Objective().Value(), sol, duals

    def exact_lb_scaled(self, fix, Z):
        """Lower bound * (D * SCALE) for multipliers Z (ints, z = Z/SCALE), exact integers."""
        D = self.D
        total = 0
        for k, Zk in Z.items():
            total += D * Zk * self.rhs[k]
        S = {}
        for k, Zk in Z.items():
            for i in self.cons[k]:
                S[i] = S.get(i, 0) + Zk
        for i in self.V:
            r = (D // i) * SCALE - D * S.get(i, 0)   # reduced cost * D * SCALE
            if i in fix:
                total += r * fix[i]
            elif r < 0:
                total += r
        return total


def weight_scaled(R, D):
    return sum(D // i for i in R) * SCALE


def scip_opt(V, cons, rhs):
    s = pywraplp.Solver.CreateSolver('SCIP')
    s.SetNumThreads(1)
    y = {i: s.BoolVar(f'y{i}') for i in V}
    for c, b in zip(cons, rhs):
        s.Add(sum(y[i] for i in c) >= b)
    s.Minimize(sum(y[i] * (1.0 / i) for i in V))
    s.Solve()
    return sorted(i for i in V if y[i].solution_value() > 0.5)


def build_tree(S, R_best, max_nodes=200000):
    """DFS branch and bound; returns (tree, R_best). Restarts if a better R is found."""
    triples_only = [k for k in range(len(S.cons)) if S.rhs[k] == 1 and len(S.cons[k]) == 3]
    while True:
        UBs = weight_scaled(R_best, S.D)
        tree = []
        better = None
        nodes = 0
        stack = [('node', {})]
        while stack:
            kind, fix = stack.pop()
            if kind == 'emit':
                tree.append(fix)
                continue
            nodes += 1
            if nodes > max_nodes:
                raise RuntimeError('too many nodes')
            # infeasible by fixings?
            dead = any(all(fix.get(i) == 0 for i in S.cons[k]) for k in triples_only)
            if dead:
                tree.append(['I'])
                continue
            # covered by fixed ones?
            ones = {i for i, v in fix.items() if v == 1}
            if all(any(i in ones for i in S.cons[k]) for k in triples_only):
                if weight_scaled(ones, S.D) >= UBs:
                    tree.append(['C'])
                    continue
                better = sorted(ones)
                break
            res = S.solve_lp(fix)
            if res is None:
                raise RuntimeError('LP failed')
            val, sol, duals = res
            Z = {k: int(round(z * SCALE)) for k, z in enumerate(duals) if z > 1e-13}
            Z = {k: v for k, v in Z.items() if v > 0}
            if S.exact_lb_scaled(fix, Z) >= UBs:
                tree.append(['D', sorted(Z.items())])
                continue
            # integral LP solution better than incumbent?
            frac = [i for i in S.V if i not in fix and 1e-7 < sol[i] < 1 - 1e-7]
            if not frac:
                Rint = sorted(i for i in S.V if sol[i] > 0.5)
                feas = all(sum(1 for i in S.cons[k] if i in set(Rint)) >= S.rhs[k] for k in range(len(S.cons)))
                if feas and weight_scaled(Rint, S.D) < UBs:
                    better = Rint
                    break
                # branch on a free variable of an uncovered triple: prefer the incumbent's removed ones
                Rset = set(R_best)
                cand = [i for k in triples_only if not any(j in ones for j in S.cons[k])
                        for i in S.cons[k] if i not in fix]
                pref = [i for i in cand if i in Rset]
                var = min(pref) if pref else min(cand)
                first = 1 if var in Rset else 0
            else:
                var = min(frac)
                first = 1 if sol[var] >= 0.5 else 0
            # preorder: ['B', var] then subtree for y=0 then subtree for y=1
            tree.append(['B', var])
            f0 = dict(fix); f0[var] = 0
            f1 = dict(fix); f1[var] = 1
            # DFS order must match preorder (child 0 first) -> push child1 then child0
            stack.append(('node', f1))
            stack.append(('node', f0))
        if better is None:
            return tree, R_best, nodes
        R_best = better


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max', type=int, required=True)
    ap.add_argument('--min', type=int, default=1)
    ap.add_argument('--out', required=True)
    ap.add_argument('--seed-kept', default=None, help='json file with A*(min-1)')
    ap.add_argument('--standalone', default=None,
                    help='comma-separated list of N: write a self-contained tree record for each')
    a = ap.parse_args()
    if a.standalone:
        Ns = [int(x) for x in a.standalone.split(',')]
        X = max(Ns)
        t0 = time.time()
        T = all_triples(X)
        out = gzip.open(a.out, 'at')
        for N in Ns:
            ts = time.time()
            TN = [t for t in T if t[2] <= N]
            cuts = clique_cuts(TN, N)
            S = Solver(N, TN, cuts)
            R0 = scip_opt(S.V, S.cons, S.rhs)
            print(f'N={N}: SCIP done {time.time()-ts:.1f}s', flush=True)
            tree, R, nodes = build_tree(S, R0)
            out.write(json.dumps({'N': N, 'type': 'tree', 'removed': R, 'cuts': [list(c) for c in cuts],
                                  'tree': tree}) + '\n')
            out.flush()
            print(f'N={N} triples={len(TN)} cuts={len(cuts)} |R|={len(R)} nodes={nodes} '
                  f'{time.time()-ts:.1f}s', flush=True)
        out.close()
        return
    X = a.max
    t0 = time.time()
    T = all_triples(X)
    byN = {}
    for t in T:
        byN.setdefault(t[2], []).append(t)
    print(f'triples up to {X}: {len(T)} ({time.time()-t0:.1f}s)', flush=True)
    kept = set(range(1, a.min))
    if a.seed_kept:
        kept = set(json.load(open(a.seed_kept)))
    TN = [t for t in T if t[2] < a.min]
    out = gzip.open(a.out, 'at')
    for N in range(a.min, X + 1):
        newT = byN.get(N, [])
        TN.extend(newT)
        if not any(t[0] in kept and t[1] in kept for t in newT):
            kept.add(N)
            out.write(json.dumps({'N': N, 'type': 'extend'}) + '\n')
            continue
        ts = time.time()
        cuts = clique_cuts(TN, N)
        S = Solver(N, TN, cuts)
        R0 = scip_opt(S.V, S.cons, S.rhs)
        tree, R, nodes = build_tree(S, R0)
        kept = set(range(1, N + 1)) - set(R)
        out.write(json.dumps({'N': N, 'type': 'tree', 'removed': R, 'cuts': [list(c) for c in cuts],
                              'tree': tree}) + '\n')
        out.flush()
        print(f'N={N} triples={len(TN)} cuts={len(cuts)} |R|={len(R)} nodes={nodes} '
              f'{time.time()-ts:.1f}s total {time.time()-t0:.0f}s', flush=True)
    out.close()


if __name__ == '__main__':
    main()
