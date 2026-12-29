# Erdős Problem #912: h(n) for every n ≤ 2·10^11, and new terms of OEIS A357389

## Statement

Let h(n) be the number of distinct exponents in the prime factorisation of n! (OEIS A071626). Erdős
asked whether there is a constant c > 0 with

    h(n) ~ c (n / log n)^(1/2)    (n → ∞).

This is `Erdos912.erdos_912` in Google DeepMind's Formal Conjectures (`FormalConjectures/ErdosProblems/912.lean`,
`research open` on main on 29 December 2026; the variant `selfridge`, h(n) ≍ (n/log n)^(1/2), is the solved part).
No open pull request there mentions 912.

**Nothing here bears on the asymptotic question.** This is a finite computation: the exact value of h(n) for every
n ≤ 2·10^11, read off for the fine structure of h that Amiram Eldar recorded in OEIS in 2022 (runs of increasing,
decreasing and equal values, first occurrences).

## Prior state (29 December 2026)

* OEIS [A071626](https://oeis.org/A071626): b-file for n ≤ 10^4 (D. A. Corneth).
* DerFredy, [d9ucdn](https://erdosproblemaday.com/submission/d9ucdn) (VERIFIED, 28 Dec): the full table of h(n)
  for n ≤ 10^8.
* thealex9817, [7yvftt](https://erdosproblemaday.com/submission/7yvftt) (VERIFIED, 25 Dec),
  [TheAlex9817/erdos-mining/erdos/912](https://github.com/TheAlex9817/erdos-mining/tree/main/erdos/912): a census of
  every n in [165,493,254,315, 1.8·10^11], and A357391 a(9) > 1.8·10^11.
* W. S. Kruis ([A357391](https://oeis.org/A357391), Sep 2026; [Xer0H3r0-87/a357391](https://github.com/Xer0H3r0-87/a357391)):
  an exhaustive scan to 165,493,254,314 giving A357391 a(7) = 1,784,800,612 and a(8) = 165,493,254,306. A357391 is
  about strictly **decreasing** runs. Kruis's search code (as the erdosproblemaday.com priority survey notes) and
  thealex9817's census track only decreasing runs.
* erdosproblemaday.com, 10 Nov 2026 (page `/day/912-why-the-ratio-is-2-56-not-2-50`, repository
  [pw/erdosproblemaday-verification/912/cramer-at-1e18](https://github.com/pw/erdosproblemaday-verification/tree/main/912/cramer-at-1e18)):
  the step rule, |h(n+1) − h(n)| ≤ 1 for all n (first proved in the site's July report /report/912; a Lean proof is
  `lefttosolve2/open-math-agents`, `proofs/oeis-a357385.lean`), h(10^k) for k ≤ 18 and the step counts to 10^9. Its
  priority survey (`referee_world.md`) lists A357386, A357387 and A357389 with no extension.
* Y. Guirous, Zenodo [10.5281/zenodo.24682277](https://doi.org/10.5281/zenodo.24682277) (30 Nov 2026): h(10^k) for
  6 ≤ k ≤ 18.
* OEIS entries by Amiram Eldar (Sep 2022), unchanged since 2022 except a format edit of A357387:
  * **[A357389](https://oeis.org/A357389)**, least start of a run of exactly n consecutive integers with strictly increasing h:
    7, 1, 736, 26048, 991434, with the comment "a(6) > 10^7, if it exists" (no pending edit on 29 Dec 2026).
  * [A357387](https://oeis.org/A357387), starts of record-length runs of equal values: 23 terms, the last 3,860,731 (length 221).
  * [A357386](https://oeis.org/A357386), least start of a run of exactly n equal values: b-file for n ≤ 162.
  * [A342091](https://oeis.org/A342091), least k with h(k) = n: b-file for n ≤ 2109 (terms below 10^7).

We found no value of A357389 a(6) anywhere: OEIS (entry and draft queue), GitHub code search for "A357389",
DataCite, the #912 page and the repositories above.

## Result

All statements are exact and cover every integer in the range given.

We computed h(n) for every n with 1 ≤ n ≤ 2·10^11.

**1. OEIS A357389, two new terms** (runs of exactly L consecutive integers with strictly increasing h):

| L | a(L) | h(s−1), h(s), …, h(s+L) | status |
|---:|---:|:--|:--|
| 1–5 | 7, 1, 736, 26048, 991434 | | published, reproduced |
| **6** | **454,765,484** | 12554, **12554 … 12559**, 12559 | new (OEIS: "a(6) > 10^7") |
| **7** | **62,414,811,734** | 130393, **130393 … 130399**, 130399 | new |
| 8 | > 2·10^11 | | lower bound |

So h(454,765,484) < h(454,765,485) < … < h(454,765,489), with h(454,765,483) = h(454,765,484) and h(454,765,489) =
h(454,765,490), and no earlier run of 6 strictly increasing values exists. The same holds for 7 values from
62,414,811,734 to 62,414,811,740. In [1, 2·10^11] there are 23,345 increasing runs of exactly 5 values, 441 of exactly
6, 5 of exactly 7 (at 62,414,811,734; 74,633,201,870; 100,689,849,023; 110,341,786,467; 146,740,686,438) and none longer.

**2. OEIS A357387, 14 new terms** (starts of record-length runs of equal values). The 23 published terms are
reproduced (the last is 3,860,731, length 221). After them:

| start | length | h at the run |
|---:|---:|---:|
| 13,665,725 | 274 | 2432 |
| 26,326,307 | 280 | 3296 |
| 67,059,683 | 292 | 5104 |
| 87,403,573 | 306 | 5752 |
| 166,752,652 | 337 | 7848 |
| 199,964,328 | 355 | 8523 |
| 273,522,549 | 376 | 9881 |
| 367,985,037 | 388 | 11353 |
| 2,476,812,445 | 474 | 28026 |
| 2,705,298,318 | 484 | 29271 |
| 5,745,498,287 | 523 | 41786 |
| 33,609,690,152 | 557 | 97035 |
| 84,397,172,489 | 560 | 150527 |
| 143,610,778,809 | 574 | 194235 |

No run of 575 or more equal values starts at or below 2·10^11.

**3. OEIS A357386** (least start of a run of exactly n equal values): all terms for n ≤ 482, against the published
b-file for n ≤ 162. For example a(163) = 11,654,668, a(482) = 75,254,490,535. a(483) > 2·10^11. Runs of 484 to 574
equal values also occur in the range (`results/first_eq.txt`), but a(483) is not known, so they are not terms of a
contiguous table.

**4. OEIS A342091** (least k with h(k) = n): all terms for n ≤ 227,810, against the published b-file for n ≤ 2109
(terms below 10^7). a(227,810) = 199,993,714,931, and a(227,811) > 2·10^11. Since |h(n+1) − h(n)| ≤ 1 (a theorem, see
below), A342091 is strictly increasing for every n. This immediate corollary answers the question "Is this sequence
strictly increasing?" in its OEIS entry; we claim no novelty for it.

**5. A357391** (strictly decreasing runs): a(1), …, a(8) are reproduced, including W. S. Kruis's a(7) =
1,784,800,612 and a(8) = 165,493,254,306 with his boundary values. **a(9) > 2·10^11**, up from 1.8·10^11 (7yvftt).
In the range there are 447 decreasing runs of exactly 6 values, 8 of exactly 7 and 1 of exactly 8.

**6. The census itself.** Steps n → n+1 with n+1 ≤ 2·10^11: 3,732,966,883 up, 3,732,739,272 down and 192,534,293,844
zero. No step has |h(n+1) − h(n)| > 1. Σ_{n ≤ 2·10^11} h(n) = 30,786,173,211,046,520. max_{n ≤ 2·10^11} h(n) = 227,810,
first at n = 199,993,714,931, and h(2·10^11) = 227,611. The fingerprints Σ n·h(n) and Σ h(n)² mod 2^64 are in
`results/summary.json`.

**Agreement with every earlier value we found:**
* OEIS b-files of A071626 (n ≤ 10^4), A342091 (n ≤ 2109), A357386 (n ≤ 162), A357389 and A357391: equal row by row
  (`results/oeis_comparison.txt`), and the 23 terms of A357387.
* h(10^9) = 18,233, h(10^10) = 54,457 and h(10^11) = 163,168, as on the 10 Nov 2026 page. The step counts up to 10^9
  (22,410,411 up, 22,392,178 down, 955,197,410 zero) equal that page's `controls/bf_1e9.log`.
* d9ucdn (DerFredy): h(10^8) = 6169, maximum 6182 first at n = 99,746,260. 7yvftt (thealex9817): Σ_{n ≤ 10^8} h(n) =
  418,759,897,380, the step counts to 10^8, and all 30 published values in [1.65·10^11, 2.5·10^11]
  (`results/thealex_values.txt`: 18 are among our checkpoints, 12 were recomputed with hpoint, among them
  h(2.5·10^11) = 253,282, outside our range).
* Kruis's boundary values around A357391 a(7) and a(8).

## Method

**The step rule (fast census, `code/h912.c`).** For n ≥ 2,

    h(n) = π(⌊√n⌋) + #{ v ≥ 1 : some prime p with p² > n has ⌊n/p⌋ = v }.

For p² > n, Legendre's formula has the single term v_p(n!) = ⌊n/p⌋. The primes p ≤ √n have pairwise distinct
exponents, all larger than those of the primes above √n (for q ≤ √n, v_q(n!) ≥ ⌊n/q⌋ + 1 > √n > ⌊n/p⌋). This is the
structure of Heyman and Miraj's identity h(n) = #{⌊n/p⌋ : p ≤ n} (arXiv:2309.16072). It is claim 1(a) of the
erdosproblemaday.com verification README of 10 Nov 2026, which also derives the step rule below and from it
|h(n+1) − h(n)| ≤ 1.
The program keeps cnt[v] = #{p : p² > n, ⌊n/p⌋ = v}, D = #{v : cnt[v] > 0} and π(⌊√n⌋). Going from n − 1 to m = n:

* if m = kQ with Q prime and Q² > m (such a Q is unique), Q moves from value k − 1 to k (k = 1: Q = m enters);
* if m = q² with q prime, q leaves the large side, where it had value q − 1, and π(⌊√m⌋) grows by 1;
* otherwise every prime factor of m is at most √m and nothing changes.

The large prime factor is found with a segmented sieve that multiplies together the prime powers p^a ∥ m for
p ≤ √(segment end). If that product is k < m, then m = kQ with Q prime, Q² > m. The few m whose large prime lies
between √(segment start) and √(segment end) are marked separately. No division is needed in the main loop.
A range can start anywhere: the state at x0 is built from π(⌊x0/i⌋) for all i (Lucy_Hedgehog's algorithm).
We ran two processes, [1, 10^11] and (10^11, 2·10^11]. Each overruns its range by 10^7, and runs are credited to the
process that holds their first element. The two agree at n = 10^11, and hpoint confirms the second process's
starting value h(99,990,000,000) = 163,222. Total CPU time:
2,701 CPU-seconds (two processes of 1,320 s and 1,381 s) on an Apple M4, shared with other jobs.

**Second census (`code/hdirect.c`), independent of the step rule.** It stores every exponent e_p(n!) explicitly,
updates them by the factorisation of each n (segmented trial-division sieve) and keeps the multiset of exponent
values. h(n) is the number of distinct values. It uses neither the isolation lemma nor prime counting. Memory is
about N bytes, so we ran it to N = 5·10^8.

**Point routine (`code/hpoint.c`, and the same routine in Python in `code/verify.py`).** It computes h(n) at a
single n with no state. For p ≤ √n it uses Legendre's formula in full. For p > √n the value v occurs iff the interval
(max(√n, n/(v+1)), n/v] holds a prime; it scans that interval downwards with a deterministic Miller–Rabin test. It
takes the union of all values and counts it, with no assumption that the two groups are disjoint.

**Brute force (`code/brute.py`).** It keeps every exponent of every prime; we used it for n ≤ 2·10^5.

**Runs.** A run of exactly L strictly increasing values starting at s means h(s) < h(s+1) < … < h(s+L−1), with
h(s−1) ≥ h(s) (or s = 1) and h(s+L−1) ≥ h(s+L). This is the definition in A357389. A357391 (decreasing) and A357386
(equal values) are read the same way. For every L we record the least s in the range. A357387 lists the runs of
equal values that are longer than every earlier one. We take them from the same table (a run is a record iff no run
of equal or greater length starts earlier).

## How to check

Quick (Python 3 standard library only, about a minute of CPU):

    python3 code/verify.py              # point checks of the new terms, controls, table structure
    python3 code/verify.py --self-test  # negative controls; each must be rejected
    sh code/controls.sh                 # C programs vs brute force on n <= 2e5; two broken builds must fail

`verify.py` recomputes h from the definition at every point of the two new A357389 runs, of the published
terms of A357389 and A357391 below 10^10, and of sample rows of the other tables. It compares the table prefixes
with the published OEIS terms and checks the internal consistency of the tables (contiguity, monotonicity, records
against first occurrences). The self-test runs two broken point routines against brute force, shifted and
wrong-length claims, a Carmichael number and a strong pseudoprime, and a decreasing run offered as an increasing
one. All must be rejected.

C point checks (seconds):

    cc -O3 -o hpoint code/hpoint.c
    ./hpoint 454765483 454765484 454765485 454765486 454765487 454765488 454765489 454765490

Full reproduction (`run.sh`, about 47 CPU-minutes): the controls, the two-process census to 2·10^11, the merge, the
second census to 5·10^8 compared table by table (`code/compare_prefix.py`), and the point checks. `results/` holds
the output:

| file | content |
|---|---|
| `first_inc.txt` | L, least start of a run of exactly L strictly increasing values (A357389) |
| `first_dec.txt` | the same for strictly decreasing runs (A357391) |
| `first_eq.txt` | the same for runs of equal values (A357386; lengths with no run in range are absent) |
| `A357387_records.txt` | start, length of every record-length run of equal values |
| `first_val.txt` | v, least n with h(n) = v (A342091) |
| `long_runs.txt` | every increasing run of length ≥ 5 and decreasing run of length ≥ 6, with h(s−1) … h(s+L) |
| `checkpoints.txt` | h(n) at every multiple of 10^8 and at the special points named in h912.c |
| `summary.json` | step counts, Σh(n), fingerprints Σ n·h(n) and Σ h(n)² mod 2^64, merged tables |
| `A357387_values.txt` | h at the start of each new record run (hpoint) |
| `direct_5e8.txt` | the two censuses on n ≤ 5·10^8: all tables, step counts, Σh and fingerprints equal |
| `point_checks.txt` | 314 checks by hpoint (4,797 evaluations, 0 failures): every point of the 5 increasing runs of 7, the 9 decreasing runs of ≥ 7 and the first 20 increasing runs of 6, with their outer neighbours; ends and neighbours of all record runs (every point for those below 10^9); ends of 72 A357386 runs; 80 A342091 rows; 85 checkpoints; 8 of thealex9817's values |
| `controls.txt` | output of `code/controls.sh` |
| `oeis_comparison.txt` | the OEIS b-files (with SHA-256) against our tables |
| `thealex_values.txt` | thealex9817's 30 published values against ours |

## Scope

* Finite data. The asymptotic constant of #912, and whether it exists, are untouched.
* "Least" claims are claims about the exhaustive scan of [1, 2·10^11]. For A357389 a(6) and every table entry
  below 5·10^8 there are two independent programs. An independent census by a separate Claude referee subagent confirmed
  every result up to 10^11, including a(7) and that it is the least. Above 10^11 the scan is one program (h912.c), checked against
  every published value we could find in that range and at its run boundaries by an independent point routine.
* Values not found in the range are reported only as lower bounds (> 2·10^11).
* The fast census relies on the isolation lemma above (a proved statement, and checked here: the second census agrees
  with it on n ≤ 5·10^8 and the point routine, which does not use it, at 4,797 points up to 2·10^11). The Miller–Rabin
  tests are deterministic (7 bases valid for all 64-bit integers in C; the first 12 primes, valid below 3.3·10^24, in
  Python).

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. No human mathematician has checked it. The data are our own computation; the OEIS terms quoted
for comparison are cited, not redistributed.

## License

MIT, see LICENSE.
