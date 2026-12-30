#!/usr/bin/env python3
"""Verifier for the Erdos #1204 upper bounds S(k) <= sum of an explicit admissible k-set.

Standard library only. Checks, for every row of data/bounds_269_371.json:
  1. the tuple has exactly k distinct non-negative integers, in increasing order;
  2. its sum and its largest element are the stated ones;
  3. it is admissible: for every prime p <= k it misses a residue class mod p
     (for p > k this is automatic, k elements cannot fill p classes; we also check every prime
     up to 2k + 50 explicitly);
  4. its sum is strictly below the best earlier bound in data/prior_best.tsv.
It also checks the control rows data/control_236_260.json against the exact values of
backlands420 (numbers quoted in data/exact_235_260.tsv), and a brute-force identity for small k.

Optional recomputation of the prior table from the original sources (--sources DIR, as filled by
fetch_sources.sh): fqj8p6 bounds at commits 5980c54 and 82cb013, prefixes of Sutherland's narrow tuples
(both orientations), and the greedy extension of every public admissible set (exact witnesses of backlands420
for k = 235..260 and of Uceda for k <= 234, the fqj8p6 tuples, the Sutherland tuples) followed by its k smallest
elements. Each public set is first checked to be admissible. Every prior_best.tsv value must be reproduced.

--self-test runs planted faults that must all be rejected, plus a clean control that must pass.
Exit code 0 only if everything passes.
"""
import argparse
import copy
import glob
import itertools
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


PRIMES = primes_upto(5000)


def check_row(row):
    """Return None if the row is a valid admissible k-set with the stated sum/diameter, else a reason."""
    k, tup = row["k"], row["tuple"]
    if not isinstance(tup, list) or len(tup) != k:
        return f"length {len(tup)} != k={k}"
    if any((not isinstance(x, int)) or x < 0 for x in tup):
        return "non-integer or negative element"
    if any(b <= a for a, b in zip(tup, tup[1:])):
        return "not strictly increasing (duplicate or unsorted)"
    if sum(tup) != row["sum"]:
        return f"sum {sum(tup)} != stated {row['sum']}"
    if "diameter" in row and tup[-1] != row["diameter"]:
        return f"max {tup[-1]} != stated diameter {row['diameter']}"
    for p in PRIMES:
        if p > 2 * k + 50:
            break
        if len({x % p for x in tup}) == p:
            return f"covers every residue class mod {p}"
    return None


def load_tsv(path):
    rows = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        rows.append(line.rstrip("\n").split("\t"))
    return rows


def admissible(t):
    k = len(t)
    return len(set(t)) == k and all(len({x % p for x in t}) < p for p in primes_upto(k))


def greedy_extension(seed, size):
    """Add, one at a time, the least non-negative integer not yet in the set whose addition keeps the set
    admissible, until it has `size` elements. If adding x fails once (it would fill every class mod some
    prime p already in play), it fails at every later step too, because classes only fill up and the set of
    primes in play only grows; so the scan for the next element can resume after the last element added."""
    ps = primes_upto(size + 1)
    count = {p: [0] * p for p in ps}
    used = {p: 0 for p in ps}
    members = set()
    out = []

    def add(x):
        members.add(x)
        out.append(x)
        for p in ps:
            if count[p][x % p] == 0:
                used[p] += 1
            count[p][x % p] += 1

    for x in sorted(seed):
        add(x)
    x = 0
    while len(out) < size:
        n = len(out) + 1
        blocked = x in members
        if not blocked:
            for p in ps:
                if p > n:
                    break
                if used[p] == p - 1 and count[p][x % p] == 0:
                    blocked = True
                    break
        if not blocked:
            add(x)
        x += 1
    return sorted(out)


def recompute_prior(src, kmin, kmax):
    sets = {}
    for f in ("bl_235_250.json", "bl_251_260.json"):
        for r in json.load(open(os.path.join(src, f))):
            sets[f"backlands {r['k']}"] = r["witness"]
    for line in open(os.path.join(src, "uceda_results.txt")):
        m = re.match(r"k=(\d+) sum=\d+ max=\d+ : (.*)", line)
        if m:
            sets[f"uceda {m.group(1)}"] = [int(v) for v in m.group(2).split()]
    D, D0 = {}, {}
    for tag, f, store in (("david5980c54", "david_5980c54.json", D), ("david82cb013", "david_82cb013.json", D0)):
        for r in json.load(open(os.path.join(src, f))):
            store[r["k"]] = r["sum"]
            sets[f"{tag} {r['k']}"] = r["tuple"]
    for f in glob.glob(os.path.join(src, "suth", "admissible_*.txt")):
        t = sorted(int(x) for x in open(f).read().split())
        sets[os.path.basename(f)] = [x - t[0] for x in t]
        sets[os.path.basename(f) + " reflected"] = sorted(t[-1] - x for x in t)
    bad = [n for n, t in sets.items() if not admissible(t)]
    if bad:
        print("public sets that are NOT admissible (ignored):", bad[:5])
    best = {k: min([v for v in (D.get(k), D0.get(k)) if v is not None], default=None) for k in range(kmin, kmax + 1)}
    for name, t in sets.items():
        if name in bad:
            continue
        E = sorted(t) if len(t) >= kmax else greedy_extension(t, kmax)
        for k in range(kmin, kmax + 1):
            v = sum(E[:k])
            if best[k] is None or v < best[k]:
                best[k] = v
    return best, len(sets)


def brute_S(k, limit):
    """exact S(k) by exhaustive search over k-subsets of [0, limit) containing 0."""
    ps = primes_upto(k)
    best = None
    for rest in itertools.combinations(range(1, limit), k - 1):
        s = (0,) + rest
        if best is not None and sum(s) >= best:
            continue
        if all(len({x % p for x in s}) < p for p in ps):
            best = sum(s)
    return best


def sieve_S(k, limit):
    """min over forbidden residue vectors (one class per prime p <= k) of the sum of the k smallest survivors."""
    ps = primes_upto(k)
    best = None
    for rs in itertools.product(*[range(p) for p in ps]):
        surv = [x for x in range(limit) if all(x % p != r for p, r in zip(ps, rs))][:k]
        if len(surv) == k and (best is None or sum(surv) < best):
            best = sum(surv)
    return best


def run_checks(bounds, prior, control, exact, verbose=True):
    ok = True
    # 1-3: every bound row
    bad = [(r["k"], check_row(r)) for r in bounds if check_row(r)]
    if bad:
        ok = False
        print("FAIL rows:", bad[:5])
    ks = [r["k"] for r in bounds]
    if ks != list(range(ks[0], ks[-1] + 1)):
        ok = False
        print("FAIL: k values are not a contiguous range")
    # 4: comparison with prior
    pr = {int(r[0]): int(r[1]) for r in prior}
    gains = []
    for r in bounds:
        if r["k"] not in pr:
            ok = False
            print("FAIL: no prior entry for k =", r["k"])
            continue
        g = pr[r["k"]] - r["sum"]
        gains.append((g, r["k"]))
        if g <= 0:
            ok = False
            print(f"FAIL: k={r['k']} bound {r['sum']} does not beat prior {pr[r['k']]}")
    # control rows: our own witnesses for k = 236..260 must be admissible and equal the exact values
    ex = {int(r[0]): int(r[1]) for r in exact}
    for r in control:
        why = check_row(r)
        if why or r["sum"] != ex[r["k"]]:
            ok = False
            print("FAIL control", r["k"], why, r["sum"], ex.get(r["k"]))
    if verbose and ok:
        print(f"OK {len(bounds)} admissible tuples, k = {ks[0]}..{ks[-1]}")
        print(f"OK every bound beats the prior best; improvement min {min(gains)} max {max(gains)}")
        print(f"OK {len(control)} control tuples (k = 236..260) are admissible and equal the exact values")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--sources")
    args = ap.parse_args()
    bounds = json.load(open(os.path.join(HERE, "data", "bounds_269_371.json")))
    prior = load_tsv(os.path.join(HERE, "data", "prior_best.tsv"))
    control = json.load(open(os.path.join(HERE, "data", "control_236_260.json")))
    exact = load_tsv(os.path.join(HERE, "data", "exact_235_260.tsv"))

    if args.self_test:
        failures = 0
        clean = run_checks(bounds, prior, control, exact, verbose=False)
        print("control (unmodified data) passes:", clean)
        failures += not clean
        row = next(r for r in bounds if r["k"] == 300)

        def planted(name, mutate, target="bounds"):
            nonlocal failures
            b, c, pr = copy.deepcopy(bounds), copy.deepcopy(control), copy.deepcopy(prior)
            mutate(b, c, pr)
            rejected = not run_checks(b, pr, c, exact, verbose=False)
            print(f"planted fault '{name}': {'rejected' if rejected else 'NOT REJECTED'}")
            failures += not rejected

        def cover3(b, c, pr):
            r = next(x for x in b if x["k"] == 300)
            t = r["tuple"]
            # find the residue class mod 3 that is missed and move one element into it
            miss = next(m for m in range(3) if all(x % 3 != m for x in t))
            new = next(x for x in range(1, 10 ** 6) if x % 3 == miss and x not in set(t))
            t[-1] = new
            t.sort()
            r["sum"] = sum(t)
            r["diameter"] = t[-1]

        def dup(b, c, pr):
            r = next(x for x in b if x["k"] == 300)
            r["tuple"][5] = r["tuple"][4]
            r["sum"] = sum(r["tuple"])

        def sum_off(b, c, pr):
            next(x for x in b if x["k"] == 350)["sum"] -= 1

        def short(b, c, pr):
            r = next(x for x in b if x["k"] == 370)
            r["tuple"].pop()
            r["sum"] = sum(r["tuple"])
            r["diameter"] = r["tuple"][-1]

        def no_gain(b, c, pr):
            r = next(x for x in b if x["k"] == 365)
            for row in pr:
                if int(row[0]) == 365:
                    row[1] = str(r["sum"])

        def cover_big_prime(b, c, pr):
            # make k=269 cover every class mod 2: replace 0 by 1 (all other elements even)
            r = next(x for x in b if x["k"] == 269)
            t = sorted(set(r["tuple"][1:]) | {1})
            r["tuple"] = t
            r["sum"] = sum(t)
            r["diameter"] = t[-1]

        def control_wrong(b, c, pr):
            r = next(x for x in c if x["k"] == 250)
            r["tuple"][-1] += 2
            r["sum"] = sum(r["tuple"])
            r["diameter"] = r["tuple"][-1]

        def gap_in_k(b, c, pr):
            b.pop(100)

        planted("one element moved into the missed class mod 3 (k=300)", cover3)
        planted("duplicate element (k=300)", dup)
        planted("stated sum one too small (k=350)", sum_off)
        planted("k-1 elements (k=370)", short)
        planted("bound equal to the prior (k=365)", no_gain)
        planted("both classes mod 2 hit (k=269)", cover_big_prime)
        planted("control tuple off the exact value (k=250)", control_wrong)
        planted("missing k in the range", gap_in_k)
        # brute-force identity on small k: exhaustive S(k) equals the sieve formulation
        for k, lim in ((3, 12), (4, 14), (5, 18), (6, 24)):
            a, s = brute_S(k, lim), sieve_S(k, lim)
            print(f"small k={k}: exhaustive S={a}, sieve formulation={s}", "OK" if a == s else "MISMATCH")
            failures += a != s
        print("SELF-TEST", "PASS" if failures == 0 else f"FAIL ({failures})")
        sys.exit(1 if failures else 0)

    ok = run_checks(bounds, prior, control, exact)
    # optional: recompute the prior table from the original sources
    if args.sources:
        ks = [int(r[0]) for r in prior]
        best, nsets = recompute_prior(args.sources, min(ks), max(ks))
        mism = [(int(r[0]), int(r[1]), best[int(r[0])]) for r in prior if best[int(r[0])] != int(r[1])]
        for m in mism[:10]:
            print("prior mismatch (k, table, recomputed):", m)
        print(f"prior table recomputed from {nsets} public sets:", "OK" if not mism else f"{len(mism)} MISMATCHES")
        ok = ok and not mism
    print("ALL CHECKS PASS" if ok else "CHECKS FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
