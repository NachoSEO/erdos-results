# Erdős Problem #386 for 19 ≤ k ≤ 22: no solutions up to n = 10^200 (follow-up)

**This follow-up.** Our earlier submission **ackvqu** (30 Dec 2026; repository
[NachoSEO/erdos-results](https://github.com/NachoSEO/erdos-results), folder `p386`, commit `87107ef`)
settled 3 ≤ k ≤ 18 for 2k ≤ n ≤ 10^200 and stopped at k = 18. This package runs the same method,
unchanged, for **k = 19, 20, 21, 22**, and claims only those four values of k. The earlier range is
kept in the repository (code, data and checks) so that everything can be rerun from one place.
What changed: `checks/verify.py` was made windowed and fixed-point so that it fits in memory at
A(k) ≈ 6·10^8 (see Method); `src/` is byte-for-byte the code of ackvqu.

## Statement

Erdős Problem #386 (Erdős–Graham 1980, p. 74; formal statement `Erdos386.erdos_386` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures),
status `research open`): let 2 ≤ k ≤ n − 2. Can the binomial coefficient C(n,k) be a product of
consecutive primes infinitely often? Example: C(21,2) = 210 = 2·3·5·7.

Known solutions with k ≤ n/2 (C(n,k) = C(n,n−k), so k ≤ n/2 loses nothing):

| (n,k) | C(n,k) |
|---|---|
| (4,2), (6,2), (15,2), (21,2), (715,2) | 6, 15, 105, 210, 255255 = 3·5·7·11·13·17 |
| (7,3) | 35 = 5·7 |
| (10,4), (14,4) | 210 = 2·3·5·7, 1001 = 7·11·13 |
| (15,6) | 5005 = 5·7·11·13 |

## Result

**Theorem (new in this follow-up).** For every k with 19 ≤ k ≤ 22 and every n with
2k ≤ n ≤ 10^200, C(n,k) is never a product of consecutive primes.

**Together with ackvqu.** For every k with 3 ≤ k ≤ 22 and every n with 2k ≤ n ≤ 10^200, C(n,k) is
a product of consecutive primes only for (n,k) = (7,3), (10,4), (14,4), (15,6). Because
C(n,k) = C(n,n−k), this says: for n ≤ 10^200, every solution has min(k, n−k) = 2 or
min(k, n−k) ≥ 23, apart from the four listed pairs and their mirror images.

Why it stops at 22: lcm(1..k) is 232,792,560 for every 19 ≤ k ≤ 22 and jumps to 5,354,228,880 at
k = 23. So P_thr(23) ≈ 1.37·10^10, and k = 23 would need about 2.7·10^11 blocks (about 20 times the
work of one of the k here) and a sieve to 1.4·10^10.

The same pipeline run for k = 2 (as a control) returns exactly n = 4, 6, 15, 21, 715 up to
10^200. That case is not claimed: it is already known far beyond this (see Prior state).

"Product of consecutive primes" means p_a·p_(a+1)·…·p_b for some a ≤ b, with no restriction on
where the run starts. A run of one prime (a = b) is included in the search.

The proof is a short lemma (below), one published theorem on primes in short intervals
(Schoenfeld 1976), and a computation: under 2 minutes of single-core time for k ≤ 18, and
about 12–17 minutes per k for 19 ≤ k ≤ 22 (5.77·10^10 blocks in all). The computation was done
twice, by two separate programs.

## Prior state

On [erdosproblemaday.com/problem/386](https://erdosproblemaday.com/problem/386) (read 30 Dec
2026), status OPEN, four submissions besides ours (ackvqu, in review, not yet listed):

- **qvasut** (Juan Beltran, 25 Dec 2026, PARTIAL): for 3 ≤ k ≤ 32, no new solutions with
  n ≤ 10^10 (claimed to 10^10; the site's referee reran it only to 10^9). Block enumeration of 13,362,973,733 blocks. Code and data in
  [Mandrilsquad1441/erdos-resultados](https://github.com/Mandrilsquad1441/erdos-resultados),
  folder `erdos386`, commit `4d5a07f` (latest commit on that folder). Its README says it found no
  k ≥ 3 search beyond 10^10.
- **gofzp7** (David Balsa, 25 Dec 2026, VERIFIED): k = 3, 4 up to 10^10 and k = 5 up to 10^9.
  [davidbp87-droid/erdos-386-consecutive-prime-binomials-k345](https://github.com/davidbp87-droid/erdos-386-consecutive-prime-binomials-k345),
  commit `1826e00`.
- **uqursq** (backlands420, 24 Dec 2026, PARTIAL): all k, n ≤ 2^25.
  [backlands420/erdos-386-all-k-2p25](https://github.com/backlands420/erdos-386-all-k-2p25),
  commit `e28257f`.
- **xjcnd8** (Nicolas Fernando Martini, 20 Dec 2026, PARTIAL): k = 2, conditional Lean work.

Also:

- The site's own working report for #386 (28 Jul 2026) gives an elementary prime-gap reduction
  and certified searches for all k with n ≤ 5000, for k ≤ 32 with n ≤ 5·10^5, and for k = 2 with
  n ≤ 5·10^7.
- Srihari Mysore, [sriharimysore/erdos-386-k2](https://github.com/sriharimysore/erdos-386-k2),
  commit `3330a2b`: k = 2 only. Computation to 10^12, and to 10^9614 through a "balance lemma"
  (n and n − 1 differ by 1, so the two halves of the block have products in ratio about 2) plus
  Dusart (2018). His README also reports an erdosproblems.com forum note (StijnC, D. Weisenberg)
  that a new k = 2 solution needs n > 10^500.
- StijnC, erdosproblems.com forum #386, 24 Aug 2025 (read via a mirror, not the site): states the
  general-k balance idea qualitatively (k! is not a perfect power, so the smooth parts differ and
  the block primes must spread out).
- P. Martins, *Consecutive-prime products among binomial coefficients*, Zenodo
  [10.5281/zenodo.23037725](https://doi.org/10.5281/zenodo.23037725) (29 Sep 2026). Prop. 4.7 is our
  Lemma 1; Thms. 4.11/4.23 compare smooth parts in ineffective form to get
  p_b ≪ (log n)^(25/12+ε). No computation for k ≥ 3.
- Yi Yu, Zenodo records 24721156, 24721162, 24765788, 24765794, 24765798, 24765801 (Dec 2026):
  asymptotic bounds on the largest prime, constants not explicit.
- OEIS [A280992](https://oeis.org/A280992) (k = 2).
- [rolottr/erdos-386-consecutive-primes](https://github.com/rolottr/erdos-386-consecutive-primes)
  (k = 2).

Before ackvqu, the best range we found for k ≥ 3 was n ≤ 10^10 (Beltran for k ≤ 32, claimed to
10^10 and site-checked to 10^9; Balsa for k = 3, 4). ackvqu raised it to 10^200 for 3 ≤ k ≤ 18; for
19 ≤ k ≤ 22 the best range is still Beltran's (claimed to 10^10, site-checked to 10^9), and this
package raises it to 10^200. Checked again on 30 Dec 2026 for this
follow-up: the live page, GitHub repository search ("erdos 386", "erdos-386"), code search
("Erdos386", "erdos_386"; only Lean reduction files in lefttosolve2/open-math-agents), the latest
repositories of davidbp87-droid, backlands420 and Mandrilsquad1441 (folder `erdos386` unchanged
since `4d5a07f`), and a web search. None has a k ≥ 19 search beyond 10^10. We did not run or copy anyone else's code, and we
redistribute none of their files.

**What is new here:** Lemma 2 is an explicit, effective form of an argument given qualitatively by StijnC (erdosproblems.com forum, 24 Aug 2025) and asymptotically by P. Martins (Zenodo 10.5281/zenodo.23037725, 29 Sep 2026, Prop. 4.7 = Lemma 1, Thms. 4.11/4.23). The explicit k = 2 version is S. Mysore's (balance lemma via n − (n−1) = 1, with Dusart 2018). New here: the explicit inequality for general k, the explicit bound A(k) via Schoenfeld, and the search. Lemma 2 is built on the Kummer structure
of C(n,k) when no prime ≤ k divides it (Lemma 1). Mysore's k = 2 lemma uses the fact that n and
n − 1 differ by 1. The general version replaces this with a comparison of the k-smooth parts of
n, n−1, …, n−k+1, whose product is exactly k!. With this lemma, a search of all blocks whose
least prime is at most A(k) settles every n ≤ 10^200, and A(k) is small: ≤ 3·10^7 for k ≤ 18 and
≤ 6.4·10^8 for k ≤ 22.

## The lemmas

Notation: L_k = lcm(1,…,k). Λ_k = the largest prime power ≤ k. g_k = ⌊(k!)^(1/k)⌋.
R_k = max(Λ_k, g_k + 1)/g_k. n1(k) = max(L_k + k, 100k). For i = 0,…,k−1 write n − i = s_i·r_i,
where s_i is the largest divisor of n − i built from primes ≤ k.

**Lemma 1 (Kummer).** Suppose no prime p ≤ k divides C(n,k). Then:

- (a) each s_i divides L_k;
- (b) s_0·s_1·…·s_(k−1) = k!;
- (c) every prime factor of r_i divides C(n,k), and r_0·…·r_(k−1) = C(n,k).

*Proof.* For a prime p and j ≥ 1, let d_j = ⌊n/p^j⌋ − ⌊(n−k)/p^j⌋ − ⌊k/p^j⌋. Each d_j is 0 or 1,
and v_p(C(n,k)) = Σ_j d_j. If p ≤ k and p ∤ C(n,k), every d_j = 0. So the window (n−k, n]
contains exactly ⌊k/p^j⌋ multiples of p^j. In particular it contains none when p^j > k, which
gives (a). It also gives v_p(n(n−1)…(n−k+1)) = Σ_j ⌊k/p^j⌋ = v_p(k!), which gives (b). A prime
p > k divides at most one of the k numbers n − i, and p ∤ k!. So v_p(C(n,k)) = v_p(n − i) for
that i. Together with (b) this gives (c). ∎

**Lemma 2 (balance).** Let k ≥ 2 and n ≥ n1(k). Suppose no prime ≤ k divides C(n,k), and every
prime factor of C(n,k) lies in [P, Y]. Let M = max_i Ω(r_i), the number of prime factors counted
with multiplicity. Then M ≤ ln n / ln P and

        (Y/P)^M  >  min(R_k, P/L_k) · (1 − k/n).

*Proof.* Since n − i ≥ n − k + 1 > L_k ≥ s_i, every r_i > 1. Every prime factor of r_i lies in
[P, Y], so P^Ω(r_i) ≤ r_i ≤ min(n, Y^Ω(r_i)). This gives M ≤ ln n/ln P.

Next, bound the spread of the s_i. Some s_i ≥ Λ_k, because the window contains a multiple of the
prime power Λ_k ≤ k and, by Lemma 1, that power divides the corresponding s_i. The product of the
k values s_i is k!, which is never a perfect k-th power for k ≥ 2 (Bertrand gives a prime in
(k/2, k] that divides k! exactly once). So min s_i ≤ g_k and max s_i ≥ g_k + 1. Let s_(i0) be
the largest and s_(i1) the smallest, and put ρ = s_(i0)/s_(i1). Then ρ ≥ R_k, and also ρ ≤ L_k.
Write m0 = Ω(r_(i0)) and m1 = Ω(r_(i1)). From n − i = s_i·r_i we get

        r_(i1)/r_(i0) = ρ · (n − i1)/(n − i0),

and (n − i1)/(n − i0) lies strictly between (n−k)/n and n/(n−k).

- Case m0 ≥ m1: r_(i1)/r_(i0) ≤ Y^m1 / P^m0 ≤ (Y/P)^m1 ≤ (Y/P)^M. So (Y/P)^M > R_k(1 − k/n).
- Case m0 < m1: r_(i1)/r_(i0) ≥ P^(m0+1) / Y^m0 ≥ P·(P/Y)^M. Also r_(i1)/r_(i0) < L_k·n/(n−k).
  So (Y/P)^M > (P/L_k)(1 − k/n). ∎

**Corollary 3 (thin blocks).** Let P_thr(k) = max(k + 1, L_k·R_k) and R̃_k = R_k(1 − k/n1) > 1.
Suppose C(n,k) is the product of all primes in [P, Y], with n1 ≤ n ≤ N and P ≥ P_thr. Then every
prime in [P, Z(P)] divides C(n,k), where Z(P) = P·R̃_k^(ln P / ln N). Since C(n,k) < n^k, this
forces

        θ(P, Z(P))  :=  Σ_{P ≤ p ≤ Z(P)} ln p  <  k ln N.

*Proof.* P > k, so Lemma 2 applies. Because P ≥ L_k·R_k, the minimum in Lemma 2 is R_k. Then
Y/P > (R_k(1 − k/n))^(1/M) ≥ R̃_k^(ln P/ln N), using M ≤ ln N/ln P and R̃_k > 1. ∎

So a least block prime P ≥ P_thr is impossible whenever θ(P, Z(P)) ≥ k ln N. For large P this
follows from:

**Schoenfeld (1976).** For x ≥ 2,010,760 there is a prime in (x, x(1 + 1/16597)).
L. Schoenfeld, *Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II*, Math. Comp. 30
(1976), 337–360, doi:10.2307/2005976. This is the classical form quoted, for example, in the
Wikipedia article on Bertrand's postulate. If the theorem is read for integers only, apply it
at ⌊x⌋: the real form follows.

Chaining the theorem c times from P shows that [P, P(1 + 1/16597)^c] holds at least c + 1 primes,
all ≥ P. So θ(P, Z(P)) ≥ c(P)·ln P with c(P) = ⌊ln(Z(P)/P)/ln(1 + 1/16597)⌋. The bound
c(P)·ln P is nondecreasing in P. Hence one check at T0 ≥ max(2,010,760, P_thr) with
c(T0)·ln T0 ≥ k ln N excludes every P ≥ T0. The primes P in [P_thr, T0) are tested one at a time
with a sieve.

**Consequence.** Every solution with 2k ≤ n ≤ N has least block prime at most

        A(k) = max(n1, P_thr − 1, largest prime in [P_thr, T0) not excluded by the thin test).

(A solution with n < n1 has every block prime ≤ n < n1.) Its block also satisfies
θ(block) = ln C(n,k) < k ln N.

## Method

1. `src/params.py` computes L_k, g_k, Λ_k, R_k, n1, R̃_k and P_thr exactly (Python `Fraction`).
2. `src/thin.py` finds T0 for Schoenfeld's theorem, runs the thin test on every prime in
   [P_thr, T0) with a numpy sieve and float64 prefix sums of ln p, and outputs A(k). The test
   only counts a prime as excluded when θ ≥ k ln N + 0.01. That margin is more than ten times the
   worst-case rounding error of the prefix sums. Z(P) and c(P) are rounded down.
3. `src/blocks.c` enumerates every block [p_a, p_b] of consecutive primes with p_a ≤ A(k) and
   θ ≤ k ln N + 10^−6. For each block it tests the necessary condition

        k!·T mod q  ∈  { x(x−1)…(x−k+1) mod q : x ∈ Z/qZ },        T = p_a ⋯ p_b,

   first for 20 primes q above 2^20, then for 24 more above 2^21 with residues recomputed from
   scratch. A block containing q passes that test automatically, since 0 is in the image. So
   the filter never rejects a real solution.
4. `src/exact.py` checks every surviving block exactly with big integers. If C(n,k) = T, then
   (n−k+1)^k ≤ k!T ≤ n^k, so n lies in [r, r+k−1] with r = ⌊(k!T)^(1/k)⌋. Each such n is tested
   exactly with `math.comb`.

The independent check `checks/verify.py` shares no code with `src/`. It recomputes the constants
with different formulas, the thin test with a pure-Python sieve and a different search for T0,
and the block search vectorised in numpy. Its block residues come from prefix products times
Fermat inverses instead of running products, and it uses 40 different filter primes from 50021
upward. For this follow-up it was changed in two ways, both needed once A(k) ≈ 6·10^8:

- the prefix products mod q and their inverses are built per window of 2^20 block starts (plus the
  primes those blocks reach), not for the whole prime list (40 full tables would need about 20 GB;
  the windowed run peaks at about 3 GB);
- the log-sums are exact integer prefix sums of round(2^32·ln p), so the block bound
  θ ≤ k ln N + 10^−6 is decided by an integer comparison. Each term is off by less than
  1.165·10^−10 (half a unit of 2^−32, plus the float error of ln p). The longest blocks enumerated
  have 1,103 / 1,154 / 1,204 / 1,254 terms for k = 19 / 20 / 21 / 22 (1,001 already at k = 17; the
  longest are the ones that start at p = 2). So a block has at most 1,254 terms and the error is
  below 1.5·10^−7, under the 10^−6 margin.
- the verifier also asserts that the blocks it actually tests, summed over all windows and chunks,
  are exactly the nblocks it counts from the bounds, and that no block runs past its window.

A new self-test control (f) checks that windows of 777 starts give exactly the same blocks and
survivors as a single window. The changed verifier was rerun on k = 2..18: it reproduces the
block count of every k and the known solutions (`data/verify_k2_18_D200.log`). It asserts that its A(k) equals `data/thin_D200.json` and that its block count equals the
count `src/blocks.c` printed. Then it checks its own survivors exactly and asserts that the
solution set is exactly the known list.

`checks/lemma_test.py` tests Lemma 2 empirically on every C(n,k) with 2 ≤ k ≤ 10 and
n1 ≤ n ≤ 2·10^5 that has no prime factor ≤ k. No consecutive-prime assumption is made. There are
211,563 such pairs and 0 violations. The smallest slack, 1.000005, occurs at n = 199922, k = 2,
which shows the inequality is close to sharp. As a negative control, replacing R_k by (3/2)·R_k
gives 884 violations on the 52,527 pairs with n ≤ 5·10^4 (2,664 on the full range).

## Numbers (N = 10^200)

| k | L_k | R_k | n1 | P_thr | T0 | thin surv. | A(k) | blocks | stage 1 | final | exact hits (n ≥ 2k) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 2 | 200 | 4 | 2010760 | 5661 | 63929 | 594,843 | 7 | 6 | (4,2) (6,2) (15,2) (21,2) (715,2) |
| 3 | 6 | 3 | 300 | 18 | 2010760 | 5405 | 54193 | 779,309 | 241 | 1 | (7,3) |
| 4 | 12 | 2 | 400 | 24 | 2010760 | 10175 | 113233 | 1,883,346 | 5 | 5 | (10,4) (14,4) |
| 5 | 60 | 5/2 | 500 | 150 | 2010760 | 9653 | 103123 | 2,180,012 | 216 | 1 | none |
| 6 | 60 | 5/2 | 600 | 150 | 2010760 | 11115 | 118493 | 2,923,455 | 3 | 3 | (15,6) |
| 7 | 420 | 7/3 | 700 | 980 | 2010760 | 13355 | 155921 | 4,272,519 | 481 | 0 | none |
| 8 | 840 | 8/3 | 848 | 2240 | 2010760 | 13095 | 145219 | 4,596,495 | 0 | 0 | none |
| 9 | 2520 | 9/4 | 2529 | 5670 | 2010760 | 16674 | 198997 | 6,699,430 | 715 | 1 | none |
| 10 | 2520 | 9/4 | 2530 | 5670 | 2010760 | 18206 | 214993 | 7,929,557 | 2 | 2 | none |
| 11 | 27720 | 11/4 | 27731 | 76230 | 2010760 | 9309 | 189901 | 7,868,298 | 803 | 0 | none |
| 12 | 27720 | 11/5 | 27732 | 60984 | 2010760 | 16647 | 260213 | 11,127,701 | 1 | 1 | none |
| 13 | 360360 | 13/5 | 360373 | 936936 | 2010760 | 0 | 936935 | 35,155,534 | 3,556 | 1 | none |
| 14 | 360360 | 13/6 | 360374 | 780780 | 4057757 | 0 | 780779 | 32,456,827 | 1 | 1 | none |
| 15 | 360360 | 13/6 | 360375 | 780780 | 6951753 | 0 | 780779 | 34,769,568 | 3,543 | 0 | none |
| 16 | 720720 | 8/3 | 720736 | 1921920 | 2010760 | 0 | 1921919 | 79,451,651 | 2 | 1 | none |
| 17 | 12252240 | 17/7 | 12252257 | 29755440 | 29755440 | 0 | 29755439 | 898,055,352 | 93,213 | 1 | none |
| 18 | 12252240 | 17/7 | 12252258 | 29755440 | 29755440 | 0 | 29755439 | 950,920,466 | 7 | 1 | none |
| **19** | 232792560 | 19/7 | 232792579 | 631865520 | 631865520 | 0 | 631865519 | 15,024,873,483 | 1,554,882 | 15 | none |
| **20** | 232792560 | 19/8 | 232792580 | 552882330 | 552882330 | 0 | 552882329 | 14,035,281,266 | 119 | 0 | none |
| **21** | 232792560 | 19/8 | 232792581 | 552882330 | 552882330 | 0 | 552882329 | 14,737,767,196 | 1,529,823 | 21 | none |
| **22** | 232792560 | 19/9 | 232792582 | 491450960 | 491450960 | 0 | 491450959 | 13,897,362,400 | 121 | 1 | none |

T0 is the start of the Schoenfeld tail. "thin surv." is the number of primes in [P_thr, T0) that
the thin test does not exclude. "stage 1" and "final" count blocks passing the first 20 and all
44 congruence tests. Every final survivor was checked exactly. The only exact hits are the known
solutions and, for n < 2k, mirror images such as C(6,4) = C(6,2) and the trivial C(k+1,k) = k+1
when k+1 is a product of consecutive primes (e.g. C(6,5) = 6, C(15,14) = 15). Total time for `run_search.sh` over k = 2..18: 1.7 minutes on one core
(Apple silicon).

Rows 19–22 (bold) are the new ones. For all four, Schoenfeld's check already passes at T0 = P_thr,
so the thin interval is empty and A(k) = P_thr − 1. Their 5.77·10^10 blocks took
`src/blocks.c` 993, 749, 998 and 719 s (k = 19, 20, 21, 22; one core each, on a machine shared
with other jobs). The 37 final survivors were all decided by `src/exact.py` in 38 s: none is a
solution with n ≥ 2k; two are mirrors with n < 2k, C(21,19) = C(21,2) = 2·3·5·7 and
C(23,22) = 23. Logs: `data/run_search_k19_22_D200.log`, `data/exact_k19_22_D200.log`,
`data/verify_k<k>_<k>_D200.log`.

## How to check

Requirements: Python 3 with numpy, and a C compiler (clang or gcc).

```sh
python3 checks/verify.py --self-test            # negative + positive controls, ~1 s
python3 checks/verify.py --kmin 2 --kmax 18     # independent re-run of ackvqu's range, ~1.5 min
sh run_search.sh 18 200                         # main pipeline for k <= 18, ~2 min
sh run_search.sh 22 200 19                      # main pipeline for k = 19..22, about 1 hour
sh run_search.sh 19 200 19                      # ... or one new k at a time (k = 19 here), 12-17 min
python3 checks/verify.py --kmin 19 --kmax 19    # independent re-run of one new k, 9-14 min
python3 checks/lemma_test.py 10 200000          # empirical lemma test, ~10 s
```

`verify.py --self-test` must print `SELF-TEST PASS`. Its negative controls:

- (a) a corrupted k! residue loses the known k = 4 solutions;
- (b) truncating A(4) to 6 loses C(14,4) = 7·11·13;
- (c) the exact check rejects a fake block;
- (d) inflating R_3 by 3/2 changes A(3), which would fail the comparison with the data;
- (e) planting a fake expected solution makes the driver fail;
- (f) (new) windows of 777 starts must give exactly the blocks and survivors of a single window.

Its positive control re-derives the known list for k ≤ 6 and N = 10^20. The full run must end with
`VERIFIED: ...` and the list of the nine known pairs.

Files in `data/`:

- `params.json`: constants.
- `thin_D200.json`: T0, thin-test survivors and A(k) per k.
- `surv_k<k>_D200.txt`: surviving blocks; header with the filter primes, footer with the block
  counts.
- `run_*.log`, `exact_*.log`, `verify_*.log`, `selftest.log`: logs; `verify_times.log` and
  `verify_*.time`: CPU times of the verifier runs.

`SHA256SUMS` (top level) lists every file; check with `shasum -a 256 -c SHA256SUMS`.

## Independent review (follow-up)

Before submission a blind referee (a separate Claude session that saw only this package) checked
the k = 19..22 rows and returned "holds with fixes"; the fixes are applied here. It wrote its own C
block search with filter primes disjoint from ours (64 primes from 250,007 to 950,149). Its block
counts equal ours exactly for k = 19..22 and reproduce ackvqu's counts for k = 2..17. The counts do
not depend on rounding: no block's log-sum lies within about 3.5·10^−9 of the cutoff. It checked
all 37 survivors exactly and found the same two mirrors. It recomputed the constants and A(k)
rigorously, including the fact that the thin interval [P_thr, T0) is empty, found no gap in the
lemmas, and read the windowed verifier and found no way for it to drop blocks.

## Scope and limits

- Covers 3 ≤ k ≤ 22 and 2k ≤ n ≤ 10^200, every starting prime included (k ≤ 18 from ackvqu,
  19 ≤ k ≤ 22 new here). k ≥ 23 is not covered: P_thr(23) ≈ 1.37·10^10 means about 2.7·10^11
  blocks per k.
- The only external theorem is Schoenfeld (1976, Thm. 12), quoted above. Its threshold/endpoint form
  does not matter, since the chain is only applied at primes above 2,010,760. For k ≤ 18 the
  blind referee of ackvqu recomputed A(k) with Trudgian (2016) or Dusart (2010) instead and got the
  same A(k). For 19 ≤ k ≤ 22 the check already passes at T0 = P_thr, so A(k) = P_thr − 1 is fixed
  by the lemma plus Schoenfeld at T0 = P_thr. Trudgian (2016; x ≥ 2,898,242, ratio 1 + 1/(111 ln² x))
  and Dusart (2018; x ≥ 468,991,632, ratio 1 + 1/(5000 ln² x)) also pass there; Dusart (2010,
  Prop. 6.8) passes for k = 19 but not for k = 20–22.
  `thin.py` also prints the threshold Dusart (2010, Prop. 6.8) would give, for information only.
- Floating point appears in two places. One is θ in the block enumeration of `src/blocks.c`; its
  error is below 10^−9 against a 10^−6 margin (the verifier decides the same bound in exact fixed
  point, and the two block counts agree). The other is the thin test's prefix sums; there the error is
  below 10^−3 against a 0.01 margin, and Z(P) and c(P) are rounded down. Every survivor is
  decided exactly with integers.
- This is a finite-range result. It does not settle Problem #386.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) derived the
lemma, wrote the code, ran it and wrote this text. Prior results are credited above. No code
from other repositories was run or copied.

License: MIT (see LICENSE).
