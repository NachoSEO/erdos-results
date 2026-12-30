#!/usr/bin/env python3
"""check.py -- consistency checks for the Erdos #1094 census (Python standard library only).

  python3 check.py                       check data/census_1e10.txt against data/verify_1e10.txt
  python3 check.py CENSUS VERIFY         check two given output files
  python3 check.py --self-test           negative controls: mutated outputs must be rejected

What it checks:
  1. The 14 Erdos-Lacampagne-Selfridge pairs are exceptional, recomputed here from
     the definition with exact integers (math.comb and trial division), and
     near-miss pairs are not.
  2. A census from the definition for n <= 400 (every pair, exact C(n,k)) finds
     exactly the 14 pairs.
  3. The two program outputs agree line by line on every bucket fingerprint
     (counts and 64-bit hashes of F_A, F_B, F13), on the number of candidate
     pairs of each case, and on the exception list, and that list is the 14 pairs.
"""
import math
import sys

KNOWN = {(7, 3), (13, 4), (14, 4), (23, 5), (44, 8), (46, 10), (47, 10), (47, 11),
         (62, 6), (74, 10), (94, 10), (95, 10), (241, 16), (284, 28)}


def least_prime_factor(x):
    if x % 2 == 0:
        return 2
    p = 3
    while p * p <= x:
        if x % p == 0:
            return p
        p += 2
    return x


def is_exceptional(n, k):
    """Definition: 1 <= k, 2k <= n, every prime factor of C(n,k) exceeds max(n//k, k)."""
    if not (1 <= k and 2 * k <= n):
        return False
    c = math.comb(n, k)
    bound = max(n // k, k)
    # every prime factor > bound  <=>  no integer d in [2, bound] divides c with d prime;
    # testing all d in [2, bound] is enough (a composite d dividing c has a prime factor <= bound dividing c)
    for d in range(2, bound + 1):
        if c % d == 0:
            return False
    return True


def parse(path):
    out = {"buckets": [], "exceptions": set(), "cand": None, "total": None, "range": None}
    with open(path) as fh:
        for line in fh:
            w = line.split()
            if not w:
                continue
            if w[0] == "bucket":
                out["buckets"].append(" ".join(w))
            elif w[0] == "exception":
                out["exceptions"].add((int(w[1]), int(w[2])))
            elif w[0] == "total":
                out["total"] = " ".join(w)
            elif w[0] == "iterations":            # census.c
                out["cand"] = (int(w[2]), int(w[4]))
            elif w[0] == "divisor":               # verify.c
                out["cand"] = (int(w[6]), int(w[10]))
            elif w[0] == "exceptions":
                out["nexc"] = int(w[1])
            elif line.startswith("#"):
                out["range"] = line.strip()
    return out


def compare(a, b):
    errs = []
    if not a["buckets"]:
        errs.append("no bucket lines")
    if a["buckets"] != b["buckets"]:
        n = sum(1 for x, y in zip(a["buckets"], b["buckets"]) if x != y)
        errs.append(f"bucket fingerprints differ ({n} lines, lengths {len(a['buckets'])}/{len(b['buckets'])})")
    if a["total"] != b["total"]:
        errs.append("totals differ")
    if a["cand"] != b["cand"]:
        errs.append(f"candidate counts differ: {a['cand']} vs {b['cand']}")
    if a["exceptions"] != b["exceptions"]:
        errs.append("exception lists differ")
    if a.get("nexc") != len(a["exceptions"]) or b.get("nexc") != len(b["exceptions"]):
        errs.append("exception count line does not match the listed exceptions")
    if a["exceptions"] != KNOWN:
        errs.append(f"exception list is not the 14 known pairs: extra {sorted(a['exceptions'] - KNOWN)}, "
                    f"missing {sorted(KNOWN - a['exceptions'])}")
    return errs


def definition_checks():
    ok = True
    for n, k in sorted(KNOWN):
        c = math.comb(n, k)
        lpf = least_prime_factor(c) if c < 10**12 else None
        if lpf is None:
            # find the least prime factor by trial division up to a modest bound
            p = 2
            while c % p:
                p += 1
            lpf = p
        good = is_exceptional(n, k)
        print(f"  ({n},{k}): max(n//k,k) = {max(n // k, k)}, least prime factor of C(n,k) = {lpf}, exceptional = {good}")
        ok &= good
    for n, k in [(284, 27), (285, 28), (241, 15), (241, 17), (62, 7), (63, 6), (100, 10), (48, 10), (2000000, 999983)]:
        if n > 10**4:
            # C(2000000, 999983) is huge; 2 divides it iff 999983 is not a submask of 2000000
            bad = (k & n) != k
            print(f"  near miss ({n},{k}): 2 divides C(n,k) = {bad}")
            ok &= bad
            continue
        e = is_exceptional(n, k)
        print(f"  near miss ({n},{k}): exceptional = {e}")
        ok &= not e
    found = {(n, k) for n in range(2, 401) for k in range(1, n // 2 + 1) if is_exceptional(n, k)}
    print(f"  definition census n <= 400: {len(found)} pairs, equal to the 14 known: {found == KNOWN}")
    ok &= found == KNOWN
    return ok


def self_test():
    import copy
    import random
    print("self-test: building a consistent pair of outputs and mutating it")
    base = {"buckets": [f"bucket {i} FA {i*7} {i*13:016x} FB {i} {i*5:016x} F13 {i*2} {i*3:016x}" for i in range(5)],
            "exceptions": set(KNOWN), "cand": (100, 50), "total": "total FA 1 0 FB 1 0 F13 1 0",
            "nexc": 14, "range": "#"}
    assert compare(base, copy.deepcopy(base)) == [], "identical outputs must pass"
    rng = random.Random(1094)
    mutants = []
    m = copy.deepcopy(base); m["buckets"][3] = m["buckets"][3].replace("FA 21", "FA 22"); mutants.append(("bucket count +1", m))
    m = copy.deepcopy(base); m["buckets"][2] = m["buckets"][2][:-1] + ("0" if m["buckets"][2][-1] != "0" else "1"); mutants.append(("hash digit", m))
    m = copy.deepcopy(base); m["exceptions"].discard((284, 28)); m["nexc"] = 13; mutants.append(("drop (284,28)", m))
    m = copy.deepcopy(base); m["exceptions"].add((285, 28)); m["nexc"] = 15; mutants.append(("add (285,28)", m))
    m = copy.deepcopy(base); m["cand"] = (101, 50); mutants.append(("candidate count", m))
    m = copy.deepcopy(base); m["buckets"].pop(); mutants.append(("missing bucket", m))
    m = copy.deepcopy(base); m["nexc"] = 15; mutants.append(("count line", m))
    ok = True
    for name, mut in mutants:
        side = rng.choice([0, 1])
        errs = compare(mut, base) if side == 0 else compare(base, mut)
        print(f"  mutant '{name}': rejected = {bool(errs)}")
        ok &= bool(errs)
    print("  definition: is_exceptional(285,28) =", is_exceptional(285, 28), "(must be False)")
    ok &= not is_exceptional(285, 28)
    print("SELF-TEST", "PASS" if ok else "FAIL")
    return ok


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        sys.exit(0 if self_test() else 1)
    ca = sys.argv[1] if len(sys.argv) > 2 else "data/census_1e10.txt"
    vb = sys.argv[2] if len(sys.argv) > 2 else "data/verify_1e10.txt"
    print("1-2. definition checks (exact integers)")
    ok = definition_checks()
    a, b = parse(ca), parse(vb)
    print(f"3. {ca}\n   {a['range']}\n   {vb}\n   {b['range']}")
    errs = compare(a, b)
    for e in errs:
        print("   ERROR:", e)
    print(f"   buckets compared: {len(a['buckets'])}; candidate pairs (case A, case B): {a['cand']}")
    print(f"   {a['total']}")
    print(f"   exceptions: {sorted(a['exceptions'])}")
    ok &= not errs
    print("CHECK", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
