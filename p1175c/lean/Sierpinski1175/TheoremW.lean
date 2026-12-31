/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import Sierpinski1175.CorollaryB2

/-!
# Theorem W: Sierpiński graphs of size and chromatic number `κ = ν⁺`

This file proves `Sierpinski1175.TheoremW` (README §4.3; NOTES §4 with the referee's fixes). Let
`κ = ν⁺` (`ν` infinite), let `w` be a well-order of `X` of type `κ` and `<` a linear order of `X`,
and let `A` be the Sierpiński graph, with `χ(A) = κ`. A *`κ`-antichain* is a set `Z` with
`#Z ≥ κ` on which `w`-later elements are `<`-smaller; its *cut* is its upward closure `up Z`.

* **Case A** (some `Y` with `#Y ≥ κ` has no reverse well-ordered subset of size `κ`): Corollary B2.
* Otherwise every set with at least `κ` elements contains a `κ`-antichain
  (`exists_decreasing_of_wellFoundedOn`). Let `𝒞` be the set of cuts of `κ`-antichains.
* **Case B1** (`#𝒞 ≥ κ`): choose `κ` antichains with distinct cuts, make them pairwise disjoint
  (`exists_disjoint_subsets`, a transfinite recursion of length `κ`), and apply Lemma B with the
  Erdős–Rado graph and the ideals of sets of size `< κ`; density is `exists_adj_of_up_ssubset`.
  (For a subset `B` of a `κ`-antichain `Z`, "`B` is coinitial in the cut of `Z`" is equivalent to
  `#B ≥ κ`, so NOTES' ideal "not coinitial" is the ideal of sets of size `< κ` here.)
* **Case B2** (`#𝒞 < κ`): we show `χ(A) < κ`, a contradiction. For `U ∈ 𝒞` let
  `B_U = {x ∈ U | x ∉ U'` for every `U' ∈ 𝒞` with `U' ⊊ U}` (the block just above the cut `U`).
  - (ii) the set `S` of points in no `B_U` has fewer than `κ` elements: a `κ`-antichain `Z ⊆ S`
    would meet `B_{up Z}` (each `Z ∩ U'`, `U' ⊊ up Z`, has fewer than `κ` elements);
  - (iii) in each `B_U`, every element has fewer than `κ` elements of `B_U` above it (otherwise a
    `κ`-antichain above it would have a cut `U' ⊊ U` meeting `B_U`);
  - (iv) (`exists_piece_coloring`) each `A[B_U]` is properly coloured with `ν` colours. NOTES use
    club many closure points; here each `x ∈ B_U` gets the least set `K x ∋ x` closed under
    `w`-predecessors and `<`-successors inside `B_U`. It has at most `ν` elements (an `ω`-step
    closure), and adjacent `x, y` have `K x = K y`, so `x ↦ e_{K x}(x)` works for injections
    `e_K : K → ν`. This is the only use of `κ = ν⁺`;
  - (v) colour `S` injectively and each `B_U` with its own palette: `#S + #𝒞 · ν < κ` colours.
-/

open Cardinal Set Function Order

universe u

namespace Sierpinski1175

section Cuts

variable {X : Type u} [LinearOrder X]

/-- The upward closure of `Z` in `<` (the cut of `Z`). -/
def up (Z : Set X) : Set X := {x | ∃ z ∈ Z, z ≤ x}

theorem subset_up (Z : Set X) : Z ⊆ up Z := fun z hz => ⟨z, hz, le_rfl⟩

theorem mem_up_of_le {Z : Set X} {a b : X} (ha : a ∈ up Z) (hab : a ≤ b) : b ∈ up Z :=
  let ⟨z, hz, hza⟩ := ha
  ⟨z, hz, hza.trans hab⟩

theorem up_subset {Z U : Set X} (hZ : Z ⊆ U) (hU : ∀ a ∈ U, ∀ b, a ≤ b → b ∈ U) : up Z ⊆ U :=
  fun x ⟨z, hz, hzx⟩ => hU z (hZ hz) x hzx

/-- Two cuts are comparable. -/
theorem up_total (Z Z' : Set X) : up Z ⊆ up Z' ∨ up Z' ⊆ up Z := by
  refine or_iff_not_imp_left.2 fun h b hb => ?_
  obtain ⟨a, ha, ha'⟩ := not_subset.1 h
  rcases le_total a b with hab | hba
  · exact mem_up_of_le ha hab
  · exact absurd (mem_up_of_le hb hba) ha'

end Cuts

section Antichains

variable {X : Type u} [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w] {κ : Cardinal.{u}}

omit [LinearOrder X] in
/-- If every point has fewer than `κ` `w`-predecessors, a set with at least `κ` elements has
elements `w`-above any given point. -/
theorem exists_w_gt (hκ : ℵ₀ ≤ κ) (hpred : ∀ x, #{y | w y x} < κ) {B : Set X} (hB : κ ≤ #B)
    (t : X) : ∃ x ∈ B, w t x := by
  by_contra! h
  have hsub : B ⊆ insert t {y | w y t} := by
    intro x hx
    rcases trichotomous_of w x t with h1 | h1 | h1
    · exact mem_insert_of_mem _ h1
    · rw [h1]
      exact mem_insert _ _
    · exact absurd h1 (h x hx)
  exact absurd (hB.trans ((mk_le_mk_of_subset hsub).trans mk_insert_le))
    (not_le.2 (add_lt_of_lt hκ (hpred t) (one_lt_aleph0.trans_le hκ)))

/-- A reverse well-ordered set with at least `κ` elements contains a `κ`-antichain: its first `κ`
elements in the reversed order, thinned to their `w`-records. -/
theorem exists_decreasing_of_wellFoundedOn (hreg : κ.IsRegular) {Z₀ : Set X}
    (hwf : Z₀.WellFoundedOn (· > ·)) (hZ₀ : κ ≤ #Z₀) :
    ∃ Z ⊆ Z₀, (∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) ∧ κ ≤ #Z := by
  set S : Set X := {z | z ∈ Z₀ ∧ #{y | y ∈ Z₀ ∧ z < y} < κ} with hSdef
  have hS : κ ≤ #S := by
    by_contra! hS
    have hR : {a : Z₀ | (a : X) ∉ S}.Nonempty := by
      by_contra hR
      have hsub : Z₀ ⊆ S := fun z hz => by
        by_contra hzS
        exact hR ⟨⟨z, hz⟩, hzS⟩
      exact absurd (hZ₀.trans (mk_le_mk_of_subset hsub)) (not_le.2 hS)
    have hm := WellFounded.min_mem hwf _ hR
    refine hm (show _ ∈ Z₀ ∧ _ from
      ⟨(WellFounded.min hwf _ hR).2, (mk_le_mk_of_subset fun y hy => ?_).trans_lt hS⟩)
    by_contra hyS
    exact WellFounded.not_lt_min hwf _ (x := ⟨y, hy.1⟩) hyS hy.2
  obtain ⟨Z, hZS, hZ, hZκ⟩ := exists_records w hreg hS fun x hx =>
    (mk_le_mk_of_subset (show {y | y ∈ S ∧ x < y} ⊆ {y | y ∈ Z₀ ∧ x < y} from
      fun y hy => ⟨hy.1.1, hy.2⟩)).trans_lt hx.2
  exact ⟨Z, hZS.trans fun z hz => hz.1, hZ, hZκ⟩

/-- **Density in Case B1.** Let `Z` be `w`-increasing and `<`-decreasing, and let the cut of `Z'`
lie strictly inside the cut of `Z`. Then any `B ⊆ Z` and `B' ⊆ Z'` with at least `κ` elements each
are joined by an edge of the Sierpiński graph. -/
theorem exists_adj_of_up_ssubset (hκ : ℵ₀ ≤ κ) (hpred : ∀ x, #{y | w y x} < κ) {Z Z' : Set X}
    (hZ : ∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) (hsub : up Z' ⊂ up Z) {B B' : Set X} (hB : B ⊆ Z)
    (hBκ : κ ≤ #B) (hB' : B' ⊆ Z') (hB'κ : κ ≤ #B') :
    ∃ x ∈ B, ∃ y ∈ B', (sierpinskiGraph w).Adj x y := by
  obtain ⟨u, ⟨z, hz, hzu⟩, hu'⟩ := exists_of_ssubset hsub
  -- `x ∈ B` below `u`, hence below the cut of `Z'`
  obtain ⟨x, hxB, hzx⟩ := exists_w_gt w hκ hpred hBκ z
  have hxz : x < z := hZ z hz x (hB hxB) hzx
  have hx' : x ∉ up Z' := fun h => hu' (mem_up_of_le h (hxz.le.trans hzu))
  -- `y ∈ B'` after `x` in `w`; it lies in the cut of `Z'`, so above `x`
  obtain ⟨y, hyB', hxy⟩ := exists_w_gt w hκ hpred hB'κ x
  have hlt : x < y := by
    by_contra! hyx
    exact hx' (mem_up_of_le (subset_up Z' (hB' hyB')) hyx)
  exact ⟨x, hxB, y, hyB', Or.inl ⟨hlt, hxy⟩⟩

end Antichains

section Disjoint

variable {X : Type u} {κ : Cardinal.{u}}

/-- `κ` sets with at least `κ` elements each have pairwise disjoint subsets with at least `κ`
elements each (a transfinite recursion of length `κ`, through a bijection `κ ≃ ι × κ`). -/
theorem exists_disjoint_subsets {ι : Type u} (hκ : ℵ₀ ≤ κ) (hι : #ι = κ) (Z : ι → Set X)
    (hZ : ∀ ξ, κ ≤ #(Z ξ)) :
    ∃ Z' : ι → Set X, Pairwise (Disjoint on Z') ∧ (∀ ξ, Z' ξ ⊆ Z ξ) ∧ ∀ ξ, κ ≤ #(Z' ξ) := by
  have hIio : ∀ t : κ.ord.ToType, #(Iio t) < κ := fun t => by simpa using mk_Iio_lt t
  have hprod : #κ.ord.ToType = #(ι × κ.ord.ToType) := by
    rw [mk_prod, lift_id, lift_id, hι, mk_ord_toType, mul_eq_self hκ]
  obtain ⟨π⟩ := Cardinal.eq.1 hprod
  -- a fresh element of `Z (π t).1` at each step `t`
  have hfresh : ∀ t : κ.ord.ToType, ∀ g : ∀ s : κ.ord.ToType, s < t → X,
      ∃ x ∈ Z (π t).1, ∀ s (hs : s < t), g s hs ≠ x := by
    intro t g
    by_contra! h
    have hsub : Z (π t).1 ⊆ range fun s : Iio t => g s.1 s.2 := by
      intro x hx
      obtain ⟨s, hs, rfl⟩ := h x hx
      exact ⟨⟨s, hs⟩, rfl⟩
    exact absurd ((hZ _).trans ((mk_le_mk_of_subset hsub).trans mk_range_le))
      (not_le.2 (hIio t))
  choose F hFmem hFfresh using hfresh
  let z : κ.ord.ToType → X := fun t => (wellFounded_lt (α := κ.ord.ToType)).fix (C := fun _ => X) F t
  have hz : ∀ t, z t = F t (fun s _ => z s) := fun t => WellFounded.fix_eq _ _ t
  have hzmem : ∀ t, z t ∈ Z (π t).1 := fun t => by
    rw [hz]
    exact hFmem _ _
  have hzne : ∀ s t, s < t → z s ≠ z t := fun s t hst => by
    rw [hz t]
    exact hFfresh t (fun s _ => z s) s hst
  have hzinj : Injective z := by
    intro s t hst
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact hzne s t h hst
    · exact hzne t s h hst.symm
  refine ⟨fun ξ => z '' {t | (π t).1 = ξ}, fun ξ ξ' hne => ?_, fun ξ => ?_, fun ξ => ?_⟩
  · refine Set.disjoint_left.2 ?_
    rintro _ ⟨s, hs, rfl⟩ ⟨t, ht, hts⟩
    have hst : t = s := hzinj hts
    subst hst
    have hs' : (π t).1 = ξ := hs
    have ht' : (π t).1 = ξ' := ht
    exact hne (hs'.symm.trans ht')
  · rintro _ ⟨t, ht, rfl⟩
    have ht' : (π t).1 = ξ := ht
    exact ht' ▸ hzmem t
  · rw [mk_image_eq hzinj]
    have : #κ.ord.ToType ≤ #{t | (π t).1 = ξ} :=
      mk_le_of_injective (f := fun i => ⟨π.symm (ξ, i), by simp⟩) fun i j hij => by
        simpa using congrArg (fun t : {t | (π t).1 = ξ} => (π t.1).2) hij
    rwa [mk_ord_toType] at this

end Disjoint

section Pieces

variable {X : Type u} [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w]

omit [IsWellOrder X w] in
/-- **Step (iv) of Case B2.** Let `B ⊆ X` be such that every element of `B` has fewer than `ν⁺`
elements of `B` above it (in `<`) and every point has fewer than `ν⁺` `w`-predecessors. Then the
Sierpiński graph restricted to `B` is properly coloured with `ν` colours. -/
theorem exists_piece_coloring {ν : Cardinal.{u}} (hν : ℵ₀ ≤ ν) (B : Set X)
    (hup : ∀ t ∈ B, #{y | y ∈ B ∧ t ≤ y} < succ ν) (hdown : ∀ t, #{y | w y t} < succ ν) :
    ∃ col : X → ν.ord.ToType,
      ∀ x ∈ B, ∀ y ∈ B, (sierpinskiGraph w).Adj x y → col x ≠ col y := by
  have hreg : (succ ν).IsRegular := isRegular_succ hν
  have hκ : ℵ₀ < succ ν := hν.trans_lt (lt_succ ν)
  -- closed sets: inside `B`, closed under `<`-successors and `w`-predecessors in `B`
  let Cl : Set X → Prop := fun T => T ⊆ B ∧ ∀ t ∈ T, ∀ y ∈ B, (t ≤ y ∨ w y t) → y ∈ T
  -- `K x`: the least closed set containing `x`
  let K : X → Set X := fun x => ⋂₀ {T | Cl T ∧ x ∈ T}
  have hmemK : ∀ x, x ∈ K x := fun x => mem_sInter.2 fun T hT => hT.2
  have hKsub : ∀ x T, Cl T → x ∈ T → K x ⊆ T := fun x T hT hx => sInter_subset_of_mem ⟨hT, hx⟩
  -- a closed set of size `≤ ν` around each point of `B` (an `ω`-step closure)
  have hsmall : ∀ x ∈ B, ∃ T, Cl T ∧ x ∈ T ∧ #T < succ ν := by
    intro x hx
    let Φ : Set X → Set X := fun T => T ∪ {y | y ∈ B ∧ ∃ t ∈ T, t ≤ y ∨ w y t}
    have hΦ : ∀ T ⊆ B, #T < succ ν → Φ T ⊆ B ∧ #(Φ T) < succ ν := by
      intro T hTB hT
      refine ⟨union_subset hTB fun y hy => hy.1, ?_⟩
      have hsub : Φ T ⊆ T ∪ ⋃ t : T, ({y | y ∈ B ∧ (t : X) ≤ y} ∪ {y | w y t}) := by
        rintro y (hy | ⟨hyB, t, ht, h⟩)
        · exact Or.inl hy
        · refine Or.inr (mem_iUnion.2 ⟨⟨t, ht⟩, ?_⟩)
          rcases h with h | h
          · exact Or.inl ⟨hyB, h⟩
          · exact Or.inr h
      refine (mk_le_mk_of_subset hsub).trans_lt
        ((mk_union_le _ _).trans_lt (add_lt_of_lt hκ.le hT ?_))
      refine (card_iUnion_lt_iff_forall_of_isRegular hreg hT).2 fun t => ?_
      exact (mk_union_le _ _).trans_lt (add_lt_of_lt hκ.le (hup t (hTB t.2)) (hdown t))
    let Tn : ℕ → Set X := fun n => Φ^[n] {x}
    have hTsucc : ∀ n, Tn (n + 1) = Φ (Tn n) := fun n => Function.iterate_succ_apply' Φ n {x}
    have hTn : ∀ n, Tn n ⊆ B ∧ #(Tn n) < succ ν := by
      intro n
      induction n with
      | zero =>
        refine ⟨singleton_subset_iff.2 hx, ?_⟩
        show #({x} : Set X) < succ ν
        rw [mk_singleton]
        exact one_lt_aleph0.trans hκ
      | succ n ih =>
        rw [hTsucc]
        exact hΦ _ ih.1 ih.2
    refine ⟨⋃ n : ULift.{u} ℕ, Tn n.down,
      ⟨iUnion_subset fun n => (hTn n.down).1, fun t ht y hy h => ?_⟩,
      mem_iUnion.2 ⟨⟨0⟩, rfl⟩, ?_⟩
    · obtain ⟨n, hn⟩ := mem_iUnion.1 ht
      refine mem_iUnion.2 ⟨⟨n.down + 1⟩, ?_⟩
      show y ∈ Tn (n.down + 1)
      rw [hTsucc]
      exact Or.inr ⟨hy, t, hn, h⟩
    · refine (card_iUnion_lt_iff_forall_of_isRegular hreg ?_).2 fun n => (hTn n.down).2
      exact mk_le_aleph0.trans_lt hκ
  -- each `K x` (`x ∈ B`) is closed and has at most `ν` elements
  have hKcl : ∀ x ∈ B, Cl (K x) := by
    intro x hx
    obtain ⟨T, hT, hxT, -⟩ := hsmall x hx
    exact ⟨(hKsub x T hT hxT).trans hT.1, fun t ht y hy h =>
      mem_sInter.2 fun T' hT' => hT'.1.2 t (mem_sInter.1 ht T' hT') y hy h⟩
  have hKle : ∀ x ∈ B, #(K x) ≤ ν := by
    intro x hx
    obtain ⟨T, hT, hxT, hTs⟩ := hsmall x hx
    exact lt_succ_iff.1 ((mk_le_mk_of_subset (hKsub x T hT hxT)).trans_lt hTs)
  -- adjacent points of `B` have the same `K`
  have hKeq : ∀ x ∈ B, ∀ y ∈ B, x < y → w x y → K x = K y := by
    intro x hx y hy hxy hwxy
    have hyK : y ∈ K x := (hKcl x hx).2 x (hmemK x) y hy (Or.inl hxy.le)
    have hxK : x ∈ K y := (hKcl y hy).2 y (hmemK y) x hx (Or.inr hwxy)
    exact le_antisymm (hKsub x (K y) (hKcl y hy) hxK) (hKsub y (K x) (hKcl x hx) hyK)
  -- injections of the sets with at most `ν` elements into `ν`
  have hne : Nonempty ν.ord.ToType := by
    rw [← mk_ne_zero_iff, mk_ord_toType]
    exact (aleph0_pos.trans_le hν).ne'
  have hE : ∀ K' : Set X, ∃ E : X → ν.ord.ToType, #K' ≤ ν → InjOn E K' := by
    intro K'
    by_cases h : #K' ≤ ν
    · rw [← mk_ord_toType ν, Cardinal.le_def] at h
      obtain ⟨e⟩ := h
      classical
      refine ⟨fun x => if hx : x ∈ K' then e ⟨x, hx⟩ else Classical.arbitrary _,
        fun _ x hx y hy hxy => ?_⟩
      simp only [dite_eq_left hx, dite_eq_left hy] at hxy
      exact congrArg Subtype.val (e.injective hxy)
    · exact ⟨fun _ => Classical.arbitrary _, fun h' => absurd h' h⟩
  choose E hE using hE
  refine ⟨fun x => E (K x) x, fun x hx y hy hxy heq => ?_⟩
  rcases hxy with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have hK := hKeq x hx y hy h1 h2
    have heq' : E (K x) x = E (K x) y := by
      have h := heq
      simp only at h
      rw [← hK] at h
      exact h
    have hyK : y ∈ K x := by rw [hK]; exact hmemK y
    exact h1.ne (hE (K x) (hKle x hx) (hmemK x) hyK heq')
  · have hK := hKeq y hy x hx h1 h2
    have heq' : E (K y) y = E (K y) x := by
      have h := heq.symm
      simp only at h
      rw [← hK] at h
      exact h
    have hxK : x ∈ K y := by rw [hK]; exact hmemK x
    exact h1.ne (hE (K y) (hKle y hy) (hmemK y) hxK heq')

end Pieces

/-- **Theorem W** (NOTES §4). -/
theorem theorem_W : TheoremW.{u} := by
  intro ν hν X _ w _ hX hpred hχ
  have hreg : (succ ν).IsRegular := isRegular_succ hν
  have hκ : ℵ₀ < succ ν := hν.trans_lt (lt_succ ν)
  set κ := succ ν with hκdef
  -- Case A: Corollary B2
  by_cases hA : ∃ Y : Set X, κ ≤ #Y ∧ ∀ Z ⊆ Y, Z.WellFoundedOn (· > ·) → #Z < κ
  · obtain ⟨Y, hYκ, hYrev⟩ := hA
    have hY : #Y = κ := le_antisymm (hX ▸ mk_set_le Y) hYκ
    obtain ⟨H, -, hH3, hHχ⟩ := corollary_B2_of_wellFoundedOn (w := w) hreg Y hY
      (fun y _ => (mk_le_mk_of_subset fun x hx => hx.2).trans_lt (hpred y)) hYrev
    exact ⟨H, hH3, hHχ⟩
  push Not at hA
  -- every set with at least `κ` elements contains a `κ`-antichain
  have hext : ∀ Y : Set X, κ ≤ #Y →
      ∃ Z ⊆ Y, (∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) ∧ κ ≤ #Z := by
    intro Y hY
    obtain ⟨Z₀, hZ₀Y, hwf, hZ₀⟩ := hA Y hY
    obtain ⟨Z, hZZ₀, hZ, hZκ⟩ := exists_decreasing_of_wellFoundedOn w hreg hwf hZ₀
    exact ⟨Z, hZZ₀.trans hZ₀Y, hZ, hZκ⟩
  -- the cuts of `κ`-antichains
  set 𝒞 : Set (Set X) :=
    {U | ∃ Z : Set X, (∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) ∧ κ ≤ #Z ∧ U = up Z} with h𝒞def
  have hup𝒞 : ∀ U ∈ 𝒞, ∀ a ∈ U, ∀ b, a ≤ b → b ∈ U := by
    rintro _ ⟨Z, -, -, rfl⟩ a ha b hab
    exact mem_up_of_le ha hab
  have hIio : ∀ b : κ.ord.ToType, #(Iio b) < κ := fun b => by simpa using mk_Iio_lt b
  by_cases h𝒞 : κ ≤ #𝒞
  · -- Case B1: `κ` distinct cuts; Lemma B with the Erdős–Rado graph
    obtain ⟨hι, hE3, hEχ⟩ := erdos_rado κ hreg κ.ord.ToType (mk_ord_toType κ) hIio
    obtain ⟨emb⟩ := (Cardinal.le_def _ _).1 (hι.trans_le h𝒞)
    have hZc : ∀ U : 𝒞, ∃ Z : Set X,
        (∀ x ∈ Z, ∀ y ∈ Z, w x y → y < x) ∧ κ ≤ #Z ∧ (U : Set X) = up Z := fun U => U.2
    choose Zc hZcdec hZcκ hZcup using hZc
    obtain ⟨A, hdisj, hAsub, hAκ⟩ :=
      exists_disjoint_subsets hreg.aleph0_le hι (fun ξ => Zc (emb ξ)) fun ξ => hZcκ _
    refine ⟨blowUp (sierpinskiGraph w) (erdosRadoGraph κ.ord.ToType) A,
      blowUp_cliqueFree_of_E hdisj hE3, ?_⟩
    refine blowUp_chromaticCardinal hdisj (I := fun _ => {S : Set X | #S < κ})
      (fun _ => isCompleteIdeal_small hreg) (fun ξ => (hAκ ξ).not_gt) hEχ ?_
    intro ξ ξ' hξ B hB hBpos B' hB' hB'pos
    have hne : ξ ≠ ξ' := (erdosRadoGraph _).ne_of_adj hξ
    have hcut : up (Zc (emb ξ)) ≠ up (Zc (emb ξ')) := by
      rw [← hZcup, ← hZcup]
      exact fun h => hne (emb.injective (Subtype.ext h))
    rcases up_total (Zc (emb ξ)) (Zc (emb ξ')) with h | h
    · obtain ⟨y, hy, x, hx, hadj⟩ := exists_adj_of_up_ssubset w hreg.aleph0_le hpred
        (hZcdec _) (Set.ssubset_iff_subset_ne.2 ⟨h, hcut⟩) (hB'.trans (hAsub ξ'))
        (not_lt.1 hB'pos) (hB.trans (hAsub ξ)) (not_lt.1 hBpos)
      exact ⟨x, hx, y, hy, hadj.symm⟩
    · exact exists_adj_of_up_ssubset w hreg.aleph0_le hpred (hZcdec _)
        (Set.ssubset_iff_subset_ne.2 ⟨h, hcut.symm⟩) (hB.trans (hAsub ξ)) (not_lt.1 hBpos)
        (hB'.trans (hAsub ξ')) (not_lt.1 hB'pos)
  -- Case B2: fewer than `κ` cuts; then `χ(A) < κ`
  exfalso
  push Not at h𝒞
  -- the block just above each cut
  set Bk : Set X → Set X := fun U => {x | x ∈ U ∧ ∀ U' ∈ 𝒞, U' ⊂ U → x ∉ U'} with hBkdef
  set S : Set X := {x | ∀ U ∈ 𝒞, x ∉ Bk U} with hSdef
  -- (iii) in a block, every element has fewer than `κ` elements of the block above it
  have hiii : ∀ U ∈ 𝒞, ∀ t ∈ Bk U, #{y | y ∈ Bk U ∧ t ≤ y} < κ := by
    intro U hU t ht
    by_contra! h
    obtain ⟨Z', hZ'sub, hZ'dec, hZ'κ⟩ := hext _ h
    have hU'𝒞 : up Z' ∈ 𝒞 := ⟨Z', hZ'dec, hZ'κ, rfl⟩
    have hsubU : up Z' ⊆ U := up_subset (fun z hz => (hZ'sub hz).1.1) (hup𝒞 U hU)
    have htU' : t ∉ up Z' := by
      rintro ⟨z, hz, hzt⟩
      have hzt' : z = t := le_antisymm hzt (hZ'sub hz).2
      have htZ' : t ∈ Z' := hzt' ▸ hz
      obtain ⟨z'', hz'', htz''⟩ := exists_w_gt w hκ.le hpred hZ'κ t
      exact absurd (hZ'dec t htZ' z'' hz'' htz'') (not_lt.2 (hZ'sub hz'').2)
    have hss : up Z' ⊂ U := Set.ssubset_iff_subset_ne.2 ⟨hsubU, fun h => htU' (h ▸ ht.1)⟩
    obtain ⟨z, hz⟩ := nonempty_of_le_mk hκ.le hZ'κ
    exact (hZ'sub hz).1.2 (up Z') hU'𝒞 hss (subset_up Z' hz)
  -- (ii) the points in no block are fewer than `κ`
  have hii : #S < κ := by
    by_contra! hS
    obtain ⟨Z, hZS, hZdec, hZκ⟩ := hext S hS
    have hU𝒞 : up Z ∈ 𝒞 := ⟨Z, hZdec, hZκ, rfl⟩
    have hpart : ∀ U' : {U' : Set X // U' ∈ 𝒞 ∧ U' ⊂ up Z}, #(Z ∩ U'.1 : Set X) < κ := by
      rintro ⟨U', hU'𝒞, hU'⟩
      obtain ⟨z0, hz0Z, hz0U'⟩ : ∃ z0 ∈ Z, z0 ∉ U' := by
        by_contra! h
        have hsub : up Z ⊆ U' := up_subset h (hup𝒞 U' hU'𝒞)
        exact (Set.ssubset_iff_subset_ne.1 hU').2 (le_antisymm (Set.ssubset_iff_subset_ne.1 hU').1 hsub)
      refine (mk_le_mk_of_subset fun z hz => ?_).trans_lt (hpred z0)
      show w z z0
      rcases trichotomous_of w z z0 with h | h | h
      · exact h
      · exact absurd (h ▸ hz.2) hz0U'
      · exact absurd (hup𝒞 U' hU'𝒞 z hz.2 z0 (hZdec z0 hz0Z z hz.1 h).le) hz0U'
    have hT : #(⋃ U' : {U' : Set X // U' ∈ 𝒞 ∧ U' ⊂ up Z}, (Z ∩ U'.1 : Set X)) < κ := by
      refine (card_iUnion_lt_iff_forall_of_isRegular hreg ?_).2 hpart
      refine (mk_le_of_injective (f := fun U' => (⟨U'.1, U'.2.1⟩ : 𝒞)) fun a b h => ?_).trans_lt h𝒞
      have h' := congrArg Subtype.val h
      simp only at h'
      exact Subtype.ext h'
    obtain ⟨z, hzZ, hzT⟩ :
        ∃ z ∈ Z, z ∉ ⋃ U' : {U' : Set X // U' ∈ 𝒞 ∧ U' ⊂ up Z}, (Z ∩ U'.1 : Set X) := by
      by_contra! h
      exact absurd (hZκ.trans (mk_le_mk_of_subset h)) (not_le.2 hT)
    exact hZS hzZ (up Z) hU𝒞 ⟨subset_up Z hzZ, fun U' hU'𝒞 hU' hzU' =>
      hzT (mem_iUnion.2 ⟨⟨U', hU'𝒞, hU'⟩, hzZ, hzU'⟩)⟩
  -- (iv) a colouring of each block with `ν` colours
  have hcol : ∀ U : 𝒞, ∃ col : X → ν.ord.ToType,
      ∀ x ∈ Bk U, ∀ y ∈ Bk U, (sierpinskiGraph w).Adj x y → col x ≠ col y :=
    fun U => exists_piece_coloring w hν (Bk U) (hiii U U.2) hpred
  choose col hcol using hcol
  -- (v) the colouring of `A` with `#S + #𝒞 · ν < κ` colours
  classical
  let c : X → S ⊕ (𝒞 × ν.ord.ToType) := fun x =>
    if h : ∃ U : 𝒞, x ∈ Bk U then Sum.inr (h.choose, col h.choose x)
    else Sum.inl ⟨x, fun U hU hx => h ⟨⟨U, hU⟩, hx⟩⟩
  have hcpos : ∀ x (h : ∃ U : 𝒞, x ∈ Bk U), c x = Sum.inr (h.choose, col h.choose x) :=
    fun x h => dite_eq_left h
  have hcneg : ∀ x (h : ¬ ∃ U : 𝒞, x ∈ Bk U),
      c x = Sum.inl ⟨x, fun U hU hx => h ⟨⟨U, hU⟩, hx⟩⟩ :=
    fun x h => dite_eq_right h
  have hvalid : ∀ {x y : X}, (sierpinskiGraph w).Adj x y → c x ≠ c y := by
    intro x y hxy hc
    by_cases hx : ∃ U : 𝒞, x ∈ Bk U <;> by_cases hy : ∃ U : 𝒞, y ∈ Bk U
    · rw [hcpos x hx, hcpos y hy, Sum.inr.injEq, Prod.mk.injEq] at hc
      obtain ⟨hU, hcol'⟩ := hc
      rw [← hU] at hcol'
      have hyU : y ∈ Bk hx.choose := by rw [hU]; exact hy.choose_spec
      exact hcol hx.choose x hx.choose_spec y hyU hxy hcol'
    · rw [hcpos x hx, hcneg y hy] at hc
      exact Sum.inr_ne_inl hc
    · rw [hcneg x hx, hcpos y hy] at hc
      exact Sum.inl_ne_inr hc
    · rw [hcneg x hx, hcneg y hy, Sum.inl.injEq] at hc
      exact (sierpinskiGraph w).ne_of_adj hxy (congrArg Subtype.val hc)
  have hC : #(S ⊕ (𝒞 × ν.ord.ToType)) < κ := by
    simp only [mk_sum, mk_prod, lift_id, mk_ord_toType]
    exact add_lt_of_lt hκ.le hii (mul_lt_of_lt hκ.le h𝒞 (lt_succ ν))
  have hle := chromaticCardinal_le_of_coloring _ (SimpleGraph.Coloring.mk c hvalid)
  rw [hχ] at hle
  exact absurd hle (not_le.2 hC)

/-! ### The hypotheses of Theorem W can be met -/

/-- When the well-order is the linear order itself, the Sierpiński graph is complete, so its
chromatic number is the number of vertices. -/
theorem chromaticCardinal_sierpinskiGraph_lt {X : Type u} [LinearOrder X] [WellFoundedLT X] :
    (sierpinskiGraph (X := X) (· < ·)).chromaticCardinal = #X := by
  refine le_antisymm (chromaticCardinal_le_mk _)
    (le_chromaticCardinal _ (selfColoring _) fun C f => mk_le_of_injective (f := f) ?_)
  intro x y hxy
  by_contra hne
  rcases lt_or_gt_of_ne hne with h | h
  · exact f.valid (Or.inl ⟨h, h⟩) hxy
  · exact f.valid (Or.inr ⟨h, h⟩) hxy

/-- **Non-vacuity of Theorem W.** For every infinite `ν` the hypotheses of Theorem W hold for some
`X`, `<` and `w` (take `w = <` on the initial ordinal of `ν⁺`: the Sierpiński graph is then the
complete graph on `ν⁺` vertices). -/
theorem theoremW_hypotheses_nonvacuous (ν : Cardinal.{u}) :
    ∃ (X : Type u) (_ : LinearOrder X) (w : X → X → Prop) (_ : IsWellOrder X w),
      #X = succ ν ∧ (∀ x, #{y | w y x} < succ ν) ∧
        (sierpinskiGraph w).chromaticCardinal = succ ν := by
  refine ⟨(succ ν).ord.ToType, inferInstance, (· < ·), inferInstance, mk_ord_toType _,
    fun x => ?_, by rw [chromaticCardinal_sierpinskiGraph_lt, mk_ord_toType]⟩
  show #(Iio x) < succ ν
  simpa using mk_Iio_lt x

end Sierpinski1175
