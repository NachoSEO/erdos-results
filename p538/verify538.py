#!/usr/bin/env python3
"""Independent exact verifier for the tables of W_r(N) = H_N - M_r(N) (Erdos problem #538).

It uses only the Python standard library (fractions, json, gzip). It does not import the solver.

Definitions. A subset A of {1..N} is admissible when every m has at most r representations m = p*a
with p prime and a in A. M_r(N) is the largest sum of 1/a over admissible A, and W_r(N) = H_N - M_r(N)
is the least sum of 1/a over a removal set R (A = [1,N] minus R).

What is checked, for every change point N_i of a table (N_1 < N_2 < ... ; L_i = N_{i+1} - 1, or X):
  (a) the removal set R_i lies in [1, N_i] and W_i = sum of 1/a over R_i, exactly;
  (b) R_i is admissible-making at level L_i: every m keeps at most r representations;
  (c) every removal set at level N_i costs at least W_i: the certificate gives, per connected
      component of the constraint hypergraph at level N_i, a branching tree whose leaves carry
      y >= 0; the Lagrangian bound of each leaf, computed here from scratch, is >= the component's
      share, and the shares add up to at least W_i;
  (d) no constraint exists below N_1 (so W = 0 there).
Two short lemmas (stated in the README) turn (a)-(d) into W_r(N) = W_i for N_i <= N <= L_i:
constraints only get stronger as N grows, so feasibility at L_i gives feasibility on [N_i, L_i], and
restricting any feasible set at level N to [1, N_i] gives one at level N_i, so W_r is nondecreasing.

Constraint generation here is direct, from the definition: m has a representation m = q*(m/q) with
a = m/q in [1, N] for each prime q | m with m/q <= N. If m has r+1 of them, q_1 < ... < q_{r+1},
then q_2*...*q_{r+1} divides m/q_1 <= N, so q_1 <= P(r, N) (the largest prime q whose next r primes
have product <= N) and m <= N*P. All m <= X*P are factored by trial division over a prime list.

Usage:  python3 verify538.py table.json[.gz] [...]      verify tables
        python3 verify538.py --self-test                 brute-force and negative controls
"""
import sys, json, gzip, hashlib
from fractions import Fraction as F


def primes_upto(n):
    if n < 2:
        return []
    bs = bytearray([1]) * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i::i] = bytearray(len(bs[i * i::i]))
    return [i for i in range(n + 1) if bs[i]]


def bound_P(r, X):
    ps = primes_upto(1000)
    P = None
    for i, q in enumerate(ps):
        nxt = ps[i + 1:i + 1 + r]
        prod = 1
        for v in nxt:
            prod *= v
        if prod <= X:
            P = q
        else:
            break
    return P


def gen_constraints(r, X):
    """Return dict m -> sorted tuple of all a = m/q <= X (q prime, q | m), for m with >= r+1 of them."""
    P = bound_P(r, X)
    if P is None:
        return {}
    M = X * P
    # count distinct prime factors with a byte array, then factor the candidates by trial division
    om = bytearray(M + 1)
    plist = primes_upto(M)
    for p in plist:
        for j in range(p, M + 1, p):
            om[j] += 1
    small = primes_upto(int(M ** 0.5) + 1)
    out = {}
    for m in range(2, M + 1):
        if om[m] < r + 1:
            continue
        x, qs = m, []
        for p in small:
            if p * p > x:
                break
            if x % p == 0:
                qs.append(p)
                while x % p == 0:
                    x //= p
        if x > 1:
            qs.append(x)
        S = sorted(m // q for q in qs if m // q <= X)
        if len(S) >= r + 1:
            out[m] = tuple(S)
    return out


def active(cons, r, N):
    """Constraints at level N: m -> (S(N), k) with S(N) = elements <= N, k = |S(N)| - r >= 1."""
    out = {}
    for m, S in cons.items():
        SN = tuple(a for a in S if a <= N)
        if len(SN) >= r + 1:
            out[m] = (SN, len(SN) - r)
    return out


def components(act):
    par = {}

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    for S, _ in act.values():
        for a in S:
            par.setdefault(a, a)
        for a in S[1:]:
            ra, rb = find(S[0]), find(a)
            if ra != rb:
                par[max(ra, rb)] = min(ra, rb)
    comp = {}
    for a in par:
        comp.setdefault(find(a), set()).add(a)
    cm = {}
    for m, (S, _) in act.items():
        cm.setdefault(find(S[0]), []).append(m)
    return comp, cm


def leaf_bound(act, ms, els, y, fix0, fix1):
    load = {}
    tot = F(0)
    for m in ms:
        v = y.get(m)
        if not v:
            continue
        if v < 0:
            raise AssertionError('negative multiplier')
        S, k = act[m]
        tot += k * v
        for a in S:
            load[a] = load.get(a, 0) + v
    for a in els:
        red = F(1, a) - load.get(a, 0)
        if a in fix1:
            tot += red
        elif a in fix0:
            continue
        elif red < 0:
            tot += red
    return tot


def tree_bound(t, act, ms, els, base):
    """Least leaf bound over a branching tree (None if every leaf is infeasible). Leaves give y as
    changes 'dy' to the running base multipliers; the tree must split on 0/1 values only."""
    if 'infeasible' in t:
        m = t['infeasible']
        return ('inf', m)
    if 'var' in t:
        b1 = tree_bound(t['1'], act, ms, els, base)
        b0 = tree_bound(t['0'], act, ms, els, base)
        vals = [b for b in (b0, b1) if not isinstance(b, tuple)]
        return min(vals) if vals else ('inf', None)
    y = dict(base)
    for m, v in t['dy'].items():
        y[int(m)] = F(v)
    return leaf_bound(act, ms, els, y, set(t['fix0']), set(t['fix1']))


def check_tree_shape(t, path0, path1, act, ms):
    """Leaves must list exactly the fixings on their path; infeasible leaves must be truly infeasible."""
    if 'var' in t:
        a = t['var']
        if a in path0 or a in path1:
            raise AssertionError('variable fixed twice on a path')
        check_tree_shape(t['1'], path0, path1 | {a}, act, ms)
        check_tree_shape(t['0'], path0 | {a}, path1, act, ms)
        return
    if 'infeasible' in t:
        m = t['infeasible']
        if m not in ms:
            raise AssertionError('infeasible leaf names a constraint outside the component')
        S, k = act[m]
        if sum(1 for a in S if a not in path0) >= k:
            raise AssertionError('leaf marked infeasible is not')
        return
    if set(t['fix0']) != path0 or set(t['fix1']) != path1:
        raise AssertionError('leaf fixings differ from its path')


def first_leaf(t):
    while 'var' in t:
        t = t['1'] if 'infeasible' not in t['1'] else t['0']
    return t


def verify(data, cons=None, quiet=False):
    r, X = data['r'], data['X']
    ch = data['changes']
    if cons is None:
        cons = gen_constraints(r, X)
    # (d) nothing below N_1
    N1 = ch[0]['N']
    if active(cons, r, N1 - 1):
        raise AssertionError('a constraint exists below the first change point')
    R = set()
    base = {}
    certs = {}            # (key, size) -> (tree, base snapshot for its component)
    cache = {}
    for i, c in enumerate(ch):
        N = c['N']
        L = ch[i + 1]['N'] - 1 if i + 1 < len(ch) else X
        if i and N <= ch[i - 1]['N']:
            raise AssertionError('change points not increasing')
        R -= set(c['R_del'])
        R |= set(c['R_add'])
        # (a)
        if any(a < 1 or a > N for a in R):
            raise AssertionError('removal set leaves [1, N]')
        W = sum((F(1, a) for a in R), F(0))
        if W != F(c['W']):
            raise AssertionError(f'W mismatch at N={N}')
        # (b) feasibility at level L
        for m, (S, k) in active(cons, r, L).items():
            if sum(1 for a in S if a in R) < k:
                raise AssertionError(f'R_{i} infeasible at level {L} for m={m}')
        # (c) lower bound at level N
        act = active(cons, r, N)
        comp, cm = components(act)
        for cert in c['certs']:
            key, size = cert['key'], cert['size']
            if key not in comp or len(comp[key]) != size:
                raise AssertionError(f'certificate for an unknown component at N={N}')
            ms = cm[key]
            check_tree_shape(cert['tree'], set(), set(), act, set(ms))
            snap = {m: base[m] for m in ms if m in base}
            certs[(key, size)] = (cert['tree'], snap, i)
            # the base for this component becomes the first leaf's multipliers
            fl = first_leaf(cert['tree'])
            for m in ms:
                base.pop(m, None)
            y = dict(snap)
            for m, v in fl['dy'].items():
                y[int(m)] = F(v)
            for m, v in y.items():
                if v:
                    base[m] = v
            certs[(key, size)] = (cert['tree'], snap, i)
        total = F(0)
        for key, els in comp.items():
            if (key, len(els)) not in certs:
                raise AssertionError(f'no certificate for component {key} at N={N}')
            tree, snap, j = certs[(key, len(els))]
            ms = cm[key]
            state = hashlib.sha256(repr(sorted((m, act[m][1]) for m in ms)).encode()).hexdigest()
            ck = (key, len(els), j, state)
            if ck not in cache:
                if j != i:
                    check_tree_shape(tree, set(), set(), act, set(ms))
                b = tree_bound(tree, act, ms, els, snap)
                if isinstance(b, tuple):
                    raise AssertionError('every leaf infeasible in a component that has a feasible set')
                cache[ck] = b
            total += cache[ck]
        if total < W:
            raise AssertionError(f'lower bound {float(total)} < W {float(W)} at N={N}')
        if not quiet and (i % 200 == 0 or i == len(ch) - 1):
            print(f'  r={r} change point {i + 1}/{len(ch)}: N={N}..{L}, |R|={len(R)}, W={float(W):.12f} ok', flush=True)
    return len(ch)


def load(path):
    op = gzip.open if path.endswith('.gz') else open
    with op(path, 'rt') as f:
        return json.load(f)


# ---------------------------------------------------------------- self-test
def brute_constraints(r, X):
    """From the definition: count representations m = p*a over all primes p <= X and a <= X.
    (If m has two representations p*a = q*b with p != q then q | a, so q <= X; one representation never matters.)"""
    reps = {}
    for p in primes_upto(X):
        for a in range(1, X + 1):
            reps.setdefault(p * a, []).append(a)
    return {m: tuple(sorted(v)) for m, v in reps.items() if len(v) >= r + 1}


def brute_W(r, N):
    act = active(brute_constraints(r, N), r, N)
    els = sorted({a for S, _ in act.values() for a in S})
    best = None
    for mask in range(1 << len(els)):
        Rm = {els[j] for j in range(len(els)) if mask >> j & 1}
        if all(sum(1 for a in S if a in Rm) >= k for S, k in act.values()):
            c = sum((F(1, a) for a in Rm), F(0))
            if best is None or c < best:
                best = c
    return best or F(0)


def self_test(table_path):
    print('self-test 1: generator equals a brute-force count of representations')
    for r, X in [(2, 120), (3, 400), (4, 2400)]:
        g = gen_constraints(r, X)
        b = brute_constraints(r, X)
        assert g == b, (r, X)
        print(f'  r={r}, X={X}: {len(g)} constraints, identical')
    print('self-test 2: exhaustive W_2(N) for N <= 26 (all subsets of the constrained elements)')
    vals = [brute_W(2, N) for N in range(1, 27)]
    print('  W_2(15..26) =', [str(v) for v in vals[14:]])
    assert vals[13] == 0 and vals[14] == F(1, 15)
    import os
    p2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'table_r2.json.gz')
    if os.path.exists(p2):
        d2 = load(p2)
        verify(d2, quiet=True)
        for N in range(1, 27):
            w = max((F(c['W']) for c in d2['changes'] if c['N'] <= N), default=F(0))
            assert w == vals[N - 1], N
        print('  data/table_r2.json.gz verifies and agrees with the exhaustive values for N <= 26')
    print('self-test 3: negative controls on', table_path)
    data = load(table_path)
    cons = gen_constraints(data['r'], data['X'])
    verify(data, cons, quiet=True)
    print('  untouched table passes')

    def expect_fail(name, mutate):
        d = json.loads(json.dumps(data))
        mutate(d)
        try:
            verify(d, cons, quiet=True)
        except AssertionError as e:
            print(f'  {name}: rejected ({e})')
            return
        raise SystemExit(f'NEGATIVE CONTROL NOT CAUGHT: {name}')
    k = len(data['changes']) // 2

    def bump_W(d):
        d['changes'][k]['W'] = str(F(d['changes'][k]['W']) + F(1, 10 ** 12))
    expect_fail('W raised by 1e-12', bump_W)

    def drop_R(d):
        c = d['changes'][k]
        if c['R_add']:
            c['R_add'] = c['R_add'][1:]
        else:
            c['R_del'] = c['R_del'] + [d['changes'][0]['R_add'][0]]
        # keep W consistent with the set so that only feasibility can fail
        R = set()
        for c2 in d['changes'][:k + 1]:
            R -= set(c2['R_del'])
            R |= set(c2['R_add'])
        c['W'] = str(sum((F(1, a) for a in R), F(0)))
    expect_fail('one removed element put back', drop_R)

    def zero_y(d):
        for c in d['changes'][k:]:
            if c['certs']:
                for cert in c['certs']:
                    def z(t):
                        if 'var' in t:
                            z(t['0']); z(t['1'])
                        elif 'dy' in t:
                            t['dy'] = {m: '0' for m in t['dy']}
                    z(cert['tree'])
                break
    expect_fail('multipliers of one certificate set to zero', zero_y)

    def prune_branch(d):
        for c in d['changes']:
            for cert in c['certs']:
                if 'var' in cert['tree']:
                    cert['tree'] = cert['tree']['1']
                    return
    expect_fail('one branch of a branching tree dropped', prune_branch)

    def shift_N(d):
        d['changes'][0]['N'] += 1
    expect_fail('first change point moved up by one', shift_N)
    print('self-test passed')


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    if args[0] == '--self-test':
        import os
        self_test(args[1] if len(args) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'table_r5.json.gz'))
        sys.exit(0)
    for p in args:
        d = load(p)
        print(f'{p}: r={d["r"]}, N <= {d["X"]}, generating constraints ...', flush=True)
        n = verify(d)
        print(f'{p}: all {n} change points verified')
