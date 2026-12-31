#!/usr/bin/env python3
"""Centred quadratic-residue configurations for Erdos #709 (library + table checker).

Configuration P(Q, lam): for 0 <= d < Q the progression with step d and start
    beta_d = ((d*d + lam*d) mod Q) - lam*d,
taken to depth t (points beta_d + j*d, 0 <= j < t).

Theorem 1 (see PROOF.md): |Y_j| <= (|j - lam| + 1) * I_Q(j), where
I_Q(j) = #{(d*d + j*d) mod Q : d in Z}.  If S(Q,t,lam) = sum_j (|j-lam|+1) I_Q(j) < Q
the configuration is deficient, so f(n) >= t+1 for all n >= Q (Lemma 1).

Standard library only.  Usage:
    python3 src/gr709.py check-table data/table.txt
    python3 src/gr709.py primorial 20
"""
import sys
from functools import lru_cache


def factorize(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


@lru_cache(maxsize=None)
def image_size_brute(q, j):
    """#{(d^2 + j d) mod q : 0 <= d < q}, by brute force."""
    return len({(d * d + j * d) % q for d in range(q)})


def image_size(Q, j):
    """I_Q(j) via the Chinese remainder theorem: product over prime powers of Q.
    The prime-power factor depends only on j mod q, so it is a finite brute force."""
    r = 1
    for p, e in factorize(Q).items():
        q = p ** e
        r *= image_size_brute(q, j % q)
    return r


def S_bound(Q, t, lam):
    return sum((abs(j - lam) + 1) * image_size(Q, j) for j in range(t))


def W(t):
    """sum_{j<t} (|j-lam|+1) at lam = floor((t-1)/2); equals floor(t(t+4)/4)."""
    lam = (t - 1) // 2
    return sum(abs(j - lam) + 1 for j in range(t))


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def primorial_rows(mmax):
    """Corollary 2: Q_m = 4*3*5*...*p_m, R_m = 2*prod (p+1)/2, T_m = max{t : W(t) R_m < Q_m}."""
    ps = primes_upto(1000)
    rows, Q, R = [], 4, 2
    for m in range(1, mmax + 1):
        if m >= 2:
            p = ps[m - 1]
            Q *= p
            R *= (p + 1) // 2
        t = 0
        while W(t + 1) * R < Q:
            t += 1
        rows.append((m, Q, R, t))
    return rows


def check_table(path):
    bad = 0
    n_rows = 0
    for line in open(path):
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split()
        t, bound, Q, fac, lam = int(f[0]), int(f[1]), int(f[2]), f[3], int(f[4])
        prod = 1
        for part in fac.split("*"):
            if "^" in part:
                p, e = part.split("^")
                prod *= int(p) ** int(e)
            else:
                prod *= int(part)
        S = S_bound(Q, t, lam)
        ok = (prod == Q) and (bound == t + 1) and (0 <= lam < t) and (S < Q)
        n_rows += 1
        if not ok:
            bad += 1
            print("FAIL", line.strip(), "S =", S)
        else:
            print(f"t={t:3d}  f(n) >= {t+1:3d} for n >= {Q:<16d} S={S:<16d} Q-S={Q-S}")
    print(f"{n_rows} rows, {bad} failures")
    return bad == 0


def self_test():
    # I_p = (p+1)/2 for odd primes, I_4 = 2, multiplicativity, W formula
    for p in (3, 5, 7, 11, 13, 101):
        assert all(image_size_brute(p, j) == (p + 1) // 2 for j in range(p))
    assert all(image_size_brute(4, j) == 2 for j in range(4))
    for Q in (60, 72, 360, 1008, 2520):
        for j in range(12):
            assert image_size(Q, j) == image_size_brute(Q, j % Q), (Q, j)
    assert all(W(t) == t * (t + 4) // 4 for t in range(1, 200))
    # negative controls: S >= Q must not certify
    assert not S_bound(42840, 10, 4) < 42840   # one layer too many
    assert not S_bound(42841, 9, 4) < 42841    # 42841 is prime
    print("gr709 self-test OK")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "check-table":
        self_test()
        sys.exit(0 if check_table(sys.argv[2]) else 1)
    elif len(sys.argv) >= 2 and sys.argv[1] == "primorial":
        for m, Q, R, t in primorial_rows(int(sys.argv[2])):
            print(f"m={m:2d}  Q_m={Q}  R_m={R}  C_m={Q/R:.4f}  T_m={t}  =>  f(n) >= {t+1} for n >= {Q}")
    else:
        self_test()
