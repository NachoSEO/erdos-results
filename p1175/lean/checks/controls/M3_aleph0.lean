import ShiftGraph1175
open Cardinal ShiftGraph1175
/-! Tampered: hypothesis `ℵ₀ < κ` replaced by `ℵ₀ ≤ κ` and `κ.IsRegular` dropped; the proof term no longer fits. Must be rejected. -/
theorem shiftGraph1175_control :
    ∀ (κ : Cardinal.{0}), ℵ₀ ≤ κ →
    ∀ (ν : Cardinal.{0}), κ ^< κ ≤ ν → ν.ord.cof = κ →
    ∀ (μ : Cardinal.{0}), Order.succ ν ≤ μ →
    ∀ (α : Type) [LinearOrder α] [WellFoundedLT α], #α = μ →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  theorem_S
