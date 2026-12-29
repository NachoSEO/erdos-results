#!/usr/bin/env python3
"""
Certifier for Erdos Problem #349 (completeness of floor(t*alpha^n), n >= 1).

Claim checked: for every alpha in [A_LO, A_HI] and every 0 < t <= T, the set
{ floor(t*alpha^n) : n >= 1 } is complete (every sufficiently large integer is a
sum of distinct elements of the set).

Method (see README.md for the proofs):
  * Reduction: it suffices to treat t in [T/alpha_hi, T] for each alpha-box.
  * For a box [a0,a1] x [t0,t1] we walk the tree of integer prefixes
    (s_1,...,s_j) that can occur, keeping a rigorous enclosure [lo,hi] of
    x_j = t*alpha^j (fixed point with 2^-PREC resolution, outward rounding).
  * A node is a certified leaf when
        s_j >= 1/(a0-1)              (all later terms strictly increase),
        min possible s_{j+1} >= 2    (with alpha <= 5/3: s_{i+1} <= 2 s_i after),
        the subset sums of the distinct values s_1..s_j contain a run of
        consecutive integers of length >= max possible s_{j+1}.
    Then the run propagates forever (Lemma 2 of README) and the set is complete.
  * When the alpha-uncertainty would make x_j spread by more than THETA, the
    alpha-interval of the node is bisected and the enclosure recomputed exactly
    from the prefix.
Any node that reaches depth MAX_DEPTH, or whose subset-sum bitset would exceed MAX_SUM_BITS,
without certification makes the box fail (the caps only bound the work; they play no role in
soundness).
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction
from multiprocessing import Pool

PREC = 64  # fixed-point fractional bits
MAX_SUM_BITS = 1 << 26  # safety cap on the subset-sum bitset (memory), a failure if exceeded


def floor_fixed(value: Fraction) -> int:
    return (value.numerator << PREC) // value.denominator


def ceil_fixed(value: Fraction) -> int:
    return -((-(value.numerator << PREC)) // value.denominator)


def has_run_of_length(bitset: int, length: int) -> bool:
    """True iff bitset has `length` consecutive 1-bits somewhere."""
    if length <= 0:
        return True
    eroded, covered = bitset, 1
    while covered * 2 <= length:
        eroded &= eroded >> covered
        covered *= 2
    if length > covered:
        eroded &= eroded >> (length - covered)
    return eroded != 0


def enclosure_after_prefix(prefix, alpha_lo_fx, alpha_hi_fx, t_lo_fx, t_hi_fx):
    """Rigorous enclosure (fixed point) of x_{len(prefix)+1}, or None if empty."""
    low = (t_lo_fx * alpha_lo_fx) >> PREC
    high = -((-t_hi_fx * alpha_hi_fx) >> PREC)
    for term in prefix:
        low = max(low, term << PREC)
        high = min(high, (term + 1) << PREC)
        if low > high:
            return None
        low = (low * alpha_lo_fx) >> PREC
        high = -((-high * alpha_hi_fx) >> PREC)
    return low, high


def certify_box(alpha_lo: Fraction, alpha_hi: Fraction, t_lo: Fraction, t_hi: Fraction,
                max_depth: int = 160, theta: Fraction = Fraction(1, 2)):
    assert 1 < alpha_lo < alpha_hi <= Fraction(5, 3) and 0 < t_lo < t_hi
    a_lo_fx, a_hi_fx = floor_fixed(alpha_lo), ceil_fixed(alpha_hi)
    t_lo_fx, t_hi_fx = floor_fixed(t_lo), ceil_fixed(t_hi)
    theta_fx = floor_fixed(theta)
    increase_threshold = math.ceil(1 / (alpha_lo - 1))  # s_j >= 1/(alpha-1)
    stats = {"nodes": 0, "leaves": 0, "alpha_splits": 0, "max_leaf_depth": 0}
    first = enclosure_after_prefix((), a_lo_fx, a_hi_fx, t_lo_fx, t_hi_fx)
    stack = [((), a_lo_fx, a_hi_fx, first[0], first[1], 1, -1)]
    while stack:
        prefix, p_fx, q_fx, low, high, sums_bits, last_term = stack.pop()
        depth = len(prefix) + 1  # index j of the term being chosen
        if (high >> PREC) * (q_fx - p_fx) > theta_fx and q_fx - p_fx > 1:
            mid = (p_fx + q_fx) // 2
            stats["alpha_splits"] += 1
            for sub_lo, sub_hi in ((p_fx, mid), (mid, q_fx)):
                enc = enclosure_after_prefix(prefix, sub_lo, sub_hi, t_lo_fx, t_hi_fx)
                if enc is not None:
                    stack.append((prefix, sub_lo, sub_hi, enc[0], enc[1], sums_bits, last_term))
            continue
        for term in range(low >> PREC, (high >> PREC) + 1):
            stats["nodes"] += 1
            term_low = max(low, term << PREC)
            term_high = min(high, (term + 1) << PREC)
            if term_low > term_high:
                continue
            new_bits = sums_bits if term == last_term else sums_bits | (sums_bits << term)
            next_low = (term_low * p_fx) >> PREC
            next_high = -((-term_high * q_fx) >> PREC)
            next_min, next_max = next_low >> PREC, next_high >> PREC
            if (term >= increase_threshold and next_min >= 2
                    and has_run_of_length(new_bits, next_max)):
                stats["leaves"] += 1
                stats["max_leaf_depth"] = max(stats["max_leaf_depth"], depth)
                continue
            if depth + 1 > max_depth or new_bits.bit_length() > MAX_SUM_BITS:
                stats["failed_prefix"] = list(prefix) + [term]
                stats["failed_alpha"] = [p_fx / 2 ** PREC, q_fx / 2 ** PREC]
                return False, stats
            stack.append((prefix + (term,), p_fx, q_fx, next_low, next_high, new_bits, term))
    return True, stats


def run_top_box(job):
    alpha_lo, alpha_hi, t_bound, max_depth = job
    started = time.time()
    ok, stats = certify_box(alpha_lo, alpha_hi, t_bound / alpha_hi, t_bound, max_depth)
    stats["seconds"] = round(time.time() - started, 3)
    return {"alpha_lo": str(alpha_lo), "alpha_hi": str(alpha_hi), "t_lo": str(t_bound / alpha_hi),
            "t_hi": str(t_bound), "ok": ok, **stats}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--alpha-lo", default="7/5")
    parser.add_argument("--alpha-hi", default="3/2")
    parser.add_argument("--t-bound", default="3")
    parser.add_argument("--boxes", type=int, default=100, help="number of top-level alpha boxes")
    parser.add_argument("--max-depth", type=int, default=160)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()
    alpha_lo, alpha_hi = Fraction(args.alpha_lo), Fraction(args.alpha_hi)
    t_bound = Fraction(args.t_bound)
    width = (alpha_hi - alpha_lo) / args.boxes
    jobs = [(alpha_lo + i * width, alpha_lo + (i + 1) * width, t_bound, args.max_depth)
            for i in range(args.boxes)]
    started = time.time()
    with Pool(args.workers) as pool:
        results = pool.map(run_top_box, jobs, chunksize=1)
    all_ok = all(r["ok"] for r in results)
    summary = {
        "claim": f"alpha in [{alpha_lo}, {alpha_hi}], 0 < t <= {t_bound}",
        "all_boxes_certified": all_ok,
        "boxes": len(results),
        "total_nodes": sum(r["nodes"] for r in results),
        "total_leaves": sum(r["leaves"] for r in results),
        "max_leaf_depth": max(r["max_leaf_depth"] for r in results),
        "precision_bits": PREC,
        "max_depth": args.max_depth,
        "max_sum_bits": MAX_SUM_BITS,
        "wall_seconds": round(time.time() - started, 1),
        "failed_boxes": [r for r in results if not r["ok"]],
    }
    print(json.dumps(summary, indent=1))
    if args.out:
        with open(args.out, "w") as handle:
            json.dump({"summary": summary, "boxes": results}, handle, indent=1)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
