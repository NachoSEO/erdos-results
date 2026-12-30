/-
Replay bridge for Erdős Problem #60 (NOT OUR PROOF).

The theorem `Erdos60.erdos_60` used below is Mira Leung's Lean formalization
(miraleung/formal-conjectures-proofs @ 1c0bc1e398939d7f6bb512efbb0c844a60a33041, folder erdos-60,
registered as PALOMAR-2026-12-09-000059) of the disproof by Will Howe, Grant Huffman,
Jensen Kohlmeyer and Liam Kruer, "Four-cycles one edge above the extremal threshold",
hexagon:2611.00751v1.

What this file adds: the Formal Conjectures statement, copied word for word from
google-deepmind/formal-conjectures @ 384a0d0e79b08027ae992a3feda8fa75c794806a,
FormalConjectures/ErdosProblems/60.lean (theorem `erdos_60`), stated in a fresh namespace and
closed by Leung's theorem, plus one control lemma.

The theorem statement in this file is copied from google-deepmind/formal-conjectures @ 384a0d0e79b08027ae992a3feda8fa75c794806a
(FormalConjectures/ErdosProblems/60.lean), Copyright 2026 The Formal Conjectures Authors, Apache-2.0.
All other lines: Copyright (c) 2026 Nacho Mascort, MIT License.
-/
import Mathlib
import Solution

namespace Replay60

open SimpleGraph Filter
open scoped Real

/-- The Formal Conjectures statement of Erdős #60 (FC main 384a0d0), verbatim. It is the negation
of the Erdős–Simonovits question: no `c > 0` works. -/
theorem erdos_60 :
    ¬ (∃ c : ℝ, c > 0 ∧
      ∀ᶠ n : ℕ in atTop,
        ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],
          (extremalNumber n (cycleGraph 4) < G.edgeFinset.card) →
          (c * Real.sqrt (n : ℝ) ≤ ({ H' : G.Subgraph | Nonempty (H'.coe ≃g cycleGraph 4) }.ncard : ℝ))) := by
  exact Erdos60.erdos_60

/-- Control: the statement with `c ≥ 0` in place of `c > 0` is false (take `c = 0`).
`controls/M1_c_ge_zero.lean` tries to prove that false statement with Leung's theorem and must be
rejected by Lean. -/
theorem c_ge_zero_variant_is_false :
    ¬ ¬ (∃ c : ℝ, c ≥ 0 ∧
      ∀ᶠ n : ℕ in atTop,
        ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],
          (extremalNumber n (cycleGraph 4) < G.edgeFinset.card) →
          (c * Real.sqrt (n : ℝ) ≤ ({ H' : G.Subgraph | Nonempty (H'.coe ≃g cycleGraph 4) }.ncard : ℝ))) :=
  fun h => h ⟨0, le_rfl, Filter.Eventually.of_forall fun _ _ _ _ => by simp⟩

end Replay60

#print axioms Erdos60.erdos_60
#print axioms Replay60.erdos_60
#print axioms Replay60.c_ge_zero_variant_is_false
