#!/usr/bin/env python3
"""Exact a(n) for OEIS A398582 (Erdos #327, second condition): the largest S in {1..n}
with no two distinct x, y in S such that x + y divides 2xy.

Method: exact alpha-preserving reductions (degree <= 1, unconfined vertices, degree-2 folding),
then each component of the kernel is solved as a 0/1 integer program with all maximal-clique
constraints by HiGHS (mip gap 0). A maximum independent set is rebuilt by undoing the reductions
and checked against the definition.
Usage: solve327.py seq N1 N2 a(N1-1)   (sequential, decides each step)
       solve327.py full N ...           (independent exact solves)
"""
import sys, json, time, os
import numpy as np, highspy, networkx as nx

def forbidden(x, y):
    return (2 * x * y) % (x + y) == 0

def graph(N):
    adj = {v: set() for v in range(1, N + 1)}
    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            if forbidden(x, y):
                adj[x].add(y); adj[y].add(x)
    return adj

def unconfined(adj, v):
    S = {v}; NS = set(adj[v])
    while True:
        bestu = None; bestext = None
        for u in NS:
            if len(adj[u] & S) == 1:
                ext = adj[u] - NS - S
                if bestext is None or len(ext) < len(bestext):
                    bestu, bestext = u, ext
                    if not ext:
                        return True
        if bestu is None:
            return False
        if len(bestext) == 1:
            w = next(iter(bestext)); S.add(w); NS |= adj[w]; NS -= S
        else:
            return False

def reduce_graph(adj0):
    """Returns (kernel, log). alpha(G) = alpha(kernel) + number of 'take' and 'fold' entries."""
    adj = {v: set(s) for v, s in adj0.items()}
    log = []; nxt = [-1]
    def delete(u):
        for w in adj[u]:
            adj[w].discard(u)
        del adj[u]
    changed = True
    while changed:
        changed = False
        for v in list(adj):
            if v in adj and len(adj[v]) <= 1:
                for u in list(adj[v]):
                    delete(u)
                delete(v); log.append(('take', v)); changed = True
        for v in list(adj):
            if v in adj and unconfined(adj, v):
                delete(v); changed = True
        if changed:
            continue
        for v in list(adj):
            if v not in adj or len(adj[v]) != 2:
                continue
            u, w = sorted(adj[v])
            if w in adj[u]:
                continue
            newn = (adj[u] | adj[w]) - {v, u, w}
            delete(v); delete(u); delete(w)
            z = nxt[0]; nxt[0] -= 1
            adj[z] = set(newn)
            for x in newn:
                adj[x].add(z)
            log.append(('fold', v, u, w, z)); changed = True
    return adj, log

def unfold(I, log):
    I = set(I)
    for op in reversed(log):
        if op[0] == 'take':
            I.add(op[1])
        else:
            _, v, u, w, z = op
            if z in I:
                I.discard(z); I.add(u); I.add(w)
            else:
                I.add(v)
    return I

def components(adj):
    seen = set(); out = []
    for s in adj:
        if s in seen:
            continue
        st = [s]; seen.add(s); c = []
        while st:
            v = st.pop(); c.append(v)
            for u in adj[v]:
                if u not in seen:
                    seen.add(u); st.append(u)
        out.append(sorted(c))
    return out

def mis_component(adj, c, timelimit, target=None):
    if len(c) == 1:
        return [c[0]], 1.0, 'Trivial'
    G = nx.Graph(); G.add_nodes_from(c)
    for v in c:
        for u in adj[v]:
            G.add_edge(v, u)
    idx = {v: i for i, v in enumerate(c)}
    h = highspy.Highs()
    h.setOptionValue('output_flag', False); h.setOptionValue('threads', 1)
    h.setOptionValue('time_limit', float(timelimit))
    h.setOptionValue('mip_rel_gap', 0.0); h.setOptionValue('mip_abs_gap', 0.0)
    if target is not None:
        h.setOptionValue('objective_target', -float(target) + 0.5)
    inf = highspy.kHighsInf
    for v in c:
        h.addVar(0, 1); h.changeColCost(idx[v], -1.0)
        h.changeColIntegrality(idx[v], highspy.HighsVarType.kInteger)
    for q in nx.find_cliques(G):
        if len(q) >= 2:
            ii = np.array([idx[v] for v in q], dtype=np.int32)
            h.addRow(-inf, 1.0, len(ii), ii, np.ones(len(ii)))
    h.run()
    status = h.modelStatusToString(h.getModelStatus())
    sol = h.getSolution().col_value
    I = [v for v in c if sol[idx[v]] > 0.5]
    dual = -h.getInfo().mip_dual_bound
    return I, dual, status

def solve(N, timelimit=3000, prev=None):
    """prev = a(N-1) if known: then only decide a(N) = prev + 1 (stop at the first such set) or a(N) = prev."""
    t0 = time.time()
    adj = graph(N)
    k, log = reduce_graph(adj)
    offset = len(log)
    comps = sorted(components(k), key=len)
    I = []; ub = offset; statuses = []
    for c in comps[:-1]:
        Ic, dual, st = mis_component(k, c, timelimit)
        I += Ic; statuses.append(st); ub += len(Ic)
    need = None if prev is None else prev + 1 - offset - len(I)
    if comps:
        Ic, dual, st = mis_component(k, comps[-1], timelimit, target=need)
    else:                     # the reductions solved the whole graph
        Ic, dual, st = [], 0.0, 'Trivial'
    I += Ic; statuses.append(st)
    W = sorted(unfold(I, log))
    assert all(1 <= x <= N for x in W)
    for i, x in enumerate(W):
        for y in W[i + 1:]:
            assert not forbidden(x, y), (x, y)
    if st in ('Trivial', 'Optimal'):
        upper = ub + len(Ic)
    elif need is not None and len(Ic) >= need:
        upper = prev + 1          # a(N) <= a(N-1) + 1
    else:
        upper = ub + int(np.floor(dual + 1e-6))
    exact = (upper == len(W))
    return dict(n=N, a=len(W) if exact else None, lower=len(W), upper=upper, exact=exact,
                giant_status=st, prev=prev,
                kernel_vertices=len(k), kernel_edges=sum(len(s) for s in k.values()) // 2,
                reductions=offset, components=len(comps), seconds=round(time.time() - t0, 1),
                witness=W)

if __name__ == '__main__':
    mode = sys.argv[1]
    os.makedirs('results', exist_ok=True)
    if mode == 'full':            # independent exact solves: solve327.py full N...
        Ns = [int(x) for x in sys.argv[2:]]; prev = None
    else:                         # sequential: solve327.py seq N1 N2 a(N1-1)
        N1, N2, prev = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); Ns = range(N1, N2 + 1)
    for N in Ns:
        fn = f'results/{"full" if mode == "full" else "seq"}_n{N}.json'
        if os.path.exists(fn):
            r = json.load(open(fn))
        else:
            r = solve(N, prev=prev)
            json.dump(r, open(fn, 'w'))
        print(N, 'a=', r['a'], 'lower', r['lower'], 'upper', r['upper'], r['giant_status'], 'kernel', r['kernel_vertices'], 't', r['seconds'], flush=True)
        if mode != 'full':
            assert r['exact'], 'not exact'
            prev = r['a']
