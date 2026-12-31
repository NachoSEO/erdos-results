/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import ShiftGraph1175.FC.ChromaticCardinal
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.SetTheory.Cardinal.Regular

/-!
# Definitions and the statement of Theorem S

* `ShiftGraph1175.shiftGraph α`: the shift graph `Sh_2(α)` of a linear order `α`. Its vertices are
  the pairs `(a, b)` with `a < b`, as the subtype `{p : α × α // p.1 < p.2}`, and `(a, b)` is
  adjacent to `(b, c)` (for `a < b < c`). For a well-order `α` of cardinality `μ` this is
  `Sh_2(μ)` (see `ShiftGraph1175.theorem_S_ord` for `α` the ordinals below the initial ordinal
  of `μ`).
* `ShiftGraph1175.TheoremS`: the statement of Theorem S (README §3.1), with Formal Conjectures'
  `SimpleGraph.chromaticCardinal` (copied verbatim in `ShiftGraph1175.FC.ChromaticCardinal`) and the
  same shape as FC's `erdos_1175` conclusion: a subgraph `H : G.Subgraph` with
  `H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ`.

Notation: `κ ^< κ` is Mathlib's `Cardinal.powerlt κ κ = ⨆ θ < κ, κ ^ θ`, that is `κ^{<κ}`;
`Order.succ ν` is the successor cardinal `ν⁺`; `ν.ord.cof` is the cofinality of `ν` (Mathlib
defines cofinality on ordinals only and writes the cofinality of a cardinal `ν` as `ν.ord.cof`).
-/

open Cardinal

universe u

namespace ShiftGraph1175

/-- The shift graph `Sh_2(α)` of a linear order `α`: the vertices are the pairs `(a, b)` with
`a < b`, and two of them are adjacent when the second coordinate of one is the first coordinate of
the other, i.e. the edges are `{(a, b), (b, c)}` with `a < b < c`. -/
def shiftGraph (α : Type*) [LinearOrder α] : SimpleGraph {p : α × α // p.1 < p.2} where
  Adj p q := p.1.2 = q.1.1 ∨ q.1.2 = p.1.1
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun p h => h.elim p.2.ne' p.2.ne'⟩

/-- **Theorem S** (README §3.1). Let `κ` be regular and uncountable, and `ν` a cardinal with
`κ^{<κ} ≤ ν` and `cf ν = κ`. Then for every `μ ≥ ν⁺` and every well-order `α` of cardinality `μ`,
the shift graph `Sh_2(α)` has a triangle-free subgraph `H` of chromatic cardinal exactly `κ`. -/
def TheoremS : Prop :=
  ∀ (κ : Cardinal.{u}), ℵ₀ < κ → κ.IsRegular →
  ∀ (ν : Cardinal.{u}), κ ^< κ ≤ ν → ν.ord.cof = κ →
  ∀ (μ : Cardinal.{u}), Order.succ ν ≤ μ →
  ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], #α = μ →
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

end ShiftGraph1175
