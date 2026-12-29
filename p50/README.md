# Erdős Problem #50: exact counts of n ≤ N with φ(n) < c·n, up to N = 10^11

## Statement

Let f be the distribution function of φ(n)/n:

    f(c) = density of {n : φ(n) < c·n},   0 ≤ c ≤ 1.

Schoenberg proved that f exists, and Erdős that it is purely singular. Erdős asked whether there is **no** x at which
f′(x) exists and is positive. This is `Erdos50.erdos_50` in Google DeepMind's Formal Conjectures
(`FormalConjectures/ErdosProblems/50.lean`). On main on 29 December 2026 it is tagged `research open`, while
`erdos_50_schoenberg` and `erdos_50_singular` are `research solved`. No open PR there is about #50.

Here we compute the finite counts

    C(N, c) = #{ 1 ≤ n ≤ N : φ(n) < c·n }     (strict inequality, as in the Lean definition),

so f(c) = lim C(N, c)/N. **A finite count cannot decide #50.** This is finite data on f only, and it says nothing
about f′.

## Prior state

* **nzz3e8**, David Balsa, erdosproblemaday.com, VERIFIED 25 December 2026. Repository
  `davidbp87-droid/erdos-50-census-1e9`, commit 8be9f4299b02cda75449cc98708607c39717f5ba. It gives exact C(10^9, c)
  for c = 1/20, …, 19/20, 1/3, 2/3, plus checkpoints at 10^6, …, 10^9 for c = 1/4, 1/2, 1/3, 2/3, 3/4. Its README
  cites an earlier table at N = 10^7 (Open Problems Lab). The review reproduced all 21 counts at 10^9 with the
  referee's own integer sieve.
* The other six #50 rows on the site prove things about the singular structure; none is a census. They are
  nup4rk (points of infinite upper Dini derivative have full dimension), daa4ll (the finite positive derivative set is
  null for a gauge), igke05 (a Lean two-cell criterion), and chd8y6, tagwck, snbhaw (F. Italiano).
* We searched for a census past 10^9 on 29 December 2026 and found none. We looked at the live #50 page, the GitHub
  repository search ("erdos 50 phi", "erdos-50 census", "erdos 50 totient", "erdos50") and Balsa's repositories.
  OEIS has no entry for the counting sequences: we searched the values for c = 1/2, 1/3, 2/3, 1/4, 3/4 at
  10, 10^2, … and Balsa's values at 10^6–10^9.
  Exception: OEIS A119434 (A. Eldar) gives the odd n < 10^k with 2φ(n) < n for k ≤ 10. Adding N/2 − floor(log2 N)
  gives C(10^k, 1/2), and our data match it at every k ≤ 10. So that one column up to 10^10 was already public. Also,
  C(10^11, 1/2)/10^11 = 0.5112076 lies inside Kobayashi's density bounds (0.51120, 0.51176), cited in A119432.

## Result

All counts below are exact. They cover every integer 1 ≤ n ≤ 10^11 and make no assumptions.

**1. The 21 thresholds of nzz3e8 at N = 10^10 and 10^11.** (The column 10^9 is nzz3e8's, reproduced exactly.)

| c | C(10^9, c) | C(10^10, c) | C(10^11, c) | C(10^11, c)/10^11 |
|---|---:|---:|---:|---:|
| 1/20, 2/20, 3/20 | 0 | 0 | 0 | 0 |
| 4/20 | 152,024 | 1,536,511 | 15,371,800 | 0.0001537 |
| 5/20 | 11,232,610 | 112,161,783 | 1,120,645,854 | 0.0112065 |
| 6/20 | 59,889,002 | 599,305,482 | 5,996,068,225 | 0.0599607 |
| 7/20 | 178,118,060 | 1,781,115,450 | 17,811,194,930 | 0.1781119 |
| 8/20 | 241,211,156 | 2,412,228,896 | 24,123,354,092 | 0.2412335 |
| 9/20 | 288,275,068 | 2,883,910,067 | 28,840,222,863 | 0.2884022 |
| 10/20 | 511,224,374 | 5,112,074,079 | 51,120,764,345 | 0.5112076 |
| 11/20 | 539,677,858 | 5,396,673,573 | 53,967,037,827 | 0.5396704 |
| 12/20 | 559,901,692 | 5,599,552,279 | 55,996,532,578 | 0.5599653 |
| 13/20 | 597,838,279 | 5,978,642,836 | 59,783,870,837 | 0.5978387 |
| 14/20 | 678,113,317 | 6,781,103,654 | 67,811,177,970 | 0.6781118 |
| 15/20 | 689,086,328 | 6,890,732,086 | 68,909,411,834 | 0.6890941 |
| 16/20 | 741,059,691 | 7,410,794,123 | 74,107,980,174 | 0.7410798 |
| 17/20 | 755,642,291 | 7,556,047,788 | 75,554,473,561 | 0.7555447 |
| 18/20 | 785,958,184 | 7,859,926,891 | 78,596,841,064 | 0.7859684 |
| 19/20 | 833,603,257 | 8,335,999,546 | 83,359,892,248 | 0.8335989 |
| 1/3 | 170,385,481 | 1,703,808,053 | 17,037,794,092 | 0.1703779 |
| 2/3 | 670,388,181 | 6,703,771,957 | 67,037,916,625 | 0.6703792 |

`data/table.tsv` has the same 21 columns at N = 10^6, 10^7, 10^8, 10^9, 2·10^9, 5·10^9, 10^10, 2·10^10, 5·10^10
and 10^11.

**2. A finer grid.** `data/fine_1e11.tsv` gives C(10^11, j/1000) for every j = 1, …, 1000; the k/20 values above
are the rows j = 50k. More generally, the interval files `data/A_*.txt` and `data/B_*.txt` give the full
1000-bucket histogram of φ(n)/n, plus the 1/3 and 2/3 counts, on each of 124 intervals. These intervals end at every
10^k, 2·10^k and 5·10^k up to 5·10^8 and at every multiple of 10^9 up to 10^11. So C(N, j/1000), C(N, 1/3) and
C(N, 2/3) can be read off at each of those N.

Two sanity checks are visible in the data. First, the smallest value of φ(n)/n for n ≤ 10^11 is
∏_{p ≤ 29}(1 − 1/p) = 0.157947…, and C(10^11, 0.158) = 15: these are the 15 multiples of 29# = 6,469,693,230 below
10^11, and C(10^11, 0.157) = 0. Second, the two heaviest buckets are [0.499, 0.5), with 8.81·10^9 integers, and
[0.999, 1), with 7.95·10^9. These are the even n whose other prime factors are all large, and the n whose prime
factors are all large.

**Evidence only.** Between 10^10 and 10^11 the ratios C(N, c)/N move by at most 6.0·10^-5 at these 21 thresholds. The
largest move is at c = 17/20. So at N = 10^11 the ratios give f(c) only to about four decimal places. This is not
evidence about f′.

## Method

For n ≤ X, every prime factor of n except at most one is at most √X. That one, if present, divides n exactly once,
because q² > X ≥ n. Both programs sieve (lo, hi] in segments of 2^18 integers, using the primes up to √hi (27,293
primes for hi = 10^11). For each n they find the bucket J(n) = ⌊1000 φ(n)/n⌋ + 1 and the two flags φ(n) < n/3 and
φ(n) < 2n/3. Since φ(n) < (j/1000)·n holds exactly when J(n) ≤ j, cumulative sums of the histogram give C(N, j/1000).

* **Method A** (`src/census50a.c`) has one pass per prime p, which multiplies prod[n] by p and r[n] by (1 − 1/p) in
  double precision. It has one more pass per prime power p^k ≤ hi (k ≥ 2), which multiplies prod[n] by p. If
  prod[n] < n, the cofactor is a prime q = n/prod[n], and r is multiplied by (n − prod[n])/n = 1 − 1/q. The bucket is
  read from r. If 1000·r is within 10^-9 of an integer, or r is within 10^-12 of 1/3 or 2/3, then n is factored again
  by trial division and decided in exact integers. There were 798 such n up to 10^11. An n ≤ 10^11 has at most 10
  distinct primes below √hi, so r is a product of at most 11 rounded factors and its relative error is below 10^-14.
  So every decision taken in floating point is also exact.
* **Method B** (`src/census50b.c`) was written separately and uses integers only. rem[n] starts at n and ph[n] at 1.
  At each multiple of an odd prime p, p is divided out of rem[n] completely. The division is exact: the program
  multiplies by p^{-1} mod 2^64, and tests divisibility by x·p^{-1} ≤ ⌊(2^64 − 1)/p⌋. Then ph[n] is multiplied by
  (p − 1)p^{e−1}. The prime 2 is done with a trailing-zero count. At the end ph[n] is multiplied by rem[n] − 1 if
  rem[n] > 1. This gives φ(n) exactly, and J(n), [3φ < n] and [3φ < 2n] are computed exactly (1000·φ < 10^14
  fits in 64 bits). B also adds up Σφ(n) in 128 bits.

We ran each method on (0, 5·10^10] and (5·10^10, 10^11], four processes on an Apple M4 Mac. The run took 12 minutes
of wall time and 36 CPU-minutes in total. A used 610 s of CPU per half and B 475 s (`logs/`).

## How to check

`./check.sh` takes about a minute. It compiles both programs, checks `SHA256SUMS`, and runs
`python3 -I verify50.py --windows` and `python3 -I verify50.py --self-test`. `verify50.py` uses the standard
library only and checks:

1. the 124 intervals tile (0, 10^11], and every histogram sums to the length of its interval;
2. the A files and the B files agree on every interval, in all 1001 buckets and both flags;
3. its own exact φ sieve (integer comparisons only) gives the same histograms, flags and Σφ on all 17 intervals up
   to 2·10^6;
4. B's Σφ(n) up to 10^m equals **OEIS A064018** for m = 1, …, 11. This is an external check of the φ values
   themselves. For example, Σ_{n ≤ 10^11} φ(n) = 3,039,635,509,283,386,211,140;
5. all 21 counts of nzz3e8 at 10^9, and its checkpoints at 10^6, 10^7, 10^8, are reproduced;
6. `data/table.tsv` and `data/fine_1e11.tsv` are what the interval data give;
7. with `--windows`, it runs both C programs on three windows of 2·10^5 integers: one ending at 10^11, one around
   5·10^10, and one at a random position in [9·10^10, 10^11). It compares them with its own segmented exact sieve.

`--self-test` makes seven tampered copies of the data. Each must fail at the check it targets: a bucket off by one;
one n moved to the next bucket in A only; one n moved in both A and B below 2·10^6; a 1/3 count changed near 10^9;
Σφ changed by 1; a data file removed; and a table cell changed. It also checks that a wrong φ(997) changes the
checker's own histogram.

`./run.sh` repeats the whole computation (about 12 minutes on 4 cores).

## Scope

* Exact counts for every n ≤ 10^11, for c ∈ {j/1000 : 1 ≤ j ≤ 1000} ∪ {1/3, 2/3}, at the cut points listed above.
* Correctness rests on two separately written programs that agree everywhere. The checks against OEIS A064018 and
  against nzz3e8, the stdlib sieve to 2·10^6 and the three windows near the top back them up. No result here is
  formalized.
* Nothing is claimed about f′ or about Problem #50 itself.

## Files

* `src/census50a.c`, `src/census50b.c`: methods A and B.
* `data/A_*.txt`, `data/B_*.txt`: interval histograms (format in the C headers).
* `data/table.tsv`, `data/fine_1e11.tsv`: the tables above (`make_tables.py` builds them).
* `verify50.py`: the checker. `combine.py`: compares A with B and prints cumulative tables as JSON.
* `run.sh`, `check.sh`, `logs/`: the full run, the quick check, and the timings of our run.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. The 10^9 table we compare against is David Balsa's (nzz3e8). We did not run his code; we only
compare with the numbers in his README. Our part is the two new implementations, the extension from 10^9 to 10^11,
the 1/1000 grid and the checks. No human has refereed this work.
