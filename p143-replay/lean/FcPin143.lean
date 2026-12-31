/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic) for this replay.

The definition `WellSeparatedSet` and the three statements below are copied byte for byte from
google-deepmind/formal-conjectures, FormalConjectures/ErdosProblems/143.lean at commit
384a0d0e79b08027ae992a3feda8fa75c794806a (Copyright 2025 The Formal Conjectures Authors, Apache License 2.0).
-/
import FormalConjectures.ErdosProblems.«143»
import Reduction143

/-!
# Erdős #143 on Formal Conjectures' own pins

Environment: formal-conjectures main @ 384a0d0 (Lean v4.36.0, Mathlib fc4f59e), with FC's own
`FormalConjectures.ErdosProblems.«143»` (its theorems are `sorry` there; only their types are used here,
through `type_of%`, so no `sorry` enters the declarations below).

The replayed proofs are built on Lean v4.33.1 and Mathlib 0df444a, which predates Mathlib's change of
`Set` into a structure (mathlib4 #41506). They are not rebuilt here. What is checked here:

1. our byte-for-byte copies of FC main's definition and statements, elaborated on FC's pins, are FC's
   own declarations (`rfl`);
2. the form of part (ii) that the Left to Solve disproof proves (the negation of FC 9097e2f's
   `(A) (h : WellSeparatedSet A) : Summable …`) is FC main's part (ii) (`rfl`);
3. our reduction, compiled again on these pins from the same file, proves FC's own `erdos_143.parts.iii`
   from KLL Theorem 1 stated exactly as DanDaDaDanDan states `Erdos143.erdos_143_log_sum`.
-/

open Filter Finset
open scoped Topology

namespace Replay143

def WellSeparatedSet (A : Set ℝ) : Prop :=
  (A ⊆ (Set.Ioi (1 : ℝ))) ∧ Set.Infinite A ∧ Set.Countable A ∧
  (∀ x ∈ A, ∀ y ∈ A, x ≠ y → (∀ k ≥ (1 : ℕ), 1 ≤ |k * x - y|))

theorem wellSeparatedSet_eq : WellSeparatedSet = Erdos143.WellSeparatedSet := rfl

theorem parts_i_eq : (type_of% @Erdos143.erdos_143.parts.i) =
    (∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0) := rfl

theorem parts_ii_eq : (type_of% @Erdos143.erdos_143.parts.ii) =
    (¬ ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x)) := rfl

theorem parts_iii_eq : (type_of% @Erdos143.erdos_143.parts.iii) =
    (∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n)) := rfl

/-- The statement the Left to Solve disproof proves: the negation of FC 9097e2f's part (ii). -/
theorem parts_ii_lts_form_eq :
    (¬ ∀ (A : Set ℝ) (_h : Erdos143.WellSeparatedSet A), Summable fun (x : A) ↦ 1 / (x * Real.log x)) =
    (type_of% @Erdos143.erdos_143.parts.ii) := rfl

/-- KLL Theorem 1, in the form of `Erdos143.erdos_143_log_sum` (DanDaDaDanDan), implies FC's own
`erdos_143.parts.iii`. -/
theorem parts_iii_of_kll_theorem1
    (kll : ∀ (A : Set ℝ) (_hA : Erdos143.WellSeparatedSet A),
      Tendsto (fun x : ℝ => (∑' α : ↑(A ∩ Set.Icc (1 : ℝ) x), (1 : ℝ) / (α : ℝ)) / Real.log x)
        atTop (nhds 0)) :
    type_of% @Erdos143.erdos_143.parts.iii := by
  intro A hA
  exact Replay143Reduction.reduction hA.1
    (fun x hx y hy hxy => by simpa using hA.2.2.2 x hx y hy hxy 1 le_rfl) (kll A hA)

end Replay143

#print axioms Replay143Reduction.reduction
#print axioms Replay143.parts_iii_of_kll_theorem1
