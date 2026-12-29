# Erdős Problem #933: the record table of 2^k 3^l/(n ln n) is complete to 10^2,000,000

## Statement

Write n(n+1) = 2^k 3^l m with gcd(m, 6) = 1. Erdős asked whether

    limsup_{n→∞} 2^k 3^l / (n log n) = ∞.

This is `Erdos933.erdos_933` in Google DeepMind's Formal Conjectures
(`FormalConjectures/ErdosProblems/933.lean`, tagged `research open` on main on 29 December 2026; no open PR there
mentions 933 with a proof). As in the earlier submissions we write

    f(n) = 2^k 3^l / (n ln n)    (natural logarithm, as in the Lean statement).

Nothing here decides the limsup. This is a finite computation.

## Prior state

* backlands420, erdosproblemaday.com submission **zs28we** (VERIFIED, 24 Dec 2026): the 8 strict records of f up to
  10^300, with the least-element argument below.
* backlands420, **8cauyd** (PARTIAL, 26 Dec): one more record (679 digits) up to 10^1000.
* Nicolas Fernando Martini (rolottr), **8dbgnn** (VERIFIED, 25 Dec), repository
  `rolottr/erdos-933-2adic-record-frontier` at commit 7c4b1ec: the 2-adic bit-run reduction and the complete list of
  **14 strict records up to 10^300,000**. The largest, record 14, is a 281,892-digit n with k = 143,813, l = 500,108
  and f(n_14) = 22,359,840.63…. That README says there is no further record between n_14 and 10^300,000.
* Other #933 work is on a different quantity: tables of A401022 (the largest 3-smooth divisor of n(n+1)) to 10^7
  (thealex9817, **k5bhk6**), later to 4·10^8 in `TheAlex9817/erdos-mining` (folders 933b to 933e), and
  `davidbp87-droid/erdos-933-smooth-part-census` (to 10^300).

We searched for a longer record table (GitHub search for "erdos 933", the live #933 page, the repositories above) and
found none past 10^300,000 as of 29 December 2026.

## Result

Let X = 10^2,000,000. Every claim covers all integers in the stated range, with no assumptions.

1. **No new record.** Every n with n_14 < n ≤ X has f(n) < f(n_14) = 22,359,840.63…. So the 14 records of 8dbgnn
   are all the strict records of f on [2, 10^2,000,000]. This is 6.7 times the digit length of the previous frontier.
2. **Census.** Exactly **177** integers n with 10^300,000 < n ≤ 10^2,000,000 have f(n) ≥ 20,000. They are listed with
   their exact (k, l) in `data/census.tsv`. The largest value is f = 13,126,862.0… at an 824,861-digit n with
   k = 978,035, l = 1,111,784, 2^k ∥ n and 3^l ∥ n+1. Six of the 177 have f ≥ 10^6:

   | log10 n | k | l | side | f(n) |
   |---:|---:|---:|:--|---:|
   | 824,860.25 | 978,035 | 1,111,784 | 2^k ∥ n, 3^l ∥ n+1 | 1.3126·10^7 |
   | 851,771.19 | 1,055,490 | 1,119,316 | 2^k ∥ n, 3^l ∥ n+1 | 1.318·10^6 |
   | 948,867.66 | 896,434 | 1,423,174 | 3^l ∥ n, 2^k ∥ n+1 | 1.213·10^6 |
   | 1,280,356.75 | 3,434,614 | 516,531 | 2^k ∥ n, 3^l ∥ n+1 | 3.458·10^6 |
   | 1,283,797.42 | 2,275,870 | 1,254,828 | 2^k ∥ n, 3^l ∥ n+1 | 2.258·10^6 |
   | 1,918,334.16 | 3,572,440 | 1,766,711 | 2^k ∥ n, 3^l ∥ n+1 | 1.458·10^6 |

3. **Reproduction of the earlier tables by our own programs.** An exhaustive least-element sweep with no filter gives
   records 1 to 8 up to 10^300. Two separately written run scans to 10^300,000 give the same 1,238 integers with
   f > 500.5 as the candidate file of 8dbgnn (`data/cands_300k_a.txt` at 7c4b1ec; `compare_prior.py` does the comparison, and we
   do not redistribute the file). They also give records 9 to 14 with the same (k, l). The 10^2,000,000 pass on its own finds
   record 14 again as the only record after record 13.

**Evidence only, not a proof.** Suppose the residues 3^(-l) mod 2^k behave like random odd numbers. Then the expected
number of n with 10^D1 < n ≤ 10^D2 and f(n) ≥ F is about c·(D2 − D1)/F, where
c = (2/3)/(log10 2 · log10 3 · ln 10) = 2.016. The counts fit this. On (10^300,000, 10^2,000,000] we see 317 n
against 326 expected for F = 1.05·10^4, 177 against 171 for 2·10^4, and 40 against 34 for 10^5. Below 10^300,000 we
see 1,239 against 1,208 for F = 500. This model puts the maximum of f up to X near 0.88 ln X, so it predicts
limsup = ∞. Record 14 is large for its height. Under the model, the chance of a 15th record before 10^2,000,000 was
only about 0.14.

## Method

**Least elements.** Fix n ≥ 2 and let (k, l) be its exact valuations. Then 2^k divides n or n+1, and so does 3^l.
Let n0 ≥ 2 be the least integer with the same two divisibility conditions. Then n0 ≤ n, its valuations are at least
(k, l), and x ln x increases, so f(n0) ≥ f(n). So a strict record is the least element of its own exact class. Any
other element of the class is at least 2^k 3^l, so its f is at most 1/ln n. Hence **every n with f(n) ≥ 1 is the least
element of its exact class.** If 2^k 3^l divides n or divides n+1, then f ≤ (n+1)/(n ln n) < 4.33 = f(2). So only the
two split classes matter.

**Split classes and bit runs (as in 8dbgnn).** Let K, L be maximal with 2^K ≤ X+1 and 3^L ≤ X+1, here K = 6,643,856
and L = 4,191,806. Put W_l = 3^(-l) mod 2^(K+1). For k ≤ K the least element is

* case A (2^k | n, 3^l | n+1): n = s·3^l − 1 with s = W_l mod 2^k, and v2(n) = k exactly iff bit k of W_l is 1;
* case B (3^l | n, 2^k | n+1): n = s·3^l with s = 2^k − (W_l mod 2^k), and v2(n+1) = k exactly iff bit k of W_l
  is 0.

v3 is exactly l iff 3 ∤ s. Let [a, k−1] be the maximal run of bits equal to the bit opposite to bit k, directly below
bit k, and let len = k − a. Case A: bit a−1 is 1, so s ≥ 2^(a−1), and f(n) ≤ 2^k/((s−1) ln n) ≤ 2^(len+2)/ln n. If
s = 1, then n = 3^l − 1 and the same bound holds. Case B: bit a−1 is 0, so s > 2^(a−1) and f(n) < 2^(len+1)/ln n.
So **f(n) ≤ 2^(len+2)/ln n always.**

**The scans.** For every l in [0, L], each program lists every maximal run of equal bits of W_l of length at least t0
whose top bit is below K. From each run it builds the candidate (k = top + 1, case, s) and keeps it if 3 ∤ s and its
approximate f is at least f_min·10^(−0.02). Two parameter sets are used:

* main pass: X = 10^2,000,000, t0 = 32, f_min = 10^4. An unlisted n has len ≤ 31, so f(n) ≤ 2^33/ln n. That is below
  12,436 for n > 10^300,000 and below 418,800 < f(n_13) for n > n_13. Hence the census is complete for f ≥ 20,000
  above 10^300,000, and every record after record 13 is listed.
* check pass: X = 10^300,000, t0 = 16, f_min = 500. It is complete for f > 2^17/ln(10^300) < 190 above 10^300.

The two implementations share no code:

* `src/scanA.c`: l decreasing, W_(l−1) = 3·W_l mod 2^(K+1) (GMP `mpn_mul_1`), start value inv(3)^l by `mpz_powm`.
  Runs are found through aligned 16-bit lanes of equal bits: a run of length ≥ 31 contains one.
* `src/scanB.c`: l increasing, W_(l+1) = W_l/3 in the 2-adic integers by limb-wise Hensel division (no GMP in the
  loop, six l-streams interleaved), start value (3^l)^(−1) by `mpz_invert`. Runs are found as gaps in the transition
  word bit_i XOR bit_(i+1).

Both list exactly the same rows (integer fields identical, floats within 1e-8): 110 rows at X = 10^3000, where a
pure-Python scan gives them too; 1,323 rows at 10^300,000; and 376 rows at 10^2,000,000. Then `src/exact933.c` (GMP)
rebuilds each of the 177 census integers from (l, k, case). It checks v2 and v3 exactly from n itself, checks n ≤ X, and evaluates f from an exact integer
ratio. `verify933.py`, standard library only, rebuilds the 14 records and a sample of census rows in pure Python
(all of them with `--full`).

Compute (Apple M4, shared machine): scanA 2 × 248 CPU-s, scanB 2 × 558 CPU-s for the main pass, under 2 CPU-minutes
for the rest.

## How to check

    ./check.sh                     # exact933 on all census rows + verify933.py + negative controls (a few minutes)
    python3 -I verify933.py --full # also rebuilds all 177 census integers in pure Python (~9 CPU-min)
    ./run.sh                       # recompute everything from scratch (~30 CPU-minutes, needs GMP)

`verify933.py` checks the following:

1. Brute force over n ≤ 10^6 agrees with the least-element enumeration. The same comparison is made with √n in place
   of n ln n, which has 10 records.
2. An exhaustive least-element sweep with no filter up to 10^300 gives records 1 to 8.
3. A pure-Python run scan at X = 10^3000 is identical to the output of both C programs.
4. The 10^300,000 pass: A = B, the run threshold is complete, and the records above 10^300 are records 9 to 14.
5. The main pass: the l-ranges tile [0, L], the header K and L match an exact recomputation, A = B, and the
   completeness bounds hold.
6. `census.tsv` equals the computed census row for row, and its exact f agrees.
7. There is no record after record 14. The main pass on its own gives record 14 as the only record after record 13.
8. All records, and the sampled census rows, are rebuilt exactly in Python with exact valuations.

`--self-test` plants faults and expects each one to be rejected: the √n-control sweep taking the second element of
each class instead of the least, the reference scan with t0 = 20, a row deleted from scanB's output, record 14 with its sides swapped, a census value
altered by one part in 10^9, record 14 given with l−1, an l-range with a hole, and a record chain with record 14
removed.

## Files

* `data/records.tsv`: the 14 strict records to 10^2,000,000 with exact f (45 digits).
* `data/census.tsv`: all 177 n in (10^300,000, 10^2,000,000] with f ≥ 20,000 (l, k, case, log10 n, f, digits,
  run length). n itself is (3^(−l) mod 2^k)·3^l − 1 in case A, and (2^k − (3^(−l) mod 2^k))·3^l in case B.
* `data/census_exact.txt`: the output of `exact933` on the census rows.
* `data/main_{A,B}_{lo,hi}.txt`, `data/check300k_{A,B}.txt`, `data/ref3000_{A,B}.txt`: raw scan outputs.
* `compare_prior.py`: compares our 10^300,000 pass with 8dbgnn's candidate file (download it at commit 7c4b1ec).
* `run.sh` recomputes everything; `make_tables.py` builds the tables; `check.sh` checks the shipped data; `logs/`.

## Scope

This is finite data and a complete finite search: the record table and the census, up to 10^2,000,000. It proves
nothing about the limsup. The heuristic paragraph is evidence only. The approximate f in the scan files is only used
to decide what to print, with a 0.02 margin in log10. Every value quoted above was then recomputed exactly.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and wrote
the text. The bit-run reduction is from 8dbgnn (rolottr). Our part is the two new implementations, the extension from
10^300,000 to 10^2,000,000, the completeness bound written for the census, the census itself, and the exact checks.
