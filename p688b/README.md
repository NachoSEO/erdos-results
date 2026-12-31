# Erdős #688: L(n) = 5 for every 523 ≤ n ≤ 646

A finite, computer-checked extension of the exact table of L(n) for
[Erdős Problem #688](https://erdosproblemaday.com/problem/688). It continues our earlier row
[kcyjuh](https://erdosproblemaday.com/submission/kcyjuh) (L(n) = 5 for 301 ≤ n ≤ 522, VERIFIED), past the point
n = 523 where its depth-2 exclusion trees stopped closing. It says nothing about whether ε_n → 0, which is what the problem asks.

## Statement

ε_n is the largest exponent such that one residue class a_p can be chosen for each prime
n^{ε_n} < p ≤ n so that every integer in [1, n] lies in at least one of the chosen classes.
Estimate ε_n.

As in the site's working report ([/report/688](https://erdosproblemaday.com/report/688)) and
all reviewed submissions, write L(n) for the largest prime q such that the primes in [q, n],
one class each, cover {1, …, n}. Then ε_n = log L(n) / log n, read as a supremum: with
L(n) = 5, every exponent below log 5 / log n works and log 5 / log n itself does not.

Formal Conjectures (`FormalConjectures/ErdosProblems/688.lean`, main) tags the main statement `research open`.

## Prior state (all VERIFIED on erdosproblemaday.com)

| Range | Values | Source |
|---|---|---|
| 11 ≤ n ≤ 70 | exact table | site working report, 27 Jul 2026 |
| 71 ≤ n ≤ 162 | L(n) = 3 | backlands420, [e2ytdw](https://erdosproblemaday.com/submission/e2ytdw) |
| 11 ≤ n ≤ 179 | exact | Fernando Moreno Ruiz, [vjsrpz](https://erdosproblemaday.com/submission/vjsrpz) |
| 180 ≤ n ≤ 229 | L(n) = 3; also L(251) = 5 | David Balsa, [5g2wo9](https://erdosproblemaday.com/submission/5g2wo9) |
| 241 ≤ n ≤ 247 | L(n) = 5; L(n) ≥ 7 at eight n from 2477 to 3200 | N. F. Martini, [dxv5z2](https://erdosproblemaday.com/submission/dxv5z2) |
| 230 ≤ n ≤ 300 | L(n) = 3 for 230–238, L(n) = 5 for 239–300 | Juan Beltran, [33p8j8](https://erdosproblemaday.com/submission/33p8j8) |
| n = 887, 2477 | L(887) ≥ 7, L(2477) ≥ 11 (Lean) | Iban Ameztoy, [0wue9a](https://erdosproblemaday.com/submission/0wue9a) |
| 233 ≤ n ≤ 238 | L(n) = 3 (repeats 33p8j8) | David Balsa, [st0ro2](https://erdosproblemaday.com/submission/st0ro2) |
| 301 ≤ n ≤ 522 | L(n) = 5 | Nacho Mascort, [kcyjuh](https://erdosproblemaday.com/submission/kcyjuh) |

So before this package the exact table ended at n = 522 (the covering for 522 in kcyjuh also
covers {1..523}, so L(523) ≥ 5 was known, but not the exclusion), and the first n with L(n) ≥ 7
was known to lie in [523, 887].

## Result

**Theorem (computer-assisted).** For every integer n with 523 ≤ n ≤ 646 (124 values),
L(n) = 5, that is, ε_n = log 5 / log n.

- (a) Exclusions. For each of the 19 primes p with 523 ≤ p ≤ 643, the primes in [7, p]
  cannot cover {1, …, p}. No new prime appears before the next prime, so by Lemma A this holds
  for every 523 ≤ n ≤ 646. With Lemma B, L(n) ≤ 5.
- (b) Coverings. For each of the same 19 primes P, an explicit class for every prime in [5, P]
  covers {1, …, P⁺ − 1}, where P⁺ is the next prime. With Lemma A, L(n) ≥ 5 for all n in [P, P⁺ − 1].

With kcyjuh (301–522) and Beltran's 33p8j8 (239–300), L(n) = 5 for all 239 ≤ n ≤ 646. With the
earlier rows, no n ≤ 646 has L(n) ≥ 7, so the least n with L(n) ≥ 7 lies in [647, 887].

## Method

**Lemmas** (stated and used in `verify.py`).

- A (restriction). If n ≤ m and no prime lies in (n, m], a covering of {1..m} by the primes in
  [q, m] is a covering of {1..n} by the primes in [q, n].
- B (monotone in q). If the primes in [q, n] cover {1..n}, so do the primes in [q', n] for q' ≤ q.
  So "the primes in [7, n] do not cover" gives L(n) ≤ 5.
- C (mirror). If (a_p) covers {1..n}, so does ((n + 1 − a_p) mod p), because x ↦ n + 1 − x
  permutes {1..n} and maps the class a_p to the class n + 1 − a_p.
- D (weights). If integers w(x) ≥ 0 on a set U of points and a set R of primes satisfy
  Σ_{p∈R} max_a Σ_{x∈U, x≡a (p)} w(x) < Σ_{x∈U} w(x), then no choice of one class per prime in R
  covers U: a covering would give Σ_x w(x) ≤ Σ_p (weight of the chosen class).

**Exclusion trees.** A certificate for (n, q = 7) is a tree. An internal node fixes the class
of the smallest prime not yet fixed, with one child per residue. A leaf carries integer weights
on the points not yet covered, satisfying Lemma D for the primes not yet fixed. At the root the
mirror (Lemma C) lets one residue stand for the pair {a, (n + 1 − a) mod 7}, so the root has 4 children.
The generator tries Lemma D at every node first and branches only where it fails, so the depth varies
inside a tree. For 619 ≤ p ≤ 643, to use several cores per prime, the tree was built as its 4 × 11 subtrees below (a_7, a_11), run in parallel and then joined under the root (search/gen_sub.py, search/assemble.py), with a depth limit of 6 or 7. There the nodes at depth 1 branch on 11 without trying Lemma D first, which still gives a valid tree.

By prime: maximum depth 3 for 10 primes from 523 to 593 (188 to 572 leaves); maximum depth 4 for 599, 601, 607 (620 to 2092 leaves); maximum depth 5 for 613, 617, 631 (2628 to 7304 leaves); maximum depth 6 for 619, 641 (7058 to 7864 leaves); maximum depth 7 for 643 (12888 leaves). In all there are 51,828 leaves, with integer weights up to 355,846.
The table stops at 646 because we stopped the run there, with the tree for 647 unfinished. The tree for 643 alone took about an hour on 6 cores. The method is also near its limit. At 661 the subtree (a_7, a_11) = (5, 10) does not close even at depth 7, and at 673 the subtree (0, 0) does not close at depth 6. Going much further needs a stronger leaf bound or a better branching rule, not only more time.

The weights come from the linear program max 1 − Σ_p t_p subject to Σ_x w(x) = 1 and
(class weight) ≤ t_p, solved in floating point with OR-Tools GLOP. They are then scaled and
rounded to integers, and the leaf inequality is checked again in exact integer arithmetic. Only
the integers are stored; floating point plays no part in the proof.

**Coverings.** A local search (`search/cover_ls.c`): a greedy start, then tabu moves that put a
prime's class on an uncovered point. From n = 569 on, each search starts from the previous covering
(the classes a_p cover [1, m] if and only if the classes a_p + s cover [1 + s, m + s]); every one was found
at shift 0. The coverings are checked point by point.

## How to check

Python 3.9 or later, standard library only:

```sh
python3 verify.py --self-test     # every tree and covering, the deduction, 9 negative controls
python3 verify2.py                # second checker, written separately (different algorithms)
python3 verify.py --table         # also prints, for each n, the certificate and covering used
```

Both checkers generate the primes themselves and use exact integers. `verify.py` walks each tree
recursively. It requires every residue of the branching prime to be excluded, directly or (at the
root only) through its mirror. It rejects weights on points already covered on the path, and it
recomputes every leaf inequality. `verify2.py` flattens each tree into leaf paths, checks
completeness by residue sets, and evaluates the leaves by array slicing.

The negative controls in `verify.py --self-test`: drop a root child; claim the mirror with too few
residues; inflate one leaf weight; put weight on a covered point; relabel an exclusion as q = 5;
drop a grandchild in the tree for the largest prime; change the class of 5 in a covering; add the
prime 3 to a covering; claim a covering for one more point. All nine are rejected. Each control
corrupts a copy of one certificate and re-checks only that copy. The untouched certificates keep the
result of the base run.

On our machine (shared, heavily loaded) verify.py --self-test took about 3 min and verify2.py about 2.5 min.

Optional method cross-check (needs `ortools`): `python3 tests/brute_cross_check.py 11 42` and
`python3 tests/brute_cross_check.py 43 44`. They decide coverability by exhaustive search for
every prime cutoff q ≤ 7, run the certificate generator on the same instances and check its output
with `verify.check_tree`. Rerun on 31 Dec with this package's code: 96 + 4 non-coverable instances get
accepted certificates, none is accepted on a coverable instance, and L(n) = 2 for 11 ≤ n ≤ 42 and L(43) = L(44) = 3,
as in the site's report.

## Reproducing the search (not needed for the proof)

```sh
pip install ortools==9.15.6755
cd search
SKIP_ROOT=1 USE_MIRROR=1 python3 gen_certs.py 7 4 out.json 523 541 547 557 563 569 571 577 587 593 599 601 607
SKIP_ROOT=1 USE_MIRROR=1 PROGRESS=1 python3 gen_certs.py 7 5 out.json 613 617   # the primes that depth 4 does not close
# from 619 on: the 4 x 11 subtrees (a_7, a_11) separately, in parallel, then joined
for a7 in <root residues of n>; do for a11 in 0 1 ... 10; do python3 gen_sub.py N $a7 $a11 7 subs; done; done   # depth limit 6 or 7
python3 assemble.py N subs out.json
cc -O2 -o cover_ls cover_ls.c
python3 run_covers.py ./cover_ls 5 covers.json 523 541 547 557 563
python3 run_covers_shift.py ./cover_ls 5 covers.json 569 571 ...
```

## Files

- `data/certs_q7_nNNNN.json.gz`: the exclusion trees, one gzip-compressed JSON file per prime
  (gzip only to keep the repository small; both checkers read the files directly). Format: a node
  is `{"branch": p, "residues": [...], "mirror": bool, "children": [...]}` or
  `{"leaf": {"x": w, ...}, "slack": s}`. `slack` is informational only; the checkers recompute it.
- `data/covers_q5.json`: the coverings `{"n": m, "q": 5, "max_prime": P, "residues": {"p": a}}`.
- `data/table_L_523_646.txt`: the per-n deduction (output of `verify.py --table`).
- `verify.py`, `verify2.py`: checkers. `tests/brute_cross_check.py`: small-case method check.
- `search/`: the search code, which the proof does not depend on.
- `SHA256SUMS`: hashes of the data and code.

## Scope

A finite table: 124 new exact values. It does not address the asymptotic question
(ε_n → 0?), which Formal Conjectures tags `research open`. Correctness rests on Lemmas A–D, which are
short and stated in `verify.py`, and on two stdlib checkers. There is no Lean proof.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the
search, the certificate format, both checkers and the tests, ran them, and wrote this text. No
human has checked the mathematics. The prior values quoted above are other people's, except kcyjuh; no code or
data from their repositories was used.

## License

MIT, see [LICENSE](LICENSE).
