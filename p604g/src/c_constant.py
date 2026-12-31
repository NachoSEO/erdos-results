# Independent numerical check of C = C_{b_3} = 2^{-1/2} 3^{-1/4} prod_{p == 2 mod 3} (1-p^{-2})^{-1/2}
import math, sys
P = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
sieve = bytearray([1]) * (P + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(P**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(range(i*i, P+1, i)))
s = 0.0; c = 0.0
for p in range(2, P + 1):
    if sieve[p] and p % 3 == 2:
        y = -0.5 * math.log1p(-1.0 / (p * p)) - c; t = s + y; c = (t - s) - y; s = t
base = -0.5 * math.log(2) - 0.25 * math.log(3)
lo = math.exp(base + s)
hi = lo * math.sqrt((P + 1) / P)
print("C in [%.15f, %.15f]  (primes <= %d)" % (lo, hi, P))
