#!/usr/bin/env python3
"""Deterministic construction of a pairwise balanced design on 27 points in which no block size
occurs more than 11 times (so F(27) <= 11).

1. PG(2,5): 31 points, 31 lines of 6 points; two lines meet in exactly one point.
2. Delete a 4-arc A (4 points, no 3 collinear), the lexicographically first one.
   Line sizes become 6 - |line ∩ A|: 13 lines keep 6 points, 12 lines have 5, 6 lines have 4.
   (Each pair of A spans one line: 6 lines of size 4. Each point of A lies on 6 lines, 3 of them
   through another point of A: 4*3 = 12 lines of size 5. The other 31-6-12 = 13 lines miss A.)
3. Replace the first two 6-point lines by 4 triples + 3 pairs each (a decomposition of K6),
   and the first 5-point line by one 4-block + 4 pairs (K5 = K4 + a star).
   Replacing a block by blocks that partition its pairs keeps every pair covered exactly once.
Block counts: size 6: 11, size 5: 11, size 4: 7, size 3: 8, size 2: 10.
Standard library only. Writes data/design27.json (with --write)."""
import itertools, json, sys

Q = 5

def pg2(q):
    pts = [(a, b, 1) for a in range(q) for b in range(q)] + [(a, 1, 0) for a in range(q)] + [(1, 0, 0)]
    lines = [frozenset(i for i, P in enumerate(pts) if sum(x * y for x, y in zip(L, P)) % q == 0) for L in pts]
    return pts, lines

def build():
    pts, lines = pg2(Q)
    P = len(pts)
    assert P == 31 and all(len(L) == 6 for L in lines)
    assert all(len(L & M) == 1 for L, M in itertools.combinations(lines, 2))
    def collinear(a, b, c):
        return any({a, b, c} <= L for L in lines)
    arc = next(A for A in itertools.combinations(range(P), 4)
               if not any(collinear(*T) for T in itertools.combinations(A, 3)))
    keep = [p for p in range(P) if p not in arc]
    rel = {p: j for j, p in enumerate(keep)}
    blocks = [sorted(rel[p] for p in L if p in rel) for L in lines]
    blocks.sort(key=lambda b: (-len(b), b))
    six = [b for b in blocks if len(b) == 6]
    five = [b for b in blocks if len(b) == 5]
    rest = [b for b in blocks if len(b) < 5]
    out = []
    for i, b in enumerate(six):
        if i < 2:
            v = b
            out += [[v[0], v[1], v[2]], [v[0], v[3], v[4]], [v[1], v[3], v[5]], [v[2], v[4], v[5]],
                    [v[0], v[5]], [v[1], v[4]], [v[2], v[3]]]
        else:
            out.append(b)
    for i, b in enumerate(five):
        if i < 1:
            out += [b[:4]] + [[b[j], b[4]] for j in range(4)]
        else:
            out.append(b)
    out += rest
    out = [sorted(b) for b in out]
    return {'n': 27, 'arc_deleted_from_PG25': [list(pts[a]) for a in arc], 'blocks': out}

if __name__ == '__main__':
    d = build()
    from collections import Counter
    print('n =', d['n'], 'blocks =', len(d['blocks']), 'size counts =',
          dict(sorted(Counter(len(b) for b in d['blocks']).items())))
    if '--write' in sys.argv:
        json.dump(d, open('data/design27.json', 'w'), indent=None)
        print('wrote data/design27.json')
