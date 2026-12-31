# Collect res_k7_N*.json (written by solve.py) into data/g7.json.
import json, glob, re, sys, os
src = sys.argv[1] if len(sys.argv) > 1 else '.'
rows = []
for f in glob.glob(os.path.join(src, 'res_k7_N*.json')):
    r = json.load(open(f))
    rows.append({k: r[k] for k in ('N', 'max_avoiding', 'g', 'witness', 'cut_tuples', 'n_masks')})
rows.sort(key=lambda r: r['N'])
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'g7.json')
json.dump({'k': 7, 'convention': 'b_1<...<b_7 distinct integers (zero/negative allowed); all 21 pairwise sums in A',
           'rows': rows}, open(out, 'w'), separators=(',', ':'))
print('rows', [(r['N'], r['g']) for r in rows])
