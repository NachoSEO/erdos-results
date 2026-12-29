#!/usr/bin/env python3
"""Merge census726 chunk outputs into per-decade results with exact rational enclosures.

Usage: merge726.py censusA.txt [censusB.txt ...] > results.json

State at n: integers (W, c, B, K) with  W <= 2^60 S(n) <= W + c  and  B <= 2^60 H(n) <= B + K.
  R = 2S/H  in  [2W/(B+K), 2(W+c)/B];   D = S - H/2  in  [(2W-B-K)/2^61, (2W+2c-B)/2^61].
All comparisons below use Python integers / Fractions (exact).
"""
import json
import sys
from fractions import Fraction as Fr

TWO60 = 2 ** 60


def parse(path):
    ck, final, decs = {}, None, {}
    for line in open(path):
        f = line.split()
        if not f or f[0].startswith('#'):
            continue
        if f[0] == 'CK':
            ck[int(f[1])] = tuple(map(int, f[2:6]))
        elif f[0] == 'FINAL':
            final = (int(f[1]),) + tuple(map(int, f[2:6]))
        elif f[0] == 'DEC':
            d = int(f[1])
            rec = {'count': int(f[3])}
            i = 4
            for tag in ('minR', 'maxR', 'minD', 'maxD'):
                assert f[i] == tag, (path, line)
                rec[tag] = tuple(map(int, f[i + 1:i + 6]))
                i += 6
            # second best over the other n of the decade (n = 0: the decade has a single n)
            assert f[i] == 'minR2'; n2 = int(f[i + 1]); rec['minR2'] = (n2, Fr(int(f[i + 2]), int(f[i + 3])) if n2 else None); i += 4
            assert f[i] == 'maxR2'; n2 = int(f[i + 1]); rec['maxR2'] = (n2, Fr(int(f[i + 2]), int(f[i + 3])) if n2 else None); i += 4
            assert f[i] == 'minD2'; n2 = int(f[i + 1]); rec['minD2'] = (n2, Fr(int(f[i + 2]), 2 ** 61) if n2 else None); i += 3
            assert f[i] == 'maxD2'; n2 = int(f[i + 1]); rec['maxD2'] = (n2, Fr(int(f[i + 2]), 2 ** 61) if n2 else None); i += 3
            assert f[i] == 'half'; rec['half'] = tuple(map(int, f[i + 1:i + 4])); i += 4
            assert f[i] == 'one'; rec['one'] = tuple(map(int, f[i + 1:i + 4])); i += 4
            assert f[i] == 'sumD2'; rec['sumD2'] = float(f[i + 1])
            decs[d] = rec
    return ck, final, decs


def Rlo(s):
    n, W, c, B, K = s
    return Fr(2 * W, B + K)


def Rhi(s):
    n, W, c, B, K = s
    return Fr(2 * (W + c), B)


def Dlo(s):
    n, W, c, B, K = s
    return Fr(2 * W - B - K, 2 ** 61)


def Dhi(s):
    n, W, c, B, K = s
    return Fr(2 * W + 2 * c - B, 2 ** 61)


def merge_dec(recs):
    """Combine the per-chunk records of one decade (top-2 logic, exact)."""
    out = {'count': sum(r['count'] for r in recs)}
    # min R: key = Rlo (minimise); candidates = best witnesses and second-best values of all chunks
    for tag, key, sec, better in (('minR', Rlo, 'minR2', lambda a, b: a < b),
                                  ('maxR', Rhi, 'maxR2', lambda a, b: a > b),
                                  ('minD', Dlo, 'minD2', lambda a, b: a < b),
                                  ('maxD', Dhi, 'maxD2', lambda a, b: a > b)):
        cands = []   # (value, n, state or None)
        for r in recs:
            cands.append((key(r[tag]), r[tag][0], r[tag]))
            if r[sec][0]:
                cands.append((r[sec][1], r[sec][0], None))
        best = cands[0]
        for x in cands[1:]:
            if better(x[0], best[0]):
                best = x
        assert best[2] is not None   # a chunk's best always beats that chunk's second
        others = [x for x in cands if x[1] != best[1]]
        second = None
        for x in others:
            if second is None or better(x[0], second[0]):
                second = x
        out[tag] = best[2]
        out[sec] = (second[1], second[0]) if second else (0, None)
    for k in ('half', 'one'):
        out[k] = tuple(sum(r[k][i] for r in recs) for i in range(3))
    out['sumD2'] = sum(r['sumD2'] for r in recs)
    return out


def certify(m):
    """Return the enclosures of the decade extremes and whether each witness is the unique extremiser."""
    res = {}
    s = m['minR']; lo, hi = Rlo(s), Rhi(s)
    res['minR'] = dict(n=s[0], lower=Rlo(s), witness_upper=hi,
                       unique=(m['minR2'][1] is None or hi < m['minR2'][1]),
                       runner_up_n=m['minR2'][0], runner_up_lower=m['minR2'][1])
    s = m['maxR']
    res['maxR'] = dict(n=s[0], upper=Rhi(s), witness_lower=Rlo(s),
                       unique=(m['maxR2'][1] is None or Rlo(s) > m['maxR2'][1]),
                       runner_up_n=m['maxR2'][0], runner_up_upper=m['maxR2'][1])
    s = m['minD']
    res['minD'] = dict(n=s[0], lower=Dlo(s), witness_upper=Dhi(s),
                       unique=(m['minD2'][1] is None or Dhi(s) < m['minD2'][1]),
                       runner_up_n=m['minD2'][0], runner_up_lower=m['minD2'][1])
    s = m['maxD']
    res['maxD'] = dict(n=s[0], upper=Dhi(s), witness_lower=Dlo(s),
                       unique=(m['maxD2'][1] is None or Dlo(s) > m['maxD2'][1]),
                       runner_up_n=m['maxD2'][0], runner_up_upper=m['maxD2'][1])
    return res


def fmt(x, digits=15, up=False):
    """Decimal string of the fraction x with `digits` decimals, rounded down (or up if up=True)."""
    if x is None:
        return None
    scaled = x * 10 ** digits
    q = scaled.numerator // scaled.denominator          # floor
    if up and q * scaled.denominator != scaled.numerator:
        q += 1
    sign = '-' if q < 0 else ''
    q = abs(q)
    return f"{sign}{q // 10 ** digits}.{q % 10 ** digits:0{digits}d}"


def main(paths):
    chunks = [parse(p) for p in paths]
    decs = {}
    for ck, final, d in chunks:
        for k, v in d.items():
            decs.setdefault(k, []).append(v)
    out = {'decades': {}, 'checkpoints': {}, 'finals': []}
    for k in sorted(decs):
        m = merge_dec(decs[k])
        c = certify(m)
        e = {'range': f"[10^{k},10^{k+1})" if k < 11 else "{10^11}", 'count': m['count'],
             'R_lt_half_certified': m['half'][0], 'R_gt_half_certified': m['half'][1], 'R_half_undecided': m['half'][2],
             'R_lt_one_certified': m['one'][0], 'R_gt_one_certified': m['one'][1], 'R_one_undecided': m['one'][2],
             'mean_D2_approx': m['sumD2'] / m['count']}
        for tag in ('minR', 'maxR', 'minD', 'maxD'):
            r = c[tag]
            # lower ends rounded down, upper ends rounded up (outward)
            e[tag] = {kk: (fmt(vv, up=kk in ('upper', 'witness_upper', 'runner_up_upper')) if isinstance(vv, Fr) else vv)
                      for kk, vv in r.items()}
            e[tag]['state'] = list(m[tag])
        out['decades'][k] = e
    for ck, final, d in chunks:
        out['finals'].append(list(final))
        for n, s in ck.items():
            out['checkpoints'][n] = list(s)
    json.dump(out, sys.stdout, indent=1, sort_keys=True)
    print()


if __name__ == '__main__':
    main(sys.argv[1:])
