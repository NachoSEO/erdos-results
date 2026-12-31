# Erdős Problem #604: explicit upper bounds for the pinned-distance function f(n), valid for every n

f(n) is the least possible value, over n-point sets in the plane, of the largest number of distinct
nonzero distances seen from one point (Formal Conjectures `Erdos604.pinnedDistinctDistances`; d(x, x)
is not counted). Erdős (1946) showed f(n) = O(n/√log n) with a lattice. This package makes the bound
explicit for **every** n ≥ 2, with a leading constant within 6·10⁻⁵ (relative) of the best constant known
for the construction:

- f(n) < n/√(log n) for every n ≥ 2;
- f(n) ≤ 0.70454 · n/√(log n) · (1 + 1.62/log n) for every n ≥ 2.

The engine is an explicit Landau-type bound for Löschian numbers (integers a² + ab + b²), valid for
every x ≥ 2: B(x) ≤ 0.63894473 · x/√(log x) · (1 + 1.615/log x).

## Statement

For a finite A ⊂ ℝ² and x ∈ A, the pin count of x is #{|x − y| : y ∈ A, y ≠ x}, and
f(n) = min over |A| = n of max over x ∈ A of the pin count. #604 asks whether f(n) ≥ n^{1−o(1)}
(the weak form, proved) and whether f(n) ≫ n/√(log n) (open). Any explicit set gives an upper bound
for f(n). This package proves explicit upper bounds valid for all n. It does not address the lower
bound, which is the open part of #604.

## Prior state (31 December 2026)

- **Order of magnitude.** P. Erdős, *On sets of distances of n points*, Amer. Math. Monthly 53 (1946):
  the √n × √n grid gives f(n) = O(n/√log n), with no constant stated.
- **The construction and its constant.** B. Balaji, M. Edwards, A. Loftin, S. McHaro, L. Phillips,
  A. Rice, B. Tsegaye, *Lattice configurations determining few distances*, Integers 20 (2020) A86,
  [arXiv:1911.11688](https://arxiv.org/abs/1911.11688). The n triangular-lattice points nearest a centre
  determine (2√3/π · C + o(1)) n/√(log n) = (0.704498… + o(1)) n/√(log n) distances, where C = 0.638909…
  is the Landau constant of x² + xy + y². They conjecture this is optimal for the related problem #89. The
  o(1) is not explicit. JOrmazabal's #89 submission bc6jt4 quotes 0.97303 (square disc) and 0.70449
  (hexagonal disc), also asymptotically.
- **Formal Conjectures** (FormalConjectures/ErdosProblems/604.lean, main at 384a0d0, 30 Dec 2026):
  `erdos_604` (weak form) and `erdos_604.variants.grid_upper_bound` (f(n) = O(n/√log n)) are tagged
  research solved, and `variants.sqrt_log` and `variants.average` research open. In FC the upper-bound
  variant's proof is `sorry`.
- **Lean proof of the O-bound.** lefttosolve2/open-math-agents,
  [`proofs/Erdos604.erdos_604.variants.grid_upper_bound.lean`](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/Erdos604.erdos_604.variants.grid_upper_bound.lean)
  (read 31 Dec 2026; see also the dossier in oneski/left-to-solve-dossiers). It is a formal proof of
  f(n) = O(n/√log n) by the square grid, `sums (8n)`. The constant is existential; read off the
  proof it is 8(1 + 4DC) ≈ 7·10², valid eventually. We read it and did not run it.
- **Explicit Landau-type estimates.** P. Moree and H. J. J. te Riele, *The hexagonal versus the square
  lattice*, Math. Comp. 73 (2004) 451–473, [arXiv:math/0204332](https://arxiv.org/abs/math/0204332):
  |B(x) − Cx/√(log x)| ≤ 8.53 x/log x for x ≥ 2 (§10), the constants −log√3 ≤ H ≤ 0.276 (Theorem 3b), and
  the method of §§7–8 that we follow, built on P. Moree, Math. Comp. 73 (2004) 425–449,
  [arXiv:math/0112100](https://arxiv.org/abs/math/0112100), Lemma 1. Combined with the disc, the 8.53
  bound gives f(n) < n/√(log n) only for n ≥ e^{1013}. As far as we found this combination has not been
  written down; it is the comparison point below.
- **Finite values and sets.** This site's report on #604 (f(n) for n ≤ 10); David Balsa, utt59f
  (davidbp87-droid/erdos-604-pinned-upper-bounds-11-34, upper bounds for f(n), 11 ≤ n ≤ 34); our earlier submission
  **n9d998** (30 Dec 2026, NachoSEO/erdos-results commit 6543c2b: 14 locally k-distance sets and upper
  bounds for f(n) at 28 values of n in [38, 138]). This package is a follow-up to n9d998. Its witnesses
  were lattice discs or discs minus a few points, which suggested making the disc bound explicit for
  every n.
- **Site submissions on #604** (o23xvb, vbudob, 80t61i, g4yxmh, h4zaos, bs82cv by JOrmazabal; utt59f by
  Balsa; 2j4j9t by thealex9817) treat the weak and average forms, lower bounds, or finite n. None gives
  an explicit bound valid for all n. The same holds for the Zenodo records we found (L. T. Le,
  10.5281/zenodo.24666288; Y. Zou, 10.5281/zenodo.25308763), which prove lower bounds.

## Result

**Theorem 1.** For every x ≥ 2, (i) B(x) ≤ (3/4)√(log 4) · x/√(log x) = 0.883058 x/√(log x), with equality
at x = 4; (ii) B(x) ≤ 0.63894473 · x/√(log x) · (1 + 1.615/log x). (True constant C = 0.6389094054…)

**Theorem 2.** For every n ≥ 2, f(n) ≤ min(⌊n/2⌋, B(4ρ_n)) ≤ 0.70454 · n/√(log n) · (1 + 1.62/log n),
with ρ_n the n-th smallest norm in the triangular lattice and 4ρ_n ≤ 4(√(√3n/(2π)) + 1/√3)².

**Corollary 3.** f(n) ≤ c · n/√(log n) for all n ≥ N(c):

| c | N(c) here | from the 8.53 x/log x bound of [MtR] |
|---|---|---|
| 1 | 2 (all n) | e^{1013} |
| 0.9 | 66 | e^{2315} |
| 0.8 | 1081 | e^{9700} |
| 0.75 | 73 136 | e^{42 730} |
| 0.73 | e^{44.7} | e^{136 000} |
| 0.72 | e^{73.6} | e^{368 200} |
| 0.71 | e^{208.3} | e^{2 923 000} |
| 0.705 | e^{2459.6} | e^{3.5·10⁸} |

## Method

1. *Construction (not ours).* The n lattice points nearest 0 have all squared distances among the
   Löschian numbers ≤ 4ρ_n, so f(n) ≤ B(4ρ_n). A covering argument with the hexagonal Voronoi cells
   gives 4ρ_n ≤ X(n). For small n the regular n-gon (f(n) ≤ ⌊n/2⌋) is better.
2. *Explicit B(x), x ≥ 10¹¹.* This follows Moree–te Riele's proof that the hexagonal lattice beats the
   square one. Write B through λ(x) = Σ 𝟙(m) log m, with λ(x) = Σ_d 𝟙(d) ψ_f(x/d). Bound ψ_f by a step
   function with 477 steps up to 10¹⁰ (computed), and beyond by Bennett–Martin–O'Bryant–Rechnitzer.
   Bound μ(x) = Σ 𝟙(d)/d by Moree's effective Song lemma. Its constants D₊ = 0.16424 and D₋ = 0.09043 are
   sharpened from MtR's 0.276 and −0.549: H is computed on [1, 10¹⁰], BMOR is used up to T* = exp(e³⁰),
   and the global constants are used beyond T*. Then sum by parts.
3. *Explicit B(x), x ≤ 10¹¹.* An exact segmented sieve with checkpoints every 65 536.
4. *f(n), all n.* Exact ρ_n for n ≤ 3.6·10⁶; blocks of n with B(X(n)) from the sieve up to
   n = 9.07·10¹⁰; Theorem 1(ii) beyond.

Full proofs: [PROOF.md](PROOF.md).

## How to check

`./run_all.sh` (C compiler and Python 3.8+ standard library). It takes about 8 minutes on one core of an
Apple M4: psi_f to 10¹⁰ about 1 min, the sieve to 10¹¹ about 7 min, the Python checks about 30 s. It writes
about 70 MB to `out.noindex/`.

1. `src/psi_f.c 10000000000`: sup/inf of ψ_f(y)/y − ½ and of H(y) on 477 intervals. The output must equal
   `data/psi_f_1e10.txt` (it reproduces MtR's sup H = H(3739) = 0.1554480047…).
2. `src/loschian_sieve.c`: B(x) at checkpoints to 10¹¹, J(10¹¹), μ(10¹¹), and the list of Löschian
   m ≤ 2·10⁷. SHA-256 in `data/expected_outputs.sha256`.
3. `src/c_constant.py`: C ∈ [0.6389094045, 0.6389094365] from the Euler product.
4. `src/tail_bound.py`: Steps 1–7 of PROOF.md §3, giving C* = 0.63894473 and A = 1.615.
5. `src/check_theorem1.py`: Theorem 1 for 2 ≤ x ≤ 10¹¹ (worst ratio 0.9637 for (ii); equality at 4 for
   (i)).
6. `src/check_pinned.py`: Theorem 2 and Corollary 3 in three regions.
7. `src/verify_independent.py`, written separately with a different method: brute-force norms; MtR's table
   values B(2²⁰), B(2²¹), B(2²⁶); ψ_f and H from scratch on [1, 10⁶]; actual pin counts of lattice discs
   and n-gons for n ≤ 400; μ inside the proven bounds. Six negative controls must be rejected: a list
   with one entry removed; A = 0.6; the bare main term; 0.88305 at x = 4; A′ = 1.40 (fails at n = 62);
   the disc without the n-gon at n = 20.
8. `shasum -a 256 -c SHA256SUMS`.

## Independent review

Before submission, a blind Claude referee checked the package: a separate instance that had not written
it. It re-derived Lemmas 2–10 and Proposition 7 and recomputed Step 7 with its own probe code. It
sampled Lemmas 5 and 6 for every index used, checked the regime gluing past T* and the block logic of
the finite checks, and found no fatal problem.

It found one real code error. In `loschian_sieve.c` the sub-block that straddles 10⁸ was added neither
to J nor to μ (588 numbers). J was still a valid upper bound because of its +2 slack. The printed upper
bound for μ(10¹¹) was not, but it entered only a sanity check, never the proof. This is fixed and the
sieve rerun: checkpoints and list are unchanged, and J and μ are corrected.

It also asked us to re-check the BMOR threshold. Table 1 lists c_ψ, c_θ, c_π, x_ψ, x_θ, x_π, so
x_ψ(3) = 576 470 759 as used; in any case we use it only for y ≥ 10¹⁰.

Its exposition and robustness points are applied:
- the validity ranges in Lemma 4 and Corollary 2a;
- the remark that only the Step 5 and global lower bounds enter Step 7;
- the exact treatment of the equality x = 4;
- a sharper numerical check of the covering lemma;
- a rounding tolerance in the monotonicity assertion;
- an assertion that the J and B used match the sieve run;
- honest slack wording.

This is an AI check, not a human one.

## Scope

Proved by hand: Lemmas 2–10, given the cited results (Landau's asymptotic; MtR Theorem 3b; BMOR Theorem
1.1 for q = 3; Rosser–Schoenfeld). Proved with computer input: Theorem 1 (H and ψ_f on [1, 10¹⁰], the
sieve to 10¹¹, floating point with explicit margins), Theorem 2 and Corollary 3. Not claimed: any lower
bound for f(n) (the open part of #604), optimality of the constants, or exact values of f(n). The
thresholds N(c) for c ≤ 0.75 are those our bound certifies, and f may be smaller. For x beyond about
exp(5.8·10¹⁰) the two-sided bound of MtR is sharper than Theorem 1(ii).

## Files

- `PROOF.md`: statements and proofs.
- `src/psi_f.c`, `src/loschian_sieve.c`: data generation (C).
- `src/c_constant.py`, `src/tail_bound.py`, `src/check_theorem1.py`, `src/check_pinned.py`: proof checks.
- `src/verify_independent.py`: independent checks and negative controls.
- `data/psi_f_1e10.txt` (interval data), `data/sieve_summary.txt`, `data/expected_outputs.sha256`.
- `run_all.sh`, `SHA256SUMS`, `LICENSE`.

## Credits

The construction is Erdős's (grid) and Balaji et al.'s (triangular-lattice disc and its constant). The
analytic method, the constants C_±, the value of C and the explicit 8.53 bound are Moree's and Moree–te
Riele's. The prime-counting input is Bennett–Martin–O'Bryant–Rechnitzer's and Rosser–Schoenfeld's. The
formal O-bound is lefttosolve2/open-math-agents'. The finite values are Balsa's and those of our n9d998.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran
it and wrote the text. The independent verifier was written separately by the same agent; it is not an
independent human check. No code from other repositories was run.

## License

MIT, see [LICENSE](LICENSE). Copyright (c) 2026 Nacho Mascort.
