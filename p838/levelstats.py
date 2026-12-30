#!/usr/bin/env python3
"""Statistics of a chain838 level file: distribution of W_m, and filtering to a smaller budget.

The kept set of chain838 at size m with budget B is exactly {abstract order types M on m
points with W_m(M) <= B} (the least-W deletion of M has W_{m-1} <= W_m(M)), so the level
file for a smaller budget B' is the subset with W_m <= B'.

usage: levelstats.py LEVEL_FILE                 histogram of floor(W_m)
       levelstats.py LEVEL_FILE B' OUT_FILE     write the subset with W_m <= B' (header budget B')
"""
import sys, struct
from math import comb, gcd
import numpy as np

REC = np.dtype([('w', '<u8', 8), ('c', '<u2', 17), ('pad', 'V6')])


def coef(N, K, m):
    L = 1
    for k in range(4, min(K, m) + 1):
        c = comb(m, k); L = L // gcd(L, c) * c
    return L, {k: comb(N, k) * (L // comb(m, k)) for k in range(4, min(K, m) + 1)}


def main():
    fn = sys.argv[1]
    with open(fn, 'rb') as f:
        m, N, K, cnt = struct.unpack('4i', f.read(16))
        (bud,) = struct.unpack('q', f.read(8))
        recs = np.fromfile(f, dtype=REC, count=cnt)
    L, cf = coef(N, K, m)
    W = np.zeros(cnt, dtype=np.int64)
    for k, v in cf.items():
        W += np.int64(v) * recs['c'][:, k].astype(np.int64)
    print(f"m={m} N={N} K={K} budget={bud} patterns={cnt} L={L}")
    if len(sys.argv) == 2:
        lo = int(W.min() // L)
        for b in range(lo, bud + 1):
            print(f"  W <= {b}: {int((W <= b * L).sum())}")
        return
    b2 = int(sys.argv[2]); out = sys.argv[3]
    sel = recs[W <= b2 * L]
    with open(out, 'wb') as f:
        f.write(struct.pack('4i', m, N, K, len(sel)))
        f.write(struct.pack('q', b2))
        sel.tofile(f)
    print(f"wrote {len(sel)} patterns with W <= {b2} to {out}")


if __name__ == '__main__':
    main()
