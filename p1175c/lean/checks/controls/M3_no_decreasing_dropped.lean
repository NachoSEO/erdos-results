import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: Corollary B2 without the hypothesis "no strictly decreasing `κ`-sequence in `Y`"; the
proof term no longer fits. Must be rejected. -/
theorem b2_control :
    ∀ (κ : Cardinal.{0}), κ.IsRegular →
    ∀ (X : Type) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w] (Y : Set X),
      #Y = κ → (∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ) →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  corollary_B2
