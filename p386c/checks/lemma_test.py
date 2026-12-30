"""Empirical sanity test of the balance lemma (no consecutive-prime assumption needed).

For every 2 <= k <= KMAX and every n1(k) <= n <= NMAX such that C(n,k) has no prime factor <= k
("good"), let P = least and Y = largest prime factor of C(n,k), r_i = (n-i)/s_i the k-rough part
of n-i, M = max Omega(r_i).  The lemma (README, Lemma 2) says
        (Y/P)^M  >  min(R_k, P/L_k) * (1 - k/n).
We also test the sub-claims s_i | L_k and prod s_i = k!.
A negative control replaces R_k by a larger value and must produce violations.
"""
import sys, math, json
from fractions import Fraction
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'src'))
from params import params

def spf_table(n):
    spf = list(range(n + 1))
    for p in range(2, math.isqrt(n) + 1):
        if spf[p] == p:
            for m in range(p * p, n + 1, p):
                if spf[m] == m:
                    spf[m] = p
    return spf

def factor(m, spf):
    f = {}
    while m > 1:
        p = spf[m]
        f[p] = f.get(p, 0) + 1
        m //= p
    return f

def run(KMAX, NMAX, R_override=None):
    spf = spf_table(NMAX)
    tested = viol = 0
    worst = None
    for k in range(2, KMAX + 1):
        pr = params(k)
        L, R, n1 = pr['L'], Fraction(pr['R']), pr['n1']
        if R_override is not None:
            R = R * R_override
        fk = math.factorial(k)
        for n in range(max(n1, 2 * k), NMAX + 1):
            facs = [factor(n - i, spf) for i in range(k)]
            # goodness: sum of v_p over window equals v_p(k!) for all p <= k
            ok = True
            s = []
            r = []
            for f in facs:
                sv = 1
                for p, e in f.items():
                    if p <= k:
                        sv *= p ** e
                s.append(sv)
            if math.prod(s) != fk:
                continue  # some p <= k divides C(n,k)
            tested += 1
            for i, sv in enumerate(s):
                assert L % sv == 0, (n, k, sv)
            big = [p for f in facs for p in f if p > k]
            P, Y = min(big), max(big)
            M = max(sum(e for p, e in f.items() if p > k) for f in facs)
            lhs = Fraction(Y, P) ** M
            rhs = min(R, Fraction(P, L)) * (1 - Fraction(k, n))
            slack = float(lhs / rhs)
            if worst is None or slack < worst[0]:
                worst = (slack, n, k, P, Y, M)
            if not lhs > rhs:
                viol += 1
    return tested, viol, worst

if __name__ == "__main__":
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    t, v, w = run(KMAX, NMAX)
    print(f"lemma test k<= {KMAX}, n<= {NMAX}: good pairs tested {t}, violations {v}, min slack {w}")
    assert v == 0
    # negative control: inflate R_k by 3/2 -> the inequality should fail somewhere
    t2, v2, w2 = run(KMAX, min(NMAX, 50000), R_override=Fraction(3, 2))
    print(f"negative control (R_k * 3/2): tested {t2}, violations {v2}")
    assert v2 > 0
    print("LEMMA TEST PASS")
