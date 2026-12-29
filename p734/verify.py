#!/usr/bin/env python3
"""Checker for the Erdős #734 finite bounds in this repository. Standard library only.

F(n) = least possible maximum multiplicity of a block size over proper pairwise balanced designs
on n points (blocks of 2..n-1 points, every pair of points in exactly one block).

Upper bounds: each stored design is checked from the definition and its largest block-size
multiplicity is recomputed.
Lower bounds: cap c is impossible unless some block-size vector (N_r <= c) satisfies
  (1) sum_r N_r * C(r,2) = C(n,2)                       (every pair once)
  (2) S := sum_r N_r*(r-1) >= K(n-K) + K - 1, K = largest size used
      (the K(n-K) pairs between a K-block B and the other points lie in distinct blocks meeting B
       in one point, a block C covering |C|-1 of them; B itself contributes K-1 to S).
The search over vectors is exact (bitset DP over pair count and S).

  python3 verify.py              check everything, print the table
  python3 verify.py --self-test  also run the negative and positive controls
"""
import itertools, json, os, sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))

def design_multiplicity(n, blocks):
    """Return the max block-size multiplicity if `blocks` is a proper PBD on {0..n-1}, else raise."""
    if n < 3:
        raise ValueError('n too small')
    cover = {}
    for B in blocks:
        if len(set(B)) != len(B):
            raise ValueError('repeated point in a block')
        if not all(isinstance(p, int) and 0 <= p < n for p in B):
            raise ValueError('point out of range')
        if not 2 <= len(B) <= n - 1:
            raise ValueError('block size outside 2..n-1: %d' % len(B))
        for p in itertools.combinations(sorted(B), 2):
            if p in cover:
                raise ValueError('pair %s covered twice' % (p,))
            cover[p] = True
    if len(cover) != comb(n, 2):
        raise ValueError('%d pairs uncovered' % (comb(n, 2) - len(cover)))
    counts = {}
    for B in blocks:
        counts[len(B)] = counts.get(len(B), 0) + 1
    return max(counts.values()), counts

def cap_feasible(n, cap):
    """Largest sizes K for which some vector with all N_r <= cap meets (1) and (2)."""
    target = comb(n, 2)
    need = lambda K: K * (n - K) + K - 1
    smax = max(need(K) for K in range(2, n))
    top = 1 << smax
    def clip(x):
        if x >> smax:
            x = (x & (top - 1)) | top
        return x
    masks = [0] * (target + 1)
    masks[0] = 1            # P = 0, S = 0
    ks = []
    for r in range(2, n):
        c, w = comb(r, 2), r - 1
        # r as the largest size: at least one r-block, nothing larger
        for m in range(1, cap + 1):
            p0 = target - m * c
            if p0 < 0:
                break
            if masks[p0] and clip(masks[p0] << (m * w)) >> need(r):
                ks.append(r)
                break
        new = masks[:]
        for m in range(1, cap + 1):
            dp = m * c
            if dp > target:
                break
            sh = m * w
            for p in range(target - dp + 1):
                if masks[p]:
                    new[p + dp] |= clip(masks[p] << sh)
        masks = new
    return ks

def lower_bound(n):
    cap = 1
    while not cap_feasible(n, cap):
        cap += 1
    return cap

def load():
    d27 = json.load(open(os.path.join(HERE, 'data', 'design27.json')))
    rest = json.load(open(os.path.join(HERE, 'data', 'designs_28_34.json')))
    designs = {27: (d27['blocks'], 11)}
    for k, v in rest.items():
        designs[int(k)] = (v['blocks'], v['cap'])
    return designs

def main():
    designs = load()
    rows = []
    for n in sorted(designs):
        blocks, claimed = designs[n]
        m, counts = design_multiplicity(n, blocks)
        assert m == claimed, (n, m, claimed)
        lb = lower_bound(n)
        assert lb <= m
        rows.append((n, lb, m, dict(sorted(counts.items())), cap_feasible(n, lb)))
    print('n   lower  upper  block-size counts of the stored design   (K allowed at the lower cap)')
    for n, lb, ub, c, ks in rows:
        print('%-3d %-6d %-6d %s   K=%s' % (n, lb, ub, c, ks))
    assert rows[0][:3] == (27, 10, 11)
    sys.path.insert(0, HERE)
    import construct27
    rebuilt = construct27.build()['blocks']
    assert sorted(map(sorted, rebuilt)) == sorted(map(sorted, designs[27][0])), 'stored n=27 design differs from construct27.py'
    print('construct27.py rebuilds the stored n = 27 design exactly.')
    print('F(27) in {10, 11}; F(n) <= 13 for 28 <= n <= 34.')

def self_test():
    designs = load()
    blocks27 = designs[27][0]
    bad = 0
    def expect_fail(label, n, blocks):
        nonlocal bad
        try:
            design_multiplicity(n, blocks)
        except ValueError as e:
            print('  rejected as expected:', label, '--', e)
            return
        print('  NOT rejected:', label); bad += 1
    print('negative controls (designs):')
    expect_fail('extra pair block (duplicate pair)', 27, blocks27 + [blocks27[0][:2]])
    expect_fail('one block removed (missing pairs)', 27, blocks27[1:])
    expect_fail('block replaced by its points plus a foreign point', 27,
                [blocks27[0] + [p for p in range(27) if p not in blocks27[0]][:1]] + blocks27[1:])
    expect_fail('trivial design (one block of all 27 points)', 27, [list(range(27))])
    expect_fail('point label out of range', 27, [[b if b != 26 else 27 for b in B] for B in blocks27])
    expect_fail('design read as one on 28 points', 28, blocks27)
    m, _ = design_multiplicity(27, blocks27)
    if m <= 10:
        print('  NOT rejected: cap-10 claim'); bad += 1
    else:
        print('  rejected as expected: claim "max multiplicity <= 10" for the n=27 design (it is %d)' % m)
    print('controls (lower bounds):')
    # known values from erdosproblemaday 9veddw: counting alone gives F(25)>=9, F(26)>=10, and allows cap 8 at n=20..24
    checks = [(25, 8, False), (26, 9, False), (27, 9, False), (20, 8, True), (24, 8, True), (27, 10, True), (27, 11, True)]
    for n, cap, exp in checks:
        got = bool(cap_feasible(n, cap))
        ok = got == exp
        print('  n=%d cap=%d feasible=%s (expected %s)%s' % (n, cap, got, exp, '' if ok else '  <-- MISMATCH'))
        bad += not ok
    # the real n=27 design's own vector must pass the necessary conditions at its cap
    _, counts = design_multiplicity(27, blocks27)
    K = max(counts)
    S = sum(v * (r - 1) for r, v in counts.items())
    P = sum(v * comb(r, 2) for r, v in counts.items())
    ok = P == comb(27, 2) and S >= K * (27 - K) + K - 1 and K in cap_feasible(27, max(counts.values()))
    print('  the stored n=27 design satisfies (1),(2) and the DP finds its K:', ok)
    bad += not ok
    # brute-force cross-check of the DP on small n against direct enumeration of vectors
    def brute(n, cap):
        ks = set(); target = comb(n, 2)
        def rec(r, P, S, K):
            if P == target:
                if K and S >= K * (n - K) + K - 1: ks.add(K)
                return
            if r >= n: return
            for m in range(0, cap + 1):
                P2 = P + m * comb(r, 2)
                if P2 > target: break
                rec(r + 1, P2, S + m * (r - 1), r if m else K)
        rec(2, 0, 0, 0)
        return sorted(ks)
    for n in range(4, 13):
        for cap in range(1, 6):
            if brute(n, cap) != cap_feasible(n, cap):
                print('  DP/brute mismatch at', n, cap); bad += 1
    print('  DP agrees with brute-force enumeration for 4 <= n <= 12, cap <= 5')
    if bad:
        print('SELF-TEST FAILED:', bad); sys.exit(1)
    print('SELF-TEST PASSED')

if __name__ == '__main__':
    main()
    if '--self-test' in sys.argv:
        self_test()
