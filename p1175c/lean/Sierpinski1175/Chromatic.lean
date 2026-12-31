/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import Sierpinski1175.Defs

/-!
# Basic facts about `chromaticCardinal`

Upper and lower bounds for FC's `SimpleGraph.chromaticCardinal`, the fact that the infimum in
its definition is attained, monotonicity along subgraphs, and unions of subgraphs with pairwise
disjoint vertex sets.
-/

open Cardinal Set Function

universe u

namespace Sierpinski1175

variable {V : Type u} (G : SimpleGraph V)

/-- A colouring with the colour set `C` bounds the chromatic cardinal by `#C`. -/
theorem chromaticCardinal_le_of_coloring {C : Type u} (f : G.Coloring C) :
    G.chromaticCardinal ≤ #C :=
  csInf_le' ⟨C, rfl, ⟨f⟩⟩

/-- If some colouring exists and every colouring uses at least `κ` colours, then
`κ ≤ chromaticCardinal`. -/
theorem le_chromaticCardinal {κ : Cardinal.{u}} {C₀ : Type u} (f₀ : G.Coloring C₀)
    (h : ∀ (C : Type u), G.Coloring C → κ ≤ #C) : κ ≤ G.chromaticCardinal :=
  le_csInf ⟨#C₀, C₀, rfl, ⟨f₀⟩⟩ (by rintro _ ⟨C, rfl, ⟨f⟩⟩; exact h C f)

/-- Every graph is coloured by its own vertices. -/
def selfColoring : G.Coloring V :=
  SimpleGraph.Coloring.mk id fun h => G.ne_of_adj h

theorem chromaticCardinal_le_mk : G.chromaticCardinal ≤ #V :=
  chromaticCardinal_le_of_coloring G (selfColoring G)

/-- The infimum defining `chromaticCardinal` is attained: there is a colouring whose colour set has
exactly `chromaticCardinal` elements. -/
theorem exists_coloring_mk_eq :
    ∃ C : Type u, #C = G.chromaticCardinal ∧ Nonempty (G.Coloring C) := by
  have hne : {κ : Cardinal.{u} | ∃ (C : Type u) (_ : #C = κ), Nonempty (G.Coloring C)}.Nonempty :=
    ⟨#V, V, rfl, ⟨selfColoring G⟩⟩
  obtain ⟨C, hC, hf⟩ := csInf_mem hne
  exact ⟨C, hC, hf⟩

/-- A map into fewer than `chromaticCardinal` colours is not a proper colouring: it is constant on
some edge. -/
theorem exists_adj_eq_of_mk_lt {C : Type u} (n : V → C) (hC : #C < G.chromaticCardinal) :
    ∃ x y, G.Adj x y ∧ n x = n y := by
  by_contra! h
  exact absurd (chromaticCardinal_le_of_coloring G (SimpleGraph.Coloring.mk n fun hxy => h _ _ hxy))
    (not_le.2 hC)

/-! ### Subgraphs and disjoint unions -/

section Subgraphs

variable {V : Type u} {G : SimpleGraph V}

/-- The chromatic number is monotone along subgraphs. -/
theorem chromaticCardinal_coe_mono {H₁ H₂ : G.Subgraph} (h : H₁ ≤ H₂) :
    H₁.coe.chromaticCardinal ≤ H₂.coe.chromaticCardinal := by
  obtain ⟨C, hC, ⟨f⟩⟩ := exists_coloring_mk_eq H₂.coe
  rw [← hC]
  exact chromaticCardinal_le_of_coloring _ (f.comp (SimpleGraph.Subgraph.inclusion h))

variable {ι : Type*} {H : ι → G.Subgraph}

/-- Two members of a family with pairwise disjoint vertex sets that share a vertex are equal. -/
theorem eq_of_mem_verts (hdisj : Pairwise (Disjoint on fun i => (H i).verts)) {i j : ι} {x : V}
    (hi : x ∈ (H i).verts) (hj : x ∈ (H j).verts) : i = j := by
  by_contra hne
  exact Set.disjoint_left.1 (hdisj hne) hi hj

/-- A union of triangle-free subgraphs with pairwise disjoint vertex sets is triangle-free. -/
theorem iSup_cliqueFree_three (hdisj : Pairwise (Disjoint on fun i => (H i).verts))
    (h3 : ∀ i, (H i).coe.CliqueFree 3) : (⨆ i, H i).coe.CliqueFree 3 := by
  classical
  intro t ht
  rw [SimpleGraph.is3Clique_iff] at ht
  obtain ⟨a, b, c, hab, hac, hbc, -⟩ := ht
  obtain ⟨i, hi⟩ := SimpleGraph.Subgraph.iSup_adj.1 hab
  obtain ⟨j, hj⟩ := SimpleGraph.Subgraph.iSup_adj.1 hac
  obtain ⟨k, hk⟩ := SimpleGraph.Subgraph.iSup_adj.1 hbc
  obtain rfl := eq_of_mem_verts hdisj hi.fst_mem hj.fst_mem
  obtain rfl := eq_of_mem_verts hdisj hi.snd_mem hk.fst_mem
  have hab' : (H i).coe.Adj ⟨a, hi.fst_mem⟩ ⟨b, hi.snd_mem⟩ := hi
  have hac' : (H i).coe.Adj ⟨a, hi.fst_mem⟩ ⟨c, hj.snd_mem⟩ := hj
  have hbc' : (H i).coe.Adj ⟨b, hi.snd_mem⟩ ⟨c, hj.snd_mem⟩ := hk
  exact h3 i _ (SimpleGraph.is3Clique_triple_iff.2 ⟨hab', hac', hbc'⟩)

/-- A union of subgraphs with pairwise disjoint vertex sets, each coloured with the same colour set
`C`, is coloured with `C`: no edge joins two members. -/
theorem chromaticCardinal_iSup_le (hdisj : Pairwise (Disjoint on fun i => (H i).verts))
    {C : Type u} (f : ∀ i, (H i).coe.Coloring C) : (⨆ i, H i).coe.chromaticCardinal ≤ #C := by
  classical
  have hmem : ∀ v : (⨆ i, H i).verts, ∃ i, (v : V) ∈ (H i).verts := fun v => by
    have h : (v : V) ∈ ⋃ i, (H i).verts := SimpleGraph.Subgraph.verts_iSup ▸ v.2
    exact Set.mem_iUnion.1 h
  choose idx hidx using hmem
  have hcol : ∀ (v : (⨆ i, H i).verts) (i : ι) (hi : (v : V) ∈ (H i).verts),
      f (idx v) ⟨v, hidx v⟩ = f i ⟨v, hi⟩ := by
    intro v i hi
    obtain rfl := eq_of_mem_verts hdisj (hidx v) hi
    rfl
  refine chromaticCardinal_le_of_coloring _ (SimpleGraph.Coloring.mk
    (fun v => f (idx v) ⟨v, hidx v⟩) fun {v v'} hvv' => ?_)
  obtain ⟨i, hi⟩ := SimpleGraph.Subgraph.iSup_adj.1 hvv'
  rw [hcol v i hi.fst_mem, hcol v' i hi.snd_mem]
  exact (f i).valid hi

end Subgraphs

end Sierpinski1175
