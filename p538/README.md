# Erdős #538: exact values of M_r(N) with exact optimality certificates (r = 5 to N = 300,000; r = 6 to N = 5,000,000; r = 7 to N = 20,000,000)

**Partial, computational result.** These are exact finite values. Nothing is claimed about the
asymptotic question of #538, which stays open.

## The problem and the quantity computed

Erdős problem #538: let r ≥ 2 and let A ⊆ {1, …, N} be such that every integer m has at most r
representations m = p·a with p prime and a ∈ A. Give the best possible upper bound for Σ_{a∈A} 1/a.
(Statement as formalized in Formal Conjectures, `FormalConjectures/ErdosProblems/538.lean`: `Admissible r N A`,
`reciprocalMass`, `maxMass r N`; `erdos_538` is tagged `research open` on 29 December 2026, with no open PR.)

We compute, exactly, for every N in the stated ranges,

* M_r(N) = `maxMass r N` = max Σ_{a∈A} 1/a over admissible A ⊆ [1, N], and
* W_r(N) = H_N − M_r(N) = the least Σ_{a∈R} 1/a over removal sets R ⊆ [1, N] such that [1, N] \ R is admissible.

## Prior state (all on erdosproblemaday.com)

| source | range | how optimality was shown |
|---|---|---|
| site working report (July 2026) | r = 2, N ≤ 18 | exact |
| [19r9ip](https://erdosproblemaday.com/submission/19r9ip), D. Balsa, VERIFIED 24 Dec | r = 2, 3, N ≤ 200 | exact branch and bound |
| [tqvefx](https://erdosproblemaday.com/submission/tqvefx), backlands420, VERIFIED 24 Dec | r = 2 (N ≤ 500), 3 (≤ 3000), 4 (≤ 10,000) | HiGHS/SCIP (floating point) and an exact DP |
| [jua3bc](https://erdosproblemaday.com/submission/jua3bc), backlands420, PARTIAL 25 Dec | r = 2 (≤ 1000), 3 (≤ 5000), 4 (≤ 30,000) | floating-point MILP, sampled by the referee |
| [lye333](https://erdosproblemaday.com/submission/lye333), Aleznox, VERIFIED 26 Dec | r = 5, N ≤ 200,000 (365 intervals) | HiGHS (floating point); CP-SAT at two points |

No exact value for r ≥ 6 was found (GitHub repository and code search, DataCite/Zenodo search for "Erdős 538",
the four reviewed submissions on the problem page; 29 December 2026). A search that finds nothing is not a proof
that nothing exists.

## Result

1. **r = 6, every N ≤ 5,000,000 (new).** M_6(N) = H_N for N ≤ 255,254, and for 255,255 ≤ N ≤ 5,000,000
   M_6(N) = H_N − W_6(N) with W_6 constant on each of 1,383 intervals (table below and `results/table_r6.csv`).
   The first loss is at N = 255,255 = 2·3·5·7·11·13·17/2, as the threshold rule N < p_1⋯p_{r+1}/2 predicts.
2. **r = 7, every N ≤ 20,000,000 (new).** M_7(N) = H_N for N ≤ 4,849,844 (= 2·3·…·19/2 − 1), then 78 intervals.
3. **r = 5, extended from N ≤ 200,000 to N ≤ 300,000 (new range 200,001 to 300,000: 359 new intervals).**
   For N ≤ 200,000 our 365 intervals, their values and their optimal removal sets are identical to lye333's table.
4. **All optimality claims, old range included, are now exact.** Every value is proved by an exact rational
   certificate (Lagrangian/LP-duality bounds, with a branching tree where the LP relaxation has a gap),
   checked by a standalone verifier that uses Python's `fractions` only. No floating-point solver is in the
   trust base. For r = 5 this upgrades lye333's N ≤ 200,000 table, whose optimality rested on HiGHS.

Selected values (decimals rounded; exact fractions are in `data/`):

| r | N | removed elements | W_r(N) | M_r(N) | M_r(N)·log log N / log N |
|---|---|---|---|---|---|
| 5 | 200,000 | 313 | 0.003560784548071 | 12.779730025881552 | 2.6195 |
| 5 | 250,000 | 473 | 0.004311721746438 | 13.002122139998145 | 2.6362 |
| 5 | 300,000 | 634 | 0.004975661970871 | 13.183779423234741 | 2.6496 |
| 6 | 255,255 | 1 | 0.000003917650976 | 13.027232030548412 | 2.6386 |
| 6 | 1,000,000 | 56 | 0.000085415615991 | 14.392641307249733 | 2.7355 |
| 6 | 2,000,000 | 225 | 0.000214435183636 | 15.085659218242095 | 2.7811 |
| 6 | 3,000,000 | 514 | 0.000332487481044 | 15.491006190719530 | 2.8068 |
| 6 | 4,000,000 | 814 | 0.000442613633002 | 15.778578095352691 | 2.8247 |
| 6 | 5,000,000 | 1,246 | 0.000541248585016 | 16.001622986714888 | 2.8383 |
| 7 | 4,849,845 | 1 | 0.000000206192157 | 15.971672865445538 | 2.8365 |
| 7 | 10,000,000 | 10 | 0.000001349861270 | 16.695310015998582 | 2.8795 |
| 7 | 20,000,000 | 78 | 0.000005879601745 | 17.388452641818052 | 2.9189 |

The last column is far from any limit (log log N ≈ 2.8 here) and supports no conjecture.

Controls run with the same solver (not part of the claim): r = 2 for N ≤ 500 and r = 4 for N ≤ 10,000 give
exactly the change points and exact masses of tqvefx (175 and 98 change points); r = 2 and r = 3 for N ≤ 200 give
all 400 exact values of 19r9ip's `table200.json`.

## Method

**Constraints.** The representations of m are the pairs (q, m/q) with q a prime divisor of m and m/q ≤ N.
A removal set R must leave at most r of them, i.e. remove at least k_m = |S_m| − r elements of
S_m = {m/q : q | m prime, m/q ≤ N}, for every m with |S_m| ≥ r + 1.

*Lemma 1 (finite list).* If m has r + 1 representations with primes q_1 < … < q_{r+1}, then q_2⋯q_{r+1}
divides m/q_1 ≤ N. So q_1 ≤ P(r, N), the largest prime whose r successors have product ≤ N, and m ≤ N·P(r, N).
(P = 3 for r = 5, N = 300,000; P = 3 for r = 6, N = 5·10^6; P = 2 for r = 7, N = 2·10^7.)

*Lemma 2 (monotone constraints).* For N ≤ N′, S_m(N) ⊆ S_m(N′). Hence a set R ⊆ [1, N] that is feasible at level
N′ is feasible at level N, and if R is feasible at level N′ then R ∩ [1, N] is feasible at level N. So W_r is
nondecreasing, and an optimal set at level N_i that stays feasible up to level L gives W_r(N) = W_r(N_i) for
all N_i ≤ N ≤ L.

**Solver** (`src/`, needs numpy and OR-Tools). It sweeps N upward. When N enters, only the constraints
m = p·N change; their qualifying primes are p and the primes q | N with q > p. If the current R stays feasible,
nothing changes. Otherwise N is a change point: every component of the constraint hypergraph that changed since
its last certificate is solved again. The LP relaxation is solved by GLOP (floating point, used only to *find*
things); from GLOP's optimal basis the dual is rebuilt **exactly** in rational arithmetic; where the LP optimum is
fractional, a depth-first branch and bound on 0/1 values runs until every leaf's exact bound reaches the best
integral cost.

**Certificate.** For multipliers y ≥ 0 on the constraints and a box of 0/1 fixings,

  LB(y) = Σ_m k_m·y_m + Σ_a min_{x_a allowed} (1/a − Σ_{m ∋ a} y_m)·x_a

is a lower bound for the cost of every feasible removal set inside the box (Lagrangian duality: for feasible x,
cost(x) ≥ cost(x) − Σ_m y_m(Σ_{a∈S_m} x_a − k_m)). Any y ≥ 0 is valid, so the verifier needs no LP theory beyond
this one line. The constraint hypergraph splits into connected components; costs and constraints split with it,
so component bounds add. For each change point the data give, per component, a branching tree whose leaves carry
y (as changes against the previous certificate of the same component, to keep the files small).

Certificate statistics: r = 5: 724 change points, 862 component certificates, 347 of them with branching
(up to 141 leaves), largest component 1,689 elements. r = 6: 1,383 change points, 1,603 certificates, 581 with
branching (up to 8 leaves), largest component 3,942 elements. r = 7: 78 change points, no branching needed.

## How to check

```
python3 verify538.py --self-test                     # about 1-2 minutes
python3 verify538.py data/table_r5.json.gz data/table_r6.json.gz data/table_r7.json.gz   # about 2 minutes
```

`verify538.py` uses only the Python 3 standard library and does not import the solver. It

* generates the constraints itself by a different method from the solver (it factors every m ≤ X·P, Lemma 1),
* for every change point N_i (interval [N_i, L_i]): rebuilds R_i, checks R_i ⊆ [1, N_i] and W_i = Σ_{a∈R_i} 1/a
  exactly, checks that R_i is feasible at level L_i (all constraints), recomputes the components at level N_i,
  checks each certificate tree (every internal node splits one unfixed variable into 0 and 1, leaf fixings equal
  the path, an "infeasible" leaf really has a constraint it cannot meet), evaluates every leaf bound in exact
  rationals with the constraints of level N_i, and checks Σ_components min_leaf LB ≥ W_i;
* checks that no constraint exists below the first change point (so W = 0 and M_r(N) = H_N there).

`--self-test` runs: the generator against a brute-force count of all representations p·a (r = 2, 3, 4, with every
prime up to X, which is complete because two representations p·a = q·b force q | a ≤ X); an exhaustive search
over all subsets for W_2(N), N ≤ 26, compared with `data/table_r2.json.gz`; and five negative controls on the r = 5
table, each of which must be rejected (W raised by 10^−12; one removed element put back; all multipliers of one
certificate set to 0; one branch of a branching tree dropped; first change point moved up by one).

`tools/compare_generators.py r X` checks that the solver's incremental generator and the verifier's direct
generator give the same constraint family at level X (978, 1,744 and 81 constraints for r = 5, 6, 7: identical).
`tools/summarize.py` writes the CSV files in `results/`. To recompute a table: `python3 src/run538.py 6 5000000 out.json.gz`
(about 4 minutes on one core; r = 5 to 300,000 about 5 minutes; Python 3.12.6, numpy 2.5.5, OR-Tools 9.15).

## Files

* `data/table_r{2,5,6,7}.json.gz`: r, X and the change points. Each has N, the exact W (a fraction), the changes to
  R (`R_add`, `R_del`) and the component certificates (`key` = least element, `size`, `tree`).
  `table_r2` (N ≤ 200) is a control used by the self-test.
* `results/table_r{2,5,6,7}.csv`: one row per interval: N_start, N_end, |R|, W and M_r(N_end) in decimals, changes to R.
* `verify538.py`: the verifier. `src/`: the solver. `tools/`: summaries and the generator cross-check.
* `SHA256SUMS`: hashes of the data, result and program files.

How the files were made: `table_r6` and `table_r7` are the outputs of `src/run538.py 6 5000000` and
`src/run538.py 7 20000000`; a rerun gives byte-identical files. `table_r5` comes from a run of
`src/run538.py 5 400000` that was stopped at its checkpoint at N = 307,545 (the branch and bound grows quickly
beyond 300,000) and cut at N = 300,000 (change points with N ≤ 300,000 kept, X set to 300,000); the verifier
checks the cut table on its own terms. `table_r2` is `src/run538.py 2 200`.

## Scope

* Finite exact values only. The order Θ_r(log N / log log N) is known (Formal Conjectures `erdos_538.matching_order`);
  Zenodo records of December 2026 claim an asymptotic formula; neither is used or assessed here. Nothing here bears on
  the leading constant.
* Uniqueness of the optimal removal sets is not claimed (for r = 5, N ≤ 200,000 our sets coincide with lye333's).
* The certificates prove lower bounds for every N in range; the upper bounds are the explicit sets R. Both are exact.
  The only computer-dependence is the correct execution of a short Python program.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. No human has refereed it.

Data of other people used here for comparison only (not redistributed): Aleznox/erdos-538 `table_r5_200k.json`
at commit fbaa0fb (MIT); davidbp87-droid/erdos-538-m2-m3-exact `table200.json` at commit 9d327e6;
backlands420/erdos-538-exact-values `table_change_points.jsonl` at commit 1c2a255. None of their code was run.
