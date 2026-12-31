"""Small-case cross-check of the method (needs ortools for the certificate generator).

Usage: brute_cross_check.py [N_MIN] N_MAX   (default 11..42; README runs 11..42 and 43..44)
For N_MIN <= n <= N_MAX and every prime cutoff q <= 7:
  * decide by exhaustive search whether the primes in [q, n] cover {1..n};
  * run the certificate generator (search/gen_certs.py, depth <= 3) and check its output
    with verify.check_tree.
A certificate accepted by the verifier on a coverable instance would show that the method
is unsound; the test requires that this never happens, and that every non-coverable
instance that the generator closes is accepted. It also prints L(n) for these n, which can be
compared with the exact table of the erdosproblemaday.com working report (n = 11..70); the
README of that report quotes L(42) = 2, L(43) = 3, L(45) = 2, L(46) = 2, L(47) = 3.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "search"))
import verify
import gen_certs

N_MIN = int(sys.argv[1]) if len(sys.argv) > 2 else 11
N_MAX = int(sys.argv[-1]) if len(sys.argv) > 1 else 42


def coverable(n, q):
    primes = verify.primes_in(q, n)
    def rec(uncov, avail):
        if not uncov:
            return True
        # capacity prune: each remaining prime covers at most its best class
        cap = 0
        for p in avail:
            cls = {}
            for x in uncov:
                cls[x % p] = cls.get(x % p, 0) + 1
            cap += max(cls.values())
        if cap < len(uncov):
            return False
        x = min(uncov)
        for p in avail:
            a = x % p
            rest = frozenset(y for y in uncov if y % p != a)
            if rec(rest, [r for r in avail if r != p]):
                return True
        return False
    return rec(frozenset(range(1, n + 1)), primes)


bad = 0; closed = 0; open_ = 0
Ls = {}
for n in range(N_MIN, N_MAX + 1):
    L = None
    for q in [p for p in (2, 3, 5, 7) if p <= n]:
        c = coverable(n, q)
        if c:
            L = q
        primes_all = verify.primes_in(q, n)
        gen_certs.SKIP_ROOT = False; gen_certs.USE_MIRROR = True
        tree = gen_certs.build(n, primes_all, [], frozenset(), 3)
        if tree is not None:
            try:
                verify.check_tree(tree, n, q, {}, True)
                accepted = True
            except verify.Reject:
                accepted = False
            if c and accepted:
                print(f"UNSOUND: n={n} q={q} is coverable but a certificate was accepted"); bad += 1
            elif not c and not accepted:
                print(f"verifier rejected a generated certificate at n={n} q={q}"); bad += 1
            elif not c:
                closed += 1
        elif not c:
            open_ += 1
    Ls[n] = L
print("L(n) by exhaustive search:", " ".join(f"{n}:{L}" for n, L in Ls.items()))
print(f"non-coverable instances closed by a verified certificate: {closed}; not closed at depth 3: {open_}")
print("PASS" if bad == 0 else "FAIL")
sys.exit(1 if bad else 0)
