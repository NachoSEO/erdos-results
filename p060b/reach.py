"""Degree-vector reachability: a lossless filter for intermediate levels.

Let G be a C4-free graph on NT vertices with at least ET edges and max degree <= DMAX, and let
G = H_NT > H_{NT-1} > ... > H_m be any chain in which H_{j-1} = H_j - x_j with x_j of minimum degree in H_j.
Reading the chain upwards, H_j = H_{j-1} + x_j where x_j is joined to a set T of d vertices, and:
  (1) d <= min degree of H_{j-1} + 1, and every vertex of H_{j-1} of degree < d is in T (else it would have degree < d
      in H_j, below the minimum d), and has degree exactly d-1;
  (2) every vertex of T has degree <= DMAX-1 in H_{j-1};
  (3) e(H_j) = e(H_{j-1}) + d <= ex(j).
These rules only see the degree vector c = (number of vertices of degree 0, 1, ..., DMAX). So if no sequence of moves
obeying (1)-(3) takes the degree vector of H_m to a vector with >= ET edges at NT vertices, then H_m is not in any such
chain and can be discarded.  feasible() decides this exactly, by exhaustive search over moves (every d, every multiset of
degrees for T), memoised on (n, c).
"""
import sys, itertools, json
from functools import lru_cache

EX = {0: 0, 1: 0, 2: 1, 3: 3, 4: 4, 5: 6, 6: 7, 7: 9, 8: 11, 9: 13, 10: 16, 11: 18, 12: 21, 13: 24, 14: 27, 15: 30, 16: 33,
      17: 36, 18: 39, 19: 42, 20: 46, 21: 50, 22: 52, 23: 56, 24: 59, 25: 63, 26: 67, 27: 71, 28: 76, 29: 80, 30: 85,
      31: 90, 32: 92, 33: 96, 34: 102, 35: 106, 36: 110, 37: 113}


def make(NT, ET, DMAX, dminF=0, maxtopF=None):
    """dminF: the top graph must have min degree >= dminF; maxtopF: at most this many vertices of degree DMAX at the top
    (degrees never decrease going up and never exceed DMAX, so a vertex of degree DMAX stays at DMAX)."""
    @lru_cache(maxsize=None)
    def feasible(n, c):
        e = sum(t * x for t, x in enumerate(c)) // 2
        if maxtopF is not None and c[DMAX] > maxtopF:
            return False
        if n == NT:
            return e >= ET and min(t for t, x in enumerate(c) if x) >= dminF
        delta = min(t for t, x in enumerate(c) if x)
        ub = e
        for j in range(1, NT - n + 1):
            ub = min(ub + min(DMAX, delta + j), EX[n + j])
        if ub < ET:
            return False
        for d in range(min(delta + 1, n, DMAX), -1, -1):
            if e + d > EX[n + 1]:
                continue
            base = list(c)
            if d == delta + 1:
                if c[delta] > d:
                    continue
                forced = [(delta, c[delta])]
                r = d - c[delta]
                pool = [t for t in range(delta + 1, DMAX) if c[t]]
            else:
                forced = []
                r = d
                pool = [t for t in range(0, DMAX) if c[t]]
            for choice in multisets(pool, [c[t] for t in pool], r):
                nc = base[:]
                for t, k in forced + choice:
                    nc[t] -= k; nc[t + 1] += k
                nc[d] += 1
                if feasible(n + 1, tuple(nc)):
                    return True
        return False
    return feasible


def multisets(pool, caps, r):
    """all ways to take r items from classes pool[i] (at most caps[i] each), as [(class, k)]; lowest classes first."""
    if r == 0:
        yield []
        return
    if not pool:
        return
    t, cap = pool[0], caps[0]
    for k in range(min(cap, r), -1, -1):
        for rest in multisets(pool[1:], caps[1:], r - k):
            yield ([(t, k)] if k else []) + rest


def vectors(n, e, kmin, DMAX):
    """all degree vectors (c_0..c_DMAX) with n vertices, e edges and min degree >= kmin"""
    out = []
    def rec(t, left, s, acc):
        if t == DMAX:
            if s + t * left == 2 * e:
                out.append(tuple(acc + [left]))
            return
        for x in range(0, left + 1):
            if t < kmin and x:
                break
            rec(t + 1, left - x, s + t * x, acc + [x])
    rec(0, n, 0, [])
    return out


if __name__ == '__main__':
    NT, ET, DMAX = map(int, sys.argv[1:4])
    f = make(NT, ET, DMAX)
    for spec in sys.argv[4:]:
        c = tuple(int(x) for x in spec.split(','))
        print(spec, f(sum(c), c))
