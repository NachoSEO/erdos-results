/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic) for this replay.

The definition `WellSeparatedSet` and the statements of `erdos_143.parts.i` and `erdos_143.parts.ii`
below are copied byte for byte from google-deepmind/formal-conjectures,
FormalConjectures/ErdosProblems/143.lean at commit 384a0d0e79b08027ae992a3feda8fa75c794806a
(Copyright 2025 The Formal Conjectures Authors, Apache License 2.0).
-/
import LtsOne
import LtsTwo

/-!
# Erdős #143, parts (i) and (ii), from the Left to Solve proofs

Environment: formal-conjectures @ 9097e2f (Lean v4.33.1, Mathlib 0df444a), the commit that the Left to
Solve catalogue pins, plus the two Left to Solve proof files compiled byte for byte as the modules
`LtsOne` (proofs/Erdos143.erdos_143.parts.i.lean: `OMA.solution : type_of% @Erdos143.erdos_143.parts.i`)
and `LtsTwo` (proofs/Erdos143.erdos_143.parts.ii.lean: `OMA.disproof : ¬ type_of% @Erdos143.erdos_143.parts.ii`).

At 9097e2f, `erdos_143.parts.ii` was still the open conjecture `(A) (h : WellSeparatedSet A) : Summable …`;
FC main states its negation. The checks at the end show, by `rfl`, that the propositions the Left to
Solve theorems prove are our copies of FC main's statements.
-/

open Filter Finset
open scoped Topology

namespace Replay143

/--
Let $A \subseteq (1, \infty)$ be a countably infinite set such that for all $x\neq y\in A$ and
integers $k \geq 1$ we have $|kx - y| \geq 1$.
-/
def WellSeparatedSet (A : Set ℝ) : Prop :=
  (A ⊆ (Set.Ioi (1 : ℝ))) ∧ Set.Infinite A ∧ Set.Countable A ∧
  (∀ x ∈ A, ∀ y ∈ A, x ≠ y → (∀ k ≥ (1 : ℕ), 1 ≤ |k * x - y|))

/-- Our copy of FC main's definition is FC 9097e2f's definition. -/
theorem wellSeparatedSet_eq : WellSeparatedSet = Erdos143.WellSeparatedSet := rfl

/--
Does this imply that
$$
\liminf \frac{|A \cap [1,x]|}{x} = 0?
$$
-/
theorem erdos_143.parts.i : ∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0 := by
  exact OMA.solution

/--
Or
$$
\sum_{x \in A} \frac{1}{x \log x} < \infty?
$$
-/
theorem erdos_143.parts.ii :
    ¬ ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x) := by
  exact OMA.disproof

/-- FC 9097e2f's part (i), which `OMA.solution` proves, is our copy of FC main's part (i). -/
theorem parts_i_pin_eq_main : (type_of% @Erdos143.erdos_143.parts.i) =
    (∀ (A : Set ℝ), WellSeparatedSet A →
      liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0) := rfl

/-- The negation of FC 9097e2f's part (ii), which `OMA.disproof` proves, is our copy of FC main's part (ii). -/
theorem parts_ii_pin_eq_main : (¬ type_of% @Erdos143.erdos_143.parts.ii) =
    (¬ ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x)) := rfl

end Replay143

#print axioms OMA.solution
#print axioms OMA.disproof
#print axioms Replay143.erdos_143.parts.i
#print axioms Replay143.erdos_143.parts.ii
