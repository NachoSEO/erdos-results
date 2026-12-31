import Bridge143LtS

open Filter Finset
open scoped Topology

namespace Replay143

-- control M2 (part i): liminf replaced by limsup (false: primitive sets of integers with positive upper density exist, Besicovitch 1934). Must be rejected.
theorem control : ∀ (A : Set ℝ), WellSeparatedSet A →
    limsup (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0 := by
  exact OMA.solution

end Replay143
