#!/usr/bin/env python3
"""Verifier B for Erdos #709 configurations (written separately from verify_config.py).

1. Re-parses each configuration, checks that the steps are pairwise distinct by
   sorting, and counts each layer by sorting and de-duplicating.
2. With --hall, builds a concrete instance: moduli m_i = T + L*delta_i with
   L = lcm(1..span) (a different embedding constant than verifier A), the CRT
   solution X of X = -L*beta_i (mod m_i), and the open block between
   max_i (X + L*beta_i - m_i) and min_i (X + L*beta_i + k*m_i). For each modulus it
   lists its multiples in the block in closed form (no scanning), checks that the
   block is longer than k*max(m_i), and computes a maximum bipartite matching
   (moduli -> distinct multiples) with augmenting paths. Hall fails iff the
   matching is smaller than the number of moduli.
3. With --strict, checks strict minimality (no proper sub-configuration is
   deficient) on the bipartite graph progressions -> layer points (j, beta+j*delta):
   a maximum matching by augmenting paths (Kuhn) gives the deficiency N - nu; the
   file is strictly minimal iff the deficiency is 1 and every progression is reachable
   from the unmatched one by an alternating path (equivalently, every progression is
   left unmatched by some maximum matching, so every P - {i} satisfies Hall).

usage: verify_b.py FILE... [--hall] [--strict]
       verify_b.py INSTANCE... --instance   (check an explicit integer instance file)
       verify_b.py --self-test
"""
import sys
from math import gcd

sys.set_int_max_str_digits(0)
sys.setrecursionlimit(100000)


def parse(path):
    rows, k = [], None
    for raw in open(path):
        s = raw.split('#')[0].strip()
        if not s:
            continue
        if s.startswith('k='):
            k = int(s.split('=')[1])
        else:
            a, b = s.split()
            rows.append((int(a), int(b)))
    return k, rows


def count_layers(k, rows):
    sizes = []
    for j in range(k):
        vals = sorted(b + j * d for b, d in rows)
        sizes.append(sum(1 for t, v in enumerate(vals) if t == 0 or v != vals[t - 1]))
    return sizes


def steps_distinct(rows):
    ds = sorted(d for _, d in rows)
    return all(ds[t] != ds[t + 1] for t in range(len(ds) - 1))


def lcm_upto(n):
    v = 1
    for t in range(2, n + 1):
        v = v * t // gcd(v, t)
    return v


def crt_pairwise(res, mods):
    """Garner-free CRT by successive substitution, with explicit consistency check."""
    x, m = 0, 1
    for r, n in zip(res, mods):
        g = gcd(m, n)
        assert g == 1, 'moduli not coprime'
        inv = pow(m % n, -1, n)
        x = x + m * (((r - x) % n) * inv % n)
        m *= n
    for r, n in zip(res, mods):
        assert (x - r) % n == 0
    return x


def max_matching(adj, nright):
    match_r = {}

    def try_assign(u, seen):
        for v in adj[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in match_r or try_assign(match_r[v], seen):
                match_r[v] = u
                return True
        return False

    return sum(1 for u in range(len(adj)) if try_assign(u, set()))


def kuhn(adj, nright):
    """Maximum matching by augmenting paths, iterative; returns (size, match_l, match_r)."""
    match_l = [-1] * len(adj)
    match_r = [-1] * nright
    for root in range(len(adj)):
        # quick pass: a free neighbour
        free = next((v for v in adj[root] if match_r[v] == -1), None)
        if free is not None:
            match_l[root], match_r[free] = free, root
            continue
        parent = {root: None}          # left vertex -> (previous left vertex, via right vertex)
        stack = [root]
        end = None
        seen_r = set()
        while stack and end is None:
            u = stack.pop()
            for v in adj[u]:
                if v in seen_r:
                    continue
                seen_r.add(v)
                w = match_r[v]
                if w == -1:
                    end = (u, v)
                    break
                if w not in parent:
                    parent[w] = (u, v)
                    stack.append(w)
        if end is None:
            continue
        u, v = end
        while True:                    # flip the augmenting path back to the root
            match_l[u], match_r[v] = v, u
            if parent[u] is None:
                break
            u, v = parent[u]           # parent takes the right vertex u held before
    size = sum(1 for x in match_l if x != -1)
    return size, match_l, match_r


def strict_minimality(k, rows):
    pts = {}
    adj = []
    for b, d in rows:
        adj.append([pts.setdefault((j, b + j * d), len(pts)) for j in range(k)])
    size, match_l, match_r = kuhn(adj, len(pts))
    # sanity: the matching is a matching
    assert all(match_r[v] == u for u, v in enumerate(match_l) if v != -1)
    deficiency = len(rows) - size
    reach = {u for u in range(len(rows)) if match_l[u] == -1}
    todo = list(reach)
    while todo:
        u = todo.pop()
        for v in adj[u]:
            w = match_r[v]
            if w != -1 and w not in reach:
                reach.add(w)
                todo.append(w)
    return deficiency, len(reach)


def hall_instance(k, rows):
    ds = [d for _, d in rows]
    span = max(ds) - min(ds)
    L = lcm_upto(max(span, 2))
    T = L + 1
    while True:
        mods = [T + L * d for d in ds]
        if min(mods) >= 2 and all(gcd(T, p) == 1 for p in (L,)):
            lo_rel = max(L * b - m for (b, _), m in zip(rows, mods))
            hi_rel = min(L * b + k * m for (b, _), m in zip(rows, mods))
            if hi_rel - lo_rel - 1 > k * max(mods):
                break
        T += L
    for i in range(len(mods)):
        for j in range(i + 1, len(mods)):
            assert gcd(mods[i], mods[j]) == 1
    X = crt_pairwise([(-L * b) % m for (b, _), m in zip(rows, mods)], mods)
    a, z = X + lo_rel, X + hi_rel          # block = {a+1, ..., z-1}
    length = z - a - 1
    adj, index = [], {}
    for m in mods:
        lo_j = a // m + 1                  # smallest j with j*m > a
        hi_j = (z - 1) // m                # largest j with j*m <= z-1
        lst = []
        for j in range(lo_j, hi_j + 1):
            x = j * m - a                  # offset inside the block
            if x not in index:
                index[x] = len(index)
            lst.append(index[x])
        adj.append(lst)
    mm = max_matching(adj, len(index))
    return dict(n=len(mods), M=max(mods), length=length, multiples=len(index),
                matching=mm, ratio=length / max(mods))


def check(path, hall, strict=False):
    k, rows = parse(path)
    sizes = count_layers(k, rows)
    ok = steps_distinct(rows) and sum(sizes) < len(rows)
    print(f'{path}: k={k} N={len(rows)} steps_distinct={steps_distinct(rows)} '
          f'layers={sizes} sum={sum(sizes)} deficient={ok}')
    if ok and strict:
        dfc, reach = strict_minimality(k, rows)
        good = dfc == 1 and reach == len(rows)
        print(f'   strict: max matching={len(rows) - dfc} deficiency={dfc} '
              f'alternating-reachable={reach}/{len(rows)} -> '
              f'{"STRICTLY MINIMAL" if good else "NOT strictly minimal"}')
        ok = ok and good
    if ok and hall:
        h = hall_instance(k, rows)
        good = h['length'] > k * h['M'] and h['matching'] < h['n']
        print(f'   hall: n={h["n"]} max(A) has {len(str(h["M"]))} digits, block/max={h["ratio"]:.5f}, '
              f'distinct multiples={h["multiples"]}, max matching={h["matching"]} -> '
              f'{"Hall fails" if good else "NO OBSTRUCTION"}')
        ok = ok and good
    return ok


def check_instance(path):
    """Check an integer instance file: k, n, s, L, then n integers (the set A)."""
    nums = [int(x) for x in (l.split('#')[0].strip() for l in open(path)) if x]
    k, n, s, L = nums[:4]
    A = nums[4:]
    M = max(A)
    ok_basic = len(A) == n and len(set(A)) == n and min(A) >= 2 and L > k * M
    adj, index = [], {}
    for m in A:
        lst = []
        for j in range((s - 1) // m + 1, (s + L - 1) // m + 1):
            x = j * m - s                  # offset inside the block
            if x not in index:
                index[x] = len(index)
            lst.append(index[x])
        adj.append(lst)
    mm = max_matching(adj, len(index))
    ok = ok_basic and mm < n
    print(f'{path}: k={k} n={n} distinct>=2={len(set(A)) == n and min(A) >= 2} '
          f'L>k*max(A)={L > k * M} (L/max(A)={L / M:.6f}) multiples in block={len(index)} '
          f'max matching={mm} -> {"no distinct multiples: f(n) > k" if ok else "NOT a counterexample"}')
    return ok


def self_test():
    import os
    import tempfile
    res = True
    d = tempfile.mkdtemp()
    cases = {
        # the 3x2 grid of van Doorn-Li-Tang (k=2): deficient
        'grid': ('k=2\n0 1\n0 2\n0 3\n5 -4\n5 -3\n5 -2\n', True),
        # same grid with one progression moved off the grid: not deficient
        'moved': ('k=2\n0 1\n0 2\n0 3\n5 -4\n5 -3\n6 -2\n', False),
        # repeated step: rejected
        'repeat': ('k=2\n0 1\n0 2\n0 3\n5 -4\n5 -3\n7 1\n', False),
        # k=3 configuration with 17 progressions from U={0,1,3,4,7,8}
        'k3': ('k=3\n' + ''.join(f'{2*b} {c-b}\n' for b in (0, 1, 3, 4, 7, 8)
                                  for c in (0, 1, 3, 4, 7, 8) if b + c in (4, 7, 8, 11)), True),
    }
    for name, (txt, expect) in cases.items():
        p = os.path.join(d, name + '.txt')
        open(p, 'w').write(txt)
        got = check(p, hall=True)
        print(f'  control {name}: expected {expect}, got {got}')
        res &= (got == expect)
    grid = '0 1\n0 2\n0 3\n5 -4\n5 -3\n5 -2\n'
    strict_cases = {
        # the grid is strictly minimal
        'strict-grid': ('k=2\n' + grid, True),
        # grid plus a progression with one private point: deficient, deficiency 1, core 6 of 7
        'strict-extra': ('k=2\n' + grid + '0 4\n', False),
        # two disjoint grids: deficiency 2
        'strict-two-grids': ('k=2\n' + grid + '100 11\n100 12\n100 13\n105 6\n105 7\n105 8\n', False),
    }
    for name, (txt, expect) in strict_cases.items():
        p = os.path.join(d, name + '.txt')
        open(p, 'w').write(txt)
        got = check(p, hall=False, strict=True)
        print(f'  control {name}: expected {expect}, got {got}')
        res &= (got == expect)
    import shutil
    shutil.rmtree(d, ignore_errors=True)
    print('SELF-TEST', 'PASS' if res else 'FAIL')
    return res


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--self-test' in args:
        sys.exit(0 if self_test() else 1)
    if '--instance' in args:
        allok = all(check_instance(p) for p in args if not p.startswith('--'))
        print('ALL OK' if allok else 'FAILURE')
        sys.exit(0 if allok else 1)
    hall = '--hall' in args
    strict = '--strict' in args
    allok = all([check(p, hall, strict) for p in args if not p.startswith('--')])
    print('ALL OK' if allok else 'FAILURE')
    sys.exit(0 if allok else 1)
