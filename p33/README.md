# Erdős #33: square-completion witnesses for k = 58 to 75 (a(75) ≥ 1593)

A finite partial result. The limsup question of Erdős #33 is not touched.

## Statement

Erdős #33 (Formal Conjectures, `FormalConjectures/ErdosProblems/33.lean`, `erdos_33`, tagged
`research open`): let A ⊆ ℕ be such that every integer is n² + a with a ∈ A and n ≥ 0. What is the
smallest possible value of limsup |A ∩ [1, N]| / √N?

The finite version used by earlier submissions on erdosproblemaday.com (m2y7b4, e2vqs1, b8n53t,
dg2ial) and by the site's working report of 27 July 2026:

* q(N) = min |D| over D ⊆ [0, N] with [0, N] ⊆ D + {m² : m ≥ 0};
* a(k) = max { N : q(N) ≤ k }.

A set D of k distinct integers in [0, N] whose square-translates cover [0, N] proves q(N) ≤ k, so
a(k) ≥ N.

## Prior state

* Site working report (27 July 2026): exact q(N) for N ≤ 100.
* Nicolas Fernando Martini, `rolottr/erdos-33-square-completion-records` at commit 2b16d74,
  submission [m2y7b4](https://erdosproblemaday.com/submission/m2y7b4) (VERIFIED 25 Dec 2026): exact
  a(1), …, a(27), with a(27) = 247 (largely after J. Beltran's public repository), and witness sets
  for every k = 28 to 50, a(50) ≥ 747.
* Juan Beltran, [b8n53t](https://erdosproblemaday.com/submission/b8n53t) (PARTIAL): a(28) = 258 by
  one exhaustive program.
* Aleznox, `Aleznox/erdos-33` at commit 0a1eded, submission
  [e2vqs1](https://erdosproblemaday.com/submission/e2vqs1) (VERIFIED 28 Dec 2026): witness sets for
  k = 51 to 57, a(57) ≥ 952. This is the largest k with a public witness that we found.

## Result

Explicit witness sets for every k from 58 to 75. Each row gives k distinct offsets in [0, N]
that cover [0, N]; N + 1 is not covered by that set. So a(k) ≥ N.

| k | a(k) ≥ | k/√N |
|---|---|---|
| 58 | 969 | 1.8632 |
| 59 | 1013 | 1.8537 |
| 60 | 1052 | 1.8499 |
| 61 | 1080 | 1.8562 |
| 62 | 1113 | 1.8584 |
| 63 | 1149 | 1.8586 |
| 64 | 1182 | 1.8615 |
| 65 | 1218 | 1.8625 |
| 66 | 1251 | 1.8660 |
| 67 | 1287 | 1.8676 |
| 68 | 1310 | 1.8788 |
| 69 | 1358 | 1.8724 |
| 70 | 1373 | 1.8891 |
| 71 | 1437 | 1.8730 |
| 72 | 1476 | 1.8741 |
| 73 | 1514 | 1.8761 |
| 74 | 1545 | 1.8826 |
| 75 | 1593 | 1.8791 |

The sets are in `data/witnesses.json`. No exactness is claimed for any k ≥ 28, and nothing here shows
that these sets are best possible.

One earlier record is also improved: **a(52) ≥ 790**, up from a(52) ≥ 781 (e2vqs1). The set is in
the same file, marked `improved`. Runs of the same kind on k = 28 to 34, 40, 42, 50, 51, 56 and 57
reproduced the public values exactly and did not beat them.

What the numbers show, as an observation on a finite range: k/√a(k) stays between 1.850 and
1.889 for 58 ≤ k ≤ 75, continuing the slow rise of the public records (1.75 at k = 30, 1.80 to
1.86 for k = 40 to 57). It stays below 2. It does not prove anything about the limsup.

## Method

`src/sq_anneal.c` is simulated annealing over k-element multisets D ⊆ [0, N]. The cost is the
number of uncovered integers in [0, N]. A move replaces one offset, 70% of the time by h − m² for a
random uncovered h and random m. When [0, N] is covered, N is raised and the search continues from the
current set. For each k two runs were made (12 CPU-seconds each): one seeded with the best set for
k − 1 plus the offset N + 1, one from a random set. The better run was kept and seeded the next k.
The k = 52 set came from a second pass of the same two kinds of run, 15 CPU-seconds each, on a few
earlier records. The annealer is only a finder: the claims rest on the listed sets, which `verify.py`
checks from the definition. Every published set has k distinct members as found; nothing was padded.

As a calibration, the same annealer from random starts reproduced the public records for
k = 28 to 34 (258, 280, 293, 317, 326, 354, 371) exactly and did not beat them.

## How to check

```sh
python3 verify.py              # checks every set from the definition, under a second
python3 verify.py --self-test  # negative controls; each must be rejected
```

`verify.py` uses the Python standard library only and does not use the annealer. For each row it
checks that D has exactly k distinct integers in [0, N], that every n ≤ N is d + m² for some d ∈ D and
m ≥ 0, and that N + 1 is not. Coverage is checked twice, by two separate methods: for each n a search
over m, and a sieve that marks every d + m² and reports the first unmarked integer (it must be N + 1).
For the `improved` row it also checks that N beats the earlier record. The self-test corrupts one set in several ways (a repeated entry,
k − 1 entries, the largest offset shifted by one, a claimed reach of N + 1 or N − 1, an entry above
N, a false improvement claim), and must reject each. It also recomputes a(1..6) = 1, 4, 6, 11, 14, 20 by brute force and runs a
leave-one-out test on the largest set: removing any one offset must leave a hole in [0, N].

## Scope

* Lower bounds a(k) ≥ N for 58 ≤ k ≤ 75, one explicit set each, and a(52) ≥ 790.
* Not claimed: exactness of any a(k) for k ≥ 28, optimality of the sets, anything about the limsup.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code,
ran it and wrote the text. No code from other repositories was run. The prior records above were read
from the cited commits only to compare against.

## Files

* `data/witnesses.json`: the 19 sets (k, N, D, status, earlier record).
* `verify.py`: the checker and its `--self-test`.
* `src/sq_anneal.c`: the finder (`cc -O3 -o sq_anneal src/sq_anneal.c -lm`). Its runs stop on a CPU-time
  limit, so reruns need not give the same sets.

## License

MIT, see `LICENSE`.
