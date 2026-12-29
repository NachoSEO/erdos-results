"""Bisection driver: for each n, find (heuristically) the smallest cap rho = P/10000 at which
rhodfs finds a ruler within a node limit.  Results appended to build/found.txt as
'n P Q nodes ruler...'.  A LIMIT result excludes nothing."""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
RUNS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'build'))  # holds rhodfs (see reproduce.sh)
EXE = os.path.join(RUNS, 'rhodfs')
LIMIT_M = sys.argv[3] if len(sys.argv) > 3 else '50'

def test(n, P, Q=10000):
    out = subprocess.run([EXE, str(n), str(P), str(Q), LIMIT_M], capture_output=True, text=True).stdout
    lines = out.strip().split('\n')
    if 'FOUND' in lines[0]:
        ruler = list(map(int, lines[1].split(':')[1].split()))
        return ruler
    return None

def solve(n, lo, hi):
    best = None
    while hi - lo > 10:  # resolution 0.001
        mid = (lo + hi) // 2
        r = test(n, mid)
        if r:
            hi = mid; best = r
            with open(os.path.join(RUNS, 'found.txt'), 'a') as f:
                f.write(f"{n} {mid} 10000 {' '.join(map(str, r))}\n")
        else:
            lo = mid
    return n, hi, best

if __name__ == '__main__':
    ns = list(range(int(sys.argv[1]), int(sys.argv[2]) + 1))
    with ThreadPoolExecutor(2) as ex:
        for n, hi, best in ex.map(lambda n: solve(n, 13344, 16500), ns):
            print(n, hi / 10000, 'found' if best else 'none', flush=True)
