#!/usr/bin/env python3
"""Checker 1 for the #1189 lower bounds m(k) >= L (Python 3 standard library only).

m(k) = least largest element of an irreducible covering set of k moduli (all > 1).
Lemma 1: if p^e exactly divides lcm(S) and fewer than p elements of S are divisible by p^e,
         then S minus those elements still covers. So an irreducible S has >= p of them.
Lemma 2: an irreducible S with max S = y lies in W(y), the set left from {2..y} by repeatedly
         deleting the multiples of p^e (p^e || lcm of the current set) when there are fewer than p.
Claim m(k) >= L: every k-subset S of W(y) with max S = y, for every y < L, either violates
Lemma 1 or contains, as a proper subset, one of the covering systems in data/coverings.txt.

  python3 check_lower.py data/coverings.txt K:L [K:L ...]
"""
import sys, itertools
from math import gcd

def lcm_of(xs):
    L = 1
    for x in xs:
        L = L * x // gcd(L, x)
    return L

def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def check_cover(sys_):
    L = lcm_of(sys_)
    hit = bytearray(L)
    for n, a in sys_.items():
        assert 0 <= a < n
        hit[a::n] = b"\x01" * len(range(a, L, n))
    return all(hit)

def W(y):
    S = set(range(2, y + 1))
    while True:
        L = factor(lcm_of(S)) if S else {}
        for p in sorted(L):
            pe = p ** L[p]
            mult = {s for s in S if s % pe == 0}
            if len(mult) < p:
                S -= mult
                break
        else:
            return sorted(S)

def lemma1_violated(S):
    for p, e in factor(lcm_of(S)).items():
        if sum(1 for s in S if s % p ** e == 0) < p:
            return True
    return False

def main():
    covs = []
    for line in open(sys.argv[1]):
        if line.strip():
            c = {int(a): int(b) for a, b in (t.split(":") for t in line.split())}
            assert check_cover(c), f"not a covering: {line}"
            covs.append(c)
    print(f"{len(covs)} covering systems checked on a full period")
    ok = True
    for arg in sys.argv[2:]:
        k, Lb = map(int, arg.split(":"))
        tot = [0, 0, 0]
        for y in range(2, Lb):
            w = W(y)
            if y not in w or len(w) < k:
                continue
            idx = {x: i for i, x in enumerate(w)}
            cm = [sum(1 << idx[n] for n in c) for c in covs if all(n in idx for n in c)]
            full = (1 << len(w)) - 1
            rest = [x for x in w if x != y]
            for D in itertools.combinations(rest, len(w) - k):
                S = [x for x in w if x not in D]
                tot[0] += 1
                if lemma1_violated(S):
                    tot[1] += 1; continue
                Sm = full & ~sum(1 << idx[x] for x in D)
                if any(m & ~Sm == 0 and m != Sm for m in cm):
                    tot[2] += 1; continue
                print(f"  k={k}: candidate NOT excluded (max {y}): {S}")
                ok = False
        print(f"k={k}: m(k) >= {Lb}: candidates {tot[0]}, Lemma 1 {tot[1]}, covering subset {tot[2]}"
              f"{'' if tot[0] == tot[1] + tot[2] else '  FAIL'}")
    print("ALL EXCLUDED" if ok else "FAILED")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
