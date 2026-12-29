#!/usr/bin/env python3
"""make_tables.py -- build data/census.tsv, data/census_exact.txt and data/records.tsv
from the scan outputs in data/ (run after run.sh's scans; needs ./exact933)."""
import os
import subprocess
import sys

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import verify933 as V  # noqa: E402

DATA = V.DATA

# census: every row of the main pass with n > 10^300000 and f >= 2*10^4, sorted by n
_, rows = V.load_scan([os.path.join(DATA, f) for f in ("main_A_lo.txt", "main_A_hi.txt")])
cen = sorted((v[0], key) for key, v in rows.items()
             if v[0] > V.D_PRIOR and 10 ** v[1] >= V.CENSUS_FMIN)
inp = "".join(f"{key[0]} {key[1]} {key[2]}\n" for _, key in cen)
res = subprocess.run([os.path.join(HERE, "exact933"), str(V.D_MAIN)], input=inp,
                     capture_output=True, text=True, check=True)
with open(os.path.join(DATA, "census_exact.txt"), "w") as fh:
    fh.write(res.stdout)
ex = [ln.split() for ln in res.stdout.splitlines()]
assert len(ex) == len(cen)
with open(os.path.join(DATA, "census.tsv"), "w") as fh:
    fh.write("# every n with 10^300000 < n <= 10^2000000 and f(n) >= 20000, sorted by n\n")
    fh.write("# l\tk\tcase\tlog10_n\tf\tdigits\trun_len\n")
    fh.write("# case A: 2^k || n, 3^l || n+1, n = (3^-l mod 2^k)*3^l - 1;"
             " case B: 3^l || n, 2^k || n+1, n = (2^k - (3^-l mod 2^k))*3^l\n")
    for (lg, key), e in zip(cen, ex):
        assert (int(e[0]), int(e[1]), e[2]) == key[:3]
        lg_e = float(e[4])
        assert min(lg_e % 1, 1 - lg_e % 1) > 1e-6     # digit count is unambiguous
        fh.write(f"{key[0]}\t{key[1]}\t{key[2]}\t{e[4]}\t{e[5]}\t{int(lg_e) + 1}\t{key[4]}\n")

# records: 1-8 as published in zs28we (checked by verify933 [2]); 9-14 from the 10^300000 pass
first8 = [(1, 1, "A"), (15, 14, "B"), (22, 13, "A"), (41, 11, "B"),
          (18, 32, "A"), (30, 29, "B"), (29, 56, "B"), (423, 15, "A")]
_, r3 = V.load_scan([os.path.join(DATA, "check300k_A.txt")])
srt = sorted((v[0], 10 ** v[1], key) for key, v in r3.items() if v[0] > 300)
lg8, f8 = V.exact_row(15, 423, "A", V.D_MAIN)
nxt = [(key[1], key[0], key[2]) for _, _, key in V.chain(srt, float(f8))]
recs = first8 + nxt
with open(os.path.join(DATA, "records.tsv"), "w") as fh:
    fh.write("# all strict records of f(n) = 2^k 3^l/(n ln n) for 2 <= n <= 10^2000000\n")
    fh.write("# rank\tk\tl\tcase\tlog10_n\tf\n")
    for i, (k, l, c) in enumerate(recs, 1):
        lg, fv = V.exact_row(l, k, c, V.D_MAIN)
        fh.write(f"{i}\t{k}\t{l}\t{c}\t{lg:.9f}\t{fv:.45e}\n")
print(f"census rows: {len(cen)}; records: {len(recs)}")
