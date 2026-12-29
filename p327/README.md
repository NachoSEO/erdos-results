# Erdős #327, second condition: exact a(1251), ..., a(1275) of OEIS A398582

## Statement

Erdős Problem #327 asks two questions about sets A ⊆ {1, ..., N}. The second one: if a + b does not divide 2ab
for all distinct a, b ∈ A, must |A| = o(N)? (Formal Conjectures: `erdos_327.parts.ii`, tagged
`research open` on main, 29 December 2026.)

The finite sequence behind it is OEIS [A398582](https://oeis.org/A398582): a(n) is the largest size of a set
S ⊆ {1, ..., n} with no two distinct x, y ∈ S such that x + y divides 2xy. Equivalently, the conflict graph
G_n on {1, ..., n} joins x and y when x + y | 2xy, and a(n) = α(G_n), its independence number.

## Prior state

- OEIS A398582: b-file for n = 1..1200 (William Alexander Carney; values n ≤ 1000 first by Sharvil Kesarwani).
- [g9hxcs](https://erdosproblemaday.com/submission/g9hxcs) (thealex9817, 25 December 2026, VERIFIED):
  a(1201..1225).
- [xytm1u](https://erdosproblemaday.com/submission/xytm1u) (David Balsa, 28 December 2026, VERIFIED):
  a(1226..1250), ending at a(1250) = 862. Repository davidbp87-droid/erdos-327-variant2-a1226-1250, commit 99a8f1f.
- We found no value past n = 1250: the OEIS entry (b-file still ends at 1200 on 29 December 2026), the problem page
  on erdosproblemaday.com, GitHub searches for "erdos-327" and "A398582", and a web search.
- The problem page records a reader note ([pdhqsv](https://erdosproblemaday.com/submission/pdhqsv)) that
  reports proofs of both questions by Della Pietra and by Sawin (arXiv:2607.15419, "Sets of unit fractions without
  two members whose average is a unit fraction"). The site has not checked them. Formal Conjectures still lists the
  statements as open. The terms below do not depend on that question either way.

No data or code from the earlier submissions was used. a(1250) = 862 was recomputed here as a control.

## Result

| n | a(n) | n | a(n) | n | a(n) | n | a(n) | n | a(n) |
|---|---|---|---|---|---|---|---|---|---|
| 1251 | 863 | 1256 | 867 | 1261 | 870 | 1266 | 874 | 1271 | 877 |
| 1252 | 864 | 1257 | 868 | 1262 | 871 | 1267 | 875 | 1272 | 877 |
| 1253 | 865 | 1258 | 868 | 1263 | 872 | 1268 | 876 | 1273 | 878 |
| 1254 | 865 | 1259 | 869 | 1264 | 873 | 1269 | 876 | 1274 | 878 |
| 1255 | 866 | 1260 | 869 | 1265 | 874 | 1270 | 877 | 1275 | 879 |

a(1275)/1275 ≈ 0.6894. The steps where the sequence does not rise are n = 1254, 1258, 1260, 1266, 1269, 1271,
1272, 1274.

Each value has an explicit set (`data/witnesses.txt`). Upper bounds: a(n) ≤ a(n−1) + 1 always, since removing n
from an optimal set for n leaves a valid set for n − 1. So at the 17 steps where a(n) = a(n−1) + 1 the set alone
settles the value. At the 8 steps where a(n) = a(n−1), the bound a(n) ≤ a(n−1) comes from an exact solve.

## Method

1. Build G_n from the definition (x + y | 2xy).
2. Apply reductions that keep α exact: a vertex of degree 0 or 1 goes into the set; an *unconfined* vertex
   (Xiao and Nagamochi; this includes dominated vertices) is deleted; a degree-2 vertex with non-adjacent neighbours
   is folded (α(G) = α(G') + 1). For n = 1251..1275 this leaves a single kernel component of 319 to 326 vertices
   (about 1,400 edges) after 746 to 760 reductions (`data/runs.tsv`).
3. Solve the kernel as a 0/1 integer program, one constraint per maximal clique, with HiGHS 1.16.1 (one thread,
   MIP gap 0). Steps run in order. At step n the solver first looks for a set of size a(n−1) + 1, stopping when one
   is found (status "Target for objective reached"). If it finishes without one (status "Optimal"), it has proved
   a(n) = a(n−1).
4. Rebuild a full set by undoing the reductions, and check it against the definition (`solve327.py` asserts this).

## Controls

- `controls.py`: the same pipeline reproduces the OEIS b-file exactly for every n = 1..600 (600/600).
  Spot checks: a(1100) = 762 and a(1200) = 829, as in the b-file.
- a(1247) = 859 and a(1250) = 862, solved from scratch, agree with the verified submission xytm1u
  (`logs/full_controls.log`).
- Independent re-proof (`verify.py --resolve`, separate code): only degree-0/1 and domination reductions, the edge
  relation computed by a second route (x = g·a, y = g·b, gcd(a, b) = 1, a + b | 2g), and a feasibility ILP with
  the side constraint Σx ≥ a(n) + 1. It returned *Infeasible* at n = 1254 and n = 1274 (`logs/resolve_*.log`).
  So the first and the last non-rise steps have been proved twice, by different models.

## How to check

```
python3 verify.py              # no dependencies: every set against the definition, the chain of values
python3 verify.py --self-test  # negative controls: each corrupted input must be rejected
# optional, needs highspy and networkx (each run about 10-15 minutes on one core):
python3 verify.py --resolve 1254 1258 1260 1266 1269 1271 1272 1274
# full reproduction (about 20 minutes):
python3 solve327.py seq 1251 1275 862 && python3 export.py 1275   # log: logs/seq_1251_1275.log
```

`verify.py` checks: each set has a(n) distinct elements in 1..n and no pair with x + y | 2xy. The chain starts at
a(1250) = 862 and each step is 0 or +1. Each step is labelled correctly: rise steps are settled by their set, and
non-rise steps are the ones whose upper bound needs the solver. The self-test inserts the forbidden pair 3, 6,
puts in an element above n, repeats an element, raises a value by one, makes a jump of two, mislabels a non-rise
step and deletes a term. Each must be rejected, and the unmodified data must pass.
`SHA256SUMS` lists the hashes of the data files.

## Scope

This is finite data: 25 further exact terms of A398582. It does not answer either question of #327. The upper
bounds at the 8 non-rise steps rest on an exact MIP solver (HiGHS), not on a proof certificate. Two of the eight were
re-proved with a second, independent model.

## Files

- `solve327.py`: reductions, HiGHS model, rebuilding the set; `seq` and `full` modes.
- `export.py`: collects `results/seq_n*.json` into `data/`.
- `verify.py`: independent checker, `--self-test`, `--resolve`.
- `controls.py`: comparison with the OEIS b-file.
- `data/values.tsv`, `data/witnesses.txt`, `data/runs.tsv`; `results/` (raw solver output); `logs/`.

## Authorship and AI disclosure

Nacho Mascort directed the work. Claude (Anthropic, Claude Opus 5.5, in Claude Code) wrote the code, ran it and
wrote the text. No human has refereed the computation.

## License

MIT, see `LICENSE`.
