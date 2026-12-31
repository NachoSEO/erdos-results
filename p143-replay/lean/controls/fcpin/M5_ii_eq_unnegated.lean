import FcPin143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M5: FC's part (ii) claimed equal to our copy without the negation. Must be rejected.
theorem control : (type_of% @Erdos143.erdos_143.parts.ii) =
    (∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x)) := by
  rfl

end Replay143
