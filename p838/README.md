# Erdős Problem #838: f(15) = 1167, and 1488 ≤ f(16) ≤ 1522

## Statement

Let f(n) be the least number of convex subsets determined by n points in the plane with no three on a line. We follow
Google DeepMind's Formal Conjectures (`FormalConjectures/ErdosProblems/838.lean`, `Erdos838.f`) and Erdős Problem a
Day: the empty set, single points and pairs count as convex. Subtract 1 + n + C(n,2) to count only polygons.
Erdős and Hammer asked for an estimate of f(n), in particular whether log f(n)/(log n)² has a limit. In Formal
Conjectures, `erdos_838.parts.i` and `erdos_838.parts.ii` are tagged `research open` on main (checked 30 December 2026).

This work is about exact small values. It says nothing about the limit.

## Prior state

| n | f(n) | source |
|---:|---:|---|
| 3–9 | 1, 4, 11, 23, 44, 77, 123 (polygons only) | Erdős Problem a Day working report (31 July 2026) |
| 10, 11 | 245, 350 | N. Savova, GitHub `NikolSavova/erdos-838-convex-subsets` |
| 12, 13, 14 | 487, 662, 886 | R. Arun, GitHub `rohanarun/erdos-838-convex-polygon-minima` |
| 15 | **1157 ≤ f(15) ≤ 1171** | Txena, erdosproblemaday.com submission **ktwvp6** (VERIFIED, 27 Dec 2026), `iamtxena/erdos-838-partial` at commit 0c4ec6639d5a6bfb7e4f3d532d2189e0665d1f93 |
| 15 | **f(15) = 1167** (same three minimising order types as ours) | adrifdez, erdosproblemaday.com submission **mbbqnb** (29 Dec 2026), `adrifdez/erdos-results` folder 838 at commit 40cf95e — missed by our search; see the update below |
| 16 | **1501 ≤ f(16) ≤ 1522** (same upper bound and counts 1, 16, 120, 560, 660, 147, 18 as ours) | adrifdez, erdosproblemaday.com submission **u4nhfq** (29 Dec 2026), `adrifdez/erdos-results` folder 838 — missed by our search; see the update below |

Txena's lower bound comes from a search for "light deletion chains" over abstract order types with budget 580. The
upper bound comes from a 15-point set with 1171 convex subsets. We looked for any newer value or bound for f(15) and
for any bound for f(16), and found none. Sources checked on 30 December 2026:

* GitHub repository and code search, covering every `erdos-838` repository (including Ghuffy1,
  alejandroperezvalseca and dumbjack);
* Mandrilsquad1441/erdos-resultados, which has no #838 folder;
* Zenodo;
* OEIS, which has no sequence containing 245, 350, 487, 662, 886;
* the live #838 page and all its attempts.

## Update, 1 January 2027: earlier results by adrifdez

The erdosproblemaday.com review of our submission (92awmp) pointed out that **adrifdez** had submitted
**f(15) = 1167** (submission mbbqnb, with the same minimising order type as our witness) and **1501 ≤ f(16) ≤ 1522**
(submission u4nhfq) on 29 December 2026, the day before our submission. Our search of 30 December (listed above) did
not find their repository, `github.com/adrifdez/erdos-results`, folder 838. Their results come first. Our f(15) = 1167
is an independent confirmation: the three minimising order types agree, as the review notes. Our f(16) ≤ 1522 has
the same counts 1, 16, 120, 560, 660, 147, 18 as theirs, and their lower bound 1501 is better than our 1488. The
statements below are left as submitted; read "previous best" and "first bounds for 16 points" with this correction.

## Result

1. **f(15) = 1167.** Every 15 points in the plane with no three collinear determine at least 1167 convex subsets,
   that is 1046 convex polygons. Some 15 points determine exactly 1167. The minimiser `data/witness15.txt` has integer
   coordinates below 10^4. Its counts for sizes 0 to 6 are 1, 15, 105, 455, 495, 87, 9:
   * 455 triangles,
   * 495 convex quadrilaterals,
   * 87 convex pentagons,
   * 9 convex hexagons,
   * nothing larger.

   This settles 1157 ≤ f(15) ≤ 1171 (ktwvp6). The value lies below that upper bound, so the earlier 1171-point set
   is not optimal.
2. **The minimiser is unique up to relabelling and reflection.** Exactly three abstract order types (up to relabelling and
   reflection) have total 1167. One is the witness. Each of the other two has a biquadratic-final-polynomial
   certificate showing that no point set realizes it.
3. **f(16) ≤ 1522**, by an explicit 16-point set with counts 1, 16, 120, 560, 660, 147, 18 (`data/witness16.txt`).
4. **f(16) ≥ 1488.** This follows from f(15) ≥ 1167 by deletion averaging, together with the fact that every 9 points
   contain a convex pentagon (`averaging16.py`).

The 15-point search with budget 594 covers every point set with at most 1170 convex subsets. It ends with 202
abstract order types:

| total | survivors | not realizable (certificate) | realized (exact integer points) | undecided |
|---:|---:|---:|---:|---:|
| 1167 | 3 | 2 | 1 | 0 |
| 1168 | 23 | 16 | 5 | 2 |
| 1169 | 19 | 14 | 3 | 2 |
| 1170 | 157 | 119 | 5 | 33 |

So 15 points can also have exactly 1168, 1169 or 1170 convex subsets (`data/realizations15/`). The undecided cases
do not affect the result.

## Method

### Lower bound for 15 points: light deletion chains (the method of ktwvp6, with a larger budget)

For a set M of m points write c_k(M) for its number of convex k-subsets, and let

    W_m(M) = Σ_{k=4..8} C(15,k)/C(m,k) · c_k(M).

A convex k-subset of M survives in exactly m − k of the m one-point deletions, and C(m−1,k) = C(m,k)(m−k)/m. So the
average of W_{m−1} over the m deletions of M is at most W_m(M) (equal unless m ≤ 8 and M is itself in convex
position). Suppose a 15-point set P has at most T convex subsets.
Then W_15(P) ≤ B := T − 576, because the 576 subsets of size ≤ 3 are always convex and dropping the terms k ≥ 9 only
lowers W. Delete points one at a time, each time choosing a deletion with the least W. This gives a chain
M_3 ⊂ … ⊂ M_15 = P with W_m(M_m) ≤ B for every m.

The search builds these chains upwards from a triangle. It works over **abstract order types**, that is, acyclic
uniform rank-3 oriented matroids up to relabelling and reflection. At each size it keeps every pattern with W_m ≤ B
that extends a kept pattern of the previous size. So every real 15-point set with at most T convex subsets appears at
size 15. Patterns that no point set realizes may also appear.

We take **T = 1170, B = 594**. ktwvp6 used B = 580, which proves 1157. The table of the run is in
`logs/v2_N15_B594_K8_part*.log`:

| size | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| patterns kept | 1 | 1 | 5 | 31 | 265 | 3,826 | 45,555 | 506,913 | 2,821,081 | 4,642,190 | 512,898 | 202 |

The least total among the 202 survivors at size 15 is 1167. So every 15-point set has at least 1167 convex subsets.
Survivor 67, realized by `data/witness15.txt`, has exactly 1167. Together these prove f(15) = 1167. The equality needs
no non-realizability argument, because the least abstract total is itself realized. The certificates are needed only
for uniqueness.

**Extension step** (`src/chain838.cpp`). A new point t is described by its rows R_i = {j : [i t j] > 0} at the old
points i. The lines through i and the other old points cut the directions at i into 2(m−1) sectors, and each sector
gives one possible row. The rows must satisfy antisymmetry (j ∈ R_i exactly when i ∉ R_j) and acyclicity of every
4-subset {i, j, k, t}. At the end, a transitivity test checks that the contraction at t is a rank-2 oriented matroid.
Together these are the oriented-matroid axioms and acyclicity on the subsets that contain t.

**Pruning.** The program uses two exact counting identities from ktwvp6. We re-derived and proved both ourselves
before using them.

* The number of new convex quadrilaterals is Σ_i g_i(R_i), where g_i(R) = C(|R|,2) − Σ_{a∈R} |L_ia \ R| and
  L_ia = {b : [i a b] > 0}.
* The number of new convex pentagons is the number of pairs (old convex quadrilateral h i j k in ccw order, edge i j)
  with j ∈ R_i, h ∈ R_i and k ∉ R_j.

For an undecided row the program takes the least value of c4·g + c5·(pentagons on its edges whose other row is
decided), over the candidate rows still consistent with antisymmetry. On every complete assignment it recounts the new
quadrilaterals and pentagons directly, and stops with an error if either identity fails. That never happened in any
run. W is compared in integers, with the weights scaled by lcm_k C(m,k). At size 15 the full counts of the survivors
come from enumerating their convex sets with bit masks.

**Canonical form.** For each hull vertex, label it 0 and the other points in angular order around it. Take the least
sign string over all hull vertices and both orientations.

### Checks of the search

* **Order types.** With no budget, the program lists 2, 3, 16, 135, 3315 and 158830 abstract order types on 4 to 9
  points. These are the known counts. At 9 points the 158830 include the 13 non-realizable ones.
* **The published run.** With B = 580, two versions of the program reproduce Txena's whole table: 1, 1, 5, 26, 228,
  2675, 27086, 190939, 491451, 165618, 192 and 0 patterns, with the same numbers of complete assignments. One version
  uses only direct incremental counts (`src/chain838_v1.cpp`). The other is the final program. Filtering the
  budget-594 level files to W ≤ 580 also gives the published counts at sizes 11 to 14 (the log records 11 and 12; an independent referee
confirmed 13 and 14: 165618 and 192). (With the least-W deletion
  rule the kept set at size m is exactly {M : W_m(M) ≤ B}, so this filter must work.)
* **Known values** (`selftest_known.py`). For N = 10 and 11, the search with budget
  f(N) − (1 + N + C(N,2) + C(N,3)) − 1 ends with no pattern. With one more unit its least total is exactly f(N), that
  is 245 and 350. For N = 12, the search below 487 ends with 6 abstract order types of total 486. All 6 have
  certificates, and a 12-point set with 487 is included, so the tool chain reproduces f(12) = 487.
* **A second, separately written program** (`src/second838.cpp`):
  * how it works: it assigns the signs [a b t] pair by pair, checks the axioms directly on 4- and 5-subsets, prunes
    only with fully determined quadrilaterals and pentagons, counts by subset growth, and uses its own canonical form;
  * sizes 9 and 10, all parents: its child sets equal the main program's level files;
  * sizes 11, 12 and 13, sampled parents (every 100th at size 10, every 1000th at 11, every 5000th at 12): none of
    its children is missing from the main program's levels (`logs/crosschecks_B594.log`).
* **Completeness probe** (`walk838.py`). Random walks start from four realizations. Each step moves one point and is
  kept only if the set still has at most 1170 convex subsets. The walks made about 29,000 accepted moves and visited
  8 distinct order types, and all 8 are among the 202 survivors. The second program's canonical form and the one in
  `relabel838.py` match them to the same survivors. Four of them were new realizations (survivors 61, 63, 64, 65).
  As a control, the two 1171-point sets (Txena's and ours) are correctly *not* among the survivors.

### Realizability of survivors

*Realizations* (`realize838.py`). The program minimises Σ relu(δ − s_abc·det(p_a, p_b, p_c))² over points in a
square, from random starts. It then rounds to integers and checks every orientation exactly. Only an exact match
counts. `check_survivors.py` checks each realization triple by triple against its survivor and recounts it by brute
force over all 2^15 subsets.

*Certificates of non-realizability* (`bfp838.py`, `verify_bfp.py`). For points p_i = (x_i, y_i, 1), the brackets
[abc] = det(p_a, p_b, p_c) satisfy [abc][ade] − [abd][ace] + [abe][acd] = 0. Suppose the order type fixes the signs of
the three terms and the term T_k has the sign opposite to the other two. Then |T_k| = |T_i| + |T_j|, so
log|T_k| > log|T_i| for both i ≠ k. These are strict linear inequalities in the variables L(abc) = log|[abc]|.

A positive integer combination of them in which every L(abc) cancels gives 0 > 0, so no point set realizes the order
type. This is a biquadratic final polynomial in the sense of Bokowski and Richter-Gebert.

* `bfp838.py` searches for such a combination with a linear program (scipy/HiGHS, used only for the search). It then
  recomputes the multipliers exactly over the rationals.
* `verify_bfp.py` uses integers and the standard library only. It recomputes every sign from the stored chirotope,
  checks that the chosen term is the odd one, and checks that the linear form is identically zero.
* Controls: the 6 abstract 12-point order types of total 486 all get certificates. None of the realizable 15-point
  sets gets one, because their LP is feasible, as it must be. Damaged certificates are rejected
  (`verify_bfp.py --self-test`).

### Upper bound for 16 points

Simulated annealing on integer coordinates (`src/anneal838.cpp`) counts all convex subsets exactly. For 16 points it
reached 1522 in 8 of 11 runs and never went lower. Some of these runs started from a 15-point realization plus one
point. For 15 points the same annealer never got below 1171, while the true minimum is 1167. So 1522 may well not be
optimal.

### f(16) ≥ 1488

For 16 points, Σ_v total(P − v) = Σ_k (16 − k) c_k ≥ 16 · 1167. The subsets of size ≤ 3 contribute 9216 to the left
side and 697 to the total, so Σ_{k≥4} (16 − k) c_k ≥ 9456. Every 9 points contain a convex pentagon (Kalbfleisch,
Kalbfleisch and Stanton 1970), so c_5 ≥ ⌈C(16,9)/C(11,4)⌉ = 35. Minimising Σ c_k under these constraints gives
total ≥ 1488 (`averaging16.py`). Without the pentagon fact the bound is 1485.

## How to check

You need a C++17 compiler and Python 3 (standard library only). `bfp838.py`, `realize838.py` and `walk838.py` also
need numpy and scipy, but only to *find* certificates and realizations. Checking them needs neither.

    ./check.sh            # about 40 s

This script:

* compiles the four programs and checks the checksums;
* verifies the witnesses for 12, 15 and 16 points by brute force;
* counts the order types on 4 to 9 points with both programs;
* runs the known-value self-tests;
* runs `check_survivors.py`, which recounts all 202 survivors from their signs (least total 1167), checks the 14
  realizations triple by triple, checks all 151 certificates exactly, and prints the table above;
* reruns the f(16) averaging.

The searches themselves are rerun with

    FULL=1 ./check.sh     # about 4 CPU hours, up to 2 GB of RAM

This reruns the B = 580 search with both versions (it must reproduce Txena's table) and the decisive B = 594 search.
The B = 594 run must end with "survivors at N=15: 202 ; min full total 1167". Its level-15 file must equal
`data/survivors15_B594.bin` byte for byte, which works because records are sorted and zero-padded.

## Scope and limitations

* The asymptotic question of #838 is not addressed.
* The lower bound f(15) ≥ 1167 is computational. It rests on three things: the chain search, which is not formalized;
  the two counting identities, which are proved and were rechecked on every complete assignment; and the integer
  comparison W_m ≤ B. The search was checked against the published B = 580 table, against the known values f(10),
  f(11) and f(12), and against a separately written second program, which checked the deep levels on samples only.
* The upper bound f(15) ≤ 1167 is a witness with exact integer coordinates. It does not depend on the search.
* f(16) is not determined: 1488 ≤ f(16) ≤ 1522.

## Prior work used

* Txena, ktwvp6 / `iamtxena/erdos-838-partial` (commit 0c4ec66). From their write-up we took the light-deletion-chain
  method, the description of the possible rows, and the counting identities for quadrilaterals and pentagons. We
  implemented all of them separately and did not run or copy their code. We compare our counts with their published
  table.
* R. Arun (weighted deletion chains for small sizes; f(12), f(13), f(14)) and N. Savova (f(10), f(11)). We used their
  values as tests.
* J. Bokowski and J. Richter-Gebert, biquadratic final polynomials, for non-realizability.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. No human has checked the computations by hand.

## License

MIT, see `LICENSE`.

## Independent review

A blind referee with its own code (search, witness counter, certificate checker, annealer) reproduced f(15) = 1167, the uniqueness of the minimising type and every published control. See the submission text for details. Not independently re-run in full: the completeness of the B = 594 run behind the 1168–1170 survivor rows.
