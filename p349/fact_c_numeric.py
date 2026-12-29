#!/usr/bin/env python3
"""
NUMERICAL CROSS-CHECK of Fact C (high-precision floating point). The proof is fact_c_rigorous.py,
which uses exact rational arithmetic only.

Explicit incomplete pair (t, gamma) with gamma in (3/2, golden ratio), by Geneson's route
(arXiv:2609.25107, Prop. 11, after Dubickas) made explicit.

gamma = 1.5341577449... is the Pisot root of P(x) = x^5 - x^3 - x^2 - x - 1, and P(1) = -3.
a_n: integers with a_{n+5} = a_{n+3} + a_{n+2} + a_{n+1} + a_n, (a_0..a_4) = (1,4,4,1,4).
All a_n = 1 (mod 3) (P(1) = -3 makes the constant residue 1 a solution mod 3).
Write a_n = eta*gamma^n + E_n, E_n = sum over the four conjugates.  Put
    t = (2/3) * eta * gamma^(N0 - 1),  N0 = 9.
Then t*gamma^n = 2(a_m - 1)/3 + (2/3)(1 - E_m) with m = n + N0 - 1, so
    floor(t*gamma^n) = 2(a_m - 1)/3  (an even integer)   whenever  -1/2 < E_m <= 1.
We prove -1/2 < E_m <= 1 for every m >= N0: directly for N0 <= m < M1, and by the bound
|E_m| <= sum_i |c_i| |gamma_i|^m < 1/2 for m >= M1. Every element of {floor(t gamma^n): n >= 1}
is then even, so no odd integer is a sum of distinct elements: the set is not complete.

Numerics: roots from sympy's CRootOf (certified isolating intervals, refined to 90 digits) and,
independently, mpmath.polyroots; all comparisons below keep margins >= 1e-6, far above the
1e-80 working accuracy.
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 90
X = sp.symbols("x")
P = sp.Poly(X**5 - X**3 - X**2 - X - 1, X)
INIT = [1, 4, 4, 1, 4]
N0 = 9
MARGIN = mp.mpf("1e-6")


def sequence(count):
    values = list(INIT)
    while len(values) < count:
        values.append(values[-2] + values[-3] + values[-4] + values[-5])
    return values


def main():
    ok = True
    def claim(label, condition):
        nonlocal ok
        print(("OK   " if condition else "FAIL ") + label)
        ok &= bool(condition)

    claim("P irreducible over Q", P.is_irreducible)
    claim("P(1) = -3", P.eval(1) == -3)
    roots_sympy = [sp.CRootOf(P.as_expr(), i) for i in range(5)]
    roots = [mp.mpc(sp.re(r.evalf(90)), sp.im(r.evalf(90))) for r in roots_sympy]
    roots_mp = mp.polyroots([1, 0, -1, -1, -1, -1], maxsteps=400, extraprec=600)
    agree = all(min(abs(r - s) for s in roots_mp) < mp.mpf("1e-70") for r in roots)
    claim("sympy CRootOf and mpmath.polyroots agree to 1e-70", agree)
    gamma = max(roots, key=lambda z: abs(z))
    claim("dominant root is real, 3/2 < gamma < golden ratio",
          abs(gamma.imag) < mp.mpf("1e-80") and mp.mpf(1.5) < gamma.real < (1 + mp.sqrt(5)) / 2)
    gamma = gamma.real
    conjugates = [z for z in roots if abs(z - gamma) > mp.mpf("1e-10")]
    rho = max(abs(z) for z in conjugates)
    claim(f"Pisot: the 4 conjugates have modulus <= {mp.nstr(rho, 12)} < 1", rho < 1 - MARGIN)
    print("gamma =", mp.nstr(gamma, 40))

    # c_i = R*(z)/P'(z): coefficients of a_n = sum_i c_i z_i^n (generating-function formula),
    # cross-checked against the sequence itself.
    a = sequence(400)
    p_tilde = [1, 0, -1, -1, -1, -1]  # coefficients of 1 - x^2 - x^3 - x^4 - x^5
    r_coeffs = [sum(p_tilde[l] * a[m - l] for l in range(m + 1)) for m in range(5)]
    def c_of(z):
        r_star = sum(r_coeffs[m] * z ** (4 - m) for m in range(5))
        p_prime = 5 * z**4 - 3 * z**2 - 2 * z - 1
        return r_star / p_prime
    coeffs = {z: c_of(z) for z in roots}
    recon = max(abs(sum(c * z**n for z, c in coeffs.items()) - a[n]) for n in range(60))
    claim(f"a_n = sum c_i z_i^n reproduced for n < 60 (max error {mp.nstr(recon, 3)})", recon < mp.mpf("1e-60"))
    eta = coeffs[[z for z in roots if abs(z - gamma) < mp.mpf("1e-10")][0]]
    claim("eta real and positive", abs(eta.imag) < mp.mpf("1e-80") and eta.real > 0)
    eta = eta.real
    t_value = mp.mpf(2) / 3 * eta * gamma ** (N0 - 1)
    print("eta =", mp.nstr(eta, 40))
    print("t   =", mp.nstr(t_value, 40))

    claim("a_n = 1 (mod 3) for n < 400", all(value % 3 == 1 for value in a))
    # tail bound
    weight = sum(abs(coeffs[z]) for z in conjugates)
    m1 = next(m for m in range(N0, 10**6) if weight * rho**m < mp.mpf(1) / 2 - MARGIN)
    print(f"sum |c_i| over conjugates = {mp.nstr(weight, 12)}; bound < 1/2 for m >= M1 = {m1}")
    # finite range
    worst_low = worst_high = None
    for m in range(N0, m1 + 1):
        e_m = a[m] - eta * gamma**m
        worst_low = e_m if worst_low is None else min(worst_low, e_m)
        worst_high = e_m if worst_high is None else max(worst_high, e_m)
    claim(f"-1/2 < E_m <= 1 for N0 <= m <= M1 (min {mp.nstr(worst_low, 8)}, max {mp.nstr(worst_high, 8)})",
          worst_low > mp.mpf(-0.5) + MARGIN and worst_high < 1 - MARGIN)
    # direct high-precision cross-check of the floors
    terms = [int(mp.floor(t_value * gamma**n)) for n in range(1, 121)]
    expected = [2 * (a[n + N0 - 1] - 1) // 3 for n in range(1, 121)]
    claim("floor(t gamma^n) = 2(a_{n+8}-1)/3 and is even, n = 1..120 (direct evaluation)",
          terms == expected and all(term % 2 == 0 for term in terms))
    print("first terms:", terms[:12])
    # negative control: a nearby t is not all-even
    other = [int(mp.floor((t_value + mp.mpf("0.3")) * gamma**n)) for n in range(1, 40)]
    claim("negative control: t + 0.3 gives an odd term among n <= 39", any(term % 2 for term in other))
    print("RESULT:", "incomplete pair verified" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
