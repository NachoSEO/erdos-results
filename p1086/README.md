# Erdős #1086: explicit lower bounds for g(n), 31 ≤ n ≤ 80

## Statement

Let g(n) be the largest number of triangles of one positive area whose vertices lie in a set of
n points of the plane. Erdős asked for the order of g(n) (Formal Conjectures `Erdos1086.erdos_1086`,
`@[category research open]` on main, checked 30 December 2026). Known: n² log log n ≪ g(n) ≪ n^(20/9).

This repository gives, for every 31 ≤ n ≤ 80, an explicit set of n integer points and the exact number
L(n) of its triangles of one area, so g(n) ≥ L(n). New lower bounds are claimed only for the 37 values
43 ≤ n ≤ 79. For 31 ≤ n ≤ 42 and n = 80 the values are the best we found, but simple public-type sets
(convex lattice sections, a grid with deletions) reach them too. It is a small-n table. It determines
no value of g and says nothing about the growth of g(n).

## Prior state (as of 30 December 2026)

- Exact values g(5), …, g(10) = 7, 12, 18, 28, 36, 48 and lower bounds g(13..16) ≥ 91, 108, 128, 148:
  M. Marquardt, github.com/incrediblecrab/armchair-mathematics, `results/erdos-1086` (main at 76e1911).
- g(11) = 60 and g(12) = 74, Lean proofs by Iban Ameztoy, verified on erdosproblemaday.com
  (submissions pe8poh and 0lw120). Uniqueness of the 48-triangle ten-point set and g(11) ≤ 64:
  Fernando Moreno Ruiz (ggcd2g). 70 ≤ g(12) ≤ 80: Aleznox (mu94df). g(12) ≥ 74: David Balsa (9q9htq).
- Asymptotic constant g(n) ≥ (6e^γ/π² − o(1)) n² log log n from convex lattice sets: aperezlillo (879anz).
- Lower bounds for 17 ≤ n ≤ 30 by annealing on grid subsets, and exact maxima over all subsets of the
  5×5 and 5×6 grids: Juan Beltran, github.com/Mandrilsquad1441/erdos-resultados, folder `erdos1086`
  (commit 4d5a07f, 25 December 2026): 172, 196, 228, 255, 286, 318, 352, 392, 429, 468, 512, 556, 604, 649.
  It was not among the attempts listed on erdosproblemaday.com/problem/1086 on 30 December.
- For n ≥ 31 we found no published value.

### Public-type baseline B*(n)

So that only improvements are claimed, every L(n) is compared with B*(n), the best count of a set
built in a simple, public way. B*(n) is the best of:

1. full convex lattice sections, S = Z² ∩ conv(S), of any shape (as in Erdős–Purdy, Marquardt's
   lattice sections and 879anz), sampled over many convex gauges, over all areas;
2. grids with greedy deletions (for example, at n = 41, the 7 × 7 grid minus 8 points);
3. greedy extension of every public witness for 12 ≤ n ≤ 30 (Marquardt, Beltran): add, one at a
   time, the integer point that maximises the best single-area count;
4. our first baseline, in `data/baseline.txt` from `src/baseline.c`: full a × b grids, "lattice
   hexagons" {(x, y) ∈ Z² : 0 ≤ x ≤ a, 0 ≤ y ≤ b, c ≤ y − x ≤ d} with a, b ≤ 14, and greedy
   extension of the public 30-point set. B* is at least this at every n.

Families 1–3 were computed by the independent referee of this package (see "Independent review").
`data/baseline_sets.txt` holds the best set for each n, and `src/compare.py` recounts every one
exactly and checks its family. The best sets are convex sections for 31 ≤ n ≤ 40, n = 42, 43, 79
and 80; the 7 × 7 grid minus 8 points at n = 41; and greedy extensions of Marquardt's 15-point set
(128 triangles) for 44 ≤ n ≤ 78. We checked several values with our own separate code. n = 35 (914) is a
full convex section. At n = 41, our own greedy deletion from the 7 × 7 grid reaches 1294. At n = 50
(2014) and n = 58 (2794), the start set is an affine image of determinant ±1 of Marquardt's
128-set, and each of the 43 steps is a best single-point addition among the integer points of the
bounding box enlarged by 3.

The convex-section family is sampled, not exhausted, so a stronger simple set may exist. The
n = 80 witness shows this: it is itself a convex section up to an affine map (see below) and
beats the sampled 5661.

## Result

For each n below, `data/witnesses.txt` lists n distinct points of Z² that span exactly L(n) triangles
of doubled area D (area D/2), and no positive area occurs more often in that set. Hence g(n) ≥ L(n).
The n = 67 set (3856) was found by the independent referee and replaces our own set (3855).

| n | L(n) | D | B*(n) | B* set | L(n) − B*(n) | averaging upper bound |
|---|---|---|---|---|---|---|
| 31 | 697 | 2 | 697 | convex section | 0 | 1488 |
| 32 | 748 | 2 | 748 | convex section | 0 | 1641 |
| 33 | 802 | 2 | 802 | convex section | 0 | 1805 |
| 34 | 857 | 2 | 857 | convex section | 0 | 1979 |
| 35 | 914 | 2 | 914 | convex section | 0 | 2164 |
| 36 | 974 | 2 | 974 | convex section | 0 | 2360 |
| 37 | 1033 | 2 | 1033 | convex section | 0 | 2568 |
| 38 | 1095 | 2 | 1095 | convex section | 0 | 2788 |
| 39 | 1160 | 2 | 1160 | convex section | 0 | 3020 |
| 40 | 1227 | 2 | 1227 | convex section | 0 | 3264 |
| 41 | 1294 | 2 | 1294 | 7×7 minus 8 | 0 | 3521 |
| 42 | 1364 | 2 | 1364 | convex section | 0 | 3791 |
| 43 | 1438 | 4 | 1436 | convex section | **2** | 4075 |
| 44 | 1514 | 4 | 1511 | greedy from 15-pt | **3** | 4373 |
| 45 | 1598 | 4 | 1591 | greedy from 15-pt | **7** | 4685 |
| 46 | 1679 | 4 | 1673 | greedy from 15-pt | **6** | 5011 |
| 47 | 1768 | 4 | 1756 | greedy from 15-pt | **12** | 5352 |
| 48 | 1851 | 4 | 1838 | greedy from 15-pt | **13** | 5708 |
| 49 | 1937 | 4 | 1925 | greedy from 15-pt | **12** | 6080 |
| 50 | 2029 | 4 | 2014 | greedy from 15-pt | **15** | 6468 |
| 51 | 2122 | 4 | 2108 | greedy from 15-pt | **14** | 6872 |
| 52 | 2214 | 4 | 2198 | greedy from 15-pt | **16** | 7292 |
| 53 | 2309 | 4 | 2293 | greedy from 15-pt | **16** | 7729 |
| 54 | 2406 | 4 | 2389 | greedy from 15-pt | **17** | 8183 |
| 55 | 2508 | 4 | 2486 | greedy from 15-pt | **22** | 8655 |
| 56 | 2608 | 4 | 2591 | greedy from 15-pt | **17** | 9144 |
| 57 | 2712 | 4 | 2692 | greedy from 15-pt | **20** | 9652 |
| 58 | 2818 | 4 | 2794 | greedy from 15-pt | **24** | 10178 |
| 59 | 2924 | 4 | 2904 | greedy from 15-pt | **20** | 10723 |
| 60 | 3034 | 4 | 3010 | greedy from 15-pt | **24** | 11287 |
| 61 | 3150 | 4 | 3121 | greedy from 15-pt | **29** | 11870 |
| 62 | 3262 | 4 | 3239 | greedy from 15-pt | **23** | 12473 |
| 63 | 3378 | 4 | 3358 | greedy from 15-pt | **20** | 13096 |
| 64 | 3493 | 4 | 3476 | greedy from 15-pt | **17** | 13740 |
| 65 | 3611 | 4 | 3599 | greedy from 15-pt | **12** | 14404 |
| 66 | 3731 | 4 | 3720 | greedy from 15-pt | **11** | 15089 |
| 67 | 3856 | 4 | 3843 | greedy from 15-pt | **13** | 15796 |
| 68 | 3983 | 4 | 3968 | greedy from 15-pt | **15** | 16525 |
| 69 | 4109 | 4 | 4094 | greedy from 15-pt | **15** | 17276 |
| 70 | 4240 | 4 | 4223 | greedy from 15-pt | **17** | 18049 |
| 71 | 4374 | 4 | 4354 | greedy from 15-pt | **20** | 18845 |
| 72 | 4510 | 4 | 4489 | greedy from 15-pt | **21** | 19664 |
| 73 | 4650 | 4 | 4623 | greedy from 15-pt | **27** | 20506 |
| 74 | 4787 | 4 | 4760 | greedy from 15-pt | **27** | 21372 |
| 75 | 4928 | 4 | 4901 | greedy from 15-pt | **27** | 22262 |
| 76 | 5064 | 4 | 5046 | greedy from 15-pt | **18** | 23176 |
| 77 | 5208 | 4 | 5193 | greedy from 15-pt | **15** | 24115 |
| 78 | 5354 | 4 | 5339 | greedy from 15-pt | **15** | 25079 |
| 79 | 5501 | 4 | 5494 | convex section | **7** | 26068 |
| 80 | 5662 | 12 | 5661 | convex section | 1 (no claim, see below) | 27083 |

New lower bounds are claimed for the 37 values 43 ≤ n ≤ 79 (bold). The margin over B* is 2 at
n = 43, 3 at n = 44 and 6 to 29 for 45 ≤ n ≤ 79. For 31 ≤ n ≤ 42 the witnesses only match simple
sets: convex lattice sections, and at n = 41 the 7 × 7 grid minus 8 greedy deletions. They are
best-found values with no novelty claim. At n = 80 the witness is an affine image of a full convex
section of Z² (below), so it is a simple set as well, and it is not claimed either.

Observation from the search (descriptive only, nothing proved):

- The best doubled area found is 2 up to n = 42 and 4 for 43 ≤ n ≤ 79.
- Over all lattice sets, the best count for doubled area kD is at least the best count for D, since
  (x, y) ↦ (x, ky) maps one kind of set to the other.
- Z² minus one coset of 2Z² is an affine image of the kagome lattice (the triangular lattice minus
  one coset of twice itself). Every one of the 37 witnesses with D = 4 (43 ≤ n ≤ 79) misses exactly
  one class of Z² mod 2, so it lies in such a set.
- This structure is not new. The public witnesses for 12 ≤ n ≤ 17 (Marquardt's 74, 91, 108, 128
  and 148, and Beltran's 172) already lie in such a set, at D = 2; each is even convex within it.
  Greedy extension of Marquardt's 15-point set stays in one, and it switches to D = 4 at n = 44
  (that is part of B*). What the witnesses add is larger sets at D = 4 inside that lattice for
  43 ≤ n ≤ 79.
- 28 of the 37 are convex within their set (K ∩ conv(S) = S, where K is Z² minus the missing class).
  The exceptions are n = 45, 46, 50, 72, 73, 74, 77, 78 and 79.
- The n = 80 witness lies in the index-2 lattice x + y odd and has doubled area 12. The map
  (x, y) ↦ ((x + y − 1)/2, (x − y − 1)/2), of determinant 1/2, takes it to a full convex section
  of Z² with 5662 triangles of doubled area 6.
- `src/compare.py` checks the classes mod 2, the 28 convex sets and the n = 80 map. We checked the
  public 12- to 17-point sets (read as data from the commits above) with our own code outside this
  repository.

## Method

Search only; no part of the claim depends on it.

- `src/anneal.c`: simulated annealing over n-point subsets of a square box of Z² for a fixed doubled
  area D. A move shifts one point to a free cell near itself or near another point; the change in the
  count is computed exactly from the O(n²) pairs of the other points, and a full O(n³) recount of the
  final set must agree, or the program aborts.
- Random starts (1 to 3 restarts of 10⁷ or 2·10⁷ steps per run): D = 2 for 27 ≤ n ≤ 64, two
  independent runs per n; D = 4 and D = 6 for 27 ≤ n ≤ 80; D = 12 for n = 50, 51 and 72 ≤ n ≤ 80.
- Seeds: the lattice hexagons of the first baseline, and every set found, also mapped by
  (x, y) ↦ (x, 2y) and (x, 3y) to seed the areas 2D and 3D.
- `src/polish.py`: for each n and D, the annealer is restarted at low temperature from the best set
  for n, from the best set for n − 1 plus its best extra point, and from the best set for n + 1 minus
  its cheapest point, in one pass upwards in n and one downwards. Rounds: D = 2 for 27 ≤ n ≤ 62;
  D = 4 for 40 ≤ n ≤ 80 (twice); D = 6 and 12 for 58 ≤ n ≤ 80; D = 6, 8 and 12 for 70 ≤ n ≤ 80
  (stopped part-way through the downward pass).
- Controls: for 27 ≤ n ≤ 30 the random-start runs reproduce the public values 512, 556, 604, 649 and
  find nothing better. For 27 ≤ n ≤ 44 the two independent D = 2 runs end at the same value for
  every n.
- The n = 67 witness is not from this search. The independent referee found it, among sets convex
  within Z² minus one class mod 2.

Total compute was about 2.3 CPU hours on an Apple M4.

## How to check

Python 3, standard library only:

```
sh run.sh            # both verifiers and their negative controls, then src/compare.py; under a minute
sh run.sh baseline   # also rebuild data/baseline.txt (needs a C compiler and network for the public set)
```

- `check.py` (integer determinants): n points, all distinct; the number of triples with
  |det(q − p, r − p)| = D equals the stated count; no other positive value of |det| is more frequent;
  the counts agree with `data/table.txt`. `--self-test` checks g(8) = 28 on the 3 × 3 grid minus its
  centre, 74 on Marquardt's 12-point set (and rejects 75), 70 on the 4 × 3 grid, and rejects
  count ± 1, a wrong area, a repeated point, a wrong n and a moved point; it also checks that a
  unimodular map keeps a count and that scaling y by 3 multiplies the area by 3.
- `verify2.py`, written separately by the same agent: exact rationals (`fractions.Fraction`), shoelace
  areas, and a count through pairs: for each pair {p, q} it tallies the areas of pqr over the other
  points, so each triangle is seen three times. It accepts a witness only if the tally for area D/2 is
  3 × count and no other area has a larger tally. `--self-test` rejects count + 1, half the area, a
  dropped point, a duplicated point and a point moved by 1/7, and accepts an affine image of
  determinant 1/2 at half the area.
- `src/compare.py`: recounts every set of `data/baseline_sets.txt` with `check.py`'s exact test and
  checks its family (full convex section; 7 × 7 grid minus 8 points; greedy chain that starts from a
  128-triangle 15-point set and adds one point per line). It prints the table above and checks the
  kagome remark and the n = 80 map.

## Scope

- Lower bounds only, by explicit sets. Nothing here bounds g(n) from above. The averaging bound
  g(n) ≤ ⌊n g(n−1)/(n−3)⌋ from g(12) = 74 (standard; last column) is far away.
- The values are the best our search (and, at n = 67, the referee's) found, not maxima over all
  sets, and not even over the lattice.
- No exact value of g is claimed, and the growth question is untouched.

## Files

- `data/witnesses.txt` — one line per n: `n D count x,y x,y …`
- `data/table.txt` — `n L(n) D`
- `data/baseline_sets.txt` — the best public-type set for each n: `n D count family x,y …`
- `data/baseline.txt` — output of `src/baseline.c` (our first baseline: grid, hexagon, greedy-30)
- `check.py`, `verify2.py`, `run.sh`
- `src/anneal.c`, `src/polish.py`, `src/collect.py`, `src/baseline.c`, `src/compare.py`

## EPAD review (2 Jan 2027)

erdosproblemaday.com's AI review of this submission (f7a27e) marked it **VERIFIED**: all 50 sets recount exactly with
its own code. It added a caution we pass on: random convex cuts of the grid with one class mod 2 removed, with no
optimisation, already give our value at 23 of the 37 new n and come within 6 at the rest. So the margins over the
baseline above are smaller against that family, and the table is best described as built mainly from kagome-lattice
sections. Review: https://erdosproblemaday.com/submission/f7a27e

## Independent review

A blind referee, a separate Claude session that did not run our code, rechecked the package with its
own programs. It confirmed all 50 witnesses exactly. It found that simple public-type sets reach
L(n) for every 31 ≤ n ≤ 42, and it computed the public-type baseline B* used above. It also found
the n = 80 affine fact and a better n = 67 set (3856 against our 3855). As a result this version
claims 37 values instead of 46, states the margins over B*, broadens the baseline and adopts the
referee's n = 67 set, with credit. We rechecked the referee's sets and several B* values with our
own code (see "Public-type baseline").

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code,
ran it and wrote the text. The n = 67 witness and the baseline sets in `data/baseline_sets.txt` come
from the independent referee, another Claude session, and we recounted them with our own code. No
human has checked the computations. We did not run anyone else's code, the referee's included. The
public 30-point set is read as data only, at the commit given above.

## License

MIT, see `LICENSE`.
