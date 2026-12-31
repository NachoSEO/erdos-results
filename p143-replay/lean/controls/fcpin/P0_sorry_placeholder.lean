import FcPin143

open Filter Finset
open scoped Topology

namespace Replay143

-- placeholder control P0: the unchanged reduction statement closed by sorry; #print axioms must list sorryAx.
theorem control
    (kll : ∀ (A : Set ℝ) (_hA : Erdos143.WellSeparatedSet A),
      Tendsto (fun x : ℝ => (∑' α : ↑(A ∩ Set.Icc (1 : ℝ) x), (1 : ℝ) / (α : ℝ)) / Real.log x)
        atTop (nhds 0)) :
    type_of% @Erdos143.erdos_143.parts.iii := by
  sorry

end Replay143

#print axioms Replay143.control
