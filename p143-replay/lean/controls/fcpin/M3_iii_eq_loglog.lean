import FcPin143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M3: FC's part (iii) claimed equal to our copy with log n replaced by log log n. Must be rejected.
theorem control : (type_of% @Erdos143.erdos_143.parts.iii) =
    (∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log (Real.log n))) := by
  rfl

end Replay143
