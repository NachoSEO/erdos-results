#!/usr/bin/env python3
"""Checker 1 for: m(k) >= c(k+3) for every k >= 31 (Erdős #1189, part (ii)).

Definitions. m(k): least largest element of an irreducible covering set of size k.
W(y): start from {2,...,y}; while some prime p dividing an element has fewer than p elements
divisible by p^e, where p^e (e >= 1) is the largest power of p dividing an element, delete those
elements. c(k): least y with y in W(y) and |W(y)| >= k (the counting bound, m(k) >= c(k)).

Proof checked here (see README):
 (1) every system in data/coverings.txt covers Z (checked on a full period);
 (2) no set D of at most 2 integers meets every one of these systems (transversal number >= 3);
 (3) all moduli used by the systems lie in W(80). By monotonicity (W(y) is the largest stable
     subset of {2..y}, so W(y) is contained in W(y') for y <= y') they lie in W(y) for all y >= 80;
 (4) hence, for k >= 31, every k-set S of W(y) with max S = y and |W(y)| <= k+2 contains one of the
     systems as a proper subset, so S is not irreducible; this gives m(k) >= c(k+3).
As data, the script computes W(y) for all y <= Y, confirms monotonicity and (3) numerically there,
recomputes c(k) and c(k+3) and compares them with data/bounds.csv (k <= 3613 at Y = 10000).

  python3 check_theorem.py [Y] [--self-test]
  (default Y = 10000, about 3 minutes; Y = 1200 takes 1 second)
"""
import sys, itertools, os
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
Y = int(ARGS[0]) if ARGS else 10000

def read_systems(path):
    out = []
    for line in open(path):
        if line.strip():
            out.append({int(a): int(b) for a, b in (t.split(":") for t in line.split())})
    return out

def covers(system):
    L = 1
    for n in system:
        L = L * n // gcd(L, n)
    hit = bytearray(L)
    for n, a in system.items():
        assert 1 < n and 0 <= a < n
        for t in range(a, L, n):
            hit[t] = 1
    return all(hit), L

def hitting_set_of_size_le_2(sets):
    M = sorted(set().union(*sets))
    for r in (1, 2):
        for D in itertools.combinations(M, r):
            if all(set(D) & s for s in sets):
                return D
    return None

def W_all(Ymax):
    spf = list(range(Ymax + 1))
    for i in range(2, int(Ymax ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, Ymax + 1, i):
                if spf[j] == j:
                    spf[j] = i
    F = [None, None]
    for n in range(2, Ymax + 1):
        f, m = {}, n
        while m > 1:
            p = spf[m]; e = 0
            while m % p == 0:
                m //= p; e += 1
            f[p] = e
        F.append(f)
    for y in range(2, Ymax + 1):
        alive = bytearray(y + 1)
        cnt = {}
        for n in range(2, y + 1):
            alive[n] = 1
            for p, e in F[n].items():
                d = cnt.setdefault(p, {}); d[e] = d.get(e, 0) + 1
        while True:
            for p in sorted(cnt):
                d = cnt[p]
                if d and d[max(d)] < p:
                    pe = p ** max(d)
                    for n in range(pe, y + 1, pe):
                        if alive[n]:
                            alive[n] = 0
                            for q, e in F[n].items():
                                cnt[q][e] -= 1
                                if not cnt[q][e]:
                                    del cnt[q][e]
                    break
            else:
                break
        yield y, alive

def main():
    systems = read_systems(os.path.join(HERE, "data", "coverings.txt"))
    for s in systems:
        ok, L = covers(s)
        assert ok, f"not a covering: {s}"
    M = sorted(set().union(*systems))
    print(f"(1) {len(systems)} covering systems verified on full periods; moduli used: {len(M)}, max {max(M)}")
    sets = [set(s) for s in systems]
    D = hitting_set_of_size_le_2(sets)
    assert D is None, f"{D} meets every system"
    print("(2) no set of 1 or 2 integers meets every system (transversal number >= 3)")
    assert max(len(s) for s in systems) <= 30
    rows = []
    prev = None
    for y, alive in W_all(Y):
        if y == 80:
            assert all(alive[m] for m in M), "a modulus is missing from W(80)"
            print(f"(3) all {len(M)} moduli lie in W(80) = {[n for n in range(2, 81) if alive[n]]}")
        if prev is not None:
            assert all(alive[n] for n in range(2, y) if prev[n]), f"W({y - 1}) is not inside W({y})"
        prev = alive
        if alive[y]:
            rows.append((y, sum(alive)))
            if y >= 80:
                assert all(alive[m] for m in M), f"a modulus is missing from W({y})"
    print(f"    data: W(y) for y <= {Y}: W(y-1) inside W(y) every time; {len(rows)} values y in W(y)")
    def c(k):
        return next((y for y, s in rows if s >= k), None)
    out = []
    k = 31
    while c(k + 3) is not None:
        out.append((k, c(k), c(k + 3)))
        k += 1
    # (4) for every y with c(k) <= y < c(k+3): y >= 80 because c(31) = 80, and |W(y)| <= k+2.
    assert c(31) == 80
    bpath = os.path.join(HERE, "data", "bounds.csv")
    stored = [tuple(map(int, l.split(","))) for l in open(bpath).read().split("\n")[1:] if l.strip()]
    n_cmp = min(len(stored), len(out))
    assert out[:n_cmp] == stored[:n_cmp], "bounds differ from data/bounds.csv"
    gains = [r for r in out if r[2] > r[1]]
    print(f"(4) m(k) >= c(k+3) for all k >= 31; tabulated for 31 <= k <= {out[-1][0]}: above the counting bound "
          f"c(k) for {len(gains)} of these k; matches data/bounds.csv on {n_cmp} rows")
    for k_, a, b in out[:30]:
        print(f"    k={k_}: counting bound c(k)={a}, new bound {b}")
    if "--self-test" in sys.argv:
        self_test(systems, M)
    print("ALL CHECKS PASSED")

def self_test(systems, M):
    """Negative controls: each must be detected."""
    n = 0
    bad = dict(systems[0]); m0 = min(bad); bad[m0] = (bad[m0] + 1) % m0
    assert not covers(bad)[0]; n += 1                       # one residue changed
    sets = [set(s) for s in systems]
    fewer = [s for s in sets if {2, 3} & s]                  # drop the systems avoiding both 2 and 3
    assert hitting_set_of_size_le_2(fewer) is not None; n += 1   # the transversal test must now fail
    # the method cannot give c(k+4): for k = 37 the candidate W(112) minus {2,3,4} contains no system
    w = next(alive for y, alive in W_all(112) if y == 112)
    S = {x for x in range(2, 113) if w[x]} - {2, 3, 4}
    assert len(S) == 37 and not any(s < S for s in sets); n += 1
    print(f"self-test: {n} negative controls detected")

if __name__ == "__main__":
    main()
