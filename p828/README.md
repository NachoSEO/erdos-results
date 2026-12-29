# Erdős Problem #828: every n ≤ 10^18 with φ(n) | n + a, for 1 ≤ a ≤ 1000

## Statement

Erdős Problem #828 asks whether, for every integer a, there are infinitely many
n with φ(n) | n + a. In Formal Conjectures
(`FormalConjectures/ErdosProblems/828.lean`, google-deepmind/formal-conjectures,
main, checked 29 December 2026) it is

    theorem erdos_828 : ∀ a : ℤ, Set.Infinite {n : ℕ | ↑(φ n) ∣ n + a}

tagged `@[category research open, question]`. No open pull request proves it.

For a > 0 the question is open for every single a. This repository is a finite
result: for each shift 1 ≤ a ≤ 1000, the complete list of 1 ≤ n ≤ 10^18 with
φ(n) | n + a. (n = 0 is never a solution for a ≥ 1, since φ(0) = 0.)

## Prior state

- [c0h32c](https://erdosproblemaday.com/submission/c0h32c) (David Balsa,
  VERIFIED 24 Dec 2026): all pairs with 1 ≤ a ≤ 100 and n ≤ 10^9, 1,591 pairs.
- [23sbm9](https://erdosproblemaday.com/submission/23sbm9) (Nicolas Fernando
  Martini, PARTIAL 25 Dec 2026): 1 ≤ a ≤ 100 and n ≤ 10^11, 1,743 pairs
  (rolottr/erdos-828-totient-shift-census-1e11 @ 3ad1538). The review
  reproduced it to 10^10; completeness on (10^10, 10^11] was not rerun.
- [337fn5](https://erdosproblemaday.com/submission/337fn5) (Juan Beltran,
  PARTIAL 25 Dec 2026): for 1 ≤ a ≤ 100, all solutions with ω(n) ≤ 7, of any
  size, 2,084 pairs (Mandrilsquad1441/erdos-resultados @ 0b4a07e). The review
  checked every pair but did not rerun completeness for a ≥ 6.
- [fx7v7u](https://erdosproblemaday.com/submission/fx7v7u) (Aleznox, VERIFIED
  28 Dec 2026): all pairs with 101 ≤ a ≤ 1000 and 2 ≤ n ≤ 10^10, 17,213 pairs
  (Aleznox/erdos-828 @ 1479be3, data file unchanged at 63ba0a3; SHA-256 02fbc3d0…65b0).
- [gf8oe5](https://erdosproblemaday.com/submission/gf8oe5) (Iban Ameztoy,
  VERIFIED): four eight-prime solutions, all above 10^22.
- OEIS has the rows a = 1, 2, 3: A203966, A207667, A392283 (for a = 3, Max
  Alekseyev notes no further terms below 10^26). These three rows are not new
  here. Beltran searched OEIS for the rows a = 4..16 and did not find them.
- The site's July 2026 working report: counts for |a| ≤ 20 to 10^7.

So complete tables stopped at 10^11 (10^10 as far as the referee re-checked)
for a ≤ 100, and at 10^10 for 101 ≤ a ≤ 1000.

## Result

**The list `data/hits_a1-1000_n1e18.txt` holds every pair (a, n) with
1 ≤ a ≤ 1000, 1 ≤ n ≤ 10^18 and φ(n) | n + a: 22,646 pairs (10,119 distinct n).**
Each line is `a n φ(n) k` with k = (n + a)/φ(n), sorted by (a, n).
SHA-256 in `data/SHA256SUMS`.

Cumulative counts (n = 1 included, as in c0h32c and 23sbm9):

| X     | 1 ≤ a ≤ 100 | 101 ≤ a ≤ 1000 | all    |
|-------|-------------|----------------|--------|
| 10^9  | 1,591       | 17,642         | 19,233 |
| 10^10 | 1,679       | 18,113         | 19,792 |
| 10^11 | 1,743       | 18,576         | 20,319 |
| 10^12 | 1,805       | 18,882         | 20,687 |
| 10^13 | 1,841       | 19,219         | 21,060 |
| 10^14 | 1,849       | 19,493         | 21,342 |
| 10^15 | 1,868       | 19,647         | 21,515 |
| 10^16 | 1,905       | 20,009         | 21,914 |
| 10^17 | 1,957       | 20,370         | 22,327 |
| 10^18 | 1,993       | 20,653         | 22,646 |

(For 101 ≤ a ≤ 1000 the 10^10 entry counts n = 1 as well; without it the
count is 18,113 − 900 = 17,213, Aleznox's number.)

Beyond the previous frontiers there are 250 pairs with a ≤ 100 and n > 10^11, and
2,540 pairs with 101 ≤ a ≤ 1000 and n > 10^10. For a ≤ 100, 239 of the 250 were already listed by Beltran (337fn5, ω ≤ 7)
and 5 are OEIS terms. What is new there is that the list is complete, plus the 11 pairs with ω = 8. The intermediate shift d
in Lemma 2 is unbounded and is not capped: 1,650 base solutions use d > 1000. Per-shift totals are in
`data/counts_by_a.txt` (from 5 solutions for a = 101 to 96 for a = 900).

Observations, all restricted to n ≤ 10^18:

1. Rows a = 1, 2, 3 are exactly the OEIS terms ≤ 10^18 (9, 14 and 20 terms).
2. For a ≤ 100 the solutions with ω(n) ≤ 7 are exactly the 1,982 pairs of
   Beltran's list with n ≤ 10^18. This confirms his completeness claim in that
   range, by a method that does not split by ω.
3. For a ≤ 100 there are exactly **11** solutions with ω(n) ≥ 8, all with
   ω = 8, at shifts 30, 42, 60, 70, 84, 90. The least is
   n = 570,760,888,319,958 = 2·3·7·17·19·101·113·3,686,401 for a = 42
   (k = 4). The full list:

   | a  | n                    | factorisation                                 |
   |----|----------------------|-----------------------------------------------|
   | 30 | 2,577,589,359,206,370 | 2·3·5·23·89·197·271·786211                  |
   | 30 | 68,156,847,764,275,170 | 2·3·5·17·401·769·11087·39089               |
   | 42 | 570,760,888,319,958 | 2·3·7·17·19·101·113·3686401                   |
   | 42 | 31,398,222,007,756,758 | 2·3·7·11·29·347·4111·1642813               |
   | 60 | 5,155,178,718,412,740 | 2²·3·5·23·89·197·271·786211                 |
   | 60 | 136,313,695,528,550,340 | 2²·3·5·17·401·769·11087·39089             |
   | 70 | 60,539,062,495,887,290 | 2·5·7·41·503·1063·2017·19559               |
   | 84 | 1,141,521,776,639,916 | 2²·3·7·17·19·101·113·3686401                |
   | 84 | 62,796,444,015,513,516 | 2²·3·7·11·29·347·4111·1642813              |
   | 90 | 7,732,768,077,619,110 | 2·3²·5·23·89·197·271·786211                 |
   | 90 | 204,470,543,292,825,510 | 2·3²·5·17·401·769·11087·39089             |

   Over all a ≤ 1000 there are 176 pairs with ω(n) ≥ 8 (13 with ω = 9).
4. 39 of the shifts a ≤ 100 (for example 7, 11, 13, 14, 19, 23) gain no
   solution in (10^11, 10^18].
5. The largest n in the list is 989,071,757,265,714,213 (a = 987); for
   a ≤ 100 it is 699,296,267,213,209,500 = 2²·3·5³·17·353·929·83623937 (a = 100).

None of this bears on infinitude for any a.

## Method

Write P(n) for the largest prime factor of n (P(1) = 1) and ρ(x) = x/φ(x).

**Lemma 1.** If φ(n) | n + a and p^e ‖ n with e ≥ 2, then p^(e−1) | a.
*Proof.* p^(e−1) divides φ(p^e), hence φ(n), hence n + a; it also divides n.

**Lemma 2 (base case).** Let n = m·q with q prime, q ∤ m, g = φ(m), a ≥ 1.
Then φ(n) | n + a if and only if there is an integer d ≥ 1 with
d ≡ −m (mod g), d | m + a and q = 1 + (m + a)/d.
*Proof.* φ(n) = g(q − 1). If (mq + a) = k·g(q − 1), put d = kg − m. Then
(q − 1)(d + m) = mq + a, so (q − 1)d = m + a > 0: d ≥ 1, d | m + a,
q = 1 + (m + a)/d. Conversely, if d + m = kg, then
kg(q − 1) = (d + m)(q − 1) = (m + a) + m(q − 1) = mq + a.

**Lemma 3 (lifting).** Let n = m·q^e, q prime, q ∤ m, e ≥ 2. Then
φ(n) | n + a if and only if q^(e−1) | a and φ(mq) | mq + a/q^(e−1).
*Proof.* φ(n) = q^(e−1) φ(mq) and n + a = q^(e−1)·mq + a. Lemma 1 gives
q^(e−1) | a; then divide by q^(e−1). The converse is multiplication.

Since d ≡ −m (mod φ(m)) means φ(m) | m + d, Lemma 2 says: m·q is a solution
for a if and only if m is a solution for some shift d | m + a with
q = 1 + (m + a)/d. The "if" half is construction (II) of Beltran (337fn5);
the "only if" half is what makes a complete search possible without
splitting by ω(n).

**Enumeration.** Every n ≥ 2 is m·q^e with q = P(n) > P(m). By Lemma 3 it is
enough to find every *base* solution n' = m·q ≤ N (q prime, q > P(m)) for
every shift a' ≤ A, and then to add n'·q^j for the shift a'·q^j while
a'·q^j ≤ A and n'·q^j ≤ N. For a base solution:

- m·(P(m) + 1) ≤ N, since q ≥ P(m) + 1;
- each p^e ‖ m with e ≥ 2 has p^(e−1) ≤ A (Lemma 1);
- d = (m + a)/(q − 1) ≤ (m + A)/P(m), and d = kφ(m) − m for an integer
  k ≥ ⌊ρ(m)⌋ + 1.

`src/search828.c` walks all m allowed by the first two conditions by a
depth-first search over primes in increasing order (exponents included). For
each m it tries k = ⌊m/φ(m)⌋ + 1, … while d = kφ(m) − m ≤ (m + A)/P(m); for
each d every a ≤ A with a ≡ −m (mod d); then q = 1 + (m + a)/d, kept if
q > P(m), mq ≤ N and q is prime (deterministic Miller–Rabin, bases 2..37,
valid below 3.3·10^24). n = 1 is added for every a.

**Pruning.** At a node m (largest prime p) the children m·t, where every
prime of t is at least a prime r > p, are skipped when

    ⌊m/φ(m)⌋ + 1  >  ρ(m) · (r/(r−1))^j · (1 + (1 + A/(m r))/r)          (∗)

with j the largest integer such that m·r^j·(r+1) ≤ N.
*Why this is safe.* Let m' = m t yield a base solution. Then t has at most j
distinct primes (t ≥ r^ω(t) and m·t·(r + 1) ≤ m'(P(m') + 1) ≤ N), each with
s/(s − 1) ≤ r/(r − 1), so ρ(m') ≤ ρ(m)(r/(r − 1))^j. From
d = kφ(m') − m' ≤ (m' + A)/P(m') we get k ≤ ρ(m')(1 + (1 + A/m')/P(m')),
and m' ≥ m r, P(m') ≥ r. Also k > ρ(m') > ρ(m), so k ≥ ⌊ρ(m)⌋ + 1. Under (∗)
no such k exists. The right side of (∗) does not increase with r, so the loop
over r stops at the first r where (∗) holds. The program evaluates the right
side in long double and multiplies it by (1 + 10^−9), which only weakens the
test; the left side is exact. Everything else is exact 64-bit integer
arithmetic (all quantities stay below 2^64 for N ≤ 4·10^18).

The run for N = 10^18, A = 1000 visits 9.4·10^9 nodes and takes 197 s of CPU
(`logs/search_1e18.log`).

## Checks

1. **Direct sieve.** `src/sieve828.c` computes φ(n) for every n ≤ 10^10 with a
   segmented factorisation sieve and lists every a ≤ 1000 with
   a ≡ −n (mod φ(n)). It uses none of the lemmas. Its output
   (`data/sieve_a1-1000_n1e10.txt`, 19,792 pairs) is identical to the list
   restricted to n ≤ 10^10.
2. **Second enumeration, other language and other bound.**
   `verify.py` re-implements the enumeration in Python with a different
   pruning bound: instead of (r/(r−1))^j it uses the product of s/(s−1) over
   the j consecutive primes from r with m·r·…·(r+1) ≤ N, compared in exact
   integer arithmetic. To 10^15 it gives exactly the list restricted to
   n ≤ 10^15 (21,515 pairs; 208 s CPU, `logs/cross_checks.log`).
3. **No pruning.** `search828 --no-prune` at N = 10^14 (5.9·10^9 nodes) gives
   a file byte-identical to the pruned run.
4. **Definition check.** `verify.py` factors every listed n with its own trial
   division and Pollard rho, recomputes φ(n) and k, and checks φ(n) | n + a.
   Brute force from the definition (a φ-sieve) to 2·10^6 gives the same pairs.
5. **Earlier public lists** (`compare_prior.py`, `logs/compare_prior.log`;
   files not redistributed, SHA-256 in `logs/prior_files_sha256.txt`): the
   list restricted to the same ranges equals Balsa's 1,591 pairs (n ≤ 10^9),
   Martini's 1,743 (n ≤ 10^11; this covers the part of 23sbm9 that the review
   did not rerun), Aleznox's 17,213 (101 ≤ a ≤ 1000, 2 ≤ n ≤ 10^10), and
   Beltran's ω ≤ 7 pairs with n ≤ 10^18 (1,982).
6. **Negative controls** (`python3 verify.py --self-test`, `logs/verify_selftest.log`):
   a deliberately too strong pruning bound loses 1,808 pairs below 10^6 and is
   caught; dropping prime powers from m loses 6,007 and is caught; a deleted
   row (above 10^6, or below 10^5), a changed shift, n, φ or k, a duplicated
   row, a row with n > 10^18, and a sieve file missing a row are each rejected.

## How to check

    sh run_all.sh            # builds, reruns the 10^18 search and 10^10 sieve, compares (≈ 7 CPU-min)
    QUICK=1 sh run_all.sh    # search to 10^14, sieve to 10^9, verify.py (≈ 30 CPU-s)
    python3 verify.py                    # definition check, brute force to 2·10^6, Python
                                         # enumeration to 10^11, sieve file, SHA-256 sums
    python3 verify.py --py-bound 1e15    # the Python enumeration to 10^15 (≈ 4 CPU-min)
    python3 verify.py --self-test

`verify.py` and `compare_prior.py` use only the Python standard library. The C
programs need a C compiler with `unsigned __int128` (gcc or clang).

## Scope

A finite census: 1 ≤ a ≤ 1000, n ≤ 10^18. It says nothing on whether any
shift has infinitely many solutions, and nothing on a ≤ 0. Completeness rests
on Lemmas 1 to 3, the pruning inequality and the program; the lemmas are
proved above, and the program is cross-checked by a direct sieve to 10^10, a
separate Python enumeration to 10^15, an unpruned run to 10^14 and four
earlier public lists. There is no formal (Lean) proof.

## Files

- `src/search828.c` — the enumeration (usage `search828 N A out [--no-prune]`).
- `src/sieve828.c` — the direct sieve (usage `sieve828 X A out`, unsorted output).
- `verify.py`, `compare_prior.py`, `stats.py`, `run_all.sh`.
- `data/hits_a1-1000_n1e18.txt`, `data/sieve_a1-1000_n1e10.txt`,
  `data/counts_by_a.txt`, `data/SHA256SUMS`.
- `logs/` — the runs quoted above.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude
Code) chose the problem, wrote the code, ran it and wrote the text. No human
mathematician has checked it. Earlier results are credited above; no code
from other repositories was run, and their data files were only read for the
comparison (they are not included).

## License

MIT, see `LICENSE`.
