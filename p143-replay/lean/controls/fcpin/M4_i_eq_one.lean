import FcPin143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M4: FC's part (i) claimed equal to our copy with liminf = 1. Must be rejected.
theorem control : (type_of% @Erdos143.erdos_143.parts.i) =
    (∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 1) := by
  rfl

end Replay143
