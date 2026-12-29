#!/usr/bin/env python3
"""Build data/certificates.txt and data/entries.tsv from the search output.

Classes 1..CF-1 come from the census minima (data/census_1e9.txt); classes CF..R from the
beam chains file (the least prime found in each class with its chain down to a census
prime). Usage: python3 make_table.py CHAINS CENSUS_COUNTS
"""
import sys
import os
from math import log10

here = os.path.dirname(os.path.abspath(__file__))
chains_path, census_path = sys.argv[1], sys.argv[2]

least = {}
for line in open(census_path):
    t = line.split()
    if t and t[0] == 'class':
        least[int(t[1])] = int(t[5])

entries = {}
cur = None
for line in open(chains_path):
    t = line.split()
    if not t:
        continue
    if t[0] == 'ENTRY':
        cur = int(t[1])
        entries[cur] = [int(t[2]), []]
    else:
        entries[cur][1].append((int(t[0]), int(t[1]), int(t[2])))

CF = min(entries)
for r in range(1, CF):
    entries[r] = [least[r], [(r, least[r], 0)]]

A005113 = [2, 13, 37, 73, 1021, 2917, 15013, 49681, 532801, 1065601, 8524807, 68198461, 545587687,
           1704961513, 23869461181, 288310406533, 1833174628057, 3666349256113, 65994286610033,
           764276710625653, 2111817171521053]


def lg(x):
    s = str(x)
    if len(s) <= 17:
        return log10(x)
    return len(s) - 1 + log10(int(s[:17]) / 10 ** 16)


with open(os.path.join(here, 'data', 'certificates.txt'), 'w') as f:
    f.write('# Erdos #1055: one prime of exact Erdos-Selfridge class r for each r.\n')
    f.write('# ENTRY r p, then the chain "class value m" from p down to a census prime (m = 0):\n')
    f.write('# value + 1 = m * (value on the next line). Checked by verify1055.py.\n')
    for r in sorted(entries):
        p, ch = entries[r]
        f.write('ENTRY %d %d\n' % (r, p))
        for (c, v, m) in ch:
            f.write('  %d %d %d\n' % (c, v, m))

with open(os.path.join(here, 'data', 'entries.tsv'), 'w') as f:
    f.write('class\tprime\tdigits\tlog10\troot\tstatus\n')
    for r in sorted(entries):
        p = entries[r][0]
        if r <= 13:
            st = 'least (census to 10^9, ours); = A005113(%d)' % r
            assert p == A005113[r - 1]
        elif r <= 21:
            st = 'found = A005113(%d), least by OEIS' % r if p == A005113[r - 1] else 'found, A005113(%d) = %d' % (r, A005113[r - 1])
        else:
            st = 'upper bound'
        l = lg(p)
        f.write('%d\t%d\t%d\t%.4f\t%.4f\t%s\n' % (r, p, len(str(p)), l, 10 ** (l / r), st))
print('wrote %d entries' % len(entries))
