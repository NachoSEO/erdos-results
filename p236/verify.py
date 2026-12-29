#!/usr/bin/env python3
"""Independent verifier for the Erdos #236 witnesses in data/witnesses.json.

f(n) = #{k >= 0 : 2^k < n and n - 2^k is prime}  (the Formal Conjectures definition:
k ranges over 0..log2(n), and n - 2^k must be prime).

Two independent checks are made for every witness n.

(A) Proof check of the stored certificates (plain integer arithmetic only):
    - every k with 2^k < n has exactly one row;
    - a row marked prime carries a Pratt certificate for m = n - 2^k: for every prime q
      in its tree, a base a and the full factorisation of q - 1, with a^(q-1) = 1 and
      a^((q-1)/r) != 1 (mod q) for each prime r | q - 1 (Lucas' theorem); primes below
      1000 are checked by trial division;
    - a row marked composite carries a divisor 1 < d < m of m, or a Fermat witness a with
      a^(m-1) != 1 (mod m) (which proves m composite).
    The certified count must equal the claimed f(n) and exponent list.

(B) Recomputation from scratch, sharing no code with (A) or with the search programs:
    every m = n - 2^k is tested by a 13-base Miller-Rabin (bases 2..41) and by a
    Baillie-PSW test (base-2 strong test plus strong Lucas test, Selfridge parameters).
    The two must agree, and the set of k they accept must equal the certified one.
    (For m < 3.3e24 the 13-base test is deterministic; above that, (B) is a probable-prime
    cross-check and the proof is (A).)

Finally each witness is compared with the table PRIOR of previously published smallest
witnesses: a witness for a value f in PRIOR must be smaller than the published one, and
a value f above max(PRIOR) is reported as a new value of f.

Usage:
  python3 -I verify.py              # check data/witnesses.json
  python3 -I verify.py --self-test  # positive and negative controls
Only the Python standard library is used.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Smallest previously published n with f(n) = m, for m >= 26 (exact value m).
# 26..29: Iban Ameztoy, erdosproblemaday.com submission civ92i (27 Dec 2026).
# 30: lefttosolve2/open-math-agents, reductions/oeis-a109926.R1.lean (witness list).
# 31 and above: no published witness known to us.
PRIOR = {
    26: 35278857876405,
    27: 538882362440565,
    28: 2155537317637275,
    29: 1255080376649385,
    30: 178666110007698885,
}

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_prime_mr(n):
    """Deterministic Miller-Rabin, valid for n < 3.3e24."""
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _jacobi(a, n):
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _strong_lucas(n):
    # Selfridge method A: first D in 5, -7, 9, -11, ... with Jacobi(D/n) = -1
    D = 5
    while True:
        j = _jacobi(D, n)
        if j == -1:
            break
        if j == 0 and abs(D) != n:
            return False
        D = -D - 2 if D > 0 else -D + 2
        if D == 21 and math.isqrt(n) ** 2 == n:
            return False
    P, Q = 1, (1 - D) // 4
    d, s = n + 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # compute U_d, V_d, Q^d mod n by binary method
    U, V, Qk = 0, 2, 1  # U_0, V_0, Q^0
    inv2 = (n + 1) // 2
    for bit in bin(d)[2:]:
        # double: index m -> 2m
        U, V = U * V % n, (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if bit == '1':
            # add one: m -> m+1
            U, V = (P * U + V) * inv2 % n, (D * U + P * V) * inv2 % n
            Qk = Qk * Q % n
    if U == 0 or V == 0:
        return True
    for _ in range(s - 1):
        V = (V * V - 2 * Qk) % n
        Qk = Qk * Qk % n
        if V == 0:
            return True
    return False


def is_prime_bpsw(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(2, d, n)
    if not (x == 1 or x == n - 1):
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return _strong_lucas(n)


def exponents(n):
    """Return the sorted list of k with 2^k < n and n - 2^k prime; both tests must agree."""
    ks = []
    k = 0
    while (1 << k) < n:
        m = n - (1 << k)
        a, b = is_prime_mr(m), is_prime_bpsw(m)
        if a != b:
            raise AssertionError(f"primality tests disagree on {m}")
        if a:
            ks.append(k)
        k += 1
    return ks


def pratt_ok(q, book, depth=0):
    """Check that q is prime using the Pratt certificate book (primes < 1000: trial division)."""
    if q < 2:
        return False
    if q < 1000:
        return all(q % d for d in range(2, math.isqrt(q) + 1))
    entry = book.get(str(q))
    if entry is None or depth > 64:
        return False
    a, fac = entry
    prod = 1
    for r, e in fac:
        prod *= r ** e
    if prod != q - 1:
        return False
    if pow(a, q - 1, q) != 1:
        return False
    for r, _ in fac:
        if pow(a, (q - 1) // r, q) == 1:
            return False
        if not pratt_ok(r, book, depth + 1):
            return False
    return True


def certificate_errors(w):
    """Check the stored per-k certificates of witness w; return error strings."""
    n, errs = w["n"], []
    rows = w.get("rows")
    if rows is None:
        return [f"n={n}: no certificate rows"]
    expected_k = []
    k = 0
    while (1 << k) < n:
        expected_k.append(k)
        k += 1
    if [r["k"] for r in rows] != expected_k:
        return [f"n={n}: certificate rows do not cover k = 0..{expected_k[-1]} exactly"]
    primes = []
    for r in rows:
        m = n - (1 << r["k"])
        if r["prime"]:
            if not pratt_ok(m, w["pratt"]):
                errs.append(f"n={n}, k={r['k']}: Pratt certificate for {m} does not check")
            primes.append(r["k"])
        else:
            d, a = r.get("divisor"), r.get("fermat")
            if m < 2:
                if d is not None or a is not None:
                    errs.append(f"n={n}, k={r['k']}: unexpected compositeness data")
            elif d is not None:
                if not (isinstance(d, int) and 1 < d < m and m % d == 0):
                    errs.append(f"n={n}, k={r['k']}: {m} is not shown composite")
            elif a is not None:
                if not (isinstance(a, int) and 1 < a < m - 1 and pow(a, m - 1, m) != 1):
                    errs.append(f"n={n}, k={r['k']}: Fermat witness fails for {m}")
            else:
                errs.append(f"n={n}, k={r['k']}: no compositeness data")
    if primes != w["k"] or len(primes) != w["f"]:
        errs.append(f"n={n}: certified exponent list {len(primes)} differs from the claim")
    return errs


def check(witnesses, verbose=True, prior=PRIOR):
    """Return a list of error strings (empty if everything holds)."""
    errors = []
    for w in witnesses:
        n, f, ks = w["n"], w["f"], w["k"]
        errors += certificate_errors(w)
        got = exponents(n)
        if len(got) != f:
            errors.append(f"n={n}: claimed f={f}, recomputed {len(got)}")
        if got != ks:
            errors.append(f"n={n}: exponent list differs")
        if f in prior and not n < prior[f]:
            errors.append(f"n={n}: not smaller than the prior witness {prior[f]} for f={f}")
        if f > max(prior) and verbose:
            print(f"  f={f} exceeds every previously published value of f (max {max(prior)})")
        if verbose:
            status = "ok" if not errors else "see errors"
            print(f"n = {n}: f = {len(got)} (claimed {f}) {status}")
    return errors


def self_test():
    ok = True
    # positive controls: known values
    known = {2282745465: 20, 479434718685: 25, 35278857876405: 26, 178666110007698885: 30,
             15: 3, 21: 4, 4: 2, 3: 1, 1: 0, 2: 0}
    for n, f in known.items():
        if len(exponents(n)) != f:
            print(f"FAIL positive control f({n}) != {f}")
            ok = False
    # the two primality tests agree on a stretch of integers and on Carmichael numbers
    for m in list(range(2, 20000)) + [561, 1105, 1729, 2465, 2821, 6601, 8911, 3215031751,
                                      2152302898747, 3474749660383, 341550071728321,
                                      3825123056546413051]:
        if is_prime_mr(m) != is_prime_bpsw(m):
            print(f"FAIL tests disagree at {m}")
            ok = False
    if is_prime_mr(3825123056546413051) or is_prime_bpsw(3825123056546413051):
        print("FAIL strong pseudoprime to bases 2..23 accepted")
        ok = False
    # negative controls on the real data
    data = load()
    w0 = data["witnesses"][0]
    bad = [
        ("f off by one", [dict(w0, f=w0["f"] + 1)]),
        ("n shifted by 2", [dict(w0, n=w0["n"] + 2)]),
        ("exponent list altered", [dict(w0, k=w0["k"][:-1] + [w0["k"][-1] + 1])]),
    ]
    # certificate tampering
    import copy

    def tampered(fn):
        wt = copy.deepcopy(w0)
        fn(wt)
        return [wt]

    def pratt_base_one(wt):
        q = max(wt["pratt"], key=int)
        wt["pratt"][q][0] = 1

    def pratt_factor_dropped(wt):
        q = max(wt["pratt"], key=int)
        wt["pratt"][q][1] = wt["pratt"][q][1][1:]

    def first(wt, key):
        return next(i for i, r in enumerate(wt["rows"]) if r.get(key))

    def divisor_one(wt):
        wt["rows"][first(wt, "divisor")]["divisor"] = 1

    def fermat_one(wt):
        wt["rows"][first(wt, "fermat")]["fermat"] = 1

    def composite_as_prime(wt):
        i = first(wt, "divisor")
        wt["rows"][i] = {"k": wt["rows"][i]["k"], "prime": True}
        wt["k"] = sorted(wt["k"] + [wt["rows"][i]["k"]])
        wt["f"] += 1

    def row_missing(wt):
        wt["rows"] = wt["rows"][:-1]

    bad += [
        ("Pratt base set to 1", tampered(pratt_base_one)),
        ("Pratt factorisation incomplete", tampered(pratt_factor_dropped)),
        ("composite divisor set to 1", tampered(divisor_one)),
        ("composite relabelled prime", tampered(composite_as_prime)),
        ("one exponent missing from certificate", tampered(row_missing)),
    ]
    if any(r.get("fermat") for r in w0["rows"]):
        bad.append(("Fermat witness set to 1", tampered(fermat_one)))
    # a published witness smaller than ours for the same f must make the check fail
    errs = check([w0], verbose=False, prior={**PRIOR, w0["f"]: w0["n"] - 2})
    print("negative control rejected as expected: smaller prior witness" if errs
          else "FAIL negative control accepted: smaller prior witness")
    ok = ok and bool(errs)
    for name, ws in bad:
        errs = check(ws, verbose=False)
        if errs:
            print(f"negative control rejected as expected: {name}")
        else:
            print(f"FAIL negative control accepted: {name}")
            ok = False
    print("SELF-TEST PASSED" if ok else "SELF-TEST FAILED")
    return ok


def load():
    with open(os.path.join(HERE, "data", "witnesses.json")) as fh:
        return json.load(fh)


def main():
    if "--self-test" in sys.argv:
        sys.exit(0 if self_test() else 1)
    data = load()
    errors = check(data["witnesses"])
    if errors:
        print("\n".join(errors))
        print("VERIFICATION FAILED")
        sys.exit(1)
    print(f"ALL {len(data['witnesses'])} WITNESSES VERIFIED")


if __name__ == "__main__":
    main()
