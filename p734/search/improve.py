import random, sys, time, json, itertools
from collections import Counter
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
from plane import pg, truncate, check
from redecomp import cliques_of

def attempt(n, blocks, dis, cap, kmax, budget):
    kept = [b for i, b in enumerate(blocks) if i not in dis]
    keptc = Counter(len(b) for b in kept)
    if any(v > cap for v in keptc.values()):
        return None
    edges = set()
    for i in dis:
        edges.update(itertools.combinations(sorted(blocks[i]), 2))
    cls = cliques_of(edges, n, kmax)
    if len(cls) > 150000: return None
    pool = IDPool(start_from=len(cls) + 1)
    clauses = []
    byedge = {e: [] for e in edges}
    for j, c in enumerate(cls):
        for e in itertools.combinations(c, 2):
            byedge[e].append(j + 1)
    for e, lits in byedge.items():
        clauses += CardEnc.equals(lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    bysize = {}
    for j, c in enumerate(cls):
        bysize.setdefault(len(c), []).append(j + 1)
    for k, lits in bysize.items():
        lim = cap - keptc.get(k, 0)
        if lim < len(lits):
            clauses += CardEnc.atmost(lits, bound=lim, vpool=pool, encoding=EncType.seqcounter).clauses
    with Solver(name='cadical153', bootstrap_with=clauses) as s:
        s.conf_budget(budget)
        r = s.solve_limited()
        if not r:
            return None
        model = set(l for l in s.get_model() if l > 0)
    return kept + [cls[j] for j in range(len(cls)) if (j + 1) in model]

def run(n, q, seconds, seed=0, kmax=7):
    random.seed(seed)
    P, lines = pg(q)
    def score(D):
        c = Counter()
        for L in lines:
            k = len(L) - len(L & D)
            if k >= 2: c[k] += 1
        return (max(c.values()), sum(v*v for v in c.values()))
    best = None
    for t in range(10):
        D = set(random.sample(range(P), P - n)); s = score(D)
        for it in range(400):
            x = random.choice(list(D)); y = random.choice([p for p in range(P) if p not in D])
            D2 = (D - {x}) | {y}; s2 = score(D2)
            if s2 <= s: D, s = D2, s2
        if best is None or s < best[0]: best = (s, D)
    nn, blocks = truncate(P, lines, best[1])
    cur = max(Counter(len(b) for b in blocks).values())
    t0 = time.time()
    hist = [(cur, round(time.time()-t0,1))]
    while time.time() - t0 < seconds:
        target = cur - 1
        c = Counter(len(b) for b in blocks)
        idx = list(range(len(blocks))); random.shuffle(idx)
        cnt = Counter(); dis = set()
        extra = random.choice([0, 1, 2, 3, 4, 5])
        pr = random.choice([0.0, 0.05, 0.1, 0.2, 0.3, 0.4])
        for i in idx:
            k = len(blocks[i]); cnt[k] += 1
            if cnt[k] > target - extra or random.random() < pr:
                dis.add(i)
        res = attempt(nn, blocks, dis, target, kmax, 60000)
        if res:
            assert check(nn, res)
            blocks = [tuple(sorted(b)) for b in res]; cur = max(Counter(len(b) for b in blocks).values())
            hist.append((cur, round(time.time()-t0,1)))
    return nn, blocks, cur, hist

if __name__ == '__main__':
    n = int(sys.argv[1]); q = int(sys.argv[2]); secs = float(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    nn, blocks, cur, hist = run(n, q, secs, seed)
    c = dict(sorted(Counter(len(b) for b in blocks).items()))
    print(n, 'cap', cur, c, hist, flush=True)
    json.dump({'n': nn, 'blocks': [list(b) for b in blocks]}, open(f'best_n{nn}_s{seed}.json', 'w'))
