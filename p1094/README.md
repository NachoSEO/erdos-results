# Erdős #1094: no new exceptional binomial coefficient with n ≤ 10^10

**Finite partial result.** This is a computer census, not a proof of finiteness. Problem #1094 stays open.

## Statement

Call a pair (n, k) *exceptional* if 1 ≤ k, 2k ≤ n, and every prime factor of C(n, k) exceeds
max(⌊n/k⌋, k). This is the condition of the Formal Conjectures statement `erdos_1094`:
`(n.choose k).minFac > max (n / k) k`. A prime p ≤ max(⌊n/k⌋, k) is called *eligible*. Problem
[#1094](https://erdosproblemaday.com/problem/1094) asks whether only finitely many pairs are
exceptional. Erdős, Lacampagne and Selfridge (Acta Arith. 49, 1988) list 14:

(7,3), (13,4), (14,4), (23,5), (44,8), (46,10), (47,10), (47,11), (62,6), (74,10), (94,10), (95,10), (241,16), (284,28).

## Result

**Theorem (computer-assisted).** For every pair with 1 ≤ k and 2k ≤ n ≤ 10^10, (n, k) is
exceptional if and only if it is one of the 14 pairs above.

Two programs written separately by the same agent found this. They are organised differently and
use different divisibility tests. They agree on the 14 pairs, on the number of candidate pairs examined
(200,068,963,104 in case A and 111,029,842,271 in case B). They also agree on 38 × 3 bucket
fingerprints: counts and 64-bit hashes of three intermediate sets, which together hold
8,232,481,546 pairs.
See [Two programs](#two-programs-and-the-fingerprints).

## Prior state

| Source | What it covers |
|---|---|
| David Balsa, EPAD submission [82yd4c](https://erdosproblemaday.com/submission/82yd4c) (VERIFIED 28 Dec 2026), [repo](https://github.com/davidbp87-droid/erdos-1094-exception-census-2m) | **all k, n ≤ 2,000,000**: the 14 pairs |
| [Mercurial36/erdos-1094](https://github.com/Mercurial36/erdos-1094) | Lean, all k, n ≤ 100,000; complete columns 201 ≤ k ≤ 210; upper parts of five more columns |
| Jarosz / 0kwas, [isitsolved 2611.00169](https://isitsolved.com/journal/2611.00169) | k ≤ 300 with n ≤ 2·10^6; k ≤ 10^4 with n < k²; 301 ≤ k ≤ 3000 with n ≤ 2·10^7; k ≤ 10^5 with n ≤ 20k; k ≤ 200 for all n (from a #1093 search) |
| isitsolved [iis:2611.00539](https://isitsolved.com/journal/2611.00539) (30 Nov 2026) | n < k² for all k ≤ 10^7 (Lean-checked for k ≤ 1000); all n for k ≤ 40 |
| JuryBu/swarm_math, results/51 (22 Dec 2026; unverified, log-only receipts) | claims all n for 1 ≤ k ≤ 357 |
| S. Riasat, [arXiv:2612.35241](https://arxiv.org/abs/2612.35241) | the n > k² form for every k ≤ 300 |
| [joeyhlu](https://github.com/joeyhlu/erdos-lacampagne-selfridge-binomial) | k < 2^20, n < 200k (pairs with least prime factor > max(n/k, 13)) |
| [yotam1001](https://github.com/yotam1001/erdos-lacampagne-selfridge-counterexamples) (commit 3ead8eb), unverified | binary-submask scan `search/kummer_1094.c`, claimed for all k with n ≤ 10^7; box-tree search of 2k ≤ n ≤ min(10^36, 2^20·k) for pairs with least prime factor > max(n/k, 17) |
| Javi Lopez, EPAD [bdrwh3](https://erdosproblemaday.com/submission/bdrwh3); DotCSV notes | theory: at most X^(0.525+o(1)) exceptional pairs with n ≤ X, and bounds on log n |

**Baseline, derived by us from these sources.** The only verified all-k census is 82yd4c
(2·10^6). yotam1001's unverified submask scan (`kummer_1094.c`) claims all k up to 10^7. Taking
the union, and trusting the unverified searches, every k ≤ 300 is covered for all n (k ≤ 210 by
complete columns, and 211 ≤ k ≤ 300 by Riasat for n > k² together with Jarosz for n < k²). If
JuryBu's claim is counted, every k ≤ 357 is covered. For k ≥ 17 the yotam1001 region n ≤ 2^20·k is also covered, since an
exceptional pair with k ≥ 17 has least prime factor > max(n/k, 17). The first k that the union
leaves open is k = 358, from n = 358·2^20 + 1 = 375,390,209 onwards. Without JuryBu's claim it is
k = 301, from n = 301·2^20 + 1 = 315,621,377. So the best uniform bound that public sources give is
**n ≤ 375,390,208 ≈ 3.75·10^8**, or 3.2·10^8 without JuryBu. The only one of them verified on
Erdős Problem a Day gives **2·10^6**. This census reaches **10^10**, about 27× more, with its own
computation throughout. It relies on none of the searches above. Its genuinely new region is
358 ≤ k < n/2^20 with n ≤ 10^10, that is 358 ≤ k ≤ 9536. No public source we found covers that
region.

Formal Conjectures: `ErdosProblems/1094.lean` is tagged `@[category research open]`, and no open
pull request claims the main statement (checked 30 Dec 2026).

## Method

**Kummer's criterion.** A prime p does not divide C(n,k) if and only if adding k and n − k in
base p has no carry. Equivalently, k mod p^i ≤ n mod p^i for every i ≥ 1, or every base-p digit
of k is at most the digit of n in the same place. The pair is exceptional iff this holds for every
eligible p. In particular p = 2 is always eligible (k ≥ 2 for the pairs that matter), so k must
be a bitwise submask of n. Note that k = 1 is never exceptional: C(n,1) = n.

**Lemma A.** Let (n, k) be exceptional, and suppose every prime factor of k + 1 is eligible.
Then (k + 1) | (n + 1).

*Proof.* Let m = p^e be a maximal prime power dividing k + 1. Then k ≡ −1 (mod m), so
k mod m = m − 1. Because p is eligible, Kummer gives n mod m ≥ m − 1, so n ≡ −1 (mod m). By the
Chinese remainder theorem, n ≡ −1 (mod k + 1). ∎

The hypothesis holds when k + 1 is composite, because its prime factors are then ≤ (k+1)/2 ≤ k.
It also holds when k + 1 is prime and n ≥ k(k + 1), because then k + 1 ≤ ⌊n/k⌋. **Case A** is
these pairs. For them n = k + t(k + 1) with t ≥ 1, and t ≥ k when k + 1 is prime.

**Lemma B.** Let (n, k) be exceptional with k + 1 prime and n < k(k + 1) (**case B**). Then for
every maximal prime power m of k + 2 with m ≥ 3, (n + 2) mod m ∈ {0, 1}.

*Proof.* k + 1 is an odd prime (k = 1 is never exceptional), so k is even and k + 2 ≥ 4 is
even. Its prime factors are therefore ≤ (k + 2)/2 ≤ k, and they are eligible. For m = p^e
maximal with m ≥ 3, k ≡ −2 (mod m), so k mod m = m − 2. Kummer gives n mod m ≥ m − 2, that is
n ≡ −2 or −1 (mod m). ∎

Lemma A is not new: the same divisibility is used, for n ≥ kP with P > k prime, in the column
search of Mercurial36/erdos-1094 (Lean lemma `successor_dvd`), and Riasat works with congruences
of this kind. Lemma B is the same argument applied to k + 2.

Cases A and B cover every pair with k ≥ 2. So every exceptional pair with n ≤ N lies in an
explicit progression family: a single residue modulo k + 1 in case A, and 2^ω residues modulo
M = ∏ m in case B. Both programs enumerate these families and test each candidate.

**The test.** Both programs first test p = 2 and p = 3, then 5, 7, 11 and 13 (when eligible).
Then they test every remaining eligible prime:

* primes p ≤ max(k, 200) with p ≤ E = max(⌊n/k⌋, k) (211 in verify.c), each tested directly;
* if E > max(k, 200), then E = ⌊n/k⌋ > k, and a prime p ∈ (k, E] divides C(n,k) exactly when it
  divides one of n, n − 1, …, n − k + 1 (since p ∤ k!). Remove the primes ≤ k from each of these
  k numbers, leaving r. From ⌊n/k⌋ ≥ k + 1 we get ⌊n/k⌋² > n ≥ r. So r has no prime factor in
  (k, E] iff r = 1 or r is a prime > E. Primality is decided with deterministic Miller–Rabin for
  64-bit integers.

A program stops with `UNRESOLVED` if its prime table (2^25 or 2^24) runs out before a test is
complete. That never happened.

## Two programs and the fingerprints

| | `src/census.c` | `src/verify.c` |
|---|---|---|
| order | k outer; segmented sieve gives primality of k + 1 and the factorisation of k + 2 | n outer; segmented sieve factors every n + 1 |
| case A | step n = k + t(k+1) | every divisor d = k + 1 of n + 1 with 3 ≤ d ≤ n/2 + 1 (and n ≥ (d−1)d if d is prime) |
| case B residues | closed-form CRT, sum of r_i·e_i | incremental (Garner) CRT |
| p-divisibility | base-p digit comparison | Legendre's formula Σ ⌊n/p^i⌋ − ⌊k/p^i⌋ − ⌊(n−k)/p^i⌋ (popcount form for p = 2) |
| Miller–Rabin bases | the 12 primes 2..37 | {2, 325, 9375, 28178, 450775, 9780504, 1795265022} |

The two programs examine the same candidate set, so they must agree on more than the final
list. Both print, for each bucket of 2^28 consecutive values of n, the count and the sum mod 2^64
of a 64-bit hash of (n, k) for three sets:

* F_A: case-A candidates with 2 ∤ C(n,k) and 3 ∤ C(n,k);
* F_B: the same for case-B candidates;
* F13: pairs of F_A ∪ F_B where no prime p ≤ min(13, E) divides C(n,k).

Totals for n ≤ 10^10 (identical in both outputs):

| set | count | hash sum |
|---|---:|---|
| F_A | 8,226,074,209 | b65b97b3613b7a18 |
| F_B | 6,407,337 | 2699f7345a30a12a |
| F13 | 980,307,123 | 958781a2ab0d1915 |

A third program, `src/brute.c`, does not use Lemmas A or B. For every n ≤ X it walks through
all submasks k of n, the only pairs with C(n,k) odd, and decides each pair by Legendre's formula.
It also computes F_A, F_B and F13 directly from their definitions. With X = 2,000,000 it
examines 4,309,861,386 pairs with k ≥ 2. That is exactly the count in Balsa's verified
submission. It finds the same 14 pairs and the same three fingerprints as census and verify
(`data/brute_2e6.txt`, `data/census_2e6.txt`, `data/verify_2e6.txt`). Negative controls: two
mutants of census.c are built with one wrong residue each (`-DMUTANT_A` uses n ≡ k − 1 mod k + 1;
`-DMUTANT_B` uses −3 for −2 in Lemma B). Both disagree with brute already at n ≤ 3000. One
finds 9 of the 14 pairs, the other 9 too, and their fingerprints differ.

## How to check

```sh
sh run.sh           # about 1-2 minutes: brute = census = verify at N = 3000, 10^5, 10^6; mutants rejected; check.py
sh run.sh full      # also reruns both 10^10 computations and compares with data/
python3 check.py    # definition-level checks with exact integers, and census vs verify on data/
```

You need a C compiler (cc/clang/gcc, C99 with `unsigned __int128`) and Python 3 (standard
library). Single-core times on an Apple-silicon Mac: census to 10^10, 11 min; verify to
10^10, about 30 min; brute to 2·10^6, 3 min. Both programs also take a range: `census N2 N1`
and `verify N2 N1` restrict to n ∈ [N1, N2], so one bucket (for example
`census 8321499135 8053063680`, bucket 30, about 3 minutes) can be rerun alone and compared with
the matching `bucket` line in `data/`. We did this for bucket 30. The line is identical:
`bucket 30 FA 220818695 b07ce1015132d61b FB 103858 7637fc4524bf8c9a F13 26314725 39677b760779977e`.

`check.py` independently recomputes the 14 pairs and nine near misses from the definition with
`math.comb`. It runs a full definition census for n ≤ 400 and compares the two 10^10 outputs line
by line. `check.py --self-test` shows that mutated outputs are rejected.

## Files

* `src/census.c`, `src/verify.c`, `src/brute.c`: the three programs (MIT).
* `data/census_1e10.txt`, `data/verify_1e10.txt`: full outputs to 10^10, with all 38 bucket lines and the exceptions.
* `data/{brute,census,verify}_2e6.txt`: the three outputs at 2,000,000.
* `data/*.time`: wall-clock and CPU times of the runs. The 10^10 census was built (clang -O3 -march=native) before the
  two `#ifdef MUTANT_*` negative-control blocks were added to census.c. Without those macros the code is identical.
* `check.py`, `run.sh`.

## Scope

* The statement covers every pair (n, k) with 2k ≤ n ≤ 10^10, with no restriction on k.
  Nothing is claimed for n > 10^10, and nothing about finiteness.
* The result rests on two programs written by the same AI agent, though organised
  independently. On n ≤ 2·10^6 a third, lemma-free program confirms them, and that program
  reproduces a public pair count exactly. There is no formal proof.
* Lemmas A and B are elementary, and their proofs are above. Both programs depend on them. A
  program with a wrong residue is caught at once by the brute-force comparison.

## Independent review

Before submission, a blind referee reviewed the package. It was a separate Claude session that saw
only this repository. It wrote its own code and ran none of ours. Its own lemma-based census to
10^10 matched all 38 bucket fingerprints. Its lemma-free scan covered every k for n ≤ 10^8, and
every 2 ≤ k ≤ 10^5 for n ≤ 10^10. It also checked 26,000 random k up to 5·10^9. It found exactly
the 14 pairs, and it confirmed both lemmas and the completeness of the case split. Its verdict was
"holds with fixes". Those fixes (citations and wording) are applied here.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) found the
lemmas, wrote the code, ran the computations and wrote this text. Nacho Mascort has not
re-derived the mathematics himself. No human referee has checked it.

MIT licence, © 2026 Nacho Mascort.
