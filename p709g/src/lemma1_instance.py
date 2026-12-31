#!/usr/bin/env python3
"""End-to-end check of Lemma 1 on small Theorem 1 configurations (no appeal to Lemma 1).

For (Q, t, lam) it builds the integers m_d = T + h d (0 <= d < Q), h = product of primes <= Q-1,
T = 1 mod h large, an X with X = -h beta_d (mod m_d) by the CRT, and the block
B = (max_d (X + h beta_d - m_d), min_d (X + h beta_d + t m_d)).  It lists all multiples of all
m_d in B and checks: the m_d are pairwise coprime, the union of multiples has fewer than Q
elements (so no distinct multiples: Hall fails), and |B| >= t * max(m_d).  Hence the integer
multiplier t fails for this set of n = Q integers >= 2, i.e. f(Q) >= t+1 in the integer reading,
and f(Q) >= |B|/max(m_d) > t in the real reading.  Standard library only.
"""
from math import gcd


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def instance(Q, t, lam):
    beta = [((d * d + lam * d) % Q) - lam * d for d in range(Q)]
    h = 1
    for p in primes_upto(Q - 1):
        h *= p
    C = max(beta[d] - d for d in range(Q)) - min(beta[d] + t * d for d in range(Q))
    T = h * (C + t * (Q - 1)) + 2
    T += (1 - T) % h                        # T = 1 (mod h)
    m = [T + h * d for d in range(Q)]
    for i in range(Q):
        for k in range(i + 1, Q):
            assert gcd(m[i], m[k]) == 1
    # CRT: X = -h beta_d mod m_d
    X, mod = 0, 1
    for d in range(Q):
        r = (-h * beta[d]) % m[d]
        k = ((r - X) * pow(mod, -1, m[d])) % m[d]
        X += mod * k
        mod *= m[d]
    lo = max(X + h * beta[d] - m[d] for d in range(Q))     # a
    hi = min(X + h * beta[d] + t * m[d] for d in range(Q))  # b
    L = hi - lo - 1                                          # |B|
    M = max(m)
    mults = set()
    for d in range(Q):
        first = lo + 1 + ((-(lo + 1)) % m[d])
        x = first
        while x < hi:
            mults.add(x)
            x += m[d]
    assert all((X + h * beta[d]) % m[d] == 0 for d in range(Q))
    return len(mults), L, M


if __name__ == "__main__":
    for Q, t, lam in [(18, 2, 0), (72, 3, 1), (360, 4, 1)]:
        U, L, M = instance(Q, t, lam)
        ok = U < Q and L >= t * M
        print(f"Q={Q} t={t}: {Q} pairwise coprime moduli (max has {len(str(M))} digits), "
              f"block of {L} integers, L/M = {L/M:.6f} >= {t}: {L >= t*M}; "
              f"distinct multiples in block: {U} < {Q}: {U < Q}  -> {'OK' if ok else 'FAIL'}")
        assert ok
    print("lemma1 instances OK")
