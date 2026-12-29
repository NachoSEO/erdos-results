#!/usr/bin/env python3
"""Independent checks of the #829 census (sums of two positive cubes, n <= 5*10^16).

r(n) = #{(a, b) : 1 <= b <= a, a^3 + b^3 = n}.

Usage:
  python3 verify.py              all checks (about 1-2 minutes, pure Python + stdlib)
  python3 verify.py --self-test  the same checks on deliberately damaged inputs; each must fail
  python3 verify.py --ext DIR    also compare with OEIS b-files in DIR (see fetch_external.sh)

Nothing here runs the C programs; it reads their outputs in data/.
"""
import lzma, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
X = 5 * 10**16
MASK = (1 << 64) - 1

# OEIS A181375: number of positive integers below 10^k that are a sum of two positive cubes, k = 1..20.
A181375 = [2, 9, 41, 202, 938, 4354, 20330, 94625, 439959, 2045048, 9500746, 44124084, 204883131,
           951202028, 4415710979, 20497646229, 95146359635, 441643019530, 2049959246974, 9515157352431]
# D. W. Wilson, "The Fifth Taxicab Number is 48988659276962496", J. Integer Seq. 2 (1999) 99.1.9,
# Table 1, row "All": sums below 5*10^16 found with 3, 4 and 5 representations.
WILSON = {3: 16159, 4: 143, 5: 1}
TAXICAB = {2: 1729, 3: 87539319, 4: 6963472309248, 5: 48988659276962496}  # A011541


def icbrt(n):
    """floor(n^(1/3)) for n >= 0, exact."""
    if n <= 0:
        return 0
    r = int(round(n ** (1.0 / 3.0)))
    while r * r * r > n:
        r -= 1
    while (r + 1) ** 3 <= n:
        r += 1
    return r


def hpair(n, r):
    """Same 64-bit hash as the C programs; the digest is the sum mod 2^64 over r >= 2."""
    z = (n * 0x9e3779b97f4a7c15 + r * 0xd1b54a32d192ed03 + 0x632be59bd9b4e019) & MASK
    z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & MASK
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & MASK
    return z ^ (z >> 31)


def checkpoints_of(X):
    cps, c = [], 10
    while c < X:
        cps.append(c)
        c *= 10
    return cps + [X]


def parse_cp(path):
    out = {}
    for line in open(path):
        t = line.split()
        if not t or t[0] != "CP":
            continue
        d = dict(zip(t[2::2], t[3::2]))
        out[int(t[1])] = {k: (int(v, 16) if k == "digest" else int(v)) for k, v in d.items()}
    return out


def load_list(path):
    ns, rs = [], []
    with lzma.open(path, "rt") as f:
        for line in f:
            a, b = line.split()
            ns.append(int(a)); rs.append(int(b))
    return ns, rs


def load_reps(path):
    rows = []
    for line in open(path):
        t = list(map(int, line.split()))
        rows.append((t[0], t[1], [(t[i], t[i + 1]) for i in range(2, len(t), 2)]))
    return rows


def python_census(Y, b_le_a=True):
    """Direct census for n <= Y: dictionary of r(n)."""
    cnt = {}
    a = 1
    while a ** 3 + 1 <= Y:
        a3 = a ** 3
        top = a if b_le_a else a - 1
        b = 1
        while b <= top:
            s = a3 + b ** 3
            if s > Y:
                break
            cnt[s] = cnt.get(s, 0) + 1
            b += 1
        a += 1
    return cnt


def stats_from_dict(cnt, C):
    s = {"pairs": 0, "distinct": 0, "r1": 0, "r2": 0, "r3": 0, "r4": 0, "r5": 0, "r6+": 0, "digest": 0}
    for n, r in cnt.items():
        if n > C:
            continue
        s["pairs"] += r; s["distinct"] += 1
        s["r6+" if r >= 6 else "r%d" % r] += 1
        if r >= 2:
            s["digest"] = (s["digest"] + hpair(n, r)) & MASK
    return s


def pairs_upto(C):
    """#{(a,b): 1 <= b <= a, a^3+b^3 <= C} by summing min(a, floor cbrt(C - a^3))."""
    total, a, c = 0, 1, icbrt(C)
    while a ** 3 + 1 <= C:
        rest = C - a ** 3
        while c ** 3 > rest:
            c -= 1
        total += min(a, c)
        a += 1
    return total


def r_direct(n):
    """r(n) by scanning b upward with a pointer a = floor cbrt(n - b^3) (third method, used on a sample)."""
    r, b, a = 0, 1, icbrt(n)
    while 2 * b * b * b <= n:
        rest = n - b * b * b
        while a * a * a > rest:
            a -= 1
        if a * a * a == rest and a >= b:
            r += 1
        b += 1
    return r


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def run_checks(cpA, cpB, ns, rs, reps, ext=None, census_fn=python_census, small=10**10, sample=200, quiet=False):
    say = (lambda *a: None) if quiet else print
    cps = checkpoints_of(X)
    # 1. the two programs agree line by line
    need(set(cpA) == set(cps) and set(cpB) == set(cps), "checkpoint sets differ from 10^1..10^16, X")
    for C in cps:
        need(cpA[C] == cpB[C], "programs A and B disagree at %d" % C)
    say("[ok] programs A and B: identical counts and digests at all %d checkpoints" % len(cps))
    # 2. internal identities
    for C in cps:
        s = cpA[C]
        need(s["distinct"] == s["r1"] + s["r2"] + s["r3"] + s["r4"] + s["r5"] + s["r6+"], "distinct identity at %d" % C)
        need(s["r6+"] == 0, "r >= 6 below X?")
    say("[ok] distinct = r1 + ... + r5 at every checkpoint; no n <= X has 6 representations")
    # 3. pair totals by a separate formula
    for C in cps:
        need(pairs_upto(C) == cpA[C]["pairs"], "pair total differs from the formula at %d" % C)
    say("[ok] pair totals equal sum_a min(a, floor cbrt(C - a^3)) at every checkpoint")
    # 4. direct Python census on small range
    cnt = census_fn(small)
    for C in cps:
        if C > small:
            break
        need(stats_from_dict(cnt, C) == cpA[C], "Python census differs at %d" % C)
    say("[ok] pure-Python census reproduces every field (incl. digest) for checkpoints <= %d" % small)
    # 5. the list of n with r(n) >= 2
    need(all(ns[i] < ns[i + 1] for i in range(len(ns) - 1)), "list not strictly increasing")
    need(all(r >= 2 for r in rs) and ns[-1] <= X and ns[0] >= 1, "list entries out of range")
    j = 0
    acc = {2: 0, 3: 0, 4: 0, 5: 0}; dg = 0
    for C in cps:
        while j < len(ns) and ns[j] <= C:
            acc[min(rs[j], 5)] += 1
            dg = (dg + hpair(ns[j], rs[j])) & MASK
            j += 1
        s = cpA[C]
        need((acc[2], acc[3], acc[4], acc[5], dg) == (s["r2"], s["r3"], s["r4"], s["r5"], s["digest"]),
             "list does not match the checkpoint counts/digest at %d" % C)
    need(j == len(ns), "list has entries above X")
    small_list = {n: r for n, r in cnt.items() if r >= 2}
    k = 0
    while k < len(ns) and ns[k] <= small:
        k += 1
    need(dict(zip(ns[:k], rs[:k])) == small_list, "list differs from the Python census below %d" % small)
    say("[ok] list of %d n with r(n) >= 2: sorted, counts and digest match every checkpoint" % len(ns))
    # 6. representations of every n with r >= 3, and a random sample recounted directly
    big = [(n, r) for n, r in zip(ns, rs) if r >= 3]
    need([(n, r) for n, r, _ in reps] == big, "reps file does not list exactly the n with r >= 3")
    for n, r, pr in reps:
        need(len(pr) == r and len(set(pr)) == r, "wrong number of pairs for %d" % n)
        for a, b in pr:
            need(1 <= b <= a and a ** 3 + b ** 3 == n, "bad pair for %d" % n)
    say("[ok] all %d n with r(n) >= 3: every listed pair checked, r pairs each" % len(reps))
    rnd = random.Random(829)
    idx = rnd.sample(range(len(ns)), min(sample, len(ns)))
    for i in idx:
        need(r_direct(ns[i]) == rs[i], "direct recount differs at n=%d" % ns[i])
    for i in rnd.sample(range(len(big)), min(30, len(big))):
        need(r_direct(big[i][0]) == big[i][1], "direct recount differs at n=%d" % big[i][0])
    say("[ok] r(n) recounted by scanning b for %d random list entries and 30 entries with r >= 3" % len(idx))
    # 7. published values
    first = {}
    for n, r in zip(ns, rs):
        for t in range(2, r + 1):
            first.setdefault(t, n)
    need(first == TAXICAB, "least n with r(n) >= k differs from A011541")
    say("[ok] least n with 2, 3, 4, 5 representations are 1729, 87539319, 6963472309248, 48988659276962496 (A011541)")
    for k in range(1, 17):
        C = 10 ** k
        below = cpA[C]["distinct"] - (1 if r_direct(C) > 0 else 0)
        need(below == A181375[k - 1], "distinct count below 10^%d differs from A181375" % k)
    say("[ok] number of sums below 10^k equals OEIS A181375 for k = 1..16")
    w = {3: 0, 4: 0, 5: 0}
    for n, r in zip(ns, rs):
        if n < X and r >= 3:
            w[r] += 1
    need(w == WILSON, "counts below 5*10^16 with 3/4/5 representations differ from Wilson (1999): %s" % w)
    say("[ok] below 5*10^16: %d with exactly 3, %d with exactly 4, %d with 5 representations, as in Wilson (1999) Table 1" % (w[3], w[4], w[5]))
    if ext:
        def bfile(name):
            vals = []
            for line in open(os.path.join(ext, name)):
                t = line.split()
                if len(t) == 2 and not line.startswith("#"):
                    vals.append(int(t[1]))
            return vals
        b1235 = bfile("b001235.txt")
        lim = max(b1235)
        need([n for n in ns if n <= lim] == b1235, "list differs from the A001235 b-file")
        b18787 = [v for v in bfile("b018787.txt") if v <= X]
        need([n for n, r in zip(ns, rs) if r >= 3] == b18787, "r >= 3 entries differ from the A018787 b-file")
        b23051 = [v for v in bfile("b023051.txt") if v <= X]
        need([n for n, r in zip(ns, rs) if r >= 4] == b23051, "r >= 4 entries differ from the A023051 b-file")
        say("[ok] OEIS b-files: A001235 (all %d terms, to %d), A018787 (%d terms <= X), A023051 (%d terms <= X) match"
            % (len(b1235), lim, len(b18787), len(b23051)))
        # r2 at 10^k from published data only: pairs - distinct = r2 + 2 r3 + 3 r4 + 4 r5,
        # distinct from A181375, r>=3 and r>=4 sets from the b-files, r5 = [Ta(5) <= C].
        s3, s4 = set(b18787), set(b23051)
        for k in range(1, 17):
            C = 10 ** k
            n3 = sum(1 for v in s3 if v < C and v not in s4)
            n45 = [v for v in s4 if v < C]
            n5 = sum(1 for v in n45 if v == TAXICAB[5])
            n4 = len(n45) - n5
            r2_below = (pairs_upto(C - 1) - A181375[k - 1]) - 2 * n3 - 3 * n4 - 4 * n5   # n < 10^k
            need(r2_below + (1 if r_direct(C) == 2 else 0) == cpA[C]["r2"],
                 "r2 at 10^%d differs from the value implied by published data" % k)
        say("[ok] at 10^k (k <= 16) the r = 2 counts also follow from A181375 + A018787 + A023051 + the pair count, and agree")
    return True


def load_all():
    cpA = parse_cp(os.path.join(DATA, "checkpoints_A.txt"))
    cpB = parse_cp(os.path.join(DATA, "checkpoints_B.txt"))
    ns, rs = load_list(os.path.join(DATA, "ge2_5e16.txt.xz"))
    reps = load_reps(os.path.join(DATA, "reps_ge3_5e16.txt"))
    return cpA, cpB, ns, rs, reps


def self_test(ext):
    cpA, cpB, ns, rs, reps = load_all()
    rnd = random.Random(1)
    controls = []

    def ctl(name, **kw):
        args = dict(cpA=cpA, cpB=cpB, ns=ns, rs=rs, reps=reps, ext=ext)
        args.update(kw)
        try:
            run_checks(quiet=True, small=10**8, sample=20, **args)
            controls.append((name, False, "not detected"))
        except Fail as e:
            controls.append((name, True, str(e)))

    i = rnd.randrange(len(ns) // 2, len(ns))
    while rs[i] != 2:
        i += 1
    ctl("delete one n with r = 2", ns=ns[:i] + ns[i + 1:], rs=rs[:i] + rs[i + 1:])
    ctl("change one r from 2 to 3", rs=rs[:i] + [3] + rs[i + 1:])
    j = next(k for k in range(len(ns)) if ns[k] > 10**15)
    fake = ns[j] - 1
    ctl("insert a fake n with r = 2 above 10^15", ns=ns[:j] + [fake] + ns[j:], rs=rs[:j] + [2] + rs[j:])
    B2 = {C: dict(v) for C, v in cpB.items()}
    B2[10**15]["r2"] += 1; B2[10**15]["r1"] -= 1
    ctl("move one count from r1 to r2 in program B's output", cpB=B2)
    A2 = {C: dict(v) for C, v in cpA.items()}
    for C in A2:
        A2[C]["pairs"] += 1 if C >= 10**14 else 0
    ctl("add one pair to both programs above 10^14", cpA=A2, cpB=A2)
    ctl("Python census with b < a instead of b <= a", census_fn=lambda Y: python_census(Y, b_le_a=False))
    r2 = list(reps); n0, r0, p0 = r2[5]; r2[5] = (n0, r0, p0[:-1] + [(p0[-1][0], p0[-1][1] + 1)])
    ctl("damage one pair in the representation file", reps=r2)
    k3 = [k for k in range(len(rs)) if rs[k] == 3][100]
    ctl("drop one n with r = 3 (Wilson / A018787 check)", ns=ns[:k3] + ns[k3 + 1:], rs=rs[:k3] + rs[k3 + 1:],
        reps=[t for t in reps if t[0] != ns[k3]])
    # consistent corruption: an n with r = 3 above 10^16 split into three n with r = 1 in every file
    k = next(k for k in range(len(rs)) if rs[k] == 3 and ns[k] > 10**16)
    A3 = {C: dict(v) for C, v in cpA.items()}
    A3[X]["r3"] -= 1; A3[X]["r1"] += 3; A3[X]["distinct"] += 2
    A3[X]["digest"] = (A3[X]["digest"] - hpair(ns[k], 3)) & MASK
    ctl("same n with r = 3 removed consistently from A, B, list and reps (only published data can tell)",
        cpA=A3, cpB=A3, ns=ns[:k] + ns[k + 1:], rs=rs[:k] + rs[k + 1:], reps=[t for t in reps if t[0] != ns[k]])
    ok = all(c[1] for c in controls)
    for name, caught, why in controls:
        print("[%s] %s -> %s" % ("caught" if caught else "MISSED", name, why))
    print("self-test:", "PASS (%d controls, all detected)" % len(controls) if ok else "FAIL")
    return ok


def main():
    ext = None
    if "--ext" in sys.argv:
        ext = sys.argv[sys.argv.index("--ext") + 1]
    if "--self-test" in sys.argv:
        sys.exit(0 if self_test(ext) else 1)
    cpA, cpB, ns, rs, reps = load_all()
    try:
        run_checks(cpA, cpB, ns, rs, reps, ext=ext)
    except Fail as e:
        print("FAIL:", e)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
