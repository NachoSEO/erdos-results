"""Exact check of block-search survivors.

For each survivor block [pa, pb] for k: T = product of all primes in [pa, pb] (exact integer).
C(n,k) = T  <=>  n(n-1)...(n-k+1) = k! T.  Since (n-k+1)^k <= k! T <= n^k, n lies in
[r, r+k-1] with r = floor((k! T)^(1/k)); each candidate is tested exactly.
Prints every exact solution, marking those with n >= 2k (the problem's range k <= n/2).
usage: exact.py surv_file [surv_file ...]
"""
import sys, math

def iroot(x, k):
    """floor(x^(1/k)) by integer Newton iteration from above."""
    if x < 2:
        return x
    r = 1 << (x.bit_length() // k + 1)
    while True:
        nr = ((k - 1) * r + x // r ** (k - 1)) // k
        if nr >= r:
            break
        r = nr
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for p in range(2, math.isqrt(n) + 1):
        if s[p]:
            s[p * p::p] = bytearray(len(range(p * p, n + 1, p)))
    return [i for i in range(n + 1) if s[i]]

def falling(n, k):
    r = 1
    for i in range(k):
        r *= n - i
    return r

def check_file(fn):
    rows, k = [], None
    for line in open(fn):
        if line.startswith('#'):
            if 'k=' in line and k is None:
                k = int(line.split('k=')[1].split()[0])
            continue
        pa, pb, _ = line.split()
        rows.append((int(pa), int(pb)))
    if not rows:
        return k, 0, []
    P = primes_upto(max(pb for _, pb in rows))
    idx = {p: i for i, p in enumerate(P)}
    fk = math.factorial(k)
    sols = []
    for pa, pb in rows:
        T = math.prod(P[idx[pa]:idx[pb] + 1])
        target = fk * T
        r = iroot(target, k)
        for n in range(max(r, k), r + k):
            if falling(n, k) == target:
                assert math.comb(n, k) == T
                sols.append((n, k, pa, pb, n >= 2 * k))
    return k, len(rows), sols

if __name__ == "__main__":
    for fn in sys.argv[1:]:
        k, nrows, sols = check_file(fn)
        inr = [(n, kk) for n, kk, pa, pb, ok in sols if ok]
        out = [(n, kk) for n, kk, pa, pb, ok in sols if not ok]
        print(f"{fn}: k={k} survivors={nrows} exact solutions with n>=2k: {inr}  (n<2k, i.e. symmetric/out of range: {out})")
