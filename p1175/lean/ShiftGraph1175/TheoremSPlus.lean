/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import ShiftGraph1175.TheoremS

/-!
# Theorem S⁺, the Lemma `cf (κ^{<κ}) ≥ κ`, and the Corollary (README §3.3–3.4)

**These results depend on two cited theorems that are not in Mathlib and are not proved here.**
They enter only as explicit hypotheses `hA : CitedTheoremA` and `hB : CitedTheoremB` of
`theorem_S_plus` and `corollary` (no `axiom` is declared anywhere in this project):

* `CitedTheoremA` (Todorcevic, Acta Math. 159 (1987), §5 (5.1)–(5.2), plus Solovay's splitting
  of stationary sets): for every infinite regular `ρ`, `ρ⁺ ↛ [ρ⁺]²_{ρ⁺}`.
* `CitedTheoremB` (Shelah, *Cardinal Arithmetic*, Ch. II, Conclusion 4.1(a), as stated by
  Eisworth): for every singular `ρ`, `Pr₁(ρ⁺, ρ⁺, cf ρ, cf ρ)`. What is assumed here is only its
  consequence `ρ⁺ ↛ [ρ⁺]²_{cf ρ}` (take the sets `t_α` of `Pr₁` to be singletons, [Ei10]); `Pr₁`
  itself is not formalized.

Both are stated with `NegSquareBracket λ θ`, our rendering of `λ ↛ [λ]²_θ`: a colouring of the
pairs of (a well-order of type the initial ordinal of) `λ` with `θ` colours that takes every colour
on the pairs of every subset of size `λ`.

The Lemma `le_cof_powerlt` (`cf (κ^{<κ}) ≥ κ` for regular `κ`, via König) is proved outright,
with no hypothesis.
-/

open Cardinal Set Order Function

universe u

namespace ShiftGraph1175

/-- `NegSquareBracket λ θ` is the negative square-bracket relation `λ ↛ [λ]²_θ`: there is a
colouring `f` of the pairs `(a, b)`, `a < b`, of `λ.ord.ToType` (a well-order of type the initial
ordinal of `λ`) with a set `T` of `θ` colours such that `f` takes every colour on the pairs of every
subset `A` of size `λ`. -/
def NegSquareBracket (lam θ : Cardinal.{u}) : Prop :=
  ∃ (T : Type u) (_ : #T = θ) (f : {p : lam.ord.ToType × lam.ord.ToType // p.1 < p.2} → T),
    ∀ A : Set lam.ord.ToType, #A = lam → f '' pairsIn A = Set.univ

/-- **Cited Theorem A** (Todorcevic 1987, §5, with Solovay splitting). For every infinite regular
cardinal `ρ`, `ρ⁺ ↛ [ρ⁺]²_{ρ⁺}`. Not proved here; used only as a hypothesis. -/
def CitedTheoremA : Prop :=
  ∀ ρ : Cardinal.{u}, ρ.IsRegular → NegSquareBracket (succ ρ) (succ ρ)

/-- **Cited Theorem B** (Shelah, Cardinal Arithmetic, Ch. II, Concl. 4.1(a)), in the consequence
used here: for every singular cardinal `ρ` (infinite, `cf ρ < ρ`), `ρ⁺ ↛ [ρ⁺]²_{cf ρ}`. Not proved
here; used only as a hypothesis. -/
def CitedTheoremB : Prop :=
  ∀ ρ : Cardinal.{u}, ℵ₀ ≤ ρ → ρ.ord.cof < ρ → NegSquareBracket (succ ρ) ρ.ord.cof

/-- **Theorem S⁺** (README §3.3). Let `κ` be regular and uncountable, and `ρ ≥ κ^{<κ}` with
`cf ρ ≥ κ`. Then for every `μ ≥ ρ⁺` and every well-order `α` of cardinality `μ`, `Sh_2(α)` has a
triangle-free subgraph of chromatic cardinal exactly `κ`. -/
def TheoremSPlus : Prop :=
  ∀ (κ : Cardinal.{u}), ℵ₀ < κ → κ.IsRegular →
  ∀ (ρ : Cardinal.{u}), κ ^< κ ≤ ρ → κ ≤ ρ.ord.cof →
  ∀ (μ : Cardinal.{u}), Order.succ ρ ≤ μ →
  ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], #α = μ →
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

/-- **Corollary** (README §3.4), in the form "for every `μ > 2^κ`". (The README's reading "every
shift graph of chromatic number `> κ`" goes through §3.0, `χ(Sh_2(μ)) > κ ↔ μ > 2^κ`, which is not
formalized here.) -/
def Corollary : Prop :=
  ∀ (κ : Cardinal.{u}), ℵ₀ < κ → κ.IsRegular →
  ∀ (μ : Cardinal.{u}), 2 ^ κ < μ →
  ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], #α = μ →
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

/-! ### The Lemma `cf (κ^{<κ}) ≥ κ` -/

/-- **Lemma** (README §3.3). For every regular `κ`, `cf (κ^{<κ}) ≥ κ`.

Proof (a variant of the README's, with no case split): let `τ = κ^{<κ}` and suppose
`λ = cf τ < κ`. Take a cofinal `S ⊆ τ` of size `λ`. Each `x ∈ S` has fewer than `τ` predecessors,
hence fewer than `κ^{θ_x}` for some `θ_x < κ`. By regularity `θ = sup θ_x ⊔ 1 < κ`, and
`τ = ⋃_{x ∈ S} [0, x]` has size `≤ λ · κ^θ = κ^θ ≤ τ`. So `τ = κ^θ`, and by König
`τ < τ^λ = κ^{θ·λ} ≤ τ` (as `θ·λ < κ`), a contradiction. -/
theorem le_cof_powerlt {κ : Cardinal.{u}} (hreg : κ.IsRegular) : κ ≤ (κ ^< κ).ord.cof := by
  have hκ := hreg.aleph0_le
  have h1κ : (1 : Cardinal) < κ := one_lt_aleph0.trans_le hκ
  have hκτ : κ ≤ κ ^< κ := by simpa using le_powerlt κ h1κ
  have hτ : ℵ₀ ≤ κ ^< κ := hκ.trans hκτ
  by_contra! hlt
  obtain ⟨S, hScof, hS⟩ := Order.exists_cof_eq (κ ^< κ).ord.ToType
  rw [Ordinal.cof_toType] at hS
  -- each point of `S` has fewer than `κ ^ θ_x` predecessors, for some `θ_x < κ`
  have hθ : ∀ x : S, ∃ θ < κ, #(Iio (x : (κ ^< κ).ord.ToType)) < κ ^ θ := by
    intro x
    have hx : #(Iio (x : (κ ^< κ).ord.ToType)) < κ ^< κ := by
      simpa using mk_Iio_lt (x : (κ ^< κ).ord.ToType)
    by_contra! h
    exact absurd (powerlt_le.2 h) (not_le.2 hx)
  choose θ hθκ hθx using hθ
  have hθs : (⨆ x, θ x) ⊔ 1 < κ :=
    max_lt (iSup_lt_of_lt_cof_ord (by rw [hreg.cof_ord]; exact hS.trans_lt hlt) hθκ) h1κ
  set θs := (⨆ x, θ x) ⊔ 1 with hθsdef
  have hB : κ ≤ κ ^ θs := by
    simpa using power_le_power_left hreg.ne_zero (le_max_right _ _ : (1 : Cardinal) ≤ θs)
  have hBinf : ℵ₀ ≤ κ ^ θs := hκ.trans hB
  -- `τ ≤ κ ^ θs`
  have hτB : κ ^< κ ≤ κ ^ θs := by
    have huniv : (univ : Set (κ ^< κ).ord.ToType) ⊆ ⋃ x : S, Iic (x : (κ ^< κ).ord.ToType) := by
      intro y _
      obtain ⟨x, hxS, hyx⟩ := hScof y
      exact mem_iUnion.2 ⟨⟨x, hxS⟩, hyx⟩
    have hIic : ∀ x : S, #(Iic (x : (κ ^< κ).ord.ToType)) ≤ κ ^ θs := by
      intro x
      rw [← Iio_insert]
      refine mk_insert_le.trans (add_lt_of_lt hBinf ?_ (one_lt_aleph0.trans_le hBinf)).le
      refine (hθx x).trans_le (power_le_power_left hreg.ne_zero ?_)
      exact (le_ciSup bddAbove_of_small x).trans (le_max_left _ _)
    have := (mk_le_mk_of_subset huniv).trans
      (mk_iUnion_le_of_le hBinf _ ((hS.trans_le hlt.le).trans hB) hIic)
    simpa using this
  have hτeq : κ ^< κ = κ ^ θs := le_antisymm hτB (le_powerlt κ hθs)
  -- König
  have hkonig := lt_power_cof_ord hτ
  generalize hl : (κ ^< κ).ord.cof = l at hkonig hlt
  have hpow : (κ ^< κ) ^ l ≤ κ ^< κ := by
    calc (κ ^< κ) ^ l = (κ ^ θs) ^ l := by rw [← hτeq]
      _ = κ ^ (θs * l) := power_mul.symm
      _ ≤ κ ^< κ := le_powerlt κ (mul_lt_of_lt hκ hθs hlt)
  exact absurd (hkonig.trans_le hpow) (lt_irrefl _)

/-! ### Claim 1⁺: a colouring from `ρ⁺ ↛ [ρ⁺]²_σ` -/

section Claim1Plus

variable {α : Type u} [LinearOrder α] [WellFoundedLT α]

/-- **Claim 1⁺.** From `ρ⁺ ↛ [ρ⁺]²_σ` with `κ ≤ σ` and `κ ≠ 0`, a colouring `c` of the vertices of
`Sh_2(α)` with a set of `κ` colours that takes all `κ` colours on `[X]^2` for every
`X ⊆ lowPart α ρ` with `#X ≥ ρ⁺`.

`lowPart α ρ` is mapped into `W = (ρ⁺).ord.ToType` by the strictly increasing map
`b ↦ typein b` (its points have at most `ρ` predecessors), the colouring `f` of `[W]²` is pulled
back, and composed with a surjection of the `σ` colours onto `κ` colours. -/
theorem claim1_plus {κ ρ σ : Cardinal.{u}} (hκσ : κ ≤ σ) (hκ0 : κ ≠ 0)
    (hneg : NegSquareBracket (succ ρ) σ) :
    ∃ (S : Type u) (_ : #S = κ) (c : {p : α × α // p.1 < p.2} → S),
      ∀ X ⊆ lowPart α ρ, succ ρ ≤ #X → #(c '' pairsIn X) = κ := by
  classical
  obtain ⟨T, hT, f, hf⟩ := hneg
  -- the colours `S = κ.ord.ToType` and a surjection `s : T → S`
  have hSne : Nonempty κ.ord.ToType := by rw [← mk_ne_zero_iff, mk_ord_toType]; exact hκ0
  have hST : #κ.ord.ToType ≤ #T := by rw [mk_ord_toType, hT]; exact hκσ
  obtain ⟨e⟩ := (Cardinal.le_def _ _).1 hST
  set s : T → κ.ord.ToType := invFun e with hs
  have hsurj : Surjective s := invFun_surjective e.injective
  -- the map `G : α → W`, strictly increasing on `lowPart α ρ`
  have hlt : ∀ b ∈ lowPart α ρ, Ordinal.typein (α := α) (· < ·) b < (succ ρ).ord := by
    intro b hb
    rw [lt_ord, Ordinal.card_typein]
    exact (show #(Iio b) ≤ ρ from hb).trans_lt (lt_succ ρ)
  have hW : Nonempty (succ ρ).ord.ToType := by
    rw [← mk_ne_zero_iff, mk_ord_toType]; exact (succ_pos ρ).ne'
  let G : α → (succ ρ).ord.ToType := fun b =>
    if h : b ∈ lowPart α ρ then Ordinal.ToType.mk ⟨Ordinal.typein (α := α) (· < ·) b, hlt b h⟩
    else Classical.arbitrary _
  have hG : ∀ a ∈ lowPart α ρ, ∀ b ∈ lowPart α ρ, (G a < G b ↔ a < b) := by
    intro a ha b hb
    simp only [G, dite_eq_left ha, dite_eq_left hb, OrderIso.lt_iff_lt]
    exact Ordinal.typein_lt_typein _
  -- the colouring
  let c : {p : α × α // p.1 < p.2} → κ.ord.ToType := fun p =>
    if h : G p.1.1 < G p.1.2 then s (f ⟨(G p.1.1, G p.1.2), h⟩) else Classical.arbitrary _
  refine ⟨κ.ord.ToType, mk_ord_toType κ, c, fun X hX hXc => ?_⟩
  -- `G '' X` has size `ρ⁺`
  have hinj : InjOn G X := by
    intro a ha b hb hab
    by_contra hne
    rcases lt_or_gt_of_ne hne with h | h
    · exact (ne_of_lt ((hG a (hX ha) b (hX hb)).2 h)) hab
    · exact (ne_of_gt ((hG b (hX hb) a (hX ha)).2 h)) hab
  have hA : #(G '' X) = succ ρ := by
    refine le_antisymm ((mk_set_le _).trans (mk_ord_toType _).le) ?_
    rw [mk_image_eq_of_injOn _ _ hinj]
    exact hXc
  -- `c` takes every colour on `[X]^2`
  have hall : c '' pairsIn X = Set.univ := by
    refine eq_univ_of_forall fun t => ?_
    obtain ⟨t', rfl⟩ := hsurj t
    have ht' : t' ∈ f '' pairsIn (G '' X) := by rw [hf _ hA]; trivial
    obtain ⟨⟨⟨w₁, w₂⟩, hw⟩, ⟨⟨a, ha, rfl⟩, ⟨b, hb, rfl⟩⟩, rfl⟩ := ht'
    have hab : a < b := (hG a (hX ha) b (hX hb)).1 hw
    refine ⟨⟨(a, b), hab⟩, ⟨ha, hb⟩, ?_⟩
    simp only [c, dite_eq_left hw]
  rw [hall, mk_univ, mk_ord_toType]

end Claim1Plus

/-! ### Theorem S⁺ and the Corollary -/

/-- The common core of Theorem S⁺: from `ρ⁺ ↛ [ρ⁺]²_σ` with `κ ≤ σ`, `κ` infinite and
`κ^{<κ} ≤ ρ`, every `Sh_2(α)` with `#α ≥ ρ⁺` has a triangle-free subgraph of chromatic cardinal
exactly `κ` (Claim 1⁺ and Claim 2). No regularity of `κ` is used here. -/
theorem of_negSquareBracket {κ ρ σ : Cardinal.{u}} (hκ : ℵ₀ ≤ κ) (hτ : κ ^< κ ≤ ρ) (hκσ : κ ≤ σ)
    (hneg : NegSquareBracket (succ ρ) σ) (α : Type u) [LinearOrder α] [WellFoundedLT α]
    (hα : succ ρ ≤ #α) :
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ := by
  have h1κ : (1 : Cardinal) < κ := one_lt_aleph0.trans_le hκ
  have hρ : ℵ₀ ≤ ρ := hκ.trans ((by simpa using le_powerlt κ h1κ : κ ≤ κ ^< κ).trans hτ)
  obtain ⟨S, hS, c, hc⟩ := claim1_plus (α := α) hκσ (aleph0_pos.trans_le hκ).ne' hneg
  refine ⟨subgraphOf c, cliqueFree_three c, le_antisymm ?_ ?_⟩
  · rw [← hS]
    exact chromaticCardinal_le_of_coloring _ (colouringOf c)
  · exact le_chromaticCardinal _ (colouringOf c)
      (claim2 hκ hτ hρ ((lt_succ ρ).trans_le hα) hS c fun X hX hXc => (hc X hX hXc).ge)

/-- **Theorem S⁺** without the hypothesis that `κ` is regular (see `theorem_S_plus_of_not_regular`
below for why this matters): from the two cited theorems (explicit hypotheses, not axioms). -/
theorem theorem_S_plus_general (hA : CitedTheoremA.{u}) (hB : CitedTheoremB.{u})
    (κ : Cardinal.{u}) (hκ : ℵ₀ < κ) (ρ : Cardinal.{u}) (hτ : κ ^< κ ≤ ρ) (hcf : κ ≤ ρ.ord.cof)
    (μ : Cardinal.{u}) (hμ : Order.succ ρ ≤ μ)
    (α : Type u) [LinearOrder α] [WellFoundedLT α] (hα : #α = μ) :
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ := by
  have hκρ : κ ≤ ρ := hcf.trans (Ordinal.cof_ord_le ρ)
  have hρ : ℵ₀ ≤ ρ := hκ.le.trans hκρ
  -- a colouring onto `σ ≥ κ` colours on every large set: Theorem A or Theorem B
  obtain ⟨σ, hκσ, hneg⟩ : ∃ σ : Cardinal.{u}, κ ≤ σ ∧ NegSquareBracket (succ ρ) σ := by
    by_cases hreg : ρ ≤ ρ.ord.cof
    · exact ⟨succ ρ, hκρ.trans (le_succ ρ), hA ρ ⟨hρ, hreg⟩⟩
    · exact ⟨ρ.ord.cof, hcf, hB ρ hρ (not_le.1 hreg)⟩
  exact of_negSquareBracket hκ.le hτ hκσ hneg α (hα ▸ hμ)

/-- **Theorem S⁺**, from the two cited theorems (explicit hypotheses, not axioms). -/
theorem theorem_S_plus (hA : CitedTheoremA.{u}) (hB : CitedTheoremB.{u}) : TheoremSPlus.{u} :=
  fun κ hκ _ => theorem_S_plus_general hA hB κ hκ

/-- **Corollary**, from the two cited theorems (explicit hypotheses, not axioms): for regular
uncountable `κ` and every `μ > 2^κ`, `Sh_2(μ)` has a triangle-free subgraph of chromatic cardinal
exactly `κ`. Proof: `κ^{<κ} ≤ κ^κ = 2^κ < μ`, and `cf (κ^{<κ}) ≥ κ` by the Lemma, so Theorem S⁺
applies with `ρ = κ^{<κ}`. -/
theorem corollary (hA : CitedTheoremA.{u}) (hB : CitedTheoremB.{u}) : Corollary.{u} := by
  intro κ hκ hreg μ hμ α _ _ hα
  have hτ : κ ^< κ ≤ 2 ^ κ := by
    rw [← power_self_eq hreg.aleph0_le]
    exact powerlt_le.2 fun x hx => power_le_power_left hreg.ne_zero hx.le
  exact theorem_S_plus hA hB κ hκ hreg (κ ^< κ) le_rfl (le_cof_powerlt hreg) μ
    (succ_le_of_lt (hτ.trans_lt hμ)) α hα

/-! ### An observation beyond the README (not refereed) -/

/-- **Observation (not in the README, not refereed).** The proof of Theorem S⁺ never uses the
regularity of `κ`. Taking `ρ = (κ^{<κ})⁺`, which is regular, Cited Theorem A alone gives, for
**every** uncountable `κ`, singular ones included: every `Sh_2(α)` with `#α ≥ (κ^{<κ})⁺⁺` has a
triangle-free subgraph of chromatic cardinal exactly `κ`. (README §5 lists singular `κ` as not
covered; this covers it for shift graphs, modulo Todorcevic's theorem.) -/
theorem theorem_S_plus_of_not_regular (hA : CitedTheoremA.{u}) (κ : Cardinal.{u}) (hκ : ℵ₀ < κ)
    (α : Type u) [LinearOrder α] [WellFoundedLT α] (hα : succ (succ (κ ^< κ)) ≤ #α) :
    ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ := by
  have h1κ : (1 : Cardinal) < κ := one_lt_aleph0.trans hκ
  have hκτ : κ ≤ κ ^< κ := by simpa using le_powerlt κ h1κ
  have hreg : (succ (κ ^< κ)).IsRegular := isRegular_succ (hκ.le.trans hκτ)
  exact of_negSquareBracket hκ.le (le_succ _) ((hκτ.trans (le_succ _)).trans (le_succ _))
    (hA _ hreg) α hα

/-- The threshold form of the observation, the shape of FC's `erdos_1175` restricted to shift
graphs (threshold on the size of the index set, as in `exists_threshold`): for **every**
uncountable `κ` there is `μ₀` such that every `Sh_2(α)` with `#α ≥ μ₀` has a triangle-free subgraph
of chromatic cardinal exactly `κ`. Assumes Cited Theorem A. -/
theorem exists_threshold_of_citedA (hA : CitedTheoremA.{u}) (κ : Cardinal.{u}) (hκ : ℵ₀ < κ) :
    ∃ μ₀ : Cardinal.{u}, ∀ (α : Type u) [LinearOrder α] [WellFoundedLT α], μ₀ ≤ #α →
      ∃ H : (shiftGraph α).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  ⟨succ (succ (κ ^< κ)), fun α _ _ hα => theorem_S_plus_of_not_regular hA κ hκ α hα⟩

end ShiftGraph1175
