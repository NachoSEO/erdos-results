#!/usr/bin/env python3
"""Control: solve327.solve() in exact mode reproduces the OEIS A398582 b-file at the given n.
Usage: controls.py b398582.txt N1 N2 [step]"""
import sys, time
import solve327
bfile = {int(l.split()[0]): int(l.split()[1]) for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')}
N1, N2 = int(sys.argv[2]), int(sys.argv[3]); step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
bad = 0; cnt = 0; t = time.time()
for n in range(N1, N2 + 1, step):
    r = solve327.solve(n)
    cnt += 1
    if not r['exact'] or r['a'] != bfile[n]:
        bad += 1; print('MISMATCH', n, r['a'], bfile[n])
print(f'{cnt} values n={N1}..{N2} step {step}: {cnt - bad} match the b-file, {bad} mismatches ({time.time() - t:.0f} s)')
