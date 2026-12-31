import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: in Theorem W `CliqueFree 3` is replaced by `CliqueFree 2` (H has edges). Must be
rejected. -/
theorem w_control :
    ∀ (ν : Cardinal.{0}), ℵ₀ ≤ ν →
    ∀ (X : Type) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w],
      #X = Order.succ ν → (∀ x, #{y | w y x} < Order.succ ν) →
      (sierpinskiGraph w).chromaticCardinal = Order.succ ν →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.coe.CliqueFree 2 ∧ H.coe.chromaticCardinal = Order.succ ν :=
  theorem_W
