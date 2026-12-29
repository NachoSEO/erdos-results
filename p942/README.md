# Erdős #942: smaller intervals between consecutive squares holding 14, 15, … powerful numbers

## Statement

A positive integer is *powerful* if p² divides it for every prime p dividing it. Formal Conjectures
(`FormalConjectures/ErdosProblems/942.lean`, `@[category research open]` on main, 29 Dec 2026) defines

h(n) = #{powerful m : n² ≤ m < (n+1)²}

and asks whether some c > 0 has h(n) < (log n)^(c+o(1)) for all large n and h(n) > (log n)^(c−o(1)) for
infinitely many n. Here we work with

g(n) = #{powerful m : n² < m < (n+1)²} = h(n) − 1   (OEIS A119241),

η₂(k) = min{n ≥ 1 : g(n) ≥ k}   (notation of Narumi–Tachiya and of submission gaal5f),

A119242(k) = min{n ≥ 1 : g(n) = k exactly}   (OEIS A119242),

so η₂(k) ≤ A119242(k).

## Prior state (checked 29 Dec 2026)

* OEIS A119242 lists a(0..12); a(12) = 78,102,676,912, with "a(n) > 10^11 for n ≥ 13" (D. Johnson, 2013).
* [zktpyu](https://erdosproblemaday.com/submission/zktpyu) (backlands420, VERIFIED, 24 Dec): a(13) = 269,215,142,454,
  and no n < 10^12 has g(n) ≥ 14. [ysrbcp](https://erdosproblemaday.com/submission/ysrbcp) (thealex9817, PARTIAL)
  extends "no 14" to 1.01·10^12. [gpo3t9](https://erdosproblemaday.com/submission/gpo3t9) (jartox11, PARTIAL, sweep not
  rerun by the referee) claims no n ≤ 31,622,776,601,683 with g(n) ≥ 14.
* [gaal5f](https://erdosproblemaday.com/submission/gaal5f) (Iban Ameztoy with OpenAI Codex, VERIFIED, 27 Dec): 28 upper
  bounds η₂(k) ≤ n for thresholds k from 14 to 105. The published summary gives the k = 14 row,
  **η₂(14) ≤ 73,338,449,115,739,482**, and η₂(105) < 10^356. The other 26 rows and the data are private (the review
  says the ZIP stays private), so we can compare only with those two numbers.
* [i7tzsg](https://erdosproblemaday.com/submission/i7tzsg) (David Balsa, VERIFIED): maximum of h for n ≤ 10^10.
* S. Narumi and Y. Tachiya, arXiv:2611.20656, Theorem 2: log η₂(m) ≤ (3/2)(2m log m + 2(log(π²/3) − 1)m + √m), which
  gives η₂(14) < 10^54.1 and η₂(15) < 10^59.2.
* Searches on 29 Dec 2026: OEIS full-text search for 254901878212389 and 1774970631525958 returns nothing; A119241 and
  A119242 have no term or comment for 14 or more; a web search found no published n with g(n) ≥ 14 other than gaal5f.

## Result

Every row below is an explicit n with at least k distinct powerful numbers a²b³ strictly inside (n², (n+1)²),
listed in `data/witnesses.json`.

| k | n with g(n) ≥ k | size | b's of the witnesses a²b³ |
|---|---|---|---|
| 14 | 254,901,878,212,389 | 2.55·10^14 | 2 3 5 6 7 10 11 15 17 22 26 46 137 278 |
| 15 | 1,774,970,631,525,958 | 1.77·10^15 | 2 3 5 6 7 10 11 13 15 17 37 69 79 1182 1835 |
| 16 | 27,477,220,927,083,059,143 | 2.75·10^19 | 2 3 5 6 7 10 11 13 14 15 22 29 30 87 109 178 |
| 17 | 4,838,549,664,383,389,002,333 | 4.84·10^21 | 2 3 5 6 7 10 11 13 14 15 17 22 38 39 118 262 1202 |
| 18 | 5,257,758,704,960,349,279,021 | 5.26·10^21 | 2 3 5 6 7 10 11 13 14 15 17 19 35 67 74 218 335 437 |
| 19 | 182331651519026468175361424388 | 1.82·10^29 | 2 3 5 6 7 10 11 13 14 15 17 19 21 22 23 26 29 30 551 |
| 20 | 1855371492203340790140819461819 | 1.86·10^30 | first 18 squarefree b, then 37 130 |
| 21 | 25713894060620039760061057652770 | 2.57·10^31 | first 18 squarefree b, then 77 87 523 |
| 22 | 671323874613754866217477354810003 | 6.71·10^32 | first 18 squarefree b, then 31 65 82 217 |

For the first two rows we also counted **all** powerful numbers in the interval (second method below):
g(254,901,878,212,389) = 14 and g(1,774,970,631,525,958) = 15 exactly. Hence

* **η₂(14) ≤ A119242(14) ≤ 254,901,878,212,389.** This is 287.7 times smaller than gaal5f's
  73,338,449,115,739,482. With zktpyu, 10^12 < A119242(14) ≤ 2.55·10^14.
* **η₂(15) ≤ A119242(15) ≤ 1,774,970,631,525,958.** This is 41.3 times smaller than gaal5f's k = 14 bound.
* The run that found the k = 15 row lists 38 integers n < 4·10^16 with g(n) ≥ 14 (each with its 14 or 15 pairs in
  `data/runs/run_m7_X4e16.json`). All of them are below gaal5f's 7.33·10^16.

The 14 witnesses for n = 254,901,878,212,389 are (a, b) =
(90121423310584, 2), (49055889334288, 3), (22799117091011, 5), (17343876002706, 6), (13763407723944, 7),
(8060705150060, 10), (6986891639565, 11), (4387692129927, 15), (3636634491481, 17), (2470239228876, 22),
(1922706584403, 26), (817026772852, 46), (158961585122, 137), (54992801136, 278).

Rows k = 16 to 22 are further explicit bounds. We cannot say whether they beat gaal5f's private rows for the same k.

## Method

1. Every powerful m is uniquely a²b³ with b squarefree; b = 1 gives squares, and none lies strictly between n² and
   (n+1)². For squarefree b ≥ 2, β = b^(3/2) is irrational and greater than 1, so n² < a²b³ < (n+1)² holds iff
   n < aβ < n+1, iff n = ⌊aβ⌋. So each b contributes at most one powerful number, and g(n) is the number of
   squarefree b ≥ 2 for which n lies in the Beatty sequence ⌊aβ_b⌋.
2. Fix a set S of m squarefree b (the m smallest) and a bound X. The n ≤ X that are hit by every b ∈ S are the
   points of the lattice {(n/X, n − c₁β₁, …, n − c_mβ_m) : n, cᵢ ∈ ℤ} (determinant ∏β/X) inside the box
   (0,1) × (−1,0)^m. We reduce the basis with LLL (`src/lll.c`, floating point, done in stages while the Python driver
   recomputes the exact coordinates with mpmath) and list the points in the box by Fincke–Pohst enumeration
   (`src/enum942.c`), pruned at each level by the projection of the box onto the remaining coordinates.
3. For each point, the other b ≤ 3000 are tested with 64-bit fixed-point residues of n/β mod 1. Every candidate
   reported is then re-checked in Python with integers only (a = ⌊√(((n+1)² − 1)/b³)⌋, hit iff a²b³ > n²).
4. The choice of m and X came from a heuristic: treat the b as independent with hit probability b^(−3/2)
   (`src/model942.py`). This model matches the census frequencies of g = 11, 12, 13 from gpo3t9 within 9%. It gives
   a typical first n with g(n) = 14 near 4·10^13 and with g(n) = 15 near 1.3·10^15. It is used only for planning; no
   claim depends on it.

Runs (all with `--bmax 3000`; the JSON outputs with every candidate are in `data/runs/`):

| file | forced m | X | kmin | Q | box points | found |
|---|---|---|---|---|---|---|
| run_m6_X6e14 | 6 | 6·10^14 | 13 | 60 | 424,223,823 | k = 14 row |
| run_m8_X4e15 | 8 | 4·10^15 | 13 | 48 | 1,653,094 | first k = 15 hit |
| run_m7_X4e16 | 7 | 4·10^16 | 14 | 60 | 775,203,879 | k = 15 row; 38 n < 4·10^16 with g ≥ 14 |
| run_m8_X2.5e18 | 8 | 2.5·10^18 | 15 | 60 | 1,033,666,251 | no 16 |
| run_m9_X6e18 | 9 | 6·10^18 | 16 | 48 | 47,358,453 | no 16 |
| run_m10_X2e20 | 10 | 2·10^20 | 16 | 48 | 27,175,728 | k = 16 row |
| run_m11_X6e22 | 11 | 6·10^22 | 17 | 60 | 116,301,968 | k = 17, 18 rows |
| run_m18_X3e31 | 18 | 3·10^31 | 19 | 48 | 191 | k = 19, 20, 21 rows |
| run_m18_X3e33 | 18 | 3·10^33 | 20 | 48 | 18,949 | k = 22 row |

Reproduce a run (needs Python 3 with mpmath and sympy, and a C compiler):

```
cd src && cc -O2 -o enum942 enum942.c -lm && cc -O2 -o lll lll.c -lm
python3 search942.py --m 6 --X 6e14 --kmin 13 --bmax 3000 --Q 60 --out run_m6.json
```

With the final code this run gives the same 424,223,823 box points and the same 27 candidates as the stored file.
The code changed during the session (pruning, search order, an early-stop option), so the node counts in some stored
files differ from what the final code prints. The box points and the exactly re-checked candidates do not depend on
this.

## How to check

```
python3 verify942.py            # every row: pairs inside the open interval, values distinct, count >= k
python3 verify942.py --exact    # also recounts g(n) exactly for the k = 14 and k = 15 rows (about 2 s)
python3 verify942.py --self-test
```

`verify942.py` uses only Python integers and nothing from `src/`. For each pair it checks a ≥ 1, b ≥ 2,
n² < a²b³ < (n+1)², that m = a²b³ is powerful (r = ab gives r² | m | r³, so every prime of m has exponent ≥ 2), and
that the m are pairwise distinct and at least k in number. The exact count uses a split at C = n^0.4: for squarefree
b ≤ C it takes the largest a with a²b³ < (n+1)²; for b > C it loops over a < (n+1)/C^(3/2) and tests the single
possible b, then checks squarefreeness by trial division. The self-test rejects seven corrupted rows (k too large,
duplicate pair, a+1, n±1, b = 1, the same m written as (a/8, 4b)). It reproduces A119242(7..12) and agrees with brute
force for all n < 3000. We also recounted both exact rows with splits at n^0.37 and n^0.43, and with a separate
development script, and always got 14 and 15.

## Scope

* These are upper bounds. We do not claim that 254,901,878,212,389 is the least n with g(n) = 14, or anything for
  n between 3.16·10^13 and our values. The search covers only n where all of a fixed set of small b give a powerful
  number. That is a small part of all n with many powerful numbers.
* Rows k ≥ 16 are lower bounds g(n) ≥ k only (no exact count).
* Nothing here bears on the (log n)^c question.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the method, wrote the
code, ran the searches and checks, and wrote this text. No human mathematician has reviewed it.

## License

MIT, see `LICENSE`.

## Independent review (added 29 Dec 2026)

A separate Claude referee subagent wrote its own exact counter and found the following:

- The k = 16, 17 and 18 rows are also exact, so they bound A119242(16..18) as well. Read the earlier remark "rows k ≥ 16 are lower bounds only" as covering k ≥ 19.
- The `hits_exact_bmax` field in data/runs counts only b ≤ 3000. Exactly recounted:
  - n = 456,009,642,655,830 has g = 14, so 39 of our n < 4·10^16 have g ≥ 14;
  - n = 33,167,579,819,400,224 has g = 15, and its 15th pair is (10750412427, 21193).
