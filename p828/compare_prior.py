#!/usr/bin/env python3
"""Compare the census with earlier public lists (files are NOT redistributed here).

Download them yourself (commits pinned below) and pass the directory:
    python3 compare_prior.py data/hits_a1-1000_n1e18.txt PRIOR_DIR

Expected file names in PRIOR_DIR (any first-two-columns "a n" format):
  balsa_hits_1e9.txt      davidbp87-droid/erdos-828-positive-shift-census @ d6abc3f, hits_1e9.txt
  martini_hits_1e11.txt   rolottr/erdos-828-totient-shift-census-1e11 @ 3ad1538, results/hits_1e11.txt
  aleznox_hits_1e10.txt   Aleznox/erdos-828 @ 63ba0a3, hits_a101-1000_n1e10.txt
  beltran_omega7.txt      Mandrilsquad1441/erdos-resultados @ 0b4a07e, erdos828/datos/soluciones_omega7.txt
"""
import os, sys

def load(path):
    S = set()
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        t = line.split()
        S.add((int(t[0]), int(t[1])))
    return S

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify import factor  # trial division + Pollard rho


def omega(n):
    return len(factor(n)) if n > 1 else 0

def main():
    ours = load(sys.argv[1])
    d = sys.argv[2]
    sel = lambda a0, a1, n0, n1: {(a, n) for (a, n) in ours if a0 <= a <= a1 and n0 <= n <= n1}
    ok = True
    for name, a0, a1, n0, n1 in [("balsa_hits_1e9.txt", 1, 100, 1, 10 ** 9),
                                 ("martini_hits_1e11.txt", 1, 100, 1, 10 ** 11),
                                 ("aleznox_hits_1e10.txt", 101, 1000, 2, 10 ** 10)]:
        p = os.path.join(d, name)
        if not os.path.exists(p):
            print("missing", name); continue
        S = load(p)
        mine = sel(a0, a1, n0, n1)
        print("%-24s %6d pairs; ours on a in [%d,%d], n in [%d,%g]: %6d; identical: %s"
              % (name, len(S), a0, a1, n0, n1, len(mine), S == mine))
        ok &= S == mine
    p = os.path.join(d, "beltran_omega7.txt")
    if os.path.exists(p):
        B = load(p)
        Bin = {x for x in B if x[1] <= 10 ** 18}
        mine = sel(1, 100, 1, 10 ** 18)
        mine7 = {x for x in mine if omega(x[1]) <= 7}
        print("beltran_omega7.txt       %6d pairs, %d with n <= 1e18; ours (a<=100, omega<=7): %d; identical: %s; "
              "ours with omega>=8 and a<=100: %d" % (len(B), len(Bin), len(mine7), Bin == mine7, len(mine - mine7)))
        ok &= Bin == mine7
    print("ALL IDENTICAL" if ok else "DIFFERENCE FOUND")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
