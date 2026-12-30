#!/usr/bin/env python3
"""Greedy pruning of a deficient configuration (search tool, not part of the proof).

Repeatedly removes a progression while the configuration stays deficient
(sum of layer sizes < number of progressions), preferring progressions that own
the most private layer points. Writes the pruned configuration.

usage: prune.py IN OUT
"""
import sys
from collections import Counter


def main(src, dst):
    k = None
    pairs = []
    for line in open(src):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('k='):
            k = int(line[2:])
            continue
        b, d = map(int, line.split())
        pairs.append((b, d))
    cnt = [Counter(b + j * d for b, d in pairs) for j in range(k)]
    S = sum(len(c) for c in cnt)
    alive = set(range(len(pairs)))

    def gain(i):
        b, d = pairs[i]
        return sum(1 for j in range(k) if cnt[j][b + j * d] == 1)

    while True:
        n = len(alive)
        best = None
        for i in alive:
            g = gain(i)
            if S - g <= n - 2 and (best is None or g > best[0]):
                best = (g, i)
        if best is None:
            break
        g, i = best
        b, d = pairs[i]
        for j in range(k):
            v = b + j * d
            cnt[j][v] -= 1
            if cnt[j][v] == 0:
                del cnt[j][v]
        S -= g
        alive.remove(i)
    keep = [pairs[i] for i in sorted(alive)]
    sizes = [len(c) for c in cnt]
    with open(dst, 'w') as fh:
        fh.write(f'# k={k} N={len(keep)} layers={sizes} points={sum(sizes)} (pruned from {src})\n')
        fh.write(f'k={k}\n')
        for b, d in keep:
            fh.write(f'{b} {d}\n')
    print(f'pruned to N={len(keep)} points={sum(sizes)} layers={sizes}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
