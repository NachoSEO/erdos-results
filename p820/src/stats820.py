"""Summary statistics of the H(n) table (printed into README / submission).

Usage: python3 stats820.py data/H820_1_50000.txt
"""
import collections
import math
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60


def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def fermat_primes(n):
    out = set()
    d = 1
    while d * d <= n:
        if n % d == 0:
            for e in (d, n // d):
                if is_prime(e + 1):
                    out.add(e + 1)
        d += 1
    return sorted(out)


def main(path):
    rows = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        x = line.split()
        rows.append((int(x[0]), int(x[1]), int(x[2])))
    rows.sort()
    N = rows[-1][0]
    print(f"rows: {len(rows)}, n = {rows[0][0]} .. {N}")
    H = {n: h for n, h, _ in rows}
    K = {n: k for n, _, k in rows}
    cnt = collections.Counter(H.values())
    print("distinct values of H:", len(cnt))
    print("most frequent:", cnt.most_common(8))
    for bound in (10000, 20000, 30000, 40000, 50000):
        if bound <= N:
            print(f"#{{n <= {bound}: H(n) = 3}} =", sum(1 for n in H if n <= bound and H[n] == 3))
    print("k(n) = 2 for", sum(1 for n in K if K[n] == 2), "values of n")
    for t in (10 ** 6, 10 ** 12, 10 ** 20, 10 ** 30, 10 ** 40):
        print(f"H(n) > {t:.0e}:", sum(1 for n in H if H[n] > t))
    odd_max = max(H[n] for n in H if n % 2 == 1)
    print("max over odd n:", odd_max, [n for n in H if n % 2 == 1 and H[n] == odd_max])
    # records
    print("records (n, H(n), omega, H/sqrt(P) - 1, c(n)) with n > 10000:")
    best = 0
    recs = []
    for n, h, k in rows:
        if h > best:
            best = h
            recs.append(n)
    worst_ratio = []
    cmax = (0, None)
    for n in H:
        if n < 16:
            continue
        c = math.log(math.log(H[n])) * math.log(math.log(n)) / math.log(n) if H[n] > 2 else 0
        if c > cmax[0]:
            cmax = (c, n)
    for n in recs:
        if n <= 10000:
            continue
        ps = fermat_primes(n)
        P = math.prod(ps)
        ratio = Decimal(H[n]) / Decimal(P).sqrt() - 1
        c = math.log(math.log(H[n])) * math.log(math.log(n)) / math.log(n)
        print(f"  {n} {H[n]} omega={len(ps)} ratio-1={float(ratio):.3g} c={c:.4f}")
    print("max c(n) = loglog H * loglog n / log n over 16 <= n <=", N, ":", f"{cmax[0]:.4f}", "at n =", cmax[1])
    # H(n)/sqrt(P(n)) for large omega
    stats = []
    for n in H:
        if n % 2:
            continue
        ps = fermat_primes(n)
        if len(ps) >= 20:
            P = math.prod(ps)
            stats.append((len(ps), float(Decimal(H[n]) / Decimal(P).sqrt()), n))
    for w in (20, 25, 30, 35, 40):
        sub = [r for r in stats if r[0] >= w]
        if sub:
            print(f"omega >= {w}: {len(sub)} values of n, max H/sqrt(P) = {max(r[1] for r in sub):.8f}, "
                  f"min = {min(r[1] for r in sub):.12f} at n = {min(sub, key=lambda r: r[1])[2]}")
    print("maximum H:", max(H.values()), "at n =", max(H, key=H.get))


if __name__ == "__main__":
    main(sys.argv[1])
