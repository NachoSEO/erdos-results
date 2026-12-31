#!/usr/bin/env python3
"""Second, independently written checker (standard library, exact integers).

Different route from verify.py: primes by a sieve; each tree is flattened into its leaf paths;
completeness is checked by counting, for every internal node, that its children's residues
(closed under the root mirror a -> (n+1-a) mod p when the root uses it) give all p classes;
leaf inequalities are evaluated with arrays and slicing instead of per-point loops; the
coverings are checked by marking a boolean array. Then L(n) = 5 is deduced for each n.
"""
import json, os, sys, gzip

HERE = os.path.dirname(os.path.abspath(__file__))


def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i, b in enumerate(s) if b]


PR = sieve(2000)


def leaves(node, path):
    if "leaf" in node:
        yield path, node["leaf"]
        return
    for a, ch in zip(node["residues"], node["children"]):
        yield from leaves(ch, path + ((node["branch"], a),))


def complete(node, n, root=True):
    if "leaf" in node:
        return True
    p, res = node["branch"], set(node["residues"])
    if len(res) != len(node["residues"]):
        return False
    if node.get("mirror") and root:
        res = res | {(n + 1 - a) % p for a in res}
    elif node.get("mirror"):
        return False
    if res != set(range(p)) or len(node["children"]) != len(node["residues"]):
        return False
    return all(complete(ch, n, False) for ch in node["children"])


def check_exclusion(c):
    n, q = c["n"], c["q"]
    primes = [p for p in PR if q <= p <= n]
    if not complete(c["tree"], n):
        return False
    for path, lf in leaves(c["tree"], ()):
        ps = [p for p, _ in path]
        if len(set(ps)) != len(ps) or any(p not in primes for p in ps):
            return False
        w = [0] * (n + 1)
        for xs, v in lf.items():
            x = int(xs)
            if type(v) is not int or v <= 0 or not 1 <= x <= n or w[x]:
                return False
            w[x] = v
        for p, a in path:
            if any(w[a or p :: p]):  # a weight on a point that this path already covers
                return False
        rest = [p for p in primes if p not in ps]
        used = sum(max(sum(w[r or p :: p]) for r in range(p)) for p in rest)
        if not used < sum(w):
            return False
    return True


def check_cover(c):
    n, q, P = c["n"], c["q"], c["max_prime"]
    if sorted(int(p) for p in c["residues"]) != [p for p in PR if q <= p <= P] or P > n:
        return False
    hit = bytearray(n + 1)
    for ps, a in c["residues"].items():
        p = int(ps)
        if not 0 <= a < p:
            return False
        for x in range(a or p, n + 1, p):
            hit[x] = 1
    return all(hit[1:])


def main():
    ddir = os.path.join(HERE, "data")
    certs = []
    for f in sorted(os.listdir(ddir)):
        if f.startswith("certs_q7_") and (f.endswith(".json") or f.endswith(".json.gz")):
            with (gzip.open if f.endswith(".gz") else open)(os.path.join(ddir, f), "rt") as fh:
                certs += list(json.load(fh).values())
    covers = list(json.load(open(os.path.join(ddir, "covers_q5.json"))).values())
    excl = sorted(c["n"] for c in certs if c["q"] == 7 and check_exclusion(c))
    bad_e = len(certs) - len(excl)
    good_c = [(c["n"], c["max_prime"]) for c in covers if c["q"] == 5 and check_cover(c)]
    bad_c = len(covers) - len(good_c)
    decided = []
    for n in range(523, 2000):
        P = max(p for p in PR if p <= n)
        if any(P <= e <= n for e in excl) and any(mp == P and m >= n for m, mp in good_c):
            decided.append(n)
        else:
            break
    print(f"exclusions accepted: {len(excl)} (rejected {bad_e}); coverings accepted: {len(good_c)} (rejected {bad_c})")
    ok = bad_e == 0 and bad_c == 0 and decided
    if decided:
        print(f"L(n) = 5 for {decided[0]} <= n <= {decided[-1]}")
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
