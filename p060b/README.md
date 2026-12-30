# Erdős #60: h(28) = h(29) = 3, and h(34) = 3 conditional on the completeness of the Afzaly–McKay list L(33, 96)

Let ex(n; C₄) be the largest number of edges in an n-vertex graph with no 4-cycle, and let

> h(n) = the least number of 4-cycles (as subgraphs, not necessarily induced) in a graph on n vertices with ex(n; C₄) + 1 edges.

Erdős Problem #60 asks whether every graph with n vertices and more than ex(n; C₄) edges contains ≫ n^{1/2} copies of C₄. h(n) is the small-n version of that question. This repository computes three more exact values.

The asymptotic question has a Lean-verified disproof (Howe–Huffman–Kohlmeyer–Kruer, Palomar PALOMAR-2026-12-09-000059); Formal Conjectures tags `erdos_60` 'research solved' since PR #9348 (merged 30 Dec 2026). This is only the small-n table.

## Prior state

- [42bexr](https://erdosproblemaday.com/submission/42bexr) (backlands420, VERIFIED 23 Dec 2026): a table of h(n) for small n, with **2 ≤ h(n) ≤ 3** left open at n = 20, 21, 23, 28, 29, 34, 35. Its lower bounds come from the Afzaly–McKay census of extremal C₄-free graphs.
- [nww4cf](https://erdosproblemaday.com/submission/nww4cf) (ours, Nacho Mascort, VERIFIED 30 Dec 2026; repository [NachoSEO/erdos-60-h-values](https://github.com/NachoSEO/erdos-60-h-values), commit 079e27b): h(20) = h(21) = h(23) = 3. Its public review lists n = 28, 29, 34, 35 as still open in that table (2 or 3). In the verdict email, the site's reviewer of nww4cf noted that restricting each level by minimum degree helped their own enumerator. That idea is the starting point of the method here.

## Result

| n | ex(n) | \|L(n, ex)\| | \|L(n, ex−1)\| | min #C₄, L(n,ex) + 1 edge | min #C₄, L(n,ex−1) + 2 edges | h(n) |
|---|---|---|---|---|---|---|
| 28 | 76 | 1 | 23 | 3 | 3 | **3** |
| 29 | 80 | 2 | 44 | 3 | 3 | **3** |
| 34 | 102 | 1 | 7 | 3 | 3 | **3**, conditional on the completeness of the Afzaly–McKay list L(33, 96) (and ex(33) = 96; ex(34) = 102 follows from it) |

L(n, e) is the set of C₄-free graphs with n vertices and exactly e edges, up to isomorphism. The lists are in `lists/`. Graphs with exactly 3 four-cycles and ex(n)+1 edges are in `witnesses.txt`.

So 2 ≤ h(n) ≤ 3 is closed at n = 28 and 29, and at n = 34 under the stated condition. h(28) and h(29) are exhaustive computations whose only outside input is nauty. h(34) also takes the Afzaly–McKay list of the 18 extremal graphs on 33 vertices as input. n = 35 is not settled (see Scope).

## Reduction

Suppose G has ex(n)+1 edges and c ≤ 2 four-cycles. If c ≤ 1, or the two 4-cycles share an edge, delete one edge. Otherwise delete one edge of each. The result is a C₄-free spanning subgraph G′ with ex(n) or ex(n)−1 edges. So G is some G′ ∈ L(n, ex) plus one edge, or some G′ ∈ L(n, ex−1) plus two edges. If every such augmentation has at least 3 four-cycles, then h(n) ≥ 3, and one augmentation with exactly 3 gives h(n) = 3.

Counting (`check.py`): adding a non-edge uv to a C₄-free graph creates exactly (A³)_{uv} four-cycles. For two added edges the count is computed in two independent ways on every pair, and the two must agree. Method 1 recomputes A³ after the first edge. Method 2 uses (A³)_{e₁} + (A³)_{e₂} plus the 4-cycles through both new edges. The minimising witnesses are recounted by brute force over all 4-sets.

## Building the complete lists L(n, e)

Every step below is lossless: each one keeps every graph in the target set. The proofs are short, and the docstrings of the code repeat them.

**(1) Minimum-degree split.** If G ∈ L(n, e) has minimum degree d and x is a vertex of degree d, then G − x ∈ L(n−1, e−d), and e − ex(n−1) ≤ d ≤ ⌊2e/n⌋. So the graphs of minimum degree d are the minimum-degree-d one-vertex extensions of the complete list L(n−1, e−d). `c4ext ext` does this extension. The new vertex x gets a set S of d old vertices, with no two of them sharing a neighbour, and S must contain every old vertex of degree d−1. Isomorph rejection is by canonical construction path: a graph is accepted only if x lies in the orbit of the canonical deletion vertex, and siblings are deduplicated by canonical form (nauty).

**(2) Pruned levels (the minimum-degree restriction from the nww4cf verdict email).** Removing a minimum-degree vertex x (degree d) from G gives H = G − x with minimum degree ≥ d−1. At most d vertices of H have degree d−1, namely neighbours of x, and no two of them have a common neighbour, since that would give a 4-cycle through x. Define C(n, e, k) as the C₄-free graphs with minimum degree ≥ k+1, or with minimum degree k and at most k+1 vertices of degree k, pairwise without common neighbours. Then C(n, e, k) is the union over d of the extensions of C(n−1, e−d, d−1). `gen.py` builds the levels from n ≤ 10 (geng -f) upwards, each with the smallest k any request needs. Max degree is also capped. If G has a vertex of degree D, then e ≤ D + ⌊D/2⌋ + (n−1−D) + ex(n−1−D) (see (4)), and induced subgraphs only lose degree.

**(3) Degree-vector reachability (`reach.py`).** Read upwards, a minimum-degree chain obeys simple rules on the degree vector (c₀, …, c_Δ). The new vertex has degree d ≤ δ+1, and every vertex of degree < d joins it. Its neighbours have degree ≤ Δ−1, and the edges never exceed ex(j). `reach.py` decides exactly, by memoised search over all moves, whether a degree vector can still reach the requested top (edge count, final min degree, and at most `maxtop` vertices of degree Δ: a vertex of degree Δ stays at Δ). Levels keep only graphs whose vector can. This is a relaxation of the real chain, so it is lossless.

**(4) Max-degree star decomposition (`star.c`, `star_run.py`).** Run directly up to L(28, 75), the pruned and filtered chain reached about 3·10⁸ graphs at level (19, 37) before we stopped it, so the final lists are built differently. Let v have maximum degree D, Y = N(v) and R = G − N[v] (r = n−1−D vertices). C₄-freeness forces three things. Y spans a matching (m ≤ ⌊D/2⌋ edges). Each vertex of R has at most one neighbour in Y. The sets A_i = N(y_i) ∩ R are disjoint. Then e = D + m + Σ|A_i| + e(R). G is C₄-free if and only if R is C₄-free, no two vertices of one A_i have a common neighbour in R, and there is no R-edge between A_i and A_j for a matched pair y_i y_j. A vertex of R loses at most one edge, so R has minimum degree ≥ δ(G) − 1, and e(R) ≥ e − D − ⌊D/2⌋ − r. A vertex of R with R-degree D cannot be in any A_i, so there are at most r − (e − D − ⌊D/2⌋ − e(R)) of them. For each D, `star_run.py` builds the needed R-levels with `gen.py` (these constraints become top requests). Then `star` rebuilds every G by a search over the A_i, with symmetry breaking on Y only: matched pairs are opened in order, first member first, and unmatched vertices in order. Every output is rechecked: n vertices, e edges, no 4-cycle, degrees in [δ, D]. Duplicates are removed with `labelg`.

**(5) Nested star (n = 29).** For the minimum-degree ≥ 5 part of L(29, 79), the R-graphs (22 vertices, minimum degree ≥ 4) are themselves built by the star method, `star_run.py --only --dmin 4 --dmax D [--maxtop T]`.

### What was run

- **L(28, 76) and L(28, 75):** star with δ ≥ 76−71 = 5 and δ ≥ 75−71 = 4. For D = 6 the R-levels are L(21, 45..50) and for D = 7 they are L(20, 45..46). The largest pruned level is 27,788,452 graphs at C(19, 38, k=2), and L(21, 45) with δ ≥ 3 and Δ ≤ 5 has 25,257,423 graphs. Results: |L(28, 76)| = 1 and |L(28, 75)| = 23 (191 raw solutions, all with D = 6).
- **L(29, 80):** δ ≥ 4, with R-levels L(22, 49..52) and L(21, 49..50). Result: 2.
- **L(29, 79):** split by minimum degree. δ = 3 gives the 3-extensions of L(28, 76): 3 graphs. δ = 4 gives the 4-extensions of L(28, 75): 41 graphs. For δ ≥ 5 we have D = 6. (D = 7 is impossible: the A_i would need ≥ 4D − 2⌊D/2⌋ = 22 vertices of R, and R has 21.) For D = 6 the R-lists are L(22, 48) with δ ≥ 4 and Δ ≤ 5 (18,158,592 graphs), and L(22, 49..52) with δ ≥ 4 and at most e_R − 48 vertices of degree 6 (1,560,069 / 38,574 / 425 / 7). The D = 7 case was run anyway, with R-lists L(21, 48..50) (84 / 2 / 1 graphs), and gives nothing. The star step (about 1.1·10¹¹ search nodes) finds **no** graph with δ ≥ 5. So |L(29, 79)| = 44.
- **L(34, 102) and L(34, 101):** ex(33) = 96, so δ(G′) ≥ 101 − 96 = 5 = ⌊202/34⌋, and every G′ ∈ L(34, 101) is a 5-extension of L(33, 96). Similarly L(34, 102) consists of the 6-regular 6-extensions of L(33, 96). Starting from the 18 census graphs: |L(34, 101)| = 7 and |L(34, 102)| = 1. The latter is the census graph.

Most steps take minutes on 4 cores. The longest are the n = 29 R-lists (about 20 minutes, mostly L(22, 48)) and the n = 29 star step (about 10 minutes).

## Controls

All comparisons are as sets of isomorphism classes (`sameset.py`, labelg canonical forms).

- **Afzaly–McKay census.** The star method gives L(n, ex(n)) for n = 20…29, and these equal McKay's files as sets: 1, 1, 13, 1, 20, 9, 8, 7, 1, 2 graphs. L(34, 102) also equals the census file.
- **ex(n) itself** (`verify_ex.py`, `logs/verify_ex.log`). The values ex(n) for n ≤ 29 are re-derived by induction with this code, where each step only uses ex(m) for m < n. For n ≤ 10 geng -f is used directly. For n ≥ 11, L(n, ex) is nonempty, and L(n, ex+1) is empty either by counting or because the needed min-degree extensions of complete lists do not exist. All values match the literature: Clapham–Flockhart–Sheehan (n ≤ 21), Yuansheng–Rowlinson (n ≤ 31), the Afzaly–McKay table and OEIS A006855. For n = 35, L(35, 107) is empty from our L(34, 101) and L(34, 102).
- **Earlier verified lists.** Our L(20, 45), L(21, 49) and L(23, 55) are identical to the lists of nww4cf, which were made with a different, unpruned generator (16, 4 and 85 graphs). L(22, 51) has 958 graphs and L(22, 52) has 13, matching the unpruned counts there. The final step reproduces **h(20) = h(21) = h(23) = 3 and h(22) = 1** (`logs/check_*.log`).
- **Two decompositions of L(28, 75).** The 4-extensions of L(27, 71) (19 graphs) together with a star run restricted to δ ≥ 5 (4 graphs) give the same 23 classes as the direct star run. For L(29, 80), the 4-extensions of L(28, 76) give 2 graphs and the δ ≥ 5 star run gives 0, which matches the census.
- **Chain vs nested star.** On the overlap of their constraints, the R-lists for n = 29 built by the nested star equal those built by the pruned chain (`gen.py`): 751,438 + 29,213 + 398 + 7 graphs.
- **Small n against plain geng -f** (`controls_small.py`, `logs/controls_small.log`). The unpruned chain equals geng for L(n, e), n = 11…15, e = ex−3…ex. The pruned chain with the reach filter gives the right top levels for n = 14, 15, 16. Each of its intermediate levels equals geng's output passed through the same class, degree and vector filter. The star method equals geng for (14, 26), (14, 27), (15, 28), (15, 29), (15, 30), (16, 31), (16, 32), (16, 33), and so does the fully nested star (`--nested`) for (15, 28) and (16, 31) and, against our earlier list, L(23, 55). Also, C(14, 21, k=2) from the chain equals the 59,460 graphs that remain when the 639,414 outputs of geng -f -d2 are passed through the class filter.
- **Counting code** (`check.py --self-test`). It recovers the known 4-cycle counts of C₄, K₄, K₅, K₃,₃, Q₃ and Petersen. (A³)_{uv} agrees with brute force on every non-edge of 20 random C₄-free graphs, and both two-edge methods agree with brute force on 3,000 random pairs. For n = 7, 8, 9 the reduction gives the same min(3, ·) as brute force over all graphs with ex+1 edges. Negative controls: the list check rejects a wrong edge count, a graph with 4-cycles, and an isomorphic duplicate.

## How to check

Requires Python 3 with numpy, a C compiler and nauty (geng, labelg, and libnautyL1.a with its headers for c4ext).

```
python3 check.py --self-test                        # counting code and negative controls, < 1 s
python3 check.py --witness witnesses.txt            # upper bounds: the 3-cycle graphs, brute force
python3 check.py --lists lists/*.g6                 # lists: n, e, C4-free, pairwise non-isomorphic
python3 check.py 28 lists/L_28_76.g6 lists/L_28_75.g6   # h(28) = 3 (1,052,319 pairs)
python3 check.py 29 lists/L_29_80.g6 lists/L_29_79.g6   # h(29) = 3 (2,345,244 pairs)
python3 check.py 34 lists/L_34_102.g6 lists/L_34_101.g6 # h(34) = 3 (738,990 pairs)
sh run_all.sh                                       # rebuild every list from scratch and compare (about 1 hour, 4 cores, ~25 GB disk)
```

Our clean rerun of `run_all.sh` in an empty directory is logged in two parts. `logs/run_all_part1.log` holds the stored-list checks, the census hashes and the 80 small-n controls. That part stopped at `verify_ex.py`, because the script built the n = 34 lists later; the block has since been moved up. `logs/run_all_part2.log` holds the rest: ex(n), every list rebuilt and compared, and h(n). It took 41 minutes on 4 cores. All 32 set comparisons say SAME=True. The logged rerun predates guard-only edits; the shipped run_all.sh was not rerun end to end. The shipped c4ext.c, star.c, gen.py, star_run.py and run_all.sh differ from the rerun copy only by input guards, error checks, `LC_ALL=C` for sort, and the census download URL (`…/data/extremal/$f`).

`SHA256SUMS` lists the hashes of `lists/`, `witnesses.txt` and the code. McKay's census files are not redistributed here. `run_all.sh` downloads c4_n33e96.s6 and the other files from https://users.cecs.anu.edu.au/~bdm/data/extremal.html and checks their hashes.

## Trust boundary and scope

- **h(28), h(29):** exhaustive computation. It relies on the correctness of this code (cross-checked as above) and of nauty (geng, labelg, densenauty). The ex(m) values it uses (m ≤ 28) are re-derived here, and the lists L(28, ·) and L(29, 80) match the census where the census applies.
- **h(34):** the same, plus completeness of the Afzaly–McKay list of the 18 extremal C₄-free graphs on 33 vertices (and ex(33) = 96). We did not regenerate L(33, 96). Our L(34, 102) agrees with their file for n = 34.
- **Not done: n = 35.** L(35, 106) and the δ ≤ 4 part of L(35, 105) follow in the same way from our n = 34 lists. The δ ≥ 5 part was not attempted. It needs R-levels such as L(27, 68) with δ ≥ 4 and L(28, 70) with all degrees in {5, 6}, which we expect to be much larger than the 18-million-graph lists used for n = 29. So h(35) stays 2 or 3. n = 30, 31 (2 to 4 in the 42bexr table) are not addressed.
- This is about small n only. It says nothing about the asymptotic question, which has a Lean-verified disproof. These values are not formalised in Lean.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and wrote this text. The minimum-degree restriction of the levels was suggested by the site's reviewer of nww4cf in the verdict email: they noted that restricting each level by minimum degree helped their own enumerator. The star decomposition and the other filters are standard arguments applied here. No human mathematician has checked this.

A separate Claude subagent reviewed the code for completeness. It read star.c, star_run.py, c4ext.c, gen.py and reach.py, was not given our results or this README, and ran its own tests against geng -f. Its findings:
- **star.c.** The 4-cycle case analysis is complete. Every constraint and pruning rule is a necessary condition, and the symmetry breaking on Y is lossless. The output of `star` equalled geng -f for every N ≤ 12, every D, E and DMIN ≤ 3, and for N = 13, 14 near ex.
- **star_run.py.** All plan bounds are valid, including maxtop, the --dmax/--maxtop filter and --nested. star_run equalled geng for N = 8..12 and many (N, E) up to 15:28, with low parts and nested.
- **c4ext.c.** The canonical construction path is correct. In 333 small cases its output equalled filtered geng with no duplicates.
- **gen.py, reach.py.** The class lemma, the d-range and every reach rule are valid relaxations. On 40 random tops and on the real plan tops for (16,31)…(20,45), every top contained the full reference set.
- **One weakness, now fixed.** star_run.py did not check that an input list existed, so a mistyped `--low` path would have silently lost graphs. It now refuses to run. This did not affect our runs: every input existed, and the clean full rerun (`logs/run_all*.log`, made before these guard-only edits) rebuilt every list identically, including the 3 + 41 low-degree graphs of L(29, 79). It also suggested `LC_ALL=C` for sort, plus guards for D > 16 in star.c and DMAX ≥ 10 in c4ext. Both are added; our runs use D ≤ 7.

**Blind referee.** A separate Claude session was given the package and wrote its own code. It found no errors.
- It fully reproduced L(28, 75) = 23. The δ = 4 part came from the census, and the δ = 5 part from a direct search rooted at a degree-6 vertex.
- It reproduced the δ ≤ 4 part of L(29, 79) (44 graphs), and also L(34, 101) and L(34, 102).
- It confirmed every final minimum count and all witnesses, matched the census hashes, and checked the ex values against OEIS A006855.
- For the claim that L(29, 79) has no graph with δ ≥ 5, it split the case into 16 root types and eliminated 10 of them: 7 by search and 3 by counting. These include the two types covered by our 18,158,592-graph list L(22, 48).
- The remaining 6 types were not finished. One was stopped after about 3.4·10¹⁰ nodes with nothing found. For those 6 types, the emptiness rests only on our nested star decomposition.

License: MIT (see LICENSE).
