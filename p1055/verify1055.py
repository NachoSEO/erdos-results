#!/usr/bin/env python3
"""Independent verifier for the Erdos #1055 class table (data/certificates.txt).

For every entry it checks, with exact integer arithmetic and without using the search
code:
  * the chain p_r + 1 = m_r * q_{r-1}, q_{r-1} + 1 = m_{r-1} * q_{r-2}, ..., down to a
    bottom prime b <= 10^14;
  * primality of every chain prime: the bottom prime with sympy.isprime (deterministic
    below 2^64), and every other prime N with a Lucas "N+1" certificate built on the
    already proven prime q, where N + 1 = m*q, m < q and (q-1)^2 > N (theorem of
    Morrison / Brillhart-Lehmer-Selfridge, see README);
  * the Erdos-Selfridge class, computed twice: (a) class(p) = 1 if p+1 is 3-smooth,
    else 1 + max class of the prime factors of p+1; (b) the literal recursion of
    Formal Conjectures' Erdos1055.IsOfClass, which must give exactly one class;
  * that the class equals the class stated for the entry.

Usage: python3 verify1055.py [certificates.txt]     (default data/certificates.txt)
       python3 verify1055.py --self-test            (negative and positive controls)
"""
import sys
from math import gcd, isqrt
from functools import lru_cache
from sympy import isprime, factorint, jacobi_symbol, primerange

BOTTOM_MAX = 10**14         # bottom primes are factored directly (deterministic test below 2^64)


# ---------------------------------------------------------------- Lucas N+1 test
def lucas_uv(P, Q, k, N):
    """(U_k, V_k) mod N for the Lucas sequences with parameters P, Q (N odd)."""
    D = P * P - 4 * Q
    inv2 = (N + 1) // 2
    U, V, Qk = 0, 2 % N, 1          # U_0, V_0, Q^0
    for bit in bin(k)[2:]:
        # double: index j -> 2j
        U, V = (U * V) % N, (V * V - 2 * Qk) % N
        Qk = (Qk * Qk) % N
        if bit == '1':
            # index 2j -> 2j+1
            U, V = ((P * U + V) * inv2) % N, ((D * U + P * V) * inv2) % N
            Qk = (Qk * Q) % N
    return U, V


def lucas_n_plus_1_proof(N, q):
    """True iff the N+1 certificate with the proven prime q | N+1 succeeds.
    Requires (q-1)^2 > N. Every prime p | N then satisfies p = +-1 mod q, so N is prime."""
    if N < 5 or N % 2 == 0 or (N + 1) % q != 0:
        return False
    if (q - 1) * (q - 1) <= N:
        return False
    Q = 1
    tried = 0
    for P in range(3, 100000):
        D = P * P - 4 * Q
        j = jacobi_symbol(D % N, N)
        if j == 0:
            if N > D:
                return False        # N shares a factor with D, so N is composite
            continue
        if j == 1:
            continue
        if gcd(N, 2 * Q * D) != 1:
            return False
        U, _ = lucas_uv(P, Q, N + 1, N)
        if U % N != 0:
            return False            # impossible for a prime N with (D/N) = -1
        U2, _ = lucas_uv(P, Q, (N + 1) // q, N)
        g = gcd(U2, N)
        if g == 1:
            return True             # the certificate: this P proves N prime
        if g != N:
            return False            # a proper factor of N
        tried += 1                  # N | U_{(N+1)/q}: this P says nothing, try the next one
        if tried >= 200:
            return False
    return False


# ---------------------------------------------------------------- classes
FACT = {}                           # p -> list of prime factors of p+1 (complete)


def prime_factors_of_succ(p):
    if p not in FACT:
        if p + 1 > 10**18:
            raise ValueError("no factorisation recorded for %d+1" % p)
        FACT[p] = sorted(factorint(p + 1).keys())
    return FACT[p]


@lru_cache(maxsize=None)
def cls(p):
    """Erdos-Selfridge class of the prime p (A005113 convention)."""
    fs = prime_factors_of_succ(p)
    if all(f in (2, 3) for f in fs):
        return 1
    return 1 + max(cls(f) for f in fs)


def fc_class_sets(primes, rmax):
    """For every prime p in `primes` (closed under prime factors of p+1 by this function),
    the set {r <= rmax : IsOfClass r p}, following Formal Conjectures' definition literally:
      IsOfClass 1 p      <-> primeFactors(p+1) subset {2,3}
      IsOfClass (n+1) p  <-> (forall m <= n, not IsOfClass m p)
                             and (forall f in pf(p+1), exists m <= n, IsOfClass m f)
                             and (exists f in pf(p+1), forall m <= n, IsOfClass m f -> m = n).
    The definition recurses on r, not on p (2+1 = 3 and 3+1 = 4 refer to each other), so
    the sets are filled in for r = 1, 2, ... over all primes at once."""
    todo, allp = list(primes), set()
    while todo:
        p = todo.pop()
        if p in allp:
            continue
        allp.add(p)
        todo.extend(prime_factors_of_succ(p))
    S = {p: set() for p in allp}
    for p in allp:
        if set(prime_factors_of_succ(p)) <= {2, 3}:
            S[p].add(1)
    for r in range(2, rmax + 1):
        n = r - 1
        new = []
        for p in allp:
            fs = prime_factors_of_succ(p)
            c1 = not any(m <= n for m in S[p])
            c2 = all(any(m <= n for m in S[f]) for f in fs)
            c3 = any(all(m == n for m in S[f] if m <= n) for f in fs)
            if c1 and c2 and c3:
                new.append(p)
        for p in new:          # membership at level r uses only levels <= r-1
            S[p].add(r)
    return S


# ---------------------------------------------------------------- certificates
def parse(path):
    entries, cur = [], None
    for line in open(path):
        t = line.split()
        if not t or t[0].startswith('#'):
            continue
        if t[0] == 'ENTRY':
            cur = (int(t[1]), int(t[2]), [])
            entries.append(cur)
        else:
            cur[2].append((int(t[0]), int(t[1]), int(t[2])))
    return entries


PROVEN = set()


def check_chain(r, p, chain, rmax):
    """Raise AssertionError on any failure; return the class found."""
    assert chain and chain[0][1] == p and chain[0][0] == r, "chain must start at the entry"
    nodes = list(reversed(chain))          # bottom first
    lev0, b, m0 = nodes[0]
    assert m0 == 0, "bottom node must be marked m = 0"
    assert b <= BOTTOM_MAX and isprime(b), "bottom node must be a prime <= 10^14"
    PROVEN.add(b)
    assert cls(b) == lev0, "bottom class %d != stated %d" % (cls(b), lev0)
    prev = b
    for (lev, v, m) in nodes[1:]:
        assert m >= 2 and v + 1 == m * prev, "v + 1 != m * parent at class %d" % lev
        assert m < prev, "multiplier must be smaller than the parent"
        assert prev in PROVEN
        if v not in PROVEN:
            ok = lucas_n_plus_1_proof(v, prev)
            if v < 2**64:
                ok = ok and isprime(v)
            assert ok, "primality certificate fails at class %d" % lev
            PROVEN.add(v)
        mf = sorted(factorint(m).keys())
        for f in mf:
            assert f < BOTTOM_MAX and isprime(f)
        FACT[v] = sorted(set(mf) | {prev})
        assert cls(v) == lev, "class %d != stated %d" % (cls(v), lev)
        prev = v
    return cls(p)


def fc_check(entries, rmax):
    S = fc_class_sets([p for (_, p, _) in entries], rmax)
    for (r, p, _) in entries:
        assert S[p] == {r}, "Formal Conjectures recursion gives %s for the class-%d entry" % (sorted(S[p]), r)
    return S


# ---------------------------------------------------------------- self-test
def self_test():
    print("self-test: Lucas N+1 test against sympy on all N = m*q - 1 with q < 3000, m even < q - 2")
    agree = rej = acc = 0
    for q in primerange(5, 3000):
        for m in range(2, q - 2, 2):
            N = m * q - 1
            if (q - 1) ** 2 <= N:
                continue
            a = lucas_n_plus_1_proof(N, q)
            assert a == isprime(N), (N, q)
            agree += 1
            acc += a
            rej += (not a)
    print("  %d cases agree (%d primes proved, %d composites rejected)" % (agree, acc, rej))
    # a certificate with a wrong q, or (q-1)^2 <= N, must not prove anything
    assert not lucas_n_plus_1_proof(13, 3)           # 3 does not divide 14
    assert not lucas_n_plus_1_proof(83, 7)           # 84 = 12*7 but (7-1)^2 <= 83
    print("  wrong-q and size-condition controls rejected")
    # classes: A005113 a(1..21) and the census minima
    a = [2, 13, 37, 73, 1021, 2917, 15013, 49681, 532801, 1065601, 8524807, 68198461, 545587687,
         1704961513, 23869461181, 288310406533, 1833174628057, 3666349256113, 65994286610033,
         764276710625653, 2111817171521053]
    S = fc_class_sets(a, 25)
    for i, p in enumerate(a, 1):
        assert cls(p) == i and S[p] == {i}, i
    print("  A005113 a(1..21): classes 1..21 by both recursions")
    # brute-force census to 10^6: least prime of each class equals A005113
    least = {}
    for p in primerange(2, 10**6):
        c = cls(p)
        least.setdefault(c, p)
    assert [least[c] for c in sorted(least)] == a[:len(least)], least
    print("  census to 10^6 gives least primes", [least[c] for c in sorted(least)])
    # tampered certificates
    import copy, os
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, 'data', 'certificates.txt')
    entries = parse(path)
    r, p, chain = entries[-1]
    rmax = r + 1
    bad = []
    t = copy.deepcopy(chain); t[0] = (t[0][0], t[0][1] + 2, t[0][2]); bad.append(('entry + 2', r, p + 2, t))
    t = copy.deepcopy(chain); t[0] = (t[0][0] + 1, t[0][1], t[0][2]); bad.append(('class label + 1', r + 1, p, t))
    t = copy.deepcopy(chain); t[0] = (t[0][0] - 1, t[0][1], t[0][2]); bad.append(('class label - 1', r - 1, p, t))
    t = copy.deepcopy(chain); t[3] = (t[3][0], t[3][1], t[3][2] + 2); bad.append(('multiplier changed', r, p, t))
    t = copy.deepcopy(chain); t[-1] = (t[-1][0], t[-1][1] + 2, 0); bad.append(('bottom changed', r, p, t))
    t = copy.deepcopy(chain); del t[2]; bad.append(('link removed', r, p, t))
    # a composite of the right shape: m*q - 1 composite with q the entry's parent
    q = chain[1][1]
    mm = 2
    while isprime(mm * q - 1) or not all(cls(f) < r for f in factorint(mm).keys()):
        mm += 2
    t = copy.deepcopy(chain); t[0] = (r, mm * q - 1, mm); bad.append(('composite m*q-1', r, mm * q - 1, t))
    for name, rr, pp, tt in bad:
        PROVEN.clear(); FACT.clear(); cls.cache_clear()
        try:
            check_chain(rr, pp, tt, rmax + 1)
            fc_check([(rr, pp, tt)], rmax + 1)
        except (AssertionError, ValueError) as e:
            print("  rejected as expected: %-20s (%s)" % (name, e))
            continue
        raise SystemExit("SELF-TEST FAILED: tampered certificate accepted: " + name)
    PROVEN.clear(); FACT.clear(); cls.cache_clear()
    check_chain(r, p, chain, rmax)
    fc_check([(r, p, chain)], rmax)
    print("  untampered entry of class %d accepted" % r)
    print("SELF-TEST PASSED")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--self-test':
        self_test()
        return
    import os
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'certificates.txt')
    entries = parse(path)
    rmax = max(r for r, _, _ in entries) + 1
    from math import log10
    for (r, p, chain) in entries:
        check_chain(r, p, chain, rmax)
        lg = log10(p) if p < 10**300 else len(str(p)) - 1
        print("class %3d  ok  %4d digits  log10 p = %8.4f  p^(1/r) = %.4f" % (r, len(str(p)), lg, 10 ** (lg / r)))
    S = fc_check(entries, rmax)
    print("Formal Conjectures IsOfClass recursion: every entry has exactly its stated class (%d primes involved)" % len(S))
    print("ALL %d ENTRIES VERIFIED (%d chain primes proved)" % (len(entries), len(PROVEN)))


if __name__ == '__main__':
    main()
