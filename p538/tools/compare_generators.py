"""Cross-check: the solver's incremental constraint generator (src/m538.py, built from the prime
factors of each new element N) and the verifier's direct generator (verify538.py, factoring every
m <= X*P) give the same constraint family at level X.  Usage: python3 tools/compare_generators.py r X"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'src'))
sys.path.insert(0, os.path.join(here, '..'))
from m538 import spf_sieve, omega_sieve, prime_factors, SMALL_PRIMES
from verify538 import gen_constraints

r, X = int(sys.argv[1]), int(sys.argv[2])
spf = spf_sieve(X)
om = omega_sieve(spf, X)
inc = {}
for N in range(2, X + 1):
    if om[N] < r:
        continue
    ps = sorted(prime_factors(spf, N), reverse=True)
    for p in SMALL_PRIMES:
        if p >= ps[r - 1]:
            break
        m = p * N
        inc[m] = tuple(sorted([N] + [m // q for q in ps if q > p]))
direct = gen_constraints(r, X)
print(f'r={r} X={X}: incremental {len(inc)} constraints, direct {len(direct)}, identical: {inc == direct}')
assert inc == direct
