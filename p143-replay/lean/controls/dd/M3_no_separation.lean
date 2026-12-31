import Bridge143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M3: well-separated replaced by A ⊆ (1, ∞); false (A = {2, 3, 4, ...}, reciprocal sum about log n). Must be rejected.
theorem control : ∀ (A : Set ℝ), A ⊆ Set.Ioi 1 →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n) := by
  intro A hA
  exact Replay143Reduction.reduction hA.1 (one_le_abs_sub hA) (Erdos143.erdos_143_log_sum A hA)

end Replay143
