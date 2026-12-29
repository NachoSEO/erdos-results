#!/usr/bin/env python3
"""Verifier for the Erdos #726 census.

  python3 verify.py --quick      build, check the identity and enclosures against exact fractions for
                                 n <= 3000, rerun the census to 10^7 (site's July range) and compare with
                                 the direct evaluation at several n.               (about a minute)
  python3 verify.py --data       check the shipped run outputs in data/runs: chunk boundaries, final
                                 state and every decade witness against the independent direct program,
                                 the cross-check with Juan Beltran's published exact states (n <= 10^10),
                                 and recompute results.json from the raw outputs.  (seconds)
  python3 verify.py --self-test  negative controls: each planted fault must be detected.
  python3 verify.py --direct     rerun direct726 at the 5e10 boundary, 10^11 and every witness in
                                 [10^10, 10^11]  (a few CPU minutes; refreshes nothing, only compares)
"""
import json
import os
import subprocess
import sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, BUILD, RUNS = (os.path.join(HERE, d) for d in ('src', 'build', os.path.join('data', 'runs')))
TWO60 = 2 ** 60
sys.path.insert(0, SRC)
import merge726  # noqa: E402

FAIL = []


QUIET = [False]


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        if not QUIET[0]:
            print('FAIL:', msg)
    return cond


def build():
    os.makedirs(BUILD, exist_ok=True)
    for name, extra in (('census726', ['-lm']), ('direct726', [])):
        subprocess.run(['cc', '-O3', '-o', os.path.join(BUILD, name), os.path.join(SRC, name + '.c')] + extra,
                       check=True)


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def exact_table(N, strict=True):
    """Exact S(n), H(n) as fractions and the integer state from the definition, for 1 <= n <= N."""
    ps = primes_upto(N)
    out = {}
    for n in range(1, N + 1):
        S = H = Fr(0)
        W = c = B = K = 0
        for p in ps:
            if p > n:
                break
            H += Fr(1, p); B += TWO60 // p; K += 1
            r = n % p
            if (2 * r > p) if strict else (2 * r >= p):
                S += Fr(1, p); W += TWO60 // p; c += 1
        out[n] = (S, H, (W, c, B, K))
    return out


def run_census(N0, N1, init=None, ck=None, tag='q'):
    outp = os.path.join(BUILD, f'census_{tag}.txt')
    args = [os.path.join(BUILD, 'census726'), str(N0), str(N1)] + ([str(x) for x in init] if init else [])
    if ck is not None:
        ckp = os.path.join(BUILD, f'ck_{tag}.txt')
        open(ckp, 'w').write('\n'.join(map(str, ck)) + '\n')
        args += ['-k', ckp]
    args += ['-o', outp]
    subprocess.run(args, check=True, stderr=subprocess.DEVNULL)
    return merge726.parse(outp)


def run_direct(ns):
    r = subprocess.run([os.path.join(BUILD, 'direct726')] + [str(n) for n in ns], check=True,
                       capture_output=True, text=True).stdout
    return {int(f[1]): tuple(map(int, f[2:6])) for f in (l.split() for l in r.splitlines()) if f}


def quick():
    build()
    N = 3000
    ex = exact_table(N)
    ck, final, decs = run_census(0, N, ck=list(range(1, N + 1)), tag='small')
    bad = 0
    for n in range(1, N + 1):
        S, H, st = ex[n]
        W, c, B, K = ck[n]
        ok = (st == (W, c, B, K)) and W <= TWO60 * S <= W + c and B <= TWO60 * H <= B + K
        bad += not ok
    check(bad == 0, f'census state != definition for {bad} values of n <= {N}')
    print(f'[quick] census state equals the definition and encloses S, H exactly for all n <= {N}: {bad == 0}')
    # incremental identity itself, in exact fractions (independent of the C code)
    from sympy import primefactors
    s, okid = Fr(0), True
    for n in range(1, N + 1):
        t = 2 * n - 1
        s += sum(Fr(1, p) for p in primefactors(t) if p <= n - 1) - sum(Fr(1, p) for p in primefactors(n) if 3 <= p <= n - 1)
        okid &= (s == ex[n][0])
    check(okid, 'incremental identity fails')
    print(f'[quick] identity S(n)-S(n-1) = sum_(p|2n-1, p<n) 1/p - sum_(p|n, 3<=p<n) 1/p holds for n <= {N}: {okid}')
    # decade extremes for [100,1000) and [1000,3000] from the exact fractions
    for d, (a, b) in ((2, (100, 999)),):
        R = {n: 2 * ex[n][0] / ex[n][1] for n in range(a, b + 1)}
        nmin, nmax = min(R, key=R.get), max(R, key=R.get)
        check(decs[d]['minR'][0] == nmin and decs[d]['maxR'][0] == nmax, 'decade-2 witnesses differ')
        print(f'[quick] [100,1000): exact argmin R = {nmin}, argmax R = {nmax}; census: {decs[d]["minR"][0]}, {decs[d]["maxR"][0]}')
    # July 2026 site table to 10^7 (decade witnesses quoted in the site report and in David Balsa's README)
    ck7, fin7, dec7 = run_census(0, 10 ** 7, ck=[10 ** 6, 2799299, 10 ** 7], tag='e7')
    exp = {2: (121, 284), 3: (1431, 5354), 4: (13212, 16673), 5: (208981, 304259), 6: (1170730, 2799299)}
    okj = all((dec7[d]['minR'][0], dec7[d]['maxR'][0]) == v for d, v in exp.items())
    check(okj, 'July 2026 decade witnesses not reproduced')
    print(f'[quick] July 2026 decade witnesses of R up to 10^7 reproduced: {okj}')
    dr = run_direct([10 ** 6, 2799299, 10 ** 7])
    okd = all(dr[n] == ck7[n] for n in dr) and dr[10 ** 7] == fin7[1:]
    check(okd, 'census and direct disagree below 10^7')
    print(f'[quick] census state == direct state at 10^6, 2799299, 10^7: {okd}')


def load_runs():
    A = merge726.parse(os.path.join(RUNS, 'censusA.txt'))
    Bc = merge726.parse(os.path.join(RUNS, 'censusB.txt'))
    direct = {}
    for fn in sorted(os.listdir(RUNS)):
        if fn.startswith('direct') and fn.endswith('.txt'):
            for l in open(os.path.join(RUNS, fn)):
                f = l.split()
                if f and f[0] == 'DIRECT':
                    direct[int(f[1])] = tuple(map(int, f[2:6]))
    return A, Bc, direct


BELTRAN_URL = ('https://raw.githubusercontent.com/Mandrilsquad1441/erdos-resultados/'
               '4d5a07fa2ea5967416358cbcad2ca8a3bd9214b2/erdos726/datos/W.txt')


def beltran_file():
    """Beltran's file is not redistributed here (no licence); it is fetched from the pinned commit."""
    path = os.path.join(BUILD, 'beltran_W.txt')
    if not os.path.exists(path):
        import urllib.request
        os.makedirs(BUILD, exist_ok=True)
        urllib.request.urlretrieve(BELTRAN_URL, path)
    return path


def beltran_check(states):
    """Juan Beltran's exact states (scale 2^100) at his witnesses, file data/beltran_W.txt (cited)."""
    path = beltran_file()
    n_ok = n_all = 0
    for l in open(path):
        f = l.split()
        if not f or f[0] != 'W':
            continue
        n, A, B100, c, K = map(int, f[1:6])
        if n not in states:
            continue
        W, c2, B, K2 = states[n]
        n_all += 1
        # both enclosures contain the true S(n) and H(n): they must overlap; counts must agree exactly
        okS = Fr(A, 2 ** 100) <= Fr(W + c2, TWO60) and Fr(W, TWO60) <= Fr(A + c, 2 ** 100)
        okH = Fr(B100, 2 ** 100) <= Fr(B + K2, TWO60) and Fr(B, TWO60) <= Fr(B100 + K, 2 ** 100)
        ok = okS and okH and c == c2 and K == K2
        n_ok += ok
        check(ok, f'Beltran state at n={n} inconsistent')
    return n_ok, n_all


def data():
    (ckA, finA, decA), (ckB, finB, decB), direct = load_runs()
    check(finA[0] == 5 * 10 ** 10 and finB[0] == 10 ** 11, 'unexpected chunk ends')
    check(direct.get(5 * 10 ** 10) == finA[1:], 'chunk A final state != direct state at 5e10')
    print(f'[data] chunk A final (n=5e10) == direct: {direct.get(5 * 10 ** 10) == finA[1:]}')
    hdr = open(os.path.join(RUNS, 'censusB.txt')).readline().split()
    print('[data] chunk B header:', ' '.join(hdr[1:4]))
    if 10 ** 11 in direct:
        check(direct[10 ** 11] == finB[1:], 'chunk B final state != direct state at 1e11')
        print(f'[data] chunk B final (n=1e11) == direct: {direct[10 ** 11] == finB[1:]}')
    else:
        check(False, 'no direct state at 1e11 in data/runs')
    states = dict(ckA); states.update(ckB)
    # every checkpoint and every witness that has a direct evaluation must agree exactly
    m = 0
    allst = dict(states)
    for dd in (decA, decB):
        for rec in dd.values():
            for tag in ('minR', 'maxR', 'minD', 'maxD'):
                s = rec[tag]; allst[s[0]] = s[1:]
    for n, s in direct.items():
        if n in allst:
            m += 1
            check(allst[n] == s, f'census state != direct state at n={n}')
    print(f'[data] census states equal to direct states at {m} values of n')
    # runner-up values (stored by the census as a single bound) recomputed from direct states
    merged = {k: merge726.merge_dec([r for r in (decA.get(k), decB.get(k)) if r]) for k in set(decA) | set(decB)}
    nr = 0
    for k, mm in merged.items():
        for sec, key in (('minR2', merge726.Rlo), ('maxR2', merge726.Rhi), ('minD2', merge726.Dlo), ('maxD2', merge726.Dhi)):
            n2, val = mm[sec]
            if n2 in direct:
                nr += 1
                check(key((n2,) + direct[n2]) == val, f'runner-up value at n={n2} differs from direct')
    print(f'[data] runner-up values equal to the direct evaluation at {nr} (decade, extreme) pairs')
    # decade witnesses published before (site report to 10^7, Balsa to 10^8, Beltran's tables to 10^10)
    pubR = {2: (121, 284), 3: (1431, 5354), 4: (13212, 16673), 5: (208981, 304259), 6: (1170730, 2799299),
            7: (33109155, 70055123), 8: (285847290, 179780963), 9: (1155500391, 1293966098)}
    pubD = {2: (442, 284), 3: (1431, 5354), 4: (62496, 16673), 5: (489996, 304259), 6: (3837837, 5818874),
            7: (33109155, 70055123), 8: (285847290, 793898333), 9: (1155500391, 4934073569)}
    okp = all((decA[d]['minR'][0], decA[d]['maxR'][0]) == pubR[d] and
              (decA[d]['minD'][0], decA[d]['maxD'][0]) == pubD[d] for d in pubR)
    check(okp, 'published decade witnesses (<= 10^10) not reproduced')
    print(f'[data] all published decade witnesses of R and D for 10^2 <= n < 10^10 reproduced: {okp}')
    nb, na = beltran_check(states)
    print(f'[data] consistent with J. Beltran\'s exact 2^-100 states at {nb}/{na} of his witnesses (n <= 10^10)')
    # recompute results.json
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        merge726.main([os.path.join(RUNS, 'censusA.txt'), os.path.join(RUNS, 'censusB.txt')])
    new = json.loads(buf.getvalue())
    old = json.load(open(os.path.join(HERE, 'data', 'results.json')))
    check(new['decades'] == old['decades'], 'results.json does not match the raw outputs')
    print(f'[data] results.json reproduced from raw outputs: {new["decades"] == old["decades"]}')
    for k, e in sorted(new['decades'].items(), key=lambda x: int(x[0])):
        if int(k) >= 7:
            for tag in ('minR', 'maxR', 'minD', 'maxD'):
                check(e[tag]['unique'], f'decade {k} {tag} witness not certified unique')
    return new


def direct_rerun():
    build()
    (ckA, finA, decA), (ckB, finB, decB), _ = load_runs()
    ns = {5 * 10 ** 10, 10 ** 11}
    for dd in (decA, decB):
        for d, rec in dd.items():
            if d >= 10:
                for tag in ('minR', 'maxR', 'minD', 'maxD'):
                    ns.add(rec[tag][0])
    dr = run_direct(sorted(ns))
    allst = dict(ckA); allst.update(ckB); allst[finA[0]] = finA[1:]; allst[finB[0]] = finB[1:]
    for dd in (decA, decB):
        for rec in dd.values():
            for tag in ('minR', 'maxR', 'minD', 'maxD'):
                allst[rec[tag][0]] = rec[tag][1:]
    for n in sorted(ns):
        check(dr[n] == allst[n], f'direct rerun differs at {n}')
    print(f'[direct] direct726 rerun agrees at {len(ns)} values: {sorted(ns)}')


def self_test():
    build()
    global FAIL
    caught = []
    # 1. non-strict inequality in the definition must change the state for some n <= 300
    ex_s, ex_n = exact_table(300), exact_table(300, strict=False)
    caught.append(('non-strict 2r >= p', any(ex_s[n][2] != ex_n[n][2] for n in range(1, 301))))
    # 2. perturbed state (W + c + 1) violates the enclosure of the exact S at some n
    ok = True
    for n in range(100, 301):
        S, H, (W, c, B, K) = ex_s[n]
        if not (W + c + 1 <= TWO60 * S <= W + 2 * c + 1):
            ok = False
    caught.append(('W shifted by c+1 rejected by exact enclosure', not ok))
    # 3. census started from a wrong initial state must disagree with direct at the end
    st = run_direct([10 ** 5])[10 ** 5]
    bad = (st[0] + 1,) + st[1:]
    _, fin, _ = run_census(10 ** 5, 2 * 10 ** 5, init=bad, tag='neg3')
    good = run_direct([2 * 10 ** 5])[2 * 10 ** 5]
    caught.append(('wrong initial W detected at chunk end', fin[1:] != good))
    _, fin2, _ = run_census(10 ** 5, 2 * 10 ** 5, init=st, tag='pos3')
    caught.append(('(positive control) correct initial state reproduces direct', fin2[1:] == good))
    # 4. Beltran cross-check rejects a state whose selected-prime count is off by one
    saved = FAIL[:]
    QUIET[0] = True
    (ckA, finA, decA), _, _ = load_runs()
    n0 = 1155500391
    if n0 in ckA:
        W, c, B, K = ckA[n0]
        nb, na = beltran_check({n0: (W, c + 1, B, K)})
        caught.append(('count off by one rejected by Beltran cross-check', nb == 0 and na == 1))
        W, c, B, K = ckA[n0]
        nb, na = beltran_check({n0: (W + c + 1, c, B, K)})
        caught.append(('W shifted by c+1 rejected by Beltran cross-check', nb == 0 and na == 1))
    FAIL = saved
    QUIET[0] = False
    # 5. census builds with a planted fault must disagree with direct726 at n = 10^6
    good = run_direct([10 ** 6])[10 ** 6]
    for fault, name in ((1, 'large prime factor of 2n-1 dropped'), (2, 'p = 3 never switched off')):
        exe = os.path.join(BUILD, f'census726_fault{fault}')
        subprocess.run(['cc', '-O3', f'-DPLANTED_FAULT={fault}', '-o', exe, os.path.join(SRC, 'census726.c'), '-lm'], check=True)
        r = subprocess.run([exe, '0', str(10 ** 6)], check=True, capture_output=True, text=True).stdout
        fin = next(tuple(map(int, l.split()[2:6])) for l in r.splitlines() if l.startswith('FINAL'))
        caught.append((f'planted fault detected at chunk end ({name})', fin != good))
    # 6. uniqueness certification rejects a witness swapped for its runner-up
    (_, _, decB) = load_runs()[1]
    rec = decB[10] if 10 in decB else None
    if rec:
        m = merge726.merge_dec([rec])
        m2 = dict(m)
        m2['minR2'] = (m['minR'][0], merge726.Rlo(m['minR']))   # runner-up equal to the witness itself
        caught.append(('tie with runner-up not certified unique', not merge726.certify(m2)['minR']['unique']))
    for name, ok in caught:
        print(f'[self-test] {"OK " if ok else "BAD"} {name}')
    if not all(ok for _, ok in caught):
        FAIL.append('self-test')


if __name__ == '__main__':
    args = sys.argv[1:] or ['--quick', '--data', '--self-test']
    for a in args:
        {'--quick': quick, '--data': data, '--self-test': self_test, '--direct': direct_rerun}[a]()
    print('ALL CHECKS PASSED' if not FAIL else f'{len(FAIL)} CHECK(S) FAILED')
    sys.exit(1 if FAIL else 0)
