#!/usr/bin/env python3
"""Summary statistics of the census file (writes data/counts_by_a.txt, prints a report)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify import factor, load

HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "data", "hits_a1-1000_n1e18.txt")
rows = load(path)
pairs = [(a, n) for (a, n, _, _) in rows]

# OEIS rows, terms <= 10^18 (A203966: a=1, A207667: a=2, A392283: a=3)
OEIS = {
    1: [1, 2, 3, 15, 255, 65535, 83623935, 4294967295, 6992962672132095],
    2: [1, 2, 4, 6, 10, 30, 70, 510, 2590, 131070, 3359230, 167247870, 8589934590, 13985925344264190],
    3: [1, 2, 3, 5, 9, 21, 45, 285, 765, 27645, 196605, 41067645, 72787965, 250871805, 4295098365,
        12884901885, 23307153405, 172130669565, 1766029428523005, 20978888016396285],
}
print("file:", path)
print("pairs:", len(pairs), " distinct n:", len({n for _, n in pairs}))
for a, terms in OEIS.items():
    mine = sorted(n for (b, n) in pairs if b == a)
    print("a=%d: %d solutions <= 1e18, equal to OEIS terms <= 1e18: %s" % (a, len(mine), mine == terms))

print("\ncumulative counts  X  | a in 1..100 | a in 101..1000 | all")
for e in range(6, 19):
    X = 10 ** e
    c1 = sum(1 for a, n in pairs if a <= 100 and n <= X)
    c2 = sum(1 for a, n in pairs if a > 100 and n <= X)
    print("  10^%-2d | %6d | %6d | %6d" % (e, c1, c2, c1 + c2))

new1 = [(a, n) for a, n in pairs if a <= 100 and n > 10 ** 11]
new2 = [(a, n) for a, n in pairs if a > 100 and n > 10 ** 10]
print("\nbeyond the previous frontiers: a<=100 & n>1e11: %d;  101<=a<=1000 & n>1e10: %d" % (len(new1), len(new2)))

big = sorted(pairs, key=lambda x: -x[1])[:10]
print("\nten largest n:")
for a, n in big:
    f = factor(n)
    print("  a=%-4d n=%d = %s" % (a, n, " * ".join(("%d^%d" % (p, e)) if e > 1 else str(p) for p, e in sorted(f.items()))))

om = {}
hi_omega = []
for a, n in pairs:
    w = len(factor(n)) if n > 1 else 0
    om[w] = om.get(w, 0) + 1
    if w >= 8:
        hi_omega.append((a, n, w))
print("\npairs by omega(n):", dict(sorted(om.items())))
print("pairs with omega(n) >= 8: %d (a<=100: %d)" % (len(hi_omega), sum(1 for x in hi_omega if x[0] <= 100)))
for a, n, w in sorted(hi_omega)[:40]:
    print("  a=%-4d n=%-20d omega=%d" % (a, n, w))

cnt = {}
for a, n in pairs:
    cnt[a] = cnt.get(a, 0) + 1
with open(os.path.join(HERE, "data", "counts_by_a.txt"), "w") as f:
    f.write("# a  number of n <= 10^18 with phi(n) | n + a  (n = 1 included)\n")
    for a in range(1, 1001):
        f.write("%d %d\n" % (a, cnt.get(a, 0)))
mx = max(cnt.items(), key=lambda x: x[1])
mn = min(cnt.items(), key=lambda x: x[1])
print("\nper-shift counts: min %d (a=%d), max %d (a=%d); written to data/counts_by_a.txt" % (mn[1], mn[0], mx[1], mx[0]))
