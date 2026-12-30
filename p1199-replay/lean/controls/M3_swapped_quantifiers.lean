/-
Negative control M3_swapped_quantifiers for the Erdős #1199 replay bridge. Copyright (c) 2026 Nacho Mascort. MIT License.
The Formal Conjectures statement with one change: the quantifiers swapped (one set A for every colouring). This statement is false; the bridge proves it false (`Replay1199.swapped_variant_is_false`).
Lean MUST REJECT this file: `Erdos1199.erdos_1199` does not prove the changed statement.
-/
import Mathlib
import Solution

namespace Replay1199.Control

open Pointwise

theorem erdos_1199 :
    ∃ (A : Set ℕ), ∀ (color : ℕ → Fin 2),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m := by
  exact Erdos1199.erdos_1199

end Replay1199.Control
