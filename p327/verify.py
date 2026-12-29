#!/usr/bin/env python3
"""Independent checker for the A398582 extension (Erdos #327, second condition).

Default:      check every witness against the definition and check the chain of values.
--resolve N:  re-prove a(N) <= claimed value with a separate exact model (no kernel code from
              solve327.py: only degree-0/1 and domination reductions, then a HiGHS clique ILP
              with the constraint sum >= claimed+1, which must be infeasible). Needs highspy.
--self-test:  negative controls; each corrupted input must be rejected.
"""
import sys, json, hashlib
from math import gcd

def forbidden(x, y):                    # the definition: x + y divides 2xy
    return (2 * x * y) % (x + y) == 0

def forbidden_param(x, y):              # same relation, other route: x = g*a, y = g*b, gcd(a,b)=1, (a+b) | 2g
    g = gcd(x, y); a, b = x // g, y // g
    return (2 * g) % (a + b) == 0

def load():
    vals = {}
    for line in open('data/values.tsv'):
        if line.startswith('#') or not line.strip():
            continue
        n, a, kind = line.split()
        vals[int(n)] = (int(a), kind)
    wit = {}
    for line in open('data/witnesses.txt'):
        if line.strip():
            n, rest = line.split(':')
            wit[int(n)] = [int(t) for t in rest.split()]
    return vals, wit

def check_witness(n, a, W):
    if len(W) != a: return f'n={n}: witness has {len(W)} elements, claimed {a}'
    if len(set(W)) != len(W): return f'n={n}: repeated element'
    if any(not (1 <= x <= n) for x in W): return f'n={n}: element outside 1..{n}'
    S = sorted(W)
    for i, x in enumerate(S):
        for y in S[i + 1:]:
            if forbidden(x, y): return f'n={n}: forbidden pair {x},{y}'
    return None

def check_all(vals, wit, base):
    """base = (n0, a(n0)) taken from the earlier verified submission."""
    n0, a0 = base
    errs = []
    prev = a0
    for n in sorted(vals):
        a, kind = vals[n]
        e = check_witness(n, a, wit.get(n, []))
        if e: errs.append(e)
        if n - 1 in vals: prev = vals[n - 1][0]
        elif n - 1 != n0: errs.append(f'n={n}: gap in the chain')
        d = a - prev
        if d not in (0, 1): errs.append(f'n={n}: a(n) - a(n-1) = {d}')
        if d == 1 and kind != 'rise': errs.append(f'n={n}: kind should be rise')
        if d == 0 and kind != 'solver': errs.append(f'n={n}: kind should be solver (upper bound from exact solve)')
    return errs

def graph(N):
    adj = {v: set() for v in range(1, N + 1)}
    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            if forbidden_param(x, y):
                adj[x].add(y); adj[y].add(x)
    return adj

def simple_reduce(adj):
    """Degree <= 1: take the vertex. Domination: if u ~ v and N[u] is inside N[v], drop v."""
    adj = {v: set(s) for v, s in adj.items()}; taken = 0
    def drop(u):
        for w in adj[u]: adj[w].discard(u)
        del adj[u]
    changed = True
    while changed:
        changed = False
        for v in list(adj):
            if v in adj and len(adj[v]) <= 1:
                for u in list(adj[v]): drop(u)
                drop(v); taken += 1; changed = True
        for v in list(adj):
            if v not in adj: continue
            Nv = adj[v] | {v}
            if any((adj[u] | {u}) <= Nv for u in adj[v]):
                drop(v); changed = True
    return adj, taken

def resolve(N, claimed, timelimit=3600):
    """Return True iff no independent set of size claimed+1 exists in G_N."""
    import numpy as np, highspy, networkx as nx
    k, taken = simple_reduce(graph(N))
    G = nx.Graph(); G.add_nodes_from(k)
    for v in k:
        for u in k[v]: G.add_edge(v, u)
    idx = {v: i for i, v in enumerate(sorted(k))}
    h = highspy.Highs(); h.setOptionValue('output_flag', False); h.setOptionValue('threads', 1)
    h.setOptionValue('time_limit', float(timelimit))
    inf = highspy.kHighsInf
    for v in idx:
        h.addVar(0, 1); h.changeColIntegrality(idx[v], highspy.HighsVarType.kInteger)
    for q in nx.find_cliques(G):
        if len(q) >= 2:
            ii = np.array([idx[v] for v in q], dtype=np.int32); h.addRow(-inf, 1.0, len(ii), ii, np.ones(len(ii)))
    need = claimed + 1 - taken
    ii = np.arange(len(idx), dtype=np.int32); h.addRow(float(need), inf, len(ii), ii, np.ones(len(ii)))
    h.run()
    st = h.modelStatusToString(h.getModelStatus())
    print(f'  resolve n={N}: kernel {len(idx)} vertices, need {need} -> {st}', flush=True)
    return st == 'Infeasible'

BASE = (1250, 862)   # a(1250) = 862: verified submission xytm1u (David Balsa), and recomputed here

def self_test():
    vals, wit = load()
    ok = True
    def expect_fail(name, v, w, needle):
        nonlocal ok
        errs = check_all(v, w, BASE)
        hit = [e for e in errs if needle in e]
        print(('PASS ' if hit else 'FAIL ') + name + (': ' + hit[0] if hit else ': not rejected as expected'))
        ok &= bool(hit)
    assert all(forbidden(x, y) == forbidden_param(x, y) for x in range(1, 401) for y in range(x + 1, 401))
    assert forbidden(3, 6) and forbidden(10, 15) and forbidden(2, 6) and not forbidden(1, 2)
    print('PASS relation: definition and gcd route agree on all pairs up to 400; 3~6, 10~15, 2~6 forbidden, 1,2 allowed')
    n = min(vals); W = list(wit[n])
    w2 = dict(wit); w2[n] = [x for x in W if x not in (3, 6)][:len(W) - 2] + [3, 6]
    expect_fail('pair 3,6 put into the set for n=%d' % n, vals, w2, 'forbidden pair')
    w2 = dict(wit); w2[n] = W[:-1] + [n + 1]
    expect_fail('element n+1 put into the set', vals, w2, 'outside')
    w2 = dict(wit); w2[n] = W[:-1] + [W[0]]
    expect_fail('repeated element', vals, w2, 'repeated')
    v2 = dict(vals); v2[n] = (vals[n][0] + 1, vals[n][1])
    expect_fail('claimed value raised by one', v2, wit, 'claimed')
    m = max(vals); v2 = dict(vals); v2[m] = (vals[m - 1][0] + 2, 'rise')
    expect_fail('jump of two in the chain', v2, wit, '= 2')
    s = [k for k in sorted(vals) if vals[k][1] == 'solver'][0]; v2 = dict(vals); v2[s] = (vals[s][0], 'rise')
    expect_fail('non-rise step labelled as rise', v2, wit, 'kind should be solver')
    v2 = dict(vals); del v2[sorted(vals)[3]]
    expect_fail('missing term in the chain', v2, wit, 'gap in the chain')
    errs = check_all(vals, wit, BASE)
    print(('PASS' if not errs else 'FAIL') + ' unmodified data accepted' + ('' if not errs else ': ' + errs[0]))
    ok &= not errs
    print('SELF-TEST', 'OK' if ok else 'FAILED')
    return ok

if __name__ == '__main__':
    if '--self-test' in sys.argv:
        sys.exit(0 if self_test() else 1)
    vals, wit = load()
    if '--resolve' in sys.argv:
        Ns = [int(x) for x in sys.argv[sys.argv.index('--resolve') + 1:]]
        for N in Ns:
            print(N, 'upper bound', vals[N][0], 'confirmed' if resolve(N, vals[N][0]) else 'NOT CONFIRMED')
        sys.exit(0)
    errs = check_all(vals, wit, BASE)
    for e in errs: print('ERROR', e)
    rises = sum(1 for n in vals if vals[n][1] == 'rise'); solv = len(vals) - rises
    print(f'{len(vals)} terms n={min(vals)}..{max(vals)}; {rises} rise steps (bound a(n-1)+1), '
          f'{solv} non-rise steps (upper bound from the exact solve, re-check with --resolve)')
    print('OK' if not errs else 'FAILED')
    sys.exit(1 if errs else 0)
