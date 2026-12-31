/-
Copyright (c) 2026 Nacho Mascort. Released under the MIT license (see LICENSE).
Written by Claude (Anthropic).
-/
import Sierpinski1175.FC.ChromaticCardinal
import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.SetTheory.Cardinal.Regular
import Mathlib.Order.WellFoundedSet
import Mathlib.Analysis.Real.Cardinality

/-!
# Definitions and the statements of Lemma B, Corollary B2 and Theorem W

All chromatic numbers are Formal Conjectures' `SimpleGraph.chromaticCardinal` (copied verbatim in
`Sierpinski1175.FC.ChromaticCardinal`), and every conclusion has the shape of FC's `erdos_1175`
conclusion: a subgraph `H : G.Subgraph` (vertices and edges may be deleted) with
`H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ`.

* `IsCompleteIdeal κ I`: `I` is a `κ`-complete ideal of subsets of `V`.
* `blowUp G E A`: for a graph `G` on `V`, a graph `E` on an index type `ι` and columns
  `A : ι → Set V`, the subgraph of `G` with vertices `⋃ ξ, A ξ` and the `G`-edges between `A ξ` and
  `A ξ'` for the `E`-edges `ξξ'`.
* `LemmaB`: the blow-up lemma (README §4.1, NOTES §2).
* `Triple α`, `erdosRadoGraph α`: the increasing triples of a linear order `α`, and the
  Erdős–Rado graph on them (`{a₀,a₁,a₃}` adjacent to `{a₂,a₄,a₅}` for `a₀ < ⋯ < a₅`), a
  triangle-free graph with `κ` vertices and chromatic number `κ` for `α` of order type `κ`.
* `sierpinskiGraph w`: for a linear order `<` on `X` and a well-order `w` on `X`, the Sierpiński
  graph (Erdős–Hajnal 1978, Def. 0.6(a)), called the agreement graph in NOTES §3: `x` and `y` are
  adjacent when `<` and `w` order them the same way.
* `disagreementGraph w`: the complementary rule, `x` and `y` adjacent when `<` and `w` order them
  in opposite ways (Sierpiński's classical colouring).
* `CorollaryB2`, `SierpinskiReals`: Corollary B2 (NOTES §3) and its case `X = ℝ`, which answers
  question (c) of EPAD submission 7mjpvq.
* `AnswerC`: that answer, "no", as stated in the question.
* `SierpinskiRealsAll`, `SierpinskiRealsInduced`: the rest of that answer (every uncountable
  `κ ≤ 2^ℵ₀`, singular ones included, and for the disagreement graph too; and every set of at least
  `κ` reals, for regular uncountable `κ`).
* `TheoremW`: Theorem W (README §4.3, NOTES §4).

Orders. In NOTES the Sierpiński graph is built from a well-order `<_w` and a linear order `<_r`.
Here `<_r` is the order instance `<` of `X` (on `ℝ` it is the usual order) and `<_w` is a relation
`w` with `[IsWellOrder X w]`.

Order type `κ`. "`<_w` restricted to `Y` has order type `κ`" (`κ` a cardinal, i.e. an initial
ordinal) is written in cardinal form: `#Y = κ` and every proper `w`-initial segment of `Y` has fewer
than `κ` elements. "`(Y, <_r)` contains no strictly decreasing `κ`-sequence" is written with the
initial ordinal of `κ` as the index well-order `κ.ord.ToType`.
-/

open Cardinal Set Function

universe u

namespace Sierpinski1175

/-! ### Lemma B -/

/-- `I` is a `κ`-complete ideal of subsets of `V`: it contains `∅`, it is closed under subsets, and
it is closed under unions of fewer than `κ` members. (A set is *positive* when it is not in `I`.) -/
structure IsCompleteIdeal {V : Type u} (κ : Cardinal.{u}) (I : Set (Set V)) : Prop where
  empty_mem : ∅ ∈ I
  subset_mem : ∀ ⦃S T : Set V⦄, T ∈ I → S ⊆ T → S ∈ I
  iUnion_mem : ∀ (J : Type u) (S : J → Set V), #J < κ → (∀ j, S j ∈ I) → (⋃ j, S j) ∈ I

/-- The blow-up of `G` along `E` with columns `A`: the subgraph of `G` with vertices `⋃ ξ, A ξ`
whose edges are the `G`-edges between `A ξ` and `A ξ'` for the `E`-edges `ξξ'` (NOTES §2: "the
graph of all `G`-edges between `A_ξ` and `A_ξ'` for `ξξ' ∈ E`"). -/
def blowUp {V ι : Type u} (G : SimpleGraph V) (E : SimpleGraph ι) (A : ι → Set V) :
    G.Subgraph where
  verts := ⋃ ξ, A ξ
  Adj x y := G.Adj x y ∧ ∃ ξ ξ', E.Adj ξ ξ' ∧ x ∈ A ξ ∧ y ∈ A ξ'
  adj_sub h := h.1
  edge_vert := fun ⟨_, ξ, _, _, hx, _⟩ => mem_iUnion.2 ⟨ξ, hx⟩
  symm := ⟨fun _ _ ⟨h, ξ, ξ', hE, hx, hy⟩ => ⟨h.symm, ξ', ξ, hE.symm, hy, hx⟩⟩

/-- **Lemma B** (blow-up lemma, README §4.1, NOTES §2). Let `A ξ` (`ξ : ι`) be pairwise disjoint sets of
vertices of `G`, each carrying a `κ`-complete ideal `I ξ` with `A ξ ∉ I ξ`, and let `E` be a graph
on `ι` with chromatic number `κ`. Suppose (density) that for every edge `ξξ'` of `E` and all positive
`B ⊆ A ξ`, `B' ⊆ A ξ'` there is a `G`-edge between `B` and `B'`. Then the blow-up `H` has chromatic
number exactly `κ`; `H` is triangle-free if `E` is, and also if `G` is.

No hypothesis on `κ` is needed (NOTES assume `κ` regular uncountable; the proof only uses
`κ`-completeness). -/
def LemmaB : Prop :=
  ∀ (κ : Cardinal.{u}) (V ι : Type u) (G : SimpleGraph V) (E : SimpleGraph ι) (A : ι → Set V)
    (I : ι → Set (Set V)),
    Pairwise (Disjoint on A) → (∀ ξ, IsCompleteIdeal κ (I ξ)) → (∀ ξ, A ξ ∉ I ξ) →
    E.chromaticCardinal = κ →
    (∀ ξ ξ', E.Adj ξ ξ' → ∀ B ⊆ A ξ, B ∉ I ξ → ∀ B' ⊆ A ξ', B' ∉ I ξ' →
      ∃ x ∈ B, ∃ y ∈ B', G.Adj x y) →
    (blowUp G E A).coe.chromaticCardinal = κ ∧
      (E.CliqueFree 3 → (blowUp G E A).coe.CliqueFree 3) ∧
      (G.CliqueFree 3 → (blowUp G E A).coe.CliqueFree 3)

/-! ### The Erdős–Rado graph -/

/-- The increasing triples `a < b < c` of a linear order `α` (the 3-element subsets of `α`). -/
@[ext]
structure Triple (α : Type u) [LinearOrder α] where
  a : α
  b : α
  c : α
  hab : a < b
  hbc : b < c

/-- `ErdosRadoArrow s t`: the six points of `s` and `t` are ordered `s.a < s.b < t.a < s.c < t.b < t.c`,
i.e. `s = {a₀, a₁, a₃}` and `t = {a₂, a₄, a₅}` for some `a₀ < a₁ < a₂ < a₃ < a₄ < a₅`. -/
def ErdosRadoArrow {α : Type u} [LinearOrder α] (s t : Triple α) : Prop :=
  s.b < t.a ∧ t.a < s.c ∧ s.c < t.b

/-- The Erdős–Rado graph on the increasing triples of `α` (Erdős–Rado 1960; the form used here is
Reiher, *Graphs of large girth*, Theorem 3.15): for all `a₀ < a₁ < a₂ < a₃ < a₄ < a₅` the triple
`{a₀, a₁, a₃}` is adjacent to `{a₂, a₄, a₅}`. -/
def erdosRadoGraph (α : Type u) [LinearOrder α] : SimpleGraph (Triple α) where
  Adj s t := ErdosRadoArrow s t ∨ ErdosRadoArrow t s
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun s h => by
    rcases h with ⟨h1, -, -⟩ | ⟨h1, -, -⟩ <;> exact lt_asymm h1 s.hab⟩

/-- **The Erdős–Rado theorem** for regular `κ` (Erdős–Rado 1960): if `α` has order type `κ`
(`#α = κ` and every proper initial segment has fewer than `κ` elements), the Erdős–Rado graph on the
triples of `α` is a triangle-free graph with `κ` vertices and chromatic number `κ`. -/
def ErdosRado : Prop :=
  ∀ (κ : Cardinal.{u}), κ.IsRegular → ∀ (α : Type u) [LinearOrder α], #α = κ →
    (∀ b : α, #(Iio b) < κ) →
    #(Triple α) = κ ∧ (erdosRadoGraph α).CliqueFree 3 ∧ (erdosRadoGraph α).chromaticCardinal = κ

/-! ### Sierpiński graphs and Corollary B2 -/

/-- The **Sierpiński graph** of the linear order `<` of `X` and a well-order `w` of `X`
(Erdős–Hajnal 1978, Def. 0.6(a); the agreement graph `A = Comp(<_w ∩ <_r)` of NOTES §3): `x` and
`y` are adjacent when `<` and `w` order them the same way. -/
def sierpinskiGraph {X : Type u} [LinearOrder X] (w : X → X → Prop) : SimpleGraph X where
  Adj x y := (x < y ∧ w x y) ∨ (y < x ∧ w y x)
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun _ h => by rcases h with ⟨h, -⟩ | ⟨h, -⟩ <;> exact lt_irrefl _ h⟩

/-- The **disagreement graph**: `x` and `y` are adjacent when `<` and `w` order them in opposite
ways. On `ℝ` this is Sierpiński's classical colouring of pairs. -/
def disagreementGraph {X : Type u} [LinearOrder X] (w : X → X → Prop) : SimpleGraph X where
  Adj x y := (x < y ∧ w y x) ∨ (y < x ∧ w x y)
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun _ h => by rcases h with ⟨h, -⟩ | ⟨h, -⟩ <;> exact lt_irrefl _ h⟩

/-- **Corollary B2** (README §4.2, NOTES §3). Let `X` carry a linear order `<` and a well-order `w`, let `κ` be
regular, and let `Y ⊆ X` be such that `w` restricted to `Y` has order type `κ` and `(Y, <)` contains
no strictly decreasing `κ`-sequence. Then the Sierpiński graph restricted to `Y` has a triangle-free
subgraph of chromatic number exactly `κ`.

NOTES assume `κ` regular *uncountable*; the proof also works for `κ = ℵ₀`, so only regularity is
assumed. -/
def CorollaryB2 : Prop :=
  ∀ (κ : Cardinal.{u}), κ.IsRegular →
  ∀ (X : Type u) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w] (Y : Set X),
    #Y = κ → (∀ y ∈ Y, #{x | x ∈ Y ∧ w x y} < κ) →
    (¬ ∃ f : κ.ord.ToType → X, StrictAnti f ∧ ∀ i, f i ∈ Y) →
    ∃ H : (sierpinskiGraph w).Subgraph, H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

/-- **Corollary B2 for the reals** (README §4.2, NOTES §3; the answer "no" to question (c) of EPAD 7mjpvq). For
every well-order `w` of `ℝ` (in particular one of type `2^ℵ₀`, as in Sierpiński's graph) and every
regular uncountable `κ ≤ 2^ℵ₀`, Sierpiński's graph on `ℝ` (reals joined when the usual order and
`w` agree) has a triangle-free subgraph of chromatic number exactly `κ`, inside the first `κ`
elements of `w`. -/
def SierpinskiReals : Prop :=
  ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}), ℵ₀ < κ → κ.IsRegular → κ ≤ 𝔠 →
    ∃ H : (sierpinskiGraph w).Subgraph,
      H.verts ⊆ {x | #{y | w y x} < κ} ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

/-- **Question (c) of EPAD 7mjpvq, answered "no"** (README §4.2). The question: under `¬CH`, are
all triangle-free subgraphs of Sierpiński's graph countably chromatic? For every well-order `w` of
`ℝ` (of type `2^ℵ₀` or not, with or without CH), Sierpiński's graph has a triangle-free subgraph
that is not countably chromatic. -/
def AnswerC : Prop :=
  ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w],
    ∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ ℵ₀ < H.coe.chromaticCardinal

/-- **The answer to question (c) of EPAD 7mjpvq, in full** (README §4.2). For every well-order `w`
of `ℝ` and **every** cardinal `κ` with `ℵ₀ < κ ≤ 2^ℵ₀` (singular `κ` included), both Sierpiński's
graph (agreement) and the disagreement graph of `w` have a triangle-free subgraph of chromatic number
exactly `κ`. -/
def SierpinskiRealsAll : Prop :=
  ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}), ℵ₀ < κ → κ ≤ 𝔠 →
    (∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ) ∧
    (∃ H : (disagreementGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ)

/-- **Induced subgraphs of Sierpiński's graph** (README §4.2, "Consequence", there for `κ = ℵ₁`).
For every well-order `w` of `ℝ`, every regular uncountable `κ` and every set `Y` of at least `κ`
reals, Sierpiński's graph has a triangle-free subgraph with vertices in `Y` (hence a subgraph of the
induced subgraph on `Y`) of chromatic number exactly `κ`. -/
def SierpinskiRealsInduced : Prop :=
  ∀ (w : ℝ → ℝ → Prop) [IsWellOrder ℝ w] (κ : Cardinal.{0}) (Y : Set ℝ), ℵ₀ < κ → κ.IsRegular →
    κ ≤ #Y →
    ∃ H : (sierpinskiGraph w).Subgraph,
      H.verts ⊆ Y ∧ H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ

/-! ### Theorem W -/

/-- **Theorem W** (README §4.3, NOTES §4). Let `κ` be an uncountable successor cardinal, and let `X` carry a
well-order `w` of order type `κ` and a linear order `<`. If the Sierpiński graph `A` has chromatic
number `κ`, then `A` has a triangle-free subgraph of chromatic number exactly `κ`. -/
def TheoremW : Prop :=
  ∀ (ν : Cardinal.{u}), ℵ₀ ≤ ν →
  ∀ (X : Type u) [LinearOrder X] (w : X → X → Prop) [IsWellOrder X w],
    #X = Order.succ ν → (∀ x, #{y | w y x} < Order.succ ν) →
    (sierpinskiGraph w).chromaticCardinal = Order.succ ν →
    ∃ H : (sierpinskiGraph w).Subgraph, H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = Order.succ ν

end Sierpinski1175
