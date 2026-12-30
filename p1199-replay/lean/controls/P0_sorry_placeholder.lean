/-
Negative control P0 for the Erdős #1199 replay bridge. Copyright (c) 2026 Nacho Mascort. MIT License.
The Formal Conjectures statement with one change: none; the proof is replaced by `sorry`.
This file compiles with a warning; `#print axioms` MUST list `sorryAx`, showing the axiom check detects placeholders.
-/
import Mathlib
import Solution

namespace Replay1199.Control

open Pointwise

theorem erdos_1199 :
    ∀ (color : ℕ → Fin 2), ∃ (A : Set ℕ),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m := by
  sorry

end Replay1199.Control

#print axioms Replay1199.Control.erdos_1199
