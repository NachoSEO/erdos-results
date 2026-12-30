# Erdős Problem #709: f(n) ≥ 6, 7, 8, 9, 10 for all n ≥ 177, 741, 2886, 9408, 25911

This package gives explicit, strictly minimal deficient progression configurations. They lower the known
thresholds for f(n) ≥ 6, 7, 8 (previously 190, 844, 3654) and give the first explicit thresholds for
f(n) ≥ 9 and f(n) ≥ 10. It is a finite partial result. It does not decide the order of magnitude of
f(n), which is what Problem #709 asks for.

## Statement

For a set A of n distinct integers ≥ 2 with maximum M, ask whether every block of cM consecutive
integers contains distinct multiples x_a of the elements a ∈ A (a | x_a, all x_a distinct). f(n) is the
least admissible c over all such A. Erdős asked for good bounds for f(n), or an asymptotic formula.

There are two readings:

- **Integer reading**: c ranges over the positive integers ("the least k"). This is the `Works n k` /
  `IsOptimal n k` API of Formal Conjectures.
- **Real reading**: c ranges over the reals. This is the main Formal Conjectures definition,
  `f n = sInf {c : ℝ | IsAdmissible n c}` (`FormalConjectures/ErdosProblems/709.lean`; main statement
  `erdos_709`, `research open`).

The thresholds below hold in both readings. The explicit integer instances give slightly different
statements in the two readings; see Scope.

## Prior state (as of 30 December 2026)

- van Doorn, Li and Tang (arXiv:2603.28636, Thm 3.1 and Rem. 3.3) give a construction for Problem #650.
  As a consequence, its 3 × 2 grid gives f(n) ≥ 3 for n ≥ 6.
- I. Fuentes, [submission n3ne63](https://erdosproblemaday.com/submission/n3ne63) (PARTIAL), proved
  f(n) = 3 for 6 ≤ n ≤ 14. N. F. Martini, [ajha63](https://erdosproblemaday.com/submission/ajha63)
  (PARTIAL; repository rolottr/erdos-709-exact-f15-f16), proved f(15) = f(16) = 3.
- J. Beltran, [submission 5vnp72](https://erdosproblemaday.com/submission/5vnp72) (VERIFIED, 26 Dec;
  github.com/Mandrilsquad1441/erdos-resultados, folder `erdos709`, commit 8b7687d), proved
  **f(n) ≥ 4, 5, 6, 7, 8 for all n ≥ 17, 54, 190, 844, 3654**. The configurations were found by
  exhaustive search for depth 3 and by simulated annealing for depth ≥ 4. His write-up says that 54, 190,
  844 and 3654 are only upper bounds for the least possible size.
  - His 190 and 844 files are strictly minimal.
  - His 3654 file contains a deficient sub-configuration of 3648 progressions. The referee extracted it,
    and `src/hall_core.py` confirms it. So the best threshold for f(n) ≥ 8 derivable from public files
    was 3648.
- Single-n certificates:
  - f(999 999) > 4.151303 ([site report](https://erdosproblemaday.com/report/709));
  - f(99 999 999) > 5.3443207 (davidbp87-droid/erdos-709-hall-certificate).

  Beltran's thresholds already supersede both at those n.
- Lean work on the same problem:
  - Left to Solve's `OMA.solution` (lefttosolve2/open-math-agents, `proofs/Erdos709.erdos_709.lean`)
    proves that f(n) equals a rational number computable by a finite procedure (`exact_multiplier`). It
    also proves f(n) ≤ n^{2/5+ε} for large n (`rate`). It gives no explicit values.
  - Ranbaixin/lean-e709-a9790746 (24 Dec) proves, in Lean, a finite sufficient criterion of the same
    CRT-embedding type, stated through projection sizes of a graph over ℤ/Qℤ.
  - dumbjack/erdos-709-lower-bounds-lean (27 Dec) formalises the asymptotic lower-bound variants.
- Asymptotics (not affected here):
  - Chen and Korsky (arXiv:2607.26450v2, Thm 1.3) prove F(n) ≥ n·exp((log 2/2 − o(1)) log n/log log n)
    for the #711 function F. Since F(n) ≤ n·f(n−1) + O(1) (take A = {2, …, n}), this gives
    f(n) ≥ exp((log 2/2 − o(1)) log n/log log n), which is stronger than the (1/e − o(1)) log n recorded
    in the site report.
  - The upper bounds are 7⌈n^{3/7}⌉ (site report) and n^{2/5+ε} (Left to Solve). La5u/erdos-709 claims
    n^{1/3+o(1)}.

No later threshold for f(n) ≥ 6, 7 or 8, and no explicit threshold for f(n) ≥ 9, was found. The searches
are listed in the submission text.

## Result

Separate letters are used for the two quantities: t is the depth of the progressions, and the bound on
f is t + 1.

- A **configuration of type (t, N)** is a list of N pairs (β_i, δ_i) of integers with pairwise distinct
  δ_i. It stands for the N progressions β_i + jδ_i, 0 ≤ j < t.
- Its layers are Y_j = {β_i + jδ_i : 1 ≤ i ≤ N}.
- It is **deficient** if |Y_0| + … + |Y_{t−1}| < N. Equivalently, in the bipartite graph that joins each
  progression to its t points (j, β_i + jδ_i), the progressions as a set violate Hall's condition.
- It is **strictly minimal** if no proper sub-configuration is deficient. This holds if and only if the
  graph has a maximum matching of size exactly N − 1 and every progression is left unmatched by some
  maximum matching. (Every proper subset lies in some P − {i}, and P − {i} satisfies Hall's condition
  exactly when a maximum matching of P avoids i.)

**Theorem.** The files `data/config_k{5,6,7,8,9}_*.txt` are strictly minimal deficient configurations of
types (5, 177), (6, 741), (7, 2886), (8, 9408) and (9, 25911). By Lemma 1 below:

| bound | valid for all n ≥ | previously | layer sizes |
|---|---|---|---|
| f(n) ≥ 6 | **177** | 190 (Beltran) | 37+38+28+36+37 = 176 |
| f(n) ≥ 7 | **741** | 844 (Beltran) | 107+134+134+123+137+105 = 740 |
| f(n) ≥ 8 | **2886** | 3654 (Beltran; 3648 after core extraction) | 482+385+411+391+381+433+402 = 2885 |
| f(n) ≥ 9 | **9408** | none explicit | 1773+939+1231+1066+820+1088+767+1723 = 9407 |
| f(n) ≥ 10 | **25911** | none explicit | 2836+3353+2243+2631+1963+3006+2669+4145+3064 = 25910 |

The cuts are 6.8 % (177 vs 190), 12.2 % (741 vs 844) and 21.0 % (2886 vs 3654; 20.9 % against 3648).

There are also explicit integer instances, which can be checked without Lemma 1:

- `data/instance_k5_n177.txt`: 177 integers with maximum M (1185 digits) and a block of L consecutive
  integers with L/M = 5.0000594. The block holds only 176 multiples of them in total.
- `data/instance_k6_n741.txt`: 741 integers with maximum M (1578 digits) and a block with
  L/M = 6.0000383. The block holds only 740 multiples.

Not improved: for f(n) ≥ 4 (threshold 17) and f(n) ≥ 5 (threshold 54), the search only re-found the
known values (`data/control_k3_N17_search.txt`, `data/control_k4_N54_search.txt`, both strictly minimal)
and found nothing smaller. 17 is optimal if f(16) = 3 (Fuentes, Martini). None of the thresholds is
claimed to be optimal.

## Lemma 1 (not ours)

*If a deficient configuration of type (t, N) exists, then f(n) ≥ t + 1 for every n ≥ N, in both readings.*

The embedding originates in Green–Ruzsa (Prop. 4.1). La5u/erdos-709 adapted it to #709, and van
Doorn–Li–Tang (Rem. 3.3) lengthened the block to the neighbouring multiples. It is Lemma 1 of Beltran's
submission 5vnp72. The proof is restated here so the package is self-contained.

*Proof.* Let Δ = max δ_i − min δ_i, let h be the product of the primes ≤ Δ, and let T ≡ 1 (mod h) be
large. Put m_i = T + hδ_i.

The m_i are pairwise coprime. If a prime p divides both m_i and m_{i'}, then p | h(δ_i − δ_{i'}). If
p | h, then p | T, which is impossible. Otherwise p | δ_i − δ_{i'} with 0 < |δ_i − δ_{i'}| ≤ Δ, so p ≤ Δ and
p | h, again impossible.

By the CRT, take X with X ≡ −hβ_i (mod m_i) for all i. The multiples of m_i are
x_{i,j} = X + hβ_i + j·m_i = X + jT + h(β_i + jδ_i), j ∈ ℤ. Let a = max_i x_{i,−1}, b = min_i x_{i,t} and
B = {a+1, …, b−1}. A multiple of m_i in B is some x_{i,j} with 0 ≤ j ≤ t−1, and for fixed j these lie in
X + jT + hY_j. So B contains at most Σ_j |Y_j| < N multiples of the m_i, and Hall's condition fails for
A_0 = {m_1, …, m_N}.

Next, |B| = (t+1)T − hC − 1 with C = max(β_i − δ_i) − min(β_i + tδ_i), and M = max m_i = T + h·max δ_i.
So |B|/M → t+1 as T → ∞.

Fix n ≥ N and c < t + 1 (c = t in the integer reading). Take T so large that |B| ≥ cM and M > n + 1, and
add n − N further integers from [2, M) to A_0. The maximum stays M, and A_0 still has no distinct
multiples in any cM consecutive integers inside B. So c is not admissible for n, and f(n) ≥ t + 1. ∎

## Method (how the configurations were found)

The search is not part of the proof. Only the final files count, and they are checked by the verifiers.

- **Depth 5 and 6.** `src/search709.c` runs simulated annealing over N pairs (β, δ) with distinct δ,
  minimising Σ|Y_j| at fixed N. A move replaces one progression by the progression through two occupied
  layer points, or through one occupied point with a random step. `src/prune.py` / `src/prune_fast.py`
  then remove progressions greedily while the configuration stays deficient. N = 177 was found
  directly; N = 745 was found and pruned to 741.
- **Depth 7, 8 and 9: products.** Let A and B be configurations of depth-t progressions. Let L be
  2·V + 2·D + 1, where V is the value span of A (max − min over all points β + jδ, 0 ≤ j < t) and D is
  its step span. Then the N_A·N_B progressions (β + Lβ′, δ + Lδ′) have distinct steps and exactly
  |Y_j(A)|·|Y_j(B)| points in layer j.
  - This is the plain Cartesian product, as in tensor-power arguments for Kakeya-type sets. It is not
    claimed as new.
  - Two non-deficient configurations with balanced layers already give a deficient product. For
    example, the depth-8 factors in `data/factors/` have N = 136 and 72, with Σ|Y_j| = 347 and 220.
    Their product (second factor reflected, j ↦ 7 − j) has 9792 progressions and 9753 points.
  - `src/hall_core.py --reduce` then turns each product into a strictly minimal file. It alternates
    two steps: the Dulmage–Mendelsohn core (the progressions reachable by alternating paths from the
    unmatched ones of a maximum matching, which is deficient with the same deficiency), and greedy
    pruning, until the deficiency is 1 and the core is everything.
  - The tie-break among equally good removals is a parameter. The chosen settings (depth 7: seed 22;
    depth 8: seed 124; depth 9: mode `max`) were the best in a small scan of about 100, 300 and 40
    seeds. This took a few CPU minutes.
  - `run_all.sh` regenerates the three files exactly from the stored factors.
- **Credit for the core step.** An earlier version of this package had files of types (7, 2896),
  (8, 9507) and (9, 25987). They were deficient by count, but not strictly minimal; the depth-9 file had
  Hall deficiency 2. The blind referee found this and extracted cores of sizes 2891, 9432 and 25933.
  Both verifiers here confirm those cores. The core-extraction step is the referee's idea; this package
  automates it and iterates it with pruning.
- **Compute.** The total search took about 3 CPU hours on an Apple M4, with at most two processes. The
  annealing source was tuned during the runs (move rules, value window, progress output), so rerunning
  it with the recorded seeds need not give the same depth-5 and depth-6 files. This does not matter for
  the result.

## How to check

```
./run_all.sh            # about 30 s; Python 3.8+ standard library only
FULL=1 ./run_all.sh     # also checks the explicit n = 741 instance (about 70 s more)
```

It runs these steps:

1. The self-tests of both verifiers, with negative controls:
   - the 3 × 2 grid is accepted and is strictly minimal;
   - a moved progression, a repeated step and a single progression are rejected;
   - the grid plus a progression with a private point, and two disjoint grids, are rejected as not
     strictly minimal;
   - Beltran's 17-progression depth-3 configuration is rebuilt from its defining sets and accepted.
2. Verifier A on every configuration: distinct steps, layer counts, deficiency, and single-removal
   minimality.
3. Verifier B (written separately by the same agent) on the same files. It checks the counts, then
   strict minimality: a maximum matching by Kuhn's augmenting paths, deficiency N − ν = 1, and every
   progression reachable by alternating paths from the unmatched one.
4. `src/hall_core.py --check`: strict minimality again, by Hopcroft–Karp and the Dulmage–Mendelsohn core.
5. The explicit n = 177 instance, checked by verifier B with closed-form multiple counts and a maximum
   bipartite matching. Two tampered copies must fail: one with a modulus changed by +1, and one with the
   block cut to exactly 5·max(A).
6. The Lemma 1 certificate rebuilt from the depth-5 configuration by both verifiers. Verifier A uses
   h = the product of the primes ≤ Δ. Verifier B uses h = lcm(1..Δ), its own CRT and a matching.
7. Regeneration of the depth 7, 8 and 9 files from their factors (product, then strict core
   extraction), compared with the stored files.
8. With FULL=1, the explicit n = 741 instance.
9. SHA-256 checksums.

The essential check is a few lines of Python. For a file with pairs (β, δ) and depth t, check that the
δ are distinct and that `sum(len({b + j*d for b, d in P}) for j in range(t)) < len(P)`.

## Scope

- Proved, given Lemma 1, in both readings: f(n) ≥ 6, 7, 8, 9, 10 for all n ≥ 177, 741, 2886, 9408,
  25911.
- Checked directly with explicit integers, without Lemma 1:
  - in the integer reading, f(177) ≥ 6 and f(741) ≥ 7;
  - in the real reading, the same instances give only f(177) ≥ 5.000059 > 5 and f(741) ≥ 6.000038 > 6.
    (One instance shows that every c ≤ L/M fails. The full bound f ≥ t + 1 in the real reading needs
    the family of instances in Lemma 1.)
- For depth 7 to 9, no integer instance is written out. The step spans are 943 392 142, 303 602 250
  and 11 212 752, because of the product embedding. So h in Lemma 1 has between about 5·10^6 and
  4·10^8 digits.
- Not claimed:
  - optimality of any threshold;
  - anything for f(n) ≥ 4 or f(n) ≥ 5 below 17 and 54;
  - any asymptotic statement.

## Files

- `data/config_k5_N177.txt`, `config_k6_N741.txt`, `config_k7_N2886.txt`, `config_k8_N9408.txt`,
  `config_k9_N25911.txt`: the configurations. Each has one `beta delta` per line after a `k=` line,
  which gives the depth t.
- `data/instance_k5_n177.txt`, `data/instance_k6_n741.txt`: the explicit integer instances (k, n, block
  start, block length, then A).
- `data/factors/`: the non-deficient factors of the depth 7, 8 and 9 products.
- `data/control_k3_N17_search.txt`, `control_k4_N54_search.txt`: the search re-finding the known
  thresholds 17 and 54.
- Source:
  - `src/verify_config.py` (verifier A) and `src/verify_b.py` (verifier B);
  - `src/hall_core.py` (strict minimality and core extraction);
  - `src/search709.c`, `src/prune.py`, `src/prune_fast.py`, `src/product.py`;
  - `run_all.sh` and `SHA256SUMS`.

No files from other repositories are included. Beltran's configuration files and the referee's core
files were read only as data, to compare against.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the approach,
wrote the code, ran the searches and checks, and wrote this text. The two verifiers and `hall_core.py`
were written separately by the same agent; they are not independent human checks. The blind referee
mentioned above was a separate Claude agent session that received only the package.

## License

MIT, see `LICENSE`.
