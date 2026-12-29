#!/usr/bin/env python3
"""Independent verifier for the H(n) table of Erdos problem 820.

H(n) = least l such that some k with 2 <= k < l has gcd(k^n - 1, l^n - 1) = 1
(the definition `Erdos820.H` of Formal Conjectures).  k(n) = least such k for l = H(n).

For every line "n H k witnesses" of the table this program checks, with exact integer arithmetic:

  (1) 2 <= k < H and gcd(k^n - 1, H^n - 1) = 1                       [so H(n) <= H]
  (2) every pair (k', l') with 2 <= k' < l' that comes before (k, H) in the order
      (l' < H, or l' = H and k' < k) has a common divisor > 1 of k'^n - 1 and l'^n - 1:
        - if some prime p with (p - 1) | n divides neither k' nor l', then p divides both (Fermat);
        - all other pairs ("candidate pairs", P(n) | k' l') are listed exhaustively, by their
          product k' l' = m P(n), and each must be killed by a listed witness q > 1:
          k'^n = 1 and l'^n = 1 (mod q), checked by modular exponentiation.  Nothing about q
          (not even primality) is trusted.
      So H(n) = H and k(n) = k.
  (3) the table covers every n of the claimed range exactly once.
  (4) for n with H <= LITERAL_MAX, a lemma-free pass: every pair before (k, H) is killed by a
      prime p | P(n) or by a listed witness, checked directly, without the product enumeration.

This file shares no code with src/search820.py.  The enumeration is different (by the product
k' l' = m P instead of by gcd(l', P) and windows), divisors in a range are found with exact
integers only (no floating point), and primality of p in P(n) is decided by a deterministic
Miller-Rabin test.

Usage:
  python3 verify.py data/H820_1_50000.txt [--range A B] [--stride S --offset O]
  python3 verify.py --self-test
"""
import argparse
import bisect
import ctypes
import ctypes.util
import math
import os
import random
import sys
import time

LITERAL_MAX = 64

# ----------------------------------------------------------------- exact gcd (GMP, else Python)


class _Mpz(ctypes.Structure):
    _fields_ = [("alloc", ctypes.c_int), ("size", ctypes.c_int), ("d", ctypes.c_void_p)]


def _load_gmp():
    for path in (os.environ.get("GMP_LIB", ""), "/opt/homebrew/lib/libgmp.dylib",
                 "/usr/local/lib/libgmp.dylib", "/usr/lib/x86_64-linux-gnu/libgmp.so.10",
                 ctypes.util.find_library("gmp") or ""):
        if not path:
            continue
        try:
            return ctypes.CDLL(path)
        except OSError:
            continue
    return None


GMP = None if os.environ.get("VERIFY_PURE_PYTHON") else _load_gmp()


def coprime_powers(n: int, k: int, l: int) -> bool:
    """gcd(k^n - 1, l^n - 1) == 1, exactly."""
    if GMP is None:
        return math.gcd(k ** n - 1, l ** n - 1) == 1
    a, b = _Mpz(), _Mpz()
    ra, rb = ctypes.byref(a), ctypes.byref(b)
    GMP.__gmpz_init(ra)
    GMP.__gmpz_init(rb)
    try:
        GMP.__gmpz_set_str(ra, str(k).encode(), 10)
        GMP.__gmpz_set_str(rb, str(l).encode(), 10)
        GMP.__gmpz_pow_ui(ra, ra, ctypes.c_ulong(n))
        GMP.__gmpz_pow_ui(rb, rb, ctypes.c_ulong(n))
        GMP.__gmpz_sub_ui(ra, ra, ctypes.c_ulong(1))
        GMP.__gmpz_sub_ui(rb, rb, ctypes.c_ulong(1))
        GMP.__gmpz_gcd(ra, ra, rb)
        return GMP.__gmpz_cmp_ui(ra, ctypes.c_ulong(1)) == 0
    finally:
        GMP.__gmpz_clear(ra)
        GMP.__gmpz_clear(rb)


# ----------------------------------------------------------------- arithmetic helpers


def is_prime(x: int) -> bool:
    """Deterministic Miller-Rabin for x < 3.3e24 (bases up to 41)."""
    if x < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if x % p == 0:
            return x == p
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        y = pow(a, d, x)
        if y == 1 or y == x - 1:
            continue
        for _ in range(s - 1):
            y = y * y % x
            if y == x - 1:
                break
        else:
            return False
    return True


def factor_small(m: int):
    """Prime factorisation of a small integer by trial division, as {p: e}."""
    out = {}
    p = 2
    while p * p <= m:
        while m % p == 0:
            out[p] = out.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        out[m] = out.get(m, 0) + 1
    return out


def fermat_set(n: int):
    """Primes p with (p - 1) | n."""
    ps = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            for e in {d, n // d}:
                if is_prime(e + 1):
                    ps.append(e + 1)
        d += 1
    return sorted(set(ps))


def all_divisors(fac):
    divs = [1]
    for p, e in fac:
        divs = [x * p ** j for x in divs for j in range(e + 1)]
    return divs


def divisors_between(fac, lo: int, hi: int):
    """All divisors x of prod p^e with lo < x <= hi, exact integers only."""
    if hi <= lo:
        return []
    count = 1
    for _, e in fac:
        count *= e + 1
    if count <= 1 << 16:
        return sorted(x for x in all_divisors(fac) if lo < x <= hi)
    # meet in the middle: first half / second half of the prime list (by position)
    half = len(fac) // 2
    left = sorted(all_divisors(fac[:half]))
    right = all_divisors(fac[half:])
    out = []
    for b in right:
        # need a in left with lo < a*b <= hi  <=>  lo//b < a <= hi//b
        i = bisect.bisect_right(left, lo // b)
        j = bisect.bisect_right(left, hi // b)
        for a in left[i:j]:
            out.append(a * b)
    out.sort()
    return out


# ----------------------------------------------------------------- the checks


def killed(n: int, k: int, l: int, qs) -> bool:
    for q in qs:
        if q > 1 and pow(k, n, q) == 1 and pow(l, n, q) == 1:
            return True
    return False


def candidate_pairs_before(n: int, P: int, pset, H: int, K: int):
    """All (k', l') with 2 <= k' < l', P | k' l', and (l' < H or (l' == H and k' < K))."""
    M = (H * H - 1) // P
    for m in range(1, M + 1):
        fm = factor_small(m)
        fac = dict(fm)
        for p in pset:
            fac[p] = fac.get(p, 0) + 1
        fac = sorted(fac.items())
        N = m * P
        root = math.isqrt(N)
        for lp in divisors_between(fac, root, H):  # l' > isqrt(N) and l' <= H
            if lp * lp <= N:
                continue
            kp = N // lp
            if kp < 2:
                continue
            if lp < H or kp < K:
                yield kp, lp


def check_line(n: int, H: int, K: int, wit):
    """Return None if the line is certified, else a string describing the failure."""
    if not (2 <= K < H):
        return "need 2 <= k < H"
    pset = fermat_set(n)
    P = math.prod(pset)
    if not coprime_powers(n, K, H):
        return "gcd(k^n-1, H^n-1) != 1"
    npairs = 0
    for kp, lp in candidate_pairs_before(n, P, pset, H, K):
        npairs += 1
        if not killed(n, kp, lp, wit):
            return f"candidate pair (k', l') = ({kp}, {lp}) has no witness"
    if H <= LITERAL_MAX:
        qs = list(pset) + list(wit)
        for lp in range(3, H + 1):
            for kp in range(2, lp):
                if lp == H and kp >= K:
                    break
                if not killed(n, kp, lp, qs):
                    return f"literal pass: pair ({kp}, {lp}) has no witness"
    return None


def read_table(path):
    rows = {}
    with open(path) as fh:
        for line in fh:
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split()
            n, H, K = int(parts[0]), int(parts[1]), int(parts[2])
            wit = [] if parts[3] == "-" else [int(x) for x in parts[3].split(",")]
            if n in rows:
                raise SystemExit(f"FAIL: n = {n} appears twice")
            rows[n] = (H, K, wit)
    return rows


def verify_rows(rows, ns, verbose=True):
    bad = []
    t0 = time.time()
    for i, n in enumerate(ns):
        if n not in rows:
            bad.append((n, "missing"))
            continue
        H, K, wit = rows[n]
        err = check_line(n, H, K, wit)
        if err:
            bad.append((n, err))
        if verbose and (i + 1) % 5000 == 0:
            print(f"  ... {i + 1} values checked, {time.time() - t0:.0f} s", flush=True)
    return bad


# ----------------------------------------------------------------- self-test (negative controls)


def self_test():
    # Known values: H(1..10) = 3,3,3,6,3,18,3,6,3,12 (Formal Conjectures test `H_one_to_ten`).
    fc = {1: 3, 2: 3, 3: 3, 4: 6, 5: 3, 6: 18, 7: 3, 8: 6, 9: 3, 10: 12}
    # Build a small correct table by brute force from the definition (no lemma), n <= 40.
    rows = {}
    for n in range(1, 41):
        found = None
        l = 3
        while found is None:
            for k in range(2, l):
                if math.gcd(k ** n - 1, l ** n - 1) == 1:
                    found = (l, k)
                    break
            l += 1
        H, K = found
        wit = set()
        pset = fermat_set(n)
        for lp in range(3, H + 1):
            for kp in range(2, lp):
                if lp == H and kp >= K:
                    break
                if killed(n, kp, lp, pset):
                    continue
                g = math.gcd(kp ** n - 1, lp ** n - 1)
                q = min(p for p in factor_small(g))
                wit.add(q)
        rows[n] = (H, K, sorted(wit))
    for n, h in fc.items():
        assert rows[n][0] == h, ("brute force disagrees with Formal Conjectures", n)
    bad = verify_rows(rows, range(1, 41), verbose=False)
    assert not bad, ("correct table rejected", bad)
    print("self-test: brute-force table for n <= 40 accepted; H(1..10) match Formal Conjectures")

    controls = 0
    # (a) H too small: replace H(36) = 1406 by a smaller l with some k (not coprime)
    r = dict(rows)
    H, K, wit = r[36]
    r[36] = (H - 1, K, wit)
    assert verify_rows(r, [36], verbose=False), "control (a) not detected"
    controls += 1
    # (b) a larger coprime pair claimed as minimal: (k, l) = (2, 2^n - 1) is always coprime
    r = dict(rows)
    r[12] = (2 ** 12 - 1, 2, rows[12][2])
    assert verify_rows(r, [12], verbose=False), "control (b) not detected"
    controls += 1
    # (c) wrong k: some larger k with (k, H) coprime, here H - 1 when it works
    r = dict(rows)
    n, kbig = next((n, kb) for n in range(2, 41) for kb in range(rows[n][1] + 1, rows[n][0])
                   if math.gcd(kb ** n - 1, rows[n][0] ** n - 1) == 1)
    r[n] = (rows[n][0], kbig, rows[n][2])
    assert verify_rows(r, [n], verbose=False), "control (c) not detected"
    controls += 1
    # (d) a witness removed
    r = dict(rows)
    n = next(n for n in range(1, 41) if rows[n][2])
    r[n] = (rows[n][0], rows[n][1], rows[n][2][1:])
    assert verify_rows(r, [n], verbose=False), "control (d) not detected"
    controls += 1
    # (e) a missing line
    r = dict(rows)
    del r[17]
    assert verify_rows(r, range(1, 41), verbose=False), "control (e) not detected"
    controls += 1
    # (f) a fake witness (1 is never accepted; a random large integer kills nothing)
    r = dict(rows)
    n = next(n for n in range(1, 41) if rows[n][2])
    r[n] = (rows[n][0], rows[n][1], [1, 10 ** 30 + 7])
    assert verify_rows(r, [n], verbose=False), "control (f) not detected"
    controls += 1
    # (g) the product enumeration agrees with a direct listing of candidate pairs for n <= 40
    for n in range(1, 41):
        H, K, _ = rows[n]
        pset = fermat_set(n)
        P = math.prod(pset)
        a = sorted(candidate_pairs_before(n, P, pset, H, K))
        b = sorted((kp, lp) for lp in range(3, H + 1) for kp in range(2, lp)
                   if (lp < H or kp < K) and (kp * lp) % P == 0)
        assert a == b, ("enumeration mismatch", n)
    controls += 1
    print(f"self-test: {controls} negative controls / cross-checks behave as expected")
    print("SELF-TEST PASSED")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("table", nargs="?")
    ap.add_argument("--range", nargs=2, type=int, metavar=("A", "B"))
    ap.add_argument("--stride", type=int, default=1)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--sample", type=int, default=0, help="check a random sample of this size")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return
    rows = read_table(args.table)
    a, b = args.range if args.range else (min(rows), max(rows))
    ns = [n for n in range(a, b + 1) if (n - a) % args.stride == args.offset]
    if args.sample:
        ns = sorted(random.Random(args.sample).sample(ns, min(args.sample, len(ns))))
    print(f"checking {len(ns)} values of n in [{a}, {b}] "
          f"({'GMP' if GMP else 'pure Python'} gcd)", flush=True)
    t0 = time.time()
    bad = verify_rows(rows, ns)
    if bad:
        for n, err in bad[:20]:
            print(f"FAIL n = {n}: {err}")
        print(f"FAILED: {len(bad)} values")
        sys.exit(1)
    print(f"PASS: {len(ns)} values certified ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
