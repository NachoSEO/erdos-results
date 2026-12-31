#!/usr/bin/env python3
"""Independent verifier for upper bounds on the quadratic Golomb profile (Erdos #1191).

    rho_n = min over Golomb rulers 0 = b_0 < b_1 < ... < b_n of max_{1<=k<=n} b_k / k^2.

It reads data/witnesses.txt (one ruler per line, marks comma-separated, '#' lines ignored) and
checks, with exact integers and fractions.Fraction only:
  * b_0 = 0 and the marks strictly increase;
  * all positive differences b_j - b_i (i < j) are distinct (Golomb); as a second test, written
    separately, all sums b_i + b_j (i <= j) are distinct (the equivalent Sidon condition);
  * the prefix maxima M_n = max_{k<=n} b_k / k^2.
A prefix of a Golomb ruler is a Golomb ruler, so a witness with N + 1 marks gives rho_n <= M_n for
every n <= N. For each n in data/claimed_bounds.csv the claimed bound must equal the minimum of M_n
over the witnesses, and it must be strictly below the best earlier bound we found
(data/prior_bounds.csv), after the monotonicity reduction prior_eff(n) = min_{m >= n} prior(m),
which is valid because rho_n <= rho_m for n <= m.

Usage: python3 verify.py              full check, prints ALL CHECKS PASS
       python3 verify.py --self-test  negative controls must all be rejected, prints SELF-TEST PASS
Python 3 standard library only. Shares no code with the search programs in src/."""
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))


class Rejected(Exception):
    pass


def read_witnesses(path):
    rulers = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                rulers.append([int(x) for x in line.split(',')])
    return rulers


def read_csv_fractions(path, col):
    table = {}
    with open(path) as f:
        header = next(f)
        for line in f:
            parts = [p.strip() for p in line.strip().split(',')]
            if len(parts) > col and parts[0]:
                table[int(parts[0])] = Fraction(parts[col])
    return table


def golomb_by_differences(b):
    seen = set()
    for j in range(1, len(b)):
        for i in range(j):
            d = b[j] - b[i]
            if d <= 0:
                raise Rejected(f'non-positive difference b_{j} - b_{i} = {d}')
            if d in seen:
                raise Rejected(f'repeated difference {d}')
            seen.add(d)
    return len(seen)


def sidon_by_sums(b):
    seen = set()
    for j in range(len(b)):
        for i in range(j + 1):
            s = b[i] + b[j]
            if s in seen:
                raise Rejected(f'repeated sum {s}')
            seen.add(s)


def check_ruler(b):
    if not b or b[0] != 0:
        raise Rejected('b_0 != 0')
    for i in range(len(b) - 1):
        if b[i] >= b[i + 1]:
            raise Rejected(f'marks not strictly increasing at index {i + 1}')
    nd = golomb_by_differences(b)
    if nd != len(b) * (len(b) - 1) // 2:
        raise Rejected('wrong number of differences')
    sidon_by_sums(b)
    return nd


def prefix_maxima(b):
    out, m = {}, Fraction(0)
    for k in range(1, len(b)):
        m = max(m, Fraction(b[k], k * k))
        out[k] = m
    return out


def run(witnesses, claimed, prior, verbose=True):
    best = {}
    for idx, b in enumerate(witnesses):
        nd = check_ruler(b)
        if verbose:
            print(f'witness {idx + 1}: {len(b)} marks, b_n = {b[-1]}, {nd} distinct differences, sums distinct: OK')
        for n, m in prefix_maxima(b).items():
            if n not in best or m < best[n]:
                best[n] = m
    eff, run_min = {}, None
    for n in sorted(prior, reverse=True):
        run_min = prior[n] if run_min is None else min(run_min, prior[n])
        eff[n] = run_min
    if not claimed:
        raise Rejected('no claims')
    for n, c in sorted(claimed.items()):
        if n not in best:
            raise Rejected(f'n={n}: no witness with at least n+1 marks')
        if best[n] != c:
            raise Rejected(f'n={n}: claimed {c} but the witnesses give {best[n]}')
        if n not in eff:
            raise Rejected(f'n={n}: no prior bound recorded at or above n')
        if not c < eff[n]:
            raise Rejected(f'n={n}: claimed {c} is not strictly below the prior bound {eff[n]}')
        if verbose:
            print(f'n={n}: rho_n <= {c} = {float(c):.6f}   prior {eff[n]} = {float(eff[n]):.6f}')
    return best


def self_test(W, C, P):
    controls = []
    # 1. a non-Golomb ruler: shift one mark so that two differences coincide
    w = max(range(len(W)), key=lambda i: len(W[i]))
    b = list(W[w])
    b[3] = b[2] + (b[1] - b[0])            # b_3 - b_2 = b_1 - b_0 = 1 (and b_2 < b_3 < b_4 holds)
    controls.append(('non-Golomb ruler (repeated difference)', W[:w] + [b] + W[w + 1:], C, P))
    # 2. a wrong bound: one claim lowered by 1/10^6
    n0 = max(C)
    C2 = dict(C); C2[n0] = C[n0] - Fraction(1, 10 ** 6)
    controls.append(('claimed bound smaller than the witness gives', W, C2, P))
    # 3. a wrong bound: one claim raised by 1/10^6 (not what the witnesses give)
    n1 = min(C)
    C3 = dict(C); C3[n1] = C[n1] + Fraction(1, 10 ** 6)
    controls.append(('claimed bound larger than the witness gives', W, C3, P))
    # 4. marks out of order
    b = list(W[w]); b[5], b[6] = b[6], b[5]
    controls.append(('marks out of order', W[:w] + [b] + W[w + 1:], C, P))
    # 5. b_0 != 0
    b = [x + 1 for x in W[w]]
    controls.append(('b_0 = 1', W[:w] + [b] + W[w + 1:], C, P))
    # 6. a claim that only ties the prior bound
    P6 = dict(P); P6[n0] = C[n0]
    controls.append(('prior bound equal to the claim', W, C, P6))
    # 7. a claim with no witness long enough
    C7 = dict(C); nmax = max(len(x) for x in W); C7[nmax] = Fraction(3)
    controls.append(('claim beyond the longest witness', W, C7, P))
    ok = True
    for name, w_, c_, p_ in controls:
        try:
            run(w_, c_, p_, verbose=False)
            print(f'CONTROL NOT REJECTED: {name}')
            ok = False
        except Rejected as e:
            print(f'control rejected as expected ({name}): {e}')
    run(W, C, P, verbose=False)
    print('positive control (unmodified data) passes')
    return ok


def main():
    W = read_witnesses(os.path.join(HERE, 'data', 'witnesses.txt'))
    C = read_csv_fractions(os.path.join(HERE, 'data', 'claimed_bounds.csv'), 1)
    P = read_csv_fractions(os.path.join(HERE, 'data', 'prior_bounds.csv'), 1)
    if '--self-test' in sys.argv:
        ok = self_test(W, C, P)
        print('SELF-TEST PASS' if ok else 'SELF-TEST FAIL')
        sys.exit(0 if ok else 1)
    try:
        run(W, C, P)
    except Rejected as e:
        print('FAIL:', e)
        sys.exit(1)
    print(f'{len(C)} claimed bounds checked against {len(W)} witnesses')
    print('ALL CHECKS PASS')


if __name__ == '__main__':
    main()
