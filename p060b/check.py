"""Final step: h(n) from L(n, ex) and L(n, ex-1).

A graph G with ex(n)+1 edges and c <= 2 four-cycles: deleting one edge from each 4-cycle leaves a C4-free spanning G'
with ex(n) or ex(n)-1 edges. So min(h(n), 3) = min(3, min over G' in L(n,ex) + 1 edge, min over G' in L(n,ex-1) + 2 edges).

Counting.  For non-adjacent u,v of a C4-free graph, adding uv creates exactly (A^3)[u][v] four-cycles (walks of length 3
from u to v are paths, and each closes one 4-cycle with uv).
  method 1: #C4(G'+e1+e2) = (A^3)[e1] + (A1^3)[e2], A1 = adjacency of G'+e1  (one matrix power per e1);
  method 2: #C4(G'+e1+e2) = (A^3)[e1] + (A^3)[e2] + q, q = 4-cycles through both new edges: if e1 = wa, e2 = wb share w
            then q = codeg(a,b); if disjoint, e1 = ab, e2 = cd, q = A[b,c]A[d,a] + A[b,d]A[c,a].
Both are run on every pair; they must agree. Each listed graph is checked to be C4-free with the stated edge count, and
the minimising witnesses are recounted by brute force over all 4-sets of vertices.
usage: check.py n L_ex.g6 L_exm1.g6      h(n) from the two lists
       check.py --lists FILE...           each file L_n_e.g6: n vertices, e edges, C4-free (codegrees <= 1), pairwise
                                          non-isomorphic (nauty labelg), and its graph count
       check.py --witness witnesses.txt   each line "n c G": G has n vertices, ex(n)+1 edges and exactly c 4-cycles
                                          (brute force over all 4-sets and the trace formula)
       check.py --self-test               negative and positive controls of the counting code (numpy only)"""
import sys, itertools, random, re, subprocess
import numpy as np


def g6(s):
    s = s.strip(); data = [ord(c) - 63 for c in s]; n = data[0]; bits = []
    for x in data[1:]:
        bits += [(x >> (5 - i)) & 1 for i in range(6)]
    A = np.zeros((n, n), dtype=np.int64); k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                A[i, j] = A[j, i] = 1
            k += 1
    return A


def c4_brute(A):
    n = len(A); t = 0
    for q in itertools.combinations(range(n), 4):
        a, b, c, d = q
        for x, y, z, w in ((a, b, c, d), (a, b, d, c), (a, c, b, d)):
            if A[x, y] and A[y, z] and A[z, w] and A[w, x]:
                t += 1
    return t


def c4_trace(A):
    d = A.sum(1); A2 = A @ A
    return int((np.trace(A2 @ A2) - 2 * (d * d).sum() + d.sum()) // 8)


def c4_free(A):
    C = A @ A
    np.fill_diagonal(C, 0)
    return int(C.max(initial=0)) <= 1


def to_g6(A):
    n = len(A); bits = [int(A[i, j]) for j in range(1, n) for i in range(j)]
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + ''.join(chr(63 + int(''.join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))


def check_lists(files):
    ok = True
    for f in files:
        m = re.search(r'L_(\d+)_(\d+)\.g6$', f); n, e = int(m.group(1)), int(m.group(2))
        L = open(f).read().split()
        good = all(len(A) == n and A.sum() // 2 == e and c4_free(A) for A in map(g6, L))
        canon = subprocess.run(['labelg', '-qg'], input=''.join(x + '\n' for x in L), capture_output=True, text=True,
                               check=True).stdout.split()
        distinct = len(set(canon)) == len(L)
        ok &= good and distinct
        print(f"{f}: {len(L)} graphs; n={n}, e={e}, C4-free: {good}; pairwise non-isomorphic: {distinct}")
    return ok


def best_two(A):
    """min #C4 over all pairs of non-edges added to C4-free A (method 1 and 2 as in main), and the brute-force minimum."""
    n = len(A); iu = np.triu_indices(n, 1); P = A @ A @ A; C2 = A @ A
    non = [(int(u), int(v)) for u, v in zip(*iu) if not A[u, v]]
    out = []
    for i, (a, b) in enumerate(non):
        A1 = A.copy(); A1[a, b] = A1[b, a] = 1; P1 = A1 @ A1 @ A1
        for (c, d) in non[i + 1:]:
            m1 = int(P[a, b] + P1[c, d]); sh = {a, b} & {c, d}
            if sh:
                w = sh.pop(); q = int(C2[a + b - w, c + d - w])
            else:
                q = int(A[b, c] * A[d, a] + A[b, d] * A[c, a])
            out.append((m1, int(P[a, b] + P[c, d]) + q, (a, b), (c, d)))
    return out


def self_test():
    ok = True
    def t(name, cond):
        nonlocal ok
        ok &= bool(cond); print(f"  {'OK ' if cond else 'BAD'} {name}")
    def graph(n, edges):
        A = np.zeros((n, n), dtype=np.int64)
        for u, v in edges:
            A[u, v] = A[v, u] = 1
        return A
    K = lambda n: graph(n, itertools.combinations(range(n), 2))
    C4 = graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    K33 = graph(6, [(i, j) for i in range(3) for j in range(3, 6)])
    Q3 = graph(8, [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < i ^ (1 << b)])
    Pet = graph(10, [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)])
    for name, A, c in (("C4", C4, 1), ("K4", K(4), 3), ("K5", K(5), 15), ("K_{3,3}", K33, 9), ("cube Q3", Q3, 6), ("Petersen", Pet, 0)):
        t(f"{name}: brute {c4_brute(A)} = trace {c4_trace(A)} = {c}", c4_brute(A) == c4_trace(A) == c)
    t("c4_free rejects C4, K4, K_{3,3}, Q3 and accepts Petersen", not any(map(c4_free, (C4, K(4), K33, Q3))) and c4_free(Pet))
    rng = random.Random(1)
    # random C4-free graphs: greedy random edge insertion
    def rand_c4free(n, tries):
        A = np.zeros((n, n), dtype=np.int64)
        for _ in range(tries):
            u, v = rng.sample(range(n), 2)
            if not A[u, v]:
                A[u, v] = A[v, u] = 1
                if not c4_free(A):
                    A[u, v] = A[v, u] = 0
        return A
    bad1 = bad2 = 0
    for _ in range(20):
        A = rand_c4free(9, 40); P = A @ A @ A
        for u, v in itertools.combinations(range(9), 2):
            if not A[u, v]:
                B = A.copy(); B[u, v] = B[v, u] = 1
                bad1 += P[u, v] != c4_brute(B)
        for m1, m2, e1, e2 in best_two(A)[:150]:
            B = A.copy()
            for x, y in (e1, e2):
                B[x, y] = B[y, x] = 1
            bad2 += not (m1 == m2 == c4_brute(B))
    t(f"one added edge: (A^3)[u][v] = brute-force count (20 random C4-free graphs on 9 vertices, all non-edges): {bad1} mismatches", bad1 == 0)
    t(f"two added edges: method 1 = method 2 = brute force (3000 pairs): {bad2} mismatches", bad2 == 0)
    # the reduction itself, by brute force at small n: min(3, min #C4 over ALL graphs with ex(n)+1 edges) must equal
    # min(3, L(n,ex)+1 edge, L(n,ex-1)+2 edges), the lists taken from geng -f (C4-free) and geng (all graphs)
    try:
        for n, ex in ((7, 9), (8, 11), (9, 13)):
            gen = lambda e, f: subprocess.run(['geng', '-q'] + (['-f'] if f else []) + [str(n), f'{e}:{e}'],
                                              capture_output=True, text=True, check=True).stdout.split()
            direct = min(c4_trace(g6(x)) for x in gen(ex + 1, False))
            one = min(int((g6(x) @ g6(x) @ g6(x))[u, v]) for x in gen(ex, True)
                      for u, v in itertools.combinations(range(n), 2) if not g6(x)[u, v])
            two = min(m1 for x in gen(ex - 1, True) for m1, _, _, _ in best_two(g6(x)))
            t(f"reduction at n={n}: min #C4 over all graphs with {ex + 1} edges = {direct}; L(n,ex)+1: {one}; L(n,ex-1)+2: {two}",
              min(direct, 3) == min(one, two, 3))
    except FileNotFoundError:
        print("  (geng not found: reduction tests skipped)")
    # negative controls on list checking and on the h computation
    import tempfile, os
    with tempfile.TemporaryDirectory() as d:
        g = to_g6(Pet); f1 = os.path.join(d, 'L_10_15.g6'); open(f1, 'w').write(g + '\n')
        t("list check accepts the Petersen graph as L_10_15", check_lists([f1]))
        f2 = os.path.join(d, 'L_10_14.g6'); open(f2, 'w').write(g + '\n')
        t("list check rejects a wrong edge count", not check_lists([f2]))
        f3 = os.path.join(d, 'L_8_12.g6'); open(f3, 'w').write(to_g6(Q3) + '\n')
        t("list check rejects a graph with 4-cycles (cube)", not check_lists([f3]))
        perm = list(range(10)); rng.shuffle(perm); Pp = Pet[np.ix_(perm, perm)]
        f4 = os.path.join(d, 'L_10_15.g6'); open(f4, 'w').write(g + '\n' + to_g6(Pp) + '\n')
        t("list check rejects an isomorphic duplicate (relabelled Petersen)", not check_lists([f4]))
    return ok


def main():
    if sys.argv[1] == '--self-test':
        ok = self_test(); print("SELF-TEST PASSED" if ok else "SELF-TEST FAILED"); sys.exit(0 if ok else 1)
    if sys.argv[1] == '--witness':
        EX = {20: 46, 21: 50, 22: 52, 23: 56, 28: 76, 29: 80, 34: 102, 35: 106}
        ok = True
        for line in open(sys.argv[2]):
            if line.startswith('#') or not line.strip():
                continue
            n, c, G = line.split()[:3]; n, c = int(n), int(c); A = g6(G)
            good = len(A) == n and A.sum() // 2 == EX[n] + 1 and c4_brute(A) == c4_trace(A) == c
            ok &= good
            print(f"n={n}: {A.sum() // 2} edges (ex+1 = {EX[n] + 1}), 4-cycles: brute force {c4_brute(A)}, trace {c4_trace(A)}, claimed {c}: {'OK' if good else 'BAD'}")
        print("WITNESSES OK" if ok else "WITNESS CHECK FAILED"); sys.exit(0 if ok else 1)
    if sys.argv[1] == '--lists':
        ok = check_lists(sys.argv[2:]); print("LISTS OK" if ok else "LIST CHECK FAILED"); sys.exit(0 if ok else 1)
    n = int(sys.argv[1]); Lex = [l for l in open(sys.argv[2]).read().split()]; Lm1 = [l for l in open(sys.argv[3]).read().split()]
    ex = int(g6(Lex[0]).sum() // 2)
    iu = np.triu_indices(n, 1)
    best1 = (10 ** 9, None)
    for s in Lex:
        A = g6(s); assert len(A) == n and A.sum() // 2 == ex and c4_free(A)
        P = A @ A @ A
        for u, v in zip(*iu):
            if not A[u, v] and P[u, v] < best1[0]:
                best1 = (int(P[u, v]), (s, [(int(u), int(v))]))
    best2 = (10 ** 9, None); pairs = 0
    for s in Lm1:
        A = g6(s); assert len(A) == n and A.sum() // 2 == ex - 1 and c4_free(A)
        P = A @ A @ A; C2 = A @ A
        non = [(int(u), int(v)) for u, v in zip(*iu) if not A[u, v]]
        for i, (a, b) in enumerate(non):
            A1 = A.copy(); A1[a, b] = A1[b, a] = 1
            P1 = A1 @ A1 @ A1
            for (c, d) in non[i + 1:]:
                m1 = int(P[a, b] + P1[c, d])
                sh = {a, b} & {c, d}
                if sh:
                    w = sh.pop(); x = a + b - w; y = c + d - w
                    q = int(C2[x, y])
                else:
                    q = int(A[b, c] * A[d, a] + A[b, d] * A[c, a])
                m2 = int(P[a, b] + P[c, d]) + q
                assert m1 == m2, (s, (a, b), (c, d), m1, m2)
                pairs += 1
                if m1 < best2[0]:
                    best2 = (m1, (s, [(a, b), (c, d)]))
    print(f"n={n} ex={ex}: |L(n,ex)|={len(Lex)}, |L(n,ex-1)|={len(Lm1)}, pairs checked={pairs}")
    print(f"  min #C4 after adding 1 edge to L(n,ex):    {best1[0]}  witness {best1[1]}")
    print(f"  min #C4 after adding 2 edges to L(n,ex-1): {best2[0]}  witness {best2[1]}")
    for val, wit in (best1, best2):
        if wit is None:
            continue
        A = g6(wit[0])
        for u, v in wit[1]:
            A[u, v] = A[v, u] = 1
        bf = c4_brute(A); tr = c4_trace(A)
        print(f"  witness recount: edges {A.sum() // 2}, 4-cycles brute force {bf}, trace formula {tr}")
        assert bf == tr == val
    mn = min(best1[0], best2[0])
    if mn <= 3:
        print(f"=> h({n}) = {mn}  (lower bound: every graph with ex+1 edges and <= 2 four-cycles is one of these augmentations;"
              f" upper bound: the witness)")
    else:
        print(f"=> h({n}) >= 3")


if __name__ == '__main__':
    main()
