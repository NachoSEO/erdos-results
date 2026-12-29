import json, itertools, glob
from collections import Counter
def load(n):
    best=None
    for f in glob.glob(f'best_n{n}_s*.json'):
        B=json.load(open(f))['blocks']; cap=max(Counter(len(b) for b in B).values())
        if best is None or cap<best[0]: best=(cap,B)
    return best
def delete(n, B, D):
    keep=[i for i in range(n) if i not in D]; rel={p:j for j,p in enumerate(keep)}
    out=[tuple(sorted(rel[p] for p in b if p in rel)) for b in B]
    return len(keep), [b for b in out if len(b)>=2]
designs={n:load(n) for n in range(27,35)}
res={}
for n0 in range(28,35):
    cap0,B0=designs[n0]
    for d in (1,2,3):
        n=n0-d
        if n<27: continue
        bestc=None
        for D in itertools.combinations(range(n0), d):
            nn,B=delete(n0,B0,set(D))
            c=max(Counter(len(b) for b in B).values())
            if bestc is None or c<bestc[0]: bestc=(c,B)
        if n not in res or bestc[0]<res[n][0]: res[n]=(bestc[0],bestc[1],f'from n={n0} delete {d}')
for n in sorted(res): print(n, res[n][0], res[n][2], 'vs direct', designs[n][0] if n in designs else None)
json.dump({str(n):[res[n][0],res[n][1],res[n][2]] for n in res}, open('deleted.json','w'))
