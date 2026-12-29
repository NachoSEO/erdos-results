# Erdős Problem #349: an explicit incomplete pair with base in (3/2, φ), and a public certificate for α ≤ 1.529, t ≤ 3

This package contains three things, in order of novelty:

* **C.** An explicit pair (t_C, γ) with 3/2 < γ < φ for which ⌊t_C γⁿ⌋ is not complete. It has a
  rigorous proof in exact rational arithmetic.
* **A.** The first public, reproducible certificate, checked by two independent programs, for
  the region α ≤ 1.529, t ≤ 3. The site's own write-up reports this region as certified.
* **B.** Two exact finite facts that show why certificates of this kind stop near α ≈ 1.5294.

## The problem and the conventions

For t, α > 0 let A(t, α) = { ⌊tαⁿ⌋ : n ≥ 1 }. Call it *complete* when every sufficiently large
integer is a sum of distinct elements of A(t, α). Erdős #349 asks for which (t, α) this holds.

Formal Conjectures (`ErdosProblems/349.lean`) defines
`IsGoodPair t α := IsAddComplete (range (fun n ↦ ⌊t * α ^ n⌋))`. There n starts at 0, and sums
run over the *set of values*, so a repeated value counts once. FC's set for (t, α) is
A(t/α, α), and it contains A(t, α).

FC PR [#8102](https://github.com/google-deepmind/formal-conjectures/pull/8102) (open, after
issue #6541) proposes changing the main question to indexed completeness, Graham's
convention: sums over distinct indices, starting at exponent 1.

* Everything in Result A is proved in **value-set semantics**. Completeness in that sense
  implies completeness in the indexed sense, because there are more indexed sums. So A holds
  under both readings and under both starting indices.
* Result C ("all terms even") gives incompleteness under every reading.

## Prior state

* Graham (1964, Acta Arith. 10) settled 0 < t < 1.
* W. van Doorn, [arXiv:2602.23394](https://arxiv.org/abs/2602.23394). The convention is n ≥ 1,
  with sums of distinct terms.
  * Prop. 5/6: entire completeness iff t < 3/α² (3/2 ≤ α < φ), and iff t < 2/α (1 < α < 3/2).
  * Prop. 4 and Cor. 1 settle α ≥ φ.
  * Prop. 8 is computer-assisted, with data at
    [Woett/Complete-sequences-data](https://github.com/Woett/Complete-sequences-data). It gives
    completeness for 1.3 < α ≤ 1.4 with t ≤ 3, 1.2 < α ≤ 1.3 with t ≤ 5, 1.1 < α ≤ 1.2 with
    t ≤ 10, and 1 < α ≤ 1.1 with t ≤ 50.
  * Prop. 9: complete for α ≤ 1 + 1/(⌈t⌉ + 2⌈√t⌉).
  * Lemma 5 is the run criterion.
* The site's own write-up,
  [erdosproblemaday.com/day/349-beatty-completeness](https://erdosproblemaday.com/day/349-beatty-completeness),
  Rounds 3 and 5, reports a GPT-5 Pro extension of Prop. 8: "117,805 leaf rectangles extending
  the α ≤ 1.4 frontier to α ≤ 1.529 for t ≤ 3", 1-indexed, "with an independent replay".
  Round 4/5 transfer it to the 0-indexed problem (t ≤ 3α). The write-up links a chat transcript.
  We could not find the rectangle data published.
* backlands420, [erdosproblemaday.com/submission/5crebm](https://erdosproblemaday.com/submission/5crebm),
  VERIFIED 2026-12-27. It proves completeness for 3/2 ≤ α ≤ 6117547573/4000000000 (≈ 1.5293869)
  and 0 < t ≤ 2α. Their runs above the endpoint did not finish.
* Open FC PRs:
  * #4478: t < 2 (0-indexed) on 1 < α < 3/2.
  * #4483: 21 single pairs.
  * #7572: 3/2 ≤ α < φ with 2 ≤ tα < 3.
  * #4485 and #7592: strips near α = 1.
* J. Geneson, [arXiv:2609.25107](https://arxiv.org/abs/2609.25107), refutes Graham's
  conjecture (complete for all t > 0, 1 < α < φ).
  * Prop. 11, after Dubickas: if γ is Pisot or Salem with P(1) = −q, q ≥ 3, there are
    arbitrarily large t with every ⌊tγⁿ⌋ even.
  * His only explicit base is a degree-18 Salem number in (6/5, 13/10).
  * The paper says its argument "does not compute a counterexample coefficient". It names no
    base in (3/2, φ).

## Result C (main new item): an explicit incomplete pair with 3/2 < γ < φ

Let γ = 1.5341577449… be the real root of P(x) = x⁵ − x³ − x² − x − 1. It is a Pisot number
(OEIS A293509, the sixth smallest), and P(1) = −3.

Let aₙ be the integers with a₀..a₄ = 1, 4, 4, 1, 4 and aₙ₊₅ = aₙ₊₃ + aₙ₊₂ + aₙ₊₁ + aₙ. Let

  η = (γ⁴ + 4γ³ + 3γ² − 4γ − 5) / (5γ⁴ − 3γ² − 2γ − 1) ≈ 0.9600733038,
  t_C = (2/3) η γ⁸ ≈ 19.6414375084.

**Theorem C.** For every n ≥ 1, ⌊t_C γⁿ⌋ = 2(aₙ₊₈ − 1)/3 is even (30, 46, 70, 108, 166, 256, …).
No odd integer is a sum of these numbers, so {⌊t_C γⁿ⌋ : n ≥ 1} is **not complete**.

In FC's 0-indexed form, ¬ `IsGoodPair (t_C·γ) γ`. Note that ⌊t_C⌋ = 19 is odd, so the shift by
γ is needed. The pair is also incomplete for the indexed reading of PR #8102.

*Proof.*

1. Since 1 + 1 + 1 + 1 ≡ 1 (mod 3), induction gives aₙ ≡ 1 (mod 3) for all n.
2. Expand the generating function Σ aₙxⁿ = R(x)/(1 − x² − x³ − x⁴ − x⁵) in partial fractions.
   This gives aₙ = Σᵢ cᵢγᵢⁿ over the five roots, with cᵢ = R*(γᵢ)/P′(γᵢ) and
   R*(x) = x⁴ + 4x³ + 3x² − 4x − 5. Then η is the coefficient of γ.
3. Write Eₘ = aₘ − ηγᵐ, the sum over the four conjugates. Then
   t_C γⁿ = 2(aₘ − 1)/3 + (2/3)(1 − Eₘ) with m = n + 8.
4. So the floor is the even integer 2(aₘ − 1)/3 whenever −1/2 < Eₘ ≤ 1.

`fact_c_rigorous.py` checks every remaining inequality in exact rational arithmetic:

* five disjoint root-inclusion disks of radius ≤ 10⁻¹⁰⁵, using the bound 5|P(z)|/|P′(z)|;
* the four conjugate disks lie inside |w| < 951/1000, so γ is Pisot and P is irreducible;
* γ lies in a rational interval of width 10⁻¹⁰⁵ inside (3/2, φ);
* Σ|cᵢ| ≤ 5.0543 over the conjugates, from exact bounds of R*/P′ on the disks. Hence
  |Eₘ| < 1/2 for m ≥ 47;
* −1/2 < Eₘ ≤ 1 for 9 ≤ m ≤ 220 by exact interval arithmetic (min −0.4660, max 0.8644);
* the floors for n ≤ 200, evaluated in exact intervals.

Its negative controls are: a non-≡1 initial vector is detected; t_C + 3/10 gives an odd floor;
⌊t_C⌋ is odd. ∎

`fact_c_numeric.py` is an independent high-precision cross-check (sympy CRootOf and mpmath).
It is not the proof.

*Relation to the literature.* This is Geneson's Prop. 11 route, after Dubickas, made explicit.
The base was not identified there, and no t was computed there. Credit for the method is theirs.

## Result A: a public certificate for 21/20 ≤ α ≤ 1529/1000, 0 < t ≤ 3

**Theorem A.** For every α with 21/20 ≤ α ≤ 1529/1000 and every t with 0 < t ≤ 3, the set
{⌊tαⁿ⌋ : n ≥ 1} is complete, in value-set semantics. For FC, `IsGoodPair t α` holds for all
21/20 ≤ α ≤ 1529/1000 and all 0 < t ≤ 3α.

**Corollary.** Complete, in value-set semantics, for all 1 < α ≤ 6117547573/4000000000 and all
0 < t ≤ 3. The three pieces are:

* α ≤ 8/7: van Doorn's Prop. 9. It covers 1 < α ≤ 8/7 for t ≤ 3. Its proof uses Lemma 7, which
  makes {v, …, v+2w} *values* of the sequence, and sums of distinct elements of that set; the
  run then propagates through the later *distinct* values. Since consecutive distinct values
  also satisfy u_{k+1} ≤ 2u_k, the proof is valid in value-set semantics. An independent
  referee checked this too.
* 21/20 ≤ α ≤ 1529/1000: Theorem A.
* 1.529 ≤ α ≤ 1.5293869: backlands420. There t ≥ 2 and α ≥ 3/2 force strictly increasing
  terms, so their sequence and set readings agree.

**What is and is not new here.** The region of Theorem A for α ≤ 1.4 is van Doorn's Prop. 8,
in indexed semantics. The site's write-up already reports α ≤ 1.529, t ≤ 3 as certified by a
GPT-5 Pro rectangle tiling. We do **not** claim the region is new. What we add:

* a public, reproducible certificate, rerunnable in seconds;
* two independently written checkers: fixed-point with outward rounding, and exact Fractions;
* a negative-control self-test;
* the value-set semantics of FC's `IsGoodPair`, which is stronger than the indexed one.

### Proof of Theorem A

Write sₙ = ⌊tαⁿ⌋, xₙ = tαⁿ, and let P(S) be the subset sums of a finite set S.

**Lemma 1 (smaller t).** If A(t′, α) is complete for every t′ ∈ [T/α, T], then A(t, α) is
complete for every 0 < t ≤ T.

*Proof.* Take the largest m ≥ 0 with tαᵐ ≤ T. Then tαᵐ > T/α, and
A(tαᵐ, α) ⊆ A(t, α). ∎

Since T/α ≥ T/α₁ for α ≤ α₁, an α-box [α₀, α₁] needs only t ∈ [T/α₁, T].

**Lemma 2 (value-set variant of van Doorn's Lemma 5).** Let 1 < α ≤ 5/3, and suppose some
j ≥ 1 has:

* (i) sⱼ ≥ 1/(α − 1);
* (ii) sⱼ₊₁ ≥ 2;
* (iii) P({s₁, …, sⱼ}), the subset sums of the *set* of values, contains [X, X + L) with
  L ≥ sⱼ₊₁.

Then every integer ≥ X is a sum of distinct elements of A(t, α).

*Proof.*

1. By (i), xᵢ₊₁ ≥ xᵢ + 1 for i ≥ j. So sⱼ < sⱼ₊₁ < … are new, distinct values, larger than
   s₁..sⱼ.
2. By (ii), for i ≥ j + 1 we have sᵢ ≥ 2 ≥ (α − 1)/(2 − α). So sᵢ₊₁ < α(sᵢ + 1) ≤ 2sᵢ + 1,
   that is, sᵢ₊₁ ≤ 2sᵢ.
3. Adding the new value sᵢ₊₁ to a run of length Lᵢ ≥ sᵢ₊₁ gives a run of length
   Lᵢ + sᵢ₊₁ ≥ 2sᵢ₊₁ ≥ sᵢ₊₂. Repeat. ∎

Van Doorn's Lemma 5 is the same criterion for sequences (t ≥ 1, α < φ). Here (i) replaces
t ≥ 1, makes the later terms new values, and so allows set semantics.

**Lemma 3 (enclosures).** On a box α ∈ [p, q], t ∈ [t₀, t₁], every (t, α) with prefix
(k₁, …, kⱼ) satisfies:

* x₁ ∈ [t₀p, t₁q];
* xᵢ₊₁ = αxᵢ ∈ [p·max(loᵢ, kᵢ), q·min(hiᵢ, kᵢ + 1)].

Rounding the endpoints outward keeps the enclosure valid.

**The certificate.** `certify.py` uses 958 boxes α ∈ [21/20 + i/2000, 21/20 + (i+1)/2000],
with t ∈ [3/α₁, 3]. For each box it walks the tree of integer prefixes:

* Each node enumerates every k with ⌊lo⌋ ≤ k ≤ ⌊hi⌋ for the next term. This is a superset of
  the values that actually occur.
* Arithmetic is fixed point with 2⁻⁶⁴ resolution, rounded outward.
* If α-uncertainty would spread the next term by more than 1/2, the node's α-interval is
  bisected and recomputed from the prefix.
* A node is a leaf when Lemma 2 holds for every pair consistent with it:
  * kⱼ ≥ ⌈1/(α₀ − 1)⌉;
  * ⌊lo⌋ ≥ 2 for the next term;
  * a run of length ≥ ⌊hi⌋ of the next term appears in the subset sums of the distinct values
    among k₁..kⱼ (kept as a bitset).
* The depth and bitset-size caps only limit work. Hitting one fails the box.

All 958 boxes are certified: 292,348 nodes, 116,074 leaves, deepest leaf at prefix length 40,
about 1 s. Lemma 1 then extends the result to every t ∈ (0, 3].

## Fact B (exact, finite): why the strips stop near 1.5294

Two rational pairs have ⌊tαⁿ⌋ even for every n = 1..120:

* W1 ≈ (2.9703328612, 1.5294415679). It lies 5.5·10⁻⁵ above backlands420's endpoint, with
  t < 3.
* W2 ≈ (2.8902773389, 1.5370193003).

The exact decimals are in `even_witness.py`. All subset sums of the first 120 terms of these
pairs are even. So no run-criterion certificate can cover a box containing W1 or W2 with fewer
than 121 terms. That explains why the t ≤ 3 strips stop just below 1.5294. We do **not** claim
W1 or W2 is incomplete.

## How to check

Requirements: Python ≥ 3.9. The standard library is enough for certify.py, verify.py and
even_witness.py. sympy and mpmath are needed for fact_c_*.py and search_even_cells.py. Tested
with Python 3.12.6, sympy 1.14.0, mpmath 1.3.0 on an Apple M4.

```
PY=/path/to/python-with-sympy-and-mpmath ./run_all.sh     # everything, about 2.5 CPU-minutes
$PY fact_c_rigorous.py                                     # Theorem C, exact; ends "FACT C VERIFIED" ... PASS
python3 certify.py --alpha-lo 21/20 --alpha-hi 1529/1000 --t-bound 3 --boxes 958 --out data/strip_1.05_1.529_T3.json
python3 verify.py data/strip_1.05_1.529_T3.json            # independent re-proof, ends "PROVEN: ..."
python3 verify.py --self-test                               # negative controls, ends "ALL PASS"
python3 even_witness.py                                     # Fact B
```

`verify.py` was written separately from `certify.py`:

* it uses exact `Fraction` arithmetic with no rounding;
* it searches breadth-first;
* it has its own splitting rule, θ = 1/3;
* it has a different longest-run test;
* it first checks that the JSON boxes tile the α-range with no gap, and that each t-range
  contains [3/α₁, 3]. Then it re-proves each box.

Its `--self-test` controls:

* a box around (2, 1.65), incomplete by van Doorn Prop. 4, is rejected, and integers in
  [5·10⁵, 10⁶) are still missing there;
* a box around W1 is rejected;
* a box around the Fact C pair is rejected;
* α > 5/3 is refused;
* a certificate with a gap in the α-cover is rejected;
* a positive control box is certified, and 20 random rational pairs with 1.05 ≤ α < 1.529,
  t < 3 miss no integer in [10⁵, 2·10⁵) (direct subset sums).

## Scope: what is not claimed

* That the region of Theorem A is new. See "What is and is not new" above.
* Anything for t > 3. With t ≤ 4 the search meets even prefixes of more than 36 terms near
  α ≈ 1.4343 and 1.483–1.486.
* That W1 or W2 is incomplete.
* Anything about small t at γ = 1.5341577. Completeness for t ≤ 3 there is open.
* There is no Lean formalisation.

## Files

* `fact_c_rigorous.py`: the proof of Theorem C, exact.
* `fact_c_numeric.py`: numerical cross-check of Theorem C.
* `certify.py`: the certifier; writes `data/strip_1.05_1.529_T3.json`.
* `verify.py`: the independent exact re-prover, with `--self-test`.
* `even_witness.py`: Fact B.
* `search_even_cells.py`: how W1 and W2 were found. It is not part of any proof.
* `run_all.sh`: runs everything; `data/` holds the certificate and the verifier log.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the
code, ran it and wrote the text.

The exact-arithmetic proof script for Theorem C (`fact_c_rigorous.py`) was first written by an
independent Claude referee subagent during a blind review of this package, and adapted here.
The same review supplied the pointers to the site's write-up, to FC PR #8102 and to the
value-set reading of Prop. 9.

The methods are van Doorn's (Lemma 5 and the prefix tree), and Geneson's and Dubickas's
(Theorem C).

License: MIT (see LICENSE).
