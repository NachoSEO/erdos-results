"""Exact computation of M_r(N) for Erdos problem #538, with LP-duality certificates.

W_r(N) = H_N - M_r(N) is the least sum of 1/a over a removal set R in [1, N] such that
every m keeps at most r representations m = p*a (p prime, a in [1,N] minus R).

Constraint generation (level N = current upper end of the interval):
for m = p*a with a <= N, the representations of m are the primes q | m with m/q <= N.
When the level rises from N-1 to N, the only constraints that change are the m = p*N
(p prime), whose qualifying primes are p and the primes q | N with q > p.
The constraint for m is: remove at least |S_m| - r elements of S_m = {m/q}.

Optimality certificates: for any y >= 0 on the constraints and any box of fixings
l <= x <= u (0/1), the Lagrangian bound
   LB = sum_m k_m y_m + sum_a min_{x_a in [l_a,u_a]} (1/a - load_a) x_a,
   load_a = sum_{m : a in S_m} y_m,
is a lower bound for the cost of every 0/1 feasible x in the box. A branching tree whose
leaves carry such y (or a constraint that cannot be met) bounds every feasible removal set.
"""
import numpy as np
from fractions import Fraction as F
from collections import defaultdict
from ortools.linear_solver import pywraplp

SMALL_PRIMES = [p for p in range(2, 1000) if all(p % d for d in range(2, int(p ** .5) + 1))]


def spf_sieve(X):
    spf = np.zeros(X + 1, np.int32)
    for p in range(2, int(X ** .5) + 1):
        if spf[p] == 0:
            idx = np.arange(p * p, X + 1, p)
            sub = spf[idx]
            sub[sub == 0] = p
            spf[idx] = sub
    return spf


def omega_sieve(spf, X):
    om = np.zeros(X + 1, np.int8)
    isp = spf == 0
    isp[:2] = False
    for p in np.nonzero(isp)[0]:
        om[p::p] += 1
    return om


def prime_factors(spf, n):
    out = []
    while n > 1:
        p = int(spf[n]) or n
        out.append(p)
        while n % p == 0:
            n //= p
    return out


def lagrangian_bound(constraints, y, fix0, fix1, elements):
    """constraints: dict m -> (S, k); y: dict m -> Fraction >= 0 (missing = 0)."""
    load = defaultdict(F)
    total = F(0)
    for m, ym in y.items():
        if ym == 0 or m not in constraints:
            continue
        S, k = constraints[m]
        total += k * ym
        for a in S:
            load[a] += ym
    for a in elements:
        red = F(1, a) - load.get(a, 0)
        if a in fix1:
            total += red
        elif a in fix0:
            pass
        elif red < 0:
            total += red
    return total


class ComponentSolver:
    def __init__(self):
        self.stats = defaultdict(int)

    def build(self, els, cons):
        s = pywraplp.Solver.CreateSolver('GLOP')
        x = {a: s.NumVar(0, 1, '') for a in els}
        row = {m: s.Add(sum(x[a] for a in S) >= k) for m, (S, k) in cons.items()}
        s.Minimize(sum(x[a] * (1.0 / a) for a in els))
        return s, x, row

    def lp(self, model, els, cons, fix0, fix1):
        """Re-solve the LP relaxation (GLOP, warm start) under fixings; return x values and an exact dual y."""
        s, x, row = model
        for a in els:
            x[a].SetBounds(1 if a in fix1 else 0, 0 if a in fix0 else 1)
        st = s.Solve()
        self.stats['lp'] += 1
        if st != 0:
            return None
        xv = {a: x[a].solution_value() for a in els}
        BASIC = pywraplp.Solver.BASIC
        zero = {m for m in cons if row[m].basis_status() == BASIC}
        el2c = defaultdict(list)
        for m, (S, k) in cons.items():
            if m not in zero:
                for a in S:
                    el2c[a].append(m)
        eqs = [[set(el2c[a]), F(1, a)] for a in els if x[a].basis_status() == BASIC]
        y = {m: F(0) for m in zero}
        unknown = [m for m in cons if m not in zero]
        if len(eqs) != len(unknown):
            self.stats['basis_mismatch'] += 1
        inv = defaultdict(list)
        for i, (ms, _) in enumerate(eqs):
            for m in ms:
                inv[m].append(i)
        done = set()
        stack = [i for i, (ms, _) in enumerate(eqs) if len(ms) == 1]
        while stack:
            i = stack.pop()
            if i in done or len(eqs[i][0]) != 1:
                continue
            done.add(i)
            m = next(iter(eqs[i][0]))
            val = eqs[i][1]
            y[m] = val
            for j in inv[m]:
                if j not in done and m in eqs[j][0]:
                    eqs[j][0].discard(m)
                    eqs[j][1] -= val
                    if len(eqs[j][0]) == 1:
                        stack.append(j)
        rest = [e for i, e in enumerate(eqs) if i not in done and e[0]]
        if rest:
            self.stats['gauss'] += 1
            # sparse Gauss-Jordan over the rationals; rows are dicts {m: coeff}, plus rhs
            rows = [({m: F(1) for m in ms}, rhs) for ms, rhs in rest]
            col_rows = defaultdict(set)
            for i, (d, _) in enumerate(rows):
                for m in d:
                    col_rows[m].add(i)
            alive = set(range(len(rows)))
            pivots = []  # (row index, column)
            while True:
                cand = [i for i in alive if rows[i][0]]
                if not cand:
                    break
                i = min(cand, key=lambda j: len(rows[j][0]))
                d, rhs = rows[i]
                c = min(d, key=lambda m: len(col_rows[m]))
                pv = d[c]
                d = {m: v / pv for m, v in d.items()}
                rhs = rhs / pv
                rows[i] = (d, rhs)
                alive.discard(i)
                pivots.append((i, c))
                for j in list(col_rows[c]):
                    if j == i:
                        continue
                    dj, rj = rows[j]
                    f = dj.get(c)
                    if not f:
                        continue
                    for m, v in d.items():
                        nv = dj.get(m, 0) - f * v
                        if nv:
                            if m not in dj:
                                col_rows[m].add(j)
                            dj[m] = nv
                        else:
                            if m in dj:
                                del dj[m]
                                col_rows[m].discard(j)
                    rows[j] = (dj, rj - f * rhs)
            # back substitution (pivot rows were reduced only forward; resolve in reverse order)
            for i, c in reversed(pivots):
                d, rhs = rows[i]
                val = rhs - sum((v * y.get(m, F(0)) for m, v in d.items() if m != c), F(0))
                y[c] = val
        for m in unknown:
            y.setdefault(m, F(0))
        for m in y:
            if y[m] < 0:
                self.stats['neg_clip'] += 1
                y[m] = F(0)
        return xv, y

    def solve(self, els, cons, incumbent=None):
        """Exact optimum of one component. Returns (R, cost, tree). Leaves carry y >= 0."""
        els = sorted(els)
        model = self.build(els, cons)
        best = [None, None]
        if incumbent is not None:
            assert all(sum(1 for a in S if a in incumbent) >= k for S, k in cons.values())
            best = [sum((F(1, a) for a in incumbent), F(0)), set(incumbent)]

        def node(fix0, fix1):
            self.stats['nodes'] += 1
            for m, (S, k) in cons.items():
                if sum(1 for a in S if a not in fix0) < k:
                    return {'infeasible': m}
            res = self.lp(model, els, cons, fix0, fix1)
            if res is None:
                raise RuntimeError('LP infeasible without combinatorial witness')
            xv, y = res
            lb = lagrangian_bound(cons, y, fix0, fix1, els)
            leaf = {'fix0': sorted(fix0), 'fix1': sorted(fix1), 'y': {m: v for m, v in y.items() if v != 0}}
            frac = [a for a in els if 1e-7 < xv[a] < 1 - 1e-7]
            if not frac:
                Rk = {a for a in els if xv[a] > 0.5}
                if all(sum(1 for a in S if a in Rk) >= k for S, k in cons.values()):
                    c = sum((F(1, a) for a in Rk), F(0))
                    if best[0] is None or c < best[0]:
                        best[0], best[1] = c, Rk
            if best[0] is not None and lb >= best[0]:
                return leaf
            if not frac:
                raise RuntimeError('integral LP point but bound below incumbent')
            self.stats['branch'] += 1
            a = max(frac, key=lambda b: min(xv[b], 1 - xv[b]))
            t1 = node(fix0, fix1 | {a})
            t0 = node(fix0 | {a}, fix1)
            return {'var': a, '1': t1, '0': t0}

        tree = node(frozenset(), frozenset())
        return best[1], best[0], tree
