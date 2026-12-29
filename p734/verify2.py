#!/usr/bin/env python3
"""Second, separately written checker (standard library only).

Designs: per-point neighbourhood bitmasks; a design is valid iff the blocks through each point
partition the other n-1 points (no overlap, full coverage), with block sizes in [2, n-1].
Lower bounds: a different algorithm from verify.py. For each candidate largest size K it computes
  maxS(K) = max sum N_r (r-1)  subject to  sum N_r C(r,2) = C(n,2), 0 <= N_r <= cap (r <= K), N_K >= 1
by a max-plus knapsack, and calls cap feasible iff maxS(K) >= K(n-K)+K-1 for some K.
  python3 verify2.py [--self-test]"""
import json, os, sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
NEG = float('-inf')

def check(n, blocks):
    full = (1 << n) - 1
    nb = [0] * n
    sizes = {}
    for B in blocks:
        s = len(B)
        if s < 2 or s > n - 1 or len(set(B)) != s or min(B) < 0 or max(B) >= n:
            return None
        mask = 0
        for p in B:
            mask |= 1 << p
        for p in B:
            others = mask & ~(1 << p)
            if nb[p] & others:
                return None
            nb[p] |= others
        sizes[s] = sizes.get(s, 0) + 1
    if any(nb[p] != full & ~(1 << p) for p in range(n)):
        return None
    return sizes

def feasible(n, cap):
    target = comb(n, 2)
    ok = []
    # best[P] = max S using sizes <= r-1 (any counts <= cap), exact pair total P
    best = [NEG] * (target + 1)
    best[0] = 0
    for K in range(2, n):
        c, w = comb(K, 2), K - 1
        top = NEG
        for m in range(1, cap + 1):
            if m * c > target:
                break
            b = best[target - m * c]
            if b != NEG:
                top = max(top, b + m * w)
        if top != NEG and top >= K * (n - K) + K - 1:
            ok.append(K)
        nxt = best[:]
        for P in range(target + 1):
            if best[P] == NEG:
                continue
            for m in range(1, cap + 1):
                Q = P + m * c
                if Q > target:
                    break
                v = best[P] + m * w
                if v > nxt[Q]:
                    nxt[Q] = v
        best = nxt
    return ok

def main(selftest):
    d27 = json.load(open(os.path.join(HERE, 'data', 'design27.json')))['blocks']
    rest = json.load(open(os.path.join(HERE, 'data', 'designs_28_34.json')))
    table = {27: d27}
    table.update({int(k): v['blocks'] for k, v in rest.items()})
    for n in sorted(table):
        sizes = check(n, table[n])
        assert sizes is not None, n
        ub = max(sizes.values())
        lb = next(c for c in range(1, 100) if feasible(n, c))
        print(n, 'lower', lb, 'upper', ub)
    assert max(check(27, d27).values()) == 11 and not feasible(27, 9) and feasible(27, 10) == [7]
    print('verify2: F(27) in {10, 11}; all designs valid.')
    if selftest:
        bad = 0
        tampered = [d27[0] + [26 if 26 not in d27[0] else 25]] + d27[1:]
        bad += check(27, tampered) is not None
        bad += check(27, d27[:-1]) is not None
        bad += check(27, d27 + [d27[-1]]) is not None
        bad += check(27, [list(range(27))]) is not None
        bad += feasible(25, 8) != [] or feasible(26, 9) != []
        print('verify2 self-test:', 'PASSED' if not bad else 'FAILED')
        sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main('--self-test' in sys.argv)
