#!/usr/bin/env python3
"""Match point sets to survivors of a level file and relabel them (standard library only).

For a point set P (any labelling) find the survivor r with the same order type up to
relabelling and reflection, and write P relabelled (and reflected if needed) so that its
orientations equal those of survivor r triple by triple.  check_survivors.py then checks
that exactly, so this script only has to be right when it says it found a match.

Canonical labelling: for a hull vertex h and an orientation o, label h first and the
others in the order a < b iff o*[h a b] > 0; the key is the sign string o*[x y z] over
x<y<z.  The least key over all (h, o) is canonical.

usage: relabel838.py LEVEL_FILE OUT_DIR POINTS_FILE [POINTS_FILE ...]
"""
import sys, os, struct
from functools import cmp_to_key
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_bfp
import verify_witness


def canon(m, sg):
    best = None
    for h in range(m):
        for o in (1, -1):
            others = [a for a in range(m) if a != h]
            order = sorted(others, key=cmp_to_key(lambda a, b: -1 if o * sg(h, a, b) > 0 else 1))
            if any(o * sg(h, order[i], order[j]) < 0 for i in range(len(order)) for j in range(i + 1, len(order))):
                continue  # h is not a hull vertex
            perm = [h] + order
            key = tuple(o * sg(perm[x], perm[y], perm[z]) for x, y, z in combinations(range(m), 3))
            if best is None or key < best[0]:
                best = (key, perm, o)
    return best


def main():
    lvl, outdir = sys.argv[1], sys.argv[2]
    with open(lvl, 'rb') as f:
        m, N, K, cnt = struct.unpack('4i', f.read(16)); f.read(8)
        recs = [list(struct.unpack('8Q', f.read(104)[:64])) for _ in range(cnt)]
    table = {}
    for r, w in enumerate(recs):
        chi = verify_bfp.chirotope(m, w)
        key, perm, o = canon(m, lambda a, b, c, chi=chi: verify_bfp.sgn(chi, a, b, c))
        table[key] = (r, perm, o)
    os.makedirs(outdir, exist_ok=True)
    for fn in sys.argv[3:]:
        P = verify_witness.read_points(fn)
        sg = lambda a, b, c: 1 if verify_witness.cross(P[a], P[b], P[c]) > 0 else -1
        key, perm, o = canon(m, sg)
        if key not in table:
            print(f"{fn}: order type NOT among the survivors")
            continue
        r, perm_r, o_r = table[key]
        Q = [None] * m
        for k in range(m):
            x, y = P[perm[k]]
            Q[perm_r[k]] = (x, y) if o == o_r else (-x, y)
        out = os.path.join(outdir, f"real_{r}.txt")
        with open(out, 'w') as f:
            f.write(f"# realization of survivor {r} (relabelled from {os.path.basename(fn)})\n")
            for x, y in Q:
                f.write(f"{x} {y}\n")
        print(f"{fn}: survivor {r} -> {out}")


if __name__ == '__main__':
    main()
