#!/usr/bin/env python3
"""
verify_independent.py -- independent re-checks and negative controls (PROOF.md, Section 7).
Written separately from the C programs; Python 3 stdlib only.

usage: verify_independent.py SMALL CHK PSI
  SMALL  list of Loschian m <= S       (loschian_sieve output file)
  CHK    loschian_sieve stdout          ("C x B(x)" lines, J, MU, T1)
  PSI    psi_f stdout (Y = 10^10)       (interval data)

Checks
  V1  the Loschian list agrees with a brute-force set of norms a^2+ab+b^2 (all signs), m <= 2*10^6
  V2  B(x) at every checkpoint x <= S equals the count in the list; checkpoints are monotone
  V3  psi_f, V_f, H recomputed from scratch on [1, 10^6] agree with the PSI interval data there,
      sup H = H(3739) = 0.15544800472723..., inf H = -log sqrt 3 (Moree-te Riele's values)
  V4  pinned distances: for n <= 400 the n lattice points nearest 0 have max pinned count
      <= B(4 rho_n), and the regular n-gon has pinned count floor(n/2)
  V5  sanity of Lemma 2/4: mu(x) computed from the list for 10^7 <= x <= S lies inside the
      refined bounds; mu(10^11) from the sieve lies inside them
  N1-N6 negative controls: each weakened claim must be REJECTED by the same test
"""
import math
import os
import sys
from array import array
from bisect import bisect_right

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tail_bound  # noqa: E402

ok_all = True


def report(name, cond, msg=''):
    global ok_all
    print('%-4s %s  %s' % (name, 'PASS' if cond else 'FAIL', msg))
    ok_all = ok_all and cond


def norms_upto(R):
    seen = bytearray(R + 1)
    a = 0
    lim = int(math.isqrt(4 * R // 3)) + 2
    for a in range(-lim, lim + 1):
        for b in range(-lim, lim + 1):
            v = a * a + a * b + b * b
            if v <= R:
                seen[v] = 1
    seen[0] = 0
    return seen


def main():
    small_path, chk_path, psi_path = sys.argv[1:4]
    small = array('q', (int(l) for l in open(small_path)))
    S = 20_000_000
    # V1 -----------------------------------------------------------------------------
    R = 2_000_000
    seen = norms_upto(R)
    brute = [m for m in range(1, R + 1) if seen[m]]
    k = bisect_right(small, R)
    report('V1', list(small[:k]) == brute, 'Loschian list = brute-force norms for m <= %d (%d numbers)' % (R, k))
    # N1: drop one element -> must be detected
    bad = list(small[:k]); del bad[len(bad) // 2]
    report('N1', bad != brute, 'a list with one number removed is rejected')
    # V2 -----------------------------------------------------------------------------
    cx, cb = [], []
    extra = {}
    for line in open(chk_path):
        w = line.split()
        if w and w[0] == 'C':
            cx.append(int(w[1])); cb.append(int(w[2]))
        elif w and w[0] in ('J', 'MU', 'T1'):
            extra[w[0]] = w[1:]
    mono = all(cx[i] < cx[i + 1] and cb[i] <= cb[i + 1] for i in range(len(cx) - 1))
    agree = all(cb[i] == bisect_right(small, cx[i]) for i in range(len(cx)) if cx[i] <= S)
    report('V2', mono and agree and cx[-1] == 10 ** 11,
           'checkpoints monotone, equal to list counts for x <= %d; B(10^11) = %d' % (S, cb[-1]))
    # MtR table values (Moree-te Riele 2004, Table 1)
    tab = {2 ** 20: 189291, 2 ** 21: 368338, 2 ** 26: 10478044}
    cdict = dict(zip(cx, cb))
    report('V2b', all((bisect_right(small, x) if x <= S else cdict[x]) == v for x, v in tab.items()),
           'B(2^20), B(2^21), B(2^26) = 189291, 368338, 10478044 as in MtR Table 1')
    # V3 -----------------------------------------------------------------------------
    Y = 10 ** 6
    sieve = bytearray([1]) * (Y + 1); sieve[0] = sieve[1] = 0
    for i in range(2, int(Y ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, Y + 1, i)))
    lam = {}
    for p in range(2, Y + 1):
        if not sieve[p]:
            continue
        lp = math.log(p)
        if p == 3 or p % 3 == 1:
            q = p
            while q <= Y:
                lam[q] = lam.get(q, 0.0) + lp; q *= p
        else:
            q = p * p
            while q <= Y:
                lam[q] = lam.get(q, 0.0) + 2 * lp; q *= p * p
    ev = sorted(lam)
    # H(y) = V(y) - log(y)/2 ; sup at event points, inf as y -> next event from the left
    V = 0.0
    hmax, hmax_at, hmin = -9.0, None, 0.0
    prev = 1
    for n in ev:
        hmin = min(hmin, V - 0.5 * math.log(n))     # just before n
        V += lam[n] / n
        h = V - 0.5 * math.log(n)
        if h > hmax:
            hmax, hmax_at = h, n
    report('V3', abs(hmax - 0.1554480047272349) < 1e-12 and hmax_at == 3739
           and abs(hmin + 0.5 * math.log(3)) < 1e-12,
           'sup H on [1,1e6] = %.13f at %d ; inf H = %.13f (-log sqrt3 = %.13f)'
           % (hmax, hmax_at, hmin, -0.5 * math.log(3)))
    # compare with the PSI interval data on [1, 10^6]
    I = []
    for line in open(psi_path):
        w = line.split()
        if w and w[0] == 'I':
            I.append((int(w[2]), float(w[3]), float(w[4]), float(w[5])))
    T = [t for t, _, _, _ in I]
    # recompute per interval sup e(y) = sup psi(y)/y - 1/2 and sup/inf H
    psi = 0.0; V = 0.0
    ptr = 0
    worst = 0.0
    ev_set = ev
    j_lim = max(j for j in range(len(T) - 1) if T[j + 1] <= Y)
    esup = [-1.0] * (j_lim + 1); hsup = [-9.0] * (j_lim + 1); hinf = [9.0] * (j_lim + 1)
    ei = 0
    for j in range(j_lim + 1):
        a, b = T[j], T[j + 1]
        # values at left end a (after all events <= a)
        while ei < len(ev_set) and ev_set[ei] <= a:
            psi += lam[ev_set[ei]]; V += lam[ev_set[ei]] / ev_set[ei]; ei += 1
        esup[j] = max(esup[j], psi / a - 0.5)
        hsup[j] = max(hsup[j], V - 0.5 * math.log(a))
        while ei < len(ev_set) and ev_set[ei] < b:
            n = ev_set[ei]
            hinf[j] = min(hinf[j], V - 0.5 * math.log(n))
            psi += lam[n]; V += lam[n] / n; ei += 1
            esup[j] = max(esup[j], psi / n - 0.5)
            hsup[j] = max(hsup[j], V - 0.5 * math.log(n))
        hinf[j] = min(hinf[j], V - 0.5 * math.log(b))
    for j in range(j_lim + 1):
        worst = max(worst, abs(esup[j] - I[j][1]), abs(hsup[j] - I[j][2]), abs(hinf[j] - I[j][3]))
    report('V3b', worst < 1e-9, 'psi_f interval data on [1, %d] reproduced (%d intervals, max diff %.2e)'
           % (T[j_lim + 1], j_lim + 1, worst))
    # V4 -----------------------------------------------------------------------------
    pts = []
    Rb = 40
    for a in range(-Rb, Rb + 1):
        for b in range(-Rb, Rb + 1):
            pts.append((a * a + a * b + b * b, a, b))
    pts.sort()
    okv4 = True
    for n in range(2, 401):
        P = pts[:n]
        rho = P[-1][0]
        assert rho < Rb * Rb // 2
        mx = 0
        for (_, a1, b1) in P:
            ds = set()
            for (_, a2, b2) in P:
                da, db = a1 - a2, b1 - b2
                if da or db:
                    ds.add(da * da + da * db + db * db)
            mx = max(mx, len(ds))
        if mx > bisect_right(small, 4 * rho):
            okv4 = False
        # regular n-gon from vertex 0: distinct chord lengths 2 sin(pi k/n), k = 1..n-1
        chords = set(round(2 * math.sin(math.pi * kk / n), 9) for kk in range(1, n))
        if len(chords) != n // 2:
            okv4 = False
    report('V4', okv4, 'for 2 <= n <= 400: pinned count of nearest-n lattice set <= B(4 rho_n); n-gon gives floor(n/2)')
    # V5 -----------------------------------------------------------------------------
    tb = tail_bound.main(verbose=False)
    Dm1, Dp = tb['Dm1'], tb['Dp']
    C_LO, C_UP = 0.63890940, 0.63890944
    up = lambda L: 2 * C_UP * (1 + 1e-10) * (L - Dm1) ** 1.5 / (L - Dp)
    lo = lambda L: 2 * C_LO * (1 - 1e-10) * (L - Dp) ** 1.5 / (L - Dm1)
    mu = 0.0
    okv5 = True
    nxt = 10 ** 7
    i = 0
    for m in small:
        if m > nxt:
            L = math.log(nxt)
            okv5 &= lo(L) <= mu <= up(L)
            nxt = int(nxt * 1.01) + 1
            if nxt > S:
                break
        mu += 1.0 / m
    mu_lo, mu_hi = float(extra['MU'][0]), float(extra['MU'][1])
    L11 = math.log(1e11)
    okv5 &= lo(L11) <= mu_lo and mu_hi <= up(L11)
    report('V5', okv5, 'mu(x) inside the refined bounds for 1e7 <= x <= 2e7 and at 1e11 '
           '([%.6f, %.6f] vs [%.6f, %.6f])' % (mu_lo, mu_hi, lo(L11), up(L11)))
    # negative controls on the main statements --------------------------------------------
    Cs, A = tb['Cstar'], tb['A']
    x = 10 ** 11; L = math.log(x); B11 = cb[-1]
    report('N2', B11 > Cs * x / math.sqrt(L) * (1 + 0.6 / L), 'Theorem 1(ii) with A = 0.6 instead of %.3f fails at x = 1e11' % A)
    report('N3', B11 > 0.6389094054 * x / math.sqrt(L), 'the bare Landau main term C x/sqrt(log x) fails at x = 1e11')
    report('N4', 3 > 0.88305 * 4 / math.sqrt(math.log(4)), 'Theorem 1(i) with 0.88305 instead of 0.8830575 fails at x = 4')
    # Theorem 2 with A' = 1.40 must fail at some n (the computed requirement is 1.439 at n = 62)
    c0 = 0.70454
    fails = []
    N = 0
    norms = {}
    for (v, _, _) in pts:
        norms[v] = norms.get(v, 0) + 1
    for v in sorted(norms):
        n_lo = N + 1; N += norms[v]
        if N > 400:
            break
        for n in range(max(2, n_lo), N + 1):
            bnd = min(n // 2, bisect_right(small, 4 * v))
            if bnd > c0 * n / math.sqrt(math.log(n)) * (1 + 1.40 / math.log(n)):
                fails.append(n)
    report('N5', len(fails) > 0, "Theorem 2 with A' = 1.40 fails at n = %s" % fails[:5])
    # crude disc bound alone (without the n-gon) is not < n/sqrt(log n) for n = 20
    v20 = None
    N = 0
    for v in sorted(norms):
        n_lo = N + 1; N += norms[v]
        if n_lo <= 20 <= N:
            v20 = bisect_right(small, 4 * v)
            break
    report('N6', v20 > 20 / math.sqrt(math.log(20)), 'without the n-gon, B(4 rho_20) = %d exceeds 20/sqrt(log 20) = %.3f'
           % (v20, 20 / math.sqrt(math.log(20))))
    print('ALL CHECKS PASSED' if ok_all else 'SOME CHECK FAILED')
    sys.exit(0 if ok_all else 1)


if __name__ == '__main__':
    main()
