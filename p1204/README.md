# Erdős #1204: smaller admissible k-sets for 269 ≤ k ≤ 371 (upper bounds on S(k) = k·B(k))

**Partial, finite result.** Explicit admissible sets that give upper bounds only. No exact value, no
asymptotic statement, no lower bound. Erdős #1204 stays open.

## Problem

A finite set of non-negative integers is *admissible* if it misses at least one residue class modulo
every prime. Only primes p ≤ k matter for a k-set: k elements cannot fill p > k classes. Let

* A(k) = least possible largest element of an admissible k-set,
* S(k) = least possible sum of an admissible k-set, and B(k) = S(k)/k
  (Formal Conjectures `Erdos1204.minSum` and `Erdos1204.B`).

Erdős asked for estimates of A(k) and B(k). Formal Conjectures (`erdos_1204.parts.ii`, `research open`) reads the
B part as asking for an asymptotic formula. Known: B(k) ≤ (1/2 + o(1)) k log k (the first k primes above k).

## Prior state (checked 30 December 2026)

* Exact S(k), all from erdosproblemaday.com submissions:
  * k ≤ 110: backlands420, vknkrb (VERIFIED);
  * 90 ≤ k ≤ 180: Nicolas Fernando Martini, hnqjn7 (VERIFIED);
  * k ≤ 234: Víctor Uceda Uceda, 72wsft (PARTIAL);
  * 235 ≤ k ≤ 260: backlands420, etm54z and d2k95k (PARTIAL).
* Upper bounds for 235 ≤ k ≤ 400: David Balsa, fqj8p6, VERIFIED on 25 December 2026
  (github.com/davidbp87-droid/erdos-1204-admissible-sums-235-400). The review was of commit 82cb013; the current
  commit is 5980c54, after a deletion pass. The review noted that narrow admissible tuples of the public table of
  Sutherland and others (math.mit.edu/~primegaps) beat some of those bounds.
* **Strengthened baseline** (`data/prior_best.tsv`). For each k we take the least of the following:
  * the bounds of fqj8p6 at both commits;
  * for every public admissible set, the sum of the k smallest elements of its *greedy extension*: repeatedly add
    the least non-negative integer that keeps the set admissible, up to 400 elements. Sets that already have
    400 or more elements are used as they are.

  The public sets are all exact witnesses of backlands420 (k = 235..260) and of Uceda (k ≤ 234), all fqj8p6
  tuples, and the Sutherland tuples, shifted to start at 0, in both orientations. We used every K = 235..800
  and K = 850..5000 in steps of 50, 1,892 sets in all.
* What sets the baseline:
  * For 269 ≤ k ≤ 336 the minimum comes from greedy extensions of Uceda's exact witnesses (for example S(175)
    and S(200)).
  * For 337 ≤ k ≤ 400 it is the k smallest elements of Sutherland's K = 601 tuple. Thirteen other tuples share
    its first 400 elements, including K = 625.
  * This baseline is below every fqj8p6 bound in 261..400.
* Asymptotic-only records: the 1 December 2026 Zenodo notes on #1204, including Zenodo 24717486 (a uniform
  weighted bound on A(k) − 2B(k)).
  OEIS has no sequence for S(k) (searched 2, 8, 16, 28, 46, 66, 92, 122, 154, 190). GitHub: no repository or
  code hit for the values below.

## Result

For every k with **269 ≤ k ≤ 371** (103 values), `data/bounds_269_371.json` contains an explicit admissible
k-set whose sum is **strictly smaller than the strengthened baseline**:

* smaller than the strengthened baseline by 10 to 1,218 (at most 0.33 %, at k = 337);
* smaller than the VERIFIED bounds of fqj8p6 by 3,244 to 9,298 (commit 5980c54), or 3,438 to 12,802 (commit 82cb013).

| k | new bound S(k) ≤ | strengthened baseline (source) | fqj8p6 (5980c54) | margin | B(k)/(k ln k) ≤ |
|---:|---:|---:|---:|---:|---:|
| 269 | 226,660 | 226,672 (greedy ext., Uceda S(175)) | 229,904 | 12 | 0.5599 |
| 288 | 262,132 | 262,496 (greedy ext., Uceda S(200)) | 266,628 | 364 | 0.5581 |
| 300 | 286,188 | 286,646 (greedy ext., Uceda S(200)) | 291,138 | 458 | 0.5576 |
| 320 | 328,626 | 329,470 (greedy ext., Uceda S(200)) | 334,174 | 844 | 0.5564 |
| 337 | 367,352 | 368,570 (K = 601 prefix) | 373,232 | 1,218 | 0.5558 |
| 350 | 398,604 | 399,436 (K = 601 prefix) | 404,656 | 832 | 0.5555 |
| 360 | 423,710 | 424,266 (K = 601 prefix) | 430,852 | 556 | 0.5555 |
| 370 | 449,898 | 449,956 (K = 601 prefix) | 456,924 | 58 | 0.5558 |
| 371 | 452,560 | 452,570 (K = 601 prefix) | 461,858 | 10 | 0.5558 |

The ratio column is rounded up, so each entry is a true upper bound. All 103 rows are in
`data/bounds_269_371.tsv` (one line per k: k, sum, elements).

**Scope.**
* **261 ≤ k ≤ 268: no claim.** Our sets there are exactly the greedy continuation of backlands420's exact S(260)
  witness. For example, the k = 261 set is that witness plus {1750}. Their margin over the baseline is 0.
* **372 ≤ k ≤ 406: no claim.** Our sets are larger than the K = 601 prefixes there, by 34 at k = 372 and 1,274 at
  k = 400 (`logs/chain_261_406.log`).
* None of the bounds is claimed optimal.

**Control (weak).** Seeded only with the exact S(235) witness, the procedure recovers all 25 exact values
S(236..260) of backlands420 (`data/control_236_260.json`). Greedy extension of that witness alone already gives
the same 25 values, so this control tests little.

**Coordinate descent alone gives no gain here.** The blind referee found that coordinate descent from the K = 601
prefixes, or from the greedy extensions, gives zero improvement for k ≥ 269 (see Independent review). Our own
descent-only chain from the S(260) residues (`logs/descent_only_chain_261_500.log`) is never below the baseline
for 269..371. So the simulated annealing step is what produces the gains.

## Method

*Sieve form.* For a choice of one forbidden residue r_p for each prime p ≤ k, the k smallest non-negative integers
outside every forbidden class form an admissible k-set. Every admissible k-set misses some class r_p for each p,
so it lies inside that survivor set and its sum is at least that of the k smallest survivors. Hence
S(k) = min over (r_p) of (sum of the k smallest survivors). `verify1204.py --self-test` checks this identity against
exhaustive search for k = 3..6. For the upper bounds only the easy direction is used, and the output sets are
checked directly.

*Search* (`src/sa1204.c`). Given k and a starting residue vector, the search runs simulated annealing on
single-residue changes, then coordinate descent until no single r_p change lowers the sum.
* `src/chain2.sh` chains k = 261, 262, …, 406. Each k starts from the residues of the best (k−1)-set and keeps the
  better of two deterministic runs (temperatures 10 and 30, 2·10^6 steps each).
* The chain starts from the residues missed by the exact S(260) witness of backlands420 (`data/seed_S260.txt`, one
  missed residue per prime, read off their published set). Their files are not copied here.
* `src/polish.py` then tries, for each k, descent from the (k+1)-set, the k smallest elements of every larger set,
  and descent from the (k−1)-set, until nothing changes. On this run it changed nothing.

*What did not help* above k = 371: annealing at temperature 100, crossing the residue vectors of the two structures
at every prime threshold, and shifting all residues together by −400..400. None of these improved on the K = 601
prefix at k = 400.

## How to check

```
./check.sh                          # seconds; python3 (standard library) and a C compiler
./fetch_sources.sh && ./check.sh    # also rebuilds the baseline from the original sources (about 10 s more)
```

* `verify1204.py` (Python standard library) checks every row:
  * exactly k distinct non-negative integers, in increasing order;
  * the stated sum and largest element;
  * admissibility for every prime up to 2k + 50;
  * a sum strictly below `data/prior_best.tsv`.

  It also checks that the k values form a contiguous range, and that the 25 control sets are admissible with
  exactly the quoted exact values.
* `verify1204.py --sources sources` rebuilds `data/prior_best.tsv` from the 1,892 public sets with its own greedy
  extension, after checking that each set is admissible. Every value must match.
* `verify1204.py --self-test` plants eight faults that must all be rejected:
  * an element moved into the missed class mod 3;
  * a duplicate element;
  * a stated sum one too small;
  * k − 1 elements;
  * a bound equal to the prior;
  * both classes mod 2 hit;
  * a control set off its exact value;
  * a missing k.

  It also runs the clean data as a control and checks the sieve identity against brute force for k = 3..6.
* `verify2.c` is a separately written C checker. It reads the TSV file, not the JSON, uses its own sieve and tests
  every prime up to the largest element + 1. `./verify2 --planted …` corrupts one row so that only p = 5 fails, and
  must report it.
* `./run.sh` recomputes everything, about 45 CPU-minutes (about 25 minutes on 2 cores), and compares each data file
  byte for byte. We reran the seeds, the 25 control rows and k = 261..270 this way, and rebuilt the baseline and
  bound files from the fetched sources: all identical.

## Independent review

A blind referee (a separate Claude session, given the package without our reasoning) checked the following:
* it verified all 111 sets of k = 261..371 with its own checker; all are admissible with the stated sums;
* it scanned all 4,740 Sutherland tuples K = 261..5000, in every window of k consecutive elements and in both
  orientations; no window beats the prefixes used above;
* it computed the greedy-extension baselines and found the zero margins at k = 261..268;
* it found that coordinate descent alone gives no gain for k ≥ 269;
* it restated the margins as given here.

Its baseline file agrees with `data/prior_best.tsv` for all 140 values k = 261..400. We recomputed it
independently.

## Files

* `data/bounds_269_371.json` / `.tsv`: the 103 sets (the main result).
* `data/prior_best.tsv`: the strengthened baseline for 261 ≤ k ≤ 400, with fqj8p6 at both commits, the best tuple
  prefix and the best greedy extension, and their sources.
* `data/control_236_260.json`, `data/exact_235_260.tsv`: the control sets and the exact values they are compared
  with. These are numbers quoted from backlands420, repositories erdos-1204-minimal-sums-235-250 at 36c0456 and
  erdos-1204-minimal-sums-251-260 at 679dea2.
* `data/seed_S235.txt`, `data/seed_S260.txt`: starting residues derived from those witnesses.
* `src/`: the search, chain driver, polish pass and data assembly.
* `logs/`: the runs behind the data, including the descent-only chain.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. No human has checked the computations independently. No third-party code was run; earlier
repositories were read and their data files used only as cited above.

## License

MIT, see `LICENSE`.
