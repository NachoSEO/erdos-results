import Bridge143LtS

open Filter Finset
open scoped Topology

namespace Replay143

-- control M5 (part ii): the weight squared; the negated statement is then false (a 1-separated set has at most one point in (1, 2), and 1/(x log x)^2 is summable over the rest). Must be rejected.
theorem control :
    ¬ ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x) ^ 2 := by
  exact OMA.disproof

end Replay143
