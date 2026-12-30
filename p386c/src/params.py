"""Per-k constants for the balance lemma (exact rationals).

L_k   = lcm(1..k)
g_k   = floor((k!)^(1/k))            (integer; S_min <= g_k)
Lam_k = largest prime power <= k     (S_max >= Lam_k)
R_k   = max(Lam_k, g_k + 1) / g_k    (S_max / S_min >= R_k)
n1    = max(L_k + k, 100 k)          (lemma applies for n >= n1)
Rt_k  = R_k * (1 - k/n1)             (base used for all n in [n1, N])
Pthr  = max(k+1, L_k * R_k)          (thin test applies for block start P >= Pthr)
"""
from fractions import Fraction
from math import factorial, gcd, isqrt
import json, sys

def lcm_upto(k):
    L = 1
    for i in range(1, k + 1):
        L = L * i // gcd(L, i)
    return L

def iroot_floor(x, k):
    """floor(x^(1/k)) for integers x >= 0, k >= 1 (exact)."""
    if x < 2:
        return x
    lo, hi = 1, 1 << ((x.bit_length() + k - 1) // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** k <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo

def is_prime(m):
    if m < 2:
        return False
    for d in range(2, isqrt(m) + 1):
        if m % d == 0:
            return False
    return True

def largest_prime_power(k):
    best = 1
    for p in range(2, k + 1):
        if is_prime(p):
            q = p
            while q * p <= k:
                q *= p
            best = max(best, q)
    return best

def params(k):
    L = lcm_upto(k)
    g = iroot_floor(factorial(k), k)
    Lam = largest_prime_power(k)
    R = Fraction(max(Lam, g + 1), g)
    n1 = max(L + k, 100 * k)
    Rt = R * (1 - Fraction(k, n1))
    Pthr = max(Fraction(k + 1), L * R)
    return dict(k=k, L=L, g=g, Lam=Lam, R=str(R), n1=n1, Rt=str(Rt),
                Rt_float=float(Rt), Pthr=str(Pthr), Pthr_ceil=-(-Pthr.numerator // Pthr.denominator))

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    out = [params(k) for k in range(2, K + 1)]
    for d in out:
        print(d)
    json.dump(out, open(sys.argv[2], "w"), indent=1) if len(sys.argv) > 2 else None
