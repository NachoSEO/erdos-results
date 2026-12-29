"""Re-decompose part of a PBD by SAT exact cover with per-size caps."""
import itertools, random, sys, time, json
from collections import Counter
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
from plane import pg, truncate, check, mult

def cliques_of(edges, n, kmax):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    out = []
    def ext(cl, cand):
        if len(cl) >= 2: out.append(tuple(cl))
        if len(cl) == kmax: return
        for v in sorted(cand):
            if v > cl[-1]:
                ext(cl + [v], cand & adj[v])
    for v in range(n):
        ext([v], adj[v])
    return out

def redecompose(n, blocks, dissolve_idx, cap, kmax, timeout=60, seed=0):
    kept = [b for i, b in enumerate(blocks) if i not in dissolve_idx]
    keptc = Counter(len(b) for b in kept)
    if any(v > cap for v in keptc.values()):
        return None
    edges = set()
    for i in dissolve_idx:
        edges.update(itertools.combinations(sorted(blocks[i]), 2))
    cls = [c for c in cliques_of(edges, n, kmax) if len(c) <= n - 1]
    pool = IDPool(start_from=len(cls) + 1)
    clauses = []
    byedge = {e: [] for e in edges}
    for j, c in enumerate(cls):
        for e in itertools.combinations(c, 2):
            byedge[e].append(j + 1)
    for e, lits in byedge.items():
        enc = CardEnc.equals(lits, bound=1, vpool=pool, encoding=EncType.pairwise if len(lits) < 7 else EncType.seqcounter)
        clauses += enc.clauses
    bysize = {}
    for j, c in enumerate(cls):
        bysize.setdefault(len(c), []).append(j + 1)
    for k, lits in bysize.items():
        lim = cap - keptc.get(k, 0)
        if lim < len(lits):
            clauses += CardEnc.atmost(lits, bound=lim, vpool=pool, encoding=EncType.seqcounter).clauses
    with Solver(name='cadical153', bootstrap_with=clauses) as s:
        ok = s.solve()
        if not ok:
            return False
        model = set(l for l in s.get_model() if l > 0)
    new = [cls[j] for j in range(len(cls)) if (j + 1) in model]
    return kept + new

if __name__ == '__main__':
    pass
