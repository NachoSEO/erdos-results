/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import ShiftGraph1175.Defs
import Mathlib.Tactic.Order

/-!
# Theorem S: shift graphs have triangle-free subgraphs of every regular uncountable chromatic
cardinal

This file proves `ShiftGraph1175.TheoremS` (README §3.1) following the paper proof:

* `subgraphOf c`: the subgraph `H_c` of `Sh_2(α)` that keeps the edges `{(a,b),(b,c)}` with
  `c(a,b) ≠ c(b,c)`; it is triangle-free (`cliqueFree_three`) because `Sh_2(α)` is
  (`shiftGraph_not_triangle`), and `c` properly colours it (`colouringOf`).
* `lowPart α ν`: the elements of `α` with at most `ν` predecessors. It plays the role of `ν⁺`
  inside `α` (the paper first restricts to `μ = ν⁺`; here we keep all of `α` and only look at
  `lowPart`): every `b ∈ lowPart α ν` has `#(Iio b) ≤ ν`, and `ν < #(lowPart α ν)` as soon as
  `ν < #α` (`lt_mk_lowPart`).
* `claim1`: the Erdős–Hajnal–Rado colouring `c(a,b) = π(e_b(a))` takes `κ` values on the pairs of
  every `X ⊆ lowPart α ν` with `#X ≥ ν⁺`.
* `claim2`: for any colouring `c` into a set of size `κ` with the property of Claim 1, and
  `κ^{<κ} ≤ ν`, the subgraph `H_c` admits no proper colouring with fewer than `κ` colours
  (pattern counting and pigeonhole).
* `theorem_S : TheoremS`, and `theorem_S_ord`, the same for `Sh_2(μ)` on the ordinals below the
  initial ordinal of `μ`.
-/

open Cardinal Set Order Function

universe u

namespace ShiftGraph1175

section Shift

variable {α : Type u} [LinearOrder α]

@[simp]
theorem shiftGraph_adj {p q : {p : α × α // p.1 < p.2}} :
    (shiftGraph α).Adj p q ↔ p.1.2 = q.1.1 ∨ q.1.2 = p.1.1 :=
  Iff.rfl

/-- `Sh_2(α)` has no triangle. -/
theorem shiftGraph_not_triangle {p q r : {p : α × α // p.1 < p.2}}
    (hpq : (shiftGraph α).Adj p q) (hpr : (shiftGraph α).Adj p r)
    (hqr : (shiftGraph α).Adj q r) : False := by
  obtain ⟨⟨p1, p2⟩, hp⟩ := p
  obtain ⟨⟨q1, q2⟩, hq⟩ := q
  obtain ⟨⟨r1, r2⟩, hr⟩ := r
  simp only [shiftGraph_adj] at hpq hpr hqr hp hq hr
  rcases hpq with h1 | h1 <;> rcases hpr with h2 | h2 <;> rcases hqr with h3 | h3 <;>
    subst_vars <;> order

/-- The subgraph `H_c` of `Sh_2(α)` defined by a colouring `c` of its vertices: all vertices,
and the edges of `Sh_2(α)` whose two ends get different colours. -/
def subgraphOf {S : Type*} (c : {p : α × α // p.1 < p.2} → S) : (shiftGraph α).Subgraph where
  verts := univ
  Adj p q := (shiftGraph α).Adj p q ∧ c p ≠ c q
  adj_sub h := h.1
  edge_vert _ := mem_univ _
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.symm⟩⟩

theorem subgraphOf_adj {S : Type*} (c : {p : α × α // p.1 < p.2} → S)
    {v w : (subgraphOf c).verts} :
    (subgraphOf c).coe.Adj v w ↔ (shiftGraph α).Adj v.1 w.1 ∧ c v.1 ≠ c w.1 :=
  Iff.rfl

/-- `H_c` is triangle-free, since it is a subgraph of the triangle-free `Sh_2(α)`. -/
theorem cliqueFree_three {S : Type*} (c : {p : α × α // p.1 < p.2} → S) :
    (subgraphOf c).coe.CliqueFree 3 := by
  intro t ht
  rw [SimpleGraph.is3Clique_iff] at ht
  obtain ⟨a, b, d, hab, had, hbd, -⟩ := ht
  rw [subgraphOf_adj] at hab had hbd
  exact shiftGraph_not_triangle hab.1 had.1 hbd.1

/-- `c` properly colours `H_c`. -/
def colouringOf {S : Type*} (c : {p : α × α // p.1 < p.2} → S) :
    (subgraphOf c).coe.Coloring S :=
  SimpleGraph.Coloring.mk (fun v => c v.1) fun h => ((subgraphOf_adj c).1 h).2

end Shift

/-! ### Bounds on `chromaticCardinal` -/

section Chromatic

theorem chromaticCardinal_le_of_coloring {V : Type u} (G : SimpleGraph V) {C : Type u}
    (f : G.Coloring C) : G.chromaticCardinal ≤ #C :=
  csInf_le' ⟨C, rfl, ⟨f⟩⟩

theorem le_chromaticCardinal {V : Type u} (G : SimpleGraph V) {κ : Cardinal.{u}} {C₀ : Type u}
    (f₀ : G.Coloring C₀) (h : ∀ (C : Type u), G.Coloring C → κ ≤ #C) :
    κ ≤ G.chromaticCardinal :=
  le_csInf ⟨#C₀, C₀, rfl, ⟨f₀⟩⟩ (by rintro _ ⟨C, rfl, ⟨f⟩⟩; exact h C f)

end Chromatic

/-! ### Cardinal arithmetic helpers -/

section Helpers

/-- A union of at most `ν` sets of size at most `ν` has size at most `ν` (`ν` infinite). -/
theorem mk_iUnion_le_of_le {β ι : Type u} {ν : Cardinal.{u}} (hν : ℵ₀ ≤ ν) (f : ι → Set β)
    (hι : #ι ≤ ν) (hf : ∀ i, #(f i) ≤ ν) : #(⋃ i, f i) ≤ ν :=
  (mk_iUnion_le f).trans <| (mul_le_mul' hι (ciSup_le' hf)).trans (mul_eq_self hν).le

variable {α : Type u} [LinearOrder α]

/-- The elements of `α` with at most `ν` predecessors. -/
def lowPart (α : Type u) [LinearOrder α] (ν : Cardinal.{u}) : Set α := {b | #(Iio b) ≤ ν}

/-- If `ν < #α` then `ν < #(lowPart α ν)`: otherwise the least element outside `lowPart α ν`
would have at most `#(lowPart α ν) ≤ ν` predecessors. -/
theorem lt_mk_lowPart [WellFoundedLT α] {ν : Cardinal.{u}} (hα : ν < #α) :
    ν < #(lowPart α ν) := by
  by_contra! hle
  by_cases hall : ∀ b, b ∈ lowPart α ν
  · have : #α ≤ ν := by
      calc #α = #(univ : Set α) := mk_univ.symm
        _ = #(lowPart α ν) := by rw [eq_univ_of_forall hall]
        _ ≤ ν := hle
    exact absurd hα (not_lt.2 this)
  · push Not at hall
    obtain ⟨b, hb, hmin⟩ := wellFounded_lt.has_min {b | b ∉ lowPart α ν} hall
    apply hb
    show #(Iio b) ≤ ν
    refine le_trans (mk_le_mk_of_subset fun a (ha : a < b) => ?_) hle
    by_contra ha'
    exact hmin a ha' ha

/-- Every element of `lowPart α ν` has at most `ν` elements below or equal to it. -/
theorem mk_Iic_le {ν : Cardinal.{u}} (hν : ℵ₀ ≤ ν) {b : α} (hb : b ∈ lowPart α ν) :
    #(Iic b) ≤ ν := by
  rw [← Iio_insert]
  calc #(insert b (Iio b) : Set α) ≤ #(Iio b) + 1 := mk_insert_le
    _ ≤ ν + 1 := by gcongr; exact hb
    _ = ν := add_one_eq hν

/-- If `X ⊆ lowPart α ν` has more than `ν` elements, then for every `Y ⊆ X` of size at most `ν`
some element of `X` lies above all of `Y`. (In the paper: the `ν`-th element of `X`.) -/
theorem exists_above {ν : Cardinal.{u}} (hν : ℵ₀ ≤ ν) {X Y : Set α} (hX : X ⊆ lowPart α ν)
    (hXc : ν < #X) (hYX : Y ⊆ X) (hY : #Y ≤ ν) : ∃ β ∈ X, ∀ y ∈ Y, y < β := by
  by_contra! hno
  have hsub : X ⊆ ⋃ y : Y, Iic (y : α) := fun b hb => by
    obtain ⟨y, hy, hby⟩ := hno b hb
    exact mem_iUnion.2 ⟨⟨y, hy⟩, hby⟩
  have : #X ≤ ν :=
    (mk_le_mk_of_subset hsub).trans
      (mk_iUnion_le_of_le hν _ hY fun y => mk_Iic_le hν (hX (hYX y.2)))
  exact absurd hXc (not_lt.2 this)

end Helpers

/-! ### Claim 1: the Erdős–Hajnal–Rado colouring -/

section Claim1

variable {α : Type u} [LinearOrder α]

/-- The pairs of elements of `X`, as vertices of `Sh_2(α)`: `[X]^2`. -/
def pairsIn (X : Set α) : Set {p : α × α // p.1 < p.2} := {p | p.1.1 ∈ X ∧ p.1.2 ∈ X}

/-- **Claim 1.** Let `cf ν = κ` with `ν` infinite. There is a colouring `c` of the vertices of
`Sh_2(α)` with a set `S` of `κ` colours such that `c` takes exactly `κ` values on `[X]^2` for every
`X ⊆ lowPart α ν` with `#X ≥ ν⁺`.

The colouring is `c(a, b) = π(e_b(a))`, where `e_b` injects the predecessors of `b` into
`N = ν.ord.ToType` (a well-order of type the initial ordinal of `ν`), and `π : N → S` sends `γ` to
an element `π γ ≥ γ` of a cofinal subset `S ⊆ N` of size `cf ν = κ`. -/
theorem claim1 {κ ν : Cardinal.{u}} (hcf : ν.ord.cof = κ) (hν : ℵ₀ ≤ ν) :
    ∃ (S : Type u) (_ : #S = κ) (c : {p : α × α // p.1 < p.2} → S),
      ∀ X ⊆ lowPart α ν, succ ν ≤ #X → #(c '' pairsIn X) = κ := by
  -- the well-order `N` of type `ν`, a cofinal `S ⊆ N` of size `κ`, and `π`
  have hcofN : Order.cof ν.ord.ToType = κ := by rw [Ordinal.cof_toType, hcf]
  obtain ⟨S, hScof, hS⟩ := Order.exists_cof_eq ν.ord.ToType
  rw [hcofN] at hS
  choose π hπS hπle using hScof
  -- subsets of `N` of size `< κ` are bounded
  have hbdd : ∀ T : Set ν.ord.ToType, #T < κ → ∃ x, ∀ y ∈ T, y < x := by
    intro T hT
    refine not_isCofinal_iff.1 fun hT' => ?_
    exact absurd (Order.cof_le hT') (not_le.2 (hcofN ▸ hT))
  -- the injections `e_b`
  have hN : Nonempty ν.ord.ToType := by
    rw [← mk_ne_zero_iff, mk_ord_toType]
    exact (aleph0_pos.trans_le hν).ne'
  have hE : ∀ b : α, ∃ e : Iio b → ν.ord.ToType, b ∈ lowPart α ν → Injective e := by
    intro b
    by_cases hb : b ∈ lowPart α ν
    · have : #(Iio b) ≤ #ν.ord.ToType := by rw [mk_ord_toType]; exact hb
      obtain ⟨e⟩ := (Cardinal.le_def _ _).1 this
      exact ⟨e, fun _ => e.injective⟩
    · exact ⟨fun _ => Classical.arbitrary _, fun h => absurd h hb⟩
  choose E hE using hE
  -- the colouring
  let c : {p : α × α // p.1 < p.2} → S := fun p => ⟨π (E p.1.2 ⟨p.1.1, p.2⟩), hπS _⟩
  refine ⟨S, hS, c, fun X hX hXc => le_antisymm ((mk_set_le _).trans hS.le) ?_⟩
  -- a set `Y ⊆ X` of size `ν` and some `β ∈ X` above it
  obtain ⟨Y, hYX, hY⟩ := le_mk_iff_exists_subset.1 ((le_succ ν).trans hXc)
  obtain ⟨β, hβX, hβ⟩ :=
    exists_above hν hX ((lt_succ ν).trans_le hXc) hYX hY.le
  -- `Z = e_β[Y]` has size `ν`
  let Z : Set ν.ord.ToType := E β '' (Subtype.val ⁻¹' Y)
  have hZ : #Z = ν := by
    rw [mk_image_eq (hE β (hX hβX)),
      mk_preimage_of_injective_of_subset_range (Subtype.val : Iio β → α) Y Subtype.val_injective
        (fun y hy => ⟨⟨y, hβ y hy⟩, rfl⟩), hY]
  -- if `c` took fewer than `κ` values on `[X]^2`, then `Z` would be bounded in `N`
  by_contra! hsmall
  obtain ⟨x, hx⟩ := hbdd (Subtype.val '' (c '' pairsIn X)) (mk_image_le.trans_lt hsmall)
  have hZx : Z ⊆ Iio x := by
    rintro _ ⟨⟨y, hyβ⟩, hyY, rfl⟩
    have hmem : π (E β ⟨y, hyβ⟩) ∈ Subtype.val '' (c '' pairsIn X) :=
      ⟨c ⟨(y, β), hyβ⟩, ⟨⟨(y, β), hyβ⟩, ⟨hYX hyY, hβX⟩, rfl⟩, rfl⟩
    exact (hπle _).trans_lt (hx _ hmem)
  have hlt : #Z < ν := by
    refine (mk_le_mk_of_subset hZx).trans_lt ?_
    simpa using mk_Iio_lt x
  exact absurd hZ hlt.ne

end Claim1

/-! ### Claim 2: patterns and pigeonhole -/

section Claim2

variable {α : Type u} [LinearOrder α] [WellFoundedLT α]

/-- **Claim 2.** Let `κ` be infinite, `κ^{<κ} ≤ ν`, `ν < #α`, and let `c` colour the vertices of
`Sh_2(α)` with a set `S` of `κ` colours so that `c` takes at least `κ` values on `[X]^2` for every
`X ⊆ lowPart α ν` with `#X ≥ ν⁺` (Claim 1). Then every proper colouring of `H_c` uses at least `κ`
colours.

Proof: let `d` properly colour `H_c` with a set `C` of fewer than `κ` colours. If two
`Sh_2`-adjacent vertices have the same `d`-colour, they are not `H_c`-adjacent, so they have the
same `c`-colour. The *pattern* of `y : α` records, for each `k : C`, the common `c`-colour of the
arcs into `y` with `d`-colour `k` (or `none` if there is no such arc). There are at most
`κ ^ #C ≤ κ^{<κ} ≤ ν` patterns, so some pattern class `X ⊆ lowPart α ν` has size `ν⁺`. On `[X]^2`
the colouring `c` takes only the values stored in that pattern, fewer than `κ`; this contradicts
the hypothesis. -/
theorem claim2 {κ ν : Cardinal.{u}} (hκ : ℵ₀ ≤ κ) (hτ : κ ^< κ ≤ ν) (hν : ℵ₀ ≤ ν)
    (hα : ν < #α) {S : Type u} (hS : #S = κ) (c : {p : α × α // p.1 < p.2} → S)
    (h1 : ∀ X ⊆ lowPart α ν, succ ν ≤ #X → κ ≤ #(c '' pairsIn X))
    (C : Type u) (d : (subgraphOf c).coe.Coloring C) : κ ≤ #C := by
  classical
  by_contra! hC
  let D : {p : α × α // p.1 < p.2} → C := fun p => d ⟨p, mem_univ p⟩
  -- same `d`-colour on an edge of `Sh_2` forces the same `c`-colour
  have hD : ∀ p q, (shiftGraph α).Adj p q → D p = D q → c p = c q := by
    intro p q hpq hDpq
    by_contra hcpq
    exact d.valid (v := ⟨p, mem_univ p⟩) (w := ⟨q, mem_univ q⟩)
      ((subgraphOf_adj c).2 ⟨hpq, hcpq⟩) hDpq
  -- the patterns
  let P : α → C → Option S := fun y k =>
    if h : ∃ q : {p : α × α // p.1 < p.2}, q.1.2 = y ∧ D q = k then some (c h.choose) else none
  have hP : ∀ p : {p : α × α // p.1 < p.2}, P p.1.1 (D p) ≠ none →
      P p.1.1 (D p) = some (c p) := by
    intro p hne
    simp only [P] at hne ⊢
    split_ifs at hne ⊢ with h
    · exact congrArg some (hD _ _ (Or.inl h.choose_spec.1) h.choose_spec.2)
    · exact absurd rfl hne
  have hPin : ∀ p : {p : α × α // p.1 < p.2}, P p.1.2 (D p) ≠ none := by
    intro p
    simp only [P]
    split_ifs with h
    · exact Option.some_ne_none _
    · exact absurd ⟨p, rfl, rfl⟩ h
  -- at most `ν` patterns
  have hpat : #(C → Option S) ≤ ν := by
    rw [← power_def, mk_option, hS, add_one_eq hκ]
    exact (le_powerlt κ hC).trans hτ
  -- pigeonhole: a pattern class of size `ν⁺`
  obtain ⟨P₀, hP₀⟩ : ∃ P₀ : C → Option S, succ ν ≤ #{y | y ∈ lowPart α ν ∧ P y = P₀} := by
    by_contra! hsmall
    have hsub : lowPart α ν ⊆ ⋃ P₀ : C → Option S, {y | y ∈ lowPart α ν ∧ P y = P₀} :=
      fun y hy => mem_iUnion.2 ⟨P y, hy, rfl⟩
    have : #(lowPart α ν) ≤ ν :=
      (mk_le_mk_of_subset hsub).trans
        (mk_iUnion_le_of_le hν _ hpat fun P₀ => lt_succ_iff.1 (hsmall P₀))
    exact absurd (lt_mk_lowPart hα) (not_lt.2 this)
  -- on that class, `c` only takes the values stored in `P₀`
  set X := {y | y ∈ lowPart α ν ∧ P y = P₀} with hXdef
  have hsub : c '' pairsIn X ⊆ Option.some ⁻¹' range P₀ := by
    rintro _ ⟨p, ⟨hy, hβ⟩, rfl⟩
    have hyne : P p.1.1 (D p) ≠ none := by
      rw [hy.2, ← hβ.2]
      exact hPin p
    refine ⟨D p, ?_⟩
    rw [← hy.2]
    exact hP p hyne
  have hle : #(c '' pairsIn X) ≤ #C :=
    (mk_le_mk_of_subset hsub).trans
      ((mk_preimage_of_injective _ _ (Option.some_injective _)).trans mk_range_le)
  exact absurd ((h1 X (fun y hy => hy.1) hP₀).trans hle) (not_le.2 hC)

end Claim2

/-! ### Theorem S -/

/-- **Theorem S.** -/
theorem theorem_S : TheoremS.{u} := by
  intro κ hκ _hreg ν hτ hcf μ hμ α _ _ hα
  have hκν : κ ≤ ν := hcf ▸ Ordinal.cof_ord_le ν
  have hν : ℵ₀ ≤ ν := hκ.le.trans hκν
  have hαν : ν < #α := (lt_succ ν).trans_le (hα ▸ hμ)
  obtain ⟨S, hS, c, hc⟩ := claim1 (α := α) hcf hν
  refine ⟨subgraphOf c, cliqueFree_three c, le_antisymm ?_ ?_⟩
  · rw [← hS]
    exact chromaticCardinal_le_of_coloring _ (colouringOf c)
  · exact le_chromaticCardinal _ (colouringOf c)
      (claim2 hκ.le hτ hν hαν hS c fun X hX hXc => (hc X hX hXc).ge)

/-- **Theorem S** for `Sh_2(μ)` with vertex set the pairs of ordinals below the initial ordinal
of `μ` (as the well-order `μ.ord.ToType`). -/
theorem theorem_S_ord (κ : Cardinal.{u}) (hκ : ℵ₀ < κ) (hreg : κ.IsRegular)
    (ν : Cardinal.{u}) (hτ : κ ^< κ ≤ ν) (hcf : ν.ord.cof = κ)
    (μ : Cardinal.{u}) (hμ : Order.succ ν ≤ μ) :
    ∃ H : (shiftGraph μ.ord.ToType).Subgraph,
      H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  theorem_S κ hκ hreg ν hτ hcf μ hμ μ.ord.ToType (mk_ord_toType μ)

/-! ### The hypotheses can be met, and the threshold form -/

/-- **Non-vacuity.** For every regular `κ` there is an admissible `ν` in Theorem S:
`ν = ℵ_{τ + κ}`, with `τ = κ^{<κ}` and `τ, κ` read as initial ordinals, has `κ^{<κ} ≤ ν` and
`cf ν = cf (τ + κ) = cf κ = κ`. (README §3.1 suggests `ν = τ^{+κ}`, which is the same cardinal
when `τ = ℵ_τ`; any such `ν` works.) -/
theorem exists_admissible_nu (κ : Cardinal.{u}) (hreg : κ.IsRegular) :
    ∃ ν : Cardinal.{u}, κ ^< κ ≤ ν ∧ ν.ord.cof = κ := by
  refine ⟨ℵ_ ((κ ^< κ).ord + κ.ord), ?_, ?_⟩
  · exact (le_aleph_ord _).trans (aleph_le_aleph.2 le_self_add)
  · rw [ord_aleph, Ordinal.cof_omega (Ordinal.isSuccLimit_add _ (isSuccLimit_ord hreg.aleph0_le)),
      Ordinal.cof_add _ fun h => hreg.ne_zero (ord_eq_zero.1 h), hreg.cof_ord]

/-- **Threshold form.** For every regular uncountable `κ` there is a cardinal `μ₀` such that for
every well-order `α` with `#α ≥ μ₀`, the shift graph `Sh_2(α)` has a triangle-free subgraph of
chromatic cardinal exactly `κ`. (Here the threshold is on the size of the index set of the shift
graph, not on its chromatic number: §3.0 of the README, which converts between the two, is not
formalized.) -/
theorem exists_threshold (κ : Cardinal.{u}) (hκ : ℵ₀ < κ) (hreg : κ.IsRegular) :
    ∃ μ₀ : Cardinal.{u}, ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], μ₀ ≤ #α →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ := by
  obtain ⟨ν, hτ, hcf⟩ := exists_admissible_nu κ hreg
  exact ⟨succ ν, fun α _ _ hα => theorem_S κ hκ hreg ν hτ hcf #α hα α rfl⟩

/-- Theorem S at `κ = ℵ₁`, as an example: some `ν` is admissible, and every `Sh_2(α)` with
`#α ≥ ν⁺` has a triangle-free subgraph of chromatic cardinal `ℵ₁`. -/
theorem theorem_S_aleph_one :
    ∃ ν : Cardinal.{u}, ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], succ ν ≤ #α →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = ℵ₁ := by
  obtain ⟨ν, hτ, hcf⟩ := exists_admissible_nu ℵ₁ isRegular_aleph_one
  exact ⟨ν, fun α _ _ hα => theorem_S ℵ₁ aleph0_lt_aleph_one isRegular_aleph_one ν hτ hcf #α hα α rfl⟩

end ShiftGraph1175
