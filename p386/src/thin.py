"""Thin-block test: for each k, find every prime P >= Pthr that the balance lemma does NOT exclude.

For a solution with n1 <= n <= N and least block prime P >= Pthr, the block contains every prime in
[P, Z(P)], Z(P) = P * Rt^(ln P / ln N), and its log-sum is ln C(n,k) < k ln N.  So P is excluded if
    theta([P, Z(P)]) >= k ln N.
Primes P in [Pthr, T0) are tested with a sieve; primes P >= T0 are excluded by an explicit
short-interval theorem (checked at P = T0, the count is nondecreasing in P):
  Schoenfeld (1976): for x >= 2010760 there is a prime in (x, x(1+1/16597)).   [used]
  Dusart (2010, Prop. 6.8): for x >= 396738 there is a prime in (x, x(1+1/(25 ln^2 x))].
  [threshold printed for information only; not used]
Output: P_top = largest prime P that is not excluded, and A = max(n1, P_top): every solution with
n <= N has least block prime <= A.
"""
import json, math, sys
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from params import params

SCHOENFELD_X, SCHOENFELD_EPS = 2010760, 1.0 / 16597
DUSART_X = 396738

def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for p in range(2, math.isqrt(n) + 1):
        if s[p]:
            s[p * p::p] = False
    return np.nonzero(s)[0]

def tail_steps(P, lnRt, lnN, eps):
    # number of complete chain steps of ratio (1+eps) inside (P, Z(P)]; conservative (floor, tiny safety)
    return math.floor(lnRt * math.log(P) / lnN / math.log1p(eps) * (1 - 1e-12))

def analyse(k, D, primes, theta):
    pr = params(k)
    lnN = D * math.log(10)
    need = k * lnN                       # theta(block) < k ln N for every solution n <= N
    lnRt = math.log(pr['Rt_float']) * (1 - 1e-12)
    Pthr = pr['Pthr_ceil']
    # theorem coverage start
    res = {'k': k, 'D': D, 'need': need}
    # For each theorem find the least T0 >= max(X, Pthr) from which the tail bound excludes every P
    # (the lower bound steps(P)*ln P is nondecreasing in P, so a single check at T0 covers P >= T0).
    for name, X, epsf in (('schoenfeld', SCHOENFELD_X, lambda P: SCHOENFELD_EPS),
                          ('dusart2010', DUSART_X, lambda P: 1.0 / (25 * math.log(P) ** 2))):
        ok = lambda P: tail_steps(P, lnRt, lnN, epsf(P)) * math.log(P) >= need * (1 + 1e-9)
        lo = max(X, Pthr)
        if ok(lo):
            T0 = lo
        else:
            hi = lo
            while not ok(hi) and hi < 10 ** 12:
                hi *= 2
            if not ok(hi):
                T0 = None
            else:
                while hi - lo > 1:
                    mid = (lo + hi) // 2
                    lo, hi = (lo, mid) if ok(mid) else (mid, hi)
                T0 = hi
        res[name] = {'T0': T0}
        if T0 is not None:
            c = tail_steps(T0, lnRt, lnN, epsf(T0))
            res[name].update({'steps_at_T0': c, 'theta_lower_at_T0': c * math.log(T0)})
    # Only Schoenfeld (1976) is used; the Dusart (2010) threshold is recorded for information.
    T0 = res['schoenfeld']['T0']
    assert T0 is not None, f"Schoenfeld's theorem does not cover k={k}, D={D}"
    res['T0_used'] = T0
    res['theorem_used'] = 'schoenfeld'
    # sieve region: primes P in [Pthr, T0)
    lo = np.searchsorted(primes, Pthr, side='left')
    hi = np.searchsorted(primes, T0, side='left')
    Ps = primes[lo:hi].astype(np.float64)
    survivors = []
    if hi > lo:
        Z = Ps * np.exp(lnRt * np.log(Ps) / lnN) * (1 - 1e-12)
        assert Z[-1] < primes[-1], "sieve too small"
        idx = np.searchsorted(primes, Z, side='right') - 1     # largest prime <= Z
        th = theta[idx] - theta[np.arange(lo, hi) - 1]         # sum ln p over primes in [P, Z]
        # margin 0.01 exceeds the worst-case rounding error of the float64 prefix sums (< 1e-3 here)
        surv = np.nonzero(th < need + 0.01)[0]
        survivors = primes[lo + surv]
    # every P < Pthr is allowed (Case B of the lemma); bound them by Pthr - 1
    if hi > lo:
        assert primes[-1] > T0, "sieve does not cover the thin region"
    P_top = int(max([Pthr - 1] + [int(x) for x in survivors]))
    res.update({'Pthr': Pthr, 'n_thin_tested': int(hi - lo), 'n_thin_survivors': int(len(survivors)),
                'max_thin_survivor': int(survivors[-1]) if len(survivors) else None,
                'P_top': P_top, 'n1': pr['n1'], 'A': max(pr['n1'], P_top)})
    return res

if __name__ == "__main__":
    K = int(sys.argv[1]); D = int(sys.argv[2]); S = int(sys.argv[3])
    primes = sieve(S)
    theta = np.concatenate([np.cumsum(np.log(primes.astype(np.float64)))])
    theta = np.concatenate([theta, [0.0]])  # theta[-1] = 0 sentinel for index -1
    out = []
    for k in range(2, K + 1):
        r = analyse(k, D, primes, theta)
        out.append(r)
        print(json.dumps({x: r[x] for x in ('k', 'Pthr', 'T0_used', 'n_thin_tested', 'n_thin_survivors',
                                            'max_thin_survivor', 'P_top', 'A')}),
              'T0 schoenfeld', r['schoenfeld']['T0'], 'T0 dusart', r['dusart2010']['T0'])
    json.dump(out, open(sys.argv[4], 'w'), indent=1)
