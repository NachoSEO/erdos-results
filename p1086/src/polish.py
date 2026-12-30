#!/usr/bin/env python3
"""Polishing pass for the annealing results (search only; correctness is checked elsewhere).

Reads every "BEST n D count pts..." line from the result files given on the command line,
keeps the best set for each (n, D), then for each n in [NMIN, NMAX] and each D in DLIST
builds seeds:
  * the best set for (n, D);
  * the best set for (n-1, D) plus the integer point that adds most triangles of area D/2;
  * the best set for (n+1, D) minus the point whose removal loses fewest;
and reruns the annealer from each seed at low temperature. Output lines go to OUT.

Usage: polish.py NMIN NMAX DLIST STEPS JOBS OUT result_files...
"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ANNEAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bin", "anneal")


def load(files):
    best = {}
    for fn in files:
        if not os.path.exists(fn):
            continue
        for line in open(fn):
            f = line.split()
            if not f or f[0] != "BEST":
                continue
            n, d, c = int(f[1]), int(f[2]), int(f[3])
            pts = [tuple(map(int, t.split(","))) for t in f[4:]]
            if (n, d) not in best or c > best[(n, d)][0]:
                best[(n, d)] = (c, pts)
    # (x, y) -> (x, k*y) multiplies every doubled area by k: a set for D seeds kD
    for (n, d), (c, pts) in list(best.items()):
        for k in (2, 3):
            key = (n, k * d)
            if key not in best or c > best[key][0]:
                best[key] = (c, [(x, k * y) for x, y in pts])
    return best


def pair_count(pts, c, d):
    cx, cy = c
    rel = [(x - cx, y - cy) for x, y in pts]
    cnt = 0
    for i in range(len(rel)):
        xi, yi = rel[i]
        for j in range(i + 1, len(rel)):
            v = xi * rel[j][1] - rel[j][0] * yi
            if v == d or v == -d:
                cnt += 1
    return cnt


def add_best(pts, d):
    occ = set(pts)
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    best, arg = -1, None
    for x in range(min(xs) - 2, max(xs) + 3):
        for y in range(min(ys) - 2, max(ys) + 3):
            if (x, y) in occ:
                continue
            c = pair_count(pts, (x, y), d)
            if c > best:
                best, arg = c, (x, y)
    return pts + [arg]


def remove_best(pts, d):
    best, arg = None, None
    for i, p in enumerate(pts):
        loss = pair_count(pts[:i] + pts[i + 1:], p, d)
        if best is None or loss < best:
            best, arg = loss, i
    return pts[:arg] + pts[arg + 1:]


def run_job(job):
    n, d, pts, steps, seed = job
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys)) + 1
    box = min(64, max(30, span + 10))
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as tf:
        tf.write(" ".join(f"{x},{y}" for x, y in pts) + "\n")
        name = tf.name
    try:
        out = subprocess.run([ANNEAL, str(n), str(d), str(box), str(steps), str(seed), "1", name],
                             capture_output=True, text=True, check=True).stdout
    finally:
        os.unlink(name)
    return [l for l in out.splitlines() if l.startswith("BEST")]


def main():
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    dlist = [int(x) for x in sys.argv[3].split(",")]
    steps, jobs, outfn = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    best = load(sys.argv[7:])
    seed = 1000
    # a forward pass (n increasing, seeds from n-1 already polished) then a backward pass
    order = list(range(nmin, nmax + 1))
    with ThreadPoolExecutor(max_workers=jobs) as ex, open(outfn, "a") as out:
        for sweep in (order, order[::-1]):
            for n in sweep:
                work = []
                for d in dlist:
                    seeds = []
                    if (n, d) in best:
                        seeds.append(best[(n, d)][1])
                    if (n - 1, d) in best:
                        seeds.append(add_best(best[(n - 1, d)][1], d))
                    if (n + 1, d) in best:
                        seeds.append(remove_best(best[(n + 1, d)][1], d))
                    for s in seeds:
                        seed += 1
                        work.append((n, d, s, steps, seed))
                for lines in ex.map(run_job, work):
                    for l in lines:
                        out.write(l + "\n")
                        f = l.split()
                        nn, dd, cc = int(f[1]), int(f[2]), int(f[3])
                        if (nn, dd) not in best or cc > best[(nn, dd)][0]:
                            best[(nn, dd)] = (cc, [tuple(map(int, t.split(","))) for t in f[4:]])
                out.flush()


if __name__ == "__main__":
    main()
