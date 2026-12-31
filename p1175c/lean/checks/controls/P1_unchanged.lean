import Sierpinski1175
open Cardinal Sierpinski1175
/-! Positive control: Corollary B2, its cases for `ℝ` and Theorem W written out in full (universe 0),
closed by the proofs. Must be accepted. -/
theorem b2_control :
    ∀ (κ : Cardinal.{0}), κ.IsRegular →
    ∀ (X : Type) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w] (Y : Set X),
      #Y = κ → (∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ) →
      (¬ ∃ f : κ.ord.ToType → X, StrictAnti f ∧ ∀ i, f i ∈ Y) →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  corollary_B2
theorem reals_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}), ℵ₀ < κ → κ.IsRegular → κ ≤ 𝔠 →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ {x | #{y | w y x} < κ} ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  sierpinski_reals
theorem answer_c_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w],
      ∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ ℵ₀ < H.coe.chromaticCardinal :=
  answer_c
theorem reals_all_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}), ℵ₀ < κ → κ ≤ 𝔠 →
      (∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ) ∧
      (∃ H : (disagreementGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ) :=
  sierpinski_reals_all
theorem reals_induced_control :
    ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}) (Y : Set ℝ), ℵ₀ < κ → κ.IsRegular →
      κ ≤ #Y →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ :=
  sierpinski_reals_induced
theorem w_control :
    ∀ (ν : Cardinal.{0}), ℵ₀ ≤ ν →
    ∀ (X : Type) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w],
      #X = Order.succ ν → (∀ x, #{y | w y x} < Order.succ ν) →
      (sierpinskiGraph w).chromaticCardinal = Order.succ ν →
      ∃ H : (sierpinskiGraph w).Subgraph,
        H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = Order.succ ν :=
  theorem_W
