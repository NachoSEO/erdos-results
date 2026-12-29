import itertools, random
from collections import Counter

def pg(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    lines = []
    for L in pts:
        lines.append(frozenset(i for i, P in enumerate(pts) if sum(x * y for x, y in zip(L, P)) % q == 0))
    return len(pts), lines

def truncate(P, lines, D):
    keep = [i for i in range(P) if i not in D]
    rel = {p: j for j, p in enumerate(keep)}
    out = []
    for L in lines:
        B = sorted(rel[p] for p in L if p in rel)
        if len(B) >= 2:
            out.append(tuple(B))
    return len(keep), out

def mult(blocks):
    return Counter(len(b) for b in blocks)

def check(n, blocks):
    seen = set()
    for B in blocks:
        assert 2 <= len(B) <= n - 1
        for e in itertools.combinations(sorted(B), 2):
            assert e not in seen, e
            seen.add(e)
    return len(seen) == n * (n - 1) // 2
