#!/usr/bin/env python3
"""Independent verifier for the rho_n upper bounds (Erdos #1191, quadratic Golomb profile).

rho_n = min over Golomb rulers 0 = b_0 < b_1 < ... < b_n of max_{1<=k<=n} b_k / k^2.

For every witness ruler in data/witnesses.txt this script checks, with exact integers and
Fractions only:
  * b_0 = 0 and the marks strictly increase;
  * all n(n+1)/2 positive differences b_j - b_i (i < j) are distinct (Golomb), and, as a second
    independent check, all pair sums b_i + b_j (i <= j) are distinct (equivalent Sidon test);
  * the prefix maxima M_n = max_{k<=n} b_k/k^2.
A prefix of a Golomb ruler is a Golomb ruler, so a witness of length N gives rho_n <= M_n for
every n <= N.  The claimed table data/claimed_bounds.csv must equal the minimum over witnesses,
and each claimed bound must be strictly below the best previously published bound for that n
(data/prior_bounds.csv, taking monotonicity rho_n <= rho_m for n <= m into account).

Usage: python3 verify.py            (full check)
       python3 verify.py --self-test (negative controls must all be rejected)
Standard library only."""
import sys, os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))

def read_witnesses(path):
    rulers = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            rulers.append([int(x) for x in line.split(',')])
    return rulers

def check_ruler(b):
    if b[0] != 0:
        raise ValueError('b_0 != 0')
    if any(b[i] >= b[i + 1] for i in range(len(b) - 1)):
        raise ValueError('marks not strictly increasing')
    diffs = set()
    for j in range(len(b)):
        for i in range(j):
            d = b[j] - b[i]
            if d in diffs:
                raise ValueError(f'repeated difference {d}')
            diffs.add(d)
    sums = set()
    for j in range(len(b)):
        for i in range(j + 1):
            s = b[i] + b[j]
            if s in sums:
                raise ValueError(f'repeated sum {s}')
            sums.add(s)
    return len(diffs)

def prefix_maxima(b):
    out, m = {}, Fraction(0)
    for k in range(1, len(b)):
        m = max(m, Fraction(b[k], k * k))
        out[k] = m
    return out

def read_table(path, col=1):
    t = {}
    with open(path) as f:
        next(f)
        for line in f:
            parts = line.strip().split(',')
            if len(parts) > col:
                t[int(parts[0])] = Fraction(parts[col])
    return t

def run(witnesses, claimed, prior, verbose=True):
    best = {}
    for idx, b in enumerate(witnesses):
        nd = check_ruler(b)
        if verbose:
            print(f'witness {idx}: {len(b)} marks, b_n = {b[-1]}, {nd} distinct differences: OK')
        for n, m in prefix_maxima(b).items():
            if n not in best or m < best[n]:
                best[n] = m
    # effective prior bound: min over m >= n of published bounds (monotonicity)
    eff = {}
    run_min = None
    for n in sorted(prior, reverse=True):
        run_min = prior[n] if run_min is None else min(run_min, prior[n])
        eff[n] = run_min
    for n, c in sorted(claimed.items()):
        if n not in best:
            raise ValueError(f'n={n}: no witness of length >= n')
        if best[n] != c:
            raise ValueError(f'n={n}: claimed {c} but witnesses give {best[n]}')
        if n in eff and not c < eff[n]:
            raise ValueError(f'n={n}: claimed {c} is not below the prior bound {eff[n]}')
        if verbose:
            pb = f'{eff[n]} = {float(eff[n]):.6f}' if n in eff else 'none published'
            print(f'n={n}: rho_n <= {c} = {float(c):.6f}   (prior: {pb})')
    return True

def main():
    W = read_witnesses(os.path.join(HERE, 'data', 'witnesses.txt'))
    C = read_table(os.path.join(HERE, 'data', 'claimed_bounds.csv'))
    P = read_table(os.path.join(HERE, 'data', 'prior_bounds.csv'))
    if '--self-test' in sys.argv:
        controls = []
        # 1. repeated difference: move one mark onto a value creating a repeat
        b = list(W[0]); b[3] = b[2] + (b[1] - b[0]) if b[2] + b[1] < b[4] else b[3]
        controls.append(('repeated difference', [b] + W[1:], C, P))
        # 2. claim one bound slightly too small
        n0 = min(C); C2 = dict(C); C2[n0] = C[n0] - Fraction(1, 10**6)
        controls.append(('claimed bound below witness', W, C2, P))
        # 3. non-increasing marks
        b = list(W[0]); b[5], b[6] = b[6], b[5]
        controls.append(('marks out of order', [b] + W[1:], C, P))
        # 4. a claim that does not beat the prior bound
        n4 = max(n for n in C if n in P); P4 = dict(P); P4[n4] = C[n4]
        controls.append(('prior bound equal to the claim', W, C, P4))
        # 5. b_0 != 0
        b = [x + 1 for x in W[0]]
        controls.append(('b_0 = 1', [b] + W[1:], C, P))
        ok = True
        for name, w, c, p in controls:
            try:
                run(w, c, p, verbose=False)
                print(f'CONTROL NOT REJECTED: {name}'); ok = False
            except ValueError as e:
                print(f'control rejected as expected ({name}): {e}')
        # positive control: unmodified data passes
        run(W, C, P, verbose=False)
        print('positive control (unmodified data) passes')
        print('SELF-TEST PASS' if ok else 'SELF-TEST FAIL')
        sys.exit(0 if ok else 1)
    run(W, C, P)
    print('ALL CHECKS PASS')

if __name__ == '__main__':
    main()
