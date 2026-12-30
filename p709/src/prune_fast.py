#!/usr/bin/env python3
"""Greedy pruning with gain buckets, O(N k) (search tool, not part of the proof).

Same rule as prune.py: while some progression can be removed with the
configuration staying deficient, remove one owning the most private points.

usage: prune_fast.py IN OUT
"""
import sys
from collections import defaultdict


def main(src, dst):
    k, rows = None, []
    for line in open(src):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('k='):
            k = int(line[2:])
            continue
        b, d = map(int, line.split())
        rows.append((b, d))
    owners = defaultdict(set)          # (j, value) -> progression ids
    for i, (b, d) in enumerate(rows):
        for j in range(k):
            owners[(j, b + j * d)].add(i)
    gain = [sum(1 for j in range(k) if len(owners[(j, b + j * d)]) == 1) for b, d in rows]
    buckets = [set() for _ in range(k + 1)]
    for i, g in enumerate(gain):
        buckets[g].add(i)
    S = len(owners)
    n = len(rows)
    alive = [True] * n
    while True:
        need = S - n + 2               # removal keeps deficiency iff gain >= need
        pick = None
        for g in range(k, max(need, 0) - 1, -1):
            if buckets[g]:
                pick = next(iter(buckets[g]))
                break
        if pick is None:
            break
        i = pick
        buckets[gain[i]].discard(i)
        alive[i] = False
        n -= 1
        b, d = rows[i]
        for j in range(k):
            key = (j, b + j * d)
            own = owners[key]
            own.discard(i)
            if not own:
                del owners[key]
                S -= 1
            elif len(own) == 1:
                (o,) = own
                buckets[gain[o]].discard(o)
                gain[o] += 1
                buckets[gain[o]].add(o)
    keep = [rows[i] for i in range(len(rows)) if alive[i]]
    sizes = [len({b + j * d for b, d in keep}) for j in range(k)]
    with open(dst, 'w') as fh:
        fh.write(f'# k={k} N={len(keep)} layers={sizes} points={sum(sizes)} (pruned from {src})\nk={k}\n')
        for b, d in keep:
            fh.write(f'{b} {d}\n')
    print(f'pruned to N={len(keep)} points={sum(sizes)} layers={sizes}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
