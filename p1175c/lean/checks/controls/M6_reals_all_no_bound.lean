import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: the full answer for the reals without the bound `κ ≤ 2^ℵ₀` (false: a subgraph of a
graph on `ℝ` has chromatic number at most `2^ℵ₀`). Must be rejected. -/
theorem reals_all_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}), ℵ₀ < κ →
      (∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ) ∧
      (∃ H : (disagreementGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ) :=
  sierpinski_reals_all
