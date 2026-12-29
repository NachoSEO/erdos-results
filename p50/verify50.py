#!/usr/bin/env python3
"""Independent checker for the phi(n)/n census (Erdos #50).  Standard library only.

  python3 -I verify50.py              check the shipped data (about a minute)
  python3 -I verify50.py --windows    also run bin/census50a and bin/census50b on windows near 10^11
                                      and compare them with this file's own exact sieve
  python3 -I verify50.py --self-test  negative controls: tampered data must be rejected

What is checked without running any C code:
  1. format: every interval (a, b] has a histogram summing to b - a, the intervals tile (0, 10^11];
  2. the A files and the B files (two separately written programs) agree on every interval, bucket by bucket;
  3. this file's own exact sieve (integer phi, integer comparisons) gives the same histograms on every
     interval up to SMALL = 2*10^6;
  4. the sums of phi(n) in the B files equal OEIS A064018 at 10^1, ..., 10^11 (an external check of the
     phi values themselves);
  5. the counts at 10^6, 10^7, 10^8, 10^9 equal the table of the earlier submission nzz3e8
     (davidbp87-droid/erdos-50-census-1e9, commit 8be9f42), all 21 thresholds at 10^9;
  6. the headline table in data/table.tsv and data/fine_1e11.tsv is what the interval data give.
"""
import glob
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NB = 1001
TOP = 10 ** 11
SMALL = 2 * 10 ** 6

# OEIS A064018: sum_{k <= 10^m} phi(k)
A064018 = {1: 32, 2: 3044, 3: 304192, 4: 30397486, 5: 3039650754, 6: 303963552392, 7: 30396356427242,
           8: 3039635516365908, 9: 303963551173008414, 10: 30396355092886216366,
           11: 3039635509283386211140}

# nzz3e8 (David Balsa), README table: #{n <= 10^9 : phi(n)/n < c}
PRIOR_1E9 = {(1, 20): 0, (2, 20): 0, (3, 20): 0, (4, 20): 152024, (5, 20): 11232610, (6, 20): 59889002,
             (7, 20): 178118060, (8, 20): 241211156, (9, 20): 288275068, (10, 20): 511224374,
             (11, 20): 539677858, (12, 20): 559901692, (13, 20): 597838279, (14, 20): 678113317,
             (15, 20): 689086328, (16, 20): 741059691, (17, 20): 755642291, (18, 20): 785958184,
             (19, 20): 833603257, (1, 3): 170385481, (2, 3): 670388181}
# its checkpoints: N -> (c=1/4, 1/2, 1/3, 2/3, 3/4)
PRIOR_CHK = {10 ** 6: (11242, 511057, 170408, 670495, 688994),
             10 ** 7: (111488, 5111904, 1703897, 6703214, 6891233),
             10 ** 8: (1121247, 51124065, 17034344, 67037734, 68913817),
             10 ** 9: (11232610, 511224374, 170385481, 670388181, 689086328)}


class Fail(Exception):
    pass


def check(cond, msg):
    if not cond:
        raise Fail(msg)


def parse(path):
    rows = {}
    for line in open(path):
        t = line.split()
        if not t or t[0] != 'I':
            continue
        a, b = int(t[1]), int(t[2])
        if len(t) == 6 + NB:
            r = dict(kind='A', c13=int(t[4]), c23=int(t[5]), h=list(map(int, t[6:])))
        elif len(t) == 7 + NB:
            r = dict(kind='B', S=(int(t[3]) << 64) + int(t[4]), c13=int(t[5]), c23=int(t[6]), h=list(map(int, t[7:])))
        else:
            raise Fail(f'{os.path.basename(path)}: line with {len(t)} fields')
        check(sum(r['h']) == b - a, f'{os.path.basename(path)}: ({a},{b}] histogram sums to {sum(r["h"])}')
        check(0 <= r['c13'] <= r['c23'] <= b - a, f'({a},{b}]: bad 1/3, 2/3 counts')
        check((a, b) not in rows, f'duplicate interval ({a},{b}]')
        rows[(a, b)] = r
    return rows


def load(kind, datadir):
    rows = {}
    for f in sorted(glob.glob(os.path.join(datadir, f'{kind}_*.txt'))):
        for k, v in parse(f).items():
            check(k not in rows, f'interval {k} in two {kind} files')
            check(v['kind'] == kind, f'{f}: wrong line format for {kind}')
            rows[k] = v
    keys = sorted(rows)
    check(keys and keys[0][0] == 0 and keys[-1][1] == TOP, f'{kind}: intervals do not cover (0, 10^11]')
    for (a1, b1), (a2, b2) in zip(keys, keys[1:]):
        check(b1 == a2, f'{kind}: gap/overlap at {b1}, {a2}')
    return rows, keys


def phi_sieve(n):
    ph = list(range(n + 1))
    for p in range(2, n + 1):
        if ph[p] == p:
            for m in range(p, n + 1, p):
                ph[m] -= ph[m] // p
    return ph


def bucket(ph, n):
    return (1000 * ph) // n + 1          # J(n), phi < (j/1000) n  <=>  J <= j


def hist_from_phi(pairs):
    h = [0] * NB
    c13 = c23 = 0
    for n, f in pairs:
        h[bucket(f, n) - 1] += 1
        c13 += 3 * f < n
        c23 += 3 * f < 2 * n
    return h, c13, c23


def window_phi(lo, hi):
    """exact phi(n) for n in (lo, hi] by a segmented sieve written for this checker"""
    r = int(hi ** 0.5) + 2
    while r * r > hi:
        r -= 1
    isp = bytearray([1]) * (r + 1)
    isp[0:2] = b'\x00\x00'
    for i in range(2, int(r ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = bytearray(len(isp[i * i::i]))
    ns = list(range(lo + 1, hi + 1))
    rem = ns[:]
    ph = [1] * len(ns)
    for p in range(2, r + 1):
        if not isp[p]:
            continue
        start = (lo + 1 + p - 1) // p * p
        for m in range(start, hi + 1, p):
            k = m - lo - 1
            x = rem[k] // p
            f = p - 1
            while x % p == 0:
                x //= p
                f *= p
            rem[k] = x
            ph[k] *= f
    return [(n, ph[k] * (rem[k] - 1) if rem[k] > 1 else ph[k]) for k, n in enumerate(ns)]


def cumulative(rows, keys):
    H = [0] * NB
    c13 = c23 = S = 0
    out = {}
    for k in keys:
        r = rows[k]
        H = [x + y for x, y in zip(H, r['h'])]
        c13 += r['c13']; c23 += r['c23']; S += r.get('S', 0)
        lt = [0] * (NB)
        acc = 0
        for j in range(1, NB):
            acc += H[j - 1]
            lt[j] = acc
        out[k[1]] = dict(lt=lt, c13=c13, c23=c23, S=S)
    return out


def count_at(cum, N, a, b):
    """#{n <= N : phi(n) < (a/b) n} from the cumulative table"""
    d = cum[N]
    if (a, b) == (1, 3):
        return d['c13']
    if (a, b) == (2, 3):
        return d['c23']
    check(1000 % b == 0, 'threshold not on the grid')
    return d['lt'][a * (1000 // b)]


def check_tables(cum, datadir):
    tab = os.path.join(datadir, 'table.tsv')
    lines = [l.rstrip('\n').split('\t') for l in open(tab) if not l.startswith('#')]
    head, body = lines[0], lines[1:]
    cs = []
    for c in head[1:]:
        a, b = c.split('/')
        cs.append((int(a), int(b)))
    for row in body:
        N = int(row[0])
        for (a, b), v in zip(cs, row[1:]):
            check(int(v) == count_at(cum, N, a, b), f'table.tsv: N={N}, c={a}/{b}: {v} != {count_at(cum, N, a, b)}')
    fine = [l.split() for l in open(os.path.join(datadir, 'fine_1e11.tsv')) if not l.startswith('#')]
    check(len(fine) == 1000, 'fine_1e11.tsv must have 1000 rows')
    for j, row in enumerate(fine, 1):
        check(int(row[0]) == j and int(row[1]) == cum[TOP]['lt'][j], f'fine_1e11.tsv row {j}')
    return len(body), len(cs)


def run_checks(datadir, quiet=False):
    say = (lambda *a: None) if quiet else print
    A, ka = load('A', datadir)
    B, kb = load('B', datadir)
    check(ka == kb, 'A and B use different intervals')
    for k in ka:
        check(A[k]['h'] == B[k]['h'] and A[k]['c13'] == B[k]['c13'] and A[k]['c23'] == B[k]['c23'],
              f'A != B on interval {k}')
    say(f'[1,2] {len(ka)} intervals tile (0, 10^11]; A and B agree on all of them (1001 buckets + 1/3, 2/3)')

    ph = phi_sieve(SMALL)
    nsmall = 0
    for (a, b) in ka:
        if b > SMALL:
            break
        h, c13, c23 = hist_from_phi((n, ph[n]) for n in range(a + 1, b + 1))
        check((h, c13, c23) == (B[(a, b)]['h'], B[(a, b)]['c13'], B[(a, b)]['c23']), f'own sieve != data on ({a},{b}]')
        check(sum(ph[a + 1:b + 1]) == B[(a, b)]['S'], f'own phi sum != data on ({a},{b}]')
        nsmall += 1
    check(nsmall >= 15, 'too few small intervals checked')
    say(f'[3] own exact sieve reproduces all {nsmall} intervals up to {SMALL} (histograms, 1/3, 2/3, sum of phi)')

    cum = cumulative(B, kb)
    for m, v in A064018.items():
        check(cum[10 ** m]['S'] == v, f'sum phi up to 10^{m} != A064018')
    say('[4] sum of phi(n) up to 10^1 .. 10^11 equals OEIS A064018 at every power of ten')

    for (a, b), v in PRIOR_1E9.items():
        check(count_at(cum, 10 ** 9, a, b) == v, f'prior table at 10^9, c={a}/{b}')
    for N, vals in PRIOR_CHK.items():
        got = tuple(count_at(cum, N, a, b) for a, b in [(1, 4), (1, 2), (1, 3), (2, 3), (3, 4)])
        check(got == vals, f'prior checkpoints at {N}')
    say('[5] all 21 counts at 10^9 and the checkpoints at 10^6..10^9 of nzz3e8 are reproduced')

    nr, nc = check_tables(cum, datadir)
    say(f'[6] data/table.tsv ({nr} rows x {nc} thresholds) and data/fine_1e11.tsv (1000 rows) match the interval data')
    return cum


def run_windows():
    rnd = random.Random(50)
    wins = [(TOP - 200000, TOP), (5 * 10 ** 10 - 100000, 5 * 10 ** 10 + 100000)]
    x = rnd.randrange(9 * 10 ** 10, TOP - 10 ** 6)
    wins.append((x, x + 200000))
    for lo, hi in wins:
        mine = hist_from_phi(window_phi(lo, hi))
        for prog in ('census50a', 'census50b'):
            out = subprocess.run([os.path.join(HERE, 'bin', prog), str(lo), str(hi)], capture_output=True, text=True,
                                 check=True).stdout
            h = [0] * NB
            c13 = c23 = 0
            for line in out.split('\n'):
                t = line.split()
                if not t:
                    continue
                off = 6 if prog == 'census50a' else 7
                hh = list(map(int, t[off:]))
                h = [u + v for u, v in zip(h, hh)]
                c13 += int(t[off - 2]); c23 += int(t[off - 1])
            check((h, c13, c23) == mine, f'{prog} differs from own sieve on window ({lo},{hi}]')
        print(f'[w] window ({lo},{hi}]: census50a, census50b and own exact sieve agree')


def self_test():
    import shutil
    import tempfile
    src = os.path.join(HERE, 'data')
    tests = 0

    def tampered(edit):
        d = tempfile.mkdtemp()
        for f in glob.glob(os.path.join(src, '*')):
            shutil.copy(f, d)
        edit(d)
        try:
            run_checks(d, quiet=True)
            msg = None
        except Fail as e:
            msg = str(e)
        shutil.rmtree(d)
        return msg

    def edit_line(fname, lineno, field, delta):
        def e(d):
            p = os.path.join(d, fname)
            L = open(p).read().split('\n')
            t = L[lineno].split()
            t[field] = str(int(t[field]) + delta)
            L[lineno] = ' '.join(t)
            open(p, 'w').write('\n'.join(L))
        return e

    def move_one(fname, lineno, off):   # keep the interval sum, move one n to the next bucket
        def e(d):
            p = os.path.join(d, fname)
            L = open(p).read().split('\n')
            t = L[lineno].split()
            j = max(range(off, len(t)), key=lambda i: int(t[i]))
            t[j] = str(int(t[j]) - 1); t[j + 1] = str(int(t[j + 1]) + 1)
            L[lineno] = ' '.join(t)
            open(p, 'w').write('\n'.join(L))
        return e

    def drop_file(pattern):
        def e(d):
            os.remove(sorted(glob.glob(os.path.join(d, pattern)))[0])
        return e

    def edit_table(d):
        p = os.path.join(d, 'table.tsv')
        L = open(p).read().split('\n')
        i = next(i for i, l in enumerate(L) if l and not l.startswith('#') and l.split('\t')[0].isdigit())
        t = L[i].split('\t'); t[5] = str(int(t[5]) + 1); L[i] = '\t'.join(t)
        open(p, 'w').write('\n'.join(L))

    afile = os.path.basename(sorted(glob.glob(os.path.join(src, 'A_*.txt')))[-1])
    bfile = os.path.basename(sorted(glob.glob(os.path.join(src, 'B_*.txt')))[0])
    a0 = os.path.basename(sorted(glob.glob(os.path.join(src, 'A_*.txt')))[0])
    controls = [   # (name, tampering, text the failure message must contain)
        ('bucket count +1 in an A file', edit_line(afile, 3, 400, 1), 'histogram sums to'),
        ('one n moved to the next bucket in an A file near 10^11', move_one(afile, -2, 6), 'A != B'),
        ('one n moved to the next bucket in both A and B below 2e6',
         lambda d: (move_one(bfile, 10, 7)(d), move_one(a0, 10, 6)(d)), 'own sieve'),
        ('1/3 count +1 in both A and B on (5e8, 1e9]',
         lambda d: (edit_line(bfile, 24, 5, 1)(d), edit_line(a0, 24, 4, 1)(d)), 'prior table'),
        ('sum of phi +1 in a B file on (5e9, 6e9]', edit_line(bfile, 30, 4, 1), 'A064018'),
        ('a B data file removed', drop_file('B_*.txt'), 'cover'),
        ('one cell of table.tsv changed', edit_table, 'table.tsv'),
    ]
    for name, ed, want in controls:
        msg = tampered(ed)
        check(msg is not None and want in msg, f'self-test: {name}: expected failure "{want}", got {msg!r}')
        print(f'[control] rejected: {name}  ->  {msg}')
        tests += 1
    # the checker's own sieve must notice a wrong phi value
    ph = phi_sieve(1000)
    good = hist_from_phi((n, ph[n]) for n in range(1, 1001))
    ph[997] -= 1
    check(hist_from_phi((n, ph[n]) for n in range(1, 1001)) != good, 'self-test: wrong phi(997) not seen')
    w = window_phi(10 ** 6, 10 ** 6 + 2000)
    check(all(f == ph2 for (n, f), ph2 in zip(w, phi_sieve(10 ** 6 + 2000)[10 ** 6 + 1:])), 'window sieve wrong')
    print('[control] own sieve: wrong phi(997) changes the histogram; window sieve = full sieve on (10^6, 10^6+2000]')
    run_checks(src, quiet=True)
    print(f'SELF-TEST OK ({tests + 1} controls; untampered data still pass)')


if __name__ == '__main__':
    try:
        if '--self-test' in sys.argv:
            self_test()
        else:
            run_checks(os.path.join(HERE, 'data'))
            if '--windows' in sys.argv:
                run_windows()
            print('ALL CHECKS PASSED')
    except Fail as e:
        print('FAIL:', e)
        sys.exit(1)
