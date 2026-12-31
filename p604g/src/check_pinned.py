#!/usr/bin/env python3
"""
check_pinned.py -- Theorem 2 and Corollary 3 (PROOF.md, Sections 5-6).

f(n) = min over n-point planar sets of the max over points of the number of distinct nonzero
distances from that point (Erdos #604).  Upper bounds used for every n >= 2:
   f(n) <= floor(n/2)                       (regular n-gon)
   f(n) <= B(4 rho_n)                       (n lattice points nearest 0 in the triangular lattice)
   4 rho_n <= X(n) := 4 (sqrt(sqrt3 n/(2 pi)) + 1/sqrt3)^2     (covering lemma)
and Theorem 1 for B.  Regions:
   exact:    n <= N(RHO_EX) : rho_n from an exact enumeration of the lattice norms <= RHO_EX
   blocks:   up to n_end = max{n : X(n) <= X1}: B(X(n)) bounded on geometric blocks of n
   analytic: n > n_end : Theorem 1 (ii) at x = X(n) >= X1
Inputs: SMALL list of Loschian m <= S, CHK checkpoint file (as for check_theorem1.py).
Python 3 stdlib only.
"""
import math
import sys
import os
from array import array
from bisect import bisect_right, bisect_left

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_bound  # noqa: E402

SQ3 = math.sqrt(3.0)
CS = [1.0, 0.9, 0.8, 0.75, 0.73, 0.72, 0.71, 0.705]


def X_of(n):
    return 4 * (math.sqrt(SQ3 * n / (2 * math.pi)) + 1 / SQ3) ** 2 * (1 + 1e-12)


def Xinv(x):   # largest real n with X(n) <= x (up to rounding; used with a safety margin)
    return (2 * math.pi / SQ3) * (math.sqrt(x / 4) - 1 / SQ3) ** 2


def main():
    small_path, chk_path = sys.argv[1], sys.argv[2]
    S = int(sys.argv[3]) if len(sys.argv) > 3 else 20_000_000
    RHO_EX = int(sys.argv[4]) if len(sys.argv) > 4 else 1_000_000
    tb = tail_bound.main(verbose=False)
    Cs, A, X1 = tb['Cstar'], tb['A'], tb['X1']
    c0 = (2 * SQ3 / math.pi) * Cs
    c0_up = math.ceil(c0 * 1e5) / 1e5
    small = array('q', (int(l) for l in open(small_path)))
    cx, cb = array('q'), array('q')
    for line in open(chk_path):
        if line.startswith('C '):
            _, a, b = line.split()
            cx.append(int(a)); cb.append(int(b))
    assert cx[-1] == X1

    def Bup(x):          # an upper bound for B(x), exact for x <= S
        if x <= S:
            return bisect_right(small, int(math.floor(x)))
        i = bisect_left(cx, math.ceil(x))
        return cb[i]

    assert 4 * RHO_EX <= S
    last_bad = {c: 1 for c in CS}          # last n at which our bound exceeds c n/sqrt(log n)
    needA = (0.0, None)                    # max of L (bound sqrt(L)/(c0_up n) - 1)
    worst_ratio = {}

    def record(n_lo, n_hi, val):
        """our bound val holds for all n in [n_lo, n_hi]; the targets increase with n."""
        nonlocal needA
        L = math.log(n_lo)
        t = n_lo / math.sqrt(L)
        r = val / t
        for c in CS:
            if r > c:
                # some n in the block may exceed c: be conservative, mark whole block
                last_bad[c] = max(last_bad[c], n_hi)
        a_need = L * (val / (c0_up * t) - 1)
        if a_need > needA[0]:
            needA = (a_need, n_lo)

    # ---- exact region: lattice norms a^2+ab+b^2 <= RHO_EX
    cnt = array('I', bytes(4 * (RHO_EX + 1)))
    bmax = int(math.isqrt(4 * RHO_EX // 3)) + 2
    for b in range(-bmax, bmax + 1):
        t = 4 * RHO_EX - 3 * b * b
        if t < 0:
            continue
        s = math.isqrt(t)
        lo = -((s + b) // 2)          # ceil((-s-b)/2)
        hi = (s - b) // 2
        for a in range(lo, hi + 1):
            v = a * a + a * b + b * b
            if v <= RHO_EX:
                cnt[v] += 1
    # covering lemma sanity: N(rho) >= (2pi/sqrt3)(sqrt(rho) - 1/sqrt3)^2 at every norm value
    N = 0
    cover_ok = True
    for m in range(RHO_EX + 1):
        if cnt[m] == 0:
            continue
        n_lo = N + 1
        # for rho in [previous norm, m) N(rho) = N; the bound is largest as rho -> m^-
        if m >= 1 and N < (2 * math.pi / SQ3) * (math.sqrt(m) - 1 / SQ3) ** 2:
            cover_ok = False
        N += cnt[m]
        if N < 2:
            continue
        val_disc = Bup(4 * m)
        if n_lo <= 2000:          # per-n with the polygon bound
            for n in range(max(2, n_lo), N + 1):
                record(n, n, min(n // 2, val_disc))
        else:
            record(n_lo, N, val_disc)
    N_EX = N
    assert cover_ok
    print('exact region: n <= %d (all norms <= %d); covering lemma holds at every norm' % (N_EX, RHO_EX))
    # ---- block region
    n_end = int(math.floor(Xinv(X1) * (1 - 1e-12)))
    while X_of(n_end) > X1:
        n_end -= 1
    n_a = N_EX + 1
    nblocks = 0
    while n_a <= n_end:
        n_b = min(n_end, max(n_a, int(n_a * (1 + 2e-6))))
        record(n_a, n_b, Bup(X_of(n_b)))
        n_a = n_b + 1
        nblocks += 1
    print('block region: %d < n <= %d in %d blocks (B(X(n)) from exact list / checkpoints)'
          % (N_EX, n_end, nblocks))
    print('computed range: A\' needed = %.5f (at n = %s)' % needA)
    # ---- analytic region n > n_end
    n1 = n_end + 1
    L = math.log(n1)
    d = math.sqrt(2 * math.pi / (3 * SQ3 * n1))
    A_an = A + (2 * d + d * d) * (L + A)
    print('analytic region n >= %d: f(n) <= %.6f (1+%.2e)^2 n/sqrt(log n) (1 + %.3f/log n); A\' needed <= %.5f'
          % (n1, c0, d, A, A_an))
    Aprime = math.ceil(max(A_an, needA[0]) * 1e2) / 1e2
    print()
    print('THEOREM 2:  for every n >= 2,  f(n) <= %.5f n/sqrt(log n) (1 + %.2f/log n)' % (c0_up, Aprime))
    print('            [c0 = (2 sqrt3/pi) Cstar = %.8f ; Balaji et al. constant (2 sqrt3/pi) C = %.8f]'
          % (c0, (2 * SQ3 / math.pi) * 0.638909405445))
    print()
    print('COROLLARY 3: f(n) <= c n/sqrt(log n) for all n >= N(c)')
    C_ub = 0.63890944
    for c in CS:
        # analytic part: smallest L >= log n1 with c0 (1+d)^2 (1 + A/L) <= c
        g = lambda LL: c0 * (1 + math.sqrt(2 * math.pi / (3 * SQ3)) * math.exp(-LL / 2)) ** 2 * (1 + A / LL)
        if g(L) <= c:
            Nc = last_bad[c] + 1
            src = 'computed' if last_bad[c] > 1 else 'all n'
            txt = '%d' % Nc
        else:
            lo_, hi_ = L, 1e9
            for _ in range(200):
                mid = (lo_ + hi_) / 2
                if g(mid) <= c: hi_ = mid
                else: lo_ = mid
            src = 'analytic'
            txt = 'exp(%.1f)' % (math.ceil(hi_ * 10) / 10)
        # route through Moree-te Riele's |B(x) - C x/sqrt(log x)| <= 8.53 x/log x
        k = 8.53 * 2 * SQ3 / math.pi
        cm = 2 * SQ3 / math.pi * C_ub
        mtr = 'exp(%.4g)' % ((k / (c - cm)) ** 2) if c > cm else 'never'
        print('   c = %-6s N(c) = %-14s [%s]   via MtR 8.53 x/log x: n >= %s' % (c, txt, src, mtr))


if __name__ == '__main__':
    main()
