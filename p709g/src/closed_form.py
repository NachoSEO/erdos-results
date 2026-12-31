#!/usr/bin/env python3
"""Finite part of Corollary 3 (see PROOF.md, section 4).

Claim: f(n) > exp(c * log n / log log n) for every integer n >= 420, with c = 0.3465.

For m >= 2 let Q_m = 4*3*5*...*p_m = 2*p_1*...*p_m and C_m = 2*prod_{i=2..m} 2p_i/(p_i+1).
Corollary 2 gives f(n) >= 2*sqrt(C_m+1) - 2 for all n >= Q_m.  For n in [Q_m, Q_{m+1}) it
therefore suffices that
    log(2*sqrt(C_m+1) - 2)  >=  c * g(L_{m+1}),   g(L) = L/log L,  L_{m+1} = log Q_{m+1},
because g is increasing on (e, oo) and log n < L_{m+1}.  This script checks that inequality
for every m >= 4 with p_{m+1} < X0 = 10^7.  The case p_{m+1} >= 10^7 is the analytic tail
in PROOF.md, which uses S(X0) = sum_{3 <= p <= X0} 1/p, printed here.

Floating point: Neumaier-compensated sums; the accumulated error is below 1e-8, and the
script demands a margin of at least 1e-6 (the smallest actual margin is 0.0748, at m = 4).
Standard library only; about 1 s of CPU time.
"""
import math

X0 = 10 ** 7
C_CONST = 0.3465
THETA_EPS = 1.93378e-8   # theta(x) <= (1 + THETA_EPS) x for x >= 0 (Broadbent et al., Cor. 2.1)


def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return s


class NSum:
    def __init__(self, v=0.0):
        self.s, self.c = v, 0.0

    def add(self, x):
        t = self.s + x
        if abs(self.s) >= abs(x):
            self.c += (self.s - t) + x
        else:
            self.c += (x - t) + self.s
        self.s = t

    def val(self):
        return self.s + self.c


def main():
    s = sieve(X0 + 1000)
    primes = [i for i in range(2, X0 + 1000) if s[i]]
    logC = NSum(math.log(2.0))     # C_1 = 2  (modulus 4)
    theta = NSum(math.log(2.0))    # theta(p_1) = log 2
    Q_exact, R_exact = 4, 2        # exact values while small
    worst_margin, worst_m = float("inf"), None
    min_ratio, checked = float("inf"), 0
    S_odd = NSum(0.0)              # sum_{3<=p<=p_m} 1/p
    m = 1
    while True:
        p = primes[m]              # p_{m+1}; m is the current index
        # move from m to m+1? first test the pair (m, p_{m+1}) for m >= 4
        if m >= 4:
            if p >= X0:
                break
            L_next = math.log(2.0) + theta.val() + math.log(p)   # log Q_{m+1}
            lc = logC.val()
            if lc < 600:
                C = Q_exact / R_exact
                lhs = math.log(2.0 * math.sqrt(C + 1.0) - 2.0)
            else:
                # 2 sqrt(C+1) - 2 >= 2 sqrt(C) (1 - 1/sqrt(C)); log >= log 2 + lc/2 - 2/sqrt(C)
                lhs = math.log(2.0) + lc / 2.0 - 1e-100
            rhs = C_CONST * L_next / math.log(L_next)
            margin = lhs - rhs
            checked += 1
            if margin < worst_margin:
                worst_margin, worst_m = margin, m
            ratio = lhs * math.log(L_next) / L_next
            min_ratio = min(min_ratio, ratio)
            if margin < 1e-6:
                print("FAIL at m =", m, "p_m+1 =", p, "lhs", lhs, "rhs", rhs)
                return False
        # advance to m+1 (include prime p = p_{m+1})
        logC.add(math.log(2.0 * p / (p + 1)))
        theta.add(math.log(p))
        S_odd.add(1.0 / p)
        if logC.val() < 600:
            Q_exact *= p
            R_exact *= (p + 1) // 2
        m += 1
    # S(X0): add the remaining odd primes up to X0
    SX0 = NSum(0.0)
    for q in primes[1:]:
        if q > X0:
            break
        SX0.add(1.0 / q)
    print(f"checked m = 4 .. {m - 1} (all m >= 4 with p_(m+1) < 10^7): {checked} intervals [Q_m, Q_(m+1))")
    print(f"smallest margin lhs - rhs = {worst_margin:.6f} at m = {worst_m}")
    print(f"smallest ratio log(2 sqrt(C_m+1)-2) * log L / L over the range = {min_ratio:.6f} "
          f"(log 2 / 2 = {math.log(2)/2:.6f})")
    print(f"S(10^7) = sum_(3<=p<=10^7) 1/p = {SX0.val():.9f}")
    # analytic tail function at x = X0 (see PROOF.md): F(x) >= 0 for x >= X0
    x = float(X0)
    lx = math.log(x)
    a = math.log(2) / 2 - C_CONST * (1 + THETA_EPS)
    S_up = SX0.val() + 1.25506 / lx            # bound for S(x) at x = X0
    F = a * x / lx - math.log(2) / 2 - S_up / 2 - C_CONST * math.log(2) / lx
    print(f"tail: a = log2/2 - c(1+eps) = {a:.4e};  F+(10^7) = {F:.3f}  (> 0 needed);  "
          f"a(1-1/log x) = {a*(1-1/lx):.3e} vs 0.62753/x = {0.62753/x:.1e}")
    # Corollary 4: with k = 8, need (k c - 1) b - log b >= log k at b = log log 46
    k = 8
    b = math.log(math.log(46))
    phi = (k * C_CONST - 1) * b - math.log(b)
    print(f"Corollary 4 (t >= 46): (8c-1) b - log b = {phi:.5f} >= log 8 = {math.log(8):.5f}: {phi >= math.log(8)}; "
          f"increasing for b > {1/(k*C_CONST-1):.3f}")
    ok4 = phi >= math.log(8) and b > 1 / (k * C_CONST - 1)
    return worst_margin >= 1e-6 and F > 0 and a * (1 - 1 / lx) > 0.62753 / x and ok4


if __name__ == "__main__":
    import sys
    sys.exit(0 if main() else 1)
