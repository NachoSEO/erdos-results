/-
Negative control M1_three_colours for the Erdős #1199 replay bridge. Copyright (c) 2026 Nacho Mascort. MIT License.
The Formal Conjectures statement with one change: colourings with three colours (`Fin 3`) instead of two. This statement is false: Hindman (1979) gave a 3-colouring with no infinite monochromatic A+A (FC `erdos_1199.variants.three`).
Lean MUST REJECT this file: `Erdos1199.erdos_1199` does not prove the changed statement.
-/
import Mathlib
import Solution

namespace Replay1199.Control

open Pointwise

theorem erdos_1199 :
    ∀ (color : ℕ → Fin 3), ∃ (A : Set ℕ),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m := by
  exact Erdos1199.erdos_1199

end Replay1199.Control
