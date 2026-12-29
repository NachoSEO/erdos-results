import random, sys
from plane import *
q = int(sys.argv[1]); nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
P, lines = pg(q)
random.seed(1)
def score(D):
    c = Counter()
    for L in lines:
        k = len(L) - len(L & D)
        if k >= 2: c[k] += 1
    return (max(c.values()), sum(v * v for v in c.values())), c
for n in range(nmin, nmax + 1):
    d = P - n
    best = None
    for rep in range(30):
        D = set(random.sample(range(P), d))
        s, c = score(D)
        improved = True
        while improved:
            improved = False
            for x in list(D):
                for y in random.sample(range(P), P):
                    if y in D: continue
                    D2 = (D - {x}) | {y}
                    s2, c2 = score(D2)
                    if s2 < s:
                        D, s, c = D2, s2, c2; improved = True; break
                if improved: break
        if best is None or s < best[0]:
            best = (s, sorted(D), dict(sorted(c.items())))
    print(n, best[0][0], best[2], flush=True)
