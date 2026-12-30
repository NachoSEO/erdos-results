# Erdős Problem #1189: m(k) >= c(k+3) for every k >= 31

An explicit lower bound for the least possible largest modulus of an irreducible covering set of
size k, valid for every k >= 31 and above the counting bound c(k) for 2535 values of k between 37
and 3613 (the tabulated range). **Partial result** on part (ii) of #1189 (Formal Conjectures
`erdos_1189.parts.ii`, research open): lower bounds only, no exact value.

## Statement

A finite set S of integers > 1 is a *covering set* if residues a_n mod n (n in S) can be chosen so
that every integer satisfies one of the congruences; it is *irreducible* if no proper subset is a
covering set (Formal Conjectures' `IsCoveringSet` and `IsIrreducibleCoveringSet`). Let

    m(k) = min { max S : S irreducible covering set, |S| = k }.

Part (ii) asks for the minimum and the maximum of max S. The maximum, 3·2^(k-3) for k >= 5, is
known (Woett's construction; `sharp_maximum` in jrusakie/erdos-1189).

**The reduced set and the counting bound** (notation of Juan Beltran's submission ndkju5). Call a
set T *stable* if for every prime p dividing an element of T, with p^e (e >= 1) the largest power of
p dividing an element of T, at least p elements of T are divisible by p^e. W(y) is obtained from
{2, ..., y} by repeatedly deleting, for a prime p that violates this, the elements divisible by
p^e. c(k) is the least y with y in W(y) and |W(y)| >= k; m(k) >= c(k).

## What was known

- Exact m(k) for k <= 27: jrusakie/erdos-1189 (submissions 92mdeh, ls5wt5); Lean to k = 25 in
  MK-523/erdos-sols; m(k) ~ k/(1 - log 2) (jrusakie, MK-523).
- **The excess tends to infinity (qualitative).** jrusakie's revision M1 (commit 4c80f3f, 26 Dec
  2026, linked from ls5wt5), paper/outer.tex, Lemma le:omit-small and Theorem th:rare: for each q
  there is b(q) such that every irreducible family with more than b labels misses at least q labels
  of [2, b], and hence h = |U°_{m(k)}| - k -> infinity; no explicit threshold is given.
  MK-523, 1189/SharpLimit.md (25 Dec 2026): D(k) = |P(m(k))| - k -> infinity for the obstruction
  set P(x) = {d <= x : p^a(p+1) <= x for every p^a | d}. Both pools coincide with W(x): we checked
  P(x) = W(x) for every 12 <= x <= 10000, and the referee checked both pools on the same range. So
  these results say that for each fixed q, m(k) >= c(k+q) for all large k, with no explicit k or
  constant.
- jrusakie's paper/sieved.tex (same commit) computes the pool as the *kernel*, the largest stable
  subset, and notes that no stable subset is damaged by a deletion round; so W(y) does not depend
  on the order of deletions.
- Juan Beltran, ndkju5 (VERIFIED, 27 Dec 2026), Mandrilsquad1441/erdos-resultados, folder
  erdos1189: m(28) >= 80, m(29) >= 84, m(30) >= 90, m(31), m(32) >= 96, m(33) >= 105,
  m(34), m(35), m(36) >= 108, by enumerating candidates inside W(y) and finding a covering proper
  subset in each (23 covering systems). These nine values are exactly c(k+3).
- No explicit bound above c(k) for any k >= 37 was found (searches below).

## Result

**Theorem.** For every k >= 31, m(k) >= c(k+3). Equivalently, an irreducible covering set S with
|S| >= 31 misses at least 3 elements of W(max S).

This is the case q = 3 of the qualitative results above, with an explicit certificate, the explicit
start k = 31 and explicit values. It equals Beltran's bounds for 31 <= k <= 36. In the tabulated range
31 <= k <= 3613 (`data/bounds.csv`, computed with W(y) for y <= 10000) it is above c(k) for 2535 values
of k >= 37, by up to 30. First values:

| k | c(k) | new: m(k) >= | | k | c(k) | new: m(k) >= |
|---|---|---|---|---|---|---|
| 37 | 108 | **112** | | 59 | 150 | **154** |
| 38 | 108 | **120** | | 60 | 150 | **160** |
| 39 | 108 | **126** | | 61 | 150 | **165** |
| 40 | 112 | **132** | | 62 | 154 | **168** |
| 41 | 120 | **132** | | 63 | 160 | **175** |
| 42 | 126 | **132** | | 64 | 165 | **176** |
| 43–50 | 132 | 132 | | 65 | 168 | **180** |
| 51 | 132 | **135** | | 66 | 175 | **182** |
| 52 | 132 | **140** | | 67 | 176 | **182** |
| 53 | 132 | **144** | | 68 | 180 | **182** |
| 54 | 135 | **150** | | 69–78 | 182 | 182 |
| 55 | 140 | **150** | | 79 | 182 | **189** |
| 56 | 144 | **150** | | 80 | 182 | **192** |
| 57, 58 | 150 | 150 | | 100 | 270 | **280** |

Improved values of k: 44 of the 64 values in 37..100, 334 of 464 up to 500, 2535 of 3577 up to 3613.

**Sharpness below 31.** The shift +3 is not automatic for smaller k: m(25) = 60 < c(28) = 63, while
m(26) = 70 = c(29) and m(27) = 72 = c(30) (known values; the referee identified the witnesses as
W(60) \ {2,3}, W(70) \ {2,3,36} and W(72) \ {2,3,12}). At k = 26 and 27 the bound c(k+3) is attained.

## Proof

**Lemma 1** (classical; proof in ndkju5). If S covers, p^e exactly divides lcm(S) and fewer than p
elements of S are divisible by p^e, then S minus those elements still covers. So an irreducible S is
stable.

**Lemma 2** (jrusakie; ndkju5). Deletions never remove an element of a stable subset T of the
current set: if the step deletes the multiples X of the top power p^e of the current set (fewer than
p of them) and X meets T, then p^e is also the top power of p in T, with fewer than p multiples in T,
so T is not stable. Hence W(y) is the largest stable subset of {2, ..., y} (the order of deletions
does not matter), and every irreducible S with max S = y lies in W(y).

**Lemma 3** (monotonicity). If y <= y' then W(y) ⊆ W(y'). Proof: W(y) is a stable subset of
{2, ..., y'}, so by Lemma 2 it lies in the largest one, W(y'). (Also confirmed numerically: W(y-1)
⊆ W(y) for every y <= 10000.)

**Certificate.** `data/coverings.txt` lists 28 covering systems (modulus:residue), using 29 moduli,
all at most 70 and all divisors of 5040. Checked by computer:

1. each system covers Z (checked on a full period of its lcm);
2. no set D of one or two integers meets all 28 systems (their transversal number is 3; for
   example {2, 3, 4} meets all of them);
3. the 29 moduli lie in W(80), which is exactly these 29 moduli together with 72 and 80.

By Lemma 3, the 29 moduli lie in W(y) for every y >= 80.

**Proof of the theorem.** Let k >= 31 and let S be irreducible with |S| = k and max S = y. Suppose
y < c(k+3). By Lemma 2, S ⊆ W(y), so y is in W(y) and |W(y)| >= k, hence y >= c(k) >= c(31) = 80. As
y < c(k+3), |W(y)| <= k + 2, so S = W(y) minus a set D of at most two elements. By (2) some system C
avoids D; by (3) and Lemma 3, C ⊆ W(y), so C ⊆ S, and C ≠ S because C has at most 26 moduli. So S
has a proper covering subset, a contradiction. Hence m(k) >= c(k+3). (c(k+3) is finite because
c(j) <= m(j) for every j >= 5.)

**Where the method stops.** Every system found uses 2, 3 or 4, so {2, 3, 4} meets all of them; going
to c(k+4) would need, among others, a covering inside W(y) \ {2, 3, 4}. We did not decide whether
W(126) \ {2, 3, 4} (39 moduli, lcm 30240) covers; kissat gave no answer in 120 s. Beltran's open
case at k = 28 (ten candidates: W(80) \ {2, 4, 6} and the nine sets W(80) \ {2, 3, z})
is not settled here.

## How to check

    ./run.sh

Python 3 standard library only (about 4 minutes).

- `check_theorem.py [Y] [--self-test]` (checker 1): verifies the systems on full periods, the
  transversal property and step (3) (the 29 moduli lie in W(80)). As data it computes W(y) for all
  y <= Y (default 10000, about 3 minutes; 1200 takes a second), confirms W(y-1) ⊆ W(y) and that the
  moduli lie in every W(y) with y >= 80, and compares c(k), c(k+3) with `data/bounds.csv`.
  Negative controls: a system with one residue changed is rejected; removing the systems that avoid
  both 2 and 3 makes the transversal test fail; the candidate W(112) \ {2, 3, 4} for k = 37 contains
  no system, so the certificate cannot give c(k+4).
- `check_theorem2.py [Y]` (checker 2, written separately by the same agent): residue-by-residue
  covering test, a different transversal test, W(y) by deleting for all failing primes at once with
  trial division (a different order, same sets), monotonicity in y, agreement with
  `data/bounds.csv` for k up to 955 at Y = 2500, and an explicit enumeration of every candidate for
  31 <= k <= 56.
- `check_lower.py COVERS K:L ...` (a third, enumeration-only check in the format of ndkju5): for
  each claim it lists every candidate k-subset of W(y) with max y < L and checks Lemma 1 or a proper
  covering subset. For k = 31 and 34 it reproduces Beltran's candidate counts (528 with 3 removed
  by Lemma 1; 629 with 67).

## Method

The systems were found by SAT search (kissat) on subsets of W(y): `search/excl.py` enumerates
candidates for given k and y, and for each one not yet excluded asks kissat for a covering of a
one-smaller subset, then shrinks it greedily (`search/cov.py`). Run for k = 28 (reproducing
Beltran's m(28) >= 80) and then k = 42 down to 38, this produced 30 systems; `search/reduce.py`
keeps 28 of them with transversal number 3. `search/wfast.py` is the W(y) scan. About 45 minutes
of CPU in all. None of the theorem depends on the search: the systems are checked directly.

## Scope

- Lower bounds only; no exact value of m(k) for k >= 28, and nothing on the asymptotics (c(k+3)/c(k)
  tends to 1). The theorem holds for every k >= 31; the explicit values are tabulated for
  31 <= k <= 3613.
- Search for prior work (30 Dec 2026): this site's #1189 page and its three submissions;
  Mandrilsquad1441/erdos-resultados (last commit 27 Dec, erdos1189 covers k <= 36); jrusakie/erdos-1189
  (revision M1, commit 4c80f3f), MK-523/erdos-sols (folder 1189, last commit 26 Dec),
  teorth/erdosproblems issue #509, GitHub repository and code searches ("erdos 1189", "erdos_1189",
  "irreducible covering"), the latest repositories of davidbp87-droid and backlands420 (nothing on
  #1189). This is a search, not a proof of priority.

## Independent review

A blind referee (a separate Claude session that did not see our code) checked the package with
its own programs: all 28 coverings and the transversal claim (219 three-element sets meet all
systems, {2, 3, 4} among them, and no pair does); W(y) for y <= 10000 and every row of
`data/bounds.csv`; Beltran's candidate counts for k = 28 to 36; that jrusakie's and MK-523's pools
coincide with W(x) for 12 <= x <= 10000; monotonicity of W(y) up to 10000; and the known-value
controls at k = 25, 26, 27 quoted above. Its verdict was "holds with fixes"; the fixes (credit for the
qualitative results, the monotonicity lemma, wording) are applied in this version.

## What is new here

The explicit case q = 3 of the "excess tends to infinity" results of jrusakie (Lemma le:omit-small,
here with b = 70) and MK-523: an explicit certificate (28 covering systems with transversal number 3,
all inside W(80)), the explicit threshold k >= 31, and the explicit bounds, which are above the
counting bound for 2535 values of k in 37..3613. Not new: Lemmas 1 and 2 and the kernel (jrusakie;
Beltran), the monotonicity remark (an immediate consequence of the kernel description), W(y), c(k),
the exclusion method (jrusakie; Beltran) and SAT solving.

## Authorship and AI disclosure

Nacho Mascort directed this work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) chose the
approach, wrote the code, ran the searches and the checks, and wrote this text. The three checkers
are AI-written; no human has checked the proof.

## License

MIT (see LICENSE).
