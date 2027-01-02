# Erdős Problem #866: the threshold regime N ≤ 2k−4 for every k, and g_7(N) for N ≤ 22

A partial result on Erdős Problem #866. It does **not** settle #866 or determine the growth of
`g_k(N)` for any fixed `k ≥ 5`.

## Statement and convention

For `k ≥ 3` and `N ≥ 1`, `g_k(N)` is the least `t ≥ 0` such that every `A ⊆ {1,…,2N}` with
`|A| ≥ N + t` contains every pairwise sum `b_i + b_j` (`i < j`) of some `k` **distinct** integers
`b_1 < … < b_k`. The `b_i` need not lie in `A`, and zero or negative `b_i` are allowed. This is the
convention of van Doorn's `g_k`, of Erlbacher's tables and of the erdosproblemaday.com reviews of
#866 (submission `u53v3f`, backlands420). Here a **configuration** is such a `k`-tuple whose pairwise
sums all lie in `[1,2N]`, and `a_k(N)` is the largest size of a set in `[1,2N]` that contains the sum
set of no configuration. Then `g_k(N) = a_k(N) − N + 1`, and `τ_k(N) := 2N − a_k(N)` is the least
number of elements of `[1,2N]` that meet the sum set of every configuration.

## Results

**Theorem (proved for all k; computer-checked base cases k = 4, 5).** For every `k ≥ 4`
(the case `k = 4` is van Doorn's Theorem 3, `g_4(n) = 3` for `n ≥ 2`; the instances with `k ≤ 6` already
appear in Erlbacher's tables; what is new is the statement and proof for general `k`, and so `k ≥ 7`):

| range of N | g_k(N) | how |
|---|---|---|
| 1 ≤ N ≤ k−2 | N+1 | no configuration exists (proof, part 0) |
| k−1 ≤ N ≤ 2k−5 | N | every configuration has N as a pairwise sum (part 1) |
| N = 2k−4 | 2k−5 | every configuration has N−1 or N+1 as a sum; no single number works (part 2) |
| N = 2k−3 | ≥ 2k−5 | every configuration has 2, N or N+2 as a sum (part 3) |

Equivalently `τ_k(N) = 0, 1, 2` on the first three ranges, and `τ_k(2k−3) ≤ 3`.

**Computed (not proved for general k).**

* `g_7(N)` for `1 ≤ N ≤ 22`. Rows marked (T) follow from the theorem. The rest are computed exactly,
  each with an explicit extremal set and a DRAT-checked UNSAT certificate (`data/g7.json`):

  | N | 1–5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | a_7(N) | 2N | 11 | 13 | 15 | 17 | 18 | 19 | 21 | 22 | 23 | 25 | 26 | 27 | 28 | 30 | 31 | 32 | 33 |
  | g_7(N) | N+1 (T) | 6 (T) | 7 (T) | 8 (T) | 9 (T) | 9 (T) | 9 | 10 | 10 | 10 | 11 | 11 | 11 | 11 | 12 | 12 | 12 | 12 |


  Earlier tables stop at `k = 6`: Erlbacher has `k ≤ 6`, backlands420 has `g_6(19), g_6(20)`, and
  Balsa has `g_6(21)`. **Correction (31 Dec 2026):** this was wrong. adrifdez had already published `g_k(N)` for `k = 6..10` and `N ≤ 23` (erdosproblemaday submission cn4yqp, submitted 29 Dec, VERIFIED 30 Dec; github.com/adrifdez/erdos-results, `866/`, commit 7d33253 of 28 Dec), including this whole `g_7` row. Our table is an independent recomputation that agrees with it.

* `τ_k(2k−3) = 3`, i.e. `g_k(2k−3) = 2k−5`, for `4 ≤ k ≤ 10`. Also `τ_k(2k−2) = 3`, i.e.
  `g_k(2k−2) = 2k−4`, for `6 ≤ k ≤ 10`. For `k = 4, 5` it is 4. Full rows for `k = 4..10` are in
  `data/threshold.txt`. We conjecture both hold for all `k ≥ 6`. Only the inequality in part 3 is
  proved.

## Proof

Let `b_1 < … < b_k` be a configuration in `[1,2N]` and set `B' = {b_2, …, b_{k−1}}` (`k−2` elements).

**Part 0 (where configurations exist).** Since `b_{k−1} ≥ b_2 + (k−3)` and `b_k ≥ b_1 + (k−1)`, the
largest sum is at least `b_1 + b_2 + 2k − 4 ≥ 2k − 3`. So configurations need `2N ≥ 2k−3`, i.e.
`N ≥ k−1`. Conversely, `(0, 1, …, k−1)` has sums `[1, 2k−3] ⊆ [1, 2N]` whenever `N ≥ k−1`. For
`N ≤ k−2` the whole of `[1,2N]` is avoiding, so `g_k(N) = N + 1`. For `N ≥ k−1`, `[1,2N]` itself
contains a configuration, so `g_k(N) ≤ N`.

**Basic fact.** `B' ⊆ [1, N−1]`. Indeed `2b_2 > b_1 + b_2 ≥ 1` gives `b_2 ≥ 1`, and
`2b_{k−1} < b_{k−1} + b_k ≤ 2N` gives `b_{k−1} ≤ N−1`.

**Part 1 (k−1 ≤ N ≤ 2k−5): N is always a sum.** `B'` and `N − B'` both lie in `[1, N−1]` and have
`k−2` elements each, so `|B' ∩ (N − B')| ≥ 2(k−2) − (N−1) = 2k−3−N ≥ 2`. This intersection is closed
under `x ↦ N − x`. Since it has at least two elements, it contains some `x ≠ N/2`. Then `x` and `N − x`
are two different elements of `B'` with sum `N`. Hence `[1,2N] \ {N}` (size `2N−1`) is avoiding, and
`g_k(N) ≥ N`. With part 0, `g_k(N) = N`.

**Part 2 (N = 2k−4).** *(a) Every configuration has `N−1` or `N+1` as a sum.* Let `G` be the graph
on `[1, N−1]` with `x ~ y` when `x + y ∈ {N−1, N+1}`. Both targets are odd, so every edge joins an odd
number to an even one. The pairs with sum `N−1` are `{2j−1, N−2j}`, and the pairs with sum `N+1` are
`{N−2j, 2j+1}`. So `G` is the single path

    1, N−2, 3, N−4, 5, …, 2, N−1

through all `N−1 = 2k−5` vertices. Suppose no two elements of `B'` sum to `N±1`. Then `B'` is an
independent set of size `k−2` in a path with `2(k−3)+1` vertices. The only such set is the set of
vertices in odd positions, `{1, 3, …, N−1}`. So `b_2 = 1`, which forces `b_1 = 0` (from `b_1 < 1` and
`b_1 + b_2 ≥ 1`). Also `b_{k−1} = N−1`, which forces `b_k ∈ {N, N+1}`. If `b_k = N`, then
`b_2 + b_k = N+1`. If `b_k = N+1`, then `b_1 + b_k = N+1`. Either way we get a contradiction. Hence
`[1,2N] \ {N−1, N+1}` is avoiding, so `a_k(N) ≥ 2N−2`.

*(b) No single number meets every configuration (k ≥ 6).* For `0 ≤ s ≤ k−3` the run
`(s, s+1, …, s+k−1)` is a configuration with sum set `[2s+1, 2s+2k−3]`. Taking `s = 0` avoids every
`x ≥ N+2`, and `s = k−3` avoids every `x ≤ N−2`. The remaining three values are handled by:
* `(−2, k−2, k−1, …, 2k−5, 2k−4)`, with sums `[k−4, 2k−7] ∪ {2k−6} ∪ [2k−3, 4k−11] ∪ [3k−6, 4k−9]`.
  It avoids `N`.
* `(−3, k−2, k−1, …, 2k−5, 2k−4)`, with sums `[k−5, 2k−8] ∪ {2k−7} ∪ [2k−3, 4k−11] ∪ [3k−6, 4k−9]`.
  It avoids `N−1`.
* `(0, 1, …, k−2, 2k−2)`, with sums `[1, 2k−5] ∪ {2k−2} ∪ [2k−1, 3k−4]`. It avoids `N+1`.

All these sums lie in `[1, 4k−8] = [1, 2N]` for `k ≥ 6`. So every set of size `2N−1` contains a
configuration, `a_k(2k−4) = 2N−2`, and `g_k(2k−4) = 2k−5`. The cases `k = 4, 5` (`g_4(4) = 3`,
`g_5(6) = 5`) are checked by exhaustive computation (`thm_check.py`, part C).

**Part 3 (N = 2k−3): every configuration has 2, N or N+2 as a sum.** Let `G` be the graph on
`[1, N−1]` with `x ~ y` when `x + y ∈ {N, N+2}`. It is the path
`v_1, …, v_{2m}` = `2, N−2, 4, N−4, …, N−1, 1` with `m = k−2`, where `v_{2j−1} = 2j` and
`v_{2j} = N−2j`. Suppose no sum lies in `{2, N, N+2}`. Then `B'` is an independent set of size
`m = k−2` in the path `P_{2m}`. Such a set takes one vertex from each pair `{v_{2j−1}, v_{2j}}`. Once it
takes some `v_{2j}`, it must also take `v_{2j+2}`. So
`B' = {2, 4, …, 2i} ∪ {1, 3, …, N−2i−2}` for some `0 ≤ i ≤ m`.
* If `1 ≤ i ≤ m−1`: then `b_2 = 1`, so `b_1 = 0`, and `b_1 + 2 = 2` is a sum.
* If `i = 0`: then `b_1 = 0`, `b_{k−1} = N−2` and `b_k ∈ [N−1, N+2]`. If `b_k ∈ {N, N+2}`, then
  `b_1 + b_k` is `N` or `N+2`. Otherwise `b_2 + b_k = b_k + 1` is `N` or `N+2`.
* If `i = m`: then `B'` is the set of even numbers in `[2, N−1]`, `b_2 = 2` and `b_1 ∈ {−1, 0, 1}`.
  * `b_1 = 0` gives the sum `2`.
  * `b_1 = 1` gives `1 + (N−1) = N`.
  * `b_1 = −1`: then `b_k ∈ {N, N+1}`. For `b_k = N` we get `2 + N`. For `b_k = N+1` we get
    `−1 + b_k = N`.

Every case contradicts the assumption. Hence `a_k(2k−3) ≥ 2N−3`, i.e. `g_k(2k−3) ≥ 2k−5`. ∎

## Method (computations)

* `src/enum.c` lists every configuration in `[1,2N]` and deduplicates sum sets with a 128-bit mask.
* `src/solve.py` finds `a_k(N)` by counterexample-guided search with CaDiCaL 1.5.3 (pysat). It starts
  with a cardinality constraint `|A| ≥ s`. Each satisfying `A` is tested against all configurations,
  and the violated ones are added as clauses `¬(all sums in A)`. The bound `s` is raised until UNSAT.
  The final clause set (as `k`-tuples) and an extremal set are saved to `data/g7.json`.
* `src/pattern.py`, `src/triples.py` and `src/pairs.py` give the near-threshold structure for
  `k ≤ 11`: common sums, hitting pairs and hitting triples.

## How to check

Requirements: Python 3 (standard library only for the checkers), a C compiler, `cadical` and
`drat-trim` on PATH (or the env vars `CADICAL`, `DRAT_TRIM`).

1. `python3 check.py --self-test` runs five negative controls; each must print REJECTED.
   `python3 check.py` then checks every row of `data/g7.json`, i.e. the claimed rows `N = 4..22`.
   `python3 check.py --n N1 N2 …` checks only the listed rows. Each row prints its own run time. We measured
   these times on an Apple M4, with other jobs running; load changes them by a factor of 2–4:

   | N | ≤ 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
   |---|---|---|---|---|---|---|---|---|
   | time | < 1 s | 2 s | 13 s | 1 min | 0.5 min | 1.5–4.5 min | 3–15 min | 20–30 min |

   A quick check is `python3 check.py --n 11 12 13 14 15 16 17 18 19 20` (a few minutes). Add `21 22`
   for the full claim. For each row:
   * the stored extremal set has size `a_7(N)` and contains no configuration. This is checked by an
     independent backtracking search over `b_1 < … < b_7`;
   * every stored certificate tuple is a genuine configuration;
   * the CNF "at least `a_7(N)+1` elements and no certificate tuple fully inside" is rebuilt with the
     checker's own totalizer. It is UNSAT by the CaDiCaL binary, and the DRAT proof is VERIFIED by
     drat-trim. `--kissat` also re-solves it with kissat.
2. `cc -O2 -o brute brute.c && ./brute 7 N` gives `a_7(N)` without SAT, by an exact minimum
   hitting-set search with its own configuration generator. We ran it for `N ≤ 17` (`N = 17` takes a
   few minutes); it agrees with the table (`data/threshold.txt`).
3. `python3 thm_check.py --self-test` runs four negative controls. `python3 thm_check.py 11 10` then
   checks:
   * (A) parts 1–3 over all configurations for `k ≤ 11`;
   * (B) the explicit configurations of part 2(b) for `6 ≤ k ≤ 200`;
   * (C) `τ_k(N)` for `k ≤ 10`, `N ≤ 2k−2`, by `brute`.

`SHA256SUMS` covers every file.

## Scope

* **Proved for all k:** the theorem above. Base cases `k = 4, 5` of part 2(b) are by computer.
* **Computed only (independent recomputations of values first published by adrifdez, cn4yqp):** `g_7(N)` for `11 ≤ N ≤ 22`; `g_k(2k−3) = 2k−5` (`k ≤ 10`); `g_k(2k−2) = 2k−4`
  (`6 ≤ k ≤ 10`).
* The theorem describes the regime where `N` is at most about `2k`. It gives no information about
  fixed `k` and `N → ∞`, which is what #866 asks. The `g_7` table is small-`N` data for the first
  open exponent case (`k = 7`), where the order of `g_7(N)` is only known to lie between `N^{2/3}`
  and `N^{7/8}` (Chen, Tang, Wang, Zhan, Feng and Sui).

## Prior work

* Choi, Erdős, Szemerédi (1975): the problem and the first bounds.
* van Doorn, arXiv:2605.00040: introduced the `g_k` / `h_k` split and proved exact results for `g_3`
  and `g_4` (Theorem 3: `g_4(n) = 3` for `n ≥ 2`, which is the `k = 4` case of our theorem).
* J. Erlbacher, Zenodo 10.5281/zenodo.21269439 (July 2026): exact `g_k, h_k` for `k ≤ 6` on initial
  segments (e.g. `g_5(n)` to `n = 23`, `g_6(n)` to `n = 18`). No `k = 7` values.
* backlands420, `github.com/backlands420/erdos-866-g6-n19-20`: `g_6(19) = g_6(20) = 8`
  (erdosproblemaday.com, VERIFIED).
* David Balsa, `github.com/davidbp87-droid/erdos-866-g6-21`: `g_6(21) = 8`.
* Chen, Tang, Wang, Zhan, Feng and Sui, Zenodo 10.5281/zenodo.21966571 (Aug 2026):
  `N^{2/3} ≪ g_7(N) ≪ N^{7/8}`.
* B. L. Koch, Zenodo 24543678, and Koch II, Zenodo 25128830; `1337isnot1337/solved-conjectures`
  (asymptotic bounds for `k ≥ 7`, stability); F. AfwAllah, `github.com/srfahd/erdos-866`.
* See also van Doorn and Erlbacher, arXiv:2609.39314.

Our solver reproduces every published value we compared against:
* Erlbacher's `g_5(n) = 5` for `5 ≤ n ≤ 14` and `g_5(n) = 4` for `15 ≤ n ≤ 19`;
* `g_6(1..9) = 2,3,4,5,5,6,7,7,7`;
* `g_6(19) = g_6(20) = 8` (backlands420);
* `g_6(21) = 8` (Balsa).

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (2wvynt) marked it **VERIFIED**. It worked through
the four-part theorem and found no gap. Its own generator and SAT search give the same g_7(N) for every
N up to 22, and it obtained the two identities at N = 2k−3 and 2k−2 for k up to 10. The verdict covers
N up to about 2k and the finite table, not the growth of g_k(N) for fixed k. Review:
https://erdosproblemaday.com/submission/2wvynt

## Independent review

Before submission a blind Claude referee checked this work. It did the following:
* re-derived parts (a)–(d) line by line;
* computed `g_k(N)` exactly with its own brute force, for `k = 3..8` with `N ≤ 2k−2` and for
  `k = 9, 10` with `N = 2k−5..2k−2`;
* recomputed `g_7(N)` for `N = 1..22` by an exact search with no SAT solver (minimum hitting set with
  a packing bound);
* checked every witness;
* built its own CNF (sequential-counter encoding), which CaDiCaL 3.1.1 found UNSAT and drat-trim
  VERIFIED for every `N = 11..22`;
* reproduced the `g_5` and `g_6` controls;
* found no prior `k = 7` values, after reading the file list of Erlbacher's archive (298 cells, all
  `k ≤ 6`).

Its verdict was "holds with fixes": no mathematical error, no prior art and no wrong number. The fixes
(credit, wording, run times) are applied here. This is an AI review, not a human referee.

## Authorship and AI disclosure

Nacho Mascort directed; Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote code, ran it and wrote
the text. No human referee has checked the proof yet.

## License

MIT, see `LICENSE`.

## Correction (31 Dec 2026)

After submitting 2wvynt we found that adrifdez's submission cn4yqp (submitted 29 Dec 2026, VERIFIED 30 Dec; repository github.com/adrifdez/erdos-results, folder `866/`, commit 7d33253 of 28 Dec) already gives exact `g_k(N)` for `k = 6..10` and `N ≤ 23`, certified in both directions. It covers our whole `g_7(11..22)` table, the identities `g_k(2k−3) = 2k−5` and `g_k(2k−2) = 2k−4` for `k ≤ 10`, and so every numerical instance of the theorem with `k ≤ 10` (cn4yqp also notes the trivial range `N ≤ k−2`, our part 0). Those values are adrifdez's; ours are an independent recomputation that agrees with them exactly, and our certified `g_7(23) = 12` also matches cn4yqp. What remains ours is the theorem as a statement for all `k`, with its proofs: in particular, every instance with `k ≥ 11`. We missed cn4yqp because our cached copy of the site's reviews predates it, and because the repository name carries no problem number. The code, data and certificates in this folder are unchanged.
