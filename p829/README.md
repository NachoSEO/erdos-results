# Erdős Problem #829: census of sums of two positive cubes up to 5·10^16

## Statement

Erdős Problem #829 asks whether the number of representations of n as a sum of
two cubes is bounded by a power of log n. In Formal Conjectures
(`FormalConjectures/ErdosProblems/829.lean`, google-deepmind/formal-conjectures,
main, checked 29 December 2026) it is

    theorem erdos_829 : ∃ C : ℕ, (fun n : ℕ => (sumRep cubes n : ℝ)) =O[atTop]
        (fun n : ℕ => (Real.log n) ^ C)

tagged `@[category research open, question]`. The open pull requests that mention
829 (#9583, #4194) only link the Mordell variant or fill in test lemmas; none
touches the main statement.

This repository is a finite census, not progress on the growth question. Write

    r(n) = #{(a, b) : 1 ≤ b ≤ a, a³ + b³ = n},

the number of unordered representations with positive cubes. (Formal
Conjectures' `sumRep cubes n` counts ordered pairs and allows 0; for n not a
cube it equals 2·r(n), minus 1 when n = 2a³, since the pair (a³, a³) is counted once.)

## Prior state

- [5tvy6r](https://erdosproblemaday.com/submission/5tvy6r) (thealex9817, VERIFIED
  25 Dec 2026): census for n ≤ 7·10^12: 161,419,436 integers with r = 1,
  96,892 with r = 2, 560 with r = 3, one with r = 4.
- [g9t1at](https://erdosproblemaday.com/submission/g9t1at) (David Balsa, VERIFIED
  25 Dec 2026; davidbp87-droid/erdos-829-cube-sum-census-1e12): n ≤ 10^12,
  40,426 integers with r ≥ 2, 236 with r = 3, none with r = 4.
- D. W. Wilson, *The Fifth Taxicab Number is 48988659276962496*, J. Integer
  Sequences 2 (1999), Article 99.1.9. He searched all sums below 5·10^16 and
  gave, in Table 1, the numbers of sums with 3, 4 and 5 representations
  (16,159, 143 and 1). He wrote that "2-way sums were too numerous to record".
- OEIS: A181375 (how many integers below 10^k are sums of two positive cubes,
  k ≤ 20); A001235 (r ≥ 2; b-file of 30,000 terms, up to 520,890,296,211);
  A018787 (r ≥ 3; b-file of 100,000 terms, up to 8.3·10^18); A023051 (r ≥ 4;
  b-file to 2.4·10^22); A011541 (taxicab numbers Ta(k)).

So the integers with exactly one and exactly two representations had been
counted to 7·10^12, and the integers with r ≥ 2 had been listed to 5.2·10^11.

## Result

**For n ≤ 5·10^16 the census is**

| | count |
|---|---|
| pairs (a, b), 1 ≤ b ≤ a, a³ + b³ ≤ 5·10^16 | 59,942,404,717 |
| distinct sums | 59,937,719,221 |
| r(n) = 1 | **59,933,050,173** |
| r(n) = 2 | **4,652,745** |
| r(n) = 3 | 16,159 |
| r(n) = 4 | 143 |
| r(n) = 5 | 1 (Ta(5) = 48,988,659,276,962,496) |
| r(n) ≥ 6 | 0 |

(5·10^16 itself is not a sum of two positive cubes, so "≤" and "<" agree.)
The r = 3, 4, 5 counts are Wilson's; the r = 1 and r = 2 counts at this bound
are, as far as we found, new. `data/ge2_5e16.txt.xz` lists all 4,669,048
integers n ≤ 5·10^16 with r(n) ≥ 2, as lines `n r(n)`, and
`data/reps_ge3_5e16.txt` gives every representation of the 16,303 with r ≥ 3.

Cumulative counts (n ≤ C):

| C | distinct sums | r = 1 | r = 2 | r = 3 | r = 4 | r = 5 |
|---|---|---|---|---|---|---|
| 10^12 | 44,124,084 | 44,083,658 | 40,190 | 236 | 0 | 0 |
| 7·10^12 (5tvy6r) | 161,516,889 | 161,419,436 | 96,892 | 560 | 1 | 0 |
| 10^13 | 204,883,131 | 204,768,772 | 113,707 | 651 | 1 | 0 |
| 10^14 | 951,202,028 | 950,883,845 | 316,592 | 1,584 | 7 | 0 |
| 10^15 | 4,415,710,979 | 4,414,840,129 | 867,008 | 3,815 | 27 | 0 |
| 10^16 | 20,497,646,229 | 20,495,296,627 | 2,340,542 | 8,988 | 72 | 0 |
| 5·10^16 | 59,937,719,221 | 59,933,050,173 | 4,652,745 | 16,159 | 143 | 1 |

All checkpoints from 10 to 10^16 are in `data/checkpoints_A.txt`.

What is new and what is not:

- New: the complete explicit list of the integers with r ≥ 2 between 5.2·10^11
  and 5·10^16 (about 4.64 million), and the exact r = 1 and r = 2 counts at
  Wilson's bound 5·10^16, which he left out. Counts at powers of ten (10^17
  included) follow from published data, as explained below, and are not claimed.
- Partial prior list: Hollerbach's primitive 2-way sums ≡ 42 (mod 100), said
  to be complete to 2.4·10^22 (korgwal.com/ramanujan, Wayback Feb 2012; the
  archived copy stops near 6.65·10^16). Our primitive entries ≡ 42 (mod 100)
  up to 5·10^16 agree exactly: 2,678 each.
- Not new: the distinct-sum counts at 10^k (A181375), the r ≥ 3 and r ≥ 4
  lists (A018787, A023051), the r = 3, 4, 5 counts below 5·10^16 (Wilson),
  and the fact that max r(n) = 5 there (Ta(5), Ta(6) > 5·10^16). At a power
  of ten, the r = 2 count is also implied by published data:
  pairs − distinct = r₂ + 2r₃ + 3r₄ + 4r₅, with the pair count a one-line sum.
  We did not find it stated anywhere, and verify.py uses this identity as a
  check. At 5·10^16 the distinct-sum count is not published, so this route
  does not give the r = 2 count there.

## Method

Two programs written separately, same output format:

- `src/census829a.c` (A): the value range is cut into windows of about 2^24
  pairs. For each a a pointer keeps the next b to emit, so each pair is
  generated exactly once, in the window of its sum. Sums of a window are
  radix-sorted and runs of equal values give r(n).
- `src/census829b.c` (B): each decade [10^k, 10^(k+1)) is cut into equal
  slices of at most 2^23 pairs. Inside a slice it loops over b, finds the
  range of a by exact integer cube roots (binary search on 128-bit cubes),
  and counts equal sums in an open-addressing hash table.

Each prints, at every checkpoint, the number of pairs, of distinct sums, of n
with r = 1, …, 5 and r ≥ 6, and a 64-bit digest (sum mod 2^64 of a hash of
(n, r) over all n with r ≥ 2). Both runs to 5·10^16 gave byte-identical
checkpoint files (`data/checkpoints_A.txt`, `data/checkpoints_B.txt`).

- `src/reps829.c`: recomputes r(n) for every listed n without enumerating
  pairs. If n = a³ + b³ and s = a + b, then s | n, n/s = s² − 3ab and
  n < s³ ≤ 4n; conversely each divisor s in that range gives a pair iff
  3 | s² − n/s and s² − 4ab is a square of the right parity. It factors n
  (Pollard rho, deterministic Miller–Rabin) and counts such divisors. On all
  4,669,048 listed n it agreed with the listed r(n), and it writes the pairs
  for r ≥ 3.

Run: program A, 714 CPU-s (2 threads, 407 s wall); program B, 1,820 CPU-s
(2 threads, 987 s wall); reps829, 32 s. Apple M4 shared with other jobs. The two
lists written by A and B are byte-identical.

## How to check

    sh run_all.sh             # builds the C programs, reruns them to 10^14,
                              # compares with data/, then runs verify.py
    FULL=1 sh run_all.sh      # same, but reruns both programs to 5·10^16 (~12 + 30 CPU-min)
    python3 verify.py         # checks on the shipped data only (pure Python)
    python3 verify.py --self-test   # damaged inputs; each must be rejected
    sh fetch_external.sh && python3 verify.py --ext ext   # adds the OEIS b-files

`verify.py` (Python 3, standard library only) checks:

1. A and B agree at every checkpoint;
2. distinct = r₁ + … + r₅ and no n ≤ X has r ≥ 6;
3. the pair totals equal Σ_a min(a, ⌊(C − a³)^(1/3)⌋) at every checkpoint;
4. a pure-Python census reproduces every field, digest included, up to 10^10;
5. the list is sorted, and its counts and digest match every checkpoint;
6. every pair in the r ≥ 3 file, and r(n) recounted by scanning b for 200
   random list entries and 30 entries with r ≥ 3;
7. published values: Ta(2)…Ta(5) (A011541), A181375 for 10^1…10^16, and
   Wilson's 16,159 / 143 / 1. With `--ext`: equality with the A001235 b-file
   (all 30,000 terms), the A018787 and A023051 b-files up to 5·10^16, and the
   r = 2 counts at 10^k implied by those files and A181375.

`--self-test` runs the same checks on eight damaged inputs (a deleted n with
r = 2, an r changed from 2 to 3, a fake n above 10^15, a count moved in B's
output, an extra pair in both outputs, a Python census with b < a, a damaged
pair in the r ≥ 3 file, a dropped n with r = 3). Each must be rejected.

The OEIS b-files are not redistributed here; `fetch_external.sh` downloads
them and checks their SHA-256 against the copies we used (29 Dec 2026).

SHA-256 of the uncompressed list: see `data/SHA256SUMS`.

## Scope

- A finite census, n ≤ 5·10^16. It says nothing about the growth of r(n):
  the largest value here is r = 5, attained only at Ta(5).
- Completeness (no n missing from the list, no count wrong) rests on the two
  enumeration programs, which agree, and on the published counts they
  reproduce (A181375 at every 10^k up to 10^16, the A018787 and A023051
  b-files, Wilson's table). The r(n) of each listed n is confirmed by the
  separate divisor method.
- Positive cubes only, unordered pairs.

## Files

- `src/census829a.c`, `src/census829b.c`, `src/reps829.c`: the programs.
- `data/checkpoints_A.txt`, `data/checkpoints_B.txt`: outputs of A and B for X = 5·10^16.
- `data/ge2_5e16.txt.xz`: all n ≤ 5·10^16 with r(n) ≥ 2 (`n r` lines, 4,669,048 lines).
- `data/reps_ge3_5e16.txt`: the 16,303 n with r(n) ≥ 3 and their pairs (a, b).
- `data/SHA256SUMS`, `logs/`: hashes and run logs.
- `verify.py`, `run_all.sh`, `fetch_external.sh`.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude
Code) wrote the code, ran it and wrote the text. The census idea follows the
earlier submissions cited above; their code was not run or reused.

## License

MIT, see `LICENSE`.
