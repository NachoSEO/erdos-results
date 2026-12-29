#!/usr/bin/env python3
"""Build data/table.tsv and data/fine_1e11.tsv from the B interval files (the A files are identical,
see verify50.py).  usage: python3 -I make_tables.py"""
import glob
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NB = 1001
ROWS = [10 ** 6, 10 ** 7, 10 ** 8, 10 ** 9, 2 * 10 ** 9, 5 * 10 ** 9, 10 ** 10, 2 * 10 ** 10, 5 * 10 ** 10, 10 ** 11]
COLS = [(k, 20) for k in range(1, 20)] + [(1, 3), (2, 3)]

rows = {}
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'B_*.txt'))):
    for line in open(f):
        t = line.split()
        if t and t[0] == 'I':
            rows[(int(t[1]), int(t[2]))] = (int(t[5]), int(t[6]), list(map(int, t[7:])))
H = [0] * NB
c13 = c23 = 0
cum = {}
for k in sorted(rows):
    a, b, h = rows[k]
    H = [x + y for x, y in zip(H, h)]
    c13 += a; c23 += b
    lt, acc = [0] * NB, 0
    for j in range(1, NB):
        acc += H[j - 1]
        lt[j] = acc
    cum[k[1]] = (lt, c13, c23)


def count(N, a, b):
    lt, x13, x23 = cum[N]
    if (a, b) == (1, 3):
        return x13
    if (a, b) == (2, 3):
        return x23
    return lt[a * (1000 // b)]


with open(os.path.join(HERE, 'data', 'table.tsv'), 'w') as out:
    out.write('# #{1 <= n <= N : phi(n) < c n}, exact; strict inequality\n')
    out.write('N\t' + '\t'.join(f'{a}/{b}' for a, b in COLS) + '\n')
    for N in ROWS:
        out.write(str(N) + '\t' + '\t'.join(str(count(N, a, b)) for a, b in COLS) + '\n')
with open(os.path.join(HERE, 'data', 'fine_1e11.tsv'), 'w') as out:
    out.write('# j  #{1 <= n <= 10^11 : phi(n) < (j/1000) n}, exact\n')
    for j in range(1, 1001):
        out.write(f'{j}\t{cum[10 ** 11][0][j]}\n')
print('wrote data/table.tsv and data/fine_1e11.tsv')
