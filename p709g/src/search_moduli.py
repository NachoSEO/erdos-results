import math, sympy, sys
from functools import lru_cache
def image_size(q, j):
    return len({(d*d + j*d) % q for d in range(q)})
@lru_cache(None)
def sq_odd(pe): return image_size(pe, 0)
def two_part(a, t):
    q = 2**a
    per = [image_size(q, j) for j in range(2*q)] if q > 1 else [1]
    I = [per[j % len(per)] for j in range(t)]
    best = None
    for lam in range(t):
        S = sum((abs(j-lam)+1)*I[j] for j in range(t))
        if best is None or S < best[0]: best = (S, lam)
    return best
odd_primes = list(sympy.primerange(3, 600))
def maxe(p): return 3 if p == 3 else (2 if p <= 7 else 1)
items = {p: [(p**e, sq_odd(p**e)) for e in range(1, maxe(p)+1)] for p in odd_primes[:40]}
# fractional bound: rho[i] = min over primes p>=odd_primes[i] and e of cost/value
rho = []
vals = [min(math.log(pe)/math.log(pe/s) for pe, s in items[p]) for p in odd_primes[:40]]
for i in range(40): rho.append(min(vals[i:]))
def best_Q(t):
    best = [None, None]
    for a in range(0, 7):
        S2, lam = two_part(a, t); q2 = 2**a
        def dfs(i, Qo, P):
            Q = Qo*q2
            if best[0] is not None and Q >= best[0]: return
            if Q > S2*P:
                best[0] = Q; best[1] = (a, lam); return
            if i >= 40: return
            need = math.log(S2*P/Q)
            if best[0] is not None and math.log(Q) + rho[i]*need >= math.log(best[0]) + 1e-12: return
            p = odd_primes[i]
            for pe, s in items[p]:
                dfs(i+1, Qo*pe, P*s)
            dfs(i+1, Qo, P)
        dfs(0, 1, 1)
    return best
if __name__ == "__main__":
    T0, T1 = int(sys.argv[1]), int(sys.argv[2])
    for t in range(T0, T1+1):
        Q, (a, lam) = best_Q(t)
        fac = sympy.factorint(Q)
        print(t, t+1, Q, "*".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(fac.items())), lam, flush=True)
