import Bridge143LtS

open Filter Finset
open scoped Topology

namespace Replay143

-- control M4 (part ii): the outer negation removed, giving the original question (false: this is what LtS disproves). Must be rejected.
theorem control :
    ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x) := by
  exact OMA.disproof

end Replay143
