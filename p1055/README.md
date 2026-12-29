# Erdős Problem #1055: a certified table of primes of every Erdős–Selfridge class up to 100

## Statement

A prime p is in class 1 if p + 1 has no prime factor other than 2 and 3. Otherwise p is in class r if every
prime factor of p + 1 is in some class ≤ r − 1, with equality for at least one of them. Equivalently,
class(p) = 1 + max class of the prime factors of p + 1. This is the "+" classification of OEIS A005113 and the
predicate `Erdos1055.IsOfClass` of Google DeepMind's Formal Conjectures (`FormalConjectures/ErdosProblems/1055.lean`).

Erdős #1055 asks whether every class contains infinitely many primes (`erdos_1055`, research open), and how
p_r^(1/r) behaves, where p_r is the least prime of class r. Erdős conjectured p_r^(1/r) → ∞
(`erdos_1055.variants.erdos_limit`), Selfridge that it stays bounded (`erdos_1055.variants.selfridge_limit`).
Both are open in Formal Conjectures (checked on `main`, 29 December 2026; no open pull request touches them).

This repository is finite data. It gives upper bounds for p_r and does not decide either question.

## Prior state

* OEIS A005113 lists p_1, ..., p_21. The last terms are a(17)–a(19) by J. McCranie (May 2026), a(20) by
  M. Davis (Nov 2026) and a(21) = 2111817171521053 by Minjie Li (13 Dec 2026). Li's exhaustive search
  found no other class-21 prime below 3·10^15. M. F. Hasler (2007) noted p_{r+1} ≤ min{2k·p_r − 1 prime}.
* Exact class censuses: D. Balsa to 10^9 (erdosproblemaday.com/submission/tyywv7) and thealex9817 to 10^10
  (/submission/x3ckuw). Both VERIFIED.
* **Iban Ameztoy, /submission/3n7ciz (VERIFIED 27 Dec 2026)**: one prime of exact class r for every r from 1 to
  43, with a Lean proof. Rows 1–21 are A005113; rows 22–43 are upper bounds below 6^r (r ≤ 24), 7^r (25–30),
  8^r (31–38) and 9^r (39–43). The review quotes r-th roots of "about 5.9 at r = 22" rising "to 8.9 at
  r = 43". The entries themselves are not public.
* **A withdrawn OEIS table.** On 18 Oct 2026 S. Fürstenberg added a(20)–a(396) to A005113 with a b-file for
  n = 1..396 (oeis.org/history?seq=A005113, edits #78 and #84). That b-file was publicly hosted on OEIS from
  18 Oct to 26 Nov 2026, when it was removed from the server because its values were not known to be least.
  The history shows the first data values in full: a(22) = 105590858576052649, a(23) = 633545151456315893 and
  a(24) = 17739264240776845003. All are valid primes of those classes, and all are values of the greedy Hasler
  chain from a(21) (see below). On 20 Nov 2026 M. Davis uploaded a corrected b-file (edit #87) and wrote that it
  has smaller values of a(20), a(22) and a(24). Those values are not shown in the history, so we do not know them.
  The target file `erdos-1055-erdos-selfridge-class-a20.md` of github.com/elder-plinius/V3R1T4S asks for a
  class-22 prime below 105590858576052649.
* Other #1055 rows (k2gvf3, Lean proofs for classes 1–7; pchg5n, lower bounds) are about other questions.

So claimed primes of every class r ≤ 396 were public for five weeks, without certificates. We looked at OEIS
(A005113 and its history, A090468, A129474, A129475, the A129469–A129478 family), the #1055 page and its 5
submissions, GitHub repository and code search, and a web search. We found no other table for r > 43, and none,
before this one, with certificates for r > 43.

## Result

`data/certificates.txt` gives, for **every r from 1 to 100**, a prime P_r of exact class r. Each one comes with a
complete certificate: the factorisation of P_r + 1, then of the next prime down, and so on to a prime below
10^9. Every prime in these chains has a primality proof. So p_r ≤ P_r for all r ≤ 100.

* r = 1..13: P_r is the least prime of class r. Our census of all 50,847,534 primes up to 10^9 shows it
  (`data/census_1e9.txt`). The census agrees with what the review of tyywv7 reports: 13 classes occur,
  1011 primes have class ≥ 11, and 2 have class 13. These are A005113(1..13).
* r = 14..21: the search finds P_r = A005113(r). Minimality is from OEIS, not from us.
* r = 22..100: upper bounds, with no claim that they are least. Selected rows (digits, r-th root):

| r | P_r | digits | P_r^(1/r) |
|---|---|---|---|
| 22 | 96798790790208113 | 17 | 5.917 |
| 23 | 633545151456315893 | 18 | 5.943 |
| 24 | 3101671446067104073 | 19 | 5.895 |
| 25 | 24813371568536832583 | 20 | 5.967 |
| 30 | 12797441598663332419456261 | 26 | 6.869 |
| 40 | 4529477668657118823904794699756520021 | 37 | 8.249 |
| 43 | 24937265484596787362349340803803705891233 | 41 | 8.699 |
| 44 | 65937581607633286178868355136335220276581 | 41 | 8.467 |
| 50 | (see data/entries.tsv) | 50 | 9.601 |
| 60 | | 63 | 11.188 |
| 70 | | 78 | 12.713 |
| 80 | | 92 | 14.072 |
| 90 | | 109 | 15.866 |
| 100 | | 125 | 17.454 |

Comparison with earlier bounds (`data/comparison.tsv`, made by `compare_prior.py`):

* r = 22: 96798790790208113 = 6·16133131798368019 − 1 is below Fürstenberg's original value 105590858576052649
  (factor 1.09), so it meets the V3R1T4S class-22 target. Davis's corrected a(22) is smaller than Fürstenberg's,
  but we do not know it, and it could be smaller than ours.
* r = 23: our P_23 = 633545151456315893 is exactly the withdrawn a(23).
* r = 24: our P_24 = 3101671446067104073 is below Fürstenberg's a(24) = 17739264240776845003 (factor 5.7).
  Davis's corrected a(24) is again unknown.
* r = 22..43: every entry is below the bound stated for 3n7ciz (6^r, 7^r, 8^r, 9^r). At r = 43 our root is 8.699,
  against 8.9 in the review. That comparison rests on the review's rounded value: if the root of 3n7ciz is at
  least 8.85, our entry is smaller by a factor of at least (8.85/8.699)^43 ≈ 2.1. We cannot compare the other
  rows with 3n7ciz, because its entries are not public. Note also that 3n7ciz has Lean proofs, while our
  certificates are checked by a Python verifier. Our program with beam width 2000 gives
  roots 5.917 at r = 22 and 8.937 at r = 43, the two values the review quotes. With width 300,000 the entries go
  down at r = 24, 25, 30–35, 40, 43, 44 and 45, by factors from 10^0.05 to 10^1.05.
* r = 22..100 against the greedy chain of Hasler's bound started from a(21) (each step takes the least prime
  2k·g − 1). Its values at r = 22, 23 and 24 are exactly Fürstenberg's withdrawn a(22), a(23) and a(24), so the
  withdrawn table appears to follow this chain. Our entry equals the greedy one at r = 23 and is smaller at every
  other r: by 10^0.04 at r = 22, 10^2.4 at r = 30, 10^4.7 at r = 43 and 10^39.8 at r = 100.
* What is new is therefore not that classes 44–100 contain primes. It is the first public table for r ≤ 100
  with full certificates: the complete factorisation of p + 1 at every level and a Lucas N+1 proof for every prime.
  Its entries are also below the greedy chain that the withdrawn file appears to follow.

Checks against independent data. Both are in `logs/`.

* Our search keeps no class-21 prime below 3·10^15 other than a(21). The next one it knows is 12799609158620957.
  This agrees with Li's exhaustive search.
* The search levels for classes 13, 14 and 15 were compared with the complete published lists A090468, A129474
  and A129475 (10,000 terms each, up to 2.2·10^11, 1.5·10^12 and 1.1·10^13). Every prime the search found in those
  ranges is on the list. It found 9789, 9672 and 9480 of the 10,000. The first one it missed is 3.48·10^10,
  9.24·10^10 and 3.59·10^11 respectively. So the search is complete near the bottom of each class, but it is not
  exhaustive.

## Method

1. `src/census.c`: an exact census of every prime p ≤ 10^9, by a segmented sieve over n = p + 1. The small primes
   (≤ √(10^9 + 1)) are divided out of n. What is left is 1 or a single prime ℓ ≤ n/2 < p, whose class was stored
   earlier (4 bits per odd number). It reproduces π(10^9) = 50,847,534, the least primes of classes 1–13, and the
   class totals reported for tyywv7.
2. `src/beam.c`: a search, level by level. Level 8 is the census list of class 8. Level r (9 ≤ r ≤ 100) holds the
   census primes of class r (up to 10^9) and the K smallest primes p > 10^9 of the form p = m·q − 1. Here q is on
   level r − 1, m is even and m ≤ 10^7, and every prime factor of m has class ≤ r − 1. Then the largest class
   among the factors of p + 1 = m·q is exactly r − 1, so p has class exactly r. The products m·q are taken in
   increasing order from a heap with one cursor per q. Candidates are sieved by the primes 3..251, then tested with
   GMP's BPSW test. K = 300,000 for r ≤ 40, 60,000 for r ≤ 60, 12,000 for r ≤ 80 and 3,000 for r ≤ 100. About 20
   CPU minutes on an Apple M4.
3. `make_table.py`: takes the least prime of each level and its chain from the search output. It adds the census
   minima for r ≤ 7 and writes `data/certificates.txt` and `data/entries.tsv`.

Widening the beam changes little: widths 2000, 20,000, 100,000 and 300,000 give the same entries for most r.
Seeding classes 13–15 with the complete OEIS lists also changed no entry up to r = 29. The size of the entries is
set by how sparse each class is near its least element, not by the width.

## How to check

```
python3 verify1055.py            # about 1 s: checks all 100 certificates
python3 verify1055.py --self-test   # about 20 s: positive and negative controls
```

The verifier (Python 3 with sympy) does not use the search code. For each entry it checks:

* **Arithmetic.** Each chain link satisfies value + 1 = m·parent, with 2 ≤ m < parent. m is factored by
  trial division.
* **Primality.** The bottom prime (≤ 10^9) is tested with `sympy.isprime`, which is deterministic below 2^64.
  Every other prime N in a chain has N + 1 = m·q, with q already proved prime and (q − 1)^2 > N. The verifier
  searches for P with Jacobi((P^2 − 4)/N) = −1, then checks that N divides U_{N+1}(P, 1) and that
  gcd(U_{(N+1)/q}(P, 1), N) = 1. By the N + 1 theorem (Morrison 1975; Brillhart, Lehmer and Selfridge 1975),
  every prime factor of N is then ≡ ±1 (mod q), hence ≥ q − 1 > √N, so N is prime. Primes below 2^64 must also
  pass `sympy.isprime`.
* **Class, two ways.** (a) class(p) = 1 + max class of the prime factors of p + 1, recursively down to
  3-smooth p + 1. (b) The literal recursion of Formal Conjectures' `IsOfClass`, evaluated for r = 1, 2, …
  over all the primes involved at once. It must give exactly one class, the stated one.

The self-test does the following.

* It compares the Lucas test with sympy on all 296,267 numbers N = m·q − 1 with q < 3000, m even and
  (q − 1)^2 > N. They agree: 42,694 primes are proved and 253,573 composites rejected.
* It checks a(1..21) of A005113 under both class recursions.
* A brute-force census to 10^6 gives the least primes of classes 1–9.
* It rejects seven tampered copies of the class-100 certificate: the entry plus 2, a class label of ±1, a changed
  multiplier, a changed bottom, a removed link, and a composite m·q − 1. The untampered certificate passes.

`run.sh` rebuilds everything from source: it builds and runs the census and the beam, builds the table, verifies
it, runs the self-test and the comparison (set `PYTHON` to a Python with sympy, and `GMP` to the GMP prefix). A rerun
with the final sources gave byte-identical chains, levels and certificates. `cross_check_oeis.py` repeats the comparison with the OEIS lists. Its
header explains how to get those lists; the b-files are not included here.

## Independent review

A separate Claude referee subagent, working blind from the package, did the following:

* rebuilt the class of all 839 primes in the recursion in two ways, by 1 + max and by a literal transcription
  of Formal Conjectures' `IsOfClass`;
* re-derived every Lucas N+1 proof (3,923 links) and checked sympy primality, with zero failures;
* rejected 4 forged certificates, one of which hides a higher-class prime in the multiplier.

It found the mathematics sound. Its two wording objections, about the withdrawn OEIS table, are addressed above.

## Files

* `data/certificates.txt`: the 100 entries and their chains (737 distinct chain primes).
* `data/entries.tsv`: class, prime, digits, log10, r-th root and status of each entry.
* `data/comparison.tsv`: comparison with the greedy chain and with the bounds of 3n7ciz.
* `data/levels.tsv`: for each level, the number of nodes, the tests run, and the least and largest node.
* `data/lowend.txt`: the 20 smallest primes found in each class, with multiplier and parent.
* `data/census_1e9.txt`: class counts and least primes of the census to 10^9.
* `src/census.c`, `src/beam.c`, `make_table.py`, `verify1055.py`, `compare_prior.py`,
  `cross_check_oeis.py`, `run.sh`.
* `logs/`: the outputs of the search (`beam.log`), the verifier, the self-test, the comparison, the OEIS
  cross-check and the class-21 check against Li's search (`li_check.log`).

## Scope

Rows 1–13 are exact, from our census. Rows 14–21 equal A005113, and their minimality rests on OEIS. Rows 22–100
are upper bounds, p_r ≤ P_r; none is claimed to be least. The search is a beam, not an exhaustive enumeration. It
misses some primes of each class, as the OEIS comparison shows. The rise of P_r^(1/r) (5.9 at r = 22, 8.7 at
r = 43, 17.5 at r = 100) comes partly from the narrower beam used at large r. It is not evidence about p_r^(1/r)
itself, and it says nothing for or against the conjectures of Erdős or Selfridge. Nothing here bears on whether
each class is infinite.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. No other person has checked the mathematics. The comparison with 3n7ciz uses only what its public
review states.

## License

MIT, see `LICENSE`.
