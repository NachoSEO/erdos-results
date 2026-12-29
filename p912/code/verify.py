"""Stand-alone checker for the #912 / A071626 run results (Python 3 standard library only).

    python3 code/verify.py              # quick checks (about a minute)
    python3 code/verify.py --self-test  # negative controls: each must be rejected
    python3 code/verify.py --deep       # also every boundary point above 10^10 (slow in Python)

What it checks, all from the definition h(n) = #{ v_p(n!) : p prime <= n }:
  1. h by brute force (explicit exponents of every prime) for n <= 30000, against the point routine.
  2. The new terms of A357389 (least start of a run of exactly L strictly increasing values of h):
     the values h(s-1), h(s), ..., h(s+L) satisfy h(s-1) >= h(s) < ... < h(s+L-1) >= h(s+L).
     (Leastness rests on the exhaustive census in results/, made by two programs; see README.)
  3. The same for the published control terms (A357389 a(1..5), A357391 a(1..7)).
  4. Sample rows of the A342091 and A357386/A357387 tables.
  5. The data tables: structure, monotonicity and agreement of their prefixes with the
     published OEIS terms (literal constants below).
Point routine: primes p <= sqrt(n) by Legendre's formula; for p > sqrt(n), v_p(n!) = floor(n/p),
and value v occurs iff (max(sqrt n, n/(v+1)), n/v] contains a prime (deterministic Miller-Rabin).
"""
import sys
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)  # deterministic below 3.3e24


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def small_primes(limit: int) -> list:
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(2, limit + 1) if sieve[i]]


def h_point(n: int, mutant: str = "") -> int:
    if n < 2:
        return 0
    s = isqrt(n)
    values = set()
    for p in small_primes(s):
        if mutant == "skip2" and p == 2:
            continue  # off-by-one: small-prime loop starting at 3
        e, q = 0, n
        while q:
            q //= p
            e += q
        values.add(e)
    v = 1
    while n // v > s:
        top, bot = n // v, max(s, n // (v + 1))
        if mutant == "interval":
            top, bot = top - 1, bot - 1  # wrong half-open interval
        x = top
        while x > bot:
            if is_prime(x):
                values.add(v)
                break
            x -= 1
        v += 1
    return len(values)


def h_brute(N: int) -> list:
    spf = list(range(N + 1))
    for i in range(2, isqrt(N) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    exponent, mult, out = {}, {}, [0, 0]
    for n in range(2, N + 1):
        m = n
        while m > 1:
            p, a = spf[m], 0
            while m % p == 0:
                m //= p
                a += 1
            old = exponent.get(p, 0)
            exponent[p] = old + a
            if old:
                mult[old] -= 1
                if not mult[old]:
                    del mult[old]
            mult[old + a] = mult.get(old + a, 0) + 1
        out.append(len(mult))
    return out


def is_exact_run(start: int, length: int, kind: str, h=h_point) -> bool:
    vals = [h(n) for n in range(start - 1, start + length + 1)]
    inner = vals[1:-1]
    if kind == "inc":
        ok_inner = all(a < b for a, b in zip(inner, inner[1:]))
        left_ok = start == 1 or vals[0] >= vals[1]
        return ok_inner and left_ok and vals[-2] >= vals[-1]
    if kind == "dec":
        ok_inner = all(a > b for a, b in zip(inner, inner[1:]))
        left_ok = start == 1 or vals[0] <= vals[1]
        return ok_inner and left_ok and vals[-2] <= vals[-1]
    ok_inner = all(a == b for a, b in zip(inner, inner[1:]))
    left_ok = start == 1 or vals[0] != vals[1]
    return ok_inner and left_ok and vals[-2] != vals[-1]


# Published terms (OEIS, December 2026) used as controls.
OEIS_A357389 = {1: 7, 2: 1, 3: 736, 4: 26048, 5: 991434}
OEIS_A357391 = {1: 1, 2: 64, 3: 730, 4: 8755, 5: 12734, 6: 8419585, 7: 1784800612, 8: 165493254306}
OEIS_A357387 = [1, 2, 6, 10, 15, 22, 68, 153, 174, 615, 656, 1422, 1711, 1846, 2425, 7164, 8791,
                13988, 42755, 48290, 186108, 221131, 3860731]
OEIS_A357387_LEN = [1, 2, 4, 5, 7, 11, 17, 21, 29, 30, 32, 33, 35, 52, 57, 64, 78, 86, 96, 113, 122, 208, 221]
OEIS_A342091_HEAD = [1, 2, 4, 6, 10, 15, 22, 33, 44, 55, 68, 85, 102, 119, 145, 174, 203, 232, 261, 296, 333]
OEIS_A342091_TAIL = {2108: 9972742, 2109: 9972775}
OEIS_A357386_HEAD = [1, 2, 116, 6, 10, 290, 15, 333, 136, 55, 22, 102, 410, 119, 477, 232, 68, 261, 451]
# The new terms claimed here.
NEW_A357389 = {6: 454765484, 7: 62414811734}
NEW_A357387 = [13665725, 26326307, 67059683, 87403573, 166752652, 199964328, 273522549, 367985037,
               2476812445, 2705298318, 5745498287, 33609690152, 84397172489, 143610778809]
NEW_A357387_LEN = [274, 280, 292, 306, 337, 355, 376, 388, 474, 484, 523, 557, 560, 574]
SCAN_END = 200000000000


def load_pairs(name: str) -> dict:
    table = {}
    for line in (RESULTS / name).read_text().split("\n"):
        if line.strip():
            a, b = map(int, line.split()[:2])
            table[a] = b
    return table


def check(label: str, ok: bool, failures: list) -> None:
    print(("PASS " if ok else "FAIL ") + label)
    if not ok:
        failures.append(label)


def main(deep: bool) -> int:
    failures = []
    brute = h_brute(30000)
    sample = list(range(1, 400)) + list(range(400, 30001, 97)) + [q * q for q in (101, 103, 107, 173)]
    check("point routine = brute force at %d values n <= 30000" % len(sample),
          all(h_point(n) == brute[n] for n in sample), failures)

    for L, s in sorted(NEW_A357389.items()):
        check(f"NEW A357389 a({L}) = {s}: exact run of {L} strictly increasing values",
              is_exact_run(s, L, "inc"), failures)
        vals = [h_point(n) for n in range(s - 1, s + L + 1)]
        print("     h(%d..%d) = %s" % (s - 1, s + L, vals))
    for L, s in OEIS_A357389.items():
        check(f"control A357389 a({L}) = {s}", is_exact_run(s, L, "inc"), failures)
    for L, s in OEIS_A357391.items():
        if s < 10 ** 10 or deep:
            check(f"control A357391 a({L}) = {s}", is_exact_run(s, L, "dec"), failures)

    inc = load_pairs("first_inc.txt")
    dec = load_pairs("first_dec.txt")
    eq = load_pairs("first_eq.txt")
    val = load_pairs("first_val.txt")
    recs = load_pairs("A357387_records.txt")
    check("first_inc.txt agrees with published A357389 a(1..5), holds the new a(6), a(7) and no a(8)",
          all(inc.get(k) == v for k, v in OEIS_A357389.items())
          and all(inc.get(k) == v for k, v in NEW_A357389.items()) and max(inc) == 7, failures)
    check("first_dec.txt agrees with published A357391 a(1..8)",
          all(dec.get(k) == v for k, v in OEIS_A357391.items()), failures)
    check("A357387_records.txt starts with the 23 published terms and lengths",
          list(recs.keys())[:23] == OEIS_A357387 and list(recs.values())[:23] == OEIS_A357387_LEN, failures)
    starts = list(recs.keys())
    lengths = list(recs.values())
    check("record lengths strictly increase with the start",
          all(a < b for a, b in zip(starts, starts[1:])) and all(a < b for a, b in zip(lengths, lengths[1:])), failures)
    check("records are consistent with first_eq.txt (first run of each length; no earlier longer run)",
          all(eq[L] == s for s, L in recs.items()) and
          all(min(v for k, v in eq.items() if k >= L) == s for s, L in recs.items()), failures)
    check("first_val.txt agrees with published A342091 (n = 0..20 and n = 2108, 2109)",
          [val[i] for i in range(21)] == OEIS_A342091_HEAD and all(val[k] == v for k, v in OEIS_A342091_TAIL.items()),
          failures)
    check("first_val.txt is contiguous and strictly increasing (|h(n+1)-h(n)| <= 1)",
          sorted(val) == list(range(len(val))) and all(val[i] < val[i + 1] for i in range(len(val) - 1)), failures)
    check("first_eq.txt agrees with published A357386 a(1..19)",
          [eq[i] for i in range(1, 20)] == OEIS_A357386_HEAD, failures)
    check("first_eq.txt has every length 1..482 and not 483 (A357386 known for n <= 482)",
          all(i in eq for i in range(1, 483)) and 483 not in eq and all(v <= SCAN_END for v in eq.values()), failures)
    check("A357387_records.txt: 14 records after the published 23",
          list(recs.keys())[23:] == NEW_A357387 and list(recs.values())[23:] == NEW_A357387_LEN, failures)
    check("first_val.txt covers v = 0..227810, all starts <= 2e11", max(val) == 227810 and max(val.values()) <= SCAN_END,
          failures)

    # sample rows checked from the definition
    for v in (1000, 2110, 5000, 12000, 15000):
        if v in val:
            n = val[v]
            check(f"A342091 row {v}: h({n}) = {v}, h({n - 1}) = {v - 1}", h_point(n) == v and h_point(n - 1) == v - 1,
                  failures)
    for s, L in list(recs.items())[20:26]:
        if s < 10 ** 8:
            check(f"A357387 record: exact run of {L} equal values from {s}", is_exact_run(s, L, "eq"), failures)
    print()
    print("ALL PASS" if not failures else "FAILURES: %d" % len(failures))
    return 0 if not failures else 1


def self_test() -> int:
    """Negative controls: every one of these must be rejected by the checks above."""
    rejected = []
    brute = h_brute(3000)
    for mutant in ("skip2", "interval"):
        bad = [n for n in range(1, 3001) if h_point(n, mutant) != brute[n]]
        rejected.append((f"mutant point routine '{mutant}' differs from brute force at {len(bad)} n", len(bad) > 0))
    s = NEW_A357389[6]
    rejected.append(("shifted claim a(6) = s+1 is not an exact run", not is_exact_run(s + 1, 6, "inc")))
    rejected.append(("shifted claim a(6) = s-1 is not an exact run", not is_exact_run(s - 1, 6, "inc")))
    rejected.append(("wrong length: the run at a(6) is not a run of exactly 5", not is_exact_run(s, 5, "inc")))
    rejected.append(("wrong length: the run at a(6) is not a run of exactly 7", not is_exact_run(s, 7, "inc")))
    rejected.append(("Carmichael 561 and strong pseudoprime 3215031751 rejected by is_prime",
                     not is_prime(561) and not is_prime(3215031751)))
    rejected.append(("published A357391 a(7) is a decreasing, not an increasing run",
                     not is_exact_run(1784800612, 7, "inc")))
    ok = True
    for label, good in rejected:
        print(("PASS " if good else "FAIL ") + "control: " + label)
        ok &= good
    print("\nSELF-TEST " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    sys.exit(main("--deep" in sys.argv))
