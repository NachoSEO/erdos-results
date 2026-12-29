# Erdős Problem #1157, finite cases: f₃(17; 7, 5) = 41 and 48 ≤ f₃(18; 7, 5) ≤ 49

## Statement

Erdős Problem #1157 (Brown, Erdős and Sós 1973): for s, k, r ≥ 2 let 𝓕 be the
family of all r-uniform hypergraphs with k vertices and s edges; determine
ex_r(n, 𝓕). In Formal Conjectures this is
`Hypergraph.configurationExtremalNumber n r k s`, with
`ContainsSubgraph H m k := ∃ S, S.card = m ∧ k ≤ #{e ∈ H | e ⊆ S}` (file
`FormalConjectures/ErdosProblems/1157.lean`; `erdos_1157` is tagged
`research open` on main on 29 December 2026, and no pull request on it is
open).

Write f₃(n; k, s) for the largest number of triples on n points such that no
k points contain s or more of them, so ex₃(n, 𝓕) = f₃(n; k, s) =
`configurationExtremalNumber n 3 k s`. A system is *good* if no 7 points
contain 5 of its triples. This repository is about (k, s) = (7, 5), the
(k+2, k) problem of Brown, Erdős and Sós with k = 5. Its asymptotics are known
(f₃(n; 7, 5)/n² → 1/5, Glock, Kim, Lichev, Pikhurko and Sun,
arXiv:2403.04474); small exact values are not given there.

## Prior state

- [e6aqxe](https://erdosproblemaday.com/submission/e6aqxe) (backlands420,
  VERIFIED): f₃(n; 7, 5) = 6, 9, 12, 15, 17, 20, 25 for n = 8..14.
- [3xjbh9](https://erdosproblemaday.com/submission/3xjbh9),
  [f57x6w](https://erdosproblemaday.com/submission/f57x6w),
  [k4n7h3](https://erdosproblemaday.com/submission/k4n7h3) (N. F. Martini,
  Aleznox; k4n7h3 VERIFIED): f₃(15; 7, 5) = 30.
- [ki18ao](https://erdosproblemaday.com/submission/ki18ao) (David Balsa,
  VERIFIED 28 December 2026): f₃(16; 7, 5) ≥ 35, so 35..36.
- Our submission of 29 December 2026 (Nacho Mascort, repository
  NachoSEO/erdos-results, folder `p1157`, commit 4282108; under review when
  this was written): **f₃(16; 7, 5) = 36**, with a unique extremal system, and
  the list of all 1,598 good systems on 16 points with at least 35 triples,
  produced identically by two separately written programs.
- n = 17: no value or bound was published that we could find. The averaging
  bound from f₃(16; 7, 5) = 36 gives f₃(17; 7, 5) ≤ ⌊17 · 36 / 14⌋ = 43.

## Result

1. **f₃(17; 7, 5) = 41.**

   *Lower bound*, by this system on points 0..g (`data/witness_17.txt`;
   characters 0-9, a-g stand for points 0..16):

   ```
   01b 036 045 07g 089 0af 0de 123 15f 178 19e 1ac 1dg 24d 26e 27c 28f 29b 2ag 35c 379
   38d 3ab 3eg 46g 47f 48a 49c 4be 56a 57d 58e 59g 67b 69f 6cd 7ae 8bc 9ad bdf cef
   ```

   41 distinct triples; every one of the C(17, 7) = 19,448 7-point sets
   contains at most 4 of them, and adding any triple breaks this. It is a
   partial Steiner triple system (two triples share at most one point); point
   g has degree 6, points 7, 9, a, d, e have degree 8 and the other eleven
   degree 7; the 13 pairs in no triple are 02 0c 14 16 25 34 3f 5b 68 8g bg cg
   fg. Every 4, 5, 6 points contain at most 1, 2, 3 triples, so it is also
   5-sparse.

   *Upper bound.* Suppose H is good on 17 points with 42 triples. Its degrees
   sum to 126 < 17 · 8, so some point w has degree at most 7, and H − w is good
   on 16 points with at least 35 triples: it is isomorphic to one of the 1,598
   systems G of `data/n16_ge35.txt`, and H is G plus one point whose link has
   at least 42 − |G| pairs. No G has such an extension (three separate checks
   below). So f₃(17; 7, 5) ≤ 41. This also excludes more than 42 triples,
   since a good system stays good when triples are removed.

2. **Extremal systems with a point of degree 6.** Up to isomorphism there are
   exactly 384 good systems on 17 points with 41 triples and minimum degree 6
   (`data/n17_m41_mindeg6.txt`; 7 of them are partial Steiner triple
   systems). Minimum degree 5 or less is impossible: deleting such a point would
   leave the unique 36-triple system on 16 points, whose largest possible link
   has 4 pairs. The extremal systems of minimum degree 7, if any, are not
   enumerated here (they need every good 16-point system with 34 triples).

3. **48 ≤ f₃(18; 7, 5) ≤ 49.** The lower bound is the 48-triple system of
   `data/witness_18.txt` (points 0..h), which extends one of the 384 by a point
   of degree 7; checked over all C(18, 7) = 31,824 7-sets. Among the 384, SAT
   finds two such extensions and `gen` one class; all three are isomorphic. The upper bound is
   averaging: ⌊18 · 41 / 15⌋ = 49. Moreover, a good 49-triple system on 18
   points has a point of degree at most 8 whose deletion leaves an extremal
   41-triple system on 17 points; none of the 384 above takes a point of
   degree 8 (SAT and gen), so f₃(18; 7, 5) = 49 would need an extremal
   17-point system of minimum degree 7. This case is left open.

## Method

**Minimum-degree ladder.** If H is good on n points with m triples, a point of
minimum degree lies in at most ⌊3m/n⌋ triples, and deleting it leaves a good
system on n − 1 points with at least m − ⌊3m/n⌋ triples. The list of all good
16-point systems with at least 35 triples comes from the ladder
T(3..16) = 1, 1, 2, 3, 4, 5, 7, 9, 12, 15, 19, 24, 29, 35, run by two separately
written programs (`src/gen.c`: nauty canonical form of every child and a global
hash table per level; `src/gen2.c`: McKay's canonical deletion with a table per
parent). Their class lists are identical at every level (logs of the earlier
run in our `p1157` folder; `FULL=1 sh run_all.sh` reruns it here). Both
programs reproduce the published f₃(n; 7, 5) for n ≤ 15 and the published
numbers of extremal systems for n = 7..14.

**The step from 16 to 17 points, three ways.**

- `gen` and `gen2`, restarted from the stored level-16 list (environment
  variables `START`, `STARTN`; added for this repository, the extension code is
  unchanged): no class with 42 triples; 384 classes with 41, identical as sets
  in the two programs. As a control, the same restart from the stored level-15
  list rebuilds the level-16 list exactly.
- SAT, independent of both programs' extension code (`verify.py
  --sat-extend`): for each of the 1,598 systems G, Minicard (python-sat, native
  cardinality constraints) is asked for a set of pairs {a, b} of old points
  such that adding all triples {a, b, v} keeps the system good: for every 6-set
  Y of old points, (old triples inside Y) + (chosen pairs inside Y) ≤ 4; 7-sets
  without v do not change. The number of pairs must be at least 42 − |G|: no
  solution for any G. With 41 − |G|: 609 solutions, all from 35-triple systems.
  Each is rebuilt and checked from the definition, and our own
  isomorphism test (individualisation and refinement, no nauty) maps them onto
  the 384 classes, every class being reached. `gen` also reports 609 extensions
  tried at this level.
- The same SAT check over the 384 classes with at least 8 new pairs (n = 18,
  49 triples) has no solution, and `gen` restarted from the 384 finds no
  18-point class with 49 triples. (`gen2` is limited to 17 points.)

## How to check

```
python3 verify.py --witness data/witness_17.txt --n 17   # lower bound 41, stdlib, < 1 s
python3 verify.py --witness data/witness_18.txt --n 18   # lower bound 48 at n = 18
python3 verify.py --bound                                # averaging and minimum-degree steps
python3 verify.py --self-test                            # negative controls
python3 verify.py --sat-extend data/n16_ge35.txt --total 42      # python-sat; no solution
python3 verify.py --sat-extend data/n16_ge35.txt --total 41 --ref data/n17_m41_mindeg6.txt
python3 verify.py --sat-extend data/n17_m41_mindeg6.txt --n-old 17 --total 49
sh run_all.sh          # all of the above, the stored lists, and both C programs (a few minutes)
FULL=1 sh run_all.sh   # also regenerates the 16-point list from 3 points with both programs
```

`logs/run_all_quick.log` is our run of `sh run_all.sh`.

The self-test must: accept the 17-point witness; reject it plus one triple, a
repeated triple, a point out of range, five triples on seven points, a wrong
stated count, and the witness minus a triple when maximality is asked; find a
relabelled copy isomorphic and a changed system not; recover, by SAT, the link
of the witness's degree-6 point after deleting it; agree with a brute-force
search over all pair sets on a small case (9 old points); and, over 7 old
points and no triples, allow 5 link pairs but not 6 (an elementary bound).

## Scope

Finite values for one (k, s). Nothing about the asymptotic question, other
(k, s), or r ≥ 4. The lower bounds rest only on the witnesses, checked from the
definition. The upper bound f₃(17; 7, 5) ≤ 41 rests on the completeness of the
list of 1,598 systems on 16 points, which comes from an exhaustive computer
search (two programs, identical outputs); the last step is checked three ways.
There is no formal proof. Demirkale, Donovan and Grannell (arXiv:1708.07646)
enumerate the maximum partial triple systems on 17 points (44 triples); that is
a different question, and our value shows none of them is good.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude
Code) chose the case, wrote all code, ran it and wrote the text. No human
mathematician has checked it. Prior values are credited above. No code from
other repositories was run and no data from them is included; the data files
are outputs of our own programs.

## License

MIT, see `LICENSE`.
