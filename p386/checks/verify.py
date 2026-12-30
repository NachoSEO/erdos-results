#!/usr/bin/env python3
"""Independent verifier for the Erdos #386 block search (written separately from src/).

It recomputes, with different code and a different method:
  1. the per-k constants L_k, g_k, Lambda_k, R_k, n1, Pthr (exact integers / fractions);
  2. the thin-block test and the bound A(k) on the least block prime (pure-Python sieve);
  3. the tail condition from Schoenfeld (1976) at its own T0;
  4. the whole block search, vectorised with numpy: block residues via prefix products and
     modular inverses (not incremental products), with a different set of 40 filter primes;
     the number of enumerated blocks must equal the count reported by src/blocks.c;
  5. an exact big-integer check (math.comb) of every block that passes the filters.
It then asserts that the exact solutions are exactly the nine known pairs (restricted to the k range)
and that its A(k) equals the one in data/thin_D<D>.json.

usage:  python3 checks/verify.py [--kmin 2] [--kmax 18] [--D 200]
        python3 checks/verify.py --self-test       (negative controls; must print SELF-TEST PASS)
"""
import argparse, json, math, os, sys
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
KNOWN = {(4, 2), (6, 2), (15, 2), (21, 2), (715, 2), (7, 3), (10, 4), (14, 4), (15, 6)}

# ---------------------------------------------------------------- 1. constants
def small_primes(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for p in range(2, math.isqrt(n) + 1):
        if s[p]:
            s[p * p::p] = bytes(len(range(p * p, n + 1, p)))
    return [i for i in range(2, n + 1) if s[i]]

def constants(k):
    ps = small_primes(max(k, 2))
    L = 1
    lam = 1
    for p in ps:
        pe = p
        while pe * p <= k:
            pe *= p
        L *= pe                      # lcm(1..k) = prod of maximal prime powers <= k
        lam = max(lam, pe)
    f = math.factorial(k)
    g = 1
    while (g + 1) ** k <= f:         # g = floor(f^(1/k))
        g += 1
    R = Fraction(max(lam, g + 1), g)
    n1 = max(L + k, 100 * k)
    Rt = R * (1 - Fraction(k, n1))
    Pthr = max(Fraction(k + 1), L * R)
    return dict(L=L, g=g, lam=lam, R=R, n1=n1, Rt=Rt, Pthr=math.ceil(Pthr))

# ---------------------------------------------------------------- 2./3. thin test + tail
def thin_A(k, D, plist, theta_prefix, c, rt_scale=1.0):
    lnN = D * math.log(10)
    need = k * lnN
    lnRt = math.log(float(c['Rt']) * rt_scale) * (1 - 1e-12)
    Pthr = c['Pthr']
    # tail: Schoenfeld (1976), eps = 1/16597 for x >= 2010760 (the only external theorem used)
    def steps(P, eps):
        return math.floor(lnRt * math.log(P) / lnN / math.log1p(eps) * (1 - 1e-12))
    cands = []
    for X, epsf in ((2010760, lambda P: 1 / 16597),):
        P = max(X, Pthr)
        # walk up geometrically then refine (independent of src/thin.py's bisection)
        if steps(P, epsf(P)) * math.log(P) < need * (1 + 1e-9):
            step = P
            while steps(P + step, epsf(P + step)) * math.log(P + step) < need * (1 + 1e-9):
                P += step; step *= 2
                if P > 10 ** 12:
                    P = None; break
            if P is None:
                continue
            while step > 1:
                step //= 2
                if steps(P + step, epsf(P + step)) * math.log(P + step) < need * (1 + 1e-9):
                    P += step
            P += 1
        cands.append(P)
    T0 = min(cands)
    import bisect
    lo = bisect.bisect_left(plist, Pthr); hi = bisect.bisect_left(plist, T0)
    surv = []
    for i in range(lo, hi):
        P = plist[i]
        Z = P * math.exp(lnRt * math.log(P) / lnN) * (1 - 1e-12)
        j = bisect.bisect_right(plist, Z) - 1
        assert j < len(plist) - 1, 'sieve too small'
        th = theta_prefix[j + 1] - theta_prefix[i]
        if th < need + 0.01:              # margin > worst-case float error of the prefix sums
            surv.append(P)
    P_top = max([Pthr - 1] + surv)
    return max(c['n1'], P_top), T0, len(surv)

# ---------------------------------------------------------------- 4. vectorised block search
def falling_image(q, k):
    x = np.arange(q, dtype=np.int64)
    f = np.ones(q, dtype=np.int64)
    for i in range(k):
        f = f * ((x - i) % q) % q
    img = np.zeros(q, dtype=bool); img[f] = True
    return img

def scan_prod_mod(v, q):
    """inclusive prefix products of v modulo q (Hillis-Steele doubling scan)."""
    x = v.copy(); s = 1
    while s < len(x):
        y = x.copy(); y[s:] = (x[s:] * x[:-s]) % q; x = y; s *= 2
    return x

def block_search(k, D, A, filt_start=50021, NQ=40, kf_shift=0, chunk=4000):
    lim = k * D * math.log(10) + 1e-6
    PMAX = A + int(3 * lim) + 100000
    s = np.ones(PMAX + 1, dtype=bool); s[:2] = False
    for p in range(2, math.isqrt(PMAX) + 1):
        if s[p]:
            s[p * p::p] = False
    P = np.nonzero(s)[0].astype(np.int64)
    TH = np.concatenate([[0.0], np.cumsum(np.log(P.astype(np.float64)))])
    starts = np.arange(np.searchsorted(P, A, side='right'))
    bmax = np.searchsorted(TH, TH[starts] + lim, side='right') - 2      # last b with TH[b+1]-TH[a] <= lim
    assert bmax.max() < len(P) - 1, 'PMAX too small'
    # filter primes q: every 3001st integer from filt_start, next prime
    qs = []
    c = filt_start
    while len(qs) < NQ:
        while not all(c % d for d in range(2, math.isqrt(c) + 1)):
            c += 1
        if c > k:
            qs.append(c)
        c += 3001
    tabs = []
    for q in qs:
        v = P % q
        qi = np.nonzero(v == 0)[0]                 # q itself, if q is in the prime list
        v[qi] = 1
        pre = np.concatenate([[1], scan_prod_mod(v, q)])            # pre[i] = prod_{j<i} p_j mod q
            # modular inverses of pre[] via Fermat, vectorised square-and-multiply
        base = pre.copy(); e = q - 2; invp = np.ones_like(pre)
        while e:
            if e & 1:
                invp = (invp * base) % q
            base = (base * base) % q; e >>= 1
        kf = (math.factorial(k) + kf_shift) % q
        tabs.append((q, pre, invp, falling_image(q, k), kf, int(qi[0]) if len(qi) else -1))
    nblocks = int((bmax - starts + 1).sum())
    survivors = []
    for c0 in range(0, len(starts), chunk):
        st = starts[c0:c0 + chunk]; bm = bmax[c0:c0 + chunk]
        cnt = bm - st + 1
        a_idx = np.repeat(st, cnt)
        b_idx = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt) + a_idx
        keep = np.ones(len(a_idx), dtype=bool)
        for (q, pre, invp, img, kf, qpos) in tabs:
            ii = np.nonzero(keep)[0]
            if len(ii) == 0:
                break
            t = (pre[b_idx[ii] + 1] * invp[a_idx[ii]]) % q
            t = (t * kf) % q
            ok = img[t]
            if qpos >= 0:                      # block contains q: T = 0 mod q, test passes (0 in image)
                ok |= (a_idx[ii] <= qpos) & (b_idx[ii] >= qpos)
            keep[ii[~ok]] = False
        for i in np.nonzero(keep)[0]:
            survivors.append((int(P[a_idx[i]]), int(P[b_idx[i]])))
    return nblocks, survivors, P

# ---------------------------------------------------------------- 5. exact check
def kth_root_floor(x, k):
    """floor(x^(1/k)): integer Newton iteration started above the root (decreases monotonically)."""
    if x < 2:
        return x
    r = 1 << (x.bit_length() // k + 1)          # r^k >= 2^(bitlen) > x
    while True:
        nr = ((k - 1) * r + x // r ** (k - 1)) // k
        if nr >= r:
            break
        r = nr
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r

def exact_solutions(k, survivors, P):
    pos = {int(p): i for i, p in enumerate(P)}
    plist = [int(p) for p in P]
    sols = set()
    for pa, pb in survivors:
        T = math.prod(plist[pos[pa]:pos[pb] + 1])
        r = kth_root_floor(math.factorial(k) * T, k)
        for n in range(max(r, k), r + k):
            if math.comb(n, k) == T:
                sols.add((n, k))
    return sols

# ---------------------------------------------------------------- driver
def run(kmin, kmax, D, compare=True, verbose=True):
    thin = {r['k']: r for r in json.load(open(os.path.join(DATA, f'thin_D{D}.json')))} if compare else {}
    SIEVE = 7_600_000
    plist = small_primes(SIEVE)
    th = [0.0]
    for p in plist:
        th.append(th[-1] + math.log(p))
    allsols = set(); report = []
    for k in range(kmin, kmax + 1):
        c = constants(k)
        A, T0, ns = thin_A(k, D, plist, th, c)
        if compare:
            assert A == thin[k]['A'], f'k={k}: verifier A={A} != data A={thin[k]["A"]}'
        nb, surv, P = block_search(k, D, A)
        fn = os.path.join(DATA, f'surv_k{k}_D{D}.txt')
        if compare and os.path.exists(fn):
            foot = [l for l in open(fn) if l.startswith('# done')][0]
            nb_c = int(foot.split('blocks=')[1].split()[0])
            assert nb == nb_c, f'k={k}: verifier enumerated {nb} blocks, src/blocks.c reported {nb_c}'
        sols = exact_solutions(k, surv, P)
        inrange = {(n, kk) for (n, kk) in sols if n >= 2 * kk}
        allsols |= inrange
        row = dict(k=k, L=c['L'], R=str(c['R']), n1=c['n1'], Pthr=c['Pthr'], T0=T0, thin_survivors=ns,
                   A=A, blocks=nb, filter_survivors=len(surv), solutions=sorted(inrange))
        report.append(row)
        if verbose:
            print(json.dumps(row), flush=True)
    expected = {s for s in KNOWN if kmin <= s[1] <= kmax}
    assert allsols == expected, f'solutions {sorted(allsols)} != known {sorted(expected)}'
    return report

def self_test():
    print('negative controls:', flush=True)
    # (a) wrong k! residue in the filter: the known k=4 solutions must disappear -> detected
    nb, surv, P = block_search(4, 20, 2000, kf_shift=1)
    s = exact_solutions(4, surv, P)
    assert (10, 4) not in s and (14, 4) not in s, 'control (a) did not bite'
    print('  (a) corrupted k! residue: known k=4 solutions lost (as expected)')
    # (b) start bound A too small (A = 6): block 7..13 = C(14,4) not enumerated -> detected
    nb, surv, P = block_search(4, 20, 6)
    s = exact_solutions(4, surv, P)
    assert (14, 4) not in s and (10, 4) in s, 'control (b) did not bite'
    print('  (b) A(4) truncated to 6: (14,4) missing (as expected)')
    # (c) a fake survivor is rejected by the exact check
    P = np.array(small_primes(100))
    assert exact_solutions(3, [(5, 11)], P) == set() and exact_solutions(3, [(5, 7)], P) == {(7, 3)}
    print('  (c) exact check rejects fake block 5..11 for k=3 and accepts 5..7 = C(7,3)')
    # (d) an over-optimistic lemma constant (R_k * 1.5) changes A for k=3 -> comparison with data fails
    plist = small_primes(2_600_000); th = [0.0]
    for p in plist:
        th.append(th[-1] + math.log(p))
    c = constants(3)
    A_ok = thin_A(3, 100, plist, th, c)[0]
    A_bad = thin_A(3, 100, plist, th, c, rt_scale=1.5)[0]
    assert A_bad != A_ok
    print(f'  (d) R_3 inflated by 3/2: A(3) {A_ok} -> {A_bad} (would fail the data comparison)')
    # (e) the full driver must raise when the expected list contains an extra pair
    global KNOWN
    saved = KNOWN; KNOWN = KNOWN | {(16, 3)}
    try:
        run(3, 3, 100, compare=False, verbose=False)
        raise SystemExit('control (e) did not bite')
    except AssertionError:
        print('  (e) planted extra expected solution (16,3): driver fails (as expected)')
    finally:
        KNOWN = saved
    # positive control: small run reproduces the known list for 2 <= k <= 6
    run(2, 6, 20, compare=False, verbose=False)
    print('  positive control: k=2..6, N=10^20 gives exactly the known pairs')
    print('SELF-TEST PASS')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--kmin', type=int, default=2); ap.add_argument('--kmax', type=int, default=18)
    ap.add_argument('--D', type=int, default=200); ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        self_test()
    else:
        rep = run(a.kmin, a.kmax, a.D)
        print(f'VERIFIED: for {a.kmin} <= k <= {a.kmax} and 2k <= n <= 10^{a.D}, the only n with C(n,k) a product '
              f'of consecutive primes are {sorted({s for s in KNOWN if a.kmin <= s[1] <= a.kmax})}')
