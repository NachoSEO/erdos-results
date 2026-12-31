import Bridge143

open Filter Finset
open scoped Topology

namespace Replay143

-- placeholder control P0: the unchanged statement of part (iii) closed by sorry; #print axioms must list sorryAx.
theorem control : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n) := by
  sorry

end Replay143

#print axioms Replay143.control
