# Erdős Problem #726: certified census of the upper-half-residue prime sum for every n ≤ 10^11

Partial result (finite computation). It does not prove or disprove the conjecture.

## Statement

For a positive integer n let

    S(n) = Σ_{p ≤ n, 2·(n mod p) > p} 1/p ,      H(n) = Σ_{p ≤ n} 1/p ,
    R(n) = 2 S(n) / H(n) ,                       D(n) = S(n) − H(n)/2 .

Erdős, Graham, Ruzsa and Straus (Math. Comp. 1975, p. 90) conjectured S(n) ~ (1/2) log log n,
equivalently (Mertens) R(n) → 1, equivalently D(n) = o(log log n). This is Erdős Problem #726,
stated in Lean in google-deepmind/formal-conjectures, `FormalConjectures/ErdosProblems/726.lean`
(`erdos_726`, category `research open` on main at commit d3b74b2, 29 Dec 2026; no open PR claims it).

## Prior state (all read on 29 December 2026)

* erdosproblemaday.com working report on #726 (28 July 2026): exact rational enclosures of R(n) for
  every 100 ≤ n ≤ 10^7 and the decade extremes up to 10^7.
* David Balsa, submission q6hjew (VERIFIED), repo `davidbp87-droid/erdos-726-upper-half-residue-census`:
  certified enclosures of R(n) for every 100 ≤ n ≤ 10^8, counts against 1/2, 0.9, 1.1.
* Juan Beltran, submission 54phet (verdict PARTIAL), repo `Mandrilsquad1441/erdos-resultados`
  (folder `erdos726`, data file `datos/W.txt` at commit 4d5a07f): decade minima and maxima of R and
  of D for every decade up to 10^10, exact states at his witnesses, and two lemmas. The referee
  confirmed his decade extremes by rerun only up to 10^8; "that those witnesses are extreme between
  10^8 and 10^10" was not checked.
* Iban Ameztoy, submission a04zax (VERIFIED): Lean lemmas on short blocks of jumps (no census).

Novelty check (29 December 2026): the live problem page and all reviews of #726 on
erdosproblemaday.com; GitHub repository search ("erdos 726", "erdos-726") and the #726 repositories
of Balsa and Beltran; Zenodo titles; a web search. No census of S(n) beyond n = 10^10 was found.

## Result

All values below are exact enclosures (lower ends rounded down, upper ends rounded up) computed
from the integer states; "unique" means the witness's enclosure is strictly better than the
enclosure of every other n in the range, so the extreme is attained at that n only.

**New range, 10^10 ≤ n < 10^11 (9·10^10 integers).**

| quantity | enclosure of the extreme | attained only at | next best (other n) |
|---|---|---|---|
| min R | [0.422426845294229, 0.422426845726045] | n = 33,039,896,596 | ≥ 0.426453397120 (n = 29,163,421,995) |
| max R | [1.270515389567918, 1.270515390144327] | n = 25,507,843,799 | ≤ 1.268435252885 (n = 60,826,761,629) |
| min D | [−0.995943105139603, −0.995943104037869] | n = 33,039,896,596 | ≥ −0.987518435036 (n = 29,163,421,995) |
| max D | [0.466218638594178, 0.466218640570052] | n = 60,826,761,629 | ≤ 0.465012864758 (n = 25,507,843,799) |

In this decade 8,529,742 integers have R(n) < 1/2 and all the others R(n) > 1/2 (no undecided
case); 5,894,440,145 have R(n) > 1 and 84,105,559,762 have R(n) < 1, while 93 lie within the
enclosure width (about 2·10^-9) of 1 and are left undecided. The mean of D(n)² over the decade is
about 0.17371.

At n = 10^11: 2^60·S ∈ [W, W + c] with W = 1,436,893,700,540,583,963, c = 1,608,852,461 selected
primes; π(10^11) = 4,118,054,813 (the known value); R(10^11) ∈ [0.713515584911503, 0.713515586439941],
D(10^11) ∈ [−0.500405919448294, −0.500405916266915].

**Consequences.**
* For every integer 10^7 ≤ n ≤ 10^11, 0.380005410087667 ≤ R(n) ≤ 1.271183222957552; both bounds are
  attained in [10^7, 10^8) (n = 33,109,155 and n = 70,055,123). Beltran stated this for n ≤ 10^10.
* The decade minima of R keep rising: 0.1870, 0.2303, 0.3092, 0.3359, 0.3618, 0.3800, 0.3979, 0.4021
  and now 0.4224 (decades from [10^2,10^3) to [10^10,10^11)). The decade maxima stay between 1.22
  and 1.28; the largest value for 100 ≤ n ≤ 10^11 is still R(2,799,299) ≈ 1.279094.
* Both extremes of D over 100 ≤ n ≤ 10^11 occur in the new decade: D(n) ∈ [−0.995944, 0.466219],
  while (1/2) log log n reaches 1.616 at 10^11. This is the slow two-sided growth that Beltran's
  Lemma 2 predicts (|D| unbounded, at the scale log log log n).

**Earlier decades, recomputed by a separate program.** For every decade from [10^2, 10^3) to
[10^9, 10^10), the witnesses of min R, max R, min D and max D found here are the ones published
before (the site's July table up to 10^7; Balsa up to 10^8; Beltran up to 10^10), and each is
certified unique. The exact states agree with Beltran's 2^-100 states at all 36 of his listed
witnesses (same count of selected primes and same π(n); the two enclosures of S(n) and of H(n)
overlap), and the count of n with R < 1/2 in [10^7, 10^8) is Balsa's 437,954. So Beltran's decade
extremes for 10^8 ≤ n < 10^10, which the review of 54phet left unchecked, are confirmed here.

| decade | min R (enclosure) | at n | max R (enclosure) | at n |
|---|---|---|---|---|
| [10^7, 10^8) | [0.380005410087667, 0.380005410088330] | 33,109,155 | [1.271183222955221, 1.271183222957552] | 70,055,123 |
| [10^8, 10^9) | [0.397885730630027, 0.397885730634956] | 285,847,290 | [1.269131477606211, 1.269131477611778] | 179,780,963 |
| [10^9, 10^10) | [0.402131424432609, 0.402131424450785] | 1,155,500,391 | [1.270266414072912, 1.270266414107911] | 1,293,966,098 |
| [10^10, 10^11) | [0.422426845294229, 0.422426845726045] | 33,039,896,596 | [1.270515389567918, 1.270515390144327] | 25,507,843,799 |

| decade | min D (enclosure) | at n | max D (enclosure) | at n | mean D² (approx.) |
|---|---|---|---|---|---|
| [10^2, 10^3) | [−0.831608032432250, −0.831608032432249] | 442 | [0.225618646441779, 0.225618646441780] | 284 | 0.18295 |
| [10^3, 10^4) | [−0.864670087425605, −0.864670087425604] | 1,431 | [0.292821828160292, 0.292821828160293] | 5,354 | 0.18012 |
| [10^4, 10^5) | [−0.903967776290278, −0.903967776290272] | 62,496 | [0.344312698794791, 0.344312698794794] | 16,673 | 0.17821 |
| [10^5, 10^6) | [−0.920102460928744, −0.920102460928711] | 489,996 | [0.363044837288311, 0.363044837288332] | 304,259 | 0.17681 |
| [10^6, 10^7) | [−0.935897211966396, −0.935897211966184] | 3,837,837 | [0.417915272410649, 0.417915272410961] | 5,818,874 | 0.17583 |
| [10^7, 10^8) | [−0.965052679087891, −0.965052679086312] | 33,109,155 | [0.427855089846528, 0.427855089849719] | 70,055,123 | 0.17509 |
| [10^8, 10^9) | [−0.972542223287189, −0.972542223275174] | 285,847,290 | [0.432718459241985, 0.432718459273583] | 793,898,333 | 0.17452 |
| [10^9, 10^10) | [−0.986395188292350, −0.986395188247241] | 1,155,500,391 | [0.454577250043813, 0.454577250223171] | 4,934,073,569 | 0.17407 |
| [10^10, 10^11) | [−0.995943105139603, −0.995943104037869] | 33,039,896,596 | [0.466218638594178, 0.466218640570052] | 60,826,761,629 | 0.17371 |

| decade | count | R < 1/2 | R > 1/2 | undecided | R < 1 | R > 1 | undecided |
|---|---|---|---|---|---|---|---|
| [10^7, 10^8) | 90,000,000 | 437,954 | 89,562,046 | 0 | 84,204,975 | 5,795,025 | 0 |
| [10^8, 10^9) | 900,000,000 | 1,377,760 | 898,622,240 | 0 | 841,641,112 | 58,358,888 | 0 |
| [10^9, 10^10) | 9,000,000,000 | 3,724,232 | 8,996,275,768 | 0 | 8,413,176,885 | 586,823,115 | 0 |
| [10^10, 10^11) | 90,000,000,000 | 8,529,742 | 89,991,470,258 | 0 | 84,105,559,762 | 5,894,440,145 | 93 |

All decades, all fields: `data/results.json`.

## Method

**Incremental identity.** For p ≤ n − 1 the indicator 1[2(n mod p) > p] switches on exactly when
n ≡ (p+1)/2 (mod p), i.e. p | 2n − 1, and off exactly when n ≡ 0 (mod p) (it comes from residue
p − 1, selected for p ≥ 3); a new prime p = n enters with residue 0, not selected. Hence

    S(n) − S(n−1) = Σ_{p | 2n−1, p ≤ n−1} 1/p  −  Σ_{p | n, 3 ≤ p ≤ n−1} 1/p .

So the whole census needs only the distinct prime factors of n and of 2n − 1, for every n ≤ N:
a sieve up to 2N instead of a loop over all primes for every n. (`verify.py --quick` checks the
identity in exact fractions for every n ≤ 3000.) Juan Beltran's programs `a726.c` and `b726.c`
(54phet) use the same telescoping identity; the programs here were written separately and share
no code with his.

**Exact state.** Each prime p is represented by the integer F(p) = ⌊2^60/p⌋ (exact integer
division). A prime is switched on and later off with the same integer, so after step n the running
integer W(n) is exactly Σ F(p) over the primes selected at n, and c(n) is their number; rounding
does not accumulate. With B(n) = Σ_{p ≤ n} F(p) and K(n) = π(n):

    W ≤ 2^60 S(n) ≤ W + c ,     B ≤ 2^60 H(n) ≤ B + K ,
    2W/(B+K) ≤ R(n) ≤ 2(W+c)/B ,     (2W − B − K)/2^61 ≤ D(n) ≤ (2W + 2c − B)/2^61 .

At n = 10^11 the width of the R enclosure is below 10^-8. Every extreme and every count is
decided by exact integer comparisons (128-bit cross-multiplication); a double-precision pre-filter
with a relative margin of 10^-12 only skips values that cannot be new extremes. For each decade
the program keeps the witness (full exact state) and the best value over all other n, so a witness
is certified as the unique extremiser when its enclosure is strictly better than the runner-up's.

**Sieve** (`src/census726.c`). Segments of 2^16 consecutive n. Every odd prime p ≤ √(2N) marks the
progressions n ≡ 0 and n ≡ (p+1)/2 (mod p), and the same for prime powers so that the full
small-prime part of n and of 2n − 1 is known; the cofactor left is 1 or one prime > √(2N), obtained
by an exact division. Progressions longer than a segment go through a bucket ring.

**Independent direct evaluation** (`src/direct726.c`). Shares no code with the census: a segmented
sieve of Eratosthenes lists every prime p ≤ n and adds F(p) to W when 2(n mod p) > p, straight from
the definition. It is used (i) to give the exact state at the left end of the second chunk;
(ii) to check the final state of each chunk (5·10^10 and 10^11) and the checkpoint 2·10^10: a
missed or wrong switch of any prime in any of the ~5·10^10 steps of a chunk leaves a permanent
offset in W or c unless another error cancels it exactly, so these equalities are a global check;
(iii) to check the exact state at every decade witness in [10^10, 10^11] and the value at each
runner-up. All of these agree exactly (`data/runs/direct_*.txt`).

**Runs.** Chunk A: n = 1 … 5·10^10 from the zero state. Chunk B: n = 5·10^10 + 1 … 10^11 from the
direct state at 5·10^10. Apple M4, one core per chunk, shared with other jobs.
Wall time 26 min per chunk (1,549 s and 1,532 s), plus 3 min for the direct state at 5·10^10.
CPU cost: about 16 ns per n (measured to 10^9), i.e. roughly 30 CPU-minutes for n ≤ 10^11;
`reproduce.sh J` splits it over J cores.

## How to check

    python3 verify.py              # = --quick --data --self-test
    python3 verify.py --quick      # identity + enclosures vs exact fractions (n ≤ 3000), July table to 10^7
    python3 verify.py --data       # chunk ends, witnesses vs direct; Beltran cross-check; rebuild results.json
    python3 verify.py --self-test  # negative controls (each planted fault must be detected)
    python3 verify.py --direct     # rerun direct726 at 5e10, 1e11 and every witness in [1e10,1e11]
    sh reproduce.sh 8              # full rerun of n ≤ 10^11 in 8 parallel chunks, compared with data/

Needs a C compiler and Python 3 (sympy only for `--quick`). `--data` downloads Beltran's `W.txt`
from the pinned commit (it is not redistributed here). Raw outputs: `data/runs/` (census chunk
outputs with checkpoint states, direct states, logs); merged table: `data/results.json`.

## Scope

* A finite census: every integer n with 100 ≤ n ≤ 10^11, and the exact state at n = 10^11.
  Nothing is claimed about n > 10^11, and nothing about the asymptotic conjecture.
* The decade extremes in [10^7, 10^10) were first reported by Juan Beltran (54phet); here they are
  recomputed by a separately written program and certified (exact enclosures, unique witnesses).
  The new range is [10^10, 10^11].
* The values of the mean of D² are double-precision approximations (midpoint of each enclosure),
  given for illustration only.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the
code, ran it and wrote the text. No human peer review is claimed.

## License

MIT, see LICENSE. Juan Beltran's data file is only downloaded for the cross-check, not included.
