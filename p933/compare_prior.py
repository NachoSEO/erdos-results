#!/usr/bin/env python3
"""compare_prior.py -- compare our 10^300000 pass with the candidate file of submission 8dbgnn.

Download it first (it is not redistributed here):
  curl -LO https://raw.githubusercontent.com/rolottr/erdos-933-2adic-record-frontier/7c4b1ec/data/cands_300k_a.txt
  python3 -I compare_prior.py cands_300k_a.txt
Their lines are "k l sign f log10n runlen" (sign -1: 2^k | n; +1: 3^l | n); the same n can appear at
several l (non-exact l, smaller f). We keep the largest l per n and compare all n with f > 500.5.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import verify933 as V  # noqa: E402

theirs = {}
for line in open(sys.argv[1]):
    k, l, sg, f, lg, _ = line.split()
    key = (int(k), "A" if sg == "-1" else "B", round(float(lg), 7))
    if key not in theirs or theirs[key][0] < int(l):
        theirs[key] = (int(l), float(f))
_, ra = V.load_scan([os.path.join(V.DATA, "check300k_A.txt")])
mine = {(key[1], key[2], round(v[0], 7)): (key[0], 10 ** v[1]) for key, v in ra.items()}
T = {x for x, v in theirs.items() if v[1] > 500.5}
M = {x for x, v in mine.items() if v[1] > 500.5}
bad = [x for x in T & M if theirs[x][0] != mine[x][0] or abs(theirs[x][1] / mine[x][1] - 1) > 1e-9]
print(f"n with f > 500.5: theirs {len(T)}, ours {len(M)}, only theirs {len(T - M)}, only ours {len(M - T)}, "
      f"l or f mismatches {len(bad)}")
sys.exit(0 if T == M and not bad else 1)
