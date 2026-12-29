#!/usr/bin/env python3
"""
Independent verifier for the #349 certificate (written separately from certify.py).

Differences from certify.py, on purpose:
  * exact Fraction arithmetic everywhere (no fixed point, no rounding at all);
  * breadth-first search with its own alpha-splitting rule (theta = 1/3);
  * longest run of subset sums found by scanning the binary string, not by erosion;
  * it re-reads the box list of a certificate JSON and checks that the boxes tile
    the claimed alpha-range with the right t-ranges before re-proving every box.

Usage:
  python3 verify.py data/strip_....json        # re-prove a certificate
  python3 verify.py --self-test                 # negative controls (must all pass)
"""
import argparse
import json
import random
import sys
from collections import deque
from fractions import Fraction

FIVE_THIRDS = Fraction(5, 3)


def longest_run(bitset: int) -> int:
    return max((len(chunk) for chunk in bin(bitset)[2:].split("0")), default=0)


def first_enclosure(prefix, alpha_lo, alpha_hi, t_lo, t_hi):
    """Exact enclosure of x_{len(prefix)+1} = t*alpha^(len+1) over the box, given the prefix."""
    low, high = t_lo * alpha_lo, t_hi * alpha_hi
    for term in prefix:
        low, high = max(low, Fraction(term)), min(high, Fraction(term + 1))
        if low > high:
            return None
        low, high = low * alpha_lo, high * alpha_hi
    return low, high


def floor_frac(value: Fraction) -> int:
    return value.numerator // value.denominator


MAX_SUM_BITS = 1 << 26  # work cap only: exceeding it makes the box fail


def prove_box(alpha_lo, alpha_hi, t_lo, t_hi, max_depth=160, theta=Fraction(1, 3)):
    """Return (True, info) if every (t, alpha) in the box gives a complete set; else (False, info)."""
    if not (1 < alpha_lo < alpha_hi <= FIVE_THIRDS and 0 < t_lo < t_hi):
        return False, {"reason": "box outside the range where the propagation lemma holds"}
    queue = deque()
    enc = first_enclosure((), alpha_lo, alpha_hi, t_lo, t_hi)
    queue.append(((), alpha_lo, alpha_hi, enc[0], enc[1], 1))
    leaves = nodes = 0
    deepest = 0
    while queue:
        prefix, a_lo, a_hi, low, high, sums = queue.popleft()
        if high * (a_hi - a_lo) > theta:
            mid = (a_lo + a_hi) / 2
            for sub in ((a_lo, mid), (mid, a_hi)):
                sub_enc = first_enclosure(prefix, sub[0], sub[1], t_lo, t_hi)
                if sub_enc is not None:
                    queue.append((prefix, sub[0], sub[1], sub_enc[0], sub_enc[1], sums))
            continue
        for term in range(floor_frac(low), floor_frac(high) + 1):
            nodes += 1
            term_low, term_high = max(low, Fraction(term)), min(high, Fraction(term + 1))
            if term_low > term_high:
                continue
            new_prefix = prefix + (term,)
            # distinct values only (the problem is about the set of values)
            new_sums = sums if (prefix and prefix[-1] == term) else sums | (sums << term)
            next_low, next_high = term_low * a_lo, term_high * a_hi
            next_min, next_max = floor_frac(next_low), floor_frac(next_high)
            strictly_increasing_from_here = term * (alpha_lo - 1) >= 1
            if strictly_increasing_from_here and next_min >= 2 and longest_run(new_sums) >= next_max:
                leaves += 1
                deepest = max(deepest, len(new_prefix))
                continue
            if len(new_prefix) + 1 > max_depth or new_sums.bit_length() > MAX_SUM_BITS:
                return False, {"reason": "depth limit", "prefix": list(new_prefix),
                               "alpha": [str(a_lo), str(a_hi)]}
            queue.append((new_prefix, a_lo, a_hi, next_low, next_high, new_sums))
    return True, {"nodes": nodes, "leaves": leaves, "max_leaf_depth": deepest}


def check_certificate(path):
    with open(path) as handle:
        cert = json.load(handle)
    boxes = cert["boxes"]
    claim = cert["summary"]["claim"]
    print("claim:", claim)
    a_start = Fraction(boxes[0]["alpha_lo"])
    t_bound = Fraction(boxes[0]["t_hi"])
    previous_hi = a_start
    for box in boxes:
        a_lo, a_hi = Fraction(box["alpha_lo"]), Fraction(box["alpha_hi"])
        t_lo, t_hi = Fraction(box["t_lo"]), Fraction(box["t_hi"])
        assert a_lo == previous_hi, f"gap or overlap in alpha cover at {a_lo}"
        assert t_hi == t_bound and t_lo <= t_bound / a_hi, f"t-range too small in box {a_lo}"
        previous_hi = a_hi
    print(f"cover: {len(boxes)} boxes tile alpha in [{a_start}, {previous_hi}], t-range [T/alpha_hi, T], T = {t_bound}")
    total_nodes = 0
    for index, box in enumerate(boxes):
        ok, info = prove_box(Fraction(box["alpha_lo"]), Fraction(box["alpha_hi"]),
                             Fraction(box["t_lo"]), Fraction(box["t_hi"]))
        if not ok:
            print("FAILED box", box["alpha_lo"], box["alpha_hi"], info)
            return False
        total_nodes += info["nodes"]
        if index % 20 == 0:
            print(f"  box {index}: ok {info}", flush=True)
    print(f"ALL {len(boxes)} boxes re-proved independently; {total_nodes} nodes.")
    print(f"PROVEN: for every alpha in [{a_start}, {previous_hi}] and every 0 < t <= {t_bound}, "
          "the set {floor(t*alpha^n) : n >= 1} is complete.")
    return True


def floor_terms(t: Fraction, alpha: Fraction, count: int):
    """Exact floor(t*alpha^n) for n = 1..count."""
    return [floor_frac(t * alpha ** n) for n in range(1, count + 1)]


def self_test():
    failures = 0

    def expect(label, condition):
        nonlocal failures
        print(("PASS " if condition else "FAIL ") + label)
        failures += 0 if condition else 1

    # 1. A box containing a known incomplete pair must not be certified.
    #    (t, alpha) = (2, 33/20): alpha >= golden ratio and t >= 1, incomplete by
    #    van Doorn (arXiv:2602.23394, Prop. 4 / Cor. 1): s_1 = 3 > 0 + 1, so 1, 2 and then
    #    infinitely many further integers are missed. Checked numerically below too.
    ok, _ = prove_box(Fraction(33, 20) - Fraction(1, 10**6), Fraction(33, 20) + Fraction(1, 10**6),
                      Fraction(2) - Fraction(1, 10**6), Fraction(2) + Fraction(1, 10**6), max_depth=30)
    expect("known incomplete pair (2, 1.65) is rejected", not ok)
    terms = [s for s in floor_terms(Fraction(2), Fraction(33, 20), 40)]
    limit = 10**6
    sums = 1
    for s in sorted(set(terms)):
        if s < limit:
            sums |= sums << s
    sums &= (1 << limit) - 1
    missing_high = [k for k in range(limit // 2, limit) if not (sums >> k) & 1]
    expect("(2, 1.65): integers in [5e5, 1e6) are still missed (numerical)", len(missing_high) > 0)

    # 2. A box around the all-even witness must not be certified below its even depth.
    from even_witness import T_STAR, ALPHA_STAR, EVEN_DEPTH
    ok, _ = prove_box(ALPHA_STAR - Fraction(1, 10**30), ALPHA_STAR + Fraction(1, 10**30),
                      T_STAR - Fraction(1, 10**30), T_STAR + Fraction(1, 10**30), max_depth=30)
    expect(f"box around the all-even witness is rejected (depth cap 30 < {EVEN_DEPTH})", not ok)

    # 2b. A box around the incomplete Fact C pair (t_C, gamma) (all terms even) must be rejected.
    gamma_c = Fraction("1.534157744914266915435970076109375701883")
    t_c = Fraction("19.64143750841144510935780147370226106844")
    ok, _ = prove_box(gamma_c - Fraction(1, 10**35), gamma_c + Fraction(1, 10**35),
                      t_c - Fraction(1, 10**35), t_c + Fraction(1, 10**35), max_depth=30)
    expect("box around the incomplete Fact C pair (t_C, gamma) is rejected", not ok)

    # 3. Boxes outside the lemma's range are refused.
    ok, _ = prove_box(Fraction(5, 3), Fraction(17, 10), Fraction(1), Fraction(2))
    expect("alpha > 5/3 refused", not ok)

    # 4. A mutated certificate (gap in the alpha cover) is rejected.
    import tempfile, os
    fake = {"summary": {"claim": "fake"}, "boxes": [
        {"alpha_lo": "7/5", "alpha_hi": "141/100", "t_lo": str(Fraction(3) / Fraction(141, 100)), "t_hi": "3"},
        {"alpha_lo": "1411/1000", "alpha_hi": "71/50", "t_lo": str(Fraction(3) / Fraction(71, 50)), "t_hi": "3"}]}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        json.dump(fake, handle)
        fake_path = handle.name
    try:
        check_certificate(fake_path)
        rejected = False
    except AssertionError as error:
        print("   (rejected:", error, ")")
        rejected = True
    os.unlink(fake_path)
    expect("certificate with a gap in the alpha cover is rejected", rejected)

    # 5. Positive control: a small box inside the claim is certified, and random points
    #    inside it really have no missing integers in a high window (direct computation).
    ok, info = prove_box(Fraction(29, 20), Fraction(2901, 2000), Fraction(3) / Fraction(2901, 2000), Fraction(3))
    expect(f"positive control box alpha in [1.45, 1.4505], t in [3/alpha, 3] certified {info}", ok)
    rng = random.Random(349)
    all_good = True
    bound = 400000
    for _ in range(20):
        alpha = Fraction(21, 20) + Fraction(rng.randrange(479 * 10**4), 10**7)  # [1.05, 1.529)
        t = Fraction(rng.randrange(1, 3 * 10**6), 10**6)
        terms, n = set(), 1
        while True:
            value = floor_frac(t * alpha ** n)
            if value >= bound:
                break
            terms.add(value)
            n += 1
        sums = 1
        for s in sorted(terms):
            sums |= sums << s
        window = range(bound // 4, bound // 2)
        if any(not (sums >> k) & 1 for k in window):
            all_good = False
    expect("20 random rational pairs with 1.05 <= alpha < 1.529, t < 3 miss nothing in [1e5, 2e5)", all_good)
    print("self-test:", "ALL PASS" if failures == 0 else f"{failures} FAILURES")
    return failures == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        sys.exit(0 if self_test() else 1)
    sys.exit(0 if check_certificate(args.certificate) else 1)
