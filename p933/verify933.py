#!/usr/bin/env python3
"""verify933.py -- standard-library verifier for the Erdos #933 record census to 10^2,000,000.

f(n) = 2^k 3^l / (n ln n), where n(n+1) = 2^k 3^l m, gcd(m, 6) = 1.

    python3 -I verify933.py              # default checks (a few minutes)
    python3 -I verify933.py --full       # also re-derive every census row exactly in pure Python
    python3 -I verify933.py --self-test  # negative controls: planted faults must be rejected

Exit code 0 when everything passes. No third-party modules.
"""
import math
import os
import random
import re
import sys
from decimal import Decimal, getcontext

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
D_MAIN = 2_000_000          # X = 10^D_MAIN
D_PRIOR = 300_000           # verified frontier of submission 8dbgnn
CENSUS_FMIN = 20_000        # census threshold for n > 10^D_PRIOR
LN2 = math.log(2.0)
LN10 = math.log(10.0)

getcontext().prec = 70
DLN2 = Decimal(2).ln()
DLN3 = Decimal(3).ln()


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


# ---------------------------------------------------------------- exact arithmetic helpers

def v2(x):
    return (x & -x).bit_length() - 1


def v3_small(x):
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def ln_big(n):
    """ln n to ~60 digits from the top 230 bits (n >= 1)."""
    b = n.bit_length()
    if b <= 230:
        return Decimal(n).ln()
    top = n >> (b - 230)
    return Decimal(top).ln() + (b - 230) * DLN2


def f_decimal(n, k, l):
    """f(n) as a Decimal, given the exact valuations k, l of n(n+1)."""
    lnn = ln_big(n)
    return (k * DLN2 + l * DLN3 - lnn - lnn.ln()).exp()


def inv_mod_2k(a, k):
    """a^(-1) mod 2^k for odd a, by Newton (Hensel) lifting."""
    if k == 0:
        return 0
    x, bits = 1, 1
    while bits < k:
        bits = min(2 * bits, k)
        m = (1 << bits) - 1
        x = (x * (2 - ((a & m) * x))) & m
    return x


def build_n(l, k, case):
    """Least element of the split class: case A 2^k | n, 3^l | n+1; case B 3^l | n, 2^k | n+1."""
    p3 = pow(3, l)
    r = inv_mod_2k(p3, k)            # 3^(-l) mod 2^k, in [0, 2^k)
    if case == "A":
        return r * p3 - 1
    return ((1 << k) - r) * p3


def exact_row(l, k, case, D):
    """Rebuild n from (l, k, case), check the exact valuations, return (log10 n, f)."""
    n = build_n(l, k, case)
    need(n >= 2, f"row {l} {k} {case}: n < 2")
    if n.bit_length() >= int(D * math.log2(10)) - 2:
        need(n <= 10 ** D, f"row {l} {k} {case}: n > 10^{D}")
    even = n if case == "A" else n + 1          # the factor carrying 2^k
    need(v2(even) == k, f"row {l} {k} {case}: v2 is not exactly k")
    # the 3-side equals s * 3^l by construction; l is exact iff 3 does not divide s
    s = (n + 1) if case == "A" else n
    p3 = pow(3, l)
    q, rem = divmod(s, p3) if s.bit_length() < 4096 else (None, None)
    if q is None:   # large: use the construction, s = r*3^l (A) or (2^k - r)*3^l (B)
        r = inv_mod_2k(p3, k)
        q = r if case == "A" else (1 << k) - r
        need(q * p3 == s, f"row {l} {k} {case}: 3-side mismatch")
    else:
        need(rem == 0, f"row {l} {k} {case}: 3^l does not divide")
    need(q % 3 != 0, f"row {l} {k} {case}: v3 exceeds l")
    need(even % 3 != 0, f"row {l} {k} {case}: 3 divides the factor carrying 2^k")
    lg = float(ln_big(n) / Decimal(10).ln())
    return lg, f_decimal(n, k, l)


# ---------------------------------------------------------------- data loading

ROW = re.compile(r"^(\d+) (\d+) ([AB]) (\d+) (\d+) (-?[\d.]+) (-?[\d.]+)( EDGE)?$")


def load_scan(paths):
    """Parse scanA/scanB outputs; return (header dicts, rows dict keyed by (l,k,case,a,len))."""
    heads, rows = [], {}
    for p in paths:
        with open(p) as fh:
            lines = fh.read().splitlines()
        need(lines and lines[0].startswith("# scan"), f"{p}: missing header")
        need(lines[-1].startswith("# done"), f"{p}: run did not finish")
        h = dict(kv.split("=", 1) for kv in lines[0].split()[2:] if "=" in kv)
        heads.append(h)
        for ln in lines[1:-1]:
            m = ROW.match(ln)
            need(m is not None, f"{p}: bad line {ln!r}")
            key = (int(m[1]), int(m[2]), m[3], int(m[4]), int(m[5]))
            need(key not in rows, f"{p}: duplicate row {key}")
            rows[key] = (float(m[6]), float(m[7]), bool(m[8]))
    return heads, rows


def coverage(heads, D, t0, fmin):
    """The l-ranges of the parts must tile [0, L] exactly, with the same D, K, L, t0, fmin."""
    X1 = 10 ** D + 1
    K = X1.bit_length() - 1
    L = int(D * math.log(10) / math.log(3)) - 2
    p = pow(3, L)
    while p * 3 <= X1:
        p *= 3
        L += 1
    while p > X1:
        p //= 3
        L -= 1
    spans = []
    for h in heads:
        need(int(h["D"]) == D and int(h["K"]) == K and int(h["L"]) == L,
             f"header D/K/L mismatch {h} (expected D={D} K={K} L={L})")
        need(int(h["t0"]) == t0, f"header t0 {h['t0']} != {t0}")
        need(abs(float(h["fmin"]) - fmin) < 1e-9 * fmin, f"header fmin {h['fmin']} != {fmin}")
        lo, hi = h["l"].strip("[]").split(",")
        spans.append((int(lo), int(hi)))
    spans.sort()
    need(spans[0][0] == 0 and spans[-1][1] == L, f"l-ranges {spans} do not cover [0,{L}]")
    for (a, b), (c, d) in zip(spans, spans[1:]):
        need(c == b + 1, f"l-ranges {spans} leave a gap or overlap")
    return K, L


def same_rows(ra, rb, label):
    need(set(ra) == set(rb), f"{label}: A and B list different runs "
         f"({len(set(ra) - set(rb))} only in A, {len(set(rb) - set(ra))} only in B)")
    for key in ra:
        need(abs(ra[key][0] - rb[key][0]) < 1e-8 and abs(ra[key][1] - rb[key][1]) < 1e-8,
             f"{label}: values differ at {key}")


# ---------------------------------------------------------------- independent searches

def brute_records(N, sqrt_den=False):
    """Strict records of f over 2 <= n <= N by direct valuation.

    With sqrt_den the denominator n ln n is replaced by sqrt(n) (a control with many records;
    the least-element argument only needs an increasing denominator)."""
    best, recs = -1.0, []
    for n in range(2, N + 1):
        m = n * (n + 1)
        k = v2(m)
        l = v3_small(m >> k)
        fv = (2 ** k) * (3 ** l) / (math.sqrt(n) if sqrt_den else n * math.log(n))
        if fv > best * (1 + 1e-12):
            best = fv
            recs.append(n)
    return recs


def class_records(X, cases=("A", "B", "S0", "S1"), fkeep=4.0, sqrt_den=False, kmax=None,
                  skip_least=False):
    """Records of f over 2 <= n <= X from the least elements of all CRT classes.

    A class is (k, l, side): case A 2^k | n, 3^l | n+1; case B 3^l | n, 2^k | n+1;
    S0 2^k 3^l | n; S1 2^k 3^l | n+1. Take n with exact valuations (k, l) and its sides; the
    least element n0 >= 2 of that class has n0 <= n, valuations >= (k, l), and n0 ln n0 <=
    n ln n, so f(n0) >= f(n). Hence a strict record is the least element of its own exact
    class, and the list below contains every record. Only least elements with f > fkeep are kept
    (f(2) = 3/ln 2 > 4.3 is the first record, so later records exceed it).
    """
    keep = {}
    X1 = X + 1
    lkeep = math.log(fkeep)
    k = 0
    while (1 << k) <= X1 and (kmax is None or k <= kmax):
        P2 = 1 << k
        l, P3 = 0, 1
        while P3 <= X1:
            mod = P2 * P3
            for c in cases:
                if c == "A":
                    t = pow(P3, -1, P2) if P2 > 1 else 1
                    n0 = P3 * t - 1
                elif c == "B":
                    t = (-pow(P3, -1, P2)) % P2 if P2 > 1 else 0
                    n0 = P3 * t
                elif c == "S0":
                    n0 = mod
                else:
                    n0 = mod - 1
                while n0 < 2:
                    n0 += mod
                if skip_least:          # planted fault for the self-test
                    n0 += mod
                if n0 > X:
                    continue
                mm = n0 * (n0 + 1)
                kk = v2(mm)
                ll = v3_small(mm >> kk)
                den = 0.5 * math.log(n0) if sqrt_den else math.log(n0) + math.log(math.log(n0))
                lf = kk * LN2 + ll * math.log(3) - den
                if lf > lkeep:
                    keep[n0] = (kk, ll, lf)
            l += 1
            P3 *= 3
        k += 1
    best, recs = -1e300, []
    for n0 in sorted(keep):
        kk, ll, lf = keep[n0]
        if lf > best + 1e-12:
            best = lf
            recs.append((n0, kk, ll))
    return recs


def ref_scan(D, t0, fmin):
    """Pure-Python version of the run scan, for a small D: returns rows like scanA/scanB."""
    X = 10 ** D
    X1 = X + 1
    K = X1.bit_length() - 1
    NB = K + 1
    L = 0
    p = 1
    while p * 3 <= X1:
        p *= 3
        L += 1
    inv3 = pow(3, -1, 1 << NB)
    pat = re.compile("0{%d,}|1{%d,}" % (t0, t0))
    rows = {}
    W = 1
    lthr = math.log10(fmin) - 0.02
    for l in range(L + 1):
        bits = format(W, "0%db" % NB)[::-1]          # bits[i] = bit i of W
        for m in pat.finditer(bits):
            a, b = m.start(), m.end() - 1
            if b >= K:
                continue
            k = b + 1
            low = W & ((1 << a) - 1)
            if bits[a] == "0":
                case, s = "A", low
                n = s * 3 ** l - 1
            else:
                case, s = "B", (1 << a) - low
                n = s * 3 ** l
            if n < 2 or n > X or s % 3 == 0:
                continue
            lf = (k * LN2 + l * math.log(3) - math.log(n) - math.log(math.log(n))) / LN10
            if lf < lthr:
                continue
            rows[(l, k, case, a, b - a + 1)] = (math.log10(n), lf, False)
        W = (W * inv3) & ((1 << NB) - 1)
    return rows


# ---------------------------------------------------------------- record chain

def read_records():
    recs = []
    with open(os.path.join(DATA, "records.tsv")) as fh:
        for ln in fh:
            if ln.startswith("#") or not ln.strip():
                continue
            p = ln.split("\t")
            recs.append((int(p[0]), int(p[1]), int(p[2]), p[3], float(p[4]), Decimal(p[5])))
    return recs   # rank, k, l, case, log10n, f


def chain(rows_sorted, start_best):
    """Strict records among rows (log10n, f, key) sorted by n, above start_best."""
    best, out = start_best, []
    for lg, fv, key in rows_sorted:
        if fv > best:
            best = fv
            out.append((lg, fv, key))
    return out


# ---------------------------------------------------------------- main checks

def check_all(full=False, quiet=False):
    say = (lambda *a: None) if quiet else (lambda *a: print(*a, flush=True))

    # 1. brute force vs least-class enumeration to 10^6
    N = 10 ** 6
    br = brute_records(N)
    cl = [n for n, _, _ in class_records(N)]
    need(br == cl, f"brute force and least-class records differ to {N}: {br} vs {cl}")
    brs = brute_records(N, sqrt_den=True)
    cls = [n for n, _, _ in class_records(N, fkeep=1.0, sqrt_den=True)]
    need(brs == cls, "control with sqrt(n): brute force and least-class records differ")
    say(f"[1] records to 10^6 by brute force = least-class records: {br}; "
        f"control 2^k 3^l/sqrt(n): {len(brs)} records, identical")

    # 2. exhaustive least-class sweep to 10^300 (no run filter)
    recs = read_records()
    c300 = class_records(10 ** 300, cases=("A", "B"))
    c300 = [r for r in c300 if r[0] > 2]
    first8 = recs[:8]
    need(len(c300) + 1 == 8, f"expected 7 split records above n=2 to 10^300, got {len(c300)}")
    for (n0, kk, ll), rr in zip(c300, first8[1:]):
        need((kk, ll) == (rr[1], rr[2]), f"record mismatch to 10^300: {(kk, ll)} vs {rr[1:3]}")
    need((first8[0][1], first8[0][2]) == (1, 1), "record 1 should be n = 2 (k = l = 1)")
    say("[2] exhaustive sweep to 10^300 (both split classes, every k and l, no run filter) gives records 1-8 of records.tsv")

    # 3. Python reference scan = C scans at D = 3000 (t0 = 16, fmin = 50)
    ref = ref_scan(3000, 16, 50.0)
    for tag in ("A", "B"):
        _, rows = load_scan([os.path.join(DATA, f"ref3000_{tag}.txt")])
        same_rows(ref, rows, f"reference scan vs scan{tag} at D=3000")
    say(f"[3] pure-Python run scan at D=3000 equals scanA and scanB ({len(ref)} rows)")

    # 4. the 10^300000 pass (t0 = 16, fmin = 500): A = B, and records 9-14
    ha, ra = load_scan([os.path.join(DATA, "check300k_A.txt")])
    hb, rb = load_scan([os.path.join(DATA, "check300k_B.txt")])
    coverage(ha, D_PRIOR, 16, 500.0)
    coverage(hb, D_PRIOR, 16, 500.0)
    same_rows(ra, rb, "D=300000 pass")
    # completeness of this pass for n > 10^300: f <= 2^(len+2)/ln n with len <= 15
    need(2 ** 17 / (300 * LN10) < 500 * 10 ** -0.02 * 0.99, "300k pass threshold not complete")
    rows = sorted((v[0], 10 ** v[1], key) for key, v in ra.items() if v[0] > 300)
    f8 = float(recs[7][5])
    got = chain(rows, f8)
    need(len(got) == 6, f"expected 6 records in (10^300, 10^300000], got {len(got)}")
    for (lg, fv, key), rr in zip(got, recs[8:14]):
        need((key[1], key[0], key[2]) == (rr[1], rr[2], rr[3]), f"record mismatch {key} vs {rr}")
    say("[4] D=300000 pass: scanA = scanB; strict records above 10^300 are records 9-14 of records.tsv")

    # 5. the main pass to 10^2,000,000 (t0 = 32, fmin = 10^4)
    pa = [os.path.join(DATA, f) for f in ("main_A_lo.txt", "main_A_hi.txt")]
    pb = [os.path.join(DATA, f) for f in ("main_B_lo.txt", "main_B_hi.txt")]
    ha, ra = load_scan(pa)
    hb, rb = load_scan(pb)
    K, L = coverage(ha, D_MAIN, 32, 1e4)
    coverage(hb, D_MAIN, 32, 1e4)
    same_rows(ra, rb, "main pass")
    say(f"[5] main pass X = 10^{D_MAIN}: K = {K}, L = {L}; l-ranges tile [0, L]; "
        f"scanA = scanB ({len(ra)} rows)")
    # completeness: a split-class n with exact (k, l) has a maximal run of length len
    # directly below bit k, and f(n) <= 2^(len+2)/ln n. Rows were printed for len >= 32
    # and approximate f >= 10^4 (log10 margin 0.02). For n > 10^300000 and len <= 31,
    # f(n) <= 2^33/ln(10^300000) < CENSUS_FMIN, so every n in (10^300000, 10^2000000]
    # with f(n) >= CENSUS_FMIN is a row.
    bound = 2 ** 33 / (D_PRIOR * LN10)
    need(bound < CENSUS_FMIN and CENSUS_FMIN > 1e4, "main pass threshold not complete")
    edges = [k for k, v in ra.items() if v[2]]
    census = sorted((v[0], 10 ** v[1], key) for key, v in ra.items()
                    if v[0] > D_PRIOR and 10 ** v[1] >= CENSUS_FMIN * (1 - 1e-6))
    near = [c for c in census if abs(c[1] / CENSUS_FMIN - 1) < 1e-6]
    need(not near, f"census rows within 1e-6 of the threshold need an exact decision: {near}")
    say(f"    completeness bound 2^33/ln(10^{D_PRIOR}) = {bound:.1f} < {CENSUS_FMIN}; "
        f"census size {len(census)}; EDGE rows {len(edges)}")

    # 6. census file = computed census; exact values from exact933 agree
    cen_file = []
    with open(os.path.join(DATA, "census.tsv")) as fh:
        for ln in fh:
            if ln.startswith("#") or not ln.strip():
                continue
            p = ln.rstrip("\n").split("\t")
            cen_file.append((int(p[0]), int(p[1]), p[2], float(p[3]), Decimal(p[4])))
    need(len(cen_file) == len(census), f"census.tsv has {len(cen_file)} rows, computed {len(census)}")
    for (lg, fv, key), row in zip(census, cen_file):
        need((key[0], key[1], key[2]) == row[:3], f"census row mismatch {key} vs {row}")
        need(abs(float(row[4]) / fv - 1) < 1e-9, f"census f mismatch at {key}")
    say("[6] census.tsv equals the computed census (same rows, same order, f to 1e-9)")

    # 7. new strict records after record 14
    f14 = recs[13][5]
    newrec = chain([(lg, Decimal(repr(fv)), key) for lg, fv, key in census], f14)
    claimed_new = recs[14:]
    need(len(newrec) == len(claimed_new),
         f"records.tsv lists {len(claimed_new)} records after #14, census gives {len(newrec)}")
    for (lg, fv, key), rr in zip(newrec, claimed_new):
        need((key[1], key[0], key[2]) == (rr[1], rr[2], rr[3]), f"new record mismatch {key} vs {rr}")
    say(f"[7] strict records after #14 (f = {float(f14):.6e}): {len(newrec)}, as in records.tsv")
    # the main pass alone also re-finds record 14 as the only record after record 13: for
    # n > n_13 (ln n > 20513) it is complete for f > 2^33/20513 < f(n_13)
    lg13, f13 = recs[12][4], recs[12][5]
    need(2 ** 33 / (lg13 * LN10) < float(f13), "main pass not complete above record 13")
    after13 = sorted((v[0], Decimal(repr(10 ** v[1])), key) for key, v in ra.items() if v[0] > lg13 + 1e-6)
    got = chain(after13, f13 * (1 + Decimal("1e-9")))
    expect = [(rr[1], rr[2], rr[3]) for rr in recs[13:]]
    need([(key[1], key[0], key[2]) for _, _, key in got] == expect,
         f"main pass records after #13: {[(key[1], key[0], key[2]) for _, _, key in got]} vs {expect}")
    say("    the main pass on its own gives record 14 as the only strict record after record 13")

    # 8. exact pure-Python re-derivation: all records, and census rows (sample or all)
    for rr in recs:
        lg, fv = exact_row(rr[2], rr[1], rr[3], D_MAIN)
        need(abs(fv / rr[5] - 1) < Decimal("1e-40"), f"record {rr[0]}: f {fv} vs {rr[5]}")
        need(abs(lg - rr[4]) < 1e-6, f"record {rr[0]}: log10 n {lg} vs {rr[4]}")
    say(f"[8] all {len(recs)} records rebuilt exactly (valuations exact, f to 40 digits)")
    if full:
        todo = cen_file
    else:
        rng = random.Random(933)
        top = sorted(cen_file, key=lambda r: -r[4])[:3]
        small = sorted(cen_file, key=lambda r: r[0] + r[1])[:4]
        todo = list({(r[0], r[1], r[2]): r for r in top + small + rng.sample(cen_file, min(3, len(cen_file)))}.values())
    for row in todo:
        lg, fv = exact_row(row[0], row[1], row[2], D_MAIN)
        need(abs(fv / row[4] - 1) < Decimal("1e-11"), f"census {row[:3]}: f {fv} vs {row[4]}")
        need(abs(lg - row[3]) < 1e-6, f"census {row[:3]}: log10 n {lg} vs {row[3]}")
        need(lg > D_PRIOR and fv >= CENSUS_FMIN, f"census {row[:3]} outside the census range")
    say(f"[9] census rows rebuilt exactly in pure Python: {len(todo)} of {len(cen_file)}"
        + ("" if full else " (use --full for all)"))
    return True


# ---------------------------------------------------------------- negative controls

def self_test():
    ok = True

    def expect_fail(label, fn):
        nonlocal ok
        try:
            fn()
        except Fail as e:
            print(f"  CONTROL_OK  {label}: rejected ({str(e)[:90]})")
            return
        except Exception as e:  # noqa: BLE001
            print(f"  CONTROL_OK  {label}: rejected ({type(e).__name__})")
            return
        print(f"  CONTROL_FAIL {label}: not rejected")
        ok = False

    print("self-test: planted faults")
    # (a) the enumeration takes the second element of each class instead of the least
    def a():
        br = brute_records(10 ** 6, sqrt_den=True)
        cl = [n for n, _, _ in class_records(10 ** 6, fkeep=1.0, sqrt_den=True, skip_least=True)]
        need(br == cl, "records differ when the least element is skipped")
    expect_fail("least-class sweep (sqrt control) using second elements", a)

    # (b) run threshold too high: the reference scan misses rows of the C scan
    def b():
        ref = ref_scan(3000, 20, 50.0)
        _, rows = load_scan([os.path.join(DATA, "ref3000_A.txt")])
        same_rows(ref, rows, "t0=20 reference vs t0=16 scanA")
    expect_fail("reference scan with t0 = 20", b)

    # (c) a row removed from scanB's main output
    def c():
        _, ra = load_scan([os.path.join(DATA, f) for f in ("main_A_lo.txt", "main_A_hi.txt")])
        _, rb = load_scan([os.path.join(DATA, f) for f in ("main_B_lo.txt", "main_B_hi.txt")])
        rb.pop(sorted(rb)[len(rb) // 2])
        same_rows(ra, rb, "main pass with one B row removed")
    expect_fail("main pass with a B row removed", c)

    # (d) wrong side (then k is not the exact 2-adic valuation)
    recs = read_records()
    r14 = recs[13]
    other = "A" if r14[3] == "B" else "B"
    expect_fail("record 14 with the sides swapped", lambda: exact_row(r14[2], r14[1], other, D_MAIN))
    # (d2) a census value altered by one part in 10^9
    def d2():
        with open(os.path.join(DATA, "census.tsv")) as fh:
            row = [ln for ln in fh if not ln.startswith("#")][0].split("\t")
        lg, fv = exact_row(int(row[0]), int(row[1]), row[2], D_MAIN)
        need(abs(fv / (Decimal(row[4]) * (1 + Decimal("1e-9"))) - 1) < Decimal("1e-11"), "census f altered")
    expect_fail("first census row with f altered by 1e-9", d2)
    # (e) non-exact l (the same n listed at l-1)
    expect_fail("record 14 with l-1", lambda: exact_row(r14[2] - 1, r14[1], r14[3], D_MAIN))
    # (f) a l-range with a hole
    def f():
        ha, _ = load_scan([os.path.join(DATA, "main_A_lo.txt")])
        coverage(ha, D_MAIN, 32, 1e4)
    expect_fail("main pass with only the lower half of l", f)
    # (g) a record dropped from the claimed chain
    def g():
        ha, ra = load_scan([os.path.join(DATA, "check300k_A.txt")])
        rows = sorted((v[0], 10 ** v[1], key) for key, v in ra.items() if v[0] > 300)
        got = chain(rows, float(recs[7][5]))
        claimed = recs[8:13]          # one short
        need(len(got) == len(claimed), "chain length differs")
    expect_fail("record chain with record 14 removed", g)
    print("self-test:", "PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    sys.set_int_max_str_digits(0)
    try:
        if "--self-test" in sys.argv:
            sys.exit(0 if self_test() else 10)
        check_all(full="--full" in sys.argv)
        print("ALL CHECKS PASSED")
    except Fail as e:
        print("VIOLATION:", e)
        sys.exit(10)
