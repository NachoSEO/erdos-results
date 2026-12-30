"""Re-derive ex(n; C4) for n <= 29 with this code, by induction on n (the generators only use ex(m) for m < n).

n <= 10: geng -f (C4-free graphs) directly: L(n, EX[n]) is nonempty and L(n, EX[n]+1) is empty.
n >= 11: (a) L(n, EX[n]) is computed by star_run.py and is nonempty (its count is printed next to the Afzaly-McKay count);
         (b) L(n, EX[n]+1) is empty. A graph there has min degree d with EX[n]+1-EX[n-1] <= d <= floor(2(EX[n]+1)/n);
             deleting a vertex of degree d leaves a C4-free graph with EX[n]+1-d edges on n-1 vertices, so the graph is a
             min-degree-d extension (c4ext ext d) of the complete list L(n-1, EX[n]+1-d), computed by star_run.py.
             If the range of d is empty, (b) holds by counting alone.
n = 34, 35 (census-based, see README): L(34,103) is empty by counting from ex(33) = 96; L(35,107) consists of
             5-extensions of L(34,102) and 6-extensions of L(34,101) (data/n34), and there are none.
usage: verify_ex.py [--max N]"""
import os, subprocess, sys, argparse
from gen import EX

HERE = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable; D = os.path.join(HERE, 'data')
CENSUS = {11: 11, 12: 3, 13: 2, 14: 1, 15: 2, 16: 2, 17: 1, 18: 1, 19: 5, 20: 1, 21: 1, 22: 13, 23: 1, 24: 20, 25: 9,
          26: 8, 27: 7, 28: 1, 29: 2}


def lst(n, e):
    f = os.path.join(D, f"star_{n}_{e}", f"L_{n}_{e}.g6")
    if not os.path.exists(f):
        subprocess.run([PY, os.path.join(HERE, 'star_run.py'), str(n), str(e), '--procs', '4', '--tag', f"star_{n}_{e}"],
                       check=True, stdout=subprocess.DEVNULL)
    return f


def ext(d, f, n):
    out = subprocess.run([os.path.join(HERE, 'c4ext'), 'ext', str(d), '-1', str(n), '0', '1'], stdin=open(f),
                         capture_output=True, check=True).stdout.split()
    return len(out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--max', type=int, default=29); a = ap.parse_args()
    ok = True
    for n in range(2, 11):
        g = lambda e: subprocess.run(['geng', '-fu', str(n), f'{e}:{e}'], capture_output=True, text=True).stderr
        # more than C(n,2) edges: geng refuses (no graphs at all)
        cnt = lambda e: int(g(e).split('>Z ')[1].split()[0]) if e <= n * (n - 1) // 2 else 0
        a1, b1 = cnt(EX[n]), cnt(EX[n] + 1)
        ok &= a1 > 0 and b1 == 0
        print(f"n={n:2d} ex={EX[n]:3d}: geng -f: {a1} graphs with ex edges, {b1} with ex+1")
    for n in range(11, a.max + 1):
        e = EX[n] + 1
        L = open(lst(n, EX[n])).read().split()
        ds = range(max(0, e - EX[n - 1]), (2 * e) // n + 1)
        parts = [(d, ext(d, lst(n - 1, e - d), n - 1)) for d in ds]
        good = len(L) > 0 and all(c == 0 for _, c in parts)
        ok &= good
        why = 'by counting' if not parts else ', '.join(f"{c} {d}-extensions of L({n - 1},{e - d})" for d, c in parts)
        print(f"n={n:2d} ex={EX[n]:3d}: |L(n,ex)| = {len(L)} (Afzaly-McKay {CENSUS[n]}); L(n,ex+1) empty: {why}"
              f"{'' if good else '   <-- FAIL'}")
    # n = 34, 35 from the census list L(33,96)
    e = EX[34] + 1
    print(f"n=34 ex=102: L(34,103) empty by counting ({e} - ex(33) = {e - EX[33]} > floor(2*{e}/34) = {2 * e // 34})")
    c5 = ext(5, os.path.join(D, 'n34', 'L_34_102.g6'), 34); c6 = ext(6, os.path.join(D, 'n34', 'L_34_101.g6'), 34)
    ok &= c5 == 0 and c6 == 0 and e - EX[33] > 2 * e // 34
    print(f"n=35 ex=106: L(35,107) empty: {c5} 5-extensions of L(34,102), {c6} 6-extensions of L(34,101)")
    print("EX VALUES CONFIRMED" if ok else "EX CHECK FAILED")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
