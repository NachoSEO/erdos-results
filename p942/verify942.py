#!/usr/bin/env python3
"""Independent verifier for the Erdos #942 witness table (integer arithmetic only).

For every row (k, n, pairs) of data/witnesses.json it checks:
  * each pair (a, b) has a >= 1, b >= 2, and m = a^2 * b^3 satisfies n^2 < m < (n+1)^2;
  * the values m are pairwise distinct and there are at least k of them;
  * each m is powerful: for every prime p dividing m, p^2 divides m.  Here this is checked
    without factoring m: r = a*b satisfies r^2 | m and m | r^3, which forces every prime of m
    to appear with exponent >= 2 (if p^e || m with e = 1, then p | r, so p^2 | r^2 | m).
  * optional --exact: recomputes g(n) (all powerful numbers strictly between n^2 and (n+1)^2)
    for rows with an "exact" field, by a second method, and compares.
Run with --self-test to run negative controls (corrupted rows must be rejected).
"""
import json, sys, argparse, copy
from math import isqrt

def check_row(row):
    k = int(row["k"]); n = int(row["n"])
    lo, hi = n * n, (n + 1) * (n + 1)
    seen = set()
    for a, b in row["pairs"]:
        a = int(a); b = int(b)
        if a < 1 or b < 2:
            return False, f"bad pair ({a},{b})"
        m = a * a * b ** 3
        if not (lo < m < hi):
            return False, f"m = {a}^2*{b}^3 not strictly inside (n^2,(n+1)^2)"
        r = a * b
        if m % (r * r) != 0 or (r ** 3) % m != 0:
            return False, f"powerful test failed for ({a},{b})"
        if m in seen:
            return False, f"duplicate m from ({a},{b})"
        seen.add(m)
    if len(seen) < k:
        return False, f"only {len(seen)} distinct powerful numbers, need {k}"
    return True, f"{len(seen)} distinct powerful numbers in ({n}^2, ({n}+1)^2)"

def icbrt(x):
    r = 1 << ((x.bit_length() + 2) // 3)
    while True:  # Newton from above
        s = (2 * r + x // (r * r)) // 3
        if s >= r:
            break
        r = s
    while r ** 3 > x:
        r -= 1
    while (r + 1) ** 3 <= x:
        r += 1
    return r

def squarefree(b):
    d = 2
    while d * d <= b:
        if b % (d * d) == 0:
            return False
        d += 1
    return True

def exact_count(n):
    """g(n) by a second method: every powerful m is uniquely a^2 b^3 with b squarefree; b = 1
    gives squares, none of which lies strictly between n^2 and (n+1)^2.  For b <= C take the
    largest a with a^2 b^3 < (n+1)^2; for b > C we have a < (n+1)/C^1.5 and loop over a, taking
    the largest b with a^2 b^3 < (n+1)^2.  Each b gives at most one a (b^1.5 > 1), and each a
    at most one b, because the b-interval ((n^2/a^2)^(1/3), ((n+1)^2/a^2)^(1/3)) is shorter than 1."""
    lo, hi = n * n, (n + 1) ** 2
    C = max(8, int(float(n) ** 0.4))
    # sieve squarefree up to C
    sf = bytearray([1]) * (C + 1)
    d = 2
    while d * d <= C:
        for q in range(d * d, C + 1, d * d):
            sf[q] = 0
        d += 1
    cnt = 0
    for b in range(2, C + 1):
        if sf[b]:
            b3 = b ** 3
            a = isqrt((hi - 1) // b3)
            if a >= 1 and a * a * b3 > lo:
                cnt += 1
    amax = isqrt((hi - 1) // ((C + 1) ** 3))
    for a in range(1, amax + 1):
        a2 = a * a
        b = icbrt((hi - 1) // a2)
        if b > C and a2 * b ** 3 > lo:
            # the interval for b has length < 1 here, so b is the only candidate
            if squarefree(b):
                cnt += 1
    return cnt

def run(path, exact, quiet=False):
    rows = json.load(open(path))["rows"]
    ok_all = True
    for row in rows:
        ok, msg = check_row(row)
        line = f"k={row['k']:>3} n={row['n']}: {'OK ' if ok else 'FAIL'} {msg}"
        if ok and exact and "exact" in row:
            g = exact_count(int(row["n"]))
            good = (g == int(row["exact"]))
            line += f"; exact g(n) = {g} ({'matches' if good else 'MISMATCH with ' + str(row['exact'])})"
            ok = ok and good
        ok_all &= ok
        if not quiet:
            print(line)
    # monotone table: eta(k) <= n_k, and n_k should be the stated upper bound
    print("ALL ROWS VERIFIED" if ok_all else "VERIFICATION FAILED")
    return ok_all

def self_test(path):
    rows = json.load(open(path))["rows"]
    base = rows[0]
    assert check_row(base)[0], "base row should pass"
    tests = []
    r = copy.deepcopy(base); r["k"] = len(r["pairs"]) + 1; tests.append(("k larger than list", r))
    r = copy.deepcopy(base); r["pairs"].append(r["pairs"][0]); r["k"] = len(r["pairs"]); tests.append(("duplicate pair", r))
    r = copy.deepcopy(base); a, b = r["pairs"][0]; r["pairs"][0] = [str(int(a) + 1), b]; tests.append(("a+1 leaves interval", r))
    r = copy.deepcopy(base); r["n"] = str(int(r["n"]) + 1); tests.append(("n+1", r))
    r = copy.deepcopy(base); r["n"] = str(int(r["n"]) - 1); tests.append(("n-1", r))
    r = copy.deepcopy(base); r["pairs"][0] = ["1", 1]; tests.append(("b = 1", r))
    # the same m written as a second pair (a/8, 4b) when 8 | a: a^2 b^3 = (a/8)^2 (4b)^3
    for row0 in rows:
        hit8 = [(int(a), int(b)) for a, b in row0["pairs"] if int(a) % 8 == 0]
        if hit8:
            a, b = hit8[0]
            r = copy.deepcopy(row0); r["pairs"].append([str(a // 8), 4 * b]); r["k"] = len(r["pairs"])
            tests.append(("same m as (a/8, 4b)", r)); break
    fails = 0
    for name, row in tests:
        ok, msg = check_row(row)
        print(f"negative control '{name}': {'REJECTED (good)' if not ok else 'ACCEPTED (BAD)'} - {msg}")
        fails += ok
    # exact counter against known OEIS A119242 terms (least n with exactly j powerful numbers)
    known = {10: 180469424, 11: 472532614, 12: 78102676912, 8: 1511067, 9: 524827, 7: 17329}
    for j, n in known.items():
        g = exact_count(n)
        print(f"exact counter control: g({n}) = {g} (OEIS A119242 says {j})")
        fails += (g != j)
    # brute force agreement for small n
    pw = set()
    LIM = 3000
    for b in range(1, int((LIM + 1) ** (2 / 3)) + 2):
        for a in range(1, LIM + 2):
            m = a * a * b ** 3
            if m > (LIM + 1) ** 2:
                break
            pw.add(m)
    for n in range(1, LIM):
        bf = sum(1 for m in range(n * n + 1, (n + 1) ** 2) if m in pw)
        if bf != exact_count(n):
            print("brute force mismatch at", n); fails += 1; break
    print(f"brute-force agreement of exact counter for n < {LIM}: {'OK' if fails == 0 else 'see above'}")
    print("SELF-TEST PASSED" if fails == 0 else "SELF-TEST FAILED")
    return fails == 0

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/witnesses.json")
    ap.add_argument("--exact", action="store_true", help="also recompute exact g(n) where the row states it")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        sys.exit(0 if self_test(a.data) else 1)
    sys.exit(0 if run(a.data, a.exact) else 1)
