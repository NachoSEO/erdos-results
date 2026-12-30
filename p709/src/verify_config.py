#!/usr/bin/env python3
"""Verifier A for Erdos #709 deficient progression configurations.

A configuration file lists N lines "beta delta" (plus a line "k=K" and '#' comments).
It describes N progressions beta + j*delta, 0 <= j < k. The file is a deficient
configuration of type (k, N) when the deltas are pairwise distinct and the layers
Y_j = {beta + j*delta} satisfy |Y_0| + ... + |Y_{k-1}| < N.

With --cert, it also builds the integer certificate of Lemma 1 (CRT embedding) for
the smallest admissible T of the form 1 + q*h with block length > k*M, and counts,
by exact integer arithmetic, the multiples of the N moduli inside the block.

usage: verify_config.py FILE... [--cert [--write-cert OUT]] [--minimal]
       verify_config.py --self-test
"""
import sys
from math import gcd, prod
sys.set_int_max_str_digits(0)


def read_config(path):
    k = None
    pairs = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if line.startswith('k='):
                k = int(line[2:])
                continue
            b, d = line.split()
            pairs.append((int(b), int(d)))
    if k is None:
        raise ValueError(f'{path}: missing k= line')
    return k, pairs


def layer_sizes(k, pairs):
    return [len({b + j * d for b, d in pairs}) for j in range(k)]


def check_config(k, pairs):
    """Return (ok, message, sizes)."""
    deltas = [d for _, d in pairs]
    if len(set(deltas)) != len(deltas):
        return False, 'repeated step', None
    sizes = layer_sizes(k, pairs)
    ok = sum(sizes) < len(pairs)
    return ok, f'N={len(pairs)} layers={sizes} points={sum(sizes)}', sizes


def is_minimal(k, pairs):
    """True if removing any single progression leaves a non-deficient configuration.

    Removing progression i (owning g_i private layer points) gives N-1 progressions
    and S-g_i points, which is deficient iff S - g_i < N - 1. So the configuration is
    minimal iff g_i <= S - N + 1 for every i."""
    from collections import Counter
    cnt = [Counter(b + j * d for b, d in pairs) for j in range(k)]
    S = sum(len(c) for c in cnt)
    N = len(pairs)
    for b, d in pairs:
        g = sum(1 for j in range(k) if cnt[j][b + j * d] == 1)
        if S - g < N - 1:
            return False
    return True


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\x00\x00'[: min(2, n + 1)]
    for p in range(2, int(n ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytearray(len(sieve[p * p::p]))
    return [p for p in range(2, n + 1) if sieve[p]]


def crt(residues, moduli):
    x, m = 0, 1
    for r, n in zip(residues, moduli):
        # solve x + m*t = r (mod n)
        t = ((r - x) * pow(m, -1, n)) % n
        x += m * t
        m *= n
    return x % m, m


def certificate(k, pairs):
    """Lemma 1 embedding. Returns dict with moduli, block (lo, hi) inclusive, count of
    multiples found by direct arithmetic."""
    deltas = [d for _, d in pairs]
    dmin, dmax = min(deltas), max(deltas)
    span = dmax - dmin
    h = prod(primes_upto(max(span, 2)))
    q = 0
    while True:
        q += 1
        T = 1 + q * h
        if T + h * dmin < 2:
            continue
        mods = [T + h * d for _, d in pairs]
        M = max(mods)
        # block: a = max x_{i,-1}, b = min x_{i,k}; relative to X
        lo_rel = max(h * b - m for (b, _), m in zip(pairs, mods))
        hi_rel = min(h * b + k * m for (b, _), m in zip(pairs, mods))
        length = hi_rel - lo_rel - 1
        if length > k * M:
            break
    assert all(gcd(mods[i], mods[j]) == 1 for i in range(len(mods)) for j in range(i + 1, len(mods)))
    X, _ = crt([(-h * b) % m for (b, _), m in zip(pairs, mods)], mods)
    lo, hi = X + lo_rel + 1, X + hi_rel - 1  # inclusive block
    found = set()
    for m in mods:
        first = -(-lo // m) * m
        x = first
        while x <= hi:
            found.add(x - lo)          # offsets from the block start (keeps memory small)
            x += m
    return {'q': q, 'T': T, 'h': h, 'M': M, 'len': hi - lo + 1, 'count': len(found),
            'n': len(mods), 'X_digits': len(str(X)), 'ratio': (hi - lo + 1) / M,
            'mods': mods, 'lo': lo}


def self_test():
    ok = True
    # control 1: the 3x2 grid (k=2), deficient: 6 progressions, 5 points
    grid = [(0, d) for d in (1, 2, 3)] + [(1, d) for d in (-1, 0, 1)]
    grid = [(0, 1), (0, 2), (0, 3), (5, -4), (5, -3), (5, -2)]
    good, msg, _ = check_config(2, grid)
    print('control k=2 grid:', msg, 'deficient' if good else 'NOT deficient')
    ok &= good
    c = certificate(2, grid)
    print('  certificate:', c)
    ok &= c['count'] < c['n'] and c['len'] > 2 * c['M']
    # control 2: repeated step must be rejected
    bad = grid[:-1] + [(7, 1)]
    good, msg, _ = check_config(2, bad)
    print('control repeated step:', msg, '(rejected)' if not good else '(WRONGLY accepted)')
    ok &= not good
    # control 3: a single progression is not deficient
    good, msg, _ = check_config(4, [(0, 1)])
    print('control single progression:', msg)
    ok &= not good
    # control 4: removing a progression from a minimal deficient config breaks it
    good, msg, _ = check_config(2, grid[:-1])
    print('control grid minus one:', msg)
    ok &= not good
    print('SELF-TEST', 'PASS' if ok else 'FAIL')
    return ok


def main(argv):
    if '--self-test' in argv:
        return 0 if self_test() else 1
    want_cert = '--cert' in argv
    want_min = '--minimal' in argv
    out_cert = None
    if '--write-cert' in argv:
        out_cert = argv[argv.index('--write-cert') + 1]
        argv = [a for a in argv if a != out_cert]
    files = [a for a in argv if not a.startswith('--')]
    allok = True
    for path in files:
        k, pairs = read_config(path)
        good, msg, _ = check_config(k, pairs)
        line = f'{path}: k={k} {msg} -> {"DEFICIENT" if good else "NOT deficient"}'
        if good and want_min:
            line += ' single-removal-minimal' if is_minimal(k, pairs) else ' not single-removal-minimal'
        print(line)
        allok &= good
        if good and want_cert:
            c = certificate(k, pairs)
            print(f'   cert: n={c["n"]} q={c["q"]} M~10^{len(str(c["M"]))-1} block length ~10^{len(str(c["len"]))-1} '
                  f'block/M={c["ratio"]:.6f} multiples={c["count"]} X has {c["X_digits"]} digits')
            allok &= c['count'] < c['n'] and c['len'] > k * c['M']
            if out_cert:
                with open(out_cert, 'w') as fh:
                    fh.write(f'# Erdos #709 integer instance from {path} (Lemma 1 embedding).\n'
                             f'# Lines: k, n, block start s, block length L, then the n elements of A.\n'
                             f'# Claim: the L consecutive integers s..s+L-1 (L > k*max(A)) contain fewer than n\n'
                             f'# multiples of elements of A in total, so A has no distinct multiples there.\n')
                    fh.write(f'{k}\n{c["n"]}\n{c["lo"]}\n{c["len"]}\n')
                    for m in c['mods']:
                        fh.write(f'{m}\n')
                print(f'   wrote {out_cert}')
    print('ALL OK' if allok else 'FAILURE')
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
