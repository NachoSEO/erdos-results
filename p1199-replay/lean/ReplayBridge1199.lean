/-
Replay bridge for Erdős Problem #1199 (NOT OUR PROOF).

The theorem `Erdos1199.erdos_1199` used below is Mira Leung's Lean formalization
(miraleung/formal-conjectures-proofs @ fe89b6601e7a779f9a0a9832644ef2b1dbdcad17, folder erdos-1199,
registered as PALOMAR-2026-12-09-000064) of the proof by Wen Huang, Zhengxing Lian, Song Shao,
Rongzhong Xiao, Leiye Xu and Shuhao Zhang, "An affirmative answer to Owings's sumset question",
arXiv:2607.17333.

What this file adds: the Formal Conjectures statement, copied word for word from
google-deepmind/formal-conjectures @ 384a0d0e79b08027ae992a3feda8fa75c794806a,
FormalConjectures/ErdosProblems/1199.lean (theorem `erdos_1199`), stated in a fresh namespace and
closed by Leung's theorem; two short corollaries that restate it in the problem's own terms
(positive integers; a partition into two classes); and two lemmas showing that the tampered
statements of controls M2 and M3 are false.

Copyright (c) 2026 Nacho Mascort. MIT License (this file only).
-/
import Mathlib
import Solution

namespace Replay1199

open Pointwise

/-- The Formal Conjectures statement of Erdős #1199 (FC main 384a0d0), verbatim. -/
theorem erdos_1199 :
    ∀ (color : ℕ → Fin 2), ∃ (A : Set ℕ),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m := by
  exact Erdos1199.erdos_1199

/-- Positive integers. Lean's `ℕ` contains `0`; the problem colours the positive integers. Removing
`0` from `A` keeps it infinite and only shrinks `A + A`, so `A` can be taken inside `{1, 2, …}`.
Every element of `A + A` is then at least 2, so the colours of `0` and `1` play no role and the
statement is the problem for colourings of the positive integers. -/
theorem erdos_1199_pos (color : ℕ → Fin 2) :
    ∃ A : Set ℕ, A.Infinite ∧ (∀ a ∈ A, 0 < a) ∧
      ∀ n ∈ A + A, ∀ m ∈ A + A, color n = color m := by
  obtain ⟨A, hA, hmono⟩ := erdos_1199 color
  refine ⟨A \ {0}, hA.sdiff (Set.finite_singleton 0), ?_, ?_⟩
  · intro a ha
    exact Nat.pos_of_ne_zero fun h => ha.2 (by simp [h])
  · have hsub : (A \ {0}) + (A \ {0}) ⊆ A + A := Set.add_subset_add Set.sdiff_subset Set.sdiff_subset
    exact fun n hn m hm => hmono n (hsub hn) m (hsub hm)

/-- The shape of Theorem 1.1 of Huang–Lian–Shao–Xiao–Xu–Zhang: for every partition of `ℕ` into a
set `C` and its complement, some infinite `B` has `B + B` inside one of the two classes. This is
over Lean's `ℕ`, which contains `0`; the paper's `ℕ` is `{1, 2, …}`. `erdos_1199_pos` is the form
that keeps `0` out. -/
theorem erdos_1199_partition (C : Set ℕ) :
    ∃ B : Set ℕ, B.Infinite ∧ (B + B ⊆ C ∨ B + B ⊆ Cᶜ) := by
  classical
  obtain ⟨B, hB, hmono⟩ := erdos_1199 (fun n => if n ∈ C then 0 else 1)
  obtain ⟨b, hb⟩ := hB.nonempty
  have hbb : b + b ∈ B + B := Set.add_mem_add hb hb
  refine ⟨B, hB, ?_⟩
  by_cases hc : b + b ∈ C
  · left
    intro n hn
    by_contra hnC
    have h := hmono n hn (b + b) hbb
    simp [hnC, hc] at h
  · right
    intro n hn
    rw [Set.mem_compl_iff]
    intro hnC
    have h := hmono n hn (b + b) hbb
    simp [hnC, hc] at h

/-- Control: the statement of `controls/M2_distinct_colours.lean` (`=` replaced by `≠`) is false:
take `n = m`. -/
theorem ne_variant_is_false :
    ¬ (∀ (color : ℕ → Fin 2), ∃ (A : Set ℕ),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n ≠ color m) := by
  intro h
  obtain ⟨A, hA, hne⟩ := h (fun _ => 0)
  obtain ⟨a, ha⟩ := hA.nonempty
  exact hne (a + a) (Set.add_mem_add ha ha) (a + a) (Set.add_mem_add ha ha) rfl

/-- Control: the statement of `controls/M3_swapped_quantifiers.lean` (one set `A` for every
colouring) is false: colour `a + a` differently from everything else. -/
theorem swapped_variant_is_false :
    ¬ (∃ (A : Set ℕ), ∀ (color : ℕ → Fin 2),
    A.Infinite ∧ ∀ n ∈ (A+A), ∀ m ∈ (A+A), color n = color m) := by
  rintro ⟨A, hA⟩
  obtain ⟨hinf, -⟩ := hA (fun _ => 0)
  obtain ⟨a, ha⟩ := hinf.nonempty
  obtain ⟨b, hbA, hba⟩ := (hinf.sdiff (Set.finite_singleton a)).nonempty
  obtain ⟨-, hmono⟩ := hA (fun n => if n = a + a then 1 else 0)
  have h := hmono (a + b) (Set.add_mem_add ha hbA) (a + a) (Set.add_mem_add ha ha)
  have hab : b ≠ a := fun h' => hba (by simp [h'])
  simp [hab] at h

end Replay1199

#print axioms Erdos1199.erdos_1199
#print axioms Erdos1199Proof.erdos_1199_proof
#print axioms Replay1199.erdos_1199
#print axioms Replay1199.erdos_1199_pos
#print axioms Replay1199.erdos_1199_partition
#print axioms Replay1199.ne_variant_is_false
#print axioms Replay1199.swapped_variant_is_false
