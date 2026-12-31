import Bridge143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M4 (second route to part i): liminf = 0 replaced by liminf = 1. Must be rejected.
theorem control : ∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 1 := by
  exact Erdos143.erdos_143.parts.i

end Replay143
