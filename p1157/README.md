# Erdős Problem #1157, a finite case: f₃(16; 7, 5) = 36

## Statement

Erdős Problem #1157 (Brown, Erdős and Sós 1973): for s, k, r ≥ 2 let 𝓕 be the
family of all r-uniform hypergraphs with k vertices and s edges; determine
ex_r(n, 𝓕). In Formal Conjectures this is
`Hypergraph.configurationExtremalNumber n r k s`, with
`ContainsSubgraph H m k := ∃ S, S.card = m ∧ k ≤ #{e ∈ H | e ⊆ S}` (file
`FormalConjectures/ErdosProblems/1157.lean`, tagged `research open` on main on
29 December 2026; no open pull request on it).

Write f₃(n; k, s) for the largest number of triples on n points such that no
k points contain s or more of them. Then ex₃(n, 𝓕) = f₃(n; k, s) =
`configurationExtremalNumber n 3 k s`. This repository is about (k, s) = (7, 5):
no 7 points may contain 5 triples (the (k+2, k) problem of Brown, Erdős and Sós
with k = 5 triples; the limit of f₃(n; 7, 5)/n² is 1/5 by Glock, Kim, Lichev,
Pikhurko and Sun, arXiv:2403.04474, which gives no small exact values).

## Prior state (erdosproblemaday.com)

- [e6aqxe](https://erdosproblemaday.com/submission/e6aqxe) (backlands420,
  VERIFIED): f₃(n; 7, 5) = 6, 9, 12, 15, 17, 20, 25 for n = 8..14, with the
  number of extremal systems up to isomorphism for n ≤ 14
  (backlands420/erdos-1157-small-values, commit 10b8c79), and f₃(15; 7, 5) ≤ 30.
- [3xjbh9](https://erdosproblemaday.com/submission/3xjbh9) (Nicolas Fernando
  Martini), [f57x6w](https://erdosproblemaday.com/submission/f57x6w) (Aleznox)
  and [k4n7h3](https://erdosproblemaday.com/submission/k4n7h3) (VERIFIED):
  f₃(15; 7, 5) = 30.
- [ki18ao](https://erdosproblemaday.com/submission/ki18ao) (David Balsa,
  VERIFIED 28 December 2026): f₃(16; 7, 5) ≥ 35 by a 35-triple example. The
  review records the state as **35 ≤ f₃(16; 7, 5) ≤ 36**, the upper end being
  the averaging bound ⌊16 · 30 / 13⌋ = 36.

## Result

**f₃(16; 7, 5) = 36**, and the extremal system is unique up to isomorphism.

1. *Lower bound, by an explicit system* (`data/extremal_16_36.txt`, points
   0..f in hex):

   ```
   049 056 07c 08a 0be 0df 145 16a 17e 18f 19b 1cd 247 25d 26e 28c 29a 2bf
   348 35b 36d 37a 39c 3ef 4af 4bd 4ce 578 59f 5ae 67b 689 6cf 79d 8de abc
   ```

   36 triples on 16 points; every 7 points contain at most 4 of them (all
   11,440 7-sets checked). It is a partial Steiner triple system (two triples
   share at most one point): points 0, 1, 2, 3 lie in 6 triples and the others
   in 7; the 12 pairs in no triple are the 6 pairs inside {0, 1, 2, 3} and the
   perfect matching 46, 5c, 7f, 8b, 9e, ad on the other points. Every 4, 5, 6
   points contain at most 1, 2, 3 triples, so it is also 5-sparse (no j
   triples on j + 2 points for j = 2..5). Adding any triple creates 5 triples
   on 7 points.
2. *Upper bound, known*: each triple of a system on 16 points survives in 13 of
   the 16 one-point deletions, each of which has at most f₃(15; 7, 5) = 30
   triples, so 13m ≤ 480 and m ≤ 36. So f₃(16; 7, 5) = 36: the lower bound 35 of
   ki18ao is improved by one and the value is settled.
3. *Uniqueness and counts, by exhaustive search*, up to isomorphism:

   | points | triples | (7,5)-good systems |
   |---|---|---|
   | 16 | 36 | 1 (the system above) |
   | 16 | 35 | 1,597 |
   | 15 | 30 | 90 (all extremal systems for f₃(15; 7, 5) = 30) |
   | 15 | 29 | 6,207 |
   | 14 | 25 | 1 (as in e6aqxe) |
   | 14 | 24 | 18,627 |

   `data/n16_m35.txt` and `data/n15_m30.txt` list the 1,597 and the 90 systems.

## Method

The lower bound needs only the check in `verify.py --witness`. The rest is the
search.

**Reduction (minimum-degree ladder).** If H is (7,5)-good on n points with
m triples, a point w of minimum degree lies in at most ⌊3m/n⌋ triples, and
H − w is (7,5)-good on n − 1 points with at least m − ⌊3m/n⌋ triples. Since
m − ⌊3m/n⌋ does not decrease with m, every good system on 16 points with at
least 35 triples comes from a good system on 15 points with at least 29, and so
on down, with T(16) = 35, T(n−1) = T(n) − ⌊3T(n)/n⌋:

  T(3..16) = 1, 1, 2, 3, 4, 5, 7, 9, 12, 15, 19, 24, 29, 35.

(For n < 7 "good" means at most 4 triples, which is hereditary in the same
way.) Level n is built from level n − 1 by adding a point v with d triples in
every way that keeps the system good and gives v degree at most the new degree
of every old point; only 7-sets through v need checking. A point whose degree is
below d needs new pairs at it; the search cuts branches in which the remaining
pairs cannot give every such point degree d, which loses no solution.

**Two programs with different isomorph rejection.**

- `src/gen.c`: canonical form of every child by nauty (incidence graph of
  points and triples, two colour cells) and one global hash table per level.
  Goodness is tracked with a counter for every 7-set of points.
- `src/gen2.c`, written separately: McKay's canonical deletion. A child is kept
  only if its new point lies in the automorphism orbit of the canonically first
  point of minimum degree, so each class is produced from one parent class only;
  copies from one parent are removed in a table cleared for every parent.
  Goodness is tested on the 6-sets of old points (parent triples inside a
  6-set from incidence bitmasks), with its own pair arrangement and cuts.

A class produced from two parents, or missed, would change the counts of one
program and not of the other. The two give the same counts at every level
(`logs/gen.log`, `logs/gen2.log`), and `compare_levels.py` finds their class
lists identical as sets at every level n = 3..16. Both reproduce the published
values f₃(n; 7, 5) for n ≤ 15 and the published numbers of extremal systems for
n = 7..14 (38, 43, 3, 1, 1, 31, 4978, 1).

**SAT check of the uniqueness (independent of both extension routines).** In a
good system on 16 points with 36 triples every point has degree at least
36 − 30 = 6, and the degrees sum to 108 < 16 · 7, so some point has degree
exactly 6 and deleting it leaves one of the 90 systems of `data/n15_m30.txt`.
`verify.py --sat-unique` takes each of the 90, lets CaDiCaL (python-sat; the
cardinality encoding is written from the definition: every 6 old points carry at
most 4 old triples plus new link pairs) enumerate every way to add a 16th point
in at least 6 triples, rebuilds each solution, checks it from the definition and
tests it for isomorphism with the witness. There are 2 solutions in all over
the 90 systems, and both give a system isomorphic to the witness
(`logs/sat_unique.log`, about 70 CPU seconds).

## How to check

```
python3 verify.py --witness data/extremal_16_36.txt   # lower bound, stdlib, < 1 s
python3 verify.py --bound                              # the averaging step
python3 verify.py --describe data/extremal_16_36.txt   # degrees, leave, k-set maxima
python3 verify.py --self-test                          # negative controls
python3 verify.py --sat-unique data/n15_m30.txt --ref data/extremal_16_36.txt   # python-sat
QUICK=1 sh run_all.sh                                  # all checks above plus the listed systems, ~3 min
sh run_all.sh                                          # everything, including both searches
```

`run_all.sh` builds both programs (C compiler and nauty), reruns the published
check f₃(15; 7, 5) ≤ 30 with both, runs both searches (about 10 to 13 CPU
minutes each on our machine), compares the class lists level by level, checks
the listed systems and runs the SAT step and the negative controls. With
`QUICK=1` it skips the two searches.

The self-test must: accept the witness; reject the witness plus one triple,
a repeated triple, five triples on seven points, a wrong stated count, and the
witness minus a triple when maximality is asked; recognise a relabelled copy as
isomorphic and a changed system as not; find exactly one way to put back a
deleted degree-6 point and none with 7 triples; and, on 7 old points with no
triples, find a new point with 5 link pairs but not with 6 (an elementary
bound).

## Scope

One finite value of ex₃(n, 𝓕), for one (k, s). Nothing about the asymptotic
question, other (k, s), or r ≥ 4. The value itself rests on the witness (checked
from the definition) and on f₃(15; 7, 5) = 30 (verified on the site; our search
reproduces it). Uniqueness and the counts rest on the exhaustive search; there
is no formal proof. We did not search the design-theory literature on sparse
partial Steiner triple systems exhaustively; a 36-triple 5-sparse partial
system on 16 points may appear there, which would give the lower bound but not
the value of f₃(16; 7, 5) or the uniqueness.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude
Code) chose the case, wrote all code, ran it and wrote the text. No human
mathematician has checked it. Prior values are credited above; no code from
other repositories was run and no data from them is included.

## License

MIT, see `LICENSE`.
