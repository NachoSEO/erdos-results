import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: in Corollary B2 the conclusion `= κ` is replaced by `= Order.succ κ`. Must be
rejected. -/
theorem b2_control :
    ∀ (κ : Cardinal.{0}), κ.IsRegular →
    ∀ (X : Type) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w] (Y : Set X),
      #Y = κ → (∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ) →
      (¬ ∃ f : κ.ord.ToType → X, StrictAnti f ∧ ∀ i, f i ∈ Y) →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = Order.succ κ :=
  corollary_B2
