#!/usr/bin/env python3
"""
Exact check of the 'all-even prefix' witnesses (finite statements, exact rational arithmetic).

For each rational pair (t, alpha) below, floor(t * alpha^n) is even for every n = 1..EVEN_DEPTH.
Consequence: every subset sum of the first EVEN_DEPTH terms is even, so it contains no two
consecutive integers, and no prefix certificate built on the run criterion (van Doorn's Lemma 5,
the one used in certify.py / verify.py and in backlands420's strip) can cover a box containing
such a pair with prefix depth <= EVEN_DEPTH. The pairs were located by a polygon-clipping search
(search_even_cells.py) and are given here as decimal fractions.

This file proves nothing about the infinite sequences; it does NOT claim these pairs are incomplete.
"""
from fractions import Fraction

EVEN_DEPTH = 120

WITNESSES = {
    # just above the end of the certified strips for t <= 3 (backlands420 stops at 1.5293868...)
    "W1": (Fraction("2.970332861226319971367135047838104977896452882907571796627606711520560673541546"),
           Fraction("1.529441567854462704092669869421232093664945171879926811910107760826999748722117")),
    # a second, unrelated location
    "W2": (Fraction("2.890277338923398182746495274109838056103043350019570964992940421003872068266256"),
           Fraction("1.537019300304776810202419953390904698965363420673154503548459392194705870786757")),
}

T_STAR, ALPHA_STAR = WITNESSES["W1"]


def floor_terms(t: Fraction, alpha: Fraction, count: int):
    terms, power = [], Fraction(1)
    for _ in range(count):
        power *= alpha
        value = t * power
        terms.append(value.numerator // value.denominator)
    return terms


def check(name, t, alpha, depth=EVEN_DEPTH):
    terms = floor_terms(t, alpha, depth)
    all_even = all(term % 2 == 0 for term in terms)
    first_odd = next((n for n, term in enumerate(floor_terms(t, alpha, depth + 200), 1) if term % 2), None)
    print(f"{name}: t = {float(t):.15f}, alpha = {float(alpha):.15f}, t <= 3: {t <= 3}")
    print(f"   floor(t*alpha^n) even for all n = 1..{depth}: {all_even}; first odd index up to {depth + 200}: {first_odd}")
    print(f"   first terms {terms[:10]} ... term {depth} = {terms[-1]}")
    return all_even


if __name__ == "__main__":
    results = [check(name, t, alpha) for name, (t, alpha) in WITNESSES.items()]
    # negative control: perturbing alpha by 1e-20 breaks the even pattern well before depth 120
    t, alpha = WITNESSES["W1"]
    perturbed = floor_terms(t, alpha + Fraction(1, 10**20), EVEN_DEPTH)
    broken = any(term % 2 for term in perturbed)
    print("negative control (alpha + 1e-20 is not all-even to depth 120):", broken)
    raise SystemExit(0 if all(results) and broken else 1)
