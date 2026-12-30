"""Keep a subfamily of the coverings found by excl.py in which every 1- or 2-subset of the
moduli is still avoided by some covering (transversal number >= 3). Largest systems are tried
for removal first. Usage: reduce.py covers.txt > coverings.txt"""
import itertools, sys
lines = [l.strip() for l in open(sys.argv[1]) if l.strip()]
C = [frozenset(int(t.split(':')[0]) for t in l.split()) for l in lines]
def tau3(idx):
    M = sorted(set().union(*[C[i] for i in idx]))
    return not any(all(set(D) & C[i] for i in idx) for r in (1, 2) for D in itertools.combinations(M, r))
idx = list(range(len(C)))
for i in sorted(idx, key=lambda i: -len(C[i])):
    t = [j for j in idx if j != i]
    if tau3(t): idx = t
print('\n'.join(lines[i] for i in idx))
