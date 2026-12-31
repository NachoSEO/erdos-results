#!/usr/bin/env python3
"""Independent check of Theorem 1 instances (written separately from gr709.py).

For each (Q, t, lam) it builds the N = Q progressions (beta_d, d) explicitly, checks that
the steps are distinct, computes every layer Y_j = {beta_d + j d} as a Python set, and checks
  (a) |Y_j| <= (|j-lam|+1) * (number of residues mod Q occupied by Y_j)  [wrap count],
  (b) the occupied residues number at most I_Q(j), recomputed here by brute force over Z/Q,
  (c) sum_j |Y_j| < Q  (deficient).
Negative controls must be rejected.  Standard library only.
Usage: python3 src/verify_independent.py data/table.txt [Qmax]
"""
import sys


def config(Q, lam):
    return [(((d * d + lam * d) % Q) - lam * d, d) for d in range(Q)]


def layer_sizes(P, t):
    return [len({b + j * s for b, s in P}) for j in range(t)]


def deficient(P, t):
    steps = [s for _, s in P]
    if len(set(steps)) != len(steps):
        return False, "repeated step"
    tot = sum(layer_sizes(P, t))
    return tot < len(P), f"sum|Y_j| = {tot}, N = {len(P)}"


def check_instance(Q, t, lam):
    P = config(Q, lam)
    ok, msg = deficient(P, t)
    for j in range(t):
        Y = {b + j * s for b, s in P}
        res = {}
        for y in Y:
            res[y % Q] = res.get(y % Q, 0) + 1
        img = len({(d * d + j * d) % Q for d in range(Q)})
        if max(res.values()) > abs(j - lam) + 1 or len(res) > img:
            return False, f"bound fails at j={j}"
    return ok, msg


def negative_controls():
    # 1. one layer more than certified: Q = 42840 is not deficient at depth 10
    ok, msg = check_instance(42840, 10, 4)
    assert not ok, ("control 1 accepted", msg)
    # 2. repeated step
    P = config(72, 1)
    P[5] = (P[5][0], P[6][1])
    assert not deficient(P, 3)[0], "control 2 accepted"
    # 3. uncentred starts (lam = 0) at the depth-9 modulus
    assert not deficient(config(42840, 0), 9)[0], "control 3 accepted"
    # 4. starts not congruent to d^2: beta_d = d (all layers spread out)
    assert not deficient([(d, d) for d in range(42840)], 9)[0], "control 4 accepted"
    # 5. a modulus with no small-prime structure: Q = 42841 (prime), depth 9
    assert not check_instance(42841, 9, 4)[0], "control 5 accepted"
    print("negative controls rejected: 5/5")


if __name__ == "__main__":
    path = sys.argv[1]
    Qmax = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    negative_controls()
    n = 0
    for line in open(path):
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split()
        t, Q, lam = int(f[0]), int(f[2]), int(f[4])
        if Q > Qmax:
            continue
        ok, msg = check_instance(Q, t, lam)
        print(f"t={t:2d} Q={Q:<8d} lam={lam}: {'DEFICIENT' if ok else 'FAIL'} ({msg})")
        if not ok:
            sys.exit(1)
        n += 1
    print(f"{n} table rows checked independently (Q <= {Qmax})")
