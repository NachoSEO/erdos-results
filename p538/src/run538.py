"""Driver: exact table of W_r(N) = H_N - M_r(N) for N <= X, with certificates.
Usage: python run538.py r X outfile.json.gz
"""
import sys, time, json, gzip
from fractions import Fraction as F
from collections import defaultdict
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from m538 import spf_sieve, omega_sieve, prime_factors, SMALL_PRIMES, ComponentSolver


def fr(x):
    return str(x)


def tree_json(t, snap):
    """Leaves store their multipliers as changes against the component's base snapshot."""
    if 'infeasible' in t:
        return {'infeasible': t['infeasible']}
    if 'var' in t:
        return {'var': t['var'], '1': tree_json(t['1'], snap), '0': tree_json(t['0'], snap)}
    y = t['y']
    dy = {}
    for m in set(y) | set(snap):
        if y.get(m, 0) != snap.get(m, 0):
            dy[str(m)] = fr(y.get(m, 0))
    return {'fix0': t['fix0'], 'fix1': t['fix1'], 'dy': dict(sorted(dy.items(), key=lambda kv: int(kv[0])))}


def first_leaf(t):
    while 'var' in t:
        t = t['1'] if 'infeasible' not in t['1'] else t['0']
    return t


def main():
    r, X, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    store = len(sys.argv) < 5
    t0 = time.time()
    spf = spf_sieve(X)
    om = omega_sieve(spf, X)
    par = {}
    members = {}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a

    def add_el(a):
        if a not in par:
            par[a] = a
            members[a] = {a}

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return ra
        if len(members[ra]) < len(members[rb]):
            ra, rb = rb, ra
        par[rb] = ra
        members[ra] |= members.pop(rb)
        return ra

    cons = {}
    el2c = defaultdict(set)
    R = set()
    Rprev = set()
    base = {}
    dirty = set()
    solver = ComponentSolver()
    changes = []
    last_dump = time.time()

    def dump(Xcur):
        op = gzip.open if out.endswith('.gz') else open
        with op(out + '.part', 'wt') as fh:
            json.dump({'r': r, 'X': Xcur, 'changes': changes}, fh, separators=(',', ':'))
        import os
        os.replace(out + '.part', out)

    for N in range(2, X + 1):
        if time.time() - last_dump > 120 and changes:
            dump(N - 1)
            last_dump = time.time()
        if om[N] < r:
            continue
        ps = sorted(prime_factors(spf, N), reverse=True)
        qr = ps[r - 1]
        touched = []
        for p in SMALL_PRIMES:
            if p >= qr:
                break
            m = p * N
            S = tuple(sorted([N] + [m // q for q in ps if q > p]))
            cons[m] = (S, len(S) - r)
            for a in S:
                add_el(a)
                el2c[a].add(m)
            for a in S[1:]:
                union(S[0], a)
            touched.append(m)
        for m in touched:
            dirty.add(find(cons[m][0][0]))
        bad = [m for m in touched if sum(1 for a in cons[m][0] if a in R) < cons[m][1]]
        if not bad:
            continue
        roots = {find(x) for x in dirty}
        certs = []
        for root in sorted(roots):
            els = members[root]
            cs = {m: cons[m] for a in els for m in el2c[a]}
            inc = R & els
            if not all(sum(1 for a in S if a in inc) >= k for S, k in cs.values()):
                inc = inc | {N}
            RK, cK, tree = solver.solve(els, cs, inc)
            R -= els
            R |= RK
            snap = {m: base[m] for m in cs if m in base}
            certs.append({'key': min(els), 'size': len(els), 'cost': fr(cK), 'tree': tree_json(tree, snap) if store else None})
            for m in cs:
                base.pop(m, None)
            for m, v in first_leaf(tree)['y'].items():
                if v:
                    base[m] = v
        dirty = set()
        W = sum((F(1, a) for a in R), F(0))
        changes.append({'N': N, 'W': fr(W), 'R_add': sorted(R - Rprev), 'R_del': sorted(Rprev - R), 'size': len(R), 'certs': certs})
        Rprev = set(R)
        if len(changes) % 50 == 0:
            print(len(changes), N, float(W), len(R), dict(solver.stats), round(time.time() - t0, 1), flush=True)
    dump(X)
    print('done', len(changes), 'change points', dict(solver.stats), round(time.time() - t0, 1))


if __name__ == '__main__':
    main()
