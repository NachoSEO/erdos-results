#!/usr/bin/env python3
"""f(16) >= 1488 from f(15) >= 1167 by deletion averaging (exact integer arithmetic).

Let P be 16 points, no three collinear, with c_k convex k-subsets (c_0..c_3 = 1, 16, 120,
560).  A convex k-subset survives in exactly 16-k of the 16 one-point deletions, so
    sum_v total(P - v) = sum_k (16-k) c_k  >=  16 * f(15).
Every 9 points in general position contain a convex pentagon (Kalbfleisch, Kalbfleisch
and Stanton 1970); a convex 5-set lies in C(11,4) of the C(16,9) 9-subsets, so
    c_5 >= ceil(C(16,9) / C(11,4)) = 35.
We minimise total(P) = sum_k c_k over nonnegative integers c_4, c_5, ... subject to these
two constraints.  Since the weight 16-k decreases with k, the minimum puts everything not
forced into c_5 on c_4.
"""
from math import comb


def bound(f15=1167, n=16):
    fixed = sum(comb(n, k) for k in range(4))                      # 1 + n + C(n,2) + C(n,3)
    fixed_weighted = sum((n - k) * comb(n, k) for k in range(4))   # their share of the deletions
    need = n * f15 - fixed_weighted                                # required sum_{k>=4} (n-k) c_k
    c5min = -(-comb(n, 9) // comb(n - 5, 4))
    best = None
    # brute force over c5 in a safe range (all other mass on c4, the largest weight)
    for c5 in range(c5min, need // (n - 5) + 2):
        rest = need - (n - 5) * c5
        c4 = max(0, -(-rest // (n - 4)))
        tot = fixed + c4 + c5
        if best is None or tot < best[0]:
            best = (tot, c4, c5)
    return fixed, fixed_weighted, need, c5min, best


if __name__ == "__main__":
    fixed, fw, need, c5min, best = bound()
    print(f"fixed part 1+16+120+560 = {fixed}; its weighted share = {fw}")
    print(f"required sum_(k>=4) (16-k) c_k >= 16*1167 - {fw} = {need}")
    print(f"c_5 >= {c5min} (Erdos-Szekeres for pentagons, ES(5) = 9)")
    print(f"minimum total = {best[0]} (c_4 = {best[1]}, c_5 = {best[2]})")
    assert best[0] == 1488
    # without the pentagon fact
    print("without the pentagon fact the same argument gives", fixed + -(-need // 12))
    print("OK: f(16) >= 1488")
