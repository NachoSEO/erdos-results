/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import Sierpinski1175.Chromatic
import Mathlib.SetTheory.Cardinal.Pigeonhole
import Mathlib.Tactic.Order

/-!
# The Erdős–Rado graph: triangle-free, `κ` vertices, chromatic number `κ`

Lemma B needs a triangle-free graph `E` on `κ` with `χ(E) = κ` (Erdős–Rado 1960). This file proves
that the graph `erdosRadoGraph α` on the increasing triples of a linear order `α` of order type `κ`
(`κ` regular) is one, following the proof of Theorem 3.15 in C. Reiher, *Graphs of large girth*
(arXiv:2403.13571):

* no triangles (`erdosRadoGraph_cliqueFree`): orient each edge from the triple with the smaller
  least element; a cyclic triangle is impossible, and a transitive one `p → q → r`, `p → r` gives
  `p.c < q.b < r.a < p.c`;
* `χ ≥ κ` (`le_mk_of_coloring`): given a colouring `f` with fewer than `κ` colours, pigeonhole
  (regularity of `κ`) gives `g(a₀, a₁)` taken by `f(a₀, a₁, a)` for `κ` many `a`, then `m(a₀)` taken
  by `g(a₀, a)` for `κ` many `a`, then a colour `k` taken by `m` on `κ` many points; choosing
  `a₀ < ⋯ < a₅` greedily makes the edge `{a₀, a₁, a₃}`–`{a₂, a₄, a₅}` monochromatic.
-/

open Cardinal Set

universe u

namespace Sierpinski1175

section Large

variable {α : Type u} [LinearOrder α] {κ : Cardinal.{u}}

/-- In an order of type `κ` (`κ` infinite), every final segment `Ioi b` has at least `κ`
elements. -/
theorem le_mk_Ioi (hκ : ℵ₀ ≤ κ) (hα : #α = κ) (hIio : ∀ b : α, #(Iio b) < κ) (b : α) :
    κ ≤ #(Ioi b) := by
  by_contra! hlt
  have hIic : #(Iic b) < κ := by
    rw [← Iio_insert]
    exact (mk_insert_le).trans_lt (add_lt_of_lt hκ (hIio b) (one_lt_aleph0.trans_le hκ))
  have : #α ≤ #(Iic b) + #(Ioi b) := by
    rw [← mk_univ, ← Iic_union_Ioi (a := b)]
    exact mk_union_le _ _
  exact absurd (hα ▸ this) (not_le.2 (add_lt_of_lt hκ hIic hlt))

/-- In an order of type `κ`, a set with at least `κ` elements is unbounded. -/
theorem exists_gt_of_le_mk (hκ : ℵ₀ ≤ κ) (hIio : ∀ b : α, #(Iio b) < κ) {L : Set α}
    (hL : κ ≤ #L) (b : α) : ∃ x ∈ L, b < x := by
  by_contra! h
  have hsub : L ⊆ Iic b := fun x hx => h x hx
  have hIic : #(Iic b) < κ := by
    rw [← Iio_insert]
    exact (mk_insert_le).trans_lt (add_lt_of_lt hκ (hIio b) (one_lt_aleph0.trans_le hκ))
  exact absurd (hL.trans (mk_le_mk_of_subset hsub)) (not_le.2 hIic)

/-- A set with at least `κ > 0` elements is nonempty. -/
theorem nonempty_of_le_mk {β : Type u} (hκ : ℵ₀ ≤ κ) {L : Set β} (hL : κ ≤ #L) :
    L.Nonempty := by
  rw [← Set.nonempty_coe_sort, ← mk_ne_zero_iff]
  exact ((aleph0_pos.trans_le hκ).trans_le hL).ne'

/-- Pigeonhole: a map on a set with at least `κ` elements (`κ` regular) into fewer than `κ` colours
has a colour class with at least `κ` elements. -/
theorem exists_le_mk_fiber {β : Type u} (hreg : κ.IsRegular) {L : Set β} (hL : κ ≤ #L)
    {C : Type u}
    (f : ∀ x ∈ L, C) (hC : #C < κ) : ∃ c : C, κ ≤ #{x | ∃ h : x ∈ L, f x h = c} := by
  obtain ⟨c, hc⟩ := infinite_pigeonhole_card (fun x : L => f x.1 x.2) κ hL hreg.aleph0_le
    (by rwa [hreg.cof_ord])
  refine ⟨c, hc.trans (mk_le_of_injective (f := fun x => ⟨x.1.1, x.1.2, x.2⟩) ?_)⟩
  intro x y hxy
  have h := congrArg Subtype.val hxy
  simp only at h
  exact Subtype.ext (Subtype.ext h)

end Large

variable {α : Type u} [LinearOrder α]

theorem erdosRadoGraph_adj {s t : Triple α} :
    (erdosRadoGraph α).Adj s t ↔ ErdosRadoArrow s t ∨ ErdosRadoArrow t s :=
  Iff.rfl

/-- The Erdős–Rado graph is triangle-free. -/
theorem erdosRadoGraph_cliqueFree : (erdosRadoGraph α).CliqueFree 3 := by
  classical
  intro T hT
  rw [SimpleGraph.is3Clique_iff] at hT
  obtain ⟨x, y, z, hxy, hxz, hyz, -⟩ := hT
  have := x.hab; have := x.hbc; have := y.hab; have := y.hbc; have := z.hab; have := z.hbc
  simp only [erdosRadoGraph_adj, ErdosRadoArrow] at hxy hxz hyz
  rcases hxy with h1 | h1 <;> rcases hxz with h2 | h2 <;> rcases hyz with h3 | h3 <;> order

/-- The triples of `α` inject into `α × α × α`. -/
theorem mk_triple_le : #(Triple α) ≤ #α * (#α * #α) := by
  have : #(Triple α) ≤ #(α × α × α) :=
    mk_le_of_injective (f := fun t => (t.a, t.b, t.c)) fun s t h => by
      simp only [Prod.mk.injEq] at h
      exact Triple.ext h.1 h.2.1 h.2.2
  simpa [mk_prod] using this

/-- **The lower bound.** In an order of type `κ` (`κ` regular), every proper colouring of the
Erdős–Rado graph uses at least `κ` colours. -/
theorem le_mk_of_coloring {κ : Cardinal.{u}} (hreg : κ.IsRegular) (hα : #α = κ)
    (hIio : ∀ b : α, #(Iio b) < κ) (C : Type u) (f : (erdosRadoGraph α).Coloring C) :
    κ ≤ #C := by
  have hκ := hreg.aleph0_le
  by_contra! hC
  let F : ∀ a b c : α, a < b → b < c → C := fun a b c h1 h2 => f ⟨a, b, c, h1, h2⟩
  -- `g a₀ a₁`: a colour of `f(a₀, a₁, a)` for `κ` many `a > a₁`
  have hg : ∀ a₀ a₁ (h : a₀ < a₁), ∃ k : C, κ ≤ #{a | ∃ h' : a ∈ Ioi a₁, F a₀ a₁ a h h' = k} :=
    fun a₀ a₁ h => exists_le_mk_fiber hreg (le_mk_Ioi hκ hα hIio a₁) (fun a h' => F a₀ a₁ a h h') hC
  choose g hg using hg
  -- `m a₀`: a colour of `g(a₀, a)` for `κ` many `a > a₀`
  have hm : ∀ a₀, ∃ k : C, κ ≤ #{a | ∃ h : a ∈ Ioi a₀, g a₀ a h = k} :=
    fun a₀ => exists_le_mk_fiber hreg (le_mk_Ioi hκ hα hIio a₀) (fun a h => g a₀ a h) hC
  choose m hm using hm
  -- `k`: a colour of `m a` for `κ` many `a`
  obtain ⟨k, hk⟩ : ∃ k : C, κ ≤ #{a | ∃ _ : a ∈ (univ : Set α), m a = k} :=
    exists_le_mk_fiber hreg (by rw [mk_univ, hα]) (fun a _ => m a) hC
  -- the six points
  obtain ⟨a₀, -, hm₀⟩ := nonempty_of_le_mk hκ hk
  obtain ⟨a₁, ⟨h01, hg₁⟩, -⟩ := exists_gt_of_le_mk hκ hIio (hm a₀) a₀
  obtain ⟨a₂, ⟨-, hm₂⟩, h12⟩ := exists_gt_of_le_mk hκ hIio hk a₁
  obtain ⟨a₃, ⟨h13, hf₃⟩, h23⟩ := exists_gt_of_le_mk hκ hIio (hg a₀ a₁ h01) a₂
  obtain ⟨a₄, ⟨h24, hg₄⟩, h34⟩ := exists_gt_of_le_mk hκ hIio (hm a₂) a₃
  obtain ⟨a₅, ⟨h45, hf₅⟩, -⟩ := exists_gt_of_le_mk hκ hIio (hg a₂ a₄ h24) a₄
  -- the edge `{a₀, a₁, a₃}`–`{a₂, a₄, a₅}` is monochromatic
  have hadj : (erdosRadoGraph α).Adj ⟨a₀, a₁, a₃, h01, h13⟩ ⟨a₂, a₄, a₅, h24, h45⟩ :=
    Or.inl ⟨h12, h23, h34⟩
  exact f.valid hadj (show F a₀ a₁ a₃ h01 h13 = F a₂ a₄ a₅ h24 h45 by
    rw [hf₃, hg₁, hm₀, hf₅, hg₄, hm₂])

/-- **The Erdős–Rado theorem** for regular `κ`. -/
theorem erdos_rado : ErdosRado.{u} := by
  intro κ hreg α _ hα hIio
  have hκ := hreg.aleph0_le
  have hle : #(Triple α) ≤ κ := by
    have := mk_triple_le (α := α)
    rwa [hα, mul_eq_self hκ, mul_eq_self hκ] at this
  have hlow : κ ≤ (erdosRadoGraph α).chromaticCardinal :=
    le_chromaticCardinal _ (selfColoring _) (le_mk_of_coloring hreg hα hIio)
  have hup := chromaticCardinal_le_mk (erdosRadoGraph α)
  exact ⟨le_antisymm hle (hlow.trans hup), erdosRadoGraph_cliqueFree,
    le_antisymm (hup.trans hle) hlow⟩

end Sierpinski1175
