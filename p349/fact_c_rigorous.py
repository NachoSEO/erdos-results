#!/usr/bin/env python3
"""
Rigorous proof check of Fact C (main new item): an explicit incomplete pair (t_C, gamma)
with 3/2 < gamma < golden ratio.

gamma: the real root of P(x) = x^5 - x^3 - x^2 - x - 1 (Pisot, OEIS A293509), P(1) = -3.
a_n:   a_0..a_4 = 1,4,4,1,4 and a_{n+5} = a_{n+3} + a_{n+2} + a_{n+1} + a_n; every a_n = 1 (mod 3)
       by induction (1+1+1+1 = 4 = 1 mod 3).
Write a_n = sum_i c_i gamma_i^n over the five roots; c_i = R*(gamma_i)/P'(gamma_i) with
R*(x) = x^4 + 4x^3 + 3x^2 - 4x - 5 (partial fractions of the generating function).
eta = c for gamma, E_m = a_m - eta*gamma^m = sum over the four conjugates.
t_C = (2/3) eta gamma^8.  Then t_C gamma^n = 2(a_m - 1)/3 + (2/3)(1 - E_m), m = n + 8,
so floor(t_C gamma^n) = 2(a_m - 1)/3 is even as soon as -1/2 < E_m <= 1.

What is checked here, with exact rational arithmetic only (floating point is used solely to
propose candidate rationals, every inequality is then verified exactly with Fractions):
  1. five pairwise disjoint disks, each containing a root (the disk |w - z| <= 5|P(z)|/|P'(z)|
     contains a root of the degree-5 polynomial P); so each holds exactly one root;
  2. four of them lie in |w| < 951/1000; gamma lies in an exact rational interval of width
     1e-105 inside (3/2, golden ratio) (bisection on exact signs of P), and gamma is the
     root of the fifth disk (the other four are inside the unit disk). Hence gamma is a Pisot
     number and P is irreducible (a monic factor with all roots in |w| < 1 would have a
     nonzero integer constant term of modulus < 1);
  3. sum over conjugates |c_i| <= W by exact bounds on R*/P' over each disk, so
     |E_m| <= W (951/1000)^m < 1/2 for m >= M;
  4. for 9 <= m <= 220 (covering 9 <= m < M), -1/2 < E_m <= 1 by exact interval arithmetic
     with gamma in its rational interval;
  5. floor(t_C gamma^n) evaluated in exact intervals for n = 0..200: equal to 2(a_{n+8}-1)/3 and
     even for n >= 1 (floor(t_C) = 19 is odd, so the 0-indexed FC statement uses t_C*gamma).
Negative controls at the end must also behave as stated.

This proof script was written by an independent Claude referee subagent during a blind review
of this package, and adapted here (comments, negative controls, output); see README.
"""
import sys
from fractions import Fraction as F

import mpmath as mp

mp.mp.dps = 120

P = [1, 0, -1, -1, -1, -1]   # x^5 - x^3 - x^2 - x - 1, highest degree first
DP = [5, 0, -3, -2, -1]      # P'
DDP = [20, 0, -6, -2]        # P''
INIT = [1, 4, 4, 1, 4]
SHIFT = 8                    # t_C = (2/3) eta gamma^SHIFT
RHO = F(951, 1000)


def horner_complex(coeffs, z):
    re, im = F(0), F(0)
    zr, zi = z
    for c in coeffs:
        re, im = re * zr - im * zi + c, re * zi + im * zr
    return re, im


def abs2(w):
    return w[0] * w[0] + w[1] * w[1]


def derivative_bound(coeffs, radius):
    """Upper bound of |f'(w)| on |w| <= radius for f with the given coefficients."""
    n = len(coeffs) - 1
    return sum(abs(c) * (n - k) * radius ** (n - k - 1) for k, c in enumerate(coeffs) if n - k >= 1)


class Interval:
    def __init__(self, low, high=None):
        self.l = F(low)
        self.h = F(low if high is None else high)
        assert self.l <= self.h

    @staticmethod
    def of(x):
        return x if isinstance(x, Interval) else Interval(x)

    def __add__(self, other):
        other = Interval.of(other)
        return Interval(self.l + other.l, self.h + other.h)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.h, -self.l)

    def __sub__(self, other):
        return self + (-Interval.of(other))

    def __rsub__(self, other):
        return Interval.of(other) - self

    def __mul__(self, other):
        other = Interval.of(other)
        products = [self.l * other.l, self.l * other.h, self.h * other.l, self.h * other.h]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Interval.of(other)
        assert other.l > 0 or other.h < 0
        return self * Interval(min(1 / other.l, 1 / other.h), max(1 / other.l, 1 / other.h))


def horner_interval(coeffs, x):
    acc = Interval(0)
    for c in coeffs:
        acc = acc * x + c
    return acc


def floor_of(interval):
    low = interval.l.numerator // interval.l.denominator
    high = interval.h.numerator // interval.h.denominator
    return low if low == high else None


def sequence(init, count):
    values = list(init)
    while len(values) < count:
        values.append(values[-2] + values[-3] + values[-4] + values[-5])
    return values


def r_star(init):
    a = sequence(init, 5)
    p_tilde = [1, 0, -1, -1, -1, -1]  # 1 - x^2 - x^3 - x^4 - x^5, low degree first
    return [sum(p_tilde[l] * a[m - l] for l in range(m + 1)) for m in range(5)]  # highest first


def main():
    a = sequence(INIT, 400)
    assert all(v % 3 == 1 for v in a)
    assert P[0] == 1 and sum(P) == -3, "P(1) = -3"
    rstar = r_star(INIT)
    assert rstar == [1, 4, 3, -4, -5]
    print("P(1) = -3; a_n = 1 mod 3 (n < 400, and by induction); R* coefficients", rstar)

    # 1. inclusion disks
    approx = mp.polyroots(P, maxsteps=500, extraprec=800)
    disks = []
    for z in approx:
        zr, zi = F(mp.nstr(mp.re(z), 110)), F(mp.nstr(mp.im(z), 110))
        if abs(zi) < F(1, 10**100):
            zi = F(0)
        p2, dp2 = abs2(horner_complex(P, (zr, zi))), abs2(horner_complex(DP, (zr, zi)))
        guess = 10 * mp.sqrt(mp.mpf(p2.numerator) / p2.denominator / (mp.mpf(dp2.numerator) / dp2.denominator))
        radius = F(mp.nstr(guess + mp.mpf(10) ** -105, 20))
        assert radius * radius * dp2 >= 25 * p2          # radius >= 5|P(z)|/|P'(z)|
        disks.append(((zr, zi), radius))
    for i in range(5):
        for j in range(i + 1, 5):
            (u, ru), (v, rv) = disks[i], disks[j]
            assert (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2 > (ru + rv) ** 2
    print("5 pairwise disjoint root disks, max radius %.1e" % float(max(d[1] for d in disks)))

    # 2. gamma and the conjugates
    real = [d for d in disks if d[0][1] == 0]
    assert len(real) == 1
    conj = [d for d in disks if d is not real[0]]
    for (z, rz) in conj:
        assert RHO - rz > 0 and abs2(z) < (RHO - rz) ** 2   # whole disk inside |w| < 951/1000
    lo, hi = F(3, 2), F(16, 10)
    value = lambda x: x**5 - x**3 - x**2 - x - 1
    assert value(lo) < 0 < value(hi)
    while hi - lo > F(1, 10**105):
        mid = (lo + hi) / 2
        if value(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert lo > F(3, 2) and hi * hi < hi + 1            # 3/2 < gamma < hi < golden ratio
    print("gamma in [%.15f, +1e-105], inside (3/2, phi); 4 conjugates in |w| < 951/1000 (Pisot)" % float(lo))

    # 3. tail bound
    m1, m2 = derivative_bound(rstar, 2), derivative_bound(DP, 2)
    weight = F(0)
    for (z, rz) in conj:
        rn, dn = abs2(horner_complex(rstar, z)), abs2(horner_complex(DP, z))
        r_up = F(mp.nstr(mp.sqrt(mp.mpf(rn.numerator) / rn.denominator), 30)) * (1 + F(1, 10**20))
        d_lo = F(mp.nstr(mp.sqrt(mp.mpf(dn.numerator) / dn.denominator), 30)) * (1 - F(1, 10**20))
        assert r_up * r_up >= rn and d_lo > 0 and d_lo * d_lo <= dn
        upper, lower = r_up + rz * m1, d_lo - rz * m2
        assert lower > 0
        weight += upper / lower
    tail_start = 9
    while not weight * RHO**tail_start < F(1, 2):
        tail_start += 1
    print("sum |c_i| over conjugates <= %.6f; |E_m| < 1/2 for all m >= %d" % (float(weight), tail_start))

    # 4. finite range by exact intervals
    gamma = Interval(lo, hi)
    eta = horner_interval(rstar, gamma) / horner_interval(DP, gamma)
    power = Interval(1)
    e_min = e_max = None
    for m in range(0, max(tail_start, 220) + 1):
        if m > 0:
            power = power * gamma
        e_m = a[m] - eta * power
        if m >= 9:
            assert e_m.l > F(-1, 2) and e_m.h <= 1, (m, float(e_m.l), float(e_m.h))
            e_min = e_m.l if e_min is None else min(e_min, e_m.l)
            e_max = e_m.h if e_max is None else max(e_max, e_m.h)
    print("-1/2 < E_m <= 1 for 9 <= m <= %d (exact intervals): min %.7f, max %.7f"
          % (max(tail_start, 220), float(e_min), float(e_max)))

    # 5. the floors themselves
    t_c = F(2, 3) * eta * horner_interval([1] + [0] * SHIFT, gamma)
    print("eta in [%.15f, ...], t_C in [%.15f, %.15f]" % (float(eta.l), float(t_c.l), float(t_c.h)))
    x = t_c
    floors = []
    for n in range(0, 201):
        if n > 0:
            x = x * gamma
        f = floor_of(x)
        assert f is not None
        floors.append(f)
    assert all(v % 2 == 0 for v in floors[1:])
    assert all(floors[n] == 2 * (a[n + SHIFT] - 1) // 3 for n in range(1, 201))
    print("floor(t_C gamma^n), n = 0..10:", floors[:11])
    print("n >= 1: every floor is even (n <= 200 directly; all n by steps 3-4); floor(t_C) = %d is odd"
          % floors[0])
    print("FACT C VERIFIED: {floor(t_C gamma^n) : n >= 1} has only even elements, so it is not complete;")
    print("  in Formal Conjectures' 0-indexed form: not IsGoodPair (t_C * gamma) gamma.")

    # negative controls
    controls_ok = True
    bad_init = [1, 4, 4, 1, 5]
    if all(v % 3 == 1 for v in sequence(bad_init, 50)):
        controls_ok = False
    perturbed = t_c + F(3, 10)
    x, odd_seen = perturbed, False
    for n in range(1, 41):
        x = x * gamma
        f = floor_of(x)
        if f is not None and f % 2 == 1:
            odd_seen = True
    controls_ok &= odd_seen
    x, odd_seen = t_c, False   # n = 0 term must be detected as odd
    odd_seen = floor_of(x) % 2 == 1
    controls_ok &= odd_seen
    print("negative controls (init not = 1 mod 3 detected; t_C + 3/10 has an odd floor for n <= 40;"
          " floor(t_C) odd detected):", "PASS" if controls_ok else "FAIL")
    return controls_ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
