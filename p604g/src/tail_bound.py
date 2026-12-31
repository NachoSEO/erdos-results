#!/usr/bin/env python3
"""
tail_bound.py -- analytic part of Theorem 1 (PROOF.md, Section 3):
    B(x) <= Cstar * x / sqrt(log x) * (1 + A / log x)    for every x >= X1 = 10^11,
where B(x) = #{1 <= m <= x : m = a^2 + ab + b^2}.

Inputs (repo/data):
  psi_f_1e10.txt     output of src/psi_f.c 10000000000 (sup/inf of psi_f(y)/y - 1/2 and of H(y)
                     on 477 intervals [T_j, T_{j+1}) covering [1, 10^10 + 1), plus values at 10^10)
  sieve_summary.txt  X1, B(X1) and the upper bound for J(X1) printed by src/loschian_sieve.c

Every step below is one numbered step of PROOF.md Section 3. All constants are rounded in the
safe direction with margins far larger than double-precision error.  Python 3 stdlib only.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

# ------------------------------------------------------------------ literature constants
C_LO, C_UP = 0.63890940, 0.63890944   # C = C_{b_3} = 0.6389094054..., src/c_constant.py
CM_G = -0.5493061444                  # <= -(1/2) log 3 = C_-(b_3)        [MtR, Thm 3b]
CP_G = 0.276                          # >= C_+(b_3), unconditional        [MtR, Thm 3b]
C1 = 0.0003964                        # |psi(x;3,a) - x/2| < C1 x / log x for x >= 576470759  [BMOR]
X_BMOR = 576470759
RS = 1.03883                          # psi(x) < 1.03883 x for x > 0      [Rosser-Schoenfeld 1962]
K = 30.0                              # T* = exp(exp(K)): end of the range of the refined constants
LSTAR = math.exp(K)                   # log T*
EPS = 1e-10                           # slack covering the switch to the global constants past T*
Y_H = 10 ** 10


def read_psi(path):
    intervals, ghmax, ghmin, end = [], None, None, None
    global GHMAX_AT
    for line in open(path):
        w = line.split()
        if not w or w[0].startswith('#'):
            continue
        if w[0] == 'I':
            intervals.append((int(w[2]), float(w[3]), float(w[4]), float(w[5])))
        elif w[0] == 'GHMAX':
            ghmax = float(w[1])
            GHMAX_AT = int(w[2])
        elif w[0] == 'GHMIN':
            ghmin = float(w[1])
        elif w[0] == 'END':
            end = dict(psi=float(w[2]), V=float(w[4]), H=float(w[6]), R=float(w[8]))
    return intervals, ghmax, ghmin, end


def read_sieve(path):
    d = {}
    for line in open(path):
        w = line.split()
        if len(w) >= 2 and not w[0].startswith('#'):
            d[w[0]] = int(w[1]) if w[0] in ('X1', 'B') else float(w[1])
    return d


# --------------------------------------------------- Lemma 2 (effective Song / Moree), shapes
def U_shape(L, Dm, Dp):     # mu(x) <= 2C * U_shape(log x)
    return (L - Dm) ** 1.5 / (L - Dp)


def Lo_shape(L, Dm, Dp):    # mu(x) >= 2C * Lo_shape(log x)   (0 if L <= Dp)
    if L <= Dp:
        return 0.0
    return (L - Dp) ** 1.5 / (L - Dm)


# ---------------------------------------------------------------- Lemma 6 (polynomial bounds)
def g_upper_coef(ell, Dm, Dp, s1):
    """A_U with (1-(ell+Dm)s)^1.5 / (1-(ell+Dp)s) <= 1 + A_U s for 0 < s <= s1."""
    p, q = ell + Dm, ell + Dp
    assert p >= 0 and q >= 0 and p * s1 < 1 and q * s1 < 1
    kap = 0.375 / math.sqrt(1 - p * s1)
    qq = q / (1 - q * s1)
    c1 = qq - 1.5 * p
    c2 = kap * p * p - 1.5 * p * qq
    c3 = kap * p * p * qq
    return c1 + s1 * max(0.0, c2) + s1 * s1 * c3


def h_lower_coef(ell, Dm, Dp, s1):
    """m with (1-(ell+Dp)s)^1.5 / (1-(ell+Dm)s) >= 1 - m s for 0 < s <= s1."""
    p, q = ell + Dp, ell + Dm
    assert p >= 0 and q >= 0 and p * s1 <= 0.845 and q * s1 < 1
    c1 = q - 1.5 * p
    c2 = q * q - 1.5 * p * q + 0.375 * p * p
    c3 = 0.375 * p * p * q - 1.5 * p * q * q
    return -c1 + s1 * max(0.0, -c2) + s1 * s1 * max(0.0, -c3)


def main(verbose=True):
    out = []
    P = out.append
    intervals, ghmax, ghmin, end = read_psi(os.path.join(DATA, 'psi_f_1e10.txt'))
    sv = read_sieve(os.path.join(DATA, 'sieve_summary.txt'))
    X1, J1 = sv['X1'], sv['J']
    L1 = math.log(X1)
    s1 = 1 / L1
    lY, llY = math.log(Y_H), math.log(math.log(Y_H))
    assert Y_H >= X_BMOR and len(intervals) == 477 and intervals[0][0] == 1
    T = [t for (t, _, _, _) in intervals] + [Y_H + 1]
    Jn = len(intervals)
    P('X1 = %d   log X1 = %.6f   J(X1) <= %.6e' % (X1, L1, J1))

    # Step 1. Beyond 10^10: psi_f(y)/y <= 1/2 + ebar for all y > 10^10; H on (10^10, T*].
    R_Y, H_Y = end['R'], end['H']
    ebar = (C1 / lY + RS / math.sqrt(Y_H) + lY / Y_H) * (1 + 1e-9)
    H_up_b = (H_Y - R_Y / Y_H + C1 / lY + RS / math.sqrt(Y_H) + lY / Y_H + C1 * (K - llY)
              + 2 * RS / math.sqrt(Y_H) + (lY + 1) / Y_H) + 1e-9
    H_lo_b = (H_Y - R_Y / Y_H - C1 / lY - C1 * (K - llY)) - 1e-9
    P('Step 1: psi_f(y)/y <= 1/2 + %.6e (y > 1e10);  H in [%.9f, %.9f] on (1e10, T*]'
      % (ebar, H_lo_b, H_up_b))

    # Step 2. D_+ on [1, T*].
    Dp = max(ghmax + 1e-9, H_up_b)
    assert ghmin >= CM_G and Dp <= CP_G
    P('Step 2: D+ = %.9f  (sup H on [1,1e10] = %.12f at %d)' % (Dp, ghmax, GHMAX_AT))

    # Step 3. Suffix data: a_j = sup_{y>=T_j} psi_f(y)/y,  h_j = inf_{z>=T_j, z<=T*} H(z).
    a = [0.0] * (Jn + 1)
    h = [0.0] * (Jn + 1)
    a[Jn], h[Jn] = 0.5 + ebar, H_lo_b
    for j in range(Jn - 1, -1, -1):
        a[j] = max(a[j + 1], 0.5 + intervals[j][1] + 1e-10)
        h[j] = min(h[j + 1], intervals[j][3] - 1e-9)
    j3 = T.index(3)
    P('Step 3: sup_{y>=3} psi_f(y)/y <= a_3 = %.9f ; a_inf = %.9e ; h_inf = %.9f'
      % (a[j3], a[Jn], h[Jn]))

    # Step 4. Refined D_- on [x0, T*] (Lemma 4) from the bounds of Lemma 2/3.
    # upper = (Dm_u, Dp_u, factor): mu(x) <= 2 C_UP factor U_shape(log x) on [x0, T*];
    # lowers = [(Lmin, Dm_l, Dp_l, factor)]: mu(z) >= 2 C_UP factor Lo_shape(log z) for log z >= Lmin.
    def ratio_monotone_ok(up, lo, ell):   # Lemma 5: ratio Lo_shape(L-ell)/U_shape(L) increasing
        c, d = up[0], up[1]
        b, a_ = lo[1], lo[2]
        tol = 1e-12   # a+c-b-d is exactly 0 for same-regime pairs
        return (a_ >= b and a_ + c - b - d >= -tol and ell + a_ >= max(c, d)
                and 1.5 * (ell + a_ - c) >= ell + b - d)

    def refine_Dminus(x0, upper, lowers):
        L0 = math.log(x0)
        Dm = h[Jn]
        for j in range(Jn):
            dh = h[j + 1] - h[j]
            if dh <= 0:
                continue
            ell = math.log(T[j + 1])
            r = 0.0
            for lo in lowers:
                assert ratio_monotone_ok(upper, lo, ell)
                Lz = L0 - ell
                if Lz >= lo[0] and Lz > lo[2]:
                    r = max(r, lo[3] * Lo_shape(Lz, lo[1], lo[2]) / (upper[2] * U_shape(L0, upper[0], upper[1])))
            Dm -= dh * (1 - r)
        return Dm - 1e-9

    rho = C_LO / C_UP
    x0, x0b = 10 ** 7, 10 ** 10
    glob_up = (CM_G, CP_G, 1.0)
    glob_lo = (0.0, CM_G, CP_G, rho)
    Dm1 = refine_Dminus(x0, glob_up, [glob_lo])
    # Step 5. Regime factors (Lemma 3): on [x0, T*] use (Dm1, Dp) with factors (1 +- EPS).
    th_up = lambda Dm: ((LSTAR - CM_G) / (LSTAR - Dm)) ** 1.5
    th_lo = ((LSTAR - CP_G) / (LSTAR - Dp)) ** 1.5
    assert th_up(0.2) <= 1 + EPS and th_lo >= 1 - EPS
    reg1_up = (Dm1, Dp, 1 + EPS)
    reg1_lo = (math.log(x0), Dm1, Dp, rho * (1 - EPS))
    # Step 6. Second refinement of D_- on [x0b, T*].
    Dm2 = max(Dm1, refine_Dminus(x0b, reg1_up, [glob_lo, reg1_lo]))
    P('Step 4-6: D-(x>=1e7) = %.9f ; D-(x>=1e10) = %.9f' % (Dm1, Dm2))
    for Dm in (Dm1, Dm2):
        assert CM_G <= Dm <= Dp

    # Step 7. Assemble: for t >= X1, lambda(t)/t <= a_3 mu(t/3) - sum_j w_j mu(t/T_{j+1}).
    assert X1 / 3 >= x0b
    l3 = math.log(3)
    AU = g_upper_coef(l3, Dm2, Dp, s1)
    # past T*: global shape must stay below (1+EPS)(1+AU s), s <= 1/LSTAR
    AU0 = g_upper_coef(l3, CM_G, CP_G, 1 / LSTAR)
    assert (abs(AU0) + abs(AU)) / LSTAR <= EPS / 2
    lead = (1 + EPS) * a[j3]
    Msum = (1 + EPS) * a[j3] * AU
    sub = 0.0
    used = 0
    for j in range(j3, Jn):
        w = a[j] - a[j + 1]
        if w <= 0:
            continue
        ell = math.log(T[j + 1])
        Lt1 = L1 - ell
        if Lt1 >= math.log(x0b):
            Dm_, Dp_, fac = Dm2, Dp, rho * (1 - EPS)
        elif Lt1 >= math.log(x0):
            Dm_, Dp_, fac = Dm1, Dp, rho * (1 - EPS)
        elif Lt1 > CP_G:
            Dm_, Dp_, fac = CM_G, CP_G, rho
        else:
            continue                               # mu(t/T) >= 0
        if (ell + Dp_) * s1 > 0.845 or (ell + Dm_) * s1 >= 1 or ell + Dm_ < 0:
            continue
        m = h_lower_coef(ell, Dm_, Dp_, s1)
        if fac != rho:   # past T*: global shape must stay above (1-EPS)(1 - m s)
            m0 = h_lower_coef(ell, CM_G, CP_G, 1 / LSTAR)
            assert (abs(m0) + abs(m)) / LSTAR <= EPS / 2
        sub += w * fac
        Msum += w * fac * m
        used += 1
    kappa = lead - sub
    Cprime = 2 * C_UP * kappa
    Mc = 2 * C_UP * Msum
    phi1 = Cprime + max(Mc, 0.0) * s1
    Jterm = J1 - phi1 * X1 * L1 ** -1.5 / (1 - 1.5 * s1)
    A = (Mc + phi1 / (1 - 1.5 * s1)) / Cprime
    if Jterm > 0:
        A += J1 * L1 ** 1.5 / X1 / Cprime
    Cstar = math.ceil(Cprime * (1 + 1e-9) * 1e8) / 1e8
    Aout = math.ceil(A * (1 + 1e-9) * 1e3) / 1e3
    P('Step 7: A_U = %.6f ; steps used = %d ; kappa = %.10f' % (AU, used, kappa))
    P('        C\' = %.10f ; M = %.6f ; phi1 = %.6f ; J-term = %.4e (<= 0: dropped)'
      % (Cprime, Mc, phi1, Jterm))
    P('RESULT  for every x >= %d:  B(x) <= %.8f x/sqrt(log x) (1 + %.3f/log x)' % (X1, Cstar, Aout))
    P('        (C = 0.6389094054..., Cstar/C - 1 = %.2e)' % (Cstar / 0.638909405445 - 1))
    # sanity: the bound at X1 is above the computed B(X1)
    bX1 = Cstar * X1 / math.sqrt(L1) * (1 + Aout / L1)
    P('check   B(X1) = %d <= bound(X1) = %.1f  (ratio %.5f)' % (sv['B'], bX1, sv['B'] / bX1))
    assert sv['B'] <= bX1
    if verbose:
        print('\n'.join(out))
    return dict(Cstar=Cstar, A=Aout, X1=X1, Dp=Dp, Dm1=Dm1, Dm2=Dm2, kappa=kappa)


if __name__ == '__main__':
    main()
