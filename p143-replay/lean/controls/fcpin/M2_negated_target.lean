import FcPin143

open Filter Finset
open scoped Topology

namespace Replay143

-- control M2: the target replaced by the negation of FC's part (iii). Must be rejected.
theorem control
    (kll : ∀ (A : Set ℝ) (_hA : Erdos143.WellSeparatedSet A),
      Tendsto (fun x : ℝ => (∑' α : ↑(A ∩ Set.Icc (1 : ℝ) x), (1 : ℝ) / (α : ℝ)) / Real.log x)
        atTop (nhds 0)) :
    ¬ type_of% @Erdos143.erdos_143.parts.iii := by
  intro A hA
  exact Replay143Reduction.reduction hA.1
    (fun x hx y hy hxy => by simpa using hA.2.2.2 x hx y hy hxy 1 le_rfl) (kll A hA)

end Replay143
