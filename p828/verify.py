#!/usr/bin/env python3
"""Independent checker for the #828 census (Python 3, standard library only).

    python3 verify.py                 # checks data/hits_a1-1000_n1e18.txt
    python3 verify.py --py-bound 1e12 # independent enumeration to 10^12 (slower)
    python3 verify.py --self-test     # negative controls only

What it checks
  1. Every listed line "a n phi k" from the definition: n is factored here by
     trial division + Pollard rho (own code), phi(n) is recomputed, and
     phi(n) | n + a, k = (n + a)/phi(n) are checked.  Sorted, no duplicates,
     1 <= a <= 1000, 1 <= n <= 10^18.
  2. Completeness below 2*10^6: brute force from the definition (phi sieve).
  3. Completeness below --py-bound (default 10^11): a second enumeration by
     the reduction of README.md, written separately from src/search828.c,
     with a different pruning bound (consecutive-prime products, exact
     integer arithmetic).
  4. If data/sieve_a1-1000_n1e10.txt is present (output of src/sieve828.c,
     the direct segmented sieve), it must equal the list restricted to
     n <= 10^10.
  5. The SHA-256 of the data file against data/SHA256SUMS.
  The self-test plants faults and requires each check to catch them.
"""
import hashlib, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data", "hits_a1-1000_n1e18.txt")
SIEVE = os.path.join(HERE, "data", "sieve_a1-1000_n1e10.txt")
A_MAX = 1000
N_MAX = 10 ** 18

# ---------------------------------------------------------------- arithmetic
SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]

def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for b in SMALL:  # deterministic for n < 3.3e24
        x = pow(b, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n)
        f = lambda x: (x * x + c) % n
        x = y = rng.randrange(2, n)
        d = 1
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d

def factor(n, out=None):
    out = {} if out is None else out
    for p in (2, 3, 5, 7, 11, 13):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    p = 17
    while p * p <= n and p < 20000:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 2
    if n == 1:
        return out
    stack = [n]
    while stack:
        x = stack.pop()
        if x == 1:
            continue
        if is_prime(x):
            out[x] = out.get(x, 0) + 1
            continue
        d = pollard(x)
        stack += [d, x // d]
    return out

def phi_of(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r

# ---------------------------------------------------------------- data
def load(path):
    rows = []
    with open(path) as f:
        for line in f:
            t = line.split()
            if len(t) != 4:
                raise ValueError("bad line: %r" % line)
            rows.append(tuple(int(x) for x in t))
    return rows

def check_rows(rows, n_max=N_MAX, a_max=A_MAX):
    """Check 1: every row from the definition. Returns list of errors."""
    errs = []
    prev = None
    for (a, n, ph, k) in rows:
        if not (1 <= a <= a_max and 1 <= n <= n_max):
            errs.append(("range", a, n))
            continue
        key = (a, n)
        if prev is not None and key <= prev:
            errs.append(("order/duplicate", a, n))
        prev = key
        true_phi = phi_of(n)
        if true_phi != ph:
            errs.append(("phi", a, n))
        elif (n + a) % ph != 0:
            errs.append(("not a hit", a, n))
        elif (n + a) // ph != k:
            errs.append(("k", a, n))
    return errs

# ---------------------------------------------------------------- brute force
def brute(X, a_max=A_MAX):
    phi = list(range(X + 1))
    for p in range(2, X + 1):
        if phi[p] == p:
            for j in range(p, X + 1, p):
                phi[j] -= phi[j] // p
    S = set()
    for n in range(1, X + 1):
        g = phi[n]
        a = (-n) % g
        if a == 0:
            a = g
        while a <= a_max:
            S.add((a, n))
            a += g
    return S

# ---------------------------------------------------------------- enumeration
def primes_upto(L):
    s = bytearray([1]) * (L + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(L ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(L + 1) if s[i]]

def enumerate_reduction(X, a_max=A_MAX, prune="exact", exponents=True):
    """All (a, n), n <= X, by the reduction n = m*q^e, q = P(n).

    prune="exact": skip children with smallest new prime >= r when
        floor(m/g)+1 > rho(m) * prod_{i<j} r_i/(r_i-1) * (m r^2 + m r + a_max)/(m r^2),
        r_0 = r < r_1 < ... consecutive primes, j the largest count with
        m * r_0 ... r_{j-1} * (r+1) <= X.   (Integer comparison.)
    prune="bad":   a deliberately wrong (too strong) bound, for the self-test.
    exponents=False drops prime powers in m (wrong; for the self-test).
    """
    P = primes_upto(math.isqrt(X) + 2)
    out = set((a, 1) for a in range(1, a_max + 1))

    def base(m, g, Pm):
        # n = m*q, q prime > Pm, q*m <= X; d = k*g - m >= 1, d | m + a, q = 1 + (m+a)/d
        qmax = X // m
        if qmax <= Pm:
            return
        k = m // g + 1
        while True:
            d = k * g - m
            if d * Pm > m + a_max:
                break
            a = (-m) % d or d
            while a <= a_max:
                t = (m + a) // d
                q = t + 1
                if q > qmax:
                    break
                if t >= Pm and is_prime(q):
                    n, ph, aa = m * q, g * (q - 1), a
                    out.add((aa, n))
                    while aa * q <= a_max and n * q <= X:
                        aa *= q
                        n *= q
                        out.add((aa, n))
                a += d
            k += 1

    def rec(m, g, i0):
        kmin = m // g + 1
        for i in range(i0, len(P)):
            r = P[i]
            if m * r * (r + 1) > X:
                break
            if prune is not None:
                num, den, prod, j = m, g, 1, i
                while j < len(P) and m * prod * P[j] * (r + 1) <= X:
                    prod *= P[j]
                    num *= P[j]
                    den *= P[j] - 1
                    j += 1
                lhs = kmin * den * m * r * r
                rhs = num * (m * r * r + m * r + a_max)
                if prune == "bad":
                    rhs = num * m * r * r  # drops the (m r + a_max) slack: wrong
                if lhs > rhs:
                    break
            mm, gg, pw = m * r, g * (r - 1), 1
            while True:
                base(mm, gg, r)
                rec(mm, gg, i + 1)
                if not exponents or pw * r > a_max or mm * r * (r + 1) > X:
                    break
                pw *= r
                mm *= r
                gg *= r

    base(1, 1, 1)
    rec(1, 1, 0)
    return out

# ---------------------------------------------------------------- main
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def run_checks(rows, py_bound, bf_bound=2 * 10 ** 6, sieve_rows=None, sieve_bound=10 ** 10, n_max=N_MAX, verbose=True):
    """Checks 1-4 on a list of rows. Returns dict name -> bool."""
    say = print if verbose else (lambda *a, **k: None)
    res = {}
    S = set((r[0], r[1]) for r in rows)
    say("1. definition check of %d rows ..." % len(rows), flush=True)
    errs = check_rows(rows, n_max)
    say("   errors:", len(errs), errs[:5])
    res["definition"] = not errs
    bf = brute(bf_bound)
    sub = set(x for x in S if x[1] <= bf_bound)
    say("2. brute force n <= %d: %d pairs, list has %d, equal: %s" % (bf_bound, len(bf), len(sub), bf == sub))
    res["brute"] = bf == sub
    say("3. independent enumeration n <= %d ..." % py_bound, flush=True)
    E = enumerate_reduction(py_bound)
    sub = set(x for x in S if x[1] <= py_bound)
    say("   %d pairs, list has %d, equal: %s" % (len(E), len(sub), E == sub))
    res["enumeration"] = E == sub
    if sieve_rows is not None:
        V = set((r[0], r[1]) for r in sieve_rows)
        X = sieve_bound
        if any(r[1] > X for r in sieve_rows):
            V = None
        sub = set(x for x in S if x[1] <= X)
        say("4. direct sieve n <= %d: %s pairs, list has %d, equal: %s" % (X, len(V) if V else "bad file", len(sub), V == sub))
        res["sieve"] = V == sub
    return res

def self_test():
    ok = True
    def expect(cond, msg):
        nonlocal ok
        print(("  ok   " if cond else "  FAIL ") + msg)
        ok = ok and cond
    print("self-test (negative controls)")
    X = 10 ** 6
    good = enumerate_reduction(X)
    bf = brute(X)
    expect(good == bf, "reduction == brute force below 10^6 (%d pairs)" % len(bf))
    bad = enumerate_reduction(X, prune="bad")
    expect(bad != bf, "over-strong pruning is caught (misses %d pairs)" % len(bf - bad))
    noexp = enumerate_reduction(X, exponents=False)
    expect(noexp != bf, "dropping prime powers in m is caught (misses %d pairs)" % len(bf - noexp))
    # end-to-end on a planted list for n <= 10^7 (true list from brute force)
    Y = 10 ** 7
    true_rows = sorted((a, n, phi_of(n), (n + a) // phi_of(n)) for (a, n) in enumerate_reduction(Y))
    expect(all(run_checks(true_rows, Y, bf_bound=10 ** 5, n_max=Y, verbose=False).values()),
           "the true list for n <= 10^7 passes checks 1-3 (%d rows)" % len(true_rows))
    i = next(j for j, r in enumerate(true_rows) if r[1] > 10 ** 6)
    dropped = true_rows[:i] + true_rows[i + 1:]
    r = run_checks(dropped, Y, bf_bound=10 ** 5, n_max=Y, verbose=False)
    expect(r["definition"] and not r["enumeration"], "a deleted row above 10^6 is caught by the enumeration check")
    j = next(j for j, r in enumerate(true_rows) if 10 ** 4 < r[1] < 10 ** 5)
    dropped = true_rows[:j] + true_rows[j + 1:]
    r = run_checks(dropped, Y, bf_bound=10 ** 5, n_max=Y, verbose=False)
    expect(not r["brute"], "a deleted row below 10^5 is caught by the brute-force check")
    a, n, ph, k = true_rows[i]
    for name, row in [("changed shift", (a + 1, n, ph, k)), ("changed n", (a, n + 2, ph, k)),
                      ("wrong phi", (a, n, ph + 2, k)), ("wrong k", (a, n, ph, k + 1))]:
        planted = true_rows[:i] + [row] + true_rows[i + 1:]
        planted.sort()
        expect(check_rows(planted, Y) != [], "a row with a %s is rejected" % name)
    expect(check_rows(true_rows + [true_rows[-1]], Y) != [], "a duplicated row is rejected")
    expect(check_rows([(5, 2 * 10 ** 18, 1, 1)], N_MAX) != [], "a row with n > 10^18 is rejected")
    sv = [r for r in true_rows if r[1] <= 10 ** 6]
    r = run_checks(true_rows[:-1] if true_rows[-1][1] <= 10 ** 6 else true_rows, Y, bf_bound=10 ** 3, n_max=Y,
                   sieve_rows=sv[:-3] + sv[-2:], sieve_bound=10 ** 6, verbose=False)
    expect(not r["sieve"], "a sieve file missing one row is caught")
    return ok

def main():
    args = sys.argv[1:]
    if "--self-test" in args:
        sys.exit(0 if self_test() else 1)
    py_bound = 10 ** 11
    if "--py-bound" in args:
        py_bound = int(float(args[args.index("--py-bound") + 1]))
    allok = True
    print("data:", DATA)
    sums = os.path.join(HERE, "data", "SHA256SUMS")
    if os.path.exists(sums):
        want = {l.split()[1].lstrip("*"): l.split()[0] for l in open(sums) if l.strip()}
        for name, h in want.items():
            p = os.path.join(HERE, "data", name)
            got = sha256(p) if os.path.exists(p) else None
            print("  sha256 %-34s %s" % (name, "ok" if got == h else "MISMATCH"))
            allok &= got == h
    rows = load(DATA)
    sieve_rows = load(SIEVE) if os.path.exists(SIEVE) else None
    if sieve_rows is None:
        print("(no sieve file; check 4 skipped)")
    res = run_checks(rows, py_bound, sieve_rows=sieve_rows)
    allok &= all(res.values())
    print("ALL CHECKS PASS" if allok else "SOME CHECK FAILED")
    sys.exit(0 if allok else 1)

if __name__ == "__main__":
    main()
