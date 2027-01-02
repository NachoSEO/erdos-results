# Erdős Problem #604: 14 new locally k-distance sets in the triangular lattice, and new upper bounds for the pinned distance function f(n) at 28 values of n between 38 and 138

**Finite partial result.** These are explicit point sets, so they give upper bounds only. They say
nothing about the asymptotic questions of #604: the n^(1-o(1)) form (proved by OpenAI, 2026) and the
n/sqrt(log n) form (open).

## The statement and the finite function

For a finite set A in the plane and a point x of A, the *pin count* of x is the number of distinct
nonzero distances |x - y| with y in A. Following the Formal Conjectures file for #604
(`pinnedDistinctDistances`, where d(x, x) = 0 is not counted), let

    f(n) = min over n-point sets A of max over x in A of the pin count of x,
    L(k) = max size of a planar set in which every point has pin count <= k
           (a *locally k-distance set*, in the terms of Nozaki and Shinohara).

A subset of a locally k-distance set is again one, so f(n) = min{k : n <= L(k)} and L is
non-decreasing. Every k-distance set (k distinct distances in total) is a locally k-distance set.
If d(x, x) = 0 is counted, as the original wording allows, add 1 to every f-value below.

## What was known

- **Small n.** This site's working report on #604 gives f(n) exactly for n <= 10, using
  Nozaki and Shinohara's L(2) = 5 and L(3) = 8 (arXiv:0906.0199) and a 10-point locally
  4-distance set; f(11) is in {4, 5}.
- **n = 11 to 34.** David Balsa, submission utt59f (VERIFIED, 28 Dec 2026),
  repository davidbp87-droid/erdos-604-pinned-upper-bounds-11-34 (commit 477ec8f): explicit
  triangular-lattice sets giving f(n) <= 5, ..., 14 for n = 11 to 34. All but f(28) <= 12 follow from
  known k-distance sets; his 28-point set is locally 12-distance with 13 distances in total.
- **Large k-distance sets in the triangular lattice**, which give L(k) >= their size:
  Erdős and Fishburn, *Maximum planar sets that determine k distances*, Discrete Math. 160 (1996);
  T. Ahmed and H. Snevily, *Sparse distance sets in the triangular lattice*, Electron. J. Combin.
  20(4) (2013) #P33, lower bounds for g(k) for every 14 <= k <= 50 (Section 2.2);
  L.-R. Bao and W.-H. Yu, *Constructions of large m-distance sets on triangular lattice*,
  arXiv:2509.00880, sets for m = 7 to 34 (Sections 3.3 and 4.3).
- **Pin counts of the published figures.** A published k-distance set can have largest pin count
  below k. The point sets of the figures in Ahmed and Snevily's Section 2.2 (all of k = 14 to 50)
  and of Balaji et al. (arXiv:1911.11688) were extracted by the blind referee (see "Independent
  review"); we recomputed their pin counts from that extraction. Only one raises a value: the
  49-point figure for g(20) >= 49 has largest pin count 19, so L(19) >= 49 and f(49) <= 19 (their
  set; the pin count is not stated in the paper). A congruent copy is `data/as2013_g20_figure.json`,
  checked by both verifiers.
- **The baseline used here.** For each k, the previous lower bound for L(k) is the largest of all
  those sizes at any k' <= k, with 49 at k = 19 from the figure above (file `data/baseline.json`,
  with the source of each value). The previous upper bound for f(n) is the least k whose baseline
  is >= n. We found no table of f(n) beyond n = 34. For k >= 13 the only published set we found that
  is locally k-distance and larger than the known k-distance sets is that A-S figure at k = 19
  (searches listed in "Novelty check").

## Result

**Theorem (finite, by explicit sets).** For each row of the first table there is a set of n points of
the triangular lattice in which every point has pin count at most k, and n is larger than every
previously known lower bound for L(k). The coordinates are in `data/sets.json`.

| k | new set size n | previous best (k' <= k) | source of previous | distances in total |
|---|---|---|---|---|
| 16 | **39** | 37 | Bao-Yu 2025 (k=16) | 17 |
| 20 | **50** | 49 | Ahmed-Snevily 2013, Bao-Yu 2025 (k=20) | 21 |
| 25 | **66** | 64 | Ahmed-Snevily 2013 (k=25) | 26 |
| 29 | **78** | 75 | Bao-Yu 2025 (k=29) | 31 |
| 31 | **82** | 80 | Ahmed-Snevily 2013 (k=31) | 32 |
| 36 | **97** | 96 | Ahmed-Snevily 2013 (k=36) | 37 |
| 40 | **111** | 109 | Ahmed-Snevily 2013 (k=40) | 43 |
| 41 | **114** | 109 | Ahmed-Snevily 2013 (k=41) | 43 |
| 42 | **117** | 115 | Ahmed-Snevily 2013 (k=42) | 44 |
| 43 | **118** | 115 | Ahmed-Snevily 2013 (k=43) | 46 |
| 45 | **125** | 124 | Ahmed-Snevily 2013 (k=45) | 47 |
| 46 | **129** | 127 | Ahmed-Snevily 2013 (k=46) | 47 |
| 47 | **132** | 129 | Ahmed-Snevily 2013 (k=47) | 49 |
| 49 | **138** | 135 | Ahmed-Snevily 2013 (k=49) | 51 |

None of these sets is a k-distance set: each has 1 to 3 more distances in total than any single point
sees. They show that, for these k, the extremal locally k-distance sets are strictly larger than the
best k-distance sets known (as was already the case at k = 12, by Balsa's 28-point set, and at
k = 19, by the Ahmed-Snevily figure).

**Corollary (new upper bounds for f).** f(n) <= k for every n <= L(k). Against the baseline this
improves the upper bound for f(n) at the following 28 values of n (the full table for
38 <= n <= 141, the range where a published baseline exists, is `data/table.json`):

| n | f(n) <= (new) | previous |
|---|---|---|
| 38 | 16 | 17 |
| 39 | 16 | 17 |
| 50 | 20 | 21 |
| 65 | 25 | 26 |
| 66 | 25 | 26 |
| 76 | 29 | 30 |
| 77 | 29 | 30 |
| 78 | 29 | 30 |
| 81 | 31 | 32 |
| 82 | 31 | 32 |
| 97 | 36 | 37 |
| 110 | 40 | 42 |
| 111 | 40 | 42 |
| 112 | 41 | 42 |
| 113 | 41 | 42 |
| 114 | 41 | 42 |
| 116 | 42 | 44 |
| 117 | 42 | 44 |
| 118 | 43 | 44 |
| 125 | 45 | 46 |
| 128 | 46 | 47 |
| 129 | 46 | 47 |
| 130 | 47 | 48 |
| 131 | 47 | 48 |
| 132 | 47 | 48 |
| 136 | 49 | 50 |
| 137 | 49 | 50 |
| 138 | 49 | 50 |


The bound drops by 2 at n = 110, 111, 116 and 117, by 1 at n = 112, 113 and 114, and not at all at
n = 115 (f(115) <= 42 was already known). No lower bound for f(n) and no optimality is claimed for
any n >= 11.

## Method

The sets were found by simulated annealing (`search/pin_sa.c`), a standard local-search method. The
pool is the M lattice points nearest to a centre (a lattice point, the centroid of a unit triangle,
or the midpoint of a unit edge), with M about 2.2n to 2.5n. The state is an n-subset of the pool. The
cost is the sum over the chosen points of max(0, pin count - k). A move swaps one chosen point with
one unchosen point; the pin counts are kept up to date in O(M) time per move. For each k the driver
scripts (`search/drive*.sh`) start at n = baseline + 1 and increase n while a zero-cost set is found
(1 to 3 seeds per centre, 6 to 25 million moves per run). About two hours of CPU were used in all.
The search proves nothing; only the sets matter, and they are checked exactly.

**Structure of the sets** (`structure.py` recomputes it, with exact rational arithmetic). All are
lattice discs or close to them. Four are exact discs: k = 36, n = 97 is the disc of squared radius
27 around a lattice point; k = 29, n = 78 and k = 41, n = 114 are the discs of squared radius 64/3
and 91/3 around the centroid of a unit triangle; k = 16, n = 39 is the 39-point disc around its own
centroid (not a symmetric centre). Measured around the set's centroid, most of the others are a
disc minus a few points: k = 31 is the 83-point disc minus 1, k = 46 the 131-point disc minus 2,
k = 25 the 69-point disc minus 3, k = 40 the 114-point disc minus 3 (the disc of k = 41), k = 42 the
123-point disc minus 6, and k = 20, 43, 45, 47 and 49 are discs minus 7 to 9 points. This fits the
conjecture of Balaji, Edwards, Loftin, McHaro, Phillips, Rice and Tsegaye (*Lattice configurations
determining few distances*, arXiv:1911.11688, Section 4) that lattice discs, or efficient subsets of
them, are the optimal configurations within the lattice for few distinct distances. They count
distances in total, not pin counts, and their data start near n = 1500. What these sets add is
that their largest pin count is 1 to 3 below their total number of distances, which is enough to
beat the published k-distance sets at these k.

## How to check

    ./run.sh            # or: python3 -I verify.py --self-test && python3 -I verify2.py --self-test

Python 3 standard library only, a few seconds.

- `verify.py` works in axial coordinates: the point (q, r) is q(1, 0) + r(1/2, sqrt(3)/2), and the
  squared distance of a difference (a, b) is the integer a^2 + ab + b^2. For each set it checks that
  the points are distinct, that the largest pin count is exactly k, and the stated number of
  distances in total. It checks that n beats the baseline, then rebuilds the f(n) table from
  `data/sets.json` and `data/baseline.json` and compares it with `data/table.json`. Negative
  controls (`--self-test`): for every set, claiming k - 1 is rejected, a duplicated point is
  rejected, and adding a neighbouring lattice point raises the pin count above k (42 controls).
  It also checks the baseline figure (largest pin count 19, 20 distances in total).
- `verify2.py` was written separately by the same agent. It uses Cartesian coordinates
  (X, Y) = (2q + r, r), so that 4|P - P'|^2 = (X - X')^2 + 3(Y - Y')^2. It also groups
  floating-point distances (math.hypot) and requires the two groupings to agree. Its controls with
  k - 1 must all be rejected. It also checks the baseline figure.
- `structure.py`: the disc description above (informational).

## Scope

- Upper bounds for f(n) at specific n, from explicit sets. Nothing about lower bounds, optimality
  or the asymptotics of #604.
- The comparison is with the published sets we found (listed above). Our search is limited to
  subsets of the triangular lattice near a centre; better sets may exist, on or off the lattice.
- For k = 13 to 15, 17 to 19, 21 to 24, 26 to 28, 30, 32 to 35, 37 to 39, 44, 48 and 50 the search
  found nothing larger than the baseline (at k = 19 it found 49 points, a copy of the A-S figure).
  That is a statement about this search, not a proof.

## Novelty check (30 Dec 2026)

- erdosproblemaday.com: the #604 page and its eight submissions (asymptotic notes by JOrmazabal,
  the Lean replay 2j4j9t, Balsa's utt59f) and the site's working report on #604 (n <= 10 and the
  square grid).
- GitHub: repository and code searches for "erdos 604", "erdos-604", "erdos604", "pinned distance"
  lattice and "locally k-distance"; the latest repositories of davidbp87-droid, backlands420 and
  Mandrilsquad1441 (erdos-resultados has no erdos604 folder). Only Balsa's n <= 34 table concerns f(n).
- Zenodo API: "pinned distance", "k-distance set", "erdos 604"; none tabulates f(n) or locally
  k-distance sets.
- Literature: Nozaki and Shinohara (locally k-distance sets, k <= 3 in the plane), Erdős and
  Fishburn (1996), Ahmed and Snevily (2013), Balaji et al. (2019), Bao and Yu (2025), web searches
  for locally k-distance and pinned small sets. This is a search, not a proof of priority.

## Independent review

A blind referee (a separate Claude session that did not see our search) checked the previous
version, which had 15 sets: it verified all 15 with exact integer arithmetic; extracted the point
sets of the figures in Ahmed and Snevily's Section 2.2 from the PDF (all 36 figures reproduce their
published labels) and computed their pin counts; found that our former k = 19 set (n = 49) is
congruent to their figure for g(20) >= 49, whose largest pin count is 19, so that set is not new; and
ran its own annealing and disc search, which reach but never beat the remaining 14 sets. Its
verdict was "downgrade". This version removes k = 19 (we confirmed the congruence), counts the A-S
figure in the baseline, corrects the n = 110 to 117 sentence and discloses the disc structure.

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (n9d998) marked it **VERIFIED**: it checked all 14 sets with its
own exact code and recomputed the 28 improved bounds. It added a point we pass on: plain lattice discs already reach
our size at k = 16, 29, 36, 41 and 43, beat the published figures at k = 25, 46, 47 and 49, and on their own give 14
of our 28 new bounds (for k = 43, n = 118, the disc about (1/2, 1/6) in our axial coordinates). So about half of the
improvements over the published figures come from discs alone, and the rest from our search. Review:
https://erdosproblemaday.com/submission/n9d998

## What is new here

The 14 point sets, the resulting improvements of the upper bound for f(n) at 28 values of n, and the
f(n) table for 38 <= n <= 141 measured against the combined published baseline (including the pin
count of the A-S g(20) figure). Not new: the definitions and the reduction f(n) = min{k : n <= L(k)}
(Nozaki and Shinohara; this site's report), lattice discs as candidates (Erdős and Fishburn; Balaji
et al.), simulated annealing, and every baseline value.

## Files

- `data/sets.json`: the 14 sets (k, n, total distances, axial coordinates).
- `data/baseline.json`: previous lower bounds for L(k) with sources.
- `data/as2013_g20_figure.json`: a congruent copy of the Ahmed-Snevily 49-point figure (max pin 19).
- `data/table.json`: rows [n, new upper bound, previous upper bound] for 38 <= n <= 141.
- `verify.py`, `verify2.py`, `structure.py`, `run.sh`: checks and the disc description.
- `search/`: the annealing program, the driver scripts, the baseline file they read, and
  `assemble.py`, which builds the data files from the search output.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the
approach, wrote the code, ran the searches and the checks, and wrote this text. No human has checked
the sets by hand; both verifiers are AI-written.

## License

MIT (see LICENSE).
