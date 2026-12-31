#!/usr/bin/env python3
"""
check_theorem1.py -- finite part of Theorem 1 (PROOF.md, Section 4): for 2 <= x <= X1 = 10^11,
   (i)  B(x) <= (3/4) sqrt(log 4) * x / sqrt(log x)          (equality at x = 4)
   (ii) B(x) <= Cstar * x/sqrt(log x) * (1 + A/log x)       (Cstar, A from tail_bound.py)
Inputs: SMALL = list of all Loschian m <= S (one per line; from loschian_sieve X STEP S SMALL),
        CHK   = loschian_sieve output with lines "C x B(x)" (x = multiples of STEP and x = X).
Method: phi(x) = x/sqrt(log x) and psi(x) = phi(x)(1 + A/log x) are increasing for x >= 3
(PROOF.md Lemma 8), B is a step function, so
  * for x <= S it suffices to test the jump points m_k (B(m_k) = k) and the interval [2, 3);
  * for S < x <= X it suffices to test B(c_{i+1}) <= bound(c_i) on consecutive checkpoints.
Python 3 stdlib only.
"""
import math
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_bound  # noqa: E402


def main():
    small_path, chk_path = sys.argv[1], sys.argv[2]
    S = int(sys.argv[3]) if len(sys.argv) > 3 else 20_000_000
    res = tail_bound.main(verbose=False)
    Cs, A, X1 = res['Cstar'], res['A'], res['X1']
    J_used = tail_bound.read_sieve(os.path.join(tail_bound.DATA, 'sieve_summary.txt'))['J']
    k1 = 0.75 * math.sqrt(math.log(4))           # 0.88305751...
    bound2 = lambda x: Cs * x / math.sqrt(math.log(x)) * (1 + A / math.log(x))
    bound1 = lambda x: k1 * x / math.sqrt(math.log(x))
    # [2,3): B = 1; bound2 >= its value at 3^- since decreasing there? check on a fine grid + endpoints
    worst1, worst2 = (0.0, None), (0.0, None)
    for i in range(0, 1001):
        x = 2 + i / 1000 * (1 - 1e-12)
        r1, r2 = 1 / bound1(x), 1 / bound2(x)
        # bound1, bound2 are convex-type smooth functions; their min on [2,3) is checked via
        # the analytic lower bound below, the grid is only a sanity printout
        worst1 = max(worst1, (r1, x)); worst2 = max(worst2, (r2, x))
    # rigorous on [2,3): phi(x) >= 2/sqrt(log 3) * (1) ; psi(x) >= Cs*2/sqrt(log 3)*(1 + A/log 3)
    assert 1 <= k1 * 2 / math.sqrt(math.log(3))
    assert 1 <= Cs * 2 / math.sqrt(math.log(3)) * (1 + A / math.log(3))
    k = 0
    last = 0
    second1 = (0.0, None)
    eq4 = None
    with open(small_path) as fh:
        for line in fh:
            m = int(line)
            k += 1
            assert m > last
            last = m
            if m < 2:
                continue
            if m >= 3:
                r1, r2 = k / bound1(m), k / bound2(m)
                if m == 4:
                    # equality case: B(4) = 3 = (3/4) sqrt(log 4) * 4/sqrt(log 4) exactly
                    assert k == 3
                    eq4 = r1
                elif r1 > second1[0]:
                    second1 = (r1, m)
                if r1 > worst1[0]: worst1 = (r1, m)
                if r2 > worst2[0]: worst2 = (r2, m)
    assert last <= S
    B_S = k
    print('exact range x <= %d: B(%d) = %d ; worst B/bound1 = %.9f at %s ; worst B/bound2 = %.9f at %s'
          % (S, S, B_S, worst1[0], worst1[1], worst2[0], worst2[1]))
    # (i): equality at 4 (exact), every other jump point strictly below with a safe gap
    assert abs(eq4 - 1) < 1e-12 and second1[0] < 1 - 1e-6 and worst2[0] <= 1
    print('   (i): equality at x = 4 (B(4) = 3 exactly); next largest ratio %.9f at %s' % second1)
    # checkpoint range
    prev_x, prev_B = S, B_S
    w1, w2 = (0.0, None), (0.0, None)
    n = 0
    with open(chk_path) as fh:
        for line in fh:
            if not line.startswith('C '):
                continue
            _, xs, bs = line.split()
            x, b = int(xs), int(bs)
            if x <= S:
                if x == S:
                    assert b == B_S
                continue
            assert x > prev_x and b >= prev_B
            r1, r2 = b / bound1(prev_x), b / bound2(prev_x)
            if r1 > w1[0]: w1 = (r1, prev_x)
            if r2 > w2[0]: w2 = (r2, prev_x)
            prev_x, prev_B = x, b
            n += 1
    assert prev_x == X1
    # the analytic tail used J(X1) and B(X1) from data/sieve_summary.txt: they must match this sieve run
    with open(chk_path) as fh:
        jline = [l for l in fh if l.startswith('J ')][0]
    assert prev_B == tail_bound.read_sieve(os.path.join(tail_bound.DATA, 'sieve_summary.txt'))['B']
    assert abs(float(jline.split()[1]) - J_used) <= 1e-6 * J_used
    print('block range %d < x <= %d (%d blocks): worst B(c_i+1)/bound1(c_i) = %.9f at %s ; '
          'worst B(c_i+1)/bound2(c_i) = %.9f at %s' % (S, X1, n, w1[0], w1[1], w2[0], w2[1]))
    assert w1[0] < 1 - 1e-6 and w2[0] <= 1
    # tail: bound2 <= bound1 for x >= X1 is implied by Cs (1 + A/log X1) < k1
    assert Cs * (1 + A / math.log(X1)) < k1
    print('THEOREM 1 finite part: OK for 2 <= x <= %d ;  with the tail (tail_bound.py): for all x >= 2' % X1)
    print('  (i)  B(x) <= 0.88305752 x/sqrt(log x)      [= (3/4)sqrt(log 4) x/sqrt(log x), equality at x=4]')
    print('  (ii) B(x) <= %.8f x/sqrt(log x) (1 + %.3f/log x)' % (Cs, A))


if __name__ == '__main__':
    main()
