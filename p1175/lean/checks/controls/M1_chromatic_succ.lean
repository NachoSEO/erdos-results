import ShiftGraph1175
open Cardinal ShiftGraph1175
/-! Tampered: conclusion `= κ` replaced by `= Order.succ κ`. Must be rejected. -/
theorem shiftGraph1175_control :
    ∀ (κ : Cardinal.{0}), ℵ₀ < κ → κ.IsRegular →
    ∀ (ν : Cardinal.{0}), κ ^< κ ≤ ν → ν.ord.cof = κ →
    ∀ (μ : Cardinal.{0}), Order.succ ν ≤ μ →
    ∀ (α : Type) [LinearOrder α] [WellFoundedLT α], #α = μ →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = Order.succ κ :=
  theorem_S
