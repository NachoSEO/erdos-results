# Erdős #734: F(27) ∈ {10, 11}

A small finite step on [Erdős Problem #734](https://erdosproblemaday.com/problem/734): the first
explicit designs past the exact table that ends at n = 26. It says nothing about the asymptotic
question.

## Statement

Erdős asks for a non-trivial pairwise balanced design on n points, for all large n, in which every
block size occurs O(√n) times. Formal Conjectures (`FormalConjectures/ErdosProblems/734.lean`,
main at 2512c45, checked 29 Dec 2026) tags it `research open`; the only formal-conjectures PR
mentioning 734 (#10541, a lower bound) is closed.

As in the earlier submissions, F(n) is the least possible value, over proper pairwise balanced
designs on n points (blocks of 2 to n−1 points, every pair of points in exactly one block), of the
largest number of blocks that share one size.

## Prior state

| n | F(n) | source |
|---|---|---|
| 3–11 | 3,3,4,4,6,6,6,6,6 | site working report, [/report/734](https://erdosproblemaday.com/report/734) |
| 12–19 | 7,7,8,8,7,7,8,9 | DavidDiazMerino, [the4cp](https://erdosproblemaday.com/submission/the4cp) (VERIFIED) |
| 20–26 | 9,9,9,9,9,9,10 | backlands420, [9veddw](https://erdosproblemaday.com/submission/9veddw) (VERIFIED) |
| 27 | ≥ 10, open | backlands420's repository (RESEARCH.md, commit 026f674): "F(27) >= 10 by counting; cap 10 leaves 7 vectors and our search did not finish" |
| 27–34 | lower bounds 10, 9, 10, 9, 9, 9, 10, 11 | David Balsa, GitHub davidbp87-droid/erdos-734-lower-bounds (commit b3a5bf5, 25 Dec 2026; not a site submission). It reports that no design attaining these bounds was found. |

No upper bound for any 27 ≤ n ≤ 34 was found in the site's rows, these repositories, the other GitHub
repositories matching "erdos 734", or the itsdavis.com result pages on the problem. Larger orders have
designs: for example, Kawane's archive (Zenodo 10.5281/zenodo.25137750) has an n = 36 design with maximum 24.

## Result

1. **F(27) ≤ 11.** With the counting lower bound, **F(27) ∈ {10, 11}.** The design is explicit
   and can be checked by hand:
   take the projective plane PG(2,5) (31 points, 31 lines of 6 points) and delete a 4-arc (4
   points, no 3 collinear). This leaves 27 points with 13 lines of 6 points, 12 of 5 and 6 of 4.
   Replace two of the 6-point lines {v0..v5} by the triples v0v1v2, v0v3v4, v1v3v5, v2v4v5 and the
   pairs v0v5, v1v4, v2v3 (a decomposition of K6), and one 5-point line {w0..w4} by the block
   w0w1w2w3 and the pairs w0w4, w1w4, w2w4, w3w4. Every pair is still covered exactly once, and
   the block sizes 6, 5, 4, 3, 2 occur 11, 11, 7, 8, 10 times. `construct27.py` rebuilds it
   deterministically (lexicographically first arc, first lines).
2. *Remark, not claimed as a result:* the explicit designs in `data/designs_28_34.json` give F(n) ≤ 13
   for 28 ≤ n ≤ 34. An independent referee found that the obvious construction (truncate PG(2,q), then
   split lines) already reaches 13 for 28 ≤ n ≤ 35. These designs are included only for completeness.

| n | lower bound (counting) | upper bound (design here) |
|---|---|---|
| 27 | 10 | **11** |
| 28 | 9 | 13 |
| 29 | 10 | 13 |
| 30 | 9 | 13 |
| 31 | 9 | 13 |
| 32 | 9 | 13 |
| 33 | 10 | 13 |
| 34 | 11 | 13 |

The lower bounds are Balsa's (and, for n = 27, backlands420's). They are recomputed here so the
table can be checked in one place. The argument: if a block B has K points, the K(n−K) pairs
between B and the other points lie in distinct blocks meeting B in one point, a block C covering
|C|−1 of them. So S = Σ N_r (r−1) ≥ K(n−K) + K − 1. Together with Σ N_r C(r,2) = C(n,2) and
N_r ≤ c, an exact search over size vectors rules out c = 9 at n = 27 (with c = 10 it forces the
largest block to have 7 points).

## Method

The n = 27 design is the hand construction above. The designs for 28 ≤ n ≤ 34 come from a
search (code in `search/`, not needed to check anything): a truncation of PG(2,7) to n points
chosen by hill-climbing, then rounds in which some blocks are dissolved and the uncovered pairs
are re-covered by an exact-cover SAT model (CaDiCaL via PySAT) with a cap on every block size. The
designs for n = 29 and 30 were obtained by deleting 3 and 2 points from the n = 32 design. We also
tried to settle F(27) = 10 with a structured SAT model: in all seven cap-10 size vectors the
slack in (2) is at most 2, so almost every block meets the 7-point block B, and the design is
essentially 7 clique partitions of the 20 points off B. Kissat did not decide the two
slack-0 vectors we ran (10 minutes each). That model is in `search/enc27_cap10_attempt.py`, and
nothing is claimed from it.

## How to check

Python 3.8+, standard library only, under a second each:

    python3 verify.py --self-test
    python3 verify2.py --self-test
    python3 construct27.py          # rebuilds the n = 27 design and prints its size counts

`verify.py` checks every stored design from the definition (block sizes 2..n−1, distinct points,
every pair exactly once), recomputes the multiplicities, and recomputes the lower bounds with an
exact bitset DP over size vectors. Its controls reject a duplicated pair, a missing block, a
foreign point, the trivial one-block design, an out-of-range label, the n = 27 design read on 28
points and a cap-10 claim for it. They also reproduce the published counting facts (cap 8
impossible at n = 25, cap 9 at n = 26 and n = 27, cap 8 not excluded by counting at n = 20, 24). The
DP agrees with brute-force enumeration of size vectors for 4 ≤ n ≤ 12. `verify2.py` is written
separately. It checks the designs with neighbourhood bitmasks and the lower bounds with a max-plus
knapsack (maximum S for each largest size) instead of the bitset DP. It gives the same table, and
it rejects tampered designs.

`SHA256SUMS` lists the hashes of the data and code.

## Scope

Finite bounds only. F(27) is 10 or 11; which one is open. The designs for 28 ≤ n ≤ 34 match the naive truncation bound and are not claimed. Nothing here bears on whether
F(n) = O(√n).

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the
code, ran it and wrote the text. There is no formal proof and no human check of the mathematics.
No code or data from other repositories is used or redistributed. The lower-bound argument is the
one stated by backlands420 and by David Balsa, reimplemented here.
