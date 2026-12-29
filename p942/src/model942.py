#!/usr/bin/env python3
"""Heuristic model used to plan the searches (not part of any claim).
For squarefree b >= 2 put p_b = b^(-3/2), the chance that some a^2 b^3 falls strictly between n^2
and (n+1)^2 for a random n (n must equal floor(a*b^(3/2))).  Treating the b as independent, the
count g(n) is a sum of independent Bernoulli(p_b).  This prints the model frequency of g = k next
to the census frequencies of submission gpo3t9 (n <= 31,622,776,601,683)."""
import numpy as np
B = 200000
sf = np.ones(B + 1, bool); sf[:2] = False
for p in range(2, int(B ** 0.5) + 1):
    sf[p * p::p * p] = False
p = np.array([b ** -1.5 for b in range(2, B + 1) if sf[b]])
d = np.zeros(20); d[0] = 1.0
for q in p:
    d[1:] = d[1:] * (1 - q) + d[:-1] * q
    d[0] *= (1 - q)
N = 31622776601683
census = {11: 15326, 12: 682, 13: 23}
for k in range(10, 17):
    c = census.get(k)
    print(f"k={k:2d}  model P(g=k) = {d[k]:.3e}   census {c / N:.3e}" if c else f"k={k:2d}  model P(g=k) = {d[k]:.3e}   1/P = {1 / d[k]:.2e}")
