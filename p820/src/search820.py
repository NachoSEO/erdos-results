"""Search for H(n) (Erdos problem 820) with certificates.

H(n) = least l such that some k with 2 <= k < l has gcd(k^n - 1, l^n - 1) = 1.
k(n) = least such k for l = H(n).

Method (see README):
  * Fermat: every prime p with (p - 1) | n divides k or l, so P(n) = prod of those p divides k*l.
  * Candidate pairs (P | k*l, 2 <= k < l) are listed in increasing (l, k) order:
      - small P: plain loop over l > isqrt(P), k over the multiples of P / gcd(l, P);
      - large P: l = u*B with B | P, B = gcd(l, P), gcd(u, P/B) = 1, u*B^2 > P, k = t*P/B,
        in consecutive windows of l; divisors B of P in a window are found by meet in the middle
        (float logs only pre-select; every selected divisor is re-checked with exact integers).
  * Each candidate pair is discarded by a witness q (k^n = l^n = 1 mod q) taken from a list of
    primes q = i*d + 1, d | n, or, failing that, by the exact gcd (GMP).  The first pair whose exact
    gcd is 1 gives H(n), k(n).

Output line per n:  n H k witnesses(comma separated, or -)  npairs_excluded  ngcd_gt1
"""
import bisect
import math
import sys
import time

import numpy as np

from gmpgcd import gcd_is_one

SIEVE_LIMIT = 12_000_000
_sieve = None


def sieve():
    global _sieve
    if _sieve is None:
        s = np.ones(SIEVE_LIMIT + 1, dtype=bool)
        s[:2] = False
        for p in range(2, int(SIEVE_LIMIT ** 0.5) + 1):
            if s[p]:
                s[p * p::p] = False
        _sieve = s
    return _sieve


def is_prime_small(x: int) -> bool:
    if x <= SIEVE_LIMIT:
        return bool(sieve()[x])
    if x < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % p == 0:
            return x == p
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        y = pow(a, d, x)
        if y in (1, x - 1):
            continue
        for _ in range(s - 1):
            y = y * y % x
            if y == x - 1:
                break
        else:
            return False
    return True


def divisors(n: int):
    small, large = [], []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]


def fermat_primes(n: int):
    return sorted(d + 1 for d in divisors(n) if is_prime_small(d + 1))


def witness_primes(n: int, imax: int = 300):
    """Primes q not in P(n) with small index (q-1)/gcd(n, q-1), sorted by index then q."""
    seen = {}
    for d in divisors(n):
        for i in range(2, imax + 1):
            q = i * d + 1
            if q in seen:
                continue
            if not is_prime_small(q):
                continue
            g = math.gcd(n, q - 1)
            if g == q - 1:
                continue  # q is a Fermat prime for n
            seen[q] = ((q - 1) // g, g)
    items = sorted(seen.items(), key=lambda kv: (kv[1][0], kv[0]))
    return [(q, g) for q, (idx, g) in items]


class DivisorFinder:
    """Divisors of a squarefree P (given by its primes) in a range lo < B <= hi.

    Meet in the middle.  Each half is stored as an array of float logs indexed by subset bitmask;
    floats only pre-select (with a margin), and every selected divisor is rebuilt from its two
    bitmasks and re-checked with exact integers, so no divisor is lost or invented.
    """

    def __init__(self, primes):
        primes = sorted(primes)
        self.h1 = primes[0::2]
        self.h2 = primes[1::2]
        l1 = self._logs(self.h1)
        self.order1 = np.argsort(l1, kind="stable")
        self.log1 = l1[self.order1]
        self.log2 = self._logs(self.h2)

    @staticmethod
    def _logs(ps):
        arr = np.zeros(1)
        for p in ps:
            arr = np.concatenate([arr, arr + math.log(p)])
        return arr

    @staticmethod
    def _product(ps, mask):
        x = 1
        j = 0
        while mask:
            if mask & 1:
                x *= ps[j]
            mask >>= 1
            j += 1
        return x

    def in_range(self, lo: int, hi: int):
        """All divisors B with lo < B <= hi (exact)."""
        if hi <= lo:
            return []
        eps = 1e-9
        llo = math.log(lo) if lo > 0 else -1e18
        lhi = math.log(hi)
        left = np.searchsorted(self.log1, llo - self.log2 - eps, side="left")
        right = np.searchsorted(self.log1, lhi - self.log2 + eps, side="right")
        idx = np.nonzero(right > left)[0]
        out = []
        for j in idx:
            b = self._product(self.h2, int(j))
            for i in range(left[j], right[j]):
                x = self._product(self.h1, int(self.order1[i])) * b
                if lo < x <= hi:
                    out.append(x)
        return out


def candidate_pairs_small(P: int):
    """Yield candidate pairs (l, k) in increasing order, plain loop (small P)."""
    l = math.isqrt(P) + 1
    while True:
        A = P // math.gcd(l, P)
        k = A
        while k < l:
            if k >= 2:
                yield (l, k)
            k += A
        l += 1


def candidate_pairs_large(P: int, primes):
    """Yield candidate pairs (l, k) in increasing order by windows (large P)."""
    finder = DivisorFinder(primes)
    root = math.isqrt(P)
    L_lo = root  # every candidate has l > isqrt(P)
    width = max(1, root >> 40)
    while True:
        L_hi = L_lo + width
        window = []
        U = (L_hi * L_hi - 1) // P  # u*P < L_hi^2
        for u in range(1, U + 1):
            lo = max(L_lo // u, math.isqrt(P // u) - 1)
            hi = L_hi // u
            for B in finder.in_range(lo, hi):
                l = u * B
                if not (L_lo < l <= L_hi):
                    continue
                if u * B * B <= P:
                    continue
                A = P // B
                if math.gcd(u, A) != 1:
                    continue
                k = A
                while k < l:
                    if k >= 2:
                        window.append((l, k))
                    k += A
        window.sort()
        for pair in window:
            yield pair
        L_lo = L_hi
        width *= 2


def find_witness(n, k, l, wlist):
    for q, g in wlist:
        if pow(k % q, g, q) == 1 and pow(l % q, g, q) == 1:
            return q
    return None


def exact_gcd_value(n, k, l):
    return math.gcd(k ** n - 1, l ** n - 1)


def solve(n: int, small_threshold: int = 10 ** 9):
    primes = fermat_primes(n)
    P = math.prod(primes)
    wlist = witness_primes(n)
    gen = candidate_pairs_small(P) if P < small_threshold else candidate_pairs_large(P, primes)
    used = set()
    excluded = 0
    ngcd = 0
    for l, k in gen:
        q = find_witness(n, k, l, wlist)
        if q is not None:
            used.add(q)
            excluded += 1
            continue
        if gcd_is_one(n, k, l):
            return l, k, sorted(used), excluded, ngcd, len(primes)
        # gcd > 1 without a listed witness: record the gcd itself (or a small factor of it)
        g = exact_gcd_value(n, k, l)
        assert g > 1
        w = g
        for p in range(2, 10 ** 6):
            if w % p == 0 and is_prime_small(p):
                w = p
                break
        assert pow(k, n, w) == 1 and pow(l, n, w) == 1
        used.add(w)
        wlist = [(w, n)] + wlist
        excluded += 1
        ngcd += 1


def main():
    a, b = int(sys.argv[1]), int(sys.argv[2])
    step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    offsets = {int(x) for x in sys.argv[4].split(",")} if len(sys.argv) > 4 else {0}
    out = sys.stdout
    for n in range(a, b + 1):
        if n % step not in offsets:
            continue
        t0 = time.time()
        H, k, used, excl, ngcd, omega = solve(n)
        w = ",".join(map(str, used)) if used else "-"
        out.write(f"{n} {H} {k} {w} {excl} {ngcd} {omega} {time.time() - t0:.3f}\n")
        out.flush()


if __name__ == "__main__":
    main()
