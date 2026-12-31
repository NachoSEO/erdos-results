# Lean 4 formalization of the ZFC results (Lemma B, Corollary B2, the answer to (c), Theorem W)

All the ZFC results of the write-up (`../README.md` §4.1–§4.3) are proved in Lean 4 with Mathlib, in the library `Sierpinski1175`:
- no `sorry`, no `axiom`, no `native_decide`;
- `#print axioms` gives exactly `[propext, Classical.choice, Quot.sound]` for all 34 reported
  declarations, the main theorems included;
- `leanchecker` replays every module.

Theorem F (README §4.4, a forcing construction) and its corollaries are **not** formalized.

This folder holds the sources, the check scripts (`scripts/`, `checks/`, `sandbox/`) and the logs (`logs/`). To rebuild: `scripts/setup.sh` fetches the pinned toolchain and Mathlib (see `lake-manifest.json`), and `scripts/check.sh` runs the build, the statement and source audits, the controls and `leanchecker` inside the offline sandbox. The run ends with `CHECK_LEAN: ALL PASS`.

An independent audit, in a separate session, re-ran the checks in a fresh copy and got output identical to `logs/`. It found the statements faithful to README §4.1–§4.3 and no escape hatches. The controls M1–M7 show only that tampered statements fail to check, not that they are false.

## Main theorems

| Paper (README) | Lean statement (`Sierpinski1175.Defs`) | Proof |
|---|---|---|
| Lemma B (§4.1) | `LemmaB` | `lemma_B` (`LemmaB.lean`) |
| ER_κ [ER60] (§3) | `ErdosRado` | `erdos_rado` (`ErdosRado.lean`) |
| Key claim of B2 (§4.2) | lemma | `exists_adj_of_le_mk` (`CorollaryB2.lean`) |
| Corollary B2 (§4.2) | `CorollaryB2` | `corollary_B2` |
| Answer to Beltran's (c): "no" (§4.2) | `AnswerC` | `answer_c` |
| (c) for regular κ ≤ 𝔠 | `SierpinskiReals` | `sierpinski_reals` |
| (c) for singular κ ≤ 𝔠, and for the disagreement graph (§4.2, "Singular κ", "Robustness") | `SierpinskiRealsAll` | `sierpinski_reals_all` |
| "Consequence": every uncountable set of reals (§4.2) | `SierpinskiRealsInduced` | `sierpinski_reals_induced`, `sierpinski_reals_induced_aleph_one` |
| Theorem W (§4.3) | `TheoremW` | `theorem_W` (`TheoremW.lean`) |

Every conclusion has the shape of FC's `erdos_1175`:
`∃ H : G.Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ`, with FC's
`SimpleGraph.chromaticCardinal` copied verbatim from FC 384a0d0 and checked byte for byte.
`AnswerC` instead concludes `ℵ₀ < H.coe.chromaticCardinal` ("not countably chromatic"), as the
question asks.

## How the Lean statements match the paper

**Graphs.**
- `sierpinskiGraph w` on a type `X` with a linear order `<` (the paper's `<_r`) and a relation
  `w` with `[IsWellOrder X w]` (the paper's `<_w`): `x ~ y` iff `(x < y ∧ w x y) ∨ (y < x ∧ w y x)`.
  `sierpinskiGraph_adj_iff_agree` proves that this is the EH78 Def. 0.6(a) / README §3 definition:
  `x ≠ y ∧ (w x y ↔ x < y)`.
- `disagreementGraph w`: `x ≠ y ∧ (w x y ↔ y < x)` (`disagreementGraph_adj_iff_disagree`).
- "Subgraph" is Mathlib's `G.Subgraph`, not necessarily induced, as in FC and the paper. "A
  subgraph of S(w,r)[Y]" is written `H : (sierpinskiGraph w).Subgraph` with `H.verts ⊆ Y`.

**Order type κ.** "w restricted to Y has order type κ" (κ an initial ordinal) is written in
cardinal form: `#Y = κ` and every `y ∈ Y` has fewer than `κ` `w`-predecessors in `Y`. For Theorem W
("w of type κ" on all of `X`): `#X = κ` and `∀ x, #{y | w y x} < κ`.

**"No strictly decreasing κ-sequence in (Y, <_r)"** is literal: no `f : κ.ord.ToType → X` with
`StrictAnti f` and all values in `Y` (`κ.ord.ToType` is the initial ordinal of `κ`). The proofs use
the equivalent "every reverse well-ordered subset of `Y` has `< κ` elements"; the bridge is
`small_of_not_exists_strictAnti`.

**Lemma B.** `LemmaB` is the paper's statement, generalized:
- any cardinal `κ` (the paper assumes regular uncountable; its own remark says only
  κ-completeness is used), and any index type `ι` for the columns (the paper uses `κ`);
- `IsCompleteIdeal κ I`: contains `∅`, closed under subsets and under unions of fewer than `κ`
  members; positive means `∉ I`;
- `H = blowUp G E A`: vertices `⋃ ξ, A ξ`, edges the `G`-edges between `A ξ` and `A ξ'` for
  `E`-edges `ξξ'`;
- conclusion: `χ(H) = κ`, and `H` triangle-free if `E` is, and also if `G` is.

**Erdős–Rado graph.** `ErdosRado`: for regular `κ` and any linear order `α` of type `κ`, the graph
on increasing triples with `{a₀,a₁,a₃} ~ {a₂,a₄,a₅}` (`a₀ < ⋯ < a₅`) has `κ` vertices, is
triangle-free and has chromatic number `κ`. This is the form in Reiher, *Graphs of large girth*,
arXiv:2403.13571, Thm 3.15, not ER60's original construction; the paper only needs some ER_κ.
Proved here only for regular `κ`, which is all B2 and Theorem W use.

**Key claim.** `exists_adj_of_le_mk`: under the B2 hypotheses, any two subsets of `Y` with at least
`κ` elements are joined by an edge. The paper says "disjoint B, B′ of size κ"; disjointness is not
needed. The step "|B ∖ D| < κ" is done without choosing elements one by one: the reverse
well-ordered subset is the set of `w`-records `{z ∈ S | z < t for every t ∈ S with w t z}`
(`exists_records`).

**Corollary B2.** `CorollaryB2` is the paper's statement with "regular uncountable κ" relaxed to
"regular κ" (the proof also works for `κ = ℵ₀`):

```lean
def CorollaryB2 : Prop :=
  ∀ (κ : Cardinal.{u}), κ.IsRegular →
  ∀ (X : Type u) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w] (Y : Set X),
    #Y = κ → (∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ) →
    (¬ ∃ f : κ.ord.ToType → X, StrictAnti f ∧ ∀ i, f i ∈ Y) →
    ∃ H : (sierpinskiGraph w).Subgraph, H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ
```

The proof is the paper's: κ pieces of size κ indexed by the vertices of the Erdős–Rado graph, the
ideals `[A_ξ]^{<κ}`, the key claim for density, then Lemma B.

**Reals.** All for **every** well-order `w` of `ℝ` (the paper's Sierpiński graph is the case of
type 𝔠), with `ℝ`'s usual order:
- `AnswerC`: some triangle-free subgraph has `ℵ₀ < χ`. ZFC: no CH or ¬CH hypothesis.
- `SierpinskiReals`: regular `κ` with `ℵ₀ < κ ≤ 𝔠`, inside the first `κ` elements of `w`.
- `SierpinskiRealsAll`: every `κ` with `ℵ₀ < κ ≤ 𝔠`, singular included, for both the agreement and
  the disagreement graph. For singular `κ` the paper uses intervals of the well-order; Lean uses
  the level sets `{x | #{y | w y x} = μ}` (positions in `[μ, μ⁺)`) for the infinite `μ < κ`, and
  the disjoint union of the B2 subgraphs for `μ⁺` (general form: `exists_subgraph_of_no_decreasing`,
  for any `(X, <)` without uncountable strictly decreasing sequences).
- `SierpinskiRealsInduced`: regular `κ` with `ℵ₀ < κ ≤ #Y`, `H.verts ⊆ Y`.
  `sierpinski_reals_induced_aleph_one` is the paper's sentence: `¬ Y.Countable` gives `χ = ℵ₁`.

**Theorem W.** The paper's statement, with κ = ν⁺ for infinite ν:

```lean
def TheoremW : Prop :=
  ∀ (ν : Cardinal.{u}), ℵ₀ ≤ ν →
  ∀ (X : Type u) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w],
    #X = Order.succ ν → (∀ x, #{y | w y x} < Order.succ ν) →
    (sierpinskiGraph w).chromaticCardinal = Order.succ ν →
    ∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = Order.succ ν
```

`theoremW_hypotheses_nonvacuous` shows the hypotheses hold for every infinite ν (`w = <` on the
initial ordinal of ν⁺, where the graph is complete).

The proof follows README §4.3 (Cases A, B1, B2). Two steps are argued differently, more simply:
- Case B1: for subsets of a κ-antichain, "not coinitial in the cut" is the same as "fewer than κ
  elements", so Lean uses the ideal of small sets. The disjoint thinning is a transfinite
  recursion of length κ (`exists_disjoint_subsets`).
- Case B2: the blocks are indexed by the cuts directly, `B_U = {x ∈ U | x ∉ U′ for all U′ ∈ 𝒞 with
  U′ ⊊ U}`, so (i) needs no injectivity count. Step (iv) uses, for each `x ∈ B_U`, the least set
  containing `x` closed under `w`-predecessors and `<`-successors inside `B_U`. It has at most ν
  elements, by an ω-step closure. This replaces the club of closure points; successorness is used
  only here, as in the paper. Then (v) counts `#S + #𝒞 · ν < κ` colours.

## Not formalized

- Theorem F and Corollaries F1–F4 (§4.4: ccc forcing, consistency results). Out of scope.
- §4.5 and §5–§7: consistency comparisons, the map at ℵ1, open problems (WF2D, weakly inaccessible κ
  in Theorem W). These are not theorems of the paper.
- Side remarks that the proofs do not use: the clique lemma as a special case of Lemma B, the
  Erdős–Dushnik–Miller route in B2 and Theorem W (Lean thins directly by regularity, the paper's
  alternative), and the referee's transitivity cross-check for the reals.
- The Erdős–Rado graph for singular κ (not needed).

## Note on the write-up

README §10 still says "There is no code, and nothing is formalised in Lean." That sentence is now
out of date. As instructed, the README was not edited.

## Checks

`lean/scripts/check.sh` ends with `CHECK: ALL PASS`. Logs (paths scrubbed: none appear) are in
`lean/logs/`:
- `statements.txt`: FC's `chromaticCardinal` and the `erdos_1175` statement, byte-identical to
  FC 384a0d0, read through `git show` from the local clone.
- `audit.txt`: 18 source files, none of 20 forbidden patterns (`sorry`, `axiom`, `native_decide`,
  `implemented_by`, `extern`, …); the only imports are Mathlib and `Sierpinski1175`.
- `check-lean.txt`, in the offline sandbox:
  - a fresh build with no errors, no warnings and no `sorry`;
  - the elaborated definitions and statements;
  - 34/34 axiom reports exactly `[propext, Classical.choice, Quot.sound]`, with `lemma_B`,
    `corollary_B2`, `sierpinski_reals`, `sierpinski_reals_all`, `sierpinski_reals_induced`,
    `answer_c` and `theorem_W` checked by name;
  - controls: P1, the statements written out in full and closed by the proofs, is accepted.
    M1–M7 are tampered statements, each rejected with a type mismatch: `= succ κ`,
    `CliqueFree 2`, the no-decreasing hypothesis dropped, `χ(A) = ν⁺` dropped, `ℵ₀ ≤ κ` for the
    reals, `κ ≤ 𝔠` dropped, `κ ≤ #Y` dropped. P0 (`sorry`) shows `sorryAx` in 2/2 reports;
  - `leanchecker` replays all 9 modules.
- `sandbox-selftest.txt`: the environment (`env -i`, `HOME` = build folder, 2 Lean threads),
  network refused, reads of `lean/` and `~/.gitconfig` denied, writes to `lean/logs` denied,
  writes inside the build folder allowed.

## Environment

- Lean v4.35.0-rc2. Mathlib `065356127b1dc0016f66b7283ce0ce2c4055aa55` (tag v4.35.0-rc2).
- Packages: a copy-on-write clone (`cp -c`) of the built checkout of the published Theorem S
  project (`p1175/lean.noindex`, read only, not modified). Nothing was downloaded and Mathlib was
  not rebuilt.
- Every Lean and Lake command ran under `lean/sandbox/run.sh` with `build-offline.sb`: no
  network, no home reads except the build folder and the elan toolchains, `env -i`, nice 10,
  `LEAN_NUM_THREADS=2`, one Lake process at a time.
- Outside the sandbox only `rsync`, `cp -c`, `python3 -I` (statement check, audit) and read-only
  `git` on the FC clone ran.
- The skeleton (sandbox profiles, scripts, FC copies) comes from `p1175/lean`, with the library
  renamed `ShiftGraph1175` → `Sierpinski1175`. The FC blocks are unchanged.

## How to rebuild

```bash
cd ~/Workspace/erdos/pipeline/p1175c-lean/lean
# only if lean.noindex/proj/.lake/packages is missing:
scripts/setup.sh ~/Workspace/erdos/pipeline/p1175/lean.noindex/proj/.lake/packages
scripts/build.sh     # lake build in the sandbox; log in lean.noindex/logs/build.log
scripts/check.sh     # all checks; logs in lean/logs/
```

Nothing has been published, pushed or submitted.
