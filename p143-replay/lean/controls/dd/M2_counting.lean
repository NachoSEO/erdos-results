import Bridge143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M2: the reciprocal sum replaced by the counting function; false (A = the primes). Must be rejected.
theorem control : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), (1 : ℝ)) =o[atTop] (fun n : ℕ ↦ Real.log n) := by
  intro A hA
  exact Replay143Reduction.reduction hA.1 (one_le_abs_sub hA) (Erdos143.erdos_143_log_sum A hA)

end Replay143
