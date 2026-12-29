# Erdős #688: L(n) = 5 for every 301 ≤ n ≤ 522

A finite, computer-checked extension of the exact table of L(n) for
[Erdős Problem #688](https://erdosproblemaday.com/problem/688). It says nothing about whether
ε_n → 0, which is what the problem asks.

## Statement

ε_n is the largest exponent such that one residue class a_p can be chosen for each prime
n^{ε_n} < p ≤ n so that every integer in [1, n] lies in at least one of the chosen classes.
Estimate ε_n.

As in the site's working report ([/report/688](https://erdosproblemaday.com/report/688)) and
all reviewed submissions, write L(n) for the largest prime q such that the primes in [q, n],
one class each, cover {1, …, n}. Then ε_n = log L(n) / log n, read as a supremum: with
L(n) = 5, every exponent below log 5 / log n works and log 5 / log n itself does not.

Formal Conjectures (`FormalConjectures/ErdosProblems/688.lean`, main, checked 29 Dec 2026) tags
the main statement `research open`, and no open pull request there mentions 688.

## Prior state (all VERIFIED on erdosproblemaday.com)

| Range | Values | Source |
|---|---|---|
| 11 ≤ n ≤ 70 | exact table | site working report, 27 Jul 2026 |
| 71 ≤ n ≤ 162 | L(n) = 3 | backlands420, [e2ytdw](https://erdosproblemaday.com/submission/e2ytdw) |
| 11 ≤ n ≤ 179 | exact | Fernando Moreno Ruiz, [vjsrpz](https://erdosproblemaday.com/submission/vjsrpz) |
| 180 ≤ n ≤ 229 | L(n) = 3; also L(251) = 5 | David Balsa, [5g2wo9](https://erdosproblemaday.com/submission/5g2wo9) |
| 241 ≤ n ≤ 247 | L(n) = 5; L(n) ≥ 7 at n = 2477, … | N. F. Martini, [dxv5z2](https://erdosproblemaday.com/submission/dxv5z2) |
| 230 ≤ n ≤ 300 | L(n) = 3 for 230–238, L(n) = 5 for 239–300 | Juan Beltran, [33p8j8](https://erdosproblemaday.com/submission/33p8j8) |
| n = 887, 2477 | L(887) ≥ 7, L(2477) ≥ 11 (Lean) | Iban Ameztoy, [0wue9a](https://erdosproblemaday.com/submission/0wue9a) |
| 233 ≤ n ≤ 238 | L(n) = 3 (repeats 33p8j8) | David Balsa, [st0ro2](https://erdosproblemaday.com/submission/st0ro2) |

So before this package the exact table ended at n = 300, and the first n with L(n) ≥ 7 was
known to lie in [301, 887].

## Result

**Theorem (computer-assisted).** L(n) = 5, hence ε_n = log 5 / log n, for every integer n with
301 ≤ n ≤ 522 (222 values).

It follows from two families of certificates:

1. **Exclusions (L(n) < 7).** For each of the 37 primes p with 293 ≤ p ≤ 521, the primes in
   [7, p] cannot cover {1, …, p}. By restriction (Lemma A below) this holds for every n from p
   up to the next prime minus one, so for every 293 ≤ n ≤ 522.
2. **Coverings (L(n) ≥ 5).** For each of the same 37 primes P, an explicit choice of one class
   for every prime in [5, P] covers {1, …, P⁺ − 1}, where P⁺ is the next prime. It restricts to
   every n in [P, P⁺ − 1].

Together with 33p8j8 this gives L(n) = 5 for all 239 ≤ n ≤ 522, and with the earlier rows
no n ≤ 522 has L(n) ≥ 7 (L is undefined at n ∈ {1, 2, 4, 6, 10}, where no covering exists). **So the least n with L(n) ≥ 7 lies in [523, 887]** (the upper end
is Ameztoy's covering at 887).

The per-n table, with the exclusion and covering used for each n, is
[`data/table_L_301_522.txt`](data/table_L_301_522.txt).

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
mirror (Lemma C) lets one residue stand for the pair {a, (n + 1 − a) mod 7}.

- For 293 ≤ p ≤ 443: depth 1, branching on 7 with all 7 residues; 7 leaves each.
- For p = 449: mirror root (4 residues of 7), one child branched on 11; 14 leaves.
- For 457 ≤ p ≤ 521: mirror root, each of the 4 children branched on 11; 44 leaves each.

There are 673 leaves in all. Weights are integers up to 3737. A single leaf (no branching)
already fails by n = 293 (33p8j8 reports that branching is needed from n = 281), where the plain LP relaxation becomes feasible, depth 1 fails from n = 449, and depth
2 fails at n = 523. That is why the table stops at 522.

The weights come from the linear program max 1 − Σ_p t_p subject to Σ_x w(x) = 1 and
(class weight) ≤ t_p, solved in floating point with OR-Tools GLOP. They are then scaled and
rounded to integers, and the leaf inequality is checked again in exact integer arithmetic. Only
the integers are stored; floating point plays no part in the proof.

**Coverings.** A local search (`search/cover_ls.c`): a greedy start, then tabu moves that put a
prime's class on an uncovered point. For n ≥ 460 the search starts from the previous covering
(translation invariance: classes a_p cover [1, m] if and only if classes a_p + s cover
[1 + s, m + s]). The coverings are checked point by point.

## How to check

Python 3.9 or later, standard library only:

```sh
python3 verify.py --self-test     # all 37 trees and 37 coverings, the deduction, 9 negative controls
python3 verify2.py                # second checker, written separately (different algorithms)
python3 verify.py --table         # also prints, for each n, the certificate and covering used
```

Both checkers generate the primes themselves and use exact integers. `verify.py` walks each tree
recursively. It requires every residue of the branching prime to be excluded, directly or (at the
root only) through its mirror. It rejects weights on points already covered on the path, and it
recomputes every leaf inequality. `verify2.py` flattens each tree into leaf paths, checks
completeness by residue sets, and evaluates the leaves by array slicing. Each takes seconds.

The negative controls in `verify.py --self-test`: drop a root child; claim the mirror with too few
residues; inflate one leaf weight; put weight on a covered point; relabel an exclusion as q = 5;
drop a grandchild in the deepest tree (n = 521); change the class of 5 in a covering; add the
prime 3 to a covering; claim a covering for one more point. All nine are rejected.

Optional method cross-check (needs `ortools`): `python3 tests/brute_cross_check.py 11 42` and
`python3 tests/brute_cross_check.py 43 44`. They decide coverability by exhaustive search for
every prime cutoff q ≤ 7. They also run the certificate generator on the same instances and check
its output with `verify.check_tree`. 100 non-coverable instances are closed by accepted
certificates, and no certificate is ever accepted on a coverable instance. The exhaustive search
gives L(n) = 2 for 11 ≤ n ≤ 42 and L(43) = L(44) = 3, in agreement with the site's report (first
cutoff 3 at n = 43).

## Reproducing the search (not needed for the proof)

```sh
pip install ortools==9.15.6755
cd search
SKIP_ROOT=1 USE_MIRROR=1 python3 gen_certs.py 7 2 out.json 449 457 461 463 467 479 487 491 499 503 509 521
cc -O2 -o cover_ls cover_ls.c
python3 run_covers.py ./cover_ls 5 covers.json 293 307 311 ...        # greedy-start runs
python3 run_covers_shift.py ./cover_ls 5 covers.json 457 461 ...       # shifted-seed runs
```

The depth-1 file `certs_q7_depth1.json` came from an earlier revision of `gen_certs.py`. That
revision solved the same LP and rounded the same way, but built a fresh model for each node and
did not use the mirror. Its output was then converted to the current format, with explicit residue
lists. `SKIP_ROOT=1 USE_MIRROR=0 python3 gen_certs.py 7 1 …` gives trees of the same shape, though
the weights may differ. The LP work took about 30 minutes on one core of a shared machine.

## Files

- `data/certs_q7_depth1.json`, `data/certs_q7_depth2.json`: the 37 exclusion trees. Format: a node
  is `{"branch": p, "residues": [...], "mirror": bool, "children": [...]}` or
  `{"leaf": {"x": w, ...}, "slack": s}`. `slack` is informational only; the checkers recompute it.
- `data/covers_q5.json`: the 37 coverings `{"n": m, "q": 5, "max_prime": P, "residues": {"p": a}}`.
- `data/table_L_301_522.txt`: the per-n deduction.
- `verify.py`, `verify2.py`: checkers. `tests/brute_cross_check.py`: small-case method check.
- `search/`: the search code, which the proof does not depend on.
- `SHA256SUMS`: hashes of the data and code.

## Scope

- This is a finite table: 222 exact values beyond the previous end at 300. The asymptotic
  question (ε_n → 0, or bounds on ε_n) is untouched.
- The exclusions rest on Lemma D at 673 leaves and on the tree structure, both re-checked by two
  independent checkers. There is no formal (Lean) proof.
- Not claimed: anything about 523 ≤ n ≤ 886. The first n with L(n) ≥ 7 is somewhere in [523, 887].

## Independent review

Before submission, a separate Claude referee subagent checked the claim adversarially. It used a checker written from scratch, without reading verify.py or verify2.py, and redid the deduction for every n.
- **Certificates:** all 37 exclusion trees (673 leaves) and all 37 coverings pass.
- **Tampering:** its checker rejects 12 tampered variants.
- **Small n:** an exhaustive C search from the Formal Conjectures definition agrees with the site's report table for n ≤ 54.
- **Literature:** it found no exact value above 300 in the sources it searched.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the
search, the certificate format, both checkers and the tests, ran them, and wrote this text. No
human has checked the mathematics. The prior values quoted above are other people's; no code or
data from their repositories was used.

## License

MIT, see [LICENSE](LICENSE).
