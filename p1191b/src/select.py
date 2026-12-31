"""Select a small set of witnesses from a pool of rulers and write DATA_DIR/{witnesses.txt,
claimed_bounds.csv, prior_bounds.csv}.  The pool (not included: it holds other people's rulers, used
as guides and for the comparison) has lines "tag: b_0,b_1,...".  Rulers tagged jartox11_n<n> are
jartox11's published rulers (n <= 60); "mianchowla_prefix" is the greedy Mian-Chowla ruler.
Usage: python3 select.py POOL DATA_DIR LO HI"""
import sys, os
from fractions import Fraction as F

POOLFILE, DATA, LO, HI = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
HERE = os.path.dirname(os.path.abspath(POOLFILE))

def is_golomb(b):
    s = set()
    for j in range(len(b)):
        for i in range(j):
            d = b[j] - b[i]
            if d in s or d <= 0: return False
            s.add(d)
    return b[0] == 0

pool = []
for line in open(POOLFILE):
    tag, marks = line.split(':', 1)
    b = list(map(int, marks.replace(',', ' ').split()))
    pool.append((tag.strip(), b))
jartox = {int(t.split('_n')[1]): b for t, b in pool if t.startswith('jartox11_')}

def pmax(b):
    out, m = [None], F(0)
    for k in range(1, len(b)):
        m = max(m, F(b[k], k * k)); out.append(m)
    return out

# prior bounds (numbers only, with sources)
prior = {}
src_j = 'jartox11, erdosproblemaday.com submission 85sdqn (VERIFIED), github.com/jartox11/erdos-mining @ 8210afe problems/1191/results/best.txt'
for n, b in jartox.items():
    if n >= 38:
        prior[n] = (pmax(b)[n], src_j)
for n in range(61, 71):
    prior[n] = (F(545, 256), 'Nacho Mascort, erdosproblemaday.com submission cguyku (VERIFIED), 71-mark ruler; earlier D. Balsa github.com/davidbp87-droid/erdos-1191-rho61-70 @ f06dc76: 2.160172-2.175620')
# n >= 71: implied by the greedy (Mian-Chowla) prefix shared by the public log-envelope rulers
mc = None
for t, b in pool:
    if t == 'mianchowla_prefix':
        mc = b
if mc is None:
    raise SystemExit('pool needs the mianchowla_prefix line')
pm_mc = pmax(mc)
for n in range(71, min(HI, len(mc) - 1) + 1):
    prior[n] = (pm_mc[n], 'no stated bound found; implied by the greedy Mian-Chowla prefix (OEIS A005282 minus 1) shared by the public log-envelope rulers: D. Balsa github.com/davidbp87-droid/erdos-1191-envelope-721 @ d0234cc (4meh2k), N. F. Martini github.com/rolottr/erdos-1191-sidon-profile @ 500c4f3 (np7p8n)')

def eff(n):
    vals = [prior[m][0] for m in prior if m >= n]
    return min(vals) if vals else None

ours = [(t, b) for t, b in pool if not t.startswith('jartox11_') and not t.startswith('cguyku') and t != 'mianchowla_prefix']
for t, b in ours:
    assert is_golomb(b), t
best = {}
for t, b in ours:
    pm = pmax(b)
    for n in range(LO, min(HI, len(b) - 1) + 1):
        if n not in best or pm[n] < best[n][0]:
            best[n] = (pm[n], t, b)
claims = {n: v for n, v in best.items() if eff(n) is not None and v[0] < eff(n)}
# witness set: greedy cover, longest useful ruler first
need = dict(claims)
chosen = []
while need:
    cands = {}
    for t, b in ours:
        pm = pmax(b)
        cov = [n for n in need if n < len(b) and pm[n] == need[n][0]]
        if cov:
            cands[t] = (len(cov), cov, b)
    t = max(cands, key=lambda x: (cands[x][0], -len(cands[x][2])))
    _, cov, b = cands[t]
    chosen.append((t, b[:max(cov) + 1], cov))
    for n in cov:
        del need[n]
chosen.sort(key=lambda x: len(x[1]))

def lcp(a, c):
    i = 0
    while i < min(len(a), len(c)) and a[i] == c[i]:
        i += 1
    return i

os.makedirs(DATA, exist_ok=True)
with open(os.path.join(DATA, 'witnesses.txt'), 'w') as f:
    f.write('# Golomb rulers 0 = b_0 < ... < b_N, marks comma-separated, one per line.\n')
    f.write('# Found with src/rhox.c driven by src/ladder.py; see README for provenance and credits.\n')
    for t, b, cov in chosen:
        f.write(','.join(map(str, b)) + '\n')
with open(os.path.join(DATA, 'claimed_bounds.csv'), 'w') as f:
    f.write('n,bound,decimal,attained_at_k,witness_marks,prior_bound,prior_decimal\n')
    for n in sorted(claims):
        c = claims[n][0]
        w = next(b for t, b, cov in chosen if n in cov)
        k = next(k for k in range(1, n + 1) if F(w[k], k * k) == c)
        e = eff(n)
        f.write(f'{n},{c.numerator}/{c.denominator},{float(c):.6f},{k},{len(w)},{e.numerator}/{e.denominator},{float(e):.6f}\n')
with open(os.path.join(DATA, 'prior_bounds.csv'), 'w') as f:
    f.write('n,bound,decimal,source\n')
    for n in sorted(prior):
        if n >= min(claims) - 0 or n >= 38:
            v, s = prior[n]
            f.write(f'{n},{v.numerator}/{v.denominator},{float(v):.6f},"{s}"\n')
print('claims:', len(claims), 'n =', min(claims), '..', max(claims), 'missing:', [n for n in range(LO, HI + 1) if n not in claims])
import json
prov = []
for t, b, cov in chosen:
    jl = max((lcp(b, jb), jn) for jn, jb in jartox.items())
    cs = sorted(cov)
    prov.append(dict(tag=t, marks=len(b), cov=(f'{cs[0]}' if len(cs) == 1 else f'{cs[0]}..{cs[-1]}' if cs[-1] - cs[0] + 1 == len(cs) else ', '.join(map(str, cs))), lcp=jl[0], jn=jl[1]))
json.dump(prov, open(os.path.join(HERE, 'provenance.json'), 'w'), indent=1)
for t, b, cov in chosen:
    jl = max((lcp(b, jb), jn) for jn, jb in jartox.items())
    print(f'{t}: {len(b)} marks, covers n={min(cov)}..{max(cov)} ({len(cov)}), longest common prefix with jartox11 n={jl[1]}: {jl[0]} marks')
for n in sorted(claims):
    print(n, claims[n][0], f'{float(claims[n][0]):.6f}', 'prior', f'{float(eff(n)):.6f}')
