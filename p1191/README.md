# Erdős #1191: better upper bounds for the quadratic Golomb profile ρ_n, 39 ≤ n ≤ 70

This is a finite partial result. Neither question of Erdős Problem #1191 is answered, and nothing here
is a prize claim.

## Statement worked on

Erdős #1191 (Formal Conjectures `ErdosProblems/1191.lean`, both parts `research open` on main as of
2026-12-29) asks about infinite Sidon sets A ⊂ ℕ:

- (i) must liminf |A ∩ [1,x]| (log x)^{1/2} / x^{1/2} be 0?
- (ii) is there an infinite Sidon set with liminf |A ∩ [1,x]| (log x)^c / x^{1/2} > 0 for some c > 0?

The working report on erdosproblemaday.com (/report/1191) reduces the problem to finite profiles of Golomb
rulers. The quadratic one is

    ρ_n = min over Golomb rulers 0 = b_0 < b_1 < … < b_n of  max_{1 ≤ k ≤ n} b_k / k²,

where a Golomb ruler has all positive differences b_j − b_i distinct, which is the same as an initial
segment of a Sidon set. ρ_n is non-decreasing in n, because a prefix of a Golomb ruler is a Golomb ruler.

## Prior state

Exact values:

- ρ_1 … ρ_21: the site's working report on #1191.
- ρ_22 … ρ_29: DerFredy (submissions httr89 and esybn7).
- ρ_30 … ρ_32: Juan Beltran (hsaqfx).
- ρ_33 = 1112/841 and ρ_34 = 1201/900: Bob Stolzberg (z2kwn4, VERIFIED 2026-12-28).

Upper bounds for n ≥ 35, which are the published values this work is compared against
(`data/prior_bounds.csv`):

| n | best published upper bound | source |
|---|---|---|
| 35, 36, 37 | 1290/961, 722/529, 1159/841 | Stolzberg, z2kwn4, github.com/bstolzberg/erdos-1191-pure-kernel @ 9215608 |
| 38 | 2137/1444 ≈ 1.47992 | D. Balsa, github.com/davidbp87-droid/erdos-1191-rho31-40 @ a4bba73 |
| 39, 40 | 1047/676 ≈ 1.54882 | same |
| 41–44 | 1031/648 ≈ 1.59105 | D. Balsa, a6wljc (VERIFIED 2026-12-28), erdos-1191-rho41-50 @ f740742 |
| 45, 46 | 1551/961 ≈ 1.61394 | same |
| 47 | 2709/1600 ≈ 1.69313 | same |
| 48–50 | 630/361 ≈ 1.74515 | same |
| 51–60 | 4417/2209 ≈ 1.99955 | D. Balsa, github.com/davidbp87-droid/erdos-1191-rho51-60 @ f171f7a |
| 61–63 | 8038/3721 ≈ 2.16017 | D. Balsa, github.com/davidbp87-droid/erdos-1191-rho61-70 @ f06dc76 |
| 64, 65 | 1107/512 ≈ 2.16211 | same |
| 66–70 | 1053/484 ≈ 2.17562 | same |

Because ρ_n ≤ ρ_m for n ≤ m, the comparison for each n uses the smallest published bound at any m ≥ n.
For every n ≥ 34, ρ_n ≥ ρ_34 = 1201/900 ≈ 1.33444.

## Result

Seven explicit Golomb rulers (`data/witnesses.txt`, with 40, 42, 48, 49, 51, 61 and 71 marks) give the
following upper bounds. Each one is strictly below every bound published before, as far as we found.

| n | new bound | decimal | previous | attained at k (witness length) |
|---|---|---|---|---|
| 39 | 431/289 | 1.491349 | 1.548817 | 34 (39) |
| 41 | 824/529 | 1.557656 | 1.591049 | 23 (41) |
| 47 | 674/405 | 1.664198 | 1.693125 | 45 (47) |
| 48 | 3397/2025 | 1.677531 | 1.745152 | 45 (48) |
| 49, 50 | 4128/2401 | 1.719284 | 1.745152 | 49 (50) |
| 51–54 | 779/405 | 1.923457 | 1.999547 | 45 (60) |
| 55, 56 | 1176/605 | 1.943802 | 1.999547 | 55 (60) |
| 57–59 | 702/361 | 1.944598 | 1.999547 | 57 (60) |
| 60 | 7009/3600 | 1.946944 | 1.999547 | 60 (60) |
| 61–70 | 545/256 | 2.128906 | 2.160172 to 2.175620 | 48 (70) |

That is 26 values of n. For n = 35–38, 40 and 42–46 the bounds found here are not better, and the
published bounds stand. The full table, as computed by the verifier, is in `data/claimed_bounds.csv`.

These are upper bounds only. No new lower bound is claimed, and the true values may well be smaller.

## Method

The witnesses come from depth-first searches for a Golomb ruler under a fixed cap: b_k ≤ ⌊P k² / Q⌋ for
1 ≤ k ≤ n. The searches prune with the known optimal Golomb ruler lengths G(m) for m ≤ 28 marks (OEIS
A003022), extended by G(a + b − 1) ≥ G(a) + G(b). They use two rules:

- b_j − b_i ≥ G(j − i + 1);
- b_k ≤ min over j ≥ k of (cap_j − G(j − k + 1)).

At each node the program tries candidates smallest first. The cap was bisected per n with a fixed node
limit.

- `src/rhodfs.c`: plain depth-first search, smallest candidate first.
- `src/rhors.c`: the same search with optional randomised order and restarts. With noise 0 and one
  restart it is the same smallest-first search. It is used here for n = 70 only.
- `src/bisect.py`, `src/bisect2.py`: the drivers used for the cap bisection.

The search is only a way to find rulers. A failed search at a smaller cap excludes nothing. The claim rests
only on the seven rulers, and `verify.py` checks them without using the search code.

## How to check

    python3 verify.py              # checks the witnesses and the table; prints ALL CHECKS PASS
    python3 verify.py --self-test  # five negative controls must be rejected; prints SELF-TEST PASS
    ./reproduce.sh                 # optional: rebuilds the searches and regenerates all 7 rulers (~30 s)

`verify.py` uses the Python standard library only, with exact integer and Fraction arithmetic. For each
witness it checks:

- b_0 = 0 and the marks strictly increase;
- all n(n+1)/2 differences are distinct;
- as an independent second test, all sums b_i + b_j (i ≤ j) are distinct.

It then computes every prefix maximum max_{k ≤ n} b_k/k² exactly and takes the minimum over the witnesses
for each n. It checks that this equals the claimed table, and that each claimed value is strictly below the
published bound after the monotonicity reduction.

The negative controls are:

- a repeated difference;
- a claimed bound smaller than the witness gives;
- marks out of order;
- b_0 ≠ 0;
- a prior bound equal to the claim.

All five are rejected.

## Scope

- Finite upper bounds for 26 values of n between 39 and 70. They are not exact values.
- The bounds come from explicit rulers and hold unconditionally. They do not depend on the search being
  complete or correct.
- Neither (i) nor (ii) of #1191 is touched.
- "New" means: strictly below every bound we found on 2026-12-29 in the erdosproblemaday.com submissions for
  #1191, the repositories listed above, and other #1191 repositories on GitHub (DerFredy's rho-ladder, which
  stops at n = 30, and J. Beltran's erdos-resultados). OEIS has no ρ_n sequence. This is a dated search, not
  a proof of priority.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran
it and wrote the text. No human has checked the computations by hand. The claim is a set of explicit
witnesses that anyone can recheck with `verify.py`.

## Licence

MIT, see `LICENSE`. The prior bounds in `data/prior_bounds.csv` are quoted numbers with their sources.
No file from another repository is redistributed here.
