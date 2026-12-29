#!/usr/bin/env python3
"""Independent exact checker for the f_3(N) table (Erdos #856, k = 3).

Uses only the Python standard library.  It does not import or trust the generator:
  * it enumerates the equal-lcm triples of {1..X} by brute force from the definition;
  * it re-derives every optimal set A*(N) from the certificate chain and checks it is
    admissible (contains no equal-lcm triple);
  * it checks every upper bound in exact integer arithmetic (branch-and-bound trees whose
    leaves carry weak-duality lower bounds, see README "How the upper bound is certified").

Usage:  python3 verify856.py data/cert_1_400.jsonl.gz [--values data/values_1_400.tsv]
        python3 verify856.py --self-test data/cert_1_400.jsonl.gz
"""
import sys, gzip, json, hashlib, copy, argparse
from math import lcm
from fractions import Fraction
from itertools import combinations

SCALE = 1 << 50


def brute_triples(X):
    """All a<b<c<=X with lcm(a,b) = lcm(a,c) = lcm(b,c), straight from the definition."""
    out = []
    for a in range(1, X + 1):
        for b in range(a + 1, X + 1):
            L = lcm(a, b)
            for c in range(b + 1, X + 1):
                if L % c == 0 and lcm(a, c) == L and lcm(b, c) == L:
                    out.append((a, b, c))
    return out


def is_triple(a, b, c):
    a, b, c = sorted((a, b, c))
    return a < b < c and lcm(a, b) == lcm(a, c) == lcm(b, c)


class Fail(Exception):
    pass


def check_tree(N, tree, cons, rhs, V, D, wR_scaled, triple_idx):
    """Walk the preorder tree; every leaf must prove  w(R) >= w(R*)  for all feasible R."""
    pos = 0
    Vset = set(V)

    def walk(fix):
        nonlocal pos
        if pos >= len(tree):
            raise Fail(f'N={N}: tree truncated')
        node = tree[pos]
        pos += 1
        tag = node[0]
        if tag == 'B':
            var = node[1]
            if var not in Vset or var in fix:
                raise Fail(f'N={N}: bad branch variable {var}')
            fix[var] = 0
            walk(fix)
            fix[var] = 1
            walk(fix)
            del fix[var]
        elif tag == 'I':
            if not any(all(fix.get(i) == 0 for i in cons[k]) for k in triple_idx):
                raise Fail(f'N={N}: leaf I is not infeasible')
        elif tag == 'C':
            ones = [i for i, v in fix.items() if v == 1]
            for k in triple_idx:
                if not any(fix.get(i) == 1 for i in cons[k]):
                    raise Fail(f'N={N}: leaf C leaves a triple uncovered')
            if sum(D // i for i in ones) * SCALE < wR_scaled:
                raise Fail(f'N={N}: leaf C bound too small')
        elif tag == 'D':
            Z = node[1]
            total = 0
            S = {}
            for k, Zk in Z:
                if not (isinstance(k, int) and 0 <= k < len(cons)) or not (isinstance(Zk, int) and Zk > 0):
                    raise Fail(f'N={N}: bad multiplier')
                total += D * Zk * rhs[k]
                for i in cons[k]:
                    S[i] = S.get(i, 0) + Zk
            for i in V:
                r = (D // i) * SCALE - D * S.get(i, 0)
                if i in fix:
                    total += r * fix[i]
                elif r < 0:
                    total += r
            if total < wR_scaled:
                raise Fail(f'N={N}: dual leaf bound below claimed optimum')
        else:
            raise Fail(f'N={N}: unknown node {tag}')

    walk({})
    if pos != len(tree):
        raise Fail(f'N={N}: trailing tree data')


def check_tree_record(r, TN, tset):
    """Check one self-contained 'tree' record against the triple list TN (all triples with
    largest element <= N).  Returns the certified optimal set A*(N)."""
    N = r['N']
    R = r['removed']
    if len(set(R)) != len(R) or any(not (1 <= i <= N) for i in R):
        raise Fail(f'N={N}: bad removed set')
    Rs = set(R)
    for t in TN:
        if not (Rs & set(t)):
            raise Fail(f'N={N}: claimed set contains triple {t}')
    cuts = r['cuts']
    for S in cuts:
        if len(S) < 3 or len(set(S)) != len(S) or any(not (1 <= i <= N) for i in S):
            raise Fail(f'N={N}: malformed cut')
        for a, b, c in combinations(sorted(S), 3):
            if (a, b, c) not in tset:
                raise Fail(f'N={N}: invalid cut {S}')
    cons = [list(t) for t in TN] + [list(S) for S in cuts]
    rhs = [1] * len(TN) + [len(S) - 2 for S in cuts]
    V = sorted({i for t in TN for i in t})
    D = 1
    for i in V:
        D = lcm(D, i)
    if not Rs <= set(V):
        raise Fail(f'N={N}: removed element outside triples')
    wR = sum(D // i for i in R) * SCALE
    check_tree(N, r['tree'], cons, rhs, V, D, wR, list(range(len(TN))))
    return set(range(1, N + 1)) - Rs


def verify_standalone(lines):
    recs = [json.loads(l) for l in lines]
    X = max(r['N'] for r in recs)
    T = brute_triples(X)
    tset = set(T)
    T.sort(key=lambda t: (t[2], t[0], t[1]))
    out = []
    for r in recs:
        if r['type'] != 'tree':
            raise Fail('standalone records must be trees')
        TN = [t for t in T if t[2] <= r['N']]
        kept = check_tree_record(r, TN, tset)
        out.append((r['N'], sum((Fraction(1, i) for i in kept), Fraction(0)), len(kept), len(TN)))
    return out


def verify(lines, X=None, quiet=False):
    recs = [json.loads(l) for l in lines]
    if X is None:
        X = max(r['N'] for r in recs)
    if [r['N'] for r in recs] != list(range(1, X + 1)):
        raise Fail('certificate must list N = 1..X in order')
    T = brute_triples(X)
    tset = set(T)
    T.sort(key=lambda t: (t[2], t[0], t[1]))
    kept = set()
    f = Fraction(0)
    values = []
    TN = []
    ti = 0
    for r in recs:
        N = r['N']
        while ti < len(T) and T[ti][2] <= N:
            TN.append(T[ti]); ti += 1
        newT = [t for t in TN if t[2] == N]
        if r['type'] == 'extend':
            for a, b, c in newT:
                if a in kept and b in kept:
                    raise Fail(f'N={N}: extension creates triple {(a, b, c)}')
            kept.add(N)
            f += Fraction(1, N)
        elif r['type'] == 'tree':
            kept = check_tree_record(r, TN, tset)
            f = sum((Fraction(1, i) for i in kept), Fraction(0))
        else:
            raise Fail(f'N={N}: unknown record type')
        # consistency: kept set value equals f
        values.append((N, f, len(kept), sorted(set(range(1, N + 1)) - kept)))
        if not quiet and N % 50 == 0:
            print(f'  N={N} ok  f_3(N) = {float(f):.12f}', flush=True)
    # final exact recomputation of the last set's value from scratch
    if sum((Fraction(1, i) for i in kept), Fraction(0)) != f:
        raise Fail('value bookkeeping mismatch')
    return values, len(T)


def dec(fr, digits=30):
    q = fr.numerator * 10 ** digits // fr.denominator
    s = str(q)
    return s[:-digits] + '.' + s[-digits:]


def read_lines(path):
    with gzip.open(path, 'rt') as fh:
        return [l for l in fh if l.strip()]


def expect_fail(name, lines, X=None):
    try:
        verify(lines, X, quiet=True)
    except Fail as e:
        print(f'  control {name}: rejected as expected ({e})')
        return True
    print(f'  control {name}: NOT rejected  <-- PROBLEM')
    return False


def self_test(path):
    ok = True
    # 1. brute force on tiny N: exhaustive search over all subsets of the triple elements
    X = 26
    lines = read_lines(path)[:X]
    vals, _ = verify(lines, X, quiet=True)
    T = brute_triples(X)
    for N in range(1, X + 1):
        TN = [t for t in T if t[2] <= N]
        V = sorted({i for t in TN for i in t})
        best = Fraction(0)
        for mask in range(1 << len(V)):
            Aset = {V[j] for j in range(len(V)) if mask >> j & 1}
            if any(a in Aset and b in Aset and c in Aset for a, b, c in TN):
                continue
            w = sum((Fraction(1, i) for i in Aset), Fraction(0))
            if w > best:
                best = w
        fN = best + sum((Fraction(1, i) for i in range(1, N + 1) if i not in V), Fraction(0))
        if fN != vals[N - 1][1]:
            print(f'  brute force mismatch at N={N}'); ok = False
    print(f'  brute force over all subsets agrees for N <= {X}')
    # 2. Guillerblues (submission jas74d): for N <= 34 the optimum is {n <= N : omega(n) != 2};
    #    at N = 35 it is (B_34 minus {7}) plus {14, 21, 35}.
    lines = read_lines(path)[:40]
    vals, _ = verify(lines, 40, quiet=True)
    def omega(n):
        return len({p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))})
    for N in range(1, 35):
        B = sum((Fraction(1, n) for n in range(1, N + 1) if omega(n) != 2), Fraction(0))
        if B != vals[N - 1][1]:
            print(f'  B_N mismatch at N={N}'); ok = False
    B35 = {n for n in range(1, 35) if omega(n) != 2} - {7} | {14, 21, 35}
    if sum((Fraction(1, n) for n in B35), Fraction(0)) != vals[34][1]:
        print('  N=35 mismatch'); ok = False
    print('  matches the known optimal sets for N <= 35 (jas74d)')
    # 3. negative controls on the real certificate (first 120 lines)
    base = read_lines(path)[:120]
    recs = [json.loads(l) for l in base]
    tree_idx = [k for k, r in enumerate(recs) if r['type'] == 'tree']
    ext_idx = [k for k, r in enumerate(recs) if r['type'] == 'extend' and k > 5]
    k = tree_idx[-1]

    def mutate(fn):
        rr = copy.deepcopy(recs)
        fn(rr)
        return [json.dumps(x) for x in rr]

    def drop_removed(rr):
        rr[k]['removed'] = rr[k]['removed'][1:]
    ok &= expect_fail('removed set too small (claimed set not admissible)', mutate(drop_removed))

    def bad_cut(rr):
        rr[k]['cuts'].append([2, 3, 5, 7])
    ok &= expect_fail('invalid clique cut', mutate(bad_cut))

    def inflate_dual(rr):
        for node in rr[k]['tree']:
            if node[0] == 'D':
                node[1] = [[kk, z * 3] for kk, z in node[1]]
    ok &= expect_fail('dual multipliers scaled up x3', mutate(inflate_dual))

    def prune_subtree(rr):
        t = rr[k]['tree']
        for j, node in enumerate(t):
            if node[0] == 'B':
                rr[k]['tree'] = [['C']]
                break
    ok &= expect_fail('tree replaced by a single cover leaf', mutate(prune_subtree))

    def truncate(rr):
        rr[k]['tree'] = rr[k]['tree'][:-1]
    ok &= expect_fail('truncated tree', mutate(truncate))

    def fake_extend(rr):
        rr[k] = {'N': rr[k]['N'], 'type': 'extend'}
    ok &= expect_fail('extend record where N conflicts', mutate(fake_extend))

    def better_claim(rr):
        # claim a strictly better optimum: remove the largest-weight removed element
        R = rr[k]['removed']
        rr[k]['removed'] = sorted(R)[1:]
    ok &= expect_fail('claimed optimum with one element fewer removed', mutate(better_claim))

    def wrong_fix(rr):
        for node in rr[k]['tree']:
            if node[0] == 'B':
                node[1] = rr[k]['N'] + 1000
                break
    ok &= expect_fail('branch on a non-variable', mutate(wrong_fix))
    def halve_dual(rr):
        for node in rr[k]['tree']:
            if node[0] == 'D':
                node[1] = [[kk, z // 2] for kk, z in node[1] if z // 2 > 0]
    ok &= expect_fail('dual multipliers halved', mutate(halve_dual))

    def suboptimal(rr):
        # claim a heavier (still admissible) removed set as the optimum: the bounds must fail
        N = rr[k]['N']
        R = set(rr[k]['removed'])
        V = sorted({i for t in brute_triples(N) for i in t})
        extra = min(i for i in V if i not in R)
        rr[k]['removed'] = sorted(R | {extra})
    ok &= expect_fail('suboptimal admissible set claimed as optimal', mutate(suboptimal))
    print('SELF-TEST', 'PASS' if ok else 'FAIL')
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cert')
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('--values', default=None, help='compare with / write the values table')
    ap.add_argument('--write', action='store_true', help='write the values table instead of comparing')
    ap.add_argument('--standalone', action='store_true', help='file of self-contained tree records')
    ap.add_argument('--sets', default=None, help='write the certified optimal sets (as complements)')
    a = ap.parse_args()
    if a.standalone:
        rows = []
        for N, f, n, nT in verify_standalone(read_lines(a.cert)):
            print(f'N={N}  triples={nT}  |A*|={n}  f_3(N) = {dec(f)}')
            rows.append(f'{N}\t{dec(f)}\t{n}\t{f.numerator}\t{f.denominator}')
        body = '\n'.join(rows) + '\n'
        if a.values:
            if a.write:
                open(a.values, 'w').write('# N\tf_3(N) (30 decimals, truncated)\t|A*|\tnumerator\tdenominator\n' + body)
                print('wrote', a.values)
            else:
                if open(a.values).read().split('\n', 1)[1] != body:
                    print('VALUES TABLE MISMATCH'); sys.exit(1)
                print('values table matches')
        print('ALL CHECKS PASSED')
        return
    if a.self_test:
        sys.exit(0 if self_test(a.cert) else 1)
    lines = read_lines(a.cert)
    vals, nT = verify(lines)
    X = len(vals)
    print(f'equal-lcm triples in [1,{X}]: {nT}')
    rows = [f'{N}\t{dec(f)}\t{n}\t{f.numerator}\t{f.denominator}' for N, f, n, _ in vals]
    body = '\n'.join(rows) + '\n'
    h = hashlib.sha256(body.encode()).hexdigest()
    if a.values:
        if a.write:
            open(a.values, 'w').write('# N\tf_3(N) (30 decimals, truncated)\t|A*|\tnumerator\tdenominator\n' + body)
            print('wrote', a.values)
        else:
            txt = open(a.values).read().split('\n', 1)[1]
            if txt != body:
                print('VALUES TABLE MISMATCH'); sys.exit(1)
            print('values table matches')
    if a.sets:
        with open(a.sets, 'w') as fh:
            fh.write('# N: elements of {1..N} NOT in the certified optimal set A*(N)\n')
            for N, f, n, R in vals:
                fh.write(f'{N}: ' + ' '.join(map(str, R)) + '\n')
        print('wrote', a.sets)
    print(f'f_3({X}) = {dec(vals[-1][1])}')
    print('sha256(values body) =', h)
    print('ALL CHECKS PASSED')


if __name__ == '__main__':
    main()
