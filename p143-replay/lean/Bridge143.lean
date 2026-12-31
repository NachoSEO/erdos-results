/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic) for this replay.

The definition `WellSeparatedSet` and the statements of `erdos_143.parts.iii` and `erdos_143.parts.i`
below are copied byte for byte from google-deepmind/formal-conjectures,
FormalConjectures/ErdosProblems/143.lean at commit 384a0d0e79b08027ae992a3feda8fa75c794806a
(Copyright 2025 The Formal Conjectures Authors, Apache License 2.0).
-/
import Erdos143
import Reduction143

/-!
# Erdős #143, part (iii), and a second route to part (i)

Environment: DanDaDaDanDan/lean @ ed285fe (Lean v4.33.1, Mathlib 0df444a), whose `Erdos143` modules
prove Theorem 1 of Koukoulopoulos–Lamzouri–Lichtman (arXiv:2502.09539) as `Erdos143.erdos_143_log_sum`,
and Formal Conjectures' part (i) as `Erdos143.erdos_143.parts.i`.

* `Replay143.erdos_143.parts.iii`: Formal Conjectures main's part (iii), from `Erdos143.erdos_143_log_sum`
  and our `Replay143Reduction.reduction`. This is the new Lean of this replay: we found no other Lean
  proof of FC's `erdos_143.parts.iii`.
* `Replay143.erdos_143.parts.i`: FC main's part (i), closed by DanDaDaDanDan's own theorem (a second
  route; the Left to Solve route is in `Bridge143LtS.lean`).
-/

open Filter Finset
open scoped Topology

namespace Replay143

/--
Let $A \subseteq (1, \infty)$ be a countably infinite set such that for all $x\neq y\in A$ and
integers $k \geq 1$ we have $|kx - y| \geq 1$.
-/
def WellSeparatedSet (A : Set ℝ) : Prop :=
  (A ⊆ (Set.Ioi (1 : ℝ))) ∧ Set.Infinite A ∧ Set.Countable A ∧
  (∀ x ∈ A, ∀ y ∈ A, x ≠ y → (∀ k ≥ (1 : ℕ), 1 ≤ |k * x - y|))

/-- Our copy of FC's definition is DanDaDaDanDan's definition (both are FC's text). -/
theorem wellSeparatedSet_eq : WellSeparatedSet = Erdos143.WellSeparatedSet := rfl

/-- The case `k = 1`: distinct points are at distance at least 1. -/
theorem one_le_abs_sub {A : Set ℝ} (hA : WellSeparatedSet A) :
    ∀ x ∈ A, ∀ y ∈ A, x ≠ y → 1 ≤ |x - y| := fun x hx y hy hxy => by
  simpa using hA.2.2.2 x hx y hy hxy 1 le_rfl

/--
Or
$$
\sum_{\substack{x < n \\ x \in A}} \frac{1}{x} = o(\log n)?
$$

This was proved by Koukoulopoulos, Lamzouri, and Lichtman [KLL25].
-/
theorem erdos_143.parts.iii : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n) := by
  intro A hA
  exact Replay143Reduction.reduction hA.1 (one_le_abs_sub hA) (Erdos143.erdos_143_log_sum A hA)

/-- Part (i), by DanDaDaDanDan's own proof. -/
theorem erdos_143.parts.i : ∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0 := by
  exact Erdos143.erdos_143.parts.i

end Replay143

#print axioms Erdos143.erdos_143_log_sum
#print axioms Erdos143.erdos_143.parts.i
#print axioms Replay143Reduction.reduction
#print axioms Replay143.erdos_143.parts.iii
#print axioms Replay143.erdos_143.parts.i
