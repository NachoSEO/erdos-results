#!/usr/bin/env python3
"""Compare the entries of data/entries.tsv with earlier upper bounds for p_r.

(1) The greedy chain of Hasler's bound a(n+1) <= min{2k*a(n) - 1 prime}: g(21) = a(21) =
    2111817171521053 (OEIS A005113) and g(r+1) = the least prime 2k*g(r) - 1. Its terms
    g(22), g(23), g(24) are exactly S. Fuerstenberg's withdrawn OEIS values a(22), a(23), a(24)
    (A005113 history, edit #84; see README).
(2) The bounds stated in the review of submission 3n7ciz (Iban Ameztoy, 27 Dec 2026, r <= 43):
    entry < 6^r (r <= 24), 7^r (25-30), 8^r (31-38), 9^r (39-43); the review gives the r-th
    roots "about 5.9 at r = 22" and "8.9 at r = 43".
Writes data/comparison.tsv. Primality here is sympy's BPSW test; this file is a comparison,
not part of the proof.
"""
import os
from math import log10
from sympy import isprime

here = os.path.dirname(os.path.abspath(__file__))
rows = [l.split('\t') for l in open(os.path.join(here, 'data', 'entries.tsv')) if not l.startswith('class')]
ours = {int(r[0]): int(r[1]) for r in rows}
R = max(ours)


def lg(x):
    s = str(x)
    if len(s) <= 17:
        return log10(x)
    return len(s) - 1 + log10(int(s[:17]) / 10 ** 16)


greedy = {21: 2111817171521053}
for r in range(21, R):
    g, k = greedy[r], 1
    while not isprime(2 * k * g - 1):
        k += 1
    greedy[r + 1] = 2 * k * g - 1


def iban_base(r):
    return 6 if r <= 24 else 7 if r <= 30 else 8 if r <= 38 else 9 if r <= 43 else None


out = open(os.path.join(here, 'data', 'comparison.tsv'), 'w')
out.write('class\tlog10_ours\troot_ours\tlog10_greedy\troot_greedy\tours_below_greedy_by_10^\tbound_3n7ciz\tours_below_bound\n')
for r in range(22, R + 1):
    lo, lgr = lg(ours[r]), lg(greedy[r])
    b = iban_base(r)
    out.write('%d\t%.4f\t%.4f\t%.4f\t%.4f\t%.3f\t%s\t%s\n' % (
        r, lo, 10 ** (lo / r), lgr, 10 ** (lgr / r), lgr - lo,
        ('%d^r' % b) if b else '-', ('yes' if ours[r] < b ** r else 'NO') if b else '-'))
out.close()
print(open(os.path.join(here, 'data', 'comparison.tsv')).read())
