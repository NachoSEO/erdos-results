import Bridge143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M1: o(log n) replaced by o(log log n); false (A = the primes, whose reciprocal sum is about log log n). Must be rejected.
theorem control : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log (Real.log n)) := by
  intro A hA
  exact Replay143Reduction.reduction hA.1 (one_le_abs_sub hA) (Erdos143.erdos_143_log_sum A hA)

end Replay143
