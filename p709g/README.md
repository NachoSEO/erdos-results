# Erdős Problem #709: explicit lower bounds for f(n) valid for every n

This package proves, with explicit constants, that

- for **every** t ≥ 1, f(n) ≥ t + 1 for all n ≥ N(t), where N(t) = 4·3·5·7⋯p_{m(t)} is given by a
  formula (Corollary 2), and N(t) ≤ t^{8 log log t} for t ≥ 46 (Corollary 4);
- **f(n) > exp(0.3465 · log n / log log n) for every integer n ≥ 420** (Corollary 3).

It also tabulates thresholds for f(n) ≥ 11, 12, …, 81, e.g. f(n) ≥ 11 for n ≥ 138 600,
f(n) ≥ 14 for n ≥ 720 720, f(n) ≥ 21 for n ≥ 30 630 600 and f(n) ≥ 81 for n ≥ 12 033 629 407 800.
The order exp(c·log n/log log n) is the best known; it was known only asymptotically, with o(1) terms.
As far as we found, this is the first explicit bound of that order. Its thresholds are far below those
implied by Star Fleet Math's explicit, Lean-verified bound, which has order log n/log log n (there
f(n) ≥ 11 needs n ≥ 12^11 ≈ 7.4·10^11). The order of magnitude of f(n), which Problem #709 asks for,
stays open.

Full proofs: [`PROOF.md`](PROOF.md).

## Statement

For a set A of n distinct integers ≥ 2 with maximum M, ask whether every block of cM consecutive
integers contains distinct multiples x_a of the a ∈ A (a | x_a, all x_a distinct). f(n) is the least
admissible c. Erdős asked for good bounds for f(n), or an asymptotic formula.

There are two readings:

- **Real reading**: the main Formal Conjectures definition, `f n = sInf {c : ℝ | IsAdmissible n c}`
  (`FormalConjectures/ErdosProblems/709.lean`, statement `erdos_709`, `research open`).
- **Integer reading**: c ranges over the positive integers (the `Works` / `IsOptimal` API of the same
  file).

All bounds here hold in both readings.

## Prior state (31 December 2026)

Lower bounds that hold for all n, or for all n beyond an explicit point:

- Erdős–Surányi (1959): (log n)^c ≪ f(n), constant not explicit (FC `erdos_709.variants.ersu_lower`).
- van Doorn (Integers 26 (2026) #A7, arXiv:2601.16972) for #711, transferred: log n/log log n ≪ f(n)
  (FC `van_doorn_lower`). dumbjack/erdos-709-lower-bounds-lean formalises this in Lean as
  f(n) ≥ (512·e^{400})^{-1}·log n/log log n "for all sufficiently large n".
- Star Fleet Math, #709 bundle accepted 14 Jul 2026 (https://www.starfleetmath.com/; cited in §3.4 of
  the site's #709 report). Lean 4 + Mathlib, integer reading (`ScaleWorks n c`, c ∈ ℕ). We read its
  Lean files and did not run them. `grid_threshold_scaleLowerBound`: f(n) ≥ c + 1 whenever
  (c + 2)^{c+1} ≤ n, for every c ≥ 1. The headline `binary_log_scaleLowerBound`:
  f(n) ≥ ⌊L/(⌊log₂(L + 1)⌋ + 1)⌋ with L = ⌊log₂ n⌋, whenever the right side is ≥ 2 (its README writes
  log₂n/(log₂(log₂n + 1) + 1) ≤ f(n)). Both are explicit for all n and of order log n/log log n. The
  thresholds they give are f(n) ≥ 11 for n ≥ 12^11 ≈ 7.4·10^11, f(n) ≥ 22 for n ≥ 23^22 ≈ 9.1·10^29
  and f(n) ≥ 81 for n ≥ 82^81 ≈ 1.0·10^155. In general f(n) ≥ t + 1 needs n ≥ (t + 2)^{t+1} there.
  (The binary-log form alone needs n ≥ 2^77 ≈ 1.5·10^23 for f(n) ≥ 11.)
- Kominers (arXiv:2607.10431) for #711, transferred: (1/e − o(1))·log n (the site's report on #709).
- Chen–Korsky (arXiv:2607.26450v2, Thm. 1.3) for #711, transferred via F(n) ≤ n·f(n−1) + 1 (as in
  La5u/erdos-709): f(n) ≥ exp(((log 2)/2 − o(1))·log n/log log n). Their §5 adapts the
  quadratic-residue construction of Green–Ruzsa (arXiv:1712.02108, §5); constants are not explicit.
- A. Henriksson, "An exact formula for the interval constants in Erdős problem 709", Zenodo concept
  DOI 10.5281/zenodo.24964305. It was first posted 8 Dec 2026 (v1, §8) and revised 29/30 Dec (v2,
  25776147, §6). It is not reviewed, and he has no #709 submission on the site. Both versions use the
  same Green–Ruzsa construction directly for #709, and both are asymptotic only: o(1), "for large u",
  and Mertens' estimate with an unspecified constant.
- Explicit finite thresholds: f(n) ≥ 3 for n ≥ 6 (van Doorn–Li–Tang, arXiv:2603.28636). f(n) ≥ 4, 5,
  6, 7, 8 for n ≥ 17, 54, 190, 844, 3654 (J. Beltran, submission 5vnp72, VERIFIED). **f(n) ≥ 6, 7, 8,
  9, 10 for n ≥ 177, 741, 2886, 9408, 25911 (our earlier submission fm4uy7, submitted 30 Dec 2026, not
  yet reviewed; NachoSEO/erdos-results commit db36405).** Until fm4uy7 is reviewed, Beltran's verified
  thresholds 190, 844, 3654 for f ≥ 6, 7, 8 stand.
- Ranbaixin/lean-e709-a9790746 (24 Dec 2026): a Lean-verified, explicit finite cyclic criterion. It
  uses projection sums over ℤ/Qℤ, binary rounding and a CRT embedding with pairwise coprime moduli:
  two explicit inequalities in (Q, D, F, d, h, k, n) give f(n) ≥ k. It differs from this package in
  kind. It is a criterion to be checked one instance at a time, its README states that no asymptotic
  order follows, and it gives no family for every t and no closed form.
- Exact small values: f(n) = 3 for 6 ≤ n ≤ 16 (Fuentes n3ne63, Martini ajha63); f(1..9) and f(n, k)
  for k ≤ ⌈√(8n)⌉ (Henriksson, same preprint).
- Upper bounds (not touched): n^{1/3+o(1)} (L. Shin, La5u/erdos-709; Koch, Zenodo 25695166),
  7⌈n^{3/7}⌉ (site report).

As far as we found, the best known order exp(c·log n/log log n) had no explicit version. The explicit
bounds valid for all large n (Star Fleet Math's and dumbjack's, both formalised in Lean) have order
log n/log log n. (We did not read Erdős–Surányi's 1959 paper itself.)

## Result

**Lemma 1 (not ours).** A deficient configuration of depth t with N progressions gives f(n) ≥ t + 1 for
all n ≥ N. (A configuration is a list of pairs (β_i, δ_i) with distinct steps δ_i; its layers are
Y_j = {β_i + jδ_i}, 0 ≤ j < t; it is deficient if Σ_j |Y_j| < N. Green–Ruzsa Prop. 4.1; Beltran 5vnp72
Lemma 1; restated with proof in PROOF.md.)

**Theorem 1 (centred quadratic-residue configurations).** Let Q ≥ 1, 0 ≤ λ < t, and
β_d = ((d² + λd) mod Q) − λd for 0 ≤ d < Q. Let I_Q(j) be the number of residues of d² + jd mod Q.
Then layer j of the Q progressions (β_d, d) has at most (|j − λ| + 1)·I_Q(j) points. So if
S(Q, t, λ) = Σ_{j<t}(|j − λ| + 1)·I_Q(j) < Q, then f(n) ≥ t + 1 for every n ≥ Q.

I_Q(j) is multiplicative over coprime factors of Q, equals (p+1)/2 for an odd prime p and 2 for Q = 4.

**Corollary 2 (a formula for every t).** Let Q_m = 4·3·5⋯p_m and
C_m = 2·Π_{3 ≤ p ≤ p_m} 2p/(p+1). If ⌊t(t+4)/4⌋ < C_m, then f(n) ≥ t + 1 for all n ≥ Q_m. In particular
f(n) ≥ 2√(C_m + 1) − 2 for all n ≥ Q_m.

| n ≥ | 420 | 4 620 | 60 060 | 1 021 020 | 19 399 380 | 446 185 740 | 12 939 386 460 |
|---|---|---|---|---|---|---|---|
| f(n) ≥ | 5 | 7 | 10 | 14 | 19 | 27 | 38 |

**Corollary 3 (closed form).** f(n) > exp(0.3465·log n/log log n) for every integer n ≥ 420.
(The asymptotic constant of the method, and of Chen–Korsky, is (log 2)/2 = 0.346574. A finite part,
every m ≥ 4 with p_{m+1} < 10^7, is checked by computer; the tail uses explicit prime bounds.)

**Corollary 4.** For every t ≥ 46, f(n) ≥ t + 1 for all n ≥ t^{8 log log t}. (Star Fleet Math's explicit
bound needs n ≥ (t + 2)^{t+1} for the same conclusion.)

**Table (Theorem 1 with optimised moduli, `data/table.txt`, t = 1..80).** Each row is certified by the
exact integer inequality S(Q, t, λ) < Q. Selected rows (thresholds for f ≥ 3..10 are weaker than the
known ones and are listed only for completeness):

| f(n) ≥ | for all n ≥ | Q |
|---|---|---|
| 11 | 138 600 | 2³·3²·5²·7·11 |
| 12 | 180 180 | 2²·3²·5·7·11·13 |
| 13 | 360 360 | 2³·3²·5·7·11·13 |
| 14 | 720 720 | 2⁴·3²·5·7·11·13 |
| 15 | 1 556 100 | 2²·3²·5²·7·13·19 |
| 16 | 2 356 200 | 2³·3²·5²·7·11·17 |
| 17 | 3 063 060 | 2²·3²·5·7·11·13·17 |
| 18 | 6 126 120 | 2³·3²·5·7·11·13·17 |
| 19 | 10 581 480 | 2³·3²·5·7·13·17·19 |
| 20 | 12 252 240 | 2⁴·3²·5·7·11·13·17 |
| 21, 22 | 30 630 600 | 2³·3²·5²·7·11·13·17 |
| 31 | 949 548 600 | 2³·3²·5²·7·11·13·17·31 |
| 39 | 5 354 228 880 | 2⁴·3²·5·7·11·13·17·19·23 |
| 49 | 77 636 318 760 | 2³·3²·5·7·11·13·17·19·23·29 |
| 59 | 388 181 593 800 | 2³·3²·5²·7·11·13·17·19·23·29 |
| 69 | 2 406 725 881 560 | 2³·3²·5·7·11·13·17·19·23·29·31 |
| 81 | 12 033 629 407 800 | 2³·3²·5²·7·11·13·17·19·23·29·31 |

For comparison, Star Fleet Math's explicit bound gives f(n) ≥ 11 only for n ≥ 12^11 ≈ 7.4·10^11,
f(n) ≥ 22 for n ≥ 23^22 ≈ 9.1·10^29 and f(n) ≥ 81 for n ≥ 82^81 ≈ 1.0·10^155.

For f ≥ 3..10 the table gives 18, 72, 360, 1008, 2520, 5040, 13 860, 42 840. The search-based thresholds
are better there: 6 (van Doorn–Li–Tang), 17, 54, 190, 844, 3654 (Beltran, verified) and 177, 741,
2886, 9408, 25 911 (fm4uy7, not yet reviewed).

## Method

The construction is Green and Ruzsa's quadratic-residue compression: modulo each odd prime p,
d² + jd = (d + j/2)² − j²/4 takes only (p+1)/2 values, so modulo a product Q of many small primes every
layer lies in few residue classes. The integer points of layer j wrap around ℤ/Q at most |j − λ| + 1
times when the starts are centred at layer λ. As in Green–Ruzsa §5, every residue d ∈ [0, Q) is a step,
so N = Q. (In Chen–Korsky the steps are the prime moduli p ∈ [v, v + D) ⊂ [n/2, n), with Q = o(D). In
Henriksson the steps are the primes d ∈ (Q/2, Q) and the moduli are M + d, so there are about
Q/(2 log Q) steps.) Two explicit refinements matter for the numbers: centring halves the wrap factor,
and prime powers such as 4, 8, 9, 25 enter the modulus (4 contributes a factor 2 for every j).
The closed forms use explicit prime bounds (Rosser–Schoenfeld 1962 for π(x); Broadbent–Kadiri–Lumley–
Ng–Wilk 2021 for θ(x)) and a finite computation for p < 10^7. The moduli in the table were found by a
small branch-and-bound search (`src/search_moduli.py`); the search is not part of any proof.

## How to check

```
./run_all.sh     # Python 3.8+ standard library and a C compiler
```

It takes about 20 s of CPU time on an Apple M4. Wall-clock time is 20 s to a few minutes, depending on
the machine and its load (one niced run took more than 3 minutes).

1. `src/gr709.py check-table data/table.txt`: self-test (I_p = (p+1)/2, I_4 = 2, multiplicativity, the
   formula for W(t), two negative controls), then the exact certificate S(Q, t, λ) < Q for all 80 rows.
2. `src/gr709.py primorial 12`: the rows of Corollary 2.
3. `src/verify_independent.py`: written separately. Builds the configurations explicitly for every row
   with Q ≤ 200 000, checks distinct steps, the wrap and residue bounds layer by layer, and deficiency
   with Python sets. Five negative controls must be rejected (one layer too many, a repeated step,
   uncentred starts, starts β_d = d, a prime modulus).
4. `src/layers.c`: exact layer counts for every row with Q ≤ 3.1·10^7 (t ≤ 21); each count must be
   below Q and below the Theorem 1 bound. The exact counts are 0–7.4 % below the bound: equal to it for
   Q = 3 and 18, and 1.7–7.4 % below it for t ≥ 3.
5. `src/lemma1_instance.py`: end-to-end CRT instances for Q = 18, 72, 360 (t = 2, 3, 4), with no appeal
   to Lemma 1. It builds Q pairwise coprime moduli and a block of at least t·max consecutive integers
   holding only 16, 60, 311 distinct multiples.
6. `src/closed_form.py`: the finite part of Corollary 3 (664 575 intervals, smallest margin 0.0748), the
   constants of the analytic tail and the numeric step of Corollary 4.
7. SHA-256 checksums.

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (5je35h) marked it **VERIFIED, as a partial result**,
after a second, slower reading. It worked through Lemma 1, Theorem 1 and Corollaries 2 to 4 line by line
and found no gap. Its own code, written separately, confirms:
- all 80 table rows;
- the direct layer counts for every row with Q up to 3.1·10^7;
- the 664,575 finite cases of Corollary 3 (smallest margin 0.0748, at m = 4);
- the tail constants.

It checked that Chen–Korsky's Theorem 1.3 and §6 of Henriksson's revised preprint are asymptotic only.
So, as far as its search went, this is the first explicit bound of that order, though it cannot rule
out one it did not find. It did not check the two Rosser–Schoenfeld bounds against the 1962 paper, and
asked for their inequality numbers. We have not yet been able to check the numbering against the
original either. Both bounds are stated in its Corollary 1: the lower for x ≥ 17, the upper for x > 1.
Review: https://erdosproblemaday.com/submission/5je35h

## Independent review

A blind Claude referee, which had not written the package, checked it before submission. It
re-derived the use of Lemma 1, Theorem 1 and I_Q (including I_4 = 2, and it checked I_8, I_16 and
I_32), Corollaries 2–4 and the BKLNW quote. It recomputed all 80 table rows exactly with its own code.
It checked the Q = 18, 72 and 360 constructions directly against the definition of f(n) by maximum
bipartite matching, without Lemma 1 (for Q = 360 the maximum matching is 300 < 360), with a positive
control. It reproduced the finite part of Corollary 3 (664 575 intervals, minimum margin 0.07483). It
corrected the prior-art wording (Star Fleet Math, the date of Henriksson's v1, the steps in Green–Ruzsa
§5, Ranbaixin), and those corrections are in this version. Its verdict was "holds with fixes"; the
fixes are applied here. It is an AI check, not a human one.

## Scope

- **Proved by hand, given Lemma 1:** Theorem 1 and Corollary 2 (for every t and every m).
- **Proved with a finite computation:** Corollary 3 (finite part for p_{m+1} < 10^7, analytic tail
  beyond) and Corollary 4 (from Corollary 3).
- **Certified by exact integer arithmetic:** the 80 table rows (each a Theorem 1 instance).
- **Computed only:** exact layer counts (check 4), and the remark in PROOF.md §5 that
  f(n) > exp(((log 2)/2)·log n/log log n) for all n with 420 ≤ n < 2·Π_{p<10^7} p.
- **Not claimed:** the asymptotic order or constant (known: Chen–Korsky, Henriksson); optimality of any
  threshold; anything for f ≤ 10 beyond what Beltran and fm4uy7 already give; and every residue as a
  step, which is already in Green–Ruzsa §5.

## Files

- `PROOF.md`: Lemma 1, Theorem 1, Corollaries 2–4 with proofs.
- `data/table.txt`: t, bound t + 1, Q, factorisation, λ.
- `src/gr709.py` (library, certificate checker), `src/verify_independent.py`, `src/layers.c`,
  `src/lemma1_instance.py`, `src/closed_form.py`, `src/search_moduli.py` (search only; uses sympy).
- `run_all.sh`, `SHA256SUMS`, `LICENSE`.

## Credits

Green and Ruzsa for the construction and the embedding; Chen–Korsky and Henriksson for the asymptotic
use of it on #711 and #709; La5u, van Doorn–Li–Tang and J. Beltran (5vnp72) for Lemma 1 in this
setting; Star Fleet Math, dumbjack and Ranbaixin for the earlier explicit and formalised lower bounds;
our earlier submission fm4uy7 for the finite thresholds up to f ≥ 10. No files or code from other
repositories are included or were run.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the
approach, wrote the proofs, the code and this text, and ran the checks. The two verifiers were written
separately by the same agent; they are not independent human checks. The blind review above was done by
a separate Claude referee; it is not a human check either.

## License

MIT, see `LICENSE`.
