#!/usr/bin/env python3
"""Independent checker for the Erdős #688 table L(n) = 5 for 523 <= n <= N_END.

Standard library only, exact integer arithmetic, shares no code with search/.

L(n) is the largest prime q such that one residue class a_p for each prime q <= p <= n can be
chosen so that every integer 1 <= x <= n lies in some chosen class.

Lemma A (restriction). If n <= m and the primes in [q, n] equal the primes in [q, m], then a
covering of {1..m} by these primes is also a covering of {1..n}.
Lemma B (monotonicity in q). If primes in [q, n] cover {1..n}, so do primes in [q', n], q' <= q.
Lemma C (mirror). If (a_p) covers {1..n}, then ((n+1-a_p) mod p) covers {1..n} too
(x = a_p mod p  iff  n+1-x = n+1-a_p mod p, and x -> n+1-x permutes {1..n}).
Lemma D (leaf weights). If integers w(x) >= 0 on a set U and a set R of primes satisfy
sum_{p in R} max_a sum_{x in U, x = a mod p} w(x) < sum_{x in U} w(x), then no choice of one
class per prime of R covers U (a covering would give sum_x w(x) <= sum_p w(chosen class)).

Usage:  python3 verify.py            check everything, print the table, exit 0 on PASS
        python3 verify.py --self-test  also run negative controls (each must be rejected)
        python3 verify.py --table      also print, for each n, the certificate and covering used
"""
import json, os, sys, copy, gzip

HERE = os.path.dirname(os.path.abspath(__file__))
N_START = 523
SOURCES = {}


def is_prime(k):
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True


def primes_in(lo, hi):
    return [p for p in range(lo, hi + 1) if is_prime(p)]


class Reject(Exception):
    pass


def check_tree(node, n, q, fixed, root):
    """fixed: dict prime -> residue chosen on the path. Returns (#internal, #leaves)."""
    allp = primes_in(q, n)
    if "leaf" in node:
        covered = lambda x: any(x % p == a for p, a in fixed.items())
        w = {}
        for xs, wx in node["leaf"].items():
            x = int(xs)
            if not (isinstance(wx, int) and wx > 0):
                raise Reject(f"n={n}: non-positive or non-integer weight at {x}")
            if not (1 <= x <= n):
                raise Reject(f"n={n}: weight outside [1,n] at {x}")
            if covered(x):
                raise Reject(f"n={n}: weight on an already covered point {x} (path {fixed})")
            w[x] = wx
        total = sum(w.values())
        used = 0
        for p in allp:
            if p in fixed:
                continue
            cls = [0] * p
            for x, wx in w.items():
                cls[x % p] += wx
            used += max(cls)
        if not used < total:
            raise Reject(f"n={n}: leaf inequality fails ({used} >= {total}) at path {fixed}")
        return 0, 1
    p = node["branch"]
    if p not in allp or p in fixed:
        raise Reject(f"n={n}: branch on {p}, not an unused prime in [{q},{n}]")
    res = node["residues"]
    if len(set(res)) != len(res) or any(not (0 <= a < p) for a in res):
        raise Reject(f"n={n}: bad residue list at prime {p}")
    if len(node["children"]) != len(res):
        raise Reject(f"n={n}: {len(res)} residues but {len(node['children'])} children at {p}")
    if node.get("mirror"):
        if not root:
            raise Reject(f"n={n}: mirror reduction used below the root")
        missing = [a for a in range(p) if a not in res and (n + 1 - a) % p not in res]
    else:
        missing = [a for a in range(p) if a not in res]
    if missing:
        raise Reject(f"n={n}: residues {missing} of {p} not excluded")
    ni, nl = 1, 0
    for a, child in zip(res, node["children"]):
        f2 = dict(fixed); f2[p] = a
        ci, cl = check_tree(child, n, q, f2, False)
        ni += ci; nl += cl
    return ni, nl


def check_cover(c):
    n, q, P = c["n"], c["q"], c["max_prime"]
    res = {int(p): a for p, a in c["residues"].items()}
    if sorted(res) != primes_in(q, P):
        raise Reject(f"cover n={n}: moduli are not exactly the primes in [{q},{P}]")
    if P > n:
        raise Reject(f"cover n={n}: uses a prime above n")
    for p, a in res.items():
        if not (isinstance(a, int) and 0 <= a < p):
            raise Reject(f"cover n={n}: bad residue {a} mod {p}")
    miss = [x for x in range(1, n + 1) if all(x % p != a for p, a in res.items())]
    if miss:
        raise Reject(f"cover n={n}: points {miss[:5]} uncovered")


def run(certs, covers, quiet=False, cache=None, fill=False):
    """cache (self-test only): id of an unmodified certificate object -> its (#internal, #leaves),
    filled by the base run; each negative control then re-checks only the copy it corrupted."""
    excl = {}  # n -> q : primes in [q, n] cannot cover {1..n}
    for key, c in certs.items():
        n, q = c["n"], c["q"]
        if cache is not None and not fill and id(c) in cache:
            ni, nl = cache[id(c)]
        else:
            ni, nl = check_tree(c["tree"], n, q, {}, True)
            if fill:
                cache[id(c)] = (ni, nl)
        excl[n] = q
        if not quiet:
            print(f"  exclusion n={n:4d} q={q}: {ni} branch nodes, {nl} leaves  OK")
    cov = {}  # n -> (q, P)
    for key, c in covers.items():
        check_cover(c)
        cov[c["n"]] = (c["q"], c["max_prime"])
        if not quiet:
            print(f"  covering  n={c['n']:4d} q={c['q']} primes {c['q']}..{c['max_prime']}  OK")
    # deduce L(n) = 5 for n = N_START, N_START+1, ... as long as both halves are available
    n = N_START
    table = []
    while True:
        P = max(p for p in range(2, n + 1) if is_prime(p))
        # upper half: an exclusion at some n0 in [P, n] with q = 7 (Lemma A, then Lemma B)
        up = [n0 for n0, q in excl.items() if q == 7 and P <= n0 <= n]
        # lower half: a q = 5 covering of {1..m}, m >= n, using exactly the primes 5..P (Lemma A)
        lo = [m for m, (q, mp) in cov.items() if q == 5 and mp == P and m >= n]
        if not up or not lo:
            break
        table.append(n)
        SOURCES[n] = (min(up), min(lo), P)
        n += 1
    if not table:
        raise Reject("no n decided")
    return table


def load():
    certs = {}
    ddir = os.path.join(HERE, "data")
    for f in sorted(os.listdir(ddir)):
        if f.startswith("certs_q7_") and (f.endswith(".json") or f.endswith(".json.gz")):
            opener = gzip.open if f.endswith(".gz") else open
            with opener(os.path.join(ddir, f), "rt") as fh:
                data = json.load(fh)
            for k, v in data.items():
                certs[f + ":" + k] = v
    covers = json.load(open(os.path.join(HERE, "data", "covers_q5.json")))
    return certs, covers


def self_test(certs, covers):
    """Negative controls: each corrupted copy must be rejected (or must shrink the table)."""
    cache = {}
    base = run(certs, covers, quiet=True, cache=cache, fill=True)
    ok = True
    some_key = next(k for k, v in certs.items() if v["n"] == 523)
    deep_key = max(certs, key=lambda k: certs[k]["n"])

    def first_leaf(node):
        while "leaf" not in node:
            node = node["children"][0]
        return node

    def expect_reject(name, c2, v2):
        nonlocal ok
        try:
            t = run(c2, v2, quiet=True, cache=cache)
            if t == base:
                print(f"  CONTROL FAILED (accepted): {name}"); ok = False
            else:
                print(f"  control rejected (table shrinks to n <= {t[-1] if t else None}): {name}")
        except Reject as e:
            print(f"  control rejected: {name}: {e}")

    c2 = dict(certs); c2[some_key] = copy.deepcopy(certs[some_key]); c2[some_key]["tree"]["children"].pop(); c2[some_key]["tree"]["residues"].pop()
    expect_reject("drop the last child (residue) of the root at n=523", c2, covers)
    c2 = dict(certs); c2[some_key] = copy.deepcopy(certs[some_key]); c2[some_key]["tree"]["mirror"] = True; c2[some_key]["tree"]["residues"] = c2[some_key]["tree"]["residues"][:3]; c2[some_key]["tree"]["children"] = c2[some_key]["tree"]["children"][:3]
    expect_reject("mirror flag with only residues 0,1,2 of 7 at n=523", c2, covers)
    c2 = dict(certs); c2[some_key] = copy.deepcopy(certs[some_key]); lf = first_leaf(c2[some_key]["tree"])["leaf"]
    x0 = next(iter(lf)); lf[x0] += sum(lf.values())
    expect_reject("inflate one weight of one leaf at n=523", c2, covers)
    c2 = dict(certs); c2[some_key] = copy.deepcopy(certs[some_key]); lf = first_leaf(c2[some_key]["tree"])["leaf"]; lf["7"] = 1000
    expect_reject("put weight on the covered point 7 (class 0 mod 7) at n=523", c2, covers)
    c2 = dict(certs); c2[some_key] = copy.deepcopy(certs[some_key]); c2[some_key]["q"] = 5
    expect_reject("relabel the n=523 certificate as q=5 (the prime 5 joins every leaf)", c2, covers)
    c2 = dict(certs); c2[deep_key] = copy.deepcopy(certs[deep_key]); t = c2[deep_key]["tree"]
    sub = next(ch for ch in t["children"] if "branch" in ch)
    sub["children"].pop(); sub["residues"].pop()
    expect_reject(f"drop a grandchild in the deepest tree (n={certs[deep_key]['n']})", c2, covers)
    v2 = copy.deepcopy(covers); k = next(iter(v2)); r = v2[k]["residues"]; r["5"] = (r["5"] + 1) % 5
    expect_reject("change the class of 5 in one covering", certs, v2)
    v2 = copy.deepcopy(covers); k = next(iter(v2)); r = v2[k]["residues"]; r["3"] = 0
    expect_reject("add the prime 3 to one covering", certs, v2)
    v2 = copy.deepcopy(covers); k = next(iter(v2)); v2[k]["n"] += 1
    expect_reject("claim one covering for n+1 (point n+1 is unchecked)", certs, v2)
    return ok


def main():
    certs, covers = load()
    print("Checking exclusion certificates (q = 7) and coverings (q = 5):")
    table = run(certs, covers)
    print(f"RESULT: L(n) = 5 for every n with {table[0]} <= n <= {table[-1]} ({len(table)} values)")
    if "--table" in sys.argv:
        print("n  L(n)  exclusion(q=7) at n0  covering(q=5) of {1..m}  largest prime <= n")
        for n in table:
            n0, m, P = SOURCES[n]
            print(f"{n} 5 {n0} {m} {P}")
    status = 0
    if "--self-test" in sys.argv:
        print("Negative controls:")
        if not self_test(certs, covers):
            status = 1
    print("PASS" if status == 0 else "FAIL")
    sys.exit(status)


if __name__ == "__main__":
    try:
        main()
    except Reject as e:
        print("REJECTED:", e); print("FAIL"); sys.exit(1)
