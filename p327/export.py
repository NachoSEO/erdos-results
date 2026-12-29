#!/usr/bin/env python3
"""Collect results/seq_n*.json into data/values.tsv, data/witnesses.txt and data/runs.tsv."""
import json, glob, os, sys
N2 = int(sys.argv[1]) if len(sys.argv) > 1 else 10**9
rs = sorted((json.load(open(f)) for f in glob.glob('results/seq_n*.json')), key=lambda r: r['n'])
rs = [r for r in rs if r['n'] <= N2]
os.makedirs('data', exist_ok=True)
prev = 862
with open('data/values.tsv', 'w') as fv, open('data/witnesses.txt', 'w') as fw, open('data/runs.tsv', 'w') as fr:
    fv.write('# n\ta(n)\tkind (rise: a(n)=a(n-1)+1, upper bound free; solver: a(n)=a(n-1), upper bound from exact solve)\n')
    fr.write('# n\ta(n)\tkernel_vertices\tkernel_edges\treductions\tcomponents\tgiant_component_status\tseconds\n')
    for r in rs:
        assert r['exact'] and r['a'] == len(r['witness'])
        kind = 'rise' if r['a'] == prev + 1 else 'solver'
        assert r['a'] in (prev, prev + 1)
        fv.write(f"{r['n']}\t{r['a']}\t{kind}\n")
        fw.write(f"{r['n']}: " + ' '.join(map(str, r['witness'])) + '\n')
        fr.write(f"{r['n']}\t{r['a']}\t{r['kernel_vertices']}\t{r['kernel_edges']}\t{r['reductions']}\t{r['components']}\t{r['giant_status']}\t{r['seconds']}\n")
        prev = r['a']
print(len(rs), 'terms exported, last', rs[-1]['n'], rs[-1]['a'])
