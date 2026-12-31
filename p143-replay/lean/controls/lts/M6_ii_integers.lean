import Bridge143LtS

open Filter Finset
open scoped Topology

namespace Replay143

-- control M6 (part ii): A restricted to integer sets, which are then primitive; false by Erdős (1935), for whom the sum converges for primitive sets. Must be rejected.
theorem control :
    ¬ ∀ (A : Set ℝ), WellSeparatedSet A ∧ A ⊆ Set.range ((↑) : ℕ → ℝ) → Summable fun (x : A) ↦ 1 / (x * Real.log x) := by
  exact OMA.disproof

end Replay143
