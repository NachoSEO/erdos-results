/-
Negative control M2 for the Erdős #60 replay bridge.
The theorem statement in this file is copied from google-deepmind/formal-conjectures @ 384a0d0e79b08027ae992a3feda8fa75c794806a
(FormalConjectures/ErdosProblems/60.lean), Copyright 2026 The Formal Conjectures Authors, Apache-2.0.
All other lines: Copyright (c) 2026 Nacho Mascort, MIT License.
The Formal Conjectures statement with one change: the outer `¬` removed (this is the Erdős–Simonovits question itself, which Leung's theorem refutes).
Lean MUST REJECT this file: `Erdos60.erdos_60` does not prove the changed statement.
-/
import Mathlib
import Solution

namespace Replay60.Control

open SimpleGraph Filter
open scoped Real

theorem erdos_60 :
    (∃ c : ℝ, c > 0 ∧
      ∀ᶠ n : ℕ in atTop,
        ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],
          (extremalNumber n (cycleGraph 4) < G.edgeFinset.card) →
          (c * Real.sqrt (n : ℝ) ≤ ({ H' : G.Subgraph | Nonempty (H'.coe ≃g cycleGraph 4) }.ncard : ℝ))) := by
  exact Erdos60.erdos_60

end Replay60.Control
