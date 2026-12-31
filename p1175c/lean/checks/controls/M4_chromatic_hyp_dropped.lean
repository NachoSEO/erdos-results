import Sierpinski1175
open Cardinal Sierpinski1175
/-! Tampered: Theorem W without the hypothesis `χ(A) = ν⁺`; the proof term no longer fits. Must be
rejected. -/
theorem w_control :
    ∀ (ν : Cardinal.{0}), ℵ₀ ≤ ν →
    ∀ (X : Type) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w],
      #X = Order.succ ν → (∀ x, #{y | w y x} < Order.succ ν) →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = Order.succ ν :=
  theorem_W
