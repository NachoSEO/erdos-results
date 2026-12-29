#!/usr/bin/env python3
"""Combine interval files of census50a / census50b into cumulative tables, and compare A with B.

usage:
  python3 -I combine.py compare A_files... -- B_files...   # A and B must agree on every interval
  python3 -I combine.py table FILES...                     # cumulative counts at every cut point (JSON on stdout)

Interval line formats (see the C sources):
  A: I a b rechecks c13 c23 h1..h1001
  B: I a b S_hi S_lo c13 c23 h1..h1001
h[J] = #{n in (a,b] : floor(1000 phi(n)/n) + 1 = J}.  #{n <= x : phi(n) < (j/1000) n} = sum_{J<=j} h[J].
"""
import json
import sys

NB = 1001


def read(files):
    rows = {}
    for f in files:
        for line in open(f):
            t = line.split()
            if not t or t[0] != 'I':
                continue
            a, b = int(t[1]), int(t[2])
            if len(t) == 6 + NB:          # A
                kind, extra, c13, c23, h = 'A', {'rechecks': int(t[3])}, int(t[4]), int(t[5]), list(map(int, t[6:]))
            elif len(t) == 7 + NB:        # B
                kind, extra, c13, c23, h = 'B', {'S': (int(t[3]) << 64) + int(t[4])}, int(t[5]), int(t[6]), list(map(int, t[7:]))
            else:
                raise SystemExit(f'bad line in {f}: {len(t)} fields')
            if sum(h) != b - a:
                raise SystemExit(f'{f}: interval ({a},{b}] histogram sums to {sum(h)}, not {b - a}')
            if (a, b) in rows:
                raise SystemExit(f'duplicate interval ({a},{b}]')
            rows[(a, b)] = dict(kind=kind, c13=c13, c23=c23, h=h, **extra)
    keys = sorted(rows)
    if not keys or keys[0][0] != 0:
        raise SystemExit('intervals must start at 0')
    for (a1, b1), (a2, b2) in zip(keys, keys[1:]):
        if b1 != a2:
            raise SystemExit(f'gap or overlap between ({a1},{b1}] and ({a2},{b2}]')
    return rows, keys


def cumulative(rows, keys):
    """cut point x -> dict(N=x, lt=[count phi<j/1000 n, j=0..1000], c13, c23, S if B)"""
    out = []
    H = [0] * (NB + 1)
    c13 = c23 = 0
    S = 0
    hasS = all('S' in rows[k] for k in keys)
    for k in keys:
        r = rows[k]
        for i, v in enumerate(r['h']):
            H[i + 1] += v
        c13 += r['c13']; c23 += r['c23']
        if hasS:
            S += r['S']
        lt = [0] * (NB)
        acc = 0
        for j in range(1, NB):     # j = 1..1000
            acc += H[j]
            lt[j] = acc
        d = dict(N=k[1], lt=lt, c13=c13, c23=c23)
        if hasS:
            d['S'] = S
        out.append(d)
    return out


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    if sys.argv[1] == 'compare':
        i = sys.argv.index('--')
        ra, ka = read(sys.argv[2:i])
        rb, kb = read(sys.argv[i + 1:])
        top = min(ka[-1][1], kb[-1][1])
        ka = [k for k in ka if k[1] <= top]; kb = [k for k in kb if k[1] <= top]
        if ka != kb:
            raise SystemExit('A and B have different interval lists')
        bad = [k for k in ka if (ra[k]['h'], ra[k]['c13'], ra[k]['c23']) != (rb[k]['h'], rb[k]['c13'], rb[k]['c23'])]
        if bad:
            raise SystemExit(f'MISMATCH on {len(bad)} intervals, first {bad[0]}')
        print(f'A == B on all {len(ka)} intervals up to {top}: identical histograms (1001 buckets) and 1/3, 2/3 counts')
        print(f'A exact rechecks (near a boundary): {sum(ra[k]["rechecks"] for k in ka)}')
    elif sys.argv[1] == 'table':
        rows, keys = read(sys.argv[2:])
        cum = cumulative(rows, keys)
        for d in cum:
            if 'S' in d:
                d['S'] = str(d['S'])
        json.dump(cum, sys.stdout)
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
