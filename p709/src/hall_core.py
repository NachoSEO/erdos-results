#!/usr/bin/env python3
"""Hall cores and strict minimality of progression configurations (Erdos #709).

Bipartite graph: progressions (beta, delta) on one side, layer points (j, beta + j*delta)
on the other, each progression joined to its k points. A configuration is deficient
iff this graph has no matching saturating the progressions, and its deficiency is
def = N - (size of a maximum matching) = max over subsets Q of |Q| - |points(Q)|.

core(P): the set Z of progressions reachable from the unmatched progressions of a maximum
matching by alternating paths (progression -> any of its points -> the progression matched
to that point). Z is deficient with def(Z) = def(P) (Dulmage-Mendelsohn).

Strict minimality: P is strictly minimal (no proper sub-configuration is deficient) iff
def(P) = 1 and core(P) = P. Proof: every proper subset lies in some P - {i}; P - {i} has a
matching saturating it iff some maximum matching of P leaves i unmatched, iff i is in core(P)
(when def(P) = 1). Conversely if def(P) >= 2, P - {i} is still deficient for any i.

usage: hall_core.py --check FILE...            report def, |core|; exit 0 iff all strictly minimal
       hall_core.py --reduce IN OUT [--mode min|max|rand] [--seed S]
                                               core, then alternate greedy pruning and core
                                               until the result is strictly minimal; mode is
                                               the tie-break among progressions of equal gain
                                               (rand uses random.Random(S), so it is deterministic)
"""
import sys
from collections import defaultdict, deque


def read(path):
    k, rows = None, []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('k='):
            k = int(line[2:])
            continue
        b, d = map(int, line.split())
        rows.append((b, d))
    return k, rows


def graph(k, rows):
    pid = {}
    adj = []
    for b, d in rows:
        lst = []
        for j in range(k):
            key = (j, b + j * d)
            if key not in pid:
                pid[key] = len(pid)
            lst.append(pid[key])
        adj.append(lst)
    return adj, len(pid)


def hopcroft_karp(adj, nright):
    INF = float('inf')
    n = len(adj)
    mate_l = [-1] * n
    mate_r = [-1] * nright
    while True:
        dist = [INF] * n
        q = deque()
        for u in range(n):
            if mate_l[u] == -1:
                dist[u] = 0
                q.append(u)
        found = False
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = mate_r[v]
                if w == -1:
                    found = True
                elif dist[w] == INF:
                    dist[w] = dist[u] + 1
                    q.append(w)
        if not found:
            break
        # iterative DFS along the layered graph
        it = [0] * n
        for s in range(n):
            if mate_l[s] != -1:
                continue
            stack = [s]
            path_v = []
            while stack:
                u = stack[-1]
                if it[u] < len(adj[u]):
                    v = adj[u][it[u]]
                    it[u] += 1
                    w = mate_r[v]
                    if w == -1:
                        # augment along stack / path_v + v
                        path_v.append(v)
                        for uu, vv in zip(stack, path_v):
                            mate_l[uu] = vv
                            mate_r[vv] = uu
                        stack = []
                        break
                    if dist[w] == dist[u] + 1:
                        path_v.append(v)
                        stack.append(w)
                else:
                    dist[u] = INF
                    stack.pop()
                    if path_v:
                        path_v.pop()
    size = sum(1 for x in mate_l if x != -1)
    return size, mate_l, mate_r


def core(k, rows):
    adj, nr = graph(k, rows)
    size, mate_l, mate_r = hopcroft_karp(adj, nr)
    seen = [False] * len(rows)
    q = deque(u for u in range(len(rows)) if mate_l[u] == -1)
    for u in q:
        seen[u] = True
    while q:
        u = q.popleft()
        for v in adj[u]:
            w = mate_r[v]
            if w != -1 and not seen[w]:
                seen[w] = True
                q.append(w)
    Z = [rows[u] for u in range(len(rows)) if seen[u]]
    return len(rows) - size, Z


def prune_greedy(k, rows, mode='min', rng=None):
    """Same rule as prune_fast.py: remove a progression owning the most private points
    while the configuration stays deficient (sum of layer sizes < N). Ties are broken by
    the smallest index (min), the largest index (max) or rng.choice (rand)."""
    owners = defaultdict(set)
    for i, (b, d) in enumerate(rows):
        for j in range(k):
            owners[(j, b + j * d)].add(i)
    gain = [sum(1 for j in range(k) if len(owners[(j, b + j * d)]) == 1) for b, d in rows]
    buckets = [set() for _ in range(k + 1)]
    for i, g in enumerate(gain):
        buckets[g].add(i)
    S, n = len(owners), len(rows)
    alive = [True] * n
    while True:
        need = S - n + 2
        pick = None
        for g in range(k, max(need, 0) - 1, -1):
            if buckets[g]:
                if mode == 'min':
                    pick = min(buckets[g])
                elif mode == 'max':
                    pick = max(buckets[g])
                else:
                    pick = rng.choice(sorted(buckets[g]))
                break
        if pick is None:
            break
        i = pick
        buckets[gain[i]].discard(i)
        alive[i] = False
        n -= 1
        b, d = rows[i]
        for j in range(k):
            key = (j, b + j * d)
            own = owners[key]
            own.discard(i)
            if not own:
                del owners[key]
                S -= 1
            elif len(own) == 1:
                (o,) = own
                buckets[gain[o]].discard(o)
                gain[o] += 1
                buckets[gain[o]].add(o)
    return [rows[i] for i in range(len(rows)) if alive[i]]


def reduce_to_strict(k, rows, mode='min', seed=0, log=print):
    import random
    rng = random.Random(seed)
    cur = rows
    while True:
        dfc, Z = core(k, cur)
        log(f'   core: N={len(cur)} def={dfc} |core|={len(Z)}')
        cur = Z
        if dfc == 1:
            return cur          # def 1 and cur == core(cur): strictly minimal
        nxt = prune_greedy(k, cur, mode, rng)
        if len(nxt) == len(cur):
            # pruning stuck with def >= 2: drop the last progression and continue
            nxt = cur[:-1]
        log(f'   prune: {len(cur)} -> {len(nxt)}')
        cur = nxt


def layer_sizes(k, rows):
    return [len({b + j * d for b, d in rows}) for j in range(k)]


def main(argv):
    if argv and argv[0] == '--check':
        ok = True
        for p in argv[1:]:
            k, rows = read(p)
            dfc, Z = core(k, rows)
            strict = dfc == 1 and len(Z) == len(rows)
            print(f'{p}: k={k} N={len(rows)} deficiency={dfc} |core|={len(Z)} '
                  f'-> {"STRICTLY MINIMAL" if strict else "not strictly minimal"}')
            ok &= strict
        print('ALL STRICTLY MINIMAL' if ok else 'FAILURE: not all files are strictly minimal')
        return 0 if ok else 1
    if argv and argv[0] == '--reduce':
        src, dst = argv[1], argv[2]
        mode = argv[argv.index('--mode') + 1] if '--mode' in argv else 'min'
        seed = int(argv[argv.index('--seed') + 1]) if '--seed' in argv else 0
        k, rows = read(src)
        out = reduce_to_strict(k, rows, mode, seed, log=lambda *a: None)
        sizes = layer_sizes(k, out)
        with open(dst, 'w') as fh:
            fh.write(f'# k={k} N={len(out)} layers={sizes} points={sum(sizes)} (strict Hall core, mode={mode} seed={seed})\n')
            fh.write(f'k={k}\n')
            for b, d in out:
                fh.write(f'{b} {d}\n')
        print(f'reduced to N={len(out)} points={sum(sizes)} layers={sizes}')
        return 0
    print(__doc__)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
