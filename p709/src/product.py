#!/usr/bin/env python3
"""Product of two k-term configurations (search tool, not part of the proof).

If A = {(b, d)} and B = {(b', d')} are configurations of k-term progressions
(each with pairwise distinct steps), then the N_A*N_B progressions
(b + L*b', d + L*d') have pairwise distinct steps and layer j has at most
|Y_j(A)| * |Y_j(B)| points, for L larger than twice the value span of A
(this makes (x, y) -> x + L*y injective on everything involved).
With --reverse-b, B is first reflected: (b', d') -> (b' + (k-1) d', -d'),
which reverses its layer order.

usage: product.py A B OUT [--reverse-b]
"""
import sys


def read(path):
    k, rows = None, []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('k='):
            k = int(line[2:])
            continue
        b, d = map(int, line.split())
        rows.append((b, d))
    return k, rows


def main(a, b, out, rev):
    ka, A = read(a)
    kb, B = read(b)
    assert ka == kb
    k = ka
    if rev:
        B = [(x + (k - 1) * d, -d) for x, d in B]
    vals = [x + j * d for x, d in A for j in range(k)]
    L = 2 * (max(vals) - min(vals)) + 2 * (max(d for _, d in A) - min(d for _, d in A)) + 1
    P = [(x + L * y, d + L * e) for x, d in A for y, e in B]
    with open(out, 'w') as fh:
        fh.write(f'# product of {a} and {b}{" (reversed)" if rev else ""}, L={L}\nk={k}\n')
        for x, d in P:
            fh.write(f'{x} {d}\n')
    sizes = [len({x + j * d for x, d in P}) for j in range(k)]
    print(f'product N={len(P)} layers={sizes} points={sum(sizes)} steps_distinct={len({d for _, d in P}) == len(P)}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], '--reverse-b' in sys.argv)
