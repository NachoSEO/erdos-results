/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import Sierpinski1175.Chromatic

/-!
# Lemma B (the blow-up lemma)

This file proves `Sierpinski1175.LemmaB` (NOTES §2) following the paper proof:

* `column v`: the column `ξ` with `v ∈ A ξ` of a vertex `v` of the blow-up (unique, since the columns
  are disjoint); it is a graph homomorphism from the blow-up to `E` (`adj_column`).
* triangles: a triangle of the blow-up maps to a triangle of `E` (`blowUp_cliqueFree_of_E`); if `G`
  is triangle-free, so is its subgraph (`blowUp_cliqueFree_of_G`);
* `χ(H) ≤ κ`: colour `v` by `e (column v)` for a proper `κ`-colouring `e` of `E`;
* `χ(H) ≥ κ`: if `d` colours `H` with fewer than `κ` colours, by `κ`-completeness some colour class
  `n ξ` is positive in each column; `ξ ↦ n ξ` is not a proper colouring of `E`, so `n ξ = n ξ'` on
  some edge `ξξ'` of `E`, and density gives a monochromatic edge of `H`.
-/

open Cardinal Set Function

universe u

namespace Sierpinski1175

variable {V ι : Type u} {G : SimpleGraph V} {E : SimpleGraph ι} {A : ι → Set V}

theorem blowUp_adj {x y : V} :
    (blowUp G E A).Adj x y ↔ G.Adj x y ∧ ∃ ξ ξ', E.Adj ξ ξ' ∧ x ∈ A ξ ∧ y ∈ A ξ' :=
  Iff.rfl

/-- The column of a vertex of the blow-up. -/
noncomputable def column (v : (blowUp G E A).verts) : ι :=
  (mem_iUnion.1 v.2).choose

theorem mem_column (v : (blowUp G E A).verts) : (v : V) ∈ A (column v) :=
  (mem_iUnion.1 v.2).choose_spec

theorem column_eq (hdisj : Pairwise (Disjoint on A)) {v : (blowUp G E A).verts} {ξ : ι}
    (h : (v : V) ∈ A ξ) : column v = ξ := by
  by_contra hne
  exact Set.disjoint_left.1 (hdisj hne) (mem_column v) h

/-- The column map is a homomorphism from the blow-up to `E`. -/
theorem adj_column (hdisj : Pairwise (Disjoint on A)) {v w : (blowUp G E A).verts}
    (h : (blowUp G E A).coe.Adj v w) : E.Adj (column v) (column w) := by
  obtain ⟨-, ξ, ξ', hE, hv, hw⟩ := h
  rw [column_eq hdisj hv, column_eq hdisj hw]
  exact hE

/-- **Lemma B, triangles (first case).** If `E` is triangle-free, so is the blow-up. -/
theorem blowUp_cliqueFree_of_E (hdisj : Pairwise (Disjoint on A)) (hE3 : E.CliqueFree 3) :
    (blowUp G E A).coe.CliqueFree 3 := by
  classical
  intro t ht
  rw [SimpleGraph.is3Clique_iff] at ht
  obtain ⟨a, b, c, hab, hac, hbc, -⟩ := ht
  exact hE3 _ (SimpleGraph.is3Clique_triple_iff.2
    ⟨adj_column hdisj hab, adj_column hdisj hac, adj_column hdisj hbc⟩)

/-- **Lemma B, triangles (second case).** If `G` is triangle-free, so is the blow-up. -/
theorem blowUp_cliqueFree_of_G (hG3 : G.CliqueFree 3) : (blowUp G E A).coe.CliqueFree 3 := by
  classical
  intro t ht
  rw [SimpleGraph.is3Clique_iff] at ht
  obtain ⟨a, b, c, hab, hac, hbc, -⟩ := ht
  exact hG3 _ (SimpleGraph.is3Clique_triple_iff.2 ⟨hab.1, hac.1, hbc.1⟩)

/-- **Lemma B, chromatic number.** -/
theorem blowUp_chromaticCardinal (hdisj : Pairwise (Disjoint on A)) {κ : Cardinal.{u}}
    {I : ι → Set (Set V)} (hI : ∀ ξ, IsCompleteIdeal κ (I ξ)) (hA : ∀ ξ, A ξ ∉ I ξ)
    (hE : E.chromaticCardinal = κ)
    (hdense : ∀ ξ ξ', E.Adj ξ ξ' → ∀ B ⊆ A ξ, B ∉ I ξ → ∀ B' ⊆ A ξ', B' ∉ I ξ' →
      ∃ x ∈ B, ∃ y ∈ B', G.Adj x y) :
    (blowUp G E A).coe.chromaticCardinal = κ := by
  obtain ⟨C, hC, ⟨e⟩⟩ := exists_coloring_mk_eq E
  -- the upper bound: colour each vertex by the `e`-colour of its column
  let c : (blowUp G E A).coe.Coloring C :=
    SimpleGraph.Coloring.mk (fun v => e (column v)) fun h => e.valid (adj_column hdisj h)
  refine le_antisymm ((chromaticCardinal_le_of_coloring _ c).trans (hC.trans hE).le)
    (le_chromaticCardinal _ c fun D d => ?_)
  -- the lower bound
  by_contra! hD
  -- in each column some colour class of `d` is positive
  have hpos : ∀ ξ, ∃ k : D,
      {x | x ∈ A ξ ∧ ∃ h : x ∈ (blowUp G E A).verts, d ⟨x, h⟩ = k} ∉ I ξ := by
    intro ξ
    by_contra! hall
    refine hA ξ ?_
    have hU := (hI ξ).iUnion_mem D _ hD hall
    convert hU using 1
    ext x
    simp only [mem_iUnion, mem_ofPred_eq]
    constructor
    · intro hx
      have hv : x ∈ (blowUp G E A).verts := mem_iUnion.2 ⟨ξ, hx⟩
      exact ⟨d ⟨x, hv⟩, hx, hv, rfl⟩
    · rintro ⟨k, hx, -⟩
      exact hx
  choose n hn using hpos
  -- `n` is not a proper colouring of `E`
  obtain ⟨ξ, ξ', hEξ, hnξ⟩ := exists_adj_eq_of_mk_lt E n (hD.trans_eq hE.symm)
  -- density gives a monochromatic edge of `H`
  obtain ⟨x, ⟨hxA, hxv, hx⟩, y, ⟨hyA, hyv, hy⟩, hxy⟩ :=
    hdense ξ ξ' hEξ _ (fun x hx => hx.1) (hn ξ) _ (fun y hy => hy.1) (hn ξ')
  exact d.valid (v := ⟨x, hxv⟩) (w := ⟨y, hyv⟩) ⟨hxy, ξ, ξ', hEξ, hxA, hyA⟩
    (by rw [hx, hy, hnξ])

/-- **Lemma B** (NOTES §2). -/
theorem lemma_B : LemmaB.{u} := by
  intro κ V ι G E A I hdisj hI hA hE hdense
  exact ⟨blowUp_chromaticCardinal hdisj hI hA hE hdense, blowUp_cliqueFree_of_E hdisj,
    blowUp_cliqueFree_of_G⟩

end Sierpinski1175
