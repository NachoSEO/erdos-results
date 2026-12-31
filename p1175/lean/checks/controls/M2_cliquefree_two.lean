import ShiftGraph1175
open Cardinal ShiftGraph1175
/-! Tampered: `CliqueFree 3` replaced by `CliqueFree 2` (H has edges). Must be rejected. -/
theorem shiftGraph1175_control :
    ∀ (κ : Cardinal.{0}), ℵ₀ < κ → κ.IsRegular →
    ∀ (ν : Cardinal.{0}), κ ^< κ ≤ ν → ν.ord.cof = κ →
    ∀ (μ : Cardinal.{0}), Order.succ ν ≤ μ →
    ∀ (α : Type) [LinearOrder α] [WellFoundedLT α], #α = μ →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 2 ∧ H.coe.chromaticCardinal = κ :=
  theorem_S
