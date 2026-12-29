"""Heuristic bisection: for each n, search the smallest cap P/10000 (between lo and hi) at which
the smallest-first DFS (rhodfs) finds a ruler within LIMIT million nodes.  Every ruler found is
appended to build/found.txt as 'n P Q marks...'.  A LIMIT result excludes nothing."""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
RUNS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'build'))  # holds rhodfs (see reproduce.sh)
EXE = os.path.join(RUNS, 'rhodfs')

def test(n, P, limit):
    out = subprocess.run([EXE, str(n), str(P), '10000', str(limit)], capture_output=True, text=True).stdout.strip().split('\n')
    if 'FOUND' in out[0]:
        r = list(map(int, out[1].split(':')[1].split()))
        with open(os.path.join(RUNS, 'found.txt'), 'a') as f:
            f.write(f"{n} {P} 10000 {' '.join(map(str, r))}\n")
        return True
    return False

def solve(args):
    n, lo, hi, limit, steps = args
    for _ in range(steps):
        mid = (lo + hi) // 2
        if test(n, mid, limit): hi = mid
        else: lo = mid
    return n, hi

if __name__ == '__main__':
    jobs = [tuple(map(int, j.split(':'))) for j in sys.argv[1:]]
    with ThreadPoolExecutor(2) as ex:
        for n, hi in ex.map(solve, jobs):
            print(n, hi, flush=True)
