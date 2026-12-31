#!/usr/bin/env python3
"""Computer checks for the general theorem near the threshold (see README, "Theorem").

  (A) For every configuration (k distinct integers b_1<...<b_k, all pairwise sums in [1,2N]):
        k-1 <= N <= 2k-5 :  N is a pairwise sum;
        N = 2k-4          :  N-1 or N+1 is a pairwise sum;
        N = 2k-3          :  2, N or N+2 is a pairwise sum.
      Checked by enumerating all configurations, k = 3..KMAX (pure Python, independent of src/ and brute.c).
  (B) The explicit configurations used in the proof are configurations in [1,2N] and avoid the stated sum,
      for k = 6..200: the shifted runs s, s+1, ..., s+k-1 (0 <= s <= k-3) and the three special ones at N = 2k-4.
  (C) Exact tau_k(N) = 2N - a_k(N) for k = 4..KB, 1 <= N <= 2k-2 from ./brute (no SAT), compared with the formula
      0 (N<=k-2), 1 (k-1<=N<=2k-5), 2 (N=2k-4), and with the computed values 3 at N=2k-3, 2k-2.
Usage: python3 thm_check.py [--self-test] [KMAX] [KB]
"""
import sys, itertools, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))


def configurations(k, N):
    M = 2 * N
    out = []
    b = []

    def rec(lo):
        if len(b) == k:
            out.append(tuple(b)); return
        x = lo
        while True:
            if b and x + b[-1] > M: return
            if not b and 2 * x + 1 > M: return
            if all(1 <= x + y <= M for y in b):
                b.append(x); rec(x + 1); b.pop()
            x += 1
    rec(1 - M)
    return out


def sums(t):
    return {x + y for x, y in itertools.combinations(t, 2)}


def is_config(t, k, N):
    return len(t) == k and len(set(t)) == k and all(1 <= s <= 2 * N for s in sums(t))


def hit_set(k, N):
    if k - 1 <= N <= 2 * k - 5: return {N}
    if N == 2 * k - 4: return {N - 1, N + 1}
    if N == 2 * k - 3: return {2, N, N + 2}
    return None


def check_A(kmax, hit=hit_set):
    ok = True
    for k in range(3, kmax + 1):
        for N in range(1, 2 * k - 2):
            H = hit(k, N)
            C = configurations(k, N)
            if N <= k - 2:
                good = (len(C) == 0)
            else:
                good = len(C) > 0 and all(sums(t) & H for t in C)
            ok &= good
            if not good: print(f'  (A) FAIL k={k} N={N}')
        print(f'  (A) k={k}: N=1..{2*k-3} ok' if ok else f'  (A) k={k}: failure', flush=True)
    return ok


def special_configs(k):
    """The configurations used in the proof at N = 2k-4 (k >= 6): (configuration, sum it avoids)."""
    N = 2 * k - 4
    out = [((s,) + tuple(range(s + 1, s + k)), None) for s in range(0, k - 2)]
    out.append(((-2,) + tuple(range(k - 2, 2 * k - 4)) + (2 * k - 4,), N))          # avoids N
    out.append(((-3,) + tuple(range(k - 2, 2 * k - 4)) + (2 * k - 4,), N - 1))      # avoids N-1
    out.append((tuple(range(0, k - 1)) + (2 * k - 2,), N + 1))                       # avoids N+1
    return out


def check_B(kmax=200):
    ok = True
    for k in range(6, kmax + 1):
        N = 2 * k - 4; M = 2 * N
        covered = set()
        for t, avoid in special_configs(k):
            if not is_config(t, k, N): ok = False; print('  (B) not a configuration', k, t); continue
            S = sums(t)
            if avoid is not None and avoid in S: ok = False; print('  (B) does not avoid', k, t, avoid)
            covered |= set(range(1, M + 1)) - S
        if covered != set(range(1, M + 1)):
            ok = False; print('  (B) some x in [1,2N] is in every listed configuration', k, sorted(set(range(1, M + 1)) - covered))
    print('  (B) k=6..%d: every x in [1,2N] (N=2k-4) is avoided by a listed configuration: %s' % (kmax, 'ok' if ok else 'FAIL'))
    return ok


def check_C(kb):
    exe = os.path.join(HERE, 'brute')
    if not os.path.exists(exe):
        subprocess.run(['cc', '-O2', '-o', exe, os.path.join(HERE, 'brute.c')], check=True)
    ok = True
    for k in range(4, kb + 1):
        row = []
        for N in range(1, 2 * k - 1):
            out = subprocess.run([exe, str(k), str(N)], capture_output=True, text=True).stdout
            tau = int(out.split('tau=')[1].split()[0])
            want = 0 if N <= k - 2 else 1 if N <= 2 * k - 5 else 2 if N == 2 * k - 4 else None
            if want is not None and tau != want: ok = False; print('  (C) FAIL', k, N, tau, want)
            row.append(tau)
        print(f'  (C) k={k}: tau_k(N), N=1..{2*k-2}: {row}   g_k(N)=N+1-tau: {[N+1-t for N,t in zip(range(1,2*k-1),row)]}', flush=True)
    return ok


def self_test():
    print('self-test (each line must say REJECTED):')
    # wrong hitting set at N = 2k-5 (use N-1 instead of N)
    bad = lambda k, N: {N - 1} if k - 1 <= N <= 2 * k - 5 else hit_set(k, N)
    print('  hitting set {N-1} instead of {N}:', 'REJECTED' if not check_A_quiet(7, bad) else 'ACCEPTED (BAD)')
    bad2 = lambda k, N: {N} if k - 1 <= N <= 2 * k - 4 else hit_set(k, N)
    print('  claim "N is a sum" extended to N = 2k-4:', 'REJECTED' if not check_A_quiet(7, bad2) else 'ACCEPTED (BAD)')
    bad3 = lambda k, N: {2, N} if N == 2 * k - 3 else hit_set(k, N)
    print('  dropping N+2 from the triple at N = 2k-3:', 'REJECTED' if not check_A_quiet(7, bad3) else 'ACCEPTED (BAD)')
    t = (-1,) + tuple(range(5, 10)) + (10,)   # k=7, N=10: -1+... sums include 4..; a non-configuration check
    print('  is_config rejects a tuple with sum 0:', 'REJECTED' if not is_config((-1, 1, 2, 3, 4, 5, 6), 7, 10) else 'ACCEPTED (BAD)')


def check_A_quiet(kmax, hit):
    for k in range(3, kmax + 1):
        for N in range(k - 1, 2 * k - 2):
            H = hit(k, N)
            if not all(sums(t) & H for t in configurations(k, N)): return False
    return True


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x.isdigit()]
    if '--self-test' in sys.argv: self_test(); sys.exit(0)
    kmax = int(a[0]) if a else 10
    kb = int(a[1]) if len(a) > 1 else 10
    r = check_A(kmax) & check_B() & check_C(kb)
    print('ALL OK' if r else 'SOME CHECK FAILED'); sys.exit(0 if r else 1)
