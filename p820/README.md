# Erdős Problem #820: H(n) for every n ≤ 50,000, with certificates

**Label: PARTIAL, computational.** A certified table of H(n) and of the least admissible k. Nothing here
bears on the open questions (is H(n) = 3 infinitely often? the growth exponent of H(n)); a finite table
cannot settle them.

## 1. Statement worked on

For n ≥ 1, H(n) is the least integer l such that some integer k with 2 ≤ k < l has
gcd(k^n − 1, l^n − 1) = 1. This is the definition `Erdos820.H` in Formal Conjectures
(`FormalConjectures/ErdosProblems/820.lean`); the condition k ≥ 2 is the one that gives H(1) = 3.
Problem #820 asks whether H(n) = 3 infinitely often and asks to estimate H(n) (the Formal Conjectures
variant `log_log_exponent` asks for the constant c with H(n) = exp(n^((c ± ε)/log log n))). All three
statements are `research open` in Formal Conjectures (main branch, 29 December 2026); the one open pull
request on the file (#8871) concerns a different variant (`two_pow_upper`).

k(n) denotes the least k for which (k, H(n)) works.

**Result.** `data/H820_1_50000.txt` lists H(n), k(n) and a short witness list for every 1 ≤ n ≤ 50,000.
`verify.py` re-proves every line from the definition with exact integer arithmetic. The values for
10,001 ≤ n ≤ 50,000 (40,000 values of n) are new as far as we found; the part n ≤ 10,000 reproduces the
verified table of jartox11 exactly.

## 2. Prior state

- **jartox11**, submission [wbvbxg](https://erdosproblemaday.com/submission/wbvbxg) (23 Dec 2026,
  VERIFIED): H(n) and k(n) for all n ≤ 10,000, plus five isolated values at n = 10080, 15120, 20160,
  25200, 27720 (repository jartox11/erdos-mining, folder `problems/820`, commit `c6251c4`).
  The same repository contains a run of its reviewer agent over 10,001 ≤ n ≤ 15,120
  (`independent/salida/indep_10001_15120.txt`). Its README says that run is one program only, not
  double-checked and not part of their result.
- **H(n) = 3 censuses** (the set {n : gcd(2^n − 1, 3^n − 1) = 1}, OEIS A263647):
  David Balsa [e45o98](https://erdosproblemaday.com/submission/e45o98) to 10^5 (also H(n) for n ≤ 59),
  TheAlex9817 [3aebhb](https://erdosproblemaday.com/submission/3aebhb) to 2·10^5,
  N. F. Martini [7e7ntv](https://erdosproblemaday.com/submission/7e7ntv) and
  [s9382j](https://erdosproblemaday.com/submission/s9382j) to 4·10^5, backlands420
  [rwfj2f](https://erdosproblemaday.com/submission/rwfj2f) to 10^6. These concern only the value 3.
- Older: H(1..10) (Formal Conjectures test `H_one_to_ten`); H(n) for 144 values of n ≤ 160
  (przchojecki/agentic-erdos `data/ep820.json`, as quoted by jartox11); H(36) = 1406.
- H(n) itself is not in the OEIS (searches for 3,3,3,6,3,18,3,6,3,12 and for 1406,8463 return nothing,
  29 Dec 2026). A260119 (K(n), b-file to 10^4) and A263647 (b-file to 24,898) are related sequences.

## 3. Result

The table (`data/H820_1_50000.txt`, 50,000 lines `n H(n) k(n) witnesses`; SHA-256 in `data/SHA256SUMS`).
Figures printed by `src/stats820.py`:

- H takes 11,118 distinct values on n ≤ 50,000. H(n) = 3 for 19,885 values of n (8,075 up to 20,000;
  12,007 up to 30,000; 15,923 up to 40,000), the same set as the H(n) = 3 censuses above.
  Other frequent values: 5 (4,204 times), 6 (2,050), 7 (1,631), 12 (909).
- H(n) > 10^6 for 5,474 values of n, > 10^12 for 1,673, > 10^20 for 419, > 10^30 for 88, > 10^40 for 17.
- k(n) = 2 (so H(n) = K(n), OEIS A260119) for 26,314 values of n with 2 ≤ n ≤ 50,000 (n = 1 is excluded: H(1) = 3 while K(1) = 2).
- For odd n, H(n) ≤ 230, with equality only at n = 48195 (k = 75). Below 10^4 the odd maximum was 48.
- **Records** above 10^4 (n with H(n) > H(m) for all m < n), with ω = number of primes p with (p − 1) | n,
  P(n) their product, and c(n) = log log H(n) · log log n / log n:

| n | H(n) | ω | H(n)/√P(n) − 1 | c(n) |
|---|---|---|---|---|
| 10080 | 820178472870604146058137730585 | 31 | 1.12e−6 | 1.0198 |
| 12600 | 197918597035608107691333660251746 | 31 | 1.12e−5 | 1.0246 |
| 15120 | 27305029378674109409205488693964029870 | 36 | 2.15e−7 | 1.0485 |
| 25200 | 2884129310775876908635173234316672328685510 | 39 | 4.05e−9 | 1.0472 |
| 30240 | 3158793511272277752743325724740369020635172830 | 41 | 8.72e−9 | 1.0523 |
| 42840 | 5839885582068134411315489161885045949974836871394 | 41 | 9.49e−8 | 1.0478 |
| 45360 | 11756765459217680077914964105261166986554891135829 | 43 | 1.40e−8 | 1.0459 |

  The maximum on n ≤ 50,000 is H(45360) ≈ 1.18·10^49. The largest c(n) is 1.0523, at n = 30240. These
  are data at a height where log log n ≈ 2.4; they say nothing about the limit.
- The Fermat bound H(n)² > P(n) is nearly sharp when ω is large: over the 474 values of n with ω ≥ 20,
  H(n)/√P(n) ≤ 1.4682 (max 1.46814); with ω ≥ 30 (64 values) it is ≤ 1.000125; the minimum is 1.0000000023 at
  n = 40320.
- The search excluded 943,668 candidate pairs in all (863,678 for n > 10,000; at most 44,527 for one n,
  n = 24570). 111 of them (88 for n > 10,000) needed an exact gcd, which was > 1, because no listed small
  prime killed them. For n ≤ 10,000 these totals (79,990 and 23) are the ones jartox11 reports.

## 4. Method

Write 𝒫(n) for the set of primes p with (p − 1) | n and P = P(n) for their product (squarefree, even).

1. *Fermat (known).* If gcd(k^n − 1, l^n − 1) = 1, every p ∈ 𝒫(n) divides k or l (otherwise
   k^n ≡ l^n ≡ 1 mod p). So P | kl, and in particular l² > kl ≥ P. Pairs with P | kl and 2 ≤ k < l are
   called candidate pairs; every other pair has a common divisor p ∈ 𝒫(n).
2. *Witness.* If q > 1 and k^n ≡ l^n ≡ 1 (mod q), then q divides both numbers.
3. *Enumeration.* A candidate pair can be written l = u·B, k = t·P/B with B = gcd(l, P), gcd(u, P/B) = 1,
   u·B² > P. The search (`src/search820.py`) lists candidate pairs in increasing (l, k): for P < 10^9 by
   a plain loop over l > √P, and otherwise in consecutive windows of l, finding the divisors B of P in a
   window by a meet-in-the-middle over the primes of 𝒫(n) (float logarithms only pre-select; every
   divisor is rebuilt from its bitmasks and re-checked with exact integers).
4. Each candidate pair is first tested against primes q = i·d + 1 (d | n, i ≤ 300, q ∉ 𝒫(n)), in order of
   index (q − 1)/gcd(n, q − 1), using k^n ≡ 1 (mod q) ⇔ k^gcd(n, q−1) ≡ 1 (mod q). If none works, the
   exact gcd of k^n − 1 and l^n − 1 is computed with GMP (numbers up to 7.4 million bits, at n = 45360).
   The first pair with gcd 1 is (k(n), H(n)). The few gcds > 1 add a prime factor (or the gcd) to the
   witness list.

The witnesses kept for n are those that killed some pair. The search code was written for this package;
it uses the lemmas of jartox11's write-up (which are elementary) but none of their code.

## 5. How to check

```
python3 verify.py --self-test                      # about 5 s
python3 verify.py data/H820_1_50000.txt            # one process, about 10-20 min with GMP
sh reproduce.sh                                    # self-test + two processes + checksums
sh reproduce.sh search                             # also re-runs the search on 40001..40400 (needs numpy)
```

Here, on a loaded machine (about 60% of a core per process), `--range 1 32000` passed in 321 s and
`--range 32001 50000` in 631 s (`logs/`). With `VERIFY_PURE_PYTHON=1` (no GMP), a random sample of 300
values of n in 10,001..50,000 passed in 144 s, and the records 12600, 30240, 42840, 45360 passed
one by one (the last one, with two integers of about 7.4 million bits, in 78 s). Re-running the search on
25001..25300 and 40001..40400 gave byte-identical lines.

`verify.py` uses only the Python standard library (GMP through `ctypes` if `libgmp` is found; otherwise
Python integers, slower; `VERIFY_PURE_PYTHON=1` forces that). It shares no code with the search. For each
line it checks, exactly:

1. 2 ≤ k < H and gcd(k^n − 1, H^n − 1) = 1, so H(n) ≤ H;
2. every pair (k′, l′) before (k, H) in the order (l′ < H, or l′ = H and k′ < k) has a common divisor:
   pairs with P ∤ k′l′ by Fermat; all candidate pairs are listed again by a different route (by their
   product k′l′ = m·P, m < H²/P, divisors of m·P found with exact integers only), and each must be killed
   by a listed witness, tested by modular exponentiation (nothing about q, not even primality, is trusted);
3. the table covers each n of the range once;
4. for the 33,351 values of n with H ≤ 64, a lemma-free pass over all pairs 2 ≤ k′ < l′ ≤ H, each killed
   directly by a prime of 𝒫(n) or a listed witness.

The primes of 𝒫(n) are found by a deterministic Miller–Rabin test (the search uses a sieve).

The self-test builds a table for n ≤ 40 by brute force from the definition (no lemma), checks it against
H(1..10) of Formal Conjectures and accepts it; then it checks that seven faults are rejected or caught:
H lowered, a larger coprime pair (2, 2^n − 1) claimed as minimal, a wrong larger k, a removed witness, a
missing line, fake witnesses (1 and a large integer), and it compares the product enumeration with a direct
listing of candidate pairs.

**Cross-checks done here** (with data files of others, read but not redistributed;
`src/compare_prior.py`, output in `logs/compare_prior.log`):

- n ≤ 10,000: H(n) and k(n) identical to jartox11's `results/H820.txt` (commit `c6251c4`) for all
  10,000 values; the five isolated values 10080, …, 27720 identical to their `H820_extra.txt`.
- 10,001 ≤ n ≤ 15,120: identical to the reviewer run `indep_10001_15120.txt` in the same repository for
  all 5,120 values.
- {n ≤ 50,000 : H(n) = 3} equals the n ≤ 50,000 part of backlands420's list (commit `b4379a2`) and the
  OEIS A263647 b-file (to 24,898).

## 6. Scope

- Exact finite data for 1 ≤ n ≤ 50,000. No statement about larger n, about H(n) = 3 infinitely often, or
  about the constant in the growth of H(n).
- Correctness rests on exact integer arithmetic in two programs (search: Python + GMP; verifier: Python
  standard library + GMP gcd, or pure Python). There is no formal (Lean) proof.
- Novelty search (29 Dec 2026): all six reviewed submissions on #820 at erdosproblemaday.com; GitHub
  repositories for "erdos 820" (jartox11, davidbp87-droid, TheAlex9817, rolottr, backlands420, Svyable,
  staccDOTsol, vibemathing); OEIS; DataCite titles for Erdős 820 (Zenodo notes on bounds, no table).
  We found no table of H(n) beyond n = 10,000 other than the reviewer run mentioned above.

## Files

- `data/H820_1_50000.txt`: the table; `data/search_log_1_50000.txt`: per n, the number of excluded
  candidate pairs, of exact gcds > 1, ω, and the search time; `data/SHA256SUMS`.
- `verify.py`: independent verifier (with `--self-test`); `reproduce.sh`.
- `src/search820.py` (search), `src/gmpgcd.py` (GMP gcd through ctypes), `src/stats820.py` (figures above),
  `src/compare_prior.py` (comparison with the earlier public files, which must be fetched first).
- `logs/`: verifier runs, the pure-Python sample, the comparison and the statistics.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran
it and wrote the text. No mathematician has reviewed it.

## License

MIT, see `LICENSE`.
