import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: Corollary B2 for the reals with `ℵ₀ ≤ κ` in place of `ℵ₀ < κ`; the proof term no
longer fits. Must be rejected. -/
theorem reals_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}), ℵ₀ ≤ κ → κ.IsRegular → κ ≤ 𝔠 →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ {x | #{y | w y x} < κ} ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  sierpinski_reals
