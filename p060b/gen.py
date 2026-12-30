"""Driver: exhaustive generation of C4-free graphs near the extremal number, with levels pruned by minimum degree.

Class C(n,e,k): C4-free graphs, n vertices, e edges, max degree <= DMAX, and either min degree >= k+1, or min degree == k
with at most k+1 vertices of degree k, pairwise without a common neighbour.  k = -1 means all graphs.

Lemma (lossless step). Let G be in C(n,e,k) with min degree d (so d >= k), x a vertex of degree d. Then
  (a) d >= e - ex(n-1)        (G - x is C4-free on n-1 vertices), and d <= floor(2e/n), d <= DMAX;
  (b) H = G - x lies in C(n-1, e-d, d-1): every vertex lost at most one edge, so min degree >= d-1; a vertex of degree d-1
      in H was adjacent to x, so there are at most d of them, and two of them with a common neighbour w in H would give
      the 4-cycle x-u-w-v.  Max degree only drops.
So C(n,e,k) is the union over d of the extensions (c4ext.c) of C(n-1, e-d, d-1), and since C(m,f,j) contains C(m,f,j')
for j <= j', it is enough to build each level (m,f) once with the smallest k requested for it.

Top requests: every G in L(n,e) has min degree >= e - ex(n-1), so L(n,e) = C(n,e, e-ex(n-1)-1) (with max degree <= DMAX).
DMAX: a vertex of degree D in a C4-free graph gives e <= D + floor(D/2) + (n-1-D) + ex(n-1-D) (N(v) spans a matching,
each other vertex has at most one neighbour in N(v)); DMAX is the largest D allowed by this for any requested top, and
every intermediate level is an induced subgraph of a top graph, so its max degree is at most DMAX as well.

usage: gen.py TAG n:e[:dminF[:maxtop]][,...] [--ex M] [--procs P] [--unpruned] [--base B] [--dmax D] [--noreach]
  n:e:dminF:maxtop  a top level; its graphs must have min degree >= dminF and at most maxtop vertices of degree DMAX
  --ex M      also request (m, ex(m)+1) for BASE < m <= M (must come out empty) and (m, ex(m)) (must be nonempty)
  --unpruned  k = -1 everywhere (plain levels, as a control)
"""
import sys, os, subprocess, argparse, time, json
import reach

# ex(n;C4): Clapham-Flockhart-Sheehan (n<=21), Yuansheng-Rowlinson (n<=31), Afzaly-McKay table (n<=40), OEIS A006855.
EX = {0: 0, 1: 0, 2: 1, 3: 3, 4: 4, 5: 6, 6: 7, 7: 9, 8: 11, 9: 13, 10: 16, 11: 18, 12: 21, 13: 24, 14: 27, 15: 30, 16: 33,
      17: 36, 18: 39, 19: 42, 20: 46, 21: 50, 22: 52, 23: 56, 24: 59, 25: 63, 26: 67, 27: 71, 28: 76, 29: 80, 30: 85,
      31: 90, 32: 92, 33: 96, 34: 102, 35: 106, 36: 110, 37: 113}
HERE = os.path.dirname(os.path.abspath(__file__))
EXT = os.path.join(HERE, 'c4ext')


def dmax_for(n, e):
    return max([D for D in range(0, n) if D + D // 2 + (n - 1 - D) + EX[n - 1 - D] >= e], default=0)


def needed(tops, unpruned, base):
    need = {}
    stack = list(tops)
    while stack:
        n, e, k = stack.pop()
        if e < 0 or e > EX[n] + 1:
            continue
        if (n, e) in need and need[(n, e)] <= k:
            continue
        need[(n, e)] = k
        if n <= base:
            continue
        for d in drange(n, e, k):
            stack.append((n - 1, e - d, -1 if unpruned else d - 1))
    return need


DMAX = 64


def drange(n, e, k):
    return range(max(k, e - EX[n - 1], 0), min((2 * e) // n, DMAX) + 1)


def count(path):
    with open(path, 'rb') as f:
        return sum(1 for _ in f)


def main():
    global DMAX
    ap = argparse.ArgumentParser()
    ap.add_argument('tag'); ap.add_argument('tops')
    ap.add_argument('--ex', type=int, default=0); ap.add_argument('--procs', type=int, default=4)
    ap.add_argument('--unpruned', action='store_true'); ap.add_argument('--base', type=int, default=10)
    ap.add_argument('--dmax', type=int, default=0)
    ap.add_argument('--noreach', action='store_true', help='do not use the degree-vector reachability filter')
    a = ap.parse_args()
    tops = []; topx = []
    for t in a.tops.split(','):
        f = list(map(int, t.split(':')))
        n, e = f[0], f[1]
        dminF = f[2] if len(f) > 2 else 0
        maxtop = f[3] if len(f) > 3 else None
        tops.append((n, e, -1 if a.unpruned else max(e - EX[n - 1], dminF) - 1)); topx.append((dminF, maxtop))
    for m in range(a.base + 1, a.ex + 1):
        tops.append((m, EX[m] + 1, -1 if a.unpruned else EX[m] - EX[m - 1])); topx.append((0, None))
        tops.append((m, EX[m], -1 if a.unpruned else EX[m] - EX[m - 1] - 1)); topx.append((0, None))
    DMAX = a.dmax or max(dmax_for(n, e) for n, e, _ in tops)
    need = needed(tops, a.unpruned, a.base)
    use_reach = not (a.unpruned or a.noreach)
    feas = [(n, reach.make(n, e, DMAX, x[0], x[1])) for (n, e, _), x in zip(tops, topx)] if use_reach else []
    def allow_file(n, e, k):
        q = os.path.join(D, f"L_{n}_{e}.allow")
        vs = [v for v in reach.vectors(n, e, max(k, 0), DMAX) if any(nt >= n and f(n, v) for nt, f in feas)]
        with open(q, 'w') as fo:
            for v in vs:
                fo.write(' '.join(map(str, v)) + '\n')
        return q, len(vs)
    D = os.path.join(HERE, 'data', a.tag); os.makedirs(D, exist_ok=True)
    log = open(os.path.join(D, 'log.txt'), 'a')
    def say(s):
        print(s, flush=True); log.write(s + '\n'); log.flush()
    say(f"# {time.ctime()} tops={tops} DMAX={DMAX} unpruned={a.unpruned} reach={use_reach} base={a.base} levels={len(need)}")
    def path(n, e):
        return os.path.join(D, f"L_{n}_{e}.g6")
    sizes = {}
    for n in range(1, max(t[0] for t in tops) + 1):
        for e in sorted(e for (m, e) in need if m == n):
            k = need[(n, e)]; p = path(n, e); t0 = time.time()
            if os.path.exists(p) and os.path.exists(p + '.done'):
                sizes[(n, e)] = count(p); continue
            extra = []
            if use_reach:
                q, nv = allow_file(n, e, k); extra = [q]
            if n <= a.base:
                g = subprocess.Popen(['geng', '-fq', f'-d{max(k, 0)}', f'-D{DMAX}', str(n), f'{e}:{e}'], stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE)
                with open(p, 'wb') as out:
                    subprocess.run([EXT, 'filter', str(k), str(DMAX)] + extra, stdin=g.stdout, stdout=out, check=True, stderr=subprocess.DEVNULL)
                err = g.stderr.read()
                # geng exits 1 with "impossible ..." when no graph can have these degree bounds (an empty level is right)
                if g.wait() != 0 and b'impossible' not in err:
                    sys.exit(f"gen.py: geng failed on ({n},{e}): {err.decode()}")
            else:
                parts = []
                for d in drange(n, e, k):
                    child = path(n - 1, e - d)
                    if (n - 1, e - d) not in need:     # e - d < 0 or e - d > ex(n-1) + 1: no such graphs
                        assert e - d < 0 or e - d > EX[n - 1] + 1, (n, e, d)
                        continue
                    assert os.path.exists(child + '.done'), ('missing child level', n - 1, e - d)
                    assert need[(n - 1, e - d)] <= (d - 1 if not a.unpruned else -1), (n, e, d)
                    procs = []
                    for r in range(a.procs):
                        q = f"{p}.d{d}.p{r}"; parts.append(q)
                        procs.append(subprocess.Popen([EXT, 'ext', str(d), str(k), str(DMAX), str(r), str(a.procs)] + extra,
                                                      stdin=open(child, 'rb'), stdout=open(q, 'wb'), stderr=subprocess.DEVNULL))
                    for pr in procs:
                        assert pr.wait() == 0
                with open(p + '.tmp', 'wb') as out:
                    for q in parts:
                        with open(q, 'rb') as f:
                            while True:
                                b = f.read(1 << 24)
                                if not b: break
                                out.write(b)
                        os.remove(q)
                os.replace(p + '.tmp', p)
            open(p + '.done', 'w').close()
            sizes[(n, e)] = count(p)
            say(f"C({n},{e},k={k}) = {sizes[(n, e)]}  [{time.time() - t0:.1f}s]")
    for n, e, k in tops:
        say(f"TOP L({n},{e}) = {sizes.get((n, e))}")
    json.dump({f"{n},{e}": [need[(n, e)], s] for (n, e), s in sizes.items()}, open(os.path.join(D, 'sizes.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
