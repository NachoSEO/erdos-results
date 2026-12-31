/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import Sierpinski1175.LemmaB
import Sierpinski1175.ErdosRado
import Sierpinski1175.Chromatic

/-!
# Corollary B2: Sierpiński graphs, and Sierpiński's graph on the reals

This file proves `Sierpinski1175.CorollaryB2`, `Sierpinski1175.SierpinskiReals`,
`Sierpinski1175.SierpinskiRealsAll` and `Sierpinski1175.SierpinskiRealsInduced` (NOTES §3,
README §4.2):

* `exists_wellFoundedOn_gt` (the step "`|B ∖ D| < κ`" of the key claim): if every element of a set
  `S` of size `≥ κ` has fewer than `κ` elements of `S` above it, then `S` contains a reverse
  well-ordered subset of size `≥ κ`. NOTES choose the elements one by one; here the subset is
  written down at once, as the `w`-records `Z = {z ∈ S | z < t for every t ∈ S with w t z}`;
* `small_of_not_exists_strictAnti`: "no strictly decreasing `κ`-sequence in `Y`"
  implies "every reverse well-ordered subset of `Y` has fewer than `κ` elements";
* `exists_adj_of_le_mk` (**key claim**; Erdős–Hajnal 1978, p. 208 and Prop. 2.3): two disjoint
  subsets of `Y` of size `≥ κ` are joined by an edge of the Sierpiński graph;
* `corollary_B2`: split `Y` into `κ` disjoint pieces of size `κ` indexed by the vertices of the
  Erdős–Rado graph, take the ideals of sets of size `< κ`, and apply Lemma B;
* `sierpinski_reals`: `Y` = the first `κ` reals of the well-order; `ℝ` has no strictly decreasing
  uncountable well-ordered sequence (a rational between consecutive terms);
* `exists_subgraph_of_no_decreasing`: every `κ` with `ℵ₀ < κ ≤ #X`, singular included, when `(X, <)`
  has no uncountable strictly decreasing sequence. For singular `κ` the subgraph is the disjoint
  union, over the infinite `μ < κ`, of the B2 subgraphs for `μ⁺` on the elements with exactly `μ`
  `w`-predecessors (README §4.2 uses intervals of the well-order; this is the same idea);
* `sierpinski_reals_all`: the case `ℝ`, for the agreement and the disagreement graph (`ℝ` with the
  reversed order has no uncountable strictly decreasing sequence either);
* `sierpinski_reals_induced`: B2 inside any set of at least `κ` reals.
-/

open Cardinal Set Function
open scoped Ordinal

universe u

namespace Sierpinski1175

section Records

variable {X : Type u} [LinearOrder X] {κ : Cardinal.{u}}

/-- If `w`-later elements of `Z` are always `<`-smaller ("`Z` is `w`-increasing and
`<`-decreasing", a `κ`-antichain of NOTES §4 when `#Z = κ`), then `Z` is reverse well-ordered: on `Z`
the relation `>` is contained in `w`. -/
theorem wellFoundedOn_gt_of_decreasing (w : X → X → Prop) [IsWellOrder X w] {Z : Set X}
    (hZ : ∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) : Z.WellFoundedOn (· > ·) := by
  refine Subrelation.wf (fun {a b} hab => ?_) (InvImage.wf (fun z : Z => (z : X))
    (inferInstance : WellFounded w))
  show w (a : X) b
  rcases trichotomous_of w (a : X) b with h | h | h
  · exact h
  · have hab' : (b : X) < a := hab
    rw [h] at hab'
    exact absurd hab' (lt_irrefl _)
  · exact absurd (hZ b b.2 a a.2 h) (not_lt.2 (le_of_lt hab))

/-- If every element of `S` (with `#S ≥ κ`, `κ` regular) has fewer than `κ` elements of `S` above
it, then the `w`-records `Z = {z ∈ S | z < t for every t ∈ S with w t z}` form a subset of `S` with
at least `κ` elements on which `w`-later elements are `<`-smaller. -/
theorem exists_records (w : X → X → Prop) [IsWellOrder X w] (hreg : κ.IsRegular)
    {S : Set X} (hS : κ ≤ #S) (hup : ∀ x ∈ S, #{y | y ∈ S ∧ x < y} < κ) :
    ∃ Z ⊆ S, (∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) ∧ κ ≤ #Z := by
  have hκ := hreg.aleph0_le
  set Z : Set X := {z | z ∈ S ∧ ∀ t ∈ S, w t z → z < t} with hZdef
  refine ⟨Z, fun z hz => hz.1, fun x hx y hy hxy => hy.2 x hx.1 hxy, ?_⟩
  by_contra! hZ
  -- `U`: the elements of `S` above some record
  set U : Set X := ⋃ z : Z, {s | s ∈ S ∧ (z : X) ≤ s} with hUdef
  have hU : #U < κ := by
    refine (card_iUnion_lt_iff_forall_of_isRegular hreg hZ).2 fun z => ?_
    have hsub : {s | s ∈ S ∧ (z : X) ≤ s} ⊆ insert (z : X) {y | y ∈ S ∧ (z : X) < y} := by
      rintro s ⟨hs, hzs⟩
      rcases hzs.lt_or_eq with h | h
      · exact mem_insert_of_mem _ ⟨hs, h⟩
      · exact h ▸ mem_insert _ _
    exact (mk_le_mk_of_subset hsub).trans_lt ((mk_insert_le).trans_lt
      (add_lt_of_lt hκ (hup z z.2.1) (one_lt_aleph0.trans_le hκ)))
  -- some element of `S` lies outside `U`; the `w`-least one is a record
  have hne : (S \ U).Nonempty := by
    by_contra hem
    rw [not_nonempty_iff_eq_empty, sdiff_eq_empty] at hem
    exact absurd (hS.trans (mk_le_mk_of_subset hem)) (not_le.2 hU)
  have hwf : WellFounded w := inferInstance
  set s := hwf.min (S \ U) hne
  have hs : s ∈ S \ U := hwf.min_mem _ hne
  have hsZ : s ∈ Z := by
    refine ⟨hs.1, fun t ht hts => ?_⟩
    have htU : t ∈ U := by
      by_contra htU
      exact hwf.not_lt_min (S \ U) ⟨ht, htU⟩ hts
    obtain ⟨z, hz⟩ := mem_iUnion.1 htU
    have hsz : s < z := by
      by_contra! hzs
      exact hs.2 (mem_iUnion.2 ⟨z, hs.1, hzs⟩)
    exact hsz.trans_le hz.2
  exact hs.2 (mem_iUnion.2 ⟨⟨s, hsZ⟩, hs.1, le_rfl⟩)

/-- If every element of `S` (with `#S ≥ κ`, `κ` regular) has fewer than `κ` elements of `S` above
it, then `S` has a reverse well-ordered subset with at least `κ` elements (the step "`|B ∖ D| < κ`"
of the key claim of NOTES §3). -/
theorem exists_wellFoundedOn_gt (w : X → X → Prop) [IsWellOrder X w] (hreg : κ.IsRegular)
    {S : Set X} (hS : κ ≤ #S) (hup : ∀ x ∈ S, #{y | y ∈ S ∧ x < y} < κ) :
    ∃ Z ⊆ S, Z.WellFoundedOn (· > ·) ∧ κ ≤ #Z := by
  obtain ⟨Z, hZS, hZ, hZκ⟩ := exists_records w hreg hS hup
  exact ⟨Z, hZS, wellFoundedOn_gt_of_decreasing w hZ, hZκ⟩

end Records

section Bridge

variable {X : Type u} [LinearOrder X] {κ : Cardinal.{u}}

/-- "`Y` contains no strictly decreasing `κ`-sequence" implies "every reverse well-ordered subset
of `Y` has fewer than `κ` elements" (a reverse well-ordered set with at least `κ` elements contains
a copy of `κ^op`: its first `κ` elements in the reversed order). -/
theorem small_of_not_exists_strictAnti {Y : Set X}
    (h : ¬ ∃ f : κ.ord.ToType → X, StrictAnti f ∧ ∀ i, f i ∈ Y) :
    ∀ Z ⊆ Y, Z.WellFoundedOn (· > ·) → #Z < κ := by
  intro Z hZY hwf
  by_contra! hZ
  have hwf' : WellFounded (fun a b : Z => a > b) := hwf
  have : WellFoundedGT Z := hwf'
  have hle : typeLT κ.ord.ToType ≤ typeLT Zᵒᵈ := by
    rw [Ordinal.type_toType, Cardinal.ord_le, Ordinal.card_type]
    exact hZ
  obtain ⟨g⟩ := Ordinal.type_le_iff'.1 hle
  refine h ⟨fun i => ((OrderDual.ofDual (g i) : Z) : X), fun i j hij => ?_,
    fun i => hZY (OrderDual.ofDual (g i)).2⟩
  have : g i < g j := g.map_rel_iff.2 hij
  exact this

end Bridge

section KeyClaim

variable {X : Type u} [LinearOrder X] {w : X → X → Prop} [IsWellOrder X w] {κ : Cardinal.{u}}

omit [IsWellOrder X w] in
theorem sierpinskiGraph_adj {x y : X} :
    (sierpinskiGraph w).Adj x y ↔ (x < y ∧ w x y) ∨ (y < x ∧ w y x) :=
  Iff.rfl

/-- One half of the key claim. If there is no edge between `B` and `B'` (subsets of `Y`, `B` of
size `≥ κ`), then every `y ∈ B'` has fewer than `κ` elements of `B` above it, and some `a ∈ B` has
at least `κ` elements of `B` above it. -/
theorem half_of_no_adj (hreg : κ.IsRegular) {Y : Set X}
    (htype : ∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ)
    (hrev : ∀ Z ⊆ Y, Z.WellFoundedOn (· > ·) → #Z < κ) {B B' : Set X} (hB : B ⊆ Y)
    (hB' : B' ⊆ Y) (hBκ : κ ≤ #B) (hno : ∀ x ∈ B, ∀ y ∈ B', ¬ (sierpinskiGraph w).Adj x y) :
    (∀ y ∈ B', #{x | x ∈ B ∧ y < x} < κ) ∧ ∃ a ∈ B, κ ≤ #{x | x ∈ B ∧ a < x} := by
  refine ⟨fun y hy => ?_, ?_⟩
  · -- `x ∈ B` above `y` (in `<`) must be below `y` in `w`
    refine (mk_le_mk_of_subset fun x hx => ?_).trans_lt (htype y (hB' hy))
    refine ⟨hB hx.1, ?_⟩
    rcases trichotomous_of w x y with h | h | h
    · exact h
    · exact absurd (h ▸ hx.2) (lt_irrefl _)
    · exact absurd (Or.inr ⟨hx.2, h⟩) (hno x hx.1 y hy)
  · by_contra! hsmall
    obtain ⟨Z, hZB, hZwf, hZ⟩ := exists_wellFoundedOn_gt w hreg hBκ hsmall
    exact absurd hZ (not_le.2 (hrev Z (hZB.trans hB) hZwf))

/-- **Key claim of Corollary B2** (Erdős–Hajnal 1978, p. 208 and Prop. 2.3). Let `w` restricted to
`Y` have order type `κ` and let every reverse well-ordered subset of `Y` have fewer than `κ`
elements (`κ` regular). Then any two subsets of `Y` with at least `κ` elements each are joined by
an edge of the Sierpiński graph. (NOTES and README state it for disjoint subsets; disjointness is not
needed.) -/
theorem exists_adj_of_le_mk (hreg : κ.IsRegular) {Y : Set X}
    (htype : ∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ)
    (hrev : ∀ Z ⊆ Y, Z.WellFoundedOn (· > ·) → #Z < κ) {B B' : Set X} (hB : B ⊆ Y)
    (hB' : B' ⊆ Y) (hBκ : κ ≤ #B) (hB'κ : κ ≤ #B') :
    ∃ x ∈ B, ∃ y ∈ B', (sierpinskiGraph w).Adj x y := by
  by_contra! hno
  have hno' : ∀ y ∈ B', ∀ x ∈ B, ¬ (sierpinskiGraph w).Adj y x :=
    fun y hy x hx h => hno x hx y hy h.symm
  obtain ⟨h1, a, ha, haκ⟩ := half_of_no_adj hreg htype hrev hB hB' hBκ hno
  obtain ⟨h2, b, hb, hbκ⟩ := half_of_no_adj hreg htype hrev hB' hB hB'κ hno'
  rcases le_total a b with hab | hba
  · -- `{y ∈ B' | b < y} ⊆ {y ∈ B' | a < y}`
    have hsub : {y | y ∈ B' ∧ b < y} ⊆ {y | y ∈ B' ∧ a < y} :=
      fun y hy => ⟨hy.1, hab.trans_lt hy.2⟩
    exact absurd (hbκ.trans (mk_le_mk_of_subset hsub)) (not_le.2 (h2 a ha))
  · have hsub : {x | x ∈ B ∧ a < x} ⊆ {x | x ∈ B ∧ b < x} :=
      fun x hx => ⟨hx.1, hba.trans_lt hx.2⟩
    exact absurd (haκ.trans (mk_le_mk_of_subset hsub)) (not_le.2 (h1 b hb))

end KeyClaim

section Assembly

/-- For regular `κ`, the sets of size `< κ` form a `κ`-complete ideal. -/
theorem isCompleteIdeal_small {V : Type u} {κ : Cardinal.{u}} (hreg : κ.IsRegular) :
    IsCompleteIdeal κ {S : Set V | #S < κ} where
  empty_mem := by simpa using hreg.pos
  subset_mem _ _ hT hST := (mk_le_mk_of_subset hST).trans_lt hT
  iUnion_mem _ _ hJ hS := (card_iUnion_lt_iff_forall_of_isRegular hreg hJ).2 hS

/-- A set `Y` with `#Y = κ` splits into pairwise disjoint pieces `A ξ ⊆ Y` of size `κ`, indexed by
any type `ι` with `#ι = κ` (`κ` infinite). -/
theorem exists_partition {X ι : Type u} {κ : Cardinal.{u}} (hκ : ℵ₀ ≤ κ) {Y : Set X}
    (hY : #Y = κ) (hι : #ι = κ) :
    ∃ A : ι → Set X, Pairwise (Disjoint on A) ∧ (∀ ξ, A ξ ⊆ Y) ∧ ∀ ξ, #(A ξ) = κ := by
  have hprod : #(ι × κ.ord.ToType) = #Y := by
    rw [mk_prod, lift_id, lift_id, hι, mk_ord_toType, mul_eq_self hκ, hY]
  obtain ⟨e⟩ := Cardinal.eq.1 hprod
  refine ⟨fun ξ => range fun i => ((e (ξ, i) : Y) : X), fun ξ ξ' hne => ?_, ?_, fun ξ => ?_⟩
  · refine Set.disjoint_left.2 ?_
    rintro _ ⟨i, rfl⟩ ⟨j, hj⟩
    exact hne (congrArg Prod.fst (e.injective (Subtype.ext hj))).symm
  · rintro ξ _ ⟨i, rfl⟩
    exact (e (ξ, i)).2
  · rw [mk_range_eq _ fun i j hij => ?_, mk_ord_toType]
    exact congrArg Prod.snd (e.injective (Subtype.ext hij))

variable {X : Type u} [LinearOrder X] {w : X → X → Prop} [IsWellOrder X w] {κ : Cardinal.{u}}

/-- Corollary B2 with "no reverse well-ordered subset of `Y` of size `κ`" in place of "no strictly
decreasing `κ`-sequence in `Y`" (the two are equivalent; `corollary_B2` uses the bridge
`small_of_not_exists_strictAnti`). -/
theorem corollary_B2_of_wellFoundedOn (hreg : κ.IsRegular) (Y : Set X) (hY : #Y = κ)
    (htype : ∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ)
    (hrev : ∀ Z ⊆ Y, Z.WellFoundedOn (· > ·) → #Z < κ) :
    ∃ H : (sierpinskiGraph w).Subgraph, H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧
      H.coe.chromaticCardinal = κ := by
  have hκ := hreg.aleph0_le
  -- the Erdős–Rado graph on the triples of the initial ordinal of `κ`
  have hIio : ∀ b : κ.ord.ToType, #(Iio b) < κ := fun b => by simpa using mk_Iio_lt b
  obtain ⟨hι, hE3, hEχ⟩ := erdos_rado κ hreg κ.ord.ToType (mk_ord_toType κ) hIio
  -- the columns
  obtain ⟨A, hdisj, hAY, hAκ⟩ := exists_partition hκ hY hι
  refine ⟨blowUp (sierpinskiGraph w) (erdosRadoGraph κ.ord.ToType) A, iUnion_subset hAY,
    blowUp_cliqueFree_of_E hdisj hE3, ?_⟩
  refine blowUp_chromaticCardinal hdisj (I := fun _ => {S : Set X | #S < κ})
    (fun _ => isCompleteIdeal_small hreg) (fun ξ => (hAκ ξ).not_lt) hEχ ?_
  -- density: the key claim
  intro ξ ξ' hξ B hB hBpos B' hB' hB'pos
  exact exists_adj_of_le_mk hreg htype hrev (hB.trans (hAY ξ)) (hB'.trans (hAY ξ'))
    (not_lt.1 hBpos) (not_lt.1 hB'pos)

/-- **Corollary B2** (NOTES §3). -/
theorem corollary_B2 : CorollaryB2.{u} := by
  intro κ hreg X _ w _ Y hY htype hdec
  exact corollary_B2_of_wellFoundedOn hreg Y hY htype
    (small_of_not_exists_strictAnti hdec)

end Assembly

section Reals

/-- `ℝ` contains no strictly decreasing sequence indexed by an uncountable initial ordinal: a
rational between consecutive terms would give an injection into `ℚ`. -/
theorem not_exists_strictAnti_real {κ : Cardinal.{0}} (hκ : ℵ₀ < κ) {Y : Set ℝ} :
    ¬ ∃ f : κ.ord.ToType → ℝ, StrictAnti f ∧ ∀ i, f i ∈ Y := by
  rintro ⟨f, hf, -⟩
  have hIio : ∀ b : κ.ord.ToType, #(Iio b) < κ := fun b => by simpa using mk_Iio_lt b
  have hmax : ∀ i : κ.ord.ToType, ¬ IsMax i := fun i => by
    obtain ⟨x, -, hx⟩ := exists_gt_of_le_mk hκ.le hIio (L := univ)
      (by rw [mk_univ, mk_ord_toType]) i
    exact not_isMax_iff.2 ⟨x, hx⟩
  have hq : ∀ i : κ.ord.ToType, ∃ q : ℚ, f (Order.succ i) < q ∧ (q : ℝ) < f i :=
    fun i => exists_rat_btwn (hf (Order.lt_succ_of_not_isMax (hmax i)))
  choose q hq using hq
  have hinj : Injective q := by
    intro i j hij
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · have := ((hq j).2.trans_le (hf.antitone (Order.succ_le_of_lt h))).trans (hq i).1
      exact absurd (congrArg (fun r : ℚ => (r : ℝ)) hij) (ne_of_gt this)
    · have := ((hq i).2.trans_le (hf.antitone (Order.succ_le_of_lt h))).trans (hq j).1
      exact absurd (congrArg (fun r : ℚ => (r : ℝ)) hij) (ne_of_lt this)
  have := mk_le_of_injective hinj
  rw [mk_ord_toType, Cardinal.mkRat] at this
  exact absurd this (not_le.2 hκ)

/-- **Corollary B2 for the reals** (the answer to question (c) of EPAD 7mjpvq). -/
theorem sierpinski_reals : SierpinskiReals := by
  intro w _ κ hκ hreg hκc
  -- the first `κ` elements of `w`: an initial segment of `w` of type `κ`
  have hle : typeLT κ.ord.ToType ≤ Ordinal.type w := by
    rw [Ordinal.type_toType, Cardinal.ord_le, Ordinal.card_type, Cardinal.mk_real]
    exact hκc
  obtain ⟨g⟩ := Ordinal.type_le_iff.1 hle
  have hIio : ∀ b : κ.ord.ToType, #(Iio b) < κ := fun b => by simpa using mk_Iio_lt b
  -- every element of the range of `g` has fewer than `κ` predecessors in `w`
  have hpred : ∀ i, #{y | w y (g i)} < κ := by
    intro i
    have hsub : {y | w y (g i)} ⊆ g '' Iio i := by
      intro y hy
      obtain ⟨j, rfl, hj⟩ := g.exists_eq_iff_rel.1 hy
      exact ⟨j, hj, rfl⟩
    exact (mk_le_mk_of_subset hsub).trans_lt (mk_image_le.trans_lt (hIio i))
  have hY : #(range g) = κ := by
    rw [mk_range_eq (g : κ.ord.ToType → ℝ) fun a b h => g.injective h, mk_ord_toType]
  have htype : ∀ y ∈ range g, #{x | x ∈ range g ∧ w x y} < κ := by
    rintro _ ⟨i, rfl⟩
    exact (mk_le_mk_of_subset fun x hx => hx.2).trans_lt (hpred i)
  obtain ⟨H, hHY, hH3, hHχ⟩ := corollary_B2 κ hreg ℝ w (range g) hY htype
    (not_exists_strictAnti_real hκ)
  refine ⟨H, fun x hx => ?_, hH3, hHχ⟩
  obtain ⟨i, rfl⟩ := hHY hx
  exact hpred i

end Reals

section RealsAll

/-- The Sierpiński graph as defined in Erdős–Hajnal 1978 (Def. 0.6(a)) and README §3: `x ≠ y` are
joined iff the two orders agree on `{x, y}`. -/
theorem sierpinskiGraph_adj_iff_agree {X : Type u} [LinearOrder X] {w : X → X → Prop}
    [IsWellOrder X w] {x y : X} :
    (sierpinskiGraph w).Adj x y ↔ x ≠ y ∧ (w x y ↔ x < y) := by
  constructor
  · rintro (⟨h, hw⟩ | ⟨h, hw⟩)
    · exact ⟨h.ne, iff_of_true hw h⟩
    · exact ⟨h.ne', iff_of_false (asymm_of w hw) (not_lt.2 h.le)⟩
  · rintro ⟨hne, hiff⟩
    rcases lt_or_gt_of_ne hne with h | h
    · exact Or.inl ⟨h, hiff.2 h⟩
    · refine Or.inr ⟨h, ?_⟩
      rcases trichotomous_of w x y with h' | h' | h'
      · exact absurd (hiff.1 h') (not_lt.2 h.le)
      · exact absurd h' hne
      · exact h'

/-- The disagreement graph: `x ≠ y` are joined iff the two orders disagree on `{x, y}`. -/
theorem disagreementGraph_adj_iff_disagree {X : Type u} [LinearOrder X] {w : X → X → Prop}
    [IsWellOrder X w] {x y : X} :
    (disagreementGraph w).Adj x y ↔ x ≠ y ∧ (w x y ↔ y < x) := by
  constructor
  · rintro (⟨h, hw⟩ | ⟨h, hw⟩)
    · exact ⟨h.ne, iff_of_false (asymm_of w hw) (not_lt.2 h.le)⟩
    · exact ⟨h.ne', iff_of_true hw h⟩
  · rintro ⟨hne, hiff⟩
    rcases lt_or_gt_of_ne hne with h | h
    · refine Or.inl ⟨h, ?_⟩
      rcases trichotomous_of w x y with h' | h' | h'
      · exact absurd (hiff.1 h') (not_lt.2 h.le)
      · exact absurd h' hne
      · exact h'
    · exact Or.inr ⟨h, hiff.2 h⟩

/-- In a well-ordered type with at least `θ` elements, the elements with fewer than `θ`
predecessors form the initial segment of type `θ`: there are exactly `θ` of them. -/
theorem mk_setOf_mk_pred_lt {V : Type u} (w : V → V → Prop) [IsWellOrder V w] {θ : Cardinal.{u}}
    (hθ : θ ≤ #V) : #{x | #{y | w y x} < θ} = θ := by
  have hle : typeLT θ.ord.ToType ≤ Ordinal.type w := by
    rw [Ordinal.type_toType, Cardinal.ord_le, Ordinal.card_type]
    exact hθ
  obtain ⟨g⟩ := Ordinal.type_le_iff.1 hle
  have hIio : ∀ b : θ.ord.ToType, #(Iio b) < θ := fun b => by simpa using mk_Iio_lt b
  have hrange : #(range g) = θ := by
    rw [mk_range_eq (g : θ.ord.ToType → V) fun a b h => g.injective h, mk_ord_toType]
  have hset : {x | #{y | w y x} < θ} = range g := by
    ext x
    constructor
    · intro hx
      by_contra hxr
      have hsub : range g ⊆ {y | w y x} := by
        rintro _ ⟨i, rfl⟩
        rcases trichotomous_of w (g i) x with h | h | h
        · exact h
        · exact absurd ⟨i, h⟩ hxr
        · exact absurd (g.mem_range_of_rel h) hxr
      have hlt : #(range g) < θ := (mk_le_mk_of_subset hsub).trans_lt hx
      rw [hrange] at hlt
      exact lt_irrefl θ hlt
    · rintro ⟨i, rfl⟩
      have hsub : {y | w y (g i)} ⊆ g '' Iio i := by
        intro y hy
        obtain ⟨j, rfl, hj⟩ := g.exists_eq_iff_rel.1 hy
        exact ⟨j, hj, rfl⟩
      exact (mk_le_mk_of_subset hsub).trans_lt (mk_image_le.trans_lt (hIio i))
  rw [hset, hrange]

/-- In a set `Y` with at least `θ` elements, at least `θ` elements have fewer than `θ`
predecessors in `Y`. -/
theorem le_mk_setOf_mk_pred_lt {V : Type u} (w : V → V → Prop) [IsWellOrder V w]
    {θ : Cardinal.{u}} {Y : Set V} (hθ : θ ≤ #Y) :
    θ ≤ #{x | x ∈ Y ∧ #{y | y ∈ Y ∧ w y x} < θ} := by
  by_contra! hT
  have hYT : Y ⊆ {x | x ∈ Y ∧ #{y | y ∈ Y ∧ w y x} < θ} := by
    by_contra hne
    obtain ⟨m, hm, hmin⟩ := WellFounded.has_min (inferInstance : WellFounded w)
      (Y \ {x | x ∈ Y ∧ #{y | y ∈ Y ∧ w y x} < θ}) (Set.nonempty_of_not_subset hne)
    have hsub : {y | y ∈ Y ∧ w y m} ⊆ {x | x ∈ Y ∧ #{y | y ∈ Y ∧ w y x} < θ} :=
      fun y hy => by
        by_contra hyT
        exact hmin y ⟨hy.1, hyT⟩ hy.2
    exact hm.2 ⟨hm.1, (mk_le_mk_of_subset hsub).trans_lt hT⟩
  exact absurd (hθ.trans (mk_le_mk_of_subset hYT)) (not_le.2 hT)

/-- `ℝ` with the reversed order has no strictly decreasing sequence indexed by an uncountable
initial ordinal either (negate it). -/
theorem not_exists_strictAnti_real_dual {κ : Cardinal.{0}} (hκ : ℵ₀ < κ) :
    ¬ ∃ f : κ.ord.ToType → ℝᵒᵈ, StrictAnti f := by
  rintro ⟨f, hf⟩
  refine not_exists_strictAnti_real hκ (Y := univ)
    ⟨fun i => -OrderDual.ofDual (f i), fun i j hij => ?_, fun _ => trivial⟩
  exact neg_lt_neg (OrderDual.ofDual_lt_ofDual.2 (hf hij))

/-- **Every uncountable `κ ≤ #X`, singular included.** If `(X, <)` has no strictly decreasing
sequence indexed by an uncountable initial ordinal, then for every `κ` with `ℵ₀ < κ ≤ #X` the
Sierpiński graph of any well-order `w` of `X` has a triangle-free subgraph of chromatic number
exactly `κ`.
* Regular `κ`: Corollary B2 on the first `κ` elements of `w`.
* Singular `κ` (a limit cardinal): for each infinite `μ < κ`, Corollary B2 for `μ⁺` on the elements
  with exactly `μ` predecessors; these sets are pairwise disjoint, and the union of the subgraphs is
  triangle-free with chromatic number `sup μ⁺ = κ`. -/
theorem exists_subgraph_of_no_decreasing {X : Type u} [LinearOrder X] (w : X → X → Prop)
    [IsWellOrder X w]
    (hdec : ∀ θ : Cardinal.{u}, ℵ₀ < θ → ¬ ∃ f : θ.ord.ToType → X, StrictAnti f)
    {κ : Cardinal.{u}} (hκ : ℵ₀ < κ) (hκX : κ ≤ #X) :
    ∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ := by
  -- Corollary B2 inside any set with at least `θ` elements, each with `< θ` predecessors
  have hB2 : ∀ θ : Cardinal.{u}, ℵ₀ < θ → θ.IsRegular → ∀ Y : Set X, θ ≤ #Y →
      (∀ y ∈ Y, #{x | w x y} < θ) → ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = θ := by
    intro θ hθ hreg Y hY hpred
    obtain ⟨Y', hY'Y, hY'⟩ := le_mk_iff_exists_subset.1 hY
    have htype : ∀ y ∈ Y', #{x | x ∈ Y' ∧ w x y} < θ := fun y hy =>
      (mk_le_mk_of_subset (show {x | x ∈ Y' ∧ w x y} ⊆ {x | w x y} from
        fun x hx => hx.2)).trans_lt (hpred y (hY'Y hy))
    obtain ⟨H, hHY, hH3, hHχ⟩ := corollary_B2 θ hreg X w Y' hY' htype
      (fun ⟨f, hf, _⟩ => hdec θ hθ ⟨f, hf⟩)
    exact ⟨H, hHY.trans hY'Y, hH3, hHχ⟩
  by_cases hreg : κ.IsRegular
  · obtain ⟨H, -, hH3, hHχ⟩ := hB2 κ hκ hreg {x | #{y | w y x} < κ}
      (mk_setOf_mk_pred_lt w hκX).ge fun y hy => hy
    exact ⟨H, hH3, hHχ⟩
  -- `κ` is singular, hence a limit cardinal
  have hlim : ∀ μ, μ < κ → Order.succ μ < κ := by
    intro μ hμ
    refine (Order.succ_le_of_lt hμ).lt_of_ne fun h => hreg ?_
    rcases le_or_gt ℵ₀ μ with h0 | h0
    · rw [← h]
      exact isRegular_succ h0
    · exfalso
      have h1 : Order.succ μ ≤ ℵ₀ := Order.succ_le_of_lt h0
      rw [h] at h1
      exact absurd h1 (not_le.2 hκ)
  let ι := {μ : Cardinal.{u} // ℵ₀ ≤ μ ∧ μ < κ}
  have hpiece : ∀ μ : ι, ∃ H : (sierpinskiGraph w).Subgraph,
      H.verts ⊆ {x | #{y | w y x} = μ.1} ∧ H.coe.CliqueFree 3 ∧
        H.coe.chromaticCardinal = Order.succ μ.1 := by
    rintro ⟨μ, hμ0, hμκ⟩
    have hsκ := hlim μ hμκ
    have hsplit : {x | #{y | w y x} < Order.succ μ} ⊆
        {x | #{y | w y x} < μ} ∪ {x | #{y | w y x} = μ} := by
      intro x hx
      have hx' : #{y | w y x} < Order.succ μ := hx
      rcases (Order.lt_succ_iff.1 hx').lt_or_eq with h | h
      · exact Or.inl h
      · exact Or.inr h
    have hsize : Order.succ μ ≤ #{x | #{y | w y x} = μ} := by
      by_contra! hlt
      have h1 := mk_setOf_mk_pred_lt w (hsκ.le.trans hκX)
      have h2 := mk_setOf_mk_pred_lt w (hμκ.le.trans hκX)
      have h3 := (mk_le_mk_of_subset hsplit).trans (mk_union_le _ _)
      rw [h1, h2] at h3
      have h4 : μ + #{x | #{y | w y x} = μ} ≤ μ :=
        add_le_of_le hμ0 le_rfl (Order.lt_succ_iff.1 hlt)
      exact absurd (h3.trans h4) (not_le.2 (Order.lt_succ μ))
    exact hB2 (Order.succ μ) (hμ0.trans_lt (Order.lt_succ μ)) (isRegular_succ hμ0) _ hsize
      fun y hy => by
        have hy' : #{x | w x y} = μ := hy
        rw [hy']
        exact Order.lt_succ μ
  choose H hHY hH3 hHχ using hpiece
  have hdisj : Pairwise (Disjoint on fun μ => (H μ).verts) := by
    intro μ μ' hne
    refine Set.disjoint_left.2 fun x hx hx' => hne (Subtype.ext ?_)
    exact (hHY μ hx).symm.trans (hHY μ' hx')
  refine ⟨⨆ μ, H μ, iSup_cliqueFree_three hdisj hH3, le_antisymm ?_ ?_⟩
  · -- colour every piece with the initial ordinal of `κ`
    have hcol : ∀ μ : ι, Nonempty ((H μ).coe.Coloring κ.ord.ToType) := by
      intro μ
      obtain ⟨C, hC, ⟨f⟩⟩ := exists_coloring_mk_eq (H μ).coe
      have hle : #C ≤ #κ.ord.ToType := by
        rw [hC, hHχ, mk_ord_toType]
        exact (hlim μ.1 μ.2.2).le
      obtain ⟨e⟩ := (Cardinal.le_def _ _).1 hle
      exact ⟨SimpleGraph.Coloring.mk (fun v => e (f v)) fun h heq => f.valid h (e.injective heq)⟩
    have h := chromaticCardinal_iSup_le hdisj fun μ => (hcol μ).some
    rwa [mk_ord_toType] at h
  · by_contra! hlt
    set χ := (⨆ μ, H μ).coe.chromaticCardinal with hχ
    let μ : ι := ⟨max χ ℵ₀, le_max_right _ _, max_lt hlt hκ⟩
    have h1 : Order.succ (max χ ℵ₀) ≤ χ := by
      rw [← hHχ μ]
      exact chromaticCardinal_coe_mono (le_iSup H μ)
    exact absurd ((le_max_left χ ℵ₀).trans_lt (Order.lt_succ _)) (not_lt.2 h1)

/-- **The answer to question (c) of EPAD 7mjpvq, in full** (README §4.2): every uncountable
`κ ≤ 2^ℵ₀`, singular included, for the agreement and for the disagreement graph. -/
theorem sierpinski_reals_all : SierpinskiRealsAll := by
  intro w _ κ hκ hκc
  have hκX : κ ≤ #ℝ := by rwa [Cardinal.mk_real]
  refine ⟨exists_subgraph_of_no_decreasing w (fun θ hθ ⟨f, hf⟩ =>
    not_exists_strictAnti_real hθ (Y := univ) ⟨f, hf, fun _ => trivial⟩) hκ hκX, ?_⟩
  have : IsWellOrder ℝᵒᵈ w := inferInstanceAs (IsWellOrder ℝ w)
  have heq : disagreementGraph w = sierpinskiGraph (X := ℝᵒᵈ) w := by
    ext x y
    exact or_comm
  rw [heq]
  exact exists_subgraph_of_no_decreasing (X := ℝᵒᵈ) w
    (fun θ hθ => not_exists_strictAnti_real_dual hθ) hκ hκX

/-- **Induced subgraphs of Sierpiński's graph** (README §4.2, "Consequence"): B2 inside any set of
at least `κ` reals, `κ` regular uncountable (README: `κ = ℵ₁`). -/
theorem sierpinski_reals_induced : SierpinskiRealsInduced := by
  intro w _ κ Y hκ hreg hκY
  obtain ⟨Y', hY'T, hY'⟩ := le_mk_iff_exists_subset.1 (le_mk_setOf_mk_pred_lt w hκY)
  have htype : ∀ y ∈ Y', #{x | x ∈ Y' ∧ w x y} < κ := fun y hy =>
    (mk_le_mk_of_subset (show {x | x ∈ Y' ∧ w x y} ⊆ {x | x ∈ Y ∧ w x y} from
      fun x hx => ⟨(hY'T hx.1).1, hx.2⟩)).trans_lt (hY'T hy).2
  obtain ⟨H, hHY, hH3, hHχ⟩ := corollary_B2 κ hreg ℝ w Y' hY' htype
    (not_exists_strictAnti_real hκ)
  exact ⟨H, fun x hx => (hY'T (hHY hx)).1, hH3, hHχ⟩

/-- **Question (c) of EPAD 7mjpvq: "no"**. Sierpiński's graph has a triangle-free subgraph of
chromatic number exactly `ℵ₁`, so not all its triangle-free subgraphs are countably chromatic. -/
theorem answer_c : AnswerC := by
  intro w _
  obtain ⟨⟨H, hH3, hHχ⟩, -⟩ :=
    sierpinski_reals_all w ℵ₁ aleph0_lt_aleph_one aleph_one_le_continuum
  exact ⟨H, hH3, hHχ ▸ aleph0_lt_aleph_one⟩

/-- README §4.2, "Consequence", literally: on every uncountable set of reals, Sierpiński's graph has a
triangle-free subgraph of chromatic number exactly `ℵ₁`. -/
theorem sierpinski_reals_induced_aleph_one (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] {Y : Set ℝ}
    (hY : ¬ Y.Countable) :
    ∃ H : (sierpinskiGraph w).Subgraph,
      H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = ℵ₁ := by
  refine sierpinski_reals_induced w ℵ₁ Y aleph0_lt_aleph_one isRegular_aleph_one ?_
  rw [← succ_aleph0]
  exact Order.succ_le_of_lt (not_le.1 fun h => hY (le_aleph0_iff_set_countable.1 h))

end RealsAll

end Sierpinski1175
