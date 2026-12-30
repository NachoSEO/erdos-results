#!/usr/bin/env python3
"""Collect the best witness per n from search output files ("BEST n D count pts...").

Usage: collect.py NMIN NMAX OUTDIR files...
Writes OUTDIR/witnesses.txt ("n D count x,y ...", points translated so min x = min y = 0)
and OUTDIR/table.txt ("n count D").
"""
import sys


def main():
    nmin, nmax, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    best = {}
    for fn in sys.argv[4:]:
        for line in open(fn):
            f = line.split()
            if not f or f[0] != "BEST":
                continue
            n, d, c = int(f[1]), int(f[2]), int(f[3])
            if not nmin <= n <= nmax:
                continue
            pts = [tuple(map(int, t.split(","))) for t in f[4:]]
            # prefer larger count, then smaller D
            if n not in best or (c, -d) > (best[n][0], -best[n][1]):
                best[n] = (c, d, pts)
    with open(f"{outdir}/witnesses.txt", "w") as w, open(f"{outdir}/table.txt", "w") as t:
        w.write("# n D count points: n distinct integer points with `count` triangles of doubled area D\n")
        t.write("# n lower_bound_for_g(n) doubled_area\n")
        for n in range(nmin, nmax + 1):
            if n not in best:
                continue
            c, d, pts = best[n]
            mx = min(p[0] for p in pts)
            my = min(p[1] for p in pts)
            pts = sorted((x - mx, y - my) for x, y in pts)
            w.write(f"{n} {d} {c} " + " ".join(f"{x},{y}" for x, y in pts) + "\n")
            t.write(f"{n} {c} {d}\n")


if __name__ == "__main__":
    main()
