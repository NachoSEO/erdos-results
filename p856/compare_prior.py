#!/usr/bin/env python3
"""Compare our verified table with earlier published tables (read as data only).

  python3 compare_prior.py data/values_1_400.tsv [--balsa table88.json] [--martini exact_table_200.json]

Fetch the two prior tables at pinned commits (not redistributed here):
  curl -LO https://raw.githubusercontent.com/davidbp87-droid/erdos-856-f3-exact/0821386d1d957f1ed74ca5c143451b64d5e4aa63/table88.json
  curl -LO https://raw.githubusercontent.com/rolottr/erdos-856-f3-exact-200/b334d493ff83699dcfa2725d804e93998d221ac8/results/exact_table_200.json
"""
import sys, json, argparse
from fractions import Fraction

# Aleznox, erdosproblemaday.com submission p0dywf (12 decimals as published)
ALEZNOX = {120: '3.685222189104', 150: '3.785183955919', 200: '3.905171371752',
           250: '3.980495425298', 300: '4.064134366528'}

ap = argparse.ArgumentParser()
ap.add_argument('values')
ap.add_argument('--balsa')
ap.add_argument('--martini')
a = ap.parse_args()
ours = {}
for line in open(a.values):
    if line.startswith('#'):
        continue
    N, d, n, p, q = line.split('\t')
    ours[int(N)] = Fraction(int(p), int(q))
ok = True
for N, s in ALEZNOX.items():
    if N in ours:
        mine = f'{float(ours[N]):.12f}'
        same = abs(ours[N] - Fraction(s)) < Fraction(1, 10 ** 12)
        print(f'Aleznox N={N}: theirs {s}, ours {mine}', 'OK' if same else 'MISMATCH')
        ok &= same
if a.balsa:
    B = json.load(open(a.balsa))
    bad = [int(N) for N, v in B.items() if int(N) in ours and Fraction(v['value']) != ours[int(N)]]
    print(f'Balsa table88: {len(B)} values compared exactly, mismatches: {bad}')
    ok &= not bad
if a.martini:
    M = json.load(open(a.martini))
    bad = [int(N) for N, v in M.items()
           if int(N) in ours and Fraction(int(v['f3_num']), int(v['f3_den'])) != ours[int(N)]]
    print(f'Martini exact_table_200: {len(M)} values compared exactly, mismatches: {bad}')
    ok &= not bad
print('COMPARISON', 'OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
