# Erdős Problem #856, k = 3: exact f₃(N) for every N ≤ 400, and at N = 500, 600, 800

A finite computational result with exact, solver-free certificates. It says nothing about the
growth of f₃(N), which is what #856 asks, and nothing about k ≥ 4.

## Statement

For k ≥ 3 let f_k(N) be the largest value of Σ_{n∈A} 1/n over all A ⊆ {1,…,N} that contain no
k distinct elements with the same pairwise least common multiple. Erdős asked to estimate f_k(N)
([erdosproblemaday.com/problem/856](https://erdosproblemaday.com/problem/856); formal statement
`Erdos856.f` and `erdos_856` in google-deepmind/formal-conjectures,
`FormalConjectures/ErdosProblems/856.lean`, tagged `research open` on main at c8b869a, 29 December 2026).

Here k = 3. An *equal-lcm triple* is a set {a, b, c} of three distinct integers with
lcm(a,b) = lcm(a,c) = lcm(b,c), for example {2, 3, 6} or {6, 10, 15}. A set is admissible if it
contains no equal-lcm triple, and f₃(N) is the largest harmonic sum of an admissible subset of
{1,…,N}.

## Prior state (as of 29 December 2026)

* D. Balsa, [submission tyqylm](https://erdosproblemaday.com/submission/tyqylm) (VERIFIED):
  exact f₃(N) for N ≤ 88. Repository davidbp87-droid/erdos-856-f3-exact.
* Bitmatico, Zenodo [10.5281/zenodo.25561430](https://doi.org/10.5281/zenodo.25561430)
  (23 December): states the optimal sets for k = 3 up to N = 104; first change of the optimal set
  for every k ([submission vqtkua](https://erdosproblemaday.com/submission/vqtkua)).
* Guillerblues, [jas74d](https://erdosproblemaday.com/submission/jas74d) and
  [pgfqvy](https://erdosproblemaday.com/submission/pgfqvy): for N ≤ 34 the optimum is
  {n ≤ N : ω(n) ≠ 2}; it first changes at N = 35 (Lean proof for every k).
* Aleznox, [submission p0dywf](https://erdosproblemaday.com/submission/p0dywf) (VERIFIED):
  exact f₃(N) at the five values N = 120, 150, 200, 250, 300 (CP-SAT, reproduced with HiGHS).
* N. F. Martini, public repository rolottr/erdos-856-f3-exact-200 (commit b334d49, 25 December):
  exact f₃(N) for every N ≤ 200 with exact-rational LP-dual proof trees. We found no review of it
  on erdosproblemaday.com.
* Asymptotics: Tang and Zhang, arXiv:2512.20055, give
  (log N)^{0.4389−o(1)} ≤ f₃(N) ≪ (log N)^{0.8898+o(1)}.

We found no exact value of f₃(N) for any N > 300, and none for N in (200, 300] other than
250 and 300 (searches listed in "Novelty check" below).

## Result

1. **f₃(N) exactly, with an optimal set, for every 1 ≤ N ≤ 400.** The table is
   `data/values_1_400.tsv` (N, 30 decimals, |A*|, exact numerator and denominator) and the
   optimal sets (as complements in {1,…,N}) are in `data/optimal_sets_1_400.txt`.
   New here: the 198 values N = 201,…,400 other than 250 and 300.
2. **f₃(N) exactly at N = 500, 600 and 800** (`data/values_large.tsv`), each with its own
   self-contained certificate.

Selected values (truncated; exact fractions are in the data files):

| N | f₃(N) | \|A*\| | equal-lcm triples in [1,N] |
|---|---|---|---|
| 100 | 3.617488878553… | 51 | 259 |
| 200 | 3.905171371751… | 101 | 868 |
| 300 | 4.064134366528… | 150 | 1,729 |
| 400 | 4.178562281900… | 190 | 2,778 |
| 500 | 4.260858375744… | 238 | 4,017 |
| 600 | 4.328050368170… | 276 | 5,424 |
| 800 | 4.437879793293… | 354 | 8,633 |

Of the 400 records in the chain, 149 are `extend` lines and 251 carry a proof tree (39,471
weak-duality leaves in all). The trees for N = 500, 600, 800 have 1,061, 1,463 and 2,805 nodes.

The values for N ≤ 200 agree exactly with Martini's table, those for N ≤ 88 exactly with
Balsa's, and Aleznox's explicit optimal sets at his five N are identical to ours (his decimals are rounded, ours truncated, so the last digit can differ)
(`compare_prior.py`).

## Method

Write w(R) = Σ_{r∈R} 1/r and H_N = w({1,…,N}). A set A ⊆ {1,…,N} is admissible exactly when its
complement R meets every equal-lcm triple, so

  f₃(N) = H_N − min { w(R) : R meets every equal-lcm triple in [1,N] }.

This is a weighted hitting-set problem with one 0/1 variable y_i ("i is removed") for each i that
lies in some triple. Integers in no triple are always kept.

**Two kinds of record.** For each N the certificate file has one line:

* `extend`: the certified optimal set A*(N−1) together with N is still admissible. Then
  f₃(N) = f₃(N−1) + 1/N, because removing N from any admissible subset of [1,N] leaves an
  admissible subset of [1,N−1], so f₃(N) ≤ f₃(N−1) + 1/N, and A*(N−1) ∪ {N} attains it.
* `tree`: a claimed optimal removed set R*, a list of clique inequalities, and a branch-and-bound
  tree that proves w(R) ≥ w(R*) for every hitting set R.

**Clique inequalities.** Take L and, for each prime p | L, one integer ≤ N that has the full
exponent of L at every prime except p, where its exponent is smaller; add L itself if L ≤ N. Any
three of these form an equal-lcm triple, so an admissible set keeps at most two of them and
Σ_{i∈S} y_i ≥ |S| − 2. The checker does not trust this argument: it verifies that every 3-subset
of every cut is an equal-lcm triple.

**Leaves of the tree.** A node fixes some y_i to 0 or 1. A leaf is closed in one of three ways.

* `D` (weak duality): multipliers z_c ≥ 0 (rationals, stored as integers over 2⁵⁰), one per
  triple or clique constraint a_c·y ≥ b_c. With reduced costs r_i = 1/i − Σ_c z_c a_{c,i}, every
  feasible y satisfying the fixings has
  w(y) = Σ_c z_c a_c·y + Σ_i r_i y_i ≥ Σ_c z_c b_c + Σ_{i fixed} r_i y_i + Σ_{i free, r_i<0} r_i.
  This holds for any z ≥ 0, so nothing about the LP solver is trusted; the checker evaluates the
  right-hand side exactly and requires it to be ≥ w(R*).
* `C` (covered): the variables fixed to 1 already meet every triple; since all weights are
  positive, w(R) ≥ Σ_{fixed 1} 1/i, which must be ≥ w(R*).
* `I` (infeasible): some triple has all three variables fixed to 0.

**Search.** SCIP (through OR-tools) proposes R*; GLOP solves the LP relaxations at the nodes and
its duals are rounded to rationals. If the tree search ever meets a feasible set better than R*,
it replaces R* and restarts. Neither solver is trusted by the checker.

## How to check

Python 3 standard library only:

```sh
./check.sh
# or, step by step:
python3 verify856.py --self-test data/cert_1_400.jsonl.gz      # brute force N<=26, known sets N<=35, 10 planted faults
python3 verify856.py data/cert_1_400.jsonl.gz --values data/values_1_400.tsv
python3 verify856.py --standalone data/cert_large.jsonl.gz
```

`verify856.py` does not import the generator. It

1. enumerates all equal-lcm triples a < b < c ≤ X by brute force from the definition
   (lcm(a,b) = lcm(a,c) = lcm(b,c));
2. for an `extend` line, checks that no triple with largest element N has its two other elements
   in A*(N−1);
3. for a `tree` line, checks that the complement of R* contains no triple, that every cut is a
   valid clique, that the tree is a complete binary branching on triple elements, and every leaf
   bound in exact integer arithmetic;
4. recomputes f₃(N) as an exact fraction and compares the whole table with the shipped one.

The self-test also compares with an exhaustive search over all subsets for N ≤ 26, with the known
optimal sets for N ≤ 35 (jas74d), and rejects ten planted faults: a removed set that is too
small, an invalid cut, dual multipliers scaled up, dual multipliers halved, a tree replaced by one
leaf, a truncated tree, an `extend` line at a conflicting N, a claimed optimum with one element
fewer removed, a heavier (non-optimal) admissible set claimed as optimal, and a branch on a
non-variable. The full check takes about 20 s of CPU (under a minute of wall time on a loaded machine).

`compare_prior.py` compares the table with Balsa's and Martini's tables (fetched at pinned
commits; they are not redistributed here) and with Aleznox's five published values.

To regenerate the certificates: `pip install ortools`, then `./run.sh` (one core; about 26 minutes
for N ≤ 400 and 14 minutes for the three large N on a loaded machine). The trees depend on the
solver version, so a rerun need not reproduce the files byte for byte; any output that passes
`verify856.py` proves the same values.

## Scope

* Exact values of f₃(N) for every N ≤ 400 and for N ∈ {500, 600, 800}, with one optimal set
  each. Uniqueness of the optimal sets is not claimed.
* The growth of f₃(N), the Θ-question of #856, is untouched. So is every k ≥ 4.

## Novelty check

Searched on 29 December 2026: the #856 page and all five reviewed submissions on
erdosproblemaday.com; GitHub repositories matching "erdos 856" (Balsa, Martini, Aleznox,
Guillerblues and four Lean or asymptotic repositories); Zenodo records matching 856 (only
Bitmatico's first-change record); OEIS (no sequence for f₃). Latest exact values found: every
N ≤ 200 (Martini) and N = 250, 300 (Aleznox).

## Files

* `gen856.py`: generator (OR-tools: SCIP and GLOP), writes the certificates.
* `verify856.py`: independent exact checker (standard library only), with `--self-test`.
* `compare_prior.py`: comparison with the earlier tables.
* `data/cert_1_400.jsonl.gz`: certificate chain for N = 1,…,400.
* `data/cert_large.jsonl.gz`: self-contained certificates for N = 500, 600, 800.
* `data/values_1_400.tsv`, `data/values_large.tsv`, `data/optimal_sets_1_400.txt`: results.
* `SHA256SUMS`.

## Certificate format (for writing an independent checker)

- **Line kinds.** Each line of `data/` is one of two kinds: an `extend` line, or a `tree` line for one N.
- **Tree layout.** A tree is written in preorder. After `["B", v]` comes the subtree with y_v = 0, then the subtree with y_v = 1; the order matters.
- **Constraint indices.** Indices count first the equal-lcm triples, sorted by (c, a, b) with a < b < c, and then the clique cuts in their listed order.
- **Leaves.** A leaf is one of three types:
  - `D`: a list of (constraint index, integer multiplier over 2^50). The weak-duality bound is Σ z·b + Σ_{fixed 1} r_i + Σ_{free, r_i < 0} r_i, computed in exact integers.
  - `C`: the variables fixed to 1 already hit every triple and weigh at least w(R*).
  - `I`: some triple has all three of its elements fixed to 0, so the branch is infeasible.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the
code, ran it and wrote this text. No human has checked the mathematics; the certificates are
meant to be checked by machine.

## Licence

MIT, see `LICENSE`.
