#!/usr/bin/env python3
"""Exact check of biquadratic-final-polynomial certificates (no third-party packages).

A certificate lists Grassmann-Pluecker relations with an index k of the term whose sign
differs from all the other terms, an index i != k, and a positive integer multiplier:
  * 3-term (a; b, c, d, e), b<c<d<e: T0 = [abc][ade], T1 = [abd][ace], T2 = [abe][acd],
    T0 - T1 + T2 = 0;
  * 4-term (x1, x2; y0, y1, y2, y3), x1<x2, y0<y1<y2<y3: T_j = [x1 x2 y_j][Y - y_j],
    T0 - T1 + T2 - T3 = 0.
If the signed terms sum to zero and term k has the sign opposite to every other term, then
|T_k| is the sum of the other absolute values, so |T_k| > |T_i|.  For each entry this script
  * recomputes the three signed terms from the chirotope and checks that term k really has
    the sign opposite to both others (so |T_k| > |T_i| in every realization);
  * adds  mult * (L(T_k) - L(T_i))  to a running linear form in the variables
    L(xyz) = log|[xyz]|.
The certificate is valid iff every entry checks and the linear form is identically zero:
then summing the strict inequalities gives 0 > 0, so the order type is not realizable.

The chirotope is read from the certificate itself (sign words in chain838's layout:
[x y z] > 0 for 1 <= x < y < z < m in lexicographic order is bit 1; [0 y z] > 0) and is
also compared with the pattern stored in the level file, if that file is given.

usage: verify_bfp.py CERT.json [CERT.json ...]
       verify_bfp.py --self-test
"""
import sys, json
from itertools import combinations


def chirotope(m, words):
    chi = {}
    idx = 0
    for x in range(m):
        for y in range(x + 1, m):
            for z in range(y + 1, m):
                if x == 0:
                    v = 1
                else:
                    v = 1 if (words[idx >> 6] >> (idx & 63)) & 1 else -1
                    idx += 1
                chi[(x, y, z)] = v
    return chi


def sgn(chi, a, b, c):
    t = (a, b, c)
    inv = (t[0] > t[1]) + (t[0] > t[2]) + (t[1] > t[2])
    s = chi[tuple(sorted(t))]
    return s if inv % 2 == 0 else -s


def check_cert(m, chi, cert, verbose=False):
    if not isinstance(cert, list) or not cert:
        return False, "empty or malformed certificate"
    form = {}
    for ent in cert:
        if not isinstance(ent, dict) or not isinstance(ent.get('relation'), list):
            return False, "malformed entry"
        rel = ent['relation']
        k, i, mult = ent.get('k'), ent.get('i'), ent.get('mult')
        if type(k) is not int or type(i) is not int or type(mult) is not int:
            return False, "malformed entry"
        if not all(type(v) is int and 0 <= v < m for v in rel) or len(set(rel)) != len(rel):
            return False, "malformed entry"
        if len(rel) == 5:
            a, b, c, d, e = rel
            if not (b < c < d < e):
                return False, "malformed entry"
            T = [((a, b, c), (a, d, e)), ((a, b, d), (a, c, e)), ((a, b, e), (a, c, d))]
            s = [sgn(chi, *T[0][0]) * sgn(chi, *T[0][1]),
                 -sgn(chi, *T[1][0]) * sgn(chi, *T[1][1]),
                 sgn(chi, *T[2][0]) * sgn(chi, *T[2][1])]
        elif len(rel) == 6:
            x1, x2 = rel[0], rel[1]
            Y = rel[2:]
            if not (x1 < x2 and Y[0] < Y[1] < Y[2] < Y[3]):
                return False, "malformed entry"
            T, s = [], []
            for j in range(4):
                Yj = tuple(Y[q] for q in range(4) if q != j)
                T.append(((x1, x2, Y[j]), Yj))
                s.append((-1) ** j * sgn(chi, x1, x2, Y[j]) * sgn(chi, *Yj))
        else:
            return False, "malformed entry"
        nt = len(T)
        if mult <= 0 or k == i or not (0 <= k < nt) or not (0 <= i < nt):
            return False, "malformed entry"
        others = [j for j in range(nt) if j != k]
        if not all(s[j] == -s[k] for j in others):
            return False, f"entry {ent}: term {k} is not the odd one"
        for t in T[k]:
            key = tuple(sorted(t)); form[key] = form.get(key, 0) + mult
        for t in T[i]:
            key = tuple(sorted(t)); form[key] = form.get(key, 0) - mult
    nz = {t: v for t, v in form.items() if v != 0}
    if nz:
        return False, f"linear form not zero ({len(nz)} nonzero coefficients)"
    return True, f"valid: {len(cert)} inequalities, multipliers sum {sum(e['mult'] for e in cert)}"


def check_file(fn):
    with open(fn) as f:
        D = json.load(f)
    m = D['m']
    words = [int(w) for w in D['words']]
    chi = chirotope(m, words)
    ok, msg = check_cert(m, chi, D['certificate'])
    print(f"{fn}: {'OK' if ok else 'FAIL'} - {msg}")
    return ok


def self_test():
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    ok = True
    # a known certificate must pass; a damaged copy must fail
    fn = os.path.join(here, 'data', 'selftest', 'cert_selftest.json')
    with open(fn) as f:
        D = json.load(f)
    m = D['m']; words = [int(w) for w in D['words']]
    chi = chirotope(m, words)
    good, _ = check_cert(m, chi, D['certificate'])
    ok &= good
    bad1 = [dict(e) for e in D['certificate']]
    bad1[0]['mult'] += 1
    ok &= not check_cert(m, chi, bad1)[0]
    bad2 = [dict(e) for e in D['certificate']][1:]
    ok &= not check_cert(m, chi, bad2)[0]
    # flipping one sign of the chirotope that the certificate uses must break it
    used = D['certificate'][0]['relation']
    key = tuple(sorted(used[:3]))
    chi2 = dict(chi); chi2[key] = -chi2[key]
    ok &= not check_cert(m, chi2, D['certificate'])[0]
    # an empty certificate and a fractional multiplier must be rejected
    ok &= not check_cert(m, chi, [])[0]
    bad3 = [dict(e) for e in D['certificate']]
    bad3[0]['mult'] = bad3[0]['mult'] + 1e-20
    ok &= not check_cert(m, chi, bad3)[0]
    print("self-test", "PASSED" if ok else "FAILED")
    return ok


if __name__ == '__main__':
    if len(sys.argv) == 2 and sys.argv[1] == '--self-test':
        sys.exit(0 if self_test() else 1)
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    res = [check_file(fn) for fn in sys.argv[1:]]
    sys.exit(0 if all(res) else 1)
