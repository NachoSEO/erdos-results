#!/usr/bin/env python3
"""Independent verifier for the Erdős #33 square-completion witnesses in data/witnesses.json.

Definitions (as in submissions m2y7b4 and e2vqs1 on erdosproblemaday.com):
  q(N) = min |D| over D ⊆ [0, N] with [0, N] ⊆ D + {m^2 : m >= 0};
  a(k) = max { N : q(N) <= k }.
A set D of k distinct integers in [0, N] whose square-translates cover [0, N] proves q(N) <= k,
hence a(k) >= N.

For every witness this script checks, from the definition and with integers only:
  1. D consists of exactly k distinct integers, all in [0, N];
  2. every n in [0, N] equals d + m^2 for some d in D and integer m >= 0;
  3. N + 1 is not covered (the stated N is the full reach of this particular set);
  4. the claimed bound beats the previous public record when the file says it does.
Standard library only. `python3 verify.py --self-test` runs negative controls that must fail.
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def covered_upto(D, limit):
    """Return the smallest n in [0, limit] not of the form d + m^2 (d in D), or None if none."""
    Dset = set(D)
    for n in range(limit + 1):
        ok = False
        m = 0
        while m * m <= n:
            if (n - m * m) in Dset:
                ok = True
                break
            m += 1
        if not ok:
            return n
    return None


def reach_by_sieve(D):
    """Second, independent method: mark every d + m^2 and return the first unmarked integer."""
    lim = 4 * (max(D) + 2) + 10
    mark = bytearray(lim + 1)
    for d in set(D):
        m = 0
        while d + m * m <= lim:
            mark[d + m * m] = 1
            m += 1
    return mark.index(0) if 0 in mark else lim + 1


def check_one(k, N, D, prior=None, claims_improvement=False):
    errs = []
    if any((not isinstance(d, int)) or isinstance(d, bool) for d in D):
        errs.append("non-integer entry")
        return errs
    if len(D) != k:
        errs.append(f"list has {len(D)} entries, expected {k}")
    if len(set(D)) != len(D):
        errs.append("repeated entries")
    if any(d < 0 or d > N for d in D):
        errs.append("entry outside [0, N]")
    hole = covered_upto(D, N)
    if hole is not None:
        errs.append(f"{hole} is not covered")
    if covered_upto(D, N + 1) is None:
        errs.append(f"N + 1 = {N + 1} is also covered (stated N is not the reach)")
    if D and reach_by_sieve(D) != N + 1:
        errs.append(f"sieve check: first uncovered integer is {reach_by_sieve(D)}, not N + 1 = {N + 1}")
    if claims_improvement and (prior is None or N <= prior):
        errs.append(f"claimed improvement over prior {prior} does not hold")
    return errs


def load():
    with open(os.path.join(HERE, "data", "witnesses.json")) as f:
        return json.load(f)


def run(data, quiet=False):
    bad = 0
    for row in data["witnesses"]:
        k, N, D = row["k"], row["N"], row["D"]
        errs = check_one(k, N, D, row.get("prior_record"), row.get("status") == "improved")
        if errs:
            bad += 1
            print(f"FAIL k={k} N={N}: " + "; ".join(errs))
        elif not quiet:
            p = row.get("prior_record")
            tag = {"improved": f"improves prior {p}", "new": "no prior witness"}.get(row.get("status"), "")
            print(f"ok   k={k:3d}  a(k) >= {N:5d}  k/sqrt(N) = {k / math.sqrt(N):.4f}  {tag}")
    return bad


def self_test(data):
    """Each control corrupts one witness; the checker must reject every one of them."""
    rows = data["witnesses"]
    r = next(x for x in rows if x["status"] == "new")
    k, N, D = r["k"], r["N"], list(r["D"])
    controls = []
    # (a) drop the largest offset and replace it by a duplicate of 0 -> not k distinct / a hole
    controls.append(("duplicate entry", k, N, sorted(D)[:-1] + [0], None, False))
    # (b) remove one offset (k - 1 entries)
    controls.append(("k-1 entries", k, N, sorted(D)[1:], None, False))
    # (c) every single-offset change to the largest offset + 1 must leave a hole or move the reach
    big = max(D)
    controls.append(("largest offset shifted by +1", k, N, [d if d != big else big + 1 for d in D], None, False))
    # (d) claim one more than the true reach
    controls.append(("claimed N + 1", k, N + 1, D, None, False))
    # (e) claim one less than the reach (N is then not the reach)
    controls.append(("claimed N - 1", k, N - 1, D, None, False))
    # (f) entry above N
    controls.append(("entry above N", k, N, sorted(D)[:-1] + [N + 5], None, False))
    # (g) an improvement claim that does not beat the prior record
    imp = next((x for x in rows if x["status"] == "improved"), None)
    if imp:
        controls.append(("false improvement", imp["k"], imp["N"], imp["D"], imp["N"], True))
    failed_to_reject = 0
    for name, kk, NN, DD, prior, claim in controls:
        errs = check_one(kk, NN, DD, prior, claim)
        print(f"control {name:32s} -> {'rejected: ' + errs[0] if errs else 'ACCEPTED (bad)'}")
        if not errs:
            failed_to_reject += 1
    # (h) brute force: exact a(1..6) by exhaustive search must match the known 1, 4, 6, 11, 14, 20
    from itertools import combinations
    exact = []
    for kk in range(1, 7):
        best = -1
        for NN in range(0, 30):
            # |D| <= kk; 0 must be in D (0 = d + m^2 forces d = 0)
            if any(covered_upto((0,) + c, NN) is None for c in combinations(range(1, NN + 1), min(kk - 1, NN))):
                best = NN
            else:
                break
        exact.append(best)
    print("brute force a(1..6) =", exact)
    if exact != [1, 4, 6, 11, 14, 20]:
        failed_to_reject += 1
    # (i) leave-one-out on the largest witness: removing any offset must leave a hole <= N
    big_row = max(rows, key=lambda x: x["k"])
    loo_bad = sum(1 for i in range(len(big_row["D"])) if covered_upto(big_row["D"][:i] + big_row["D"][i + 1:], big_row["N"]) is None)
    print(f"leave-one-out on k={big_row['k']}: {loo_bad} of {big_row['k']} removals still cover [0, {big_row['N']}]")
    if loo_bad:
        failed_to_reject += 1
    return failed_to_reject


if __name__ == "__main__":
    data = load()
    if "--self-test" in sys.argv:
        n = self_test(data)
        print("SELF-TEST", "PASS" if n == 0 else f"FAIL ({n})")
        sys.exit(1 if n else 0)
    bad = run(data)
    rows = data["witnesses"]
    print(f"{len(rows) - bad} of {len(rows)} witnesses verified")
    sys.exit(1 if bad else 0)
