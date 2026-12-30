#!/usr/bin/env python3
"""Checker 2 (written separately from check_theorem.py, by the same agent).

Different implementations of each step (W(y): deletions for primes dividing some element, e >= 1):
 - coverings: every t in [0, lcm) is tested against every congruence t = a (mod n);
 - transversal: the pairs avoided by each system are collected from its complement;
 - W(y): each round recomputes, by trial division, the top prime powers and their multiplicities,
   and deletes the multiples for ALL failing primes at once (a different deletion order; the
   final set does not depend on the order, see README);
 - an explicit enumeration, for 31 <= k <= 56, of every candidate k-set W(y) minus D with
   c(k) <= y < c(k+3), checking that it contains one of the systems as a proper subset.
Compares c(k) and the bounds with data/bounds.csv for every k with c(k+3) <= Y.

  python3 check_theorem2.py [Y]   (default Y = 2500, about a minute)
"""
import sys, os, itertools
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
Y = int(sys.argv[1]) if len(sys.argv) > 1 else 2500

def vp(n, p):
    e = 0
    while n % p == 0:
        n //= p; e += 1
    return e

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

PR = primes_upto(Y)

def W(y):
    T = list(range(2, y + 1))
    while True:
        dead = set()
        if not T:
            return T
        for p in PR:
            if p > y:
                break
            exps = [vp(t, p) for t in T]
            top = max(exps)
            if top == 0:
                continue
            mult = [t for t, e in zip(T, exps) if e == top]
            if len(mult) < p:
                dead.update(mult)
        if not dead:
            return T
        T = [t for t in T if t not in dead]

systems = []
for line in open(os.path.join(HERE, "data", "coverings.txt")):
    if line.strip():
        systems.append([tuple(map(int, t.split(":"))) for t in line.split()])
for s in systems:
    L = 1
    for n, _ in s:
        L = L * n // gcd(L, n)
    for t in range(L):
        if not any((t - a) % n == 0 for n, a in s):
            raise SystemExit(f"system does not cover {t}: {s}")
mods = [frozenset(n for n, _ in s) for s in systems]
M = sorted(set().union(*mods))
avoided = set()
for m in mods:
    comp = [x for x in M if x not in m]
    avoided.update((x,) for x in comp)
    avoided.update(itertools.combinations(comp, 2))
need = {(x,) for x in M} | set(itertools.combinations(M, 2))
assert need <= avoided, "some set of size <= 2 meets every system"
print(f"[2] {len(systems)} systems cover; every 1- or 2-subset of the {len(M)} moduli is avoided by one of them")

rows = []
Wy = {}
prevset = set()
for y in range(2, Y + 1):
    w = W(y)
    assert prevset <= set(w), f"W({y - 1}) is not inside W({y})"
    prevset = set(w)
    if y == 80:
        assert set(M) <= set(w), "modulus missing from W(80)"
    if w and w[-1] == y:
        rows.append((y, len(w)))
        Wy[y] = w
        if y >= 80:
            assert set(M) <= set(w), f"modulus missing from W({y})"
print(f"[2] W(y) for y <= {Y}: monotone in y, the moduli lie in W(80), {len(rows)} values with y in W(y)")

def c(k):
    return next((y for y, s in rows if s >= k), None)

stored = {}
for l in open(os.path.join(HERE, "data", "bounds.csv")).read().split("\n")[1:]:
    if l.strip():
        k, a, b = map(int, l.split(","))
        stored[k] = (a, b)
k = 31; n = 0
while c(k + 3) is not None:
    assert stored[k] == (c(k), c(k + 3)), f"row k={k} differs"
    k += 1; n += 1
print(f"[2] c(k) and c(k+3) agree with data/bounds.csv for {n} values of k (31..{k - 1})")

masks = [m for m in mods]
for k in range(31, 57):
    cand = 0
    for y, s in rows:
        if y < c(k) or y >= c(k + 3):
            continue
        w = Wy[y]
        for D in itertools.combinations([x for x in w if x != y], len(w) - k):
            S = set(w) - set(D)
            cand += 1
            if not any(m < S for m in masks):
                raise SystemExit(f"k={k}: candidate not excluded: max {y}, missing {D}")
    print(f"[2] k={k}: all {cand} candidates with max below {c(k + 3)} contain a system properly")
print("[2] PASS")
