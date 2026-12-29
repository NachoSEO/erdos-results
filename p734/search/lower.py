"""Counting lower bound for F(n): cap c is impossible if no block-size vector (N_r <= c) satisfies
 (1) sum N_r C(r,2) = C(n,2)
 (2) S = sum N_r (r-1) >= K(n-K) + K - 1, K the largest size used
 (3) sum N_r >= n (de Bruijn-Erdos).
Returns the list of feasible K for cap c."""
import sys
from math import comb

def feasible(n, cap):
    target = comb(n, 2)
    out = []
    for K in range(2, n):
        # states: dict (P,S) -> max number of blocks
        st = {(0, 0): 0}
        for r in range(2, K + 1):
            lo = 1 if r == K else 0
            new = {}
            for (P, S), b in st.items():
                for m in range(lo, cap + 1):
                    P2 = P + m * comb(r, 2)
                    if P2 > target: break
                    key = (P2, S + m * (r - 1))
                    if new.get(key, -1) < b + m:
                        new[key] = b + m
            st = new
        need = K * (n - K) + K - 1
        if any(P == target and S >= need and b >= n for (P, S), b in st.items()):
            out.append(K)
    return out

if __name__ == '__main__':
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        c = 1
        while not feasible(n, c):
            c += 1
        print(n, 'lower bound F(n) >=', c, 'feasible K at that cap:', feasible(n, c), flush=True)
