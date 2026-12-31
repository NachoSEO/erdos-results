import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: the induced-subgraph version without `κ ≤ #Y` (false for small `Y`). Must be
rejected. -/
theorem reals_induced_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}) (Y : Set ℝ), ℵ₀ < κ → κ.IsRegular →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  sierpinski_reals_induced
