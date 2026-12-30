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
    # the thin region [Pthr, T0) must lie inside the sieve (for k >= 19, T0 = Pthr and it is empty)
    assert T0 <= Pthr or T0 < plist[-1], 'sieve too small for the thin region'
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

FIX = 32                                   # log-sums in fixed point: units of 2^-32

def block_search(k, D, A, filt_start=50021, NQ=40, kf_shift=0, chunk=4000, window=1 << 20):
    """Windowed version (follow-up p386c, written for k >= 19, where A(k) is about 5e8):
    - log-sums are exact integer prefix sums of round(ln p * 2^32), so the block bound is decided with
      integer comparisons (per-term error <= 0.5 unit + float error, i.e. < 1.2e-10; a block has
      < 1000 terms, so the total error is < 1.2e-7, below the 1e-6 margin of lim);
    - the prefix products mod q and their Fermat inverses are built per window of `window` block
      starts (plus the primes those blocks reach), not for the whole prime list, so memory stays
      at about 1 GB for k = 19..22 instead of 40 full-length tables."""
    lim = k * D * math.log(10) + 1e-6
    LIM = int(math.floor(lim * 2.0 ** FIX))
    PMAX = A + int(3 * lim) + 100000
    s = np.ones(PMAX + 1, dtype=bool); s[:2] = False
    for p in range(2, math.isqrt(PMAX) + 1):
        if s[p]:
            s[p * p::p] = False
    P = np.nonzero(s)[0].astype(np.int64)
    del s
    Lf = np.rint(np.log(P.astype(np.float64)) * 2.0 ** FIX).astype(np.int64)
    TH = np.zeros(len(P) + 1, dtype=np.int64); np.cumsum(Lf, out=TH[1:])
    assert TH[-1] < 2 ** 62, 'fixed-point overflow'
    del Lf
    nstart = int(np.searchsorted(P, A, side='right'))
    starts = np.arange(nstart, dtype=np.int64)
    bmax = np.searchsorted(TH, TH[starts] + LIM, side='right') - 2   # last b with TH[b+1]-TH[a] <= LIM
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
    imgs = {q: falling_image(q, k) for q in qs}
    kfs = {q: (math.factorial(k) + kf_shift) % q for q in qs}
    nblocks = int((bmax - starts + 1).sum())
    survivors = []
    nenum = 0                                     # blocks actually tested, summed over windows/chunks
    for w0 in range(0, nstart, window):
        w1 = min(nstart, w0 + window)
        lo = w0; hi = int(bmax[w1 - 1]) + 1           # primes P[lo:hi] are the ones these blocks use
        tabs = []
        for q in qs:
            v = P[lo:hi] % q
            qi = np.nonzero(v == 0)[0]                 # q itself, if q is in this window
            v[qi] = 1
            pre = np.concatenate([[1], scan_prod_mod(v, q)])        # pre[i] = prod_{lo<=j<lo+i} p_j mod q
            base = pre.copy(); e = q - 2; invp = np.ones_like(pre)  # Fermat inverses, square-and-multiply
            while e:
                if e & 1:
                    invp = (invp * base) % q
                base = (base * base) % q; e >>= 1
            tabs.append((q, pre, invp, imgs[q], kfs[q], int(qi[0]) if len(qi) else -1))
        for c0 in range(w0, w1, chunk):
            c1 = min(w1, c0 + chunk)
            st = starts[c0:c1] - lo; bm = bmax[c0:c1] - lo               # window-relative indices
            cnt = bm - st + 1
            a_idx = np.repeat(st, cnt)
            b_idx = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt) + a_idx
            assert b_idx.max() < hi - lo, 'block runs past its window'
            nenum += len(a_idx)
            keep = np.ones(len(a_idx), dtype=bool)
            for (q, pre, invp, img, kf, qpos) in tabs:
                ii = np.nonzero(keep)[0]
                if len(ii) == 0:
                    break
                t = (pre[b_idx[ii] + 1] * invp[a_idx[ii]]) % q
                t = (t * kf) % q
                ok = img[t]
                if qpos >= 0:                  # block contains q: T = 0 mod q, test passes (0 in image)
                    ok |= (a_idx[ii] <= qpos) & (b_idx[ii] >= qpos)
                keep[ii[~ok]] = False
            for i in np.nonzero(keep)[0]:
                survivors.append((int(P[lo + a_idx[i]]), int(P[lo + b_idx[i]])))
    assert nenum == nblocks, f'windows tested {nenum} blocks, expected {nblocks}'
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
    sols = set()
    for pa, pb in survivors:
        ia = int(np.searchsorted(P, pa)); ib = int(np.searchsorted(P, pb))   # P is sorted
        assert P[ia] == pa and P[ib] == pb
        T = math.prod(int(x) for x in P[ia:ib + 1])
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
    # (f) windowing (p386c): many small windows must give exactly what one big window gives
    nb1, s1, _ = block_search(4, 30, 20000)
    nb2, s2, _ = block_search(4, 30, 20000, window=777, chunk=100)
    assert nb1 == nb2 and sorted(s1) == sorted(s2) and len(s1) > 0, 'control (f) failed'
    print(f'  (f) windows of 777 starts = one window: {nb1} blocks, {len(s1)} survivors')
    # positive control: small run reproduces the known list for 2 <= k <= 6
    run(2, 6, 20, compare=False, verbose=False)
    print('  positive control: k=2..6, N=10^20 gives exactly the known pairs')
    print('SELF-TEST PASS')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--kmin', type=int, default=2); ap.add_argument('--kmax', type=int, default=22)
    ap.add_argument('--D', type=int, default=200); ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        self_test()
    else:
        rep = run(a.kmin, a.kmax, a.D)
        print(f'VERIFIED: for {a.kmin} <= k <= {a.kmax} and 2k <= n <= 10^{a.D}, the only n with C(n,k) a product '
              f'of consecutive primes are {sorted({s for s in KNOWN if a.kmin <= s[1] <= a.kmax})}')
