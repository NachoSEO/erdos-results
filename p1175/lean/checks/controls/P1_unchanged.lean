import ShiftGraph1175
open Cardinal ShiftGraph1175
/-! Positive control: Theorem S written out in full (universe 0), closed by `theorem_S`. Must be accepted. -/
theorem shiftGraph1175_control :
    ∀ (κ : Cardinal.{0}), ℵ₀ < κ → κ.IsRegular →
    ∀ (ν : Cardinal.{0}), κ ^< κ ≤ ν → ν.ord.cof = κ →
    ∀ (μ : Cardinal.{0}), Order.succ ν ≤ μ →
    ∀ (α : Type) [LinearOrder α] [WellFoundedLT α], #α = μ →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  theorem_S
