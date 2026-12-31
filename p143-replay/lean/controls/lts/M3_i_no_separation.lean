import Bridge143LtS

open Filter Finset
open scoped Topology

namespace Replay143

-- control M3 (part i): well-separated replaced by A ⊆ (1, ∞); false (A = {2, 3, 4, ...} has density 1). Must be rejected.
theorem control : ∀ (A : Set ℝ), A ⊆ Set.Ioi 1 →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0 := by
  exact OMA.solution

end Replay143
