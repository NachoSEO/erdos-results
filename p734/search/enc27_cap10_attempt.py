"""CNF for: PBD on 27 points = 7-block B={b0..b6} + 20 points X, every block other than B and the given
'extra' blocks (disjoint from B) meets B in exactly one point. Equivalently 7 clique-partitions P_b of X
covering every pair of X not in an extra block exactly once.
Block-size counts N (dict size->count, including B and the extra blocks) are imposed exactly."""
import itertools, sys, json
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType, ITotalizer

def build(N, extra, profile0=None):
    X = 20; NB = 7
    pool = IDPool()
    e = {}
    for b in range(NB):
        for x, y in itertools.combinations(range(X), 2):
            e[b, x, y] = pool.id(('e', b, x, y))
    def E(b, x, y):
        return e[b, min(x, y), max(x, y)]
    cnf = CNF()
    extra_pairs = set()
    for C in extra:
        for p in itertools.combinations(sorted(C), 2):
            extra_pairs.add(p)
    for x, y in itertools.combinations(range(X), 2):
        lits = [e[b, x, y] for b in range(NB)]
        if (x, y) in extra_pairs:
            for l in lits: cnf.append([-l])
        else:
            cnf.extend(CardEnc.equals(lits, bound=1, vpool=pool, encoding=EncType.pairwise).clauses)
    # transitivity
    for b in range(NB):
        for x, y, z in itertools.combinations(range(X), 3):
            a, c, d = E(b, x, y), E(b, y, z), E(b, x, z)
            cnf.append([-a, -c, d]); cnf.append([-a, -d, c]); cnf.append([-c, -d, a])
    # degree indicators
    maxdeg = max(N) - 2
    ind = {}
    for b in range(NB):
        for x in range(X):
            lits = [E(b, x, y) for y in range(X) if y != x]
            # forbid degree > maxdeg
            cnf.extend(CardEnc.atmost(lits, bound=maxdeg, vpool=pool, encoding=EncType.seqcounter).clauses)
            tot = ITotalizer(lits=lits, ubound=maxdeg + 1, top_id=pool.top)
            pool.occupy(pool.top + 1, tot.top_id)
            pool.top = tot.top_id
            cnf.extend(tot.cnf.clauses)
            rhs = tot.rhs  # rhs[k] true iff sum >= k+1
            for k in range(0, maxdeg + 1):
                v = pool.id(('d', b, x, k))
                ind[b, x, k] = v
                ge_k = rhs[k - 1] if k >= 1 else None   # sum >= k
                ge_k1 = rhs[k] if k < len(rhs) else None  # sum >= k+1 (None = impossible)
                # v <-> (sum>=k) and not (sum>=k+1)
                if ge_k1 is None:
                    if ge_k is None: cnf.append([v])
                    else: cnf.append([-v, ge_k]); cnf.append([v, -ge_k])
                elif ge_k is None:
                    cnf.append([-v, -ge_k1]); cnf.append([v, ge_k1])
                else:
                    cnf.append([-v, ge_k]); cnf.append([-v, -ge_k1]); cnf.append([v, -ge_k, ge_k1])
    # counts: blocks of size s meeting B (other than B): N[s] - (s==7) - #extra of size s
    for s in range(2, max(N) + 1):
        m = N.get(s, 0) - (1 if s == 7 else 0) - sum(1 for C in extra if len(C) == s)
        assert m >= 0
        k = s - 2
        lits = [ind[b, x, k] for b in range(NB) for x in range(X)]
        cnf.extend(CardEnc.equals(lits, bound=(s - 1) * m, vpool=pool, encoding=EncType.totalizer).clauses)
    # symmetry breaking on point 0 with a given degree profile (nonincreasing over b)
    if profile0 is not None:
        y = 1
        for b, d in enumerate(profile0):
            for z in range(1, X):
                lit = E(b, 0, z)
                cnf.append([lit] if y <= z < y + d else [-lit])
            y += d
    return cnf, e

if __name__ == '__main__':
    N = json.loads(sys.argv[1]); N = {int(k): v for k, v in N.items()}
    extra = json.loads(sys.argv[2])
    prof = json.loads(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != 'none' else None
    out = sys.argv[4]
    cnf, e = build(N, extra, prof)
    cnf.to_file(out)
    print(cnf.nv, len(cnf.clauses))
