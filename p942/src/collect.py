#!/usr/bin/env python3
"""Collect candidates from all run JSON files; for each k keep the least n with >= k exact hits
(b <= bmax); write data/witnesses.json rows (k, n, pairs)."""
import json, glob, sys
from math import isqrt
def hit(n,b):
    b3=b**3; a=isqrt(((n+1)**2-1)//b3)
    return a if a*a*b3>n*n else 0
files=sys.argv[2:]
out=sys.argv[1]
allc={}
for f in files:
    d=json.load(open(f))
    for c in d['cands']:
        n=int(c['n'])
        pairs=[(int(a),int(b)) for a,b in c['witnesses']]
        # re-verify
        assert all(hit(n,b)==a for a,b in pairs)
        if n not in allc or len(pairs)>len(allc[n][0]):
            allc[n]=(pairs,f)
best={}
for n,(pairs,f) in allc.items():
    for k in range(1,len(pairs)+1):
        if k not in best or n<best[k][0]: best[k]=(n,pairs,f)
rows=[]
for k in sorted(best):
    if k<14: continue
    n,pairs,f=best[k]
    rows.append({'k':k,'n':str(n),'pairs':[[str(a),b] for a,b in pairs],'found_by':f.split('/')[-1]})
json.dump({'rows':rows},open(out,'w'),indent=1)
for r in rows: print(r['k'],r['n'],'%.3e'%int(r['n']),len(r['pairs']),r['found_by'])
