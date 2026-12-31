#!/usr/bin/env python3
"""Independent checker for the g_7(N) table of Erdos problem #866.

Definitions (as in the erdosproblemaday.com reviews of #866): g_k(N) is the least t >= 0 such that every
A in {1,...,2N} with |A| >= N + t contains all pairwise sums b_i + b_j (i < j) of some k DISTINCT integers
b_1 < ... < b_k (zero and negative b_i allowed; the b_i need not lie in A).  Equivalently, if a_k(N) is the
largest size of an "avoiding" set (one containing the pairwise sums of no k distinct integers), then
g_k(N) = a_k(N) - N + 1.

For each N in data/g7.json this script checks, sharing no code with the search in src/:
  (1) LOWER BOUND: the stored witness W is a subset of [1,2N] of size a(N) and contains the pairwise sums of no
      7 distinct integers. Checked by a direct backtracking search for b_1 < ... < b_7 with every b_i + b_j in W.
  (2) UPPER BOUND: every stored certificate tuple consists of 7 distinct integers whose 21 pairwise sums lie in
      [1,2N]. The CNF  "x_s for s in [1,2N];  for each tuple, not all of its sums in A;  sum x_s >= a(N)+1"
      (cardinality by this script's own totalizer) is written in DIMACS and must be UNSAT. It is solved by the
      CaDiCaL binary with a DRAT proof, and the proof is checked by drat-trim. (Optionally: also by kissat.)
Since the certificate tuples are genuine configurations, an avoiding set of size a(N)+1 would satisfy the CNF;
UNSAT therefore proves a(N) is the maximum.

Usage:  python3 check.py [--self-test] [--n N ...] [--kissat]
        (no --n: every row of data/g7.json, i.e. N = 4..22; --n 4 5 ... 21 skips the slow N = 22 row)
Needs: cadical and drat-trim on PATH (or set CADICAL / DRAT_TRIM env vars).
"""
import json, os, subprocess, sys, tempfile, itertools, time

K = 7
HERE = os.path.dirname(os.path.abspath(__file__))
CADICAL = os.environ.get('CADICAL', 'cadical')
DRAT_TRIM = os.environ.get('DRAT_TRIM', 'drat-trim')
KISSAT = os.environ.get('KISSAT', 'kissat')


def find_configuration(W, N, k=K):
    """Return k distinct integers b_1<...<b_k with all pairwise sums in W (a set), or None."""
    M = 2 * N
    W = set(W)
    chosen = []

    def extend(start):
        if len(chosen) == k:
            return True
        x = start
        # every later element y > x must satisfy x + y <= M once two elements are present
        while True:
            if chosen and x + chosen[-1] > M:
                return False
            if not chosen and 2 * x + 1 > M:
                return False
            if all((x + c) in W for c in chosen):
                chosen.append(x)
                if extend(x + 1):
                    return True
                chosen.pop()
            x += 1

    for b1 in range(1 - M, M + 1):
        if 2 * b1 + 1 > M:
            break
        chosen.clear()
        chosen.append(b1)
        # b2 must satisfy b1 + b2 >= 1
        if extend(max(b1 + 1, 1 - b1)):
            return list(chosen)
    return None


def check_tuple(t, N, k=K):
    M = 2 * N
    if len(t) != k or len(set(t)) != k:
        return False
    return all(1 <= a + b <= M for a, b in itertools.combinations(t, 2))


class Totalizer:
    """Plain totalizer encoding (Bailleux-Boufkhad) for sum(lits) >= bound."""

    def __init__(self, nvars):
        self.top = nvars
        self.clauses = []

    def new(self):
        self.top += 1
        return self.top

    def build(self, lits):
        # returns output vars o_1..o_n; the clauses force: o_j true -> at least j of the inputs are true
        # (the only direction an at-least constraint needs)
        if len(lits) == 1:
            return [lits[0]]
        mid = len(lits) // 2
        left, right = self.build(lits[:mid]), self.build(lits[mid:])
        out = [self.new() for _ in range(len(lits))]
        # o_{i+j+1} -> (l_{i+1} or r_{j+1}): if the left half has at most i true inputs and the right half at
        # most j, the node has at most i+j, so its output "at least i+j+1" must be false.
        n = len(lits)
        for i in range(len(left) + 1):
            for j in range(len(right) + 1):
                if i + j + 1 > n:
                    continue
                c = [-out[i + j]]
                if i < len(left):
                    c.append(left[i])
                if j < len(right):
                    c.append(right[j])
                self.clauses.append(c)
        return out


def write_cnf(N, tuples, bound, path):
    M = 2 * N
    clauses = []
    for t in tuples:
        sums = sorted({a + b for a, b in itertools.combinations(t, 2)})
        clauses.append([-s for s in sums])
    tot = Totalizer(M)
    out = tot.build(list(range(1, M + 1)))
    clauses += tot.clauses
    if bound > M:
        clauses.append([])  # trivially unsatisfiable: cannot pick more than M elements
    elif bound >= 1:
        clauses.append([out[bound - 1]])
    with open(path, 'w') as f:
        f.write(f'p cnf {tot.top} {len(clauses)}\n')
        for c in clauses:
            f.write(' '.join(map(str, c)) + ' 0\n')


def unsat_with_drat(cnf):
    proof = cnf + '.drat'
    r = subprocess.run([CADICAL, '-q', '--no-binary', cnf, proof], capture_output=True, text=True)
    if r.returncode != 20:
        return False, f'cadical exit {r.returncode} (10 = SAT)'
    d = subprocess.run([DRAT_TRIM, cnf, proof, '-t', '20000'], capture_output=True, text=True)
    ok = 's VERIFIED' in d.stdout
    return ok, 'drat-trim: ' + ('VERIFIED' if ok else d.stdout[-300:])


def unsat_kissat(cnf):
    r = subprocess.run([KISSAT, '-q', cnf], capture_output=True, text=True)
    return r.returncode == 20


def check_row(row, use_kissat=False, verbose=True):
    N, a, W, tuples = row['N'], row['max_avoiding'], row['witness'], row['cut_tuples']
    M = 2 * N
    t0 = time.time()
    msgs = []
    ok = True
    # lower bound
    if not (len(W) == a == len(set(W)) and all(1 <= w <= M for w in W)):
        ok = False; msgs.append('witness has wrong size or range')
    elif find_configuration(W, N) is not None:
        ok = False; msgs.append('witness contains a configuration')
    # upper bound
    bad = [t for t in tuples if not check_tuple(t, N)]
    if bad:
        ok = False; msgs.append(f'{len(bad)} invalid certificate tuples')
    with tempfile.TemporaryDirectory() as td:
        cnf = os.path.join(td, f'g7_N{N}.cnf')
        write_cnf(N, tuples, a + 1, cnf)
        u, msg = unsat_with_drat(cnf)
        msgs.append(msg)
        if not u:
            ok = False
        if use_kissat:
            kk = unsat_kissat(cnf)
            msgs.append('kissat: ' + ('UNSAT' if kk else 'not UNSAT'))
            ok = ok and kk
    g = a - N + 1
    if verbose:
        print(f'N={N:2d}  a_7(N)={a:2d}  g_7(N)={g:2d}  tuples={len(tuples):6d}  ' + ('OK' if ok else 'FAIL') + '  [' + '; '.join(msgs) + ']' + f'  {time.time() - t0:.1f}s', flush=True)
    return ok


def self_test(rows):
    """Negative controls: each corrupted input must be rejected."""
    import copy
    print('self-test (each line must say REJECTED):')
    r = copy.deepcopy(max(rows, key=lambda x: x['N'] if x['N'] <= 15 else 0))
    N, M = r['N'], 2 * r['N']
    # (a) witness plus one extra element (a maximum avoiding set cannot be enlarged)
    t = copy.deepcopy(r); extra = next(x for x in range(1, M + 1) if x not in t['witness'])
    t['witness'] = sorted(t['witness'] + [extra]); t['max_avoiding'] += 1
    print('  (a) enlarged witness / bound raised by one:', 'REJECTED' if not check_row(t, verbose=False) else 'ACCEPTED (BAD)')
    # (b) certificate tuple with a repeated entry
    t = copy.deepcopy(r); x = t['cut_tuples'][0]; t['cut_tuples'][0] = [x[0]] + x[:-1]
    print('  (b) tuple with repeated entry:', 'REJECTED' if not check_row(t, verbose=False) else 'ACCEPTED (BAD)')
    # (c) claim one less than the true maximum: the CNF for bound a becomes satisfiable
    t = copy.deepcopy(r); t['max_avoiding'] -= 1; t['witness'] = t['witness'][:-1]
    print('  (c) maximum understated by one:', 'REJECTED' if not check_row(t, verbose=False) else 'ACCEPTED (BAD)')
    # (d) drop half of the certificate tuples: no longer a refutation
    t = copy.deepcopy(r); t['cut_tuples'] = t['cut_tuples'][::2]
    print('  (d) half of the certificate removed:', 'REJECTED' if not check_row(t, verbose=False) else 'ACCEPTED (BAD)')
    # (e) the configuration finder must find one in [1,2N] itself
    print('  (e) full interval [1,2N] is not avoiding:', 'REJECTED' if find_configuration(range(1, M + 1), N) else 'ACCEPTED (BAD)')


def main():
    args = sys.argv[1:]
    rows = json.load(open(os.path.join(HERE, 'data', 'g7.json')))['rows']
    if '--n' in args:
        want = set(int(x) for x in args[args.index('--n') + 1:] if x.isdigit())
        rows = [r for r in rows if r['N'] in want]
    if '--self-test' in args:
        self_test(rows); return
    allok = all([check_row(r, use_kissat='--kissat' in args) for r in rows])
    print('ALL OK' if allok else 'SOME CHECK FAILED')
    sys.exit(0 if allok else 1)


if __name__ == '__main__':
    main()
