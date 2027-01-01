# GUESS.md: can we build the model for Row? (Erdős #1175, κ = ℵ1, η = ℵ_ω)

Written 1 Jan 2027 (started 12:25 CET). Labels: **PROVED** (complete argument here, self-checked), **SKETCH**,
**HOPE**. Referee record: §7. Text only; no web used; no code run.

Notation as in ../../p1175h/notes/U.md (=[U]), REPLY.md (=[R]), KC.md, ../../p1175h/notes/OPP.md (=[O]), p1175d README (=[D]),
p1175f README (=[F]). η is singular with cf η = ω, λ = η⁺, V ⊨ ZFC + GCH unless said otherwise. D_a = a × η,
J_ba = {j ∈ D_b : z_b(j) = z_a(j)}, "dangerous" = |J_ba| < η. 𝔊^{T,W}_η is [U] Definition 1.1, 𝔊_η is [D] §7.4,
𝔖^υ is the sparse label game of [O] Corollary M.1 (𝔖 := 𝔖^0).

## 0. Verdict

- **I1 is now a theorem** (Theorem 1.1, PROVED from [U]). In [U] Theorem 8.1 the hypothesis "Row has a winning
  strategy in 𝔊^{T,W}_η" can be weakened to "**Opponent has no winning strategy**". Row may read σ, so guessing σ is
  never needed.
- **Guessing principles cannot give a Row win on their own** (§2, PROVED; the consistency input is [EsHa24] as used
  in [D], [E], [F]). An Opponent winning strategy survives every outer model with the same H(λ) (Lemma 2.1). Such
  models are given, for instance, by adding ♦_λ, ♦_λ(S), □_η, Cohen subsets of λ, or generic partial row families
  of size < λ. So, relative to a huge cardinal, ZFC + GCH + (any finite conjunction of these) is consistent with
  "Opponent wins 𝔊^{T,W}_η, 𝔊_η and every 𝔖^υ with labels alone" (Theorem 2.2). A Row win must also refute (K),
  and no such principle can do that over a (K)-model. This closes approach (a), and (b) in its < λ-closed forms as
  a way of *creating* a Row win; such generics may still serve as proof tools over a ground that already has no
  Opponent w.s. (Remark 2.4), as G_P does in Theorem D. It also answers the coordinator's 𝔖 suggestion: ♦ at
  ℵ_{ω+1} makes the *guessing* easy, but guessing was never the problem.
- **Restrictions do suffice; counting is not the obstruction** (§3, PROVED). A labelling is defeated at a point δ
  where ♦ guesses it, or where an elementary submodel M ∋ σ has M ∩ λ = δ. There the top's own label class has order
  type exactly δ below δ. A **sufficient** condition for a Row win is one **local lemma LL(δ)**: at a position of
  length δ = M ∩ λ, some non-faulty next row is *rich* for every label class of order type δ. LL is a statement about
  H(λ). By Theorem 2.2 it cannot follow from ZFC + GCH + principles forceable over a (K)-model, and at those points it
  fails against the (K)-labelling wherever (K) holds (Remark 3.5).
- **Reading σ gives nothing at a single step** (Lemma 3.1, PROVED). A *greedy* σ (one that picks a non-rich class
  whenever one exists; every winning σ behaves so at the positions it reaches) lets Row win at a step only through a
  non-faulty move that is rich for *all* η classes. The use of σ is to steer the position there. Against fixed rows
  this is the same local lemma.
- **Approach (c)** (§4, SKETCH): the Theorem D diagonal top provides exactly the point δ = M ∩ λ of §3. But its
  captures are balanced ([O] Obs. 3.2), so LL(δ) fails for it. A model for Row needs an **unbalanced capture** at
  the diagonal top: ℵ_{n+1} same-label predecessors with windows ≤ ℵ_n. No such principle is known, and by §2 it
  cannot be a ♦/□-type principle; it must refute (K). (Heuristic: its source would be small forcing, i.e. new subsets
  of the ω_n as K in L[K], or fine structure.)
- **Does such a model exist?** Not decided. The target is now precise (§5): a GCH model satisfying an unbalanced
  capture principle UCP, not forceable over a (K)-model as in Theorem 2.2, with UCP ⇒ LL ⇒ "Opponent has no winning strategy in 𝔖".
  Even then, 𝔖 is only necessary: [O] Theorem M is one-way (an Opponent w.s. in 𝔖^υ gives one in 𝔊, not
  conversely), and the reply layer adds a "spread replies" condition (Remark 3.6).

| item | label |
|---|---|
| Theorem 1.1 (I1: "Opponent has no w.s." suffices for [U] Thm 8.1) | PROVED (from [U]) |
| Lemma 2.1 (Opponent w.s. persist to outer models with no new < λ-sequences) | PROVED |
| Theorem 2.2 (no principle forceable over a (K)-model, as stated, gives a Row win) | PROVED modulo [EsHa24] via [F] Cor 8.2(b), [D] Thm 8.6, [E] §2 |
| Corollary 2.3 (examples: ♦_λ(S), □_η, Cohen, partial row families), Remark 2.4 (L[K] vs L[K][G_P]; the Row side already holds in L[H(λ)]) | PROVED (standard facts cited); last bullet of 2.4 heuristic |
| Lemma 3.1 (one-step criterion in 𝔖), Corollary 3.2 | PROVED |
| Proposition 3.3 (elementary submodels replace ♦; order type δ) | PROVED |
| Proposition 3.4 (fixed rows from ♦_λ(S) + LL) | PROVED |
| Remark 3.5 (LL contains the label layer; LL fails under (K)) | PROVED |
| Remark 3.5′ (static 𝒴-test for fixed rows) | PROVED (self-checked; added after the referee pass) |
| Remark 3.6 (𝔖 is only necessary; spread replies) | SKETCH |
| §4 (diagonal top is the right δ; it is balanced) | SKETCH |
| §5 (what a model must supply: UCP) | HOPE |

## 1. I1: "Opponent has no winning strategy" is enough

**Theorem 1.1 (I1) [PROVED].** Let V ⊨ ZFC + GCH, η singular with cf η = ω, λ = η⁺, Λ = λ⁺. Suppose that in V,
Opponent has no winning strategy in 𝔊^{T,W}_η. Then the conclusion of [U] Theorem 8.1 holds: P = P_Λ of [U] §4 forces
that cardinals, cofinalities and GCH are those of V, and that G is a triangle-free graph on λ with χ(G) = λ and no
subgraph of chromatic number exactly ℵ1.

More precisely, it suffices that no strategy of the form Tr = Tr(r_0, ḣ, ◁) defined below is winning for Opponent.

*Proof.* Everything except χ(G) = λ is [U] Lemmas 4.6, 4.7 and 4.8, which do not mention the game. We re-run the
proof of [U] Theorem 7.1. Suppose r_0 ∈ P forces "ḣ: λ → η is a proper colouring of G". Fix a well-order ◁ of a
large H(θ).

*The trial strategy Tr.* (Renamed from τ, which in [U] is the transport map τ(n) = 2n + 4.) A *position at step a* is a sequence ⟨(m_b, o_b) : b < a⟩⌢m_a of Row moves m_b = (z_b, T_b, 𝒲_b)
and Opponent moves o_b = (k_b, u_b), the last entry being Row's move at a. By recursion on a we define *clean*
positions, Tr on all positions at step a, and auxiliary data Aux(p) for clean p. A position p at step a is *clean*
if no Row move m_b (b ≤ a) is faulty, no step b < a has a match, and o_b = Tr(p↾b) for every b < a (Tr is already
defined at the shorter positions p↾b). The last clause is needed: Lemma 6.1 uses the stored moves (k_b, u_b)
through (Inv_b), which can fail if Opponent deviated from Tr. The data Aux(p) are: the chain of [U] Theorem 7.1 built so far (a descending sequence in P with
strictly increasing lengths whose limit members are fusions), and the step data S_b, j↾S_{≤b}, e_b, γ_b, r*_b for
b ≤ a (entries repeated at consecutive steps, such as r*_b followed by the same condition as the next base, are listed
once, so the lengths increase strictly).
- If p is not clean, Tr(p) = (0, the constant map 0). (The play has already ended, or Opponent left Tr; no play
  according to Tr passes through such a p while it is still running.)
- If p is clean: for b < a the data Aux(p↾b) are already defined, and they cohere along p (each is computed from the
  previous ones by the same recursion). Let r be r_0 if a = 0, r*_{a−1} if a is a successor, and the fusion of the
  chain so far if a is a limit. The fusion exists by [U] Lemma 4.4, because the chain is descending, its lengths
  increase strictly, and its limit members are fusions; its length is < λ because a < λ and each step adds a chain
  of length < λ (λ regular).
  Run the classification of [U] §5 at step a from r, with Row's move m_a, making every choice ◁-least. This gives
  S_a, e_a, γ_a and r*_a ≤ r. The hypotheses of [U] Lemma 6.1 now hold. The base conditions descend; the
  classification has been run at every b ≤ a; (Inv_b) holds for b < a, since the Opponent moves in p are Tr's (p is
  clean) and Tr's earlier outputs were produced by Lemma 6.1; and Row's move at a is not faulty, since p is clean. Lemma 6.1, with ◁-least choices, gives (k_a, u_a)
  such that (Inv_a) holds and no targeted dangerous (b, a) is a match. Put Tr(p) = (k_a, u_a) and extend Aux.

Tr is a function in V: it is defined by a recursion in V from r_0, ḣ, ◁ and the bookkeeping names g_ξ.

*The contradiction.* Tr is not winning, so some play according to Tr is won by Row. In 𝔊^{T,W}_η every play is won
by exactly one player ([U] Def 1.1: the play stops at the first faulty Row move, when Opponent wins, or at the first
match, when Row wins; otherwise Opponent wins). So there is a step a such that Row's moves at all b ≤ a are not
faulty, no step b < a has a match, and some targeted dangerous (b, a) is a match. The position p at step a is
clean (Opponent's moves in it are Tr's), so Tr(p) = (k_a, u_a) comes from Lemma 6.1, and no targeted dangerous (b, a) is a match. Contradiction. So no
condition forces a proper η-colouring of G. Hence P ⊩ χ(G) > η, i.e. χ(G) = λ = |G|. ∎

*Remarks.*
- "Row has a winning strategy" ⇒ "Opponent has none" is trivial. The converse would need determinacy of a game of
  length λ with an open winning set for Row. The usual Gale–Stewart argument breaks down at limit steps, so the
  converse is not known. This is the content of I1 ([R] §3A, third referee, agreed at the SKETCH level; now PROVED).
- Row's play against Tr may depend on Tr. So the uniformity problems of KC.md (Row must learn C) and the "count of
  2^λ strategies" both disappear. No guessing of σ is ever needed.
- The same proof gives the analogous statement for any variant of the game for which [U] Lemma 6.1 supplies Opponent's
  answer, e.g. 𝔊^{T,W}_η with fewer targets.

## 2. Absoluteness: why ♦, □ and generic row families cannot help

**Lemma 2.1 (persistence of Opponent strategies) [PROVED].** Let V ⊆ W be transitive models of ZFC (e.g. W = V[G])
such that every sequence of ordinals of length < λ that lies in W lies in V. Let Γ be one of 𝔊^{T,W}_η, 𝔊^T_η,
𝔊_η, or 𝔖^υ with υ ∈ V a first-reply rule. If σ ∈ V is a winning strategy for Opponent in Γ in V, then σ is a
winning strategy for Opponent in Γ in W.

*Proof.*
- λ and η have the same meaning in W. A collapse of λ, or of any cardinal ≤ λ, would add a sequence of ordinals of
  length ≤ η.
- Every element of H(λ)^W is coded by a subset of some ordinal < λ, of size ≤ η, hence by a sequence of ordinals of
  length ≤ η. So H(λ)^W = H(λ)^V. Each move of Γ (a row z: D_a → ω, a target set T ⊆ a, a family 𝒲 of ≤ η subsets of
  D_a, a label, a reply D_a → ω1) lies in H(λ). A position of length a < λ is a sequence of length a of moves, coded
  by a sequence of ordinals of length |a|·η ≤ η. So the set of positions is the same in V and W. So are the
  relations "Row's move is faulty", "(b, a) is a (targeted, dangerous) match", "sparseness fails at a". They
  involve only the position, the parameters η, υ, and cardinalities of subsets of sets of size ≤ η, and W computes
  these as V does (a bijection witnessing a cardinality ≤ η is a sequence of length ≤ η).
- So σ is a total Opponent strategy in W. Suppose a play in W according to σ is won by Row. Row's win happens at
  some step a < λ and depends only on the initial segment of length a + 1. That segment is a position of V, reached
  by playing according to σ, at which Row has won in V. This contradicts that σ is winning in V. ∎

The proof uses only that λ = η⁺ in both models and H(λ)^W = H(λ)^V (no new subsets of η). So Lemma 2.1 holds
under that weaker hypothesis (referee).

For fixed row families the statement is a different one: a row family is a sequence of length λ, so W may contain
new ones. But a Row-winning fixed family in W would beat σ in W, so by Lemma 2.1 it cannot exist in W if V has an
Opponent winning strategy.

**Theorem 2.2 (no principle forceable over a (K)-model by GCH-preserving forcing that adds no ℵ_ω-sequences yields a
Row win) [PROVED modulo [EsHa24] as used in [D], [E] and [F]].** Let η = ℵ_ω and let Φ be a sentence. Suppose that in a model V_K of ZFC + GCH + (K) at ℵ_ω there is a
forcing P, preserving GCH and adding no new sequences of ordinals of length ≤ ℵ_ω, with ⊩_P Φ. Then
ZFC + GCH + Φ + "Opponent has a winning strategy in 𝔊^{T,W}_{ℵ_ω}, 𝔊^T_{ℵ_ω}, 𝔊_{ℵ_ω} and in every 𝔖^υ" is
consistent. A model V_K exists relative to a huge cardinal: the Eskew–Hayut model satisfies (K) at ℵ_ω ([F] Cor
8.2(b), [D] Cor 8.8.1(a)) and full GCH ([E] §2: Eskew–Hayut prove GCH below ℵ_ω; full GCH is referee B's
derivation recorded there).

*Proof.* In V_K, [D] Theorem 8.6 gives an Opponent strategy σ that uses labels only: row 0 gets a private label and
row a ≥ 1 the label 1 + c(z_a↾D_1), for a proper colouring c of N_η into fewer than η colours. Any two rows b, a ≥ 1
with the same label agree on η coordinates of D_1 ⊆ D_b, so |J_ba| = η. Hence:
- no same-label pair is dangerous, so σ (with any replies) wins 𝔊_η. It wins 𝔊^T_η and 𝔊^{T,W}_η, where Row has
  fewer ways to win;
- in 𝔖^υ, Row wins only through a same-label dangerous pair (of R), and there is none. So σ wins 𝔖^υ for every υ.
Row 0 is never matched, because its label is private. Force with P over V_K. V_K[G] ⊨ ZFC + GCH + Φ. By [F] Lemma
5.2, V_K[G] has the same functions D_1 → ω, the same agreement sets and the same graph N_η, and c is still a proper
colouring of it. So (K) holds in V_K[G], and the argument above, run in V_K[G], shows that σ wins all these games
there, including 𝔖^υ for rules υ ∉ V_K (to which Lemma 2.1 would not apply). ∎

**Corollary 2.3 (the brief's approaches (a), (b)) [PROVED; the forcing facts are standard].** Over any GCH model
each of the following is forced by a GCH-preserving forcing that adds no new sequences of ordinals of length < λ,
and so none of them, nor any conjunction of them, implies (in ZFC + GCH) that Opponent has no winning strategy in
𝔊^{T,W}_{ℵ_ω} or in 𝔖, relative to a huge cardinal:
- ♦_λ, and ♦_λ(S) for a stationary S ⊆ λ of the model forced over (e.g. S = E^λ_ω). Force with initial segments
  ⟨A_α : α < δ⟩, δ < λ, of a guessing sequence; this is < λ-closed, of size λ^{<λ} = λ, and preserves stationary
  subsets of λ (chain argument). The same holds for ♦ sequences guessing (codes of) Opponent strategies or their
  restrictions;
- □_{ℵ_ω}, by the forcing P of [F] Lemma 5.1. It is (η+1)-strategically closed (not < λ-closed), so it adds no
  sequences of length ≤ ℵ_ω, it has the λ⁺-cc, and it preserves stationary subsets of λ (standard threading
  argument: P ∗ Ṫ, with Ṫ the forcing that threads the generic square, has a dense < λ-closed subset);
- Cohen subsets of λ, i.e. Add(λ, μ) with supports of size < λ (μ ≤ λ⁺ keeps GCH);
- generic row families whose conditions are partial row families of size < λ, ordered by extension ((b) of the
  brief), whenever unions of < λ-chains of conditions are conditions; such forcings are < λ-closed (GCH is
  preserved if, in addition, the forcing has size ≤ λ⁺ and is λ⁺-cc);
- finite conjunctions, via finite products (not iterations). Each poset above has its conditions in H(λ) and is
  defined absolutely from ground parameters, so it is the same poset in any outer model with the same H(λ). Force
  first with one factor and then with the next over the intermediate model, which still has GCH, the same H(λ) and
  the same stationary subsets of λ from the ground. Each factor forces its principle over the intermediate model,
  the principles already obtained (♦-sequences, □-sequences, generic sets) persist to the final model because no
  < λ-sequences are added and stationary sets are preserved, and no new sequences of ordinals of length ≤ ℵ_ω
  appear at any stage;
- trivially, any theorem of ZFC + GCH, e.g. Shelah's club guessing on E^λ_κ for regular κ < η, since it already holds
  in V_K.

So guessing cannot give Row's win on its own (with GCH, relative to a huge cardinal). It is not needed either, by
Theorem 1.1. The counting remark of the
brief ("2^λ strategies, ♦ guesses restrictions") is therefore beside the point. §3 shows that restrictions do suffice
for the guessing; the obstruction is elsewhere.

**Remark 2.4 (where the Row side must come from) [PROVED].**
- By Lemma 2.1, if Opponent has no winning strategy in V[G] with G < λ-distributive over V, then he has none in V.
  For example: no Opponent w.s. in L[K][G_P] ⇒ none in L[K]. So one may take V = L[K] in Theorem 1.1, and use G_P only
  as a tool inside proofs, as Theorem D does.
- [PROVED] A forcing can destroy an Opponent winning strategy only by adding new elements of H(λ), i.e. new subsets
  of η (Lemma 2.1 in its weak form), such as new subsets of some ω_n; this is how Q acts in L[K]. Equivalently: if W
  has no Opponent winning strategy, then neither has L[H(λ)^W], which has the same H(λ) and λ = η⁺. So the Row side
  of W already holds in a model generated by H(λ)^W (the converse is not claimed: an Opponent strategy is a subset
  of H(λ) of size λ and need not lie in L[H(λ)^W]). Also W ⊨ ¬(K), by [D] Theorem 8.6.
- [Heuristic, not a theorem] Hence a model for Row must get its Row-favourable combinatorics from H(λ): from small
  forcing, as with L[K], or from fine structure, as with L.

## 3. The sparse label game with σ known: the local lemma

Fix the targeted version of 𝔖 = 𝔖^0 ([O] M.1): Row plays (z_a, T_a) (in the 𝔊^{T,W} version also 𝒲_a, with the
faultiness rule), Opponent plays labels k_a < η. For a position p of length a, a candidate Row move m = (z, T) and a
label ℓ, put K_ℓ(p) = {b < a : k_b = ℓ} and J_b(z) = {j ∈ D_b : z_b(j) = z(j)}. Call K_ℓ(p) **rich for m** if some
b ∈ K_ℓ(p) ∩ T has J_b(z) = ∅, or there is n < ω with |{b ∈ K_ℓ(p) ∩ T : |J_b(z)| ≤ ℵ_n}| > ℵ_n. By definition of 𝔖,
Row wins at step a with the move m iff the label ℓ = σ(p⌢m) that Opponent then gives has K_ℓ(p) rich for m (and m
is not faulty).

**Lemma 3.1 (one-step criterion) [PROVED].**
- (a) If σ is winning for Opponent, then at every position p reachable by σ and for every non-faulty Row move m,
  some label ℓ has K_ℓ(p) not rich for m.
- (b) If at a position p there is a non-faulty move m for which every K_ℓ(p) (ℓ < η) is rich, then every Opponent
  strategy loses at p⌢m. Such an m exists only if all η labels occur in p, since an empty class is never rich.
- (c) Call σ *greedy* if at every position p and non-faulty move m it gives a label whose class is not rich for m,
  whenever such a label exists. Against a greedy σ, Row wins at p⌢m iff m is non-faulty and rich for all η classes
  of p. By (a), a winning σ behaves greedily at every position it reaches.

*Proof.* (a): otherwise σ(p⌢m) names a rich class, and Row wins at p⌢m. (b): whatever label ℓ Opponent gives, K_ℓ(p)
is rich. An empty class has no member to count. (c): by the definition of greedy and of the win condition. ∎

(In the 𝔊^{T,W}-style version with 𝒲 and faultiness, "non-faulty" in (a) and (c) is essential: a faulty m may be rich
for every class, and Opponent still wins.)

**Corollary 3.2 [PROVED; this is 3.1(c)].** Against a greedy σ, in particular against a winning σ at the positions
it reaches, Row wins at a given step only with a non-faulty move that is rich for *all* classes. Reading σ (Theorem
1.1) helps Row only to steer the play, adaptively, to a position that has such a move.

**Proposition 3.3 (elementary submodels replace ♦) [PROVED].** Let σ be an Opponent strategy and ρ a Row strategy
in 𝔖 (ρ may be defined from σ). Let π be the play of ρ against σ. Let M ≺ H(θ), θ large, with ρ, σ ∈ M, η ⊆ M and
δ := M ∩ λ ∈ λ. Suppose the play has not ended before step δ (no earlier Row win, no earlier faulty Row move). Let
ℓ be the label that σ gives at step δ. Then:
- (a) K_ℓ(π↾δ) has order type exactly δ, so it is cofinal in δ and has size η;
- (b) hence, if ρ's move at δ is non-faulty and rich for every class K_{ℓ′}(π↾δ) of order type δ, Row wins at δ.

*Proof.* π is definable from ρ and σ, so π ∈ M. Let K = {b ∈ dom π : k_b = ℓ}, with increasing enumeration e ∈ M
(ℓ < η ⊆ M). The ordinal δ lies in K; let i be its position, e(i) = δ. If i < δ then i ∈ M, because M ∩ λ = δ is
an ordinal, so e(i) = δ ∈ M, which is impossible. Hence i ≥ δ. Since e is increasing, e(i) ≥ i, so i = δ. So
K ∩ δ = e[δ] has order type δ. It has size |δ| = η, since η ⊆ M ∩ λ = δ < λ. (b) follows from (a) and the definition
of richness. ∎

So the whole problem, for a given σ, is the **local lemma** at δ = M ∩ λ:

> **LL(p, δ).** At the position p = π↾δ there is a non-faulty Row move that is rich for every label class of p of
> order type δ.

Row may steer π (ρ may depend on σ) to make LL hold: take ρ* = "at step a, if some move is rich for every class of
order type a, play the ◁-least one; otherwise follow a base strategy ρ_0". If for some M ∋ ρ_0, σ, ◁ as in 3.3
(so ρ* ∈ M) the ρ*-play satisfies LL at δ = M ∩ λ, Row beats σ. LL at such δ is a sufficient condition for a Row
win against σ; it is not known to be necessary.

**Proposition 3.4 (fixed rows from ♦) [PROVED].** Assume ♦_λ(S) for a stationary S ⊆ λ. Suppose rows z_a (a < λ)
and targets T_a are built by recursion so that for every δ ∈ S and every k′: δ → η, if k′ is the guess at δ, then
(z_δ, T_δ) is rich for every class of k′ of order type δ. Then these fixed rows win 𝔖: every labelling k: λ → η is
non-sparse somewhere.

*Proof.* Against fixed rows an Opponent strategy in 𝔖 is just a labelling k: λ → η (the history is determined by
the rows), and the moves are assumed not faulty. Let β < λ exceed η and the supremum of every bounded class
K_ℓ := k⁻¹(ℓ) (there are ≤ η of them; λ is regular). Let C be the set of δ > β such that e_ℓ[δ] ⊆ δ for every ℓ
with K_ℓ unbounded, where e_ℓ is the increasing enumeration of K_ℓ. C is club (an intersection of η clubs). Take
δ ∈ S ∩ C at which ♦ guesses k↾δ, and let ℓ = k(δ). K_ℓ is unbounded, since a bounded class has supremum < β < δ and
cannot contain δ. Let e_ℓ(i) = δ. Then i ∉ δ, because e_ℓ[δ] ⊆ δ, and i ≤ e_ℓ(i) = δ; so i = δ and K_ℓ ∩ δ = e_ℓ[δ]
has order type δ. By construction (z_δ, T_δ) is rich for this class of k↾δ, so sparseness fails at δ. ∎

(So "♦ guesses only restrictions" is not a problem: restrictions suffice. The count 2^λ of labellings is irrelevant.)

**Remark 3.5 (what LL contains) [PROVED].**
- A win in 𝔖 (against σ, or for fixed rows) produces a same-label targeted dangerous pair. So LL, at the points
  where it is used, contains the label layer. In ZFC, "Opponent has no w.s. in 𝔖" gives χ(N_η) > η: a proper
  colouring c of N_η with ≤ η colours gives the labels-only winning strategy of Theorem 2.2 ([D] Thm 8.6, Step 3).
- In a (K)-model (relative to a huge cardinal, Theorem 2.2), let σ be the (K)-labelling of Theorem 2.2. For every
  base strategy ρ_0 and every M ∋ ρ_0, σ, ◁ as in Proposition 3.3, LL fails at δ = M ∩ λ for the play of ρ*. Indeed, if ρ* played a move m at δ
  rich for every class of order type δ, then by 3.3(a) the class of σ's label for m has order type δ, so it would
  be rich for m. But its members b ≥ 1 agree with m on η coordinates of D_1, and row 0 has a private label, so it is
  not rich. (LL may hold at other positions; it fails exactly where Proposition 3.3 would use it.) So, relative to a
  huge cardinal, no theorem of ZFC + GCH, or of ZFC + GCH plus a principle forceable over a (K)-model as in
  Theorem 2.2, gives LL at the points δ = M ∩ λ for every σ.
- Richness is one-sided. By KC Lemma K.9, a family of rows whose restrictions to D_1 agree pairwise on ≤ ℵ_n points
  is countable. So a rich class cannot consist of rows that pairwise have small windows. It must contain many pairs
  with large windows, and the top must have small windows to ℵ_{n+1} of its members.

**Remark 3.5′ (a static test for candidate fixed rows) [PROVED; a form of [O] §2.2].** Let 𝒴 = ⋃_m 𝒴_m with
|𝒴_m| ≤ η, each Y ∈ 𝒴_m a nonempty subset of D_1 of size ≤ ℵ_m. Suppose every a ≥ 1 has some m and Y ∈ 𝒴_m with
|{b : 1 ≤ b < a, z_b↾Y = z_a↾Y, |J_ba| ≤ ℵ_n}| ≤ ℵ_n for every n. Then Opponent wins 𝔖 against these fixed rows: give row
0 a private label, and a ≥ 1 the label (m, Y, z_a↾Y) for such a pair (η labels, since 2^{ℵ_m} < η). Same-label rows
agree on Y ≠ ∅, so no same-label window is empty, and the same-label rows with window ≤ ℵ_n lie in the displayed
set. So a fixed family that wins 𝔖 must have, for every such 𝒴, a vertex a at which every Y ∈ 𝒴 has, for some n,
more than ℵ_n "Y-clones" of a (rows agreeing with a on Y) whose windows with a are ≤ ℵ_n. This is the cheapest
first test of a candidate for UCP (§4): take 𝒴_m = {X_m} for an increasing sequence of sets X_m of size ℵ_m.

**Remark 3.6 (𝔖 is only necessary for 𝔊) [SKETCH].** [O] Theorem M gives one direction only: an Opponent winning
strategy in some 𝔖^υ yields one in 𝔊 (Corollary M.1 is the matching statement for Row winning strategies). So, in
the form Theorem 1.1 needs, "Opponent has no w.s. in 𝔖^υ for every υ" is necessary for "Opponent has no w.s. in
𝔊^{T,W}_η" (targeted version of Theorem M), and not known to be sufficient. A non-sparse step need not be a match in 𝔊. By [O] Lemma 1.1, Opponent still answers at a if, for the
non-sparse family, some selector j(b) ∈ J_ba leaves every coordinate j with {u_b(j) : j(b) = j} ≠ ω1. A lazy
Opponent keeps the reply values at each coordinate as few as possible. Then Row also needs earlier steps that forced
ℵ1 distinct reply values at single coordinates, inside one label class. So a model for Row in 𝔊 needs LL iterated
along a well-founded "forcing of values". Not analysed further.

## 4. Approach (c): the Theorem D diagonal top as the point δ = M ∩ λ [SKETCH]

- In [F] §9 (Theorem D) the top α is built from an ω-staircase of models and a ladder of type ℵ_ω. Its n-th block of
  ω_{n+1} steps captures the level-n colours (< ω_n of them), with edges of level ≥ n + 1. The top sits where
  Proposition 3.3 wants it: its own colour class below α is cofinal, and it is captured in the block of its level.
- With σ in place of a colouring (Theorem 1.1 allows any σ, and by Remark 2.4 σ may be taken in L[K]), the capture
  gives, for σ's label ℓ of α at level n, ω_{n+1} captured predecessors in K_ℓ. Their windows are certified only
  ≤ ℵ_{n+1} (Theorem B; [O] Observation 3.2), so the class is not certified rich (Observation 3.2 gives only upper
  bounds on the windows). By Lemma 3.1(c), a σ that labels sparsely is
  not refuted at α. This is the balance law of [O] §3, seen at the point δ of Proposition 3.3.
- So the one missing ingredient, in the language of §3: at the diagonal top, every class of order type δ must contain
  ℵ_{n+1} members whose windows with the top are ≤ ℵ_n, for some n. Call a principle supplying this, together with
  the label-layer capture of [F] §9, an **unbalanced capture principle (UCP)**.
- By Theorem 2.2, UCP (which gives LL, hence ¬(K)) cannot be obtained from the principles of Corollary 2.3 over a
  (K)-model. Heuristically, like SCP_ω in [F], it would come from the genericity of
  objects on the ω_n (Q in L[K]) or from fine structure. And it must fail in (K)-models.

## 5. What a model for Row must supply [HOPE]

A GCH model V, not obtained by < λ-distributive forcing from a model with an Opponent w.s., in which:
- (i) UCP holds, so that LL holds at the diagonal tops; then Opponent has no winning strategy in 𝔖 (Prop. 3.3);
- (ii) the reply condition of Remark 3.6 holds as well, so that Opponent has no winning strategy in 𝔊^{T,W}_η; then
  Theorem 1.1 gives a killer of ℵ_{ω+1}.
The first test is (i) for the simplest σ that the H-realisation rows do not defeat: the sparse labellings of [O]
Theorem M. I found no candidate for UCP, and no argument that it is inconsistent.

Necessary conditions already known, all of them consequences of "Opponent has no winning strategy in 𝔊^{T,W}_η"
because each comes from an explicit Opponent strategy [PROVED in the cited places]:
- ¬(K) at η, and under CI_η (e.g. □_η) χ(N_η) > η ([D] Thm 8.6, [E] Cor 8.3);
- (K_C) for every countable closure system C ([R] Remark 3.8), and ¬(S) of IDEAS-FABLE9 with replies on all
  coordinates ([O] §2.3);
- "Opponent has no w.s. in 𝔖^υ" for every first-reply rule υ ([O] Theorem M).
By Lemma 2.1 and [F] Lemma 5.2 (chromatic numbers of these graphs can only drop in such extensions), each of them
passes down from a < λ-distributive extension to its ground.

Where to look [HOPE]. (K) in L is open ([F] §1), and L[K] ⊨ ¬(K) (Theorem D). So L[K], with G_P as a proof tool
(Remark 2.4), is the natural ground. A question that would narrow the search further: does (K) at ℵ_ω survive
forcing of size < ℵ_ω over the Eskew–Hayut model? Dense ideals typically survive small forcing (the ideal generated
in V[G]), so this is plausible, but I have not checked it against their proof of (K). If it does, Theorem 2.2
extends to "small forcing followed by forcing adding no ℵ_ω-sequences", and the only remaining routes are forcings
of size ≥ η that add new subsets of the ω_n, like Q, or fine structure.

## 6. Answers to the brief, in one place

- (a) ♦ at ℵ_{ω+1}: guessing is unnecessary (Theorem 1.1) and insufficient (Theorem 2.2). Restrictions suffice
  (Prop 3.4), so the timing and counting questions dissolve. The real question is LL.
- (b) Generic rows with a master condition against all strategy names: with conditions of size < λ the forcing is
  < λ-closed, and by Lemma 2.1 it cannot create a Row win: if the extension has no Opponent w.s., neither has the
  ground. It can still serve as a proof tool over a ground with no Opponent w.s. (Remark 2.4). With smaller conditions
  (new subsets of the ω_n) it is the L[K] pattern, and the needed capture is UCP (§4). GCH limits this
  [PROVED, immediate]: in a GCH-preserving extension at most ℵ_{n+1} subsets of ω_n are new, so for a ground set
  X ⊆ D_1 of size ℵ_n the generic rows restricted to X take at most ℵ_{n+1} values, at most ℵ_{n+1} of them new.
  The rows cannot be "Cohen at small coordinates" row by row. As in L[K], genericity must sit in ℵ_{n+1}-sized
  objects (like the C-sequences of Q) from which all λ rows are read off, the rest of the structure coming from
  distributive forcing (like □ from P).
- (c) Diagonal top: it is the right δ (Prop 3.3, §4). It is balanced, and the gap is exactly UCP.
- I1 is PROVED (Theorem 1.1). It needs nothing beyond [U] Lemma 6.1 and Lemma 4.4.
- The coordinator's 𝔖: the target becomes "Opponent has no w.s. in 𝔖", with the caveat of Remark 3.6. For
  Opponent, strategies in 𝔖 are online labellings, and ♦ does guess them (Prop 3.4), but that is not where the
  difficulty lies.

## 7. Referee record

**Referee 1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, ~12:55–13:06 CET). Given GUESS.md and the
sources [U], [O], [D], [F], KC.md, [E], with attack points but no conclusions. Verdicts:
- Theorem 1.1: HOLDS WITH FIX. (Inv_b) uses Opponent's stored moves, so "clean" must include o_b = Tr(p↾b) for
  b < a. Limit steps, fusion, totality, the "exactly one player wins" claim and the quantifier direction (no
  determinacy used) were checked. Fixed: clause added, strategy renamed Tr, repeated chain entries listed once.
- Lemma 2.1: HOLDS; only H(λ)^W = H(λ)^V is used. Remark added.
- Theorem 2.2: HOLDS WITH FIX. Rules υ ∉ V_K need a direct argument (c stays a proper colouring by [F] Lemma 5.2);
  full GCH is cited from [E] §2; the title overstated. All three fixed.
- Corollary 2.3: HOLDS WITH FIX. [F]'s P is (η+1)-strategically closed, not < λ-closed; iterations replaced by finite
  products; stationarity preservation for P via threading. Fixed.
- Remark 2.4: first bullet HOLDS; second bullet split into a PROVED kernel (no Opponent w.s. in W ⇒ none in
  L[H(λ)^W]; W ⊨ ¬(K)) and a heuristic. Fixed.
- Lemma 3.1, Corollary 3.2: HOLDS WITH FIX ("non-faulty" in (a), (c); Corollary 3.2 made exact via "greedy"). Fixed.
- Proposition 3.3: HOLDS; (b) needs "non-faulty", and ρ* ∈ M needs ◁ ∈ M. Fixed.
- Proposition 3.4: HOLDS.
- Remark 3.5: HOLDS (bullet 1 sharpened to a ZFC statement via [D] Thm 8.6 Step 3; bullet 2 given ◁ ∈ M and "relative
  to a huge cardinal"; bullet 3 as an informal remark). Fixed.
- Labels: §4 "not rich" → "not certified rich" (fixed); Theorem M vs Corollary M.1 citation corrected in §0 and
  Remark 3.6. Overclaims in §0/§6 ("guessing cannot be the source", "closes (b)", "everything reduces to LL",
  "a winning σ picks a non-rich class") reworded as the referee asked.
- Remark 3.5′ was added after this pass and is self-checked only.

## 8. Phase 2, task (c): forcing UCP, aimed at (W)

*Sources added in phase 2: [R] = REPLY.md §3B (Proposition W, Theorem U, Lemma Γ, self-witnessing,
promises, absorption); [O2] = ../../p1175h/notes/OPP2.md (O4, O6, O7, O8); [PCF] = p1175pcf/PCF.md §5 (window systems,
Lemmas C, G, B, Q, Q′). Notation: m ≥ 1 is a block index, G^{(m)} is the LHR graph of the generic C-sequence on
ω_{m+1}, h_v(m) = ht_m(v), and EH(θ, ω) is the graph on ω^θ joining f, g when |agree(f, g)| < θ
([E] §3; EH(μ, ω) = A(μ, μ)).*

### 8.0 Verdict (phase 2)

- **Exact target.** Following [PCF] (the coordinator's new input), I aim at (W) directly. The windows come from
  *free data*: an extra component E^m_v ∈ ω^{ω_{m+1}} in the upper part of Theorem B's block P_{m+1}. It is chosen
  per vertex and need not factor through any height. Theorem B's bounds survive, and E^m-adjacency gives windows
  ≤ ℵ_m on level-(m+1) H-edges (Lemma 8.1, PROVED). So UCP becomes the star condition (UC^E), a [PCF] window system
  whose (W) is not read off level data. This escapes Lemmas Q and Q′ by construction.
- **Forcing is allowed.** Adding the free data by a λ-closed forcing over L[K][G_P] is a legitimate Row tool, by
  Lemma 2.1 (Lemma 8.3, PROVED). That model refutes (K), so Theorem 2.2 does not exclude it.
- **No chromatic obstruction in L or L[K].** A block-m capture only has to beat labels < ω_m. In L and in
  L[K][G_P], every ℵ_m-labelling of EH(ω_{m+1}, ω) has a vertex with ℵ_{m+1} same-label neighbours, each at
  agreement ≤ ℵ_m (Lemma 8.4; PROVED in L[K][G_P], and in L modulo Shelah's graphs (Sh) of [F] §10.1). Fullness of EH is *not* needed for this. That corrects my checkpoint-4 note,
  and the design D1 of that note is [O2]'s Theorem B⁺ (O6) with (Q-AD); it is not new.
- **New (§8.6, written out in §8.8) [PROVED modulo LIT-ρ, SCP_ω, LIT-LHR, [O2] O8.4; Referee 4].** Take a *free
  coordinate* π_m(v) < ω_{m+1} per vertex, with data essentially E^m_v = c^{(m)}_·(π_m(v)) (exact formula in §8.6),
  added by a λ-closed forcing R.
  - Stabilise the colour sets V(β) ("colours realised with π_m = β") for all β < ω_{m+1} at once.
  - Then choose the top's value θ* so that V(θ*) ⊆ ⋃_{β~θ*} V(β). This is possible because the bad θ form an
    ℵ_m-chromatic set and χ(G^{(m)}) = ℵ_{m+1} (Lemma 8.7).

  This gives (UC^E), so Row wins 𝔖^{0,T} in L[K][G_P × G_R], and by Lemma 8.3 Opponent has no winning strategy in
  𝔖^{0,T} in L[K][G_P]. That is the Opponent half of what [O2] O6′ gets from (Q-AD), here without it. The steps U1–U3 of
  §8.6 are written out in §8.8, and Referee 4 found them to hold. The same holds in L[K]. It says nothing about υ ≠ 0 or the reply layer
  (U4). Phase 3 adds: the interface Lemma 8.9 for the reply layer (§8.9); the placement of R in the global design
  (§8.10: no new cost); and Corollary 8.11 (the ρ-trees T_{m+1} of the generic □ are not ℵ_{m+1}-special).
  Phase 4 adds:
  - (Q-lev⁺), Theorem 8.13: χ(H_{m+1}) = ℵ_{m+2}. Hence ℵ_{m+2} ≤ χ(A(ℵ_ω, ω_{m+2})) ≤ ℵ_{m+3} in L[K].
  - What it gives the reply layer (§8.14): B1's count closes at one sub-level for (SL_I)-rows. For the π-rows it
    does not, because of a π-coding barrier.
  - (T0) in design 𝔻4 at η = ℵ_ω, and the placement of R^η there (§8.15).
  Phase 5 adds (§8.19, Referee 7):
  - target choice (per top, history, σ) buys nothing for fixed rows and transfers where useful (8.19A, 8.19B);
  - 8.14(b), the echo and a neighbour indicator are one π-reading family (8.19D); the lower levels fold (8.19F);
    chromatic choice with a trace (8.19G); clique-robust coding is impossible for m ≥ 3 (8.19J);
  - 8.14(b) is not beaten: the star level (8.19H, SKETCH with a gap) and the upward regress (8.19I) remain.
  Phase 6 adds (§8.21, Referees 8 and 9):
  - Row's E6 fix with free values needs (AD*_m): a (Club-χ) subgraph G′_F ⊆ G^{(m)} on which F has < ℵ_m agreement
    below min(β, θ). This is implied by (Q-AD_m). It still costs fullness of EH(ω_m, ω), it is absolute for
    P × R, so R cannot add it, and it gives no confinement (8.21B, 8.21D). So 8.19H stays open.
  - Vertex-data cleaning escapes the known cost but meets the capacity and label obstacles; (Rich_m) is HOPE (8.21E,
    8.21F). Cleaning all of Reg^m costs fullness (8.21G).
  - The hat labelling ([F12] I4.1, 8.21I–J) kills the copy fixes of 8.19I. The upward regress folds into 8.19H's
    confinement gap (8.21K, SKETCH).
  - The ω-valued form implies the ω1-valued reversed form.
  Phase 7 adds (§§8.23–8.24, Referees 10 and 11):
  - In L[K], with G^{(m)}: a game-free list hypothesis (RA_m) closes 8.19H for uniform level-m π-readers, modulo
    (Geo_m). The tensor-product route of 8.21H fails: χ ≤ ℵ_m (8.23A, 8.23F).
  - In 𝔻4, with [F13]'s (M)-π-rows (Z_m = H_m, block m + 1 via z^{(m)} ∘ b, block m via the slice): the gap of
    8.19H/8.21K closes for Reg^m, Reg^{m+1} and all their coherent copies, for every reply (8.24B, 8.24E, 8.24G).
    Row wins 𝔊^{T,W}_η in V* and in W_η⁺ if one fusion gives (Clean_m) (no accidental agreement on the incoherent zone)
    for infinitely many m at once (Theorem 8.24H). (R0) is not needed.
  Phase 8 adds (§8.25, Referees 12 and 13):
  - the pattern-indexed Lemma 8.8 (8.25A);
  - F.4 with pattern tasks, in an early-θ* and a late-θ* version (8.25B);
  - the W_η form of 8.17B, PROVED (8.25C).
  So Theorem 8.24H*'s only open input is (Clean^{joint}), a game-free statement about the (M)-π-rows, Inc* and the
  fusion (8.25.3). It gives a Row win in V*, and in W_η⁺ only "Opponent has no winning strategy".
  - (Clean^{joint}) implies (Low) (8.25D). Theorem 8.24H* survives any first-component tag (8.25E). 3D.2 holds in
    W_η as well ([RE] 3E.10C; 8.25.4's earlier correction is withdrawn).
  - [EH] §2C's two row corrections are already in §8.24, and 8.25.5 records the ladder of weaker hypotheses.
  - 8.25.6 fixes the final rows Φ^fin = [RE]'s Φ^{κτ}, checks their counts (8.25G), and reduces everything to
    (Cap^{joint}_{<m}) (Theorem 8.25H).
  - §8.26 gives [F15] L1's diagonal system of ⊑_m-stable triples (8.26A–D, Referee 14).
  - Per [F16] G3, the "every live task" form of (Cap^{joint}_{<m}) is false. The selected form (Cap^{sel}) is
    proved (8.26.1A–B).
  - Theorem 8.26.1D is a Row win 𝔊^{T,W}_{ℵ_ω} in W_η[P^η × R^{η,τ}] with fixed moves, in one convention. It is
    PROVED modulo cited PROVED and refereed inputs (Referee 15: CORRECT WITH FIX, applied). No OPEN hypothesis and
    no SKETCH remain in it.
  - Scope: ℵ_ω only (8.26.1E). The bounded Corollary 8.26.1G (ℵ_{ω·2}) is SKETCH.
- **Where the other mechanisms stop [SKETCH].** The star must be produced *at the capture*. There are three ways to put the top's
  data next to its arms' data, and each hits a known wall (§8.4):
  - heights at coordinate m: self-witnessing [R];
  - heights at coordinate m + 1: (Q-AD) [O2]; the [E] Lemma 5.1 route to (Q-AD) is closed by Observation 8.5, modulo its part (b) (SKETCH);
  - free data: "top first" is self-witnessing again, and "arms first" meets static tags, which are absorbed for
    free (Remark 8.2).
- **No impossibility.** I found no proof that UCP fails in every GCH model. The only necessary condition known is
  ¬(K) (Theorem 2.2, [PCF] Lemma G(iii)), and L[K][G_P] satisfies it.

### 8.1 Free data

**Lemma 8.1 (free data) [PROVED, relative to the proof of [F] Theorem 4.2, [O2] O6 and [R] Proposition W].**
Assume □_{ℵ_ω} with ρ as in [F] §2. Let H on λ satisfy [F]'s hypothesis (A), with Theorem B's colourings d^j_ζ.
Let I ⊆ ω ∖ {0}, and for m ∈ I let E^m: λ → ω^{ω_{m+1}} be arbitrary. Define Φ^E as in Theorem B, except that for
m ∈ I and h_v(m) < ζ < ω_{m+1}:

  R_{m+1}(v)(ζ) = 2·⟨d^{m+1}_ζ(v), E^m_v(ζ)⟩  (⟨·,·⟩ a pairing on ω).

The copy clause is unchanged, so it copies the modified block. Then:
- (a) every H-edge has Φ^E(u) ≠ Φ^E(v) and |agree(Φ^E u, Φ^E v)| ≤ ℵ_{lev(u,v)};
- (b) let x < α be an H-edge with lev(x, α) = m + 1, m ∈ I, such that the set
  S_{xα} = {ζ > max(h_x(m), h_α(m)) : d^{m+1}_ζ(x) = d^{m+1}_ζ(α) and E^m_x(ζ) = E^m_α(ζ)} has size ≤ ℵ_m. (This
  holds in particular if |agree(E^m_x, E^m_α)| ≤ ℵ_m.) Then |agree(Φ^E x, Φ^E α)| ≤ ℵ_m, and the window of the
  H-realisation rows ([R] Remark 1.1, via p1175e Lemma 8.1) has |J_{xα}| ≤ ℵ_m.

*Proof.*
- (a) This is the first bullet of [O2] O6's proof, with F_i(ht_i v) replaced by E^m_v. Above s_v, equal pairs force
  equal d-values, and d^j_ζ separates H_{j−1}-edges. In between, parity separates. Below, the copy identity is
  structural.
- (b) Write a_j for the agreement on block P_j.
  - For j ≤ m, a_j ≤ |P_j| ≤ ℵ_m.
  - For j = m + 1: there are ≤ ℵ_m coordinates ζ ≤ max(h_x(m), h_α(m)) < ω_{m+1}. Above both heights, the values
    agree iff ζ ∈ S_{xα}. So a_{m+1} ≤ ℵ_m.
  - For j ≥ m + 2: ρ(x, α) < ω_{m+1} ≤ ω_{j−1}, so x <_{j−1} α. Theorem B's three ranges give
    a_j ≤ |Inc| + 1 + a_{j−1}, and |Inc| ≤ |ρ̄(x, α)| + ℵ0 ≤ ℵ_m, since ρ̄(x, α) < ω_{m+1} ([F] Lemma 4.1(iii) and
    LIT-ρ (a) for ρ̄; the sharper count of [O2] O6).
  - By induction a_j ≤ ℵ_m for all j, so the total is ≤ ℵ_m.
  - The window is bounded as in the last bullet of [R] Proposition W: J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A, with
    A = agree(Φ^E α, Φ^E x), ψ_x injective and |Δ′| ≤ |ρ(x, α)| + ℵ0 ≤ ℵ_m. ∎

*Special cases.*
- E^m constant gives Theorem B, and then (b) is [R] Proposition W's Γ_m condition.
- E^m_v = F(h_v(m+1)) is [O2] O6 at i = m + 1, with (AD^G_{m+1}) making every level-(m+1) H-edge satisfy (b).
- E^m_v = π(h_v(m)) is [R] absorption (i)'s refinement.

The new case is E^m that depends on v and not only on its heights.

**Corollary 8.2 [PROVED, the proof of [R] Theorem U with Lemma 8.1(b) for Proposition W].** Suppose:

(UC^E) for every labelling c: λ → η there are α, m ∈ I and ℵ_{m+1} H-neighbours x < α with lev(x, α) = m + 1,
c(x) = c(α) and |S_{xα}| ≤ ℵ_m.

Then Row wins 𝔖^{0,T} with the realisation rows of Φ^E and targets T_a = H-neighbours. In [PCF]'s language,
(z, (G^E_m, m)_{m∈I}) with G^E_m = {xα : x < α, {x, α} ∈ H, lev = m + 1, |S_{xα}| ≤ ℵ_m} satisfies (W), and (S)
for this system implies (UC^E), since some label class is full. The converse is not shown. (Referee 2 fix.)

**Remark 8.2 (absorption of the data) [PROVED].**
- (i) *Static tags are free.* For any t_m: ω^{ω_{m+1}} → ω (m ∈ I), (UC^E) holds iff it holds with the extra
  requirement t_m(E^m_x) = t_m(E^m_α) for every m. Apply (UC^E) to c′(v) = (c(v), ⟨t_m(E^m_v)⟩_m), which has
  ≤ |ran c| · ℵ1 ≤ η values (GCH). This is [R] absorption (i) for data.
- (ii) *Finitely many blocks are free.* For m ∈ F finite, Opponent may add γ_m(Φ^E(v)↾P_{m+1}) for a proper
  colouring γ_m of EH(ω_{m+1}, ω), at cost ≤ 2^{ℵ_{m+1}} = ℵ_{m+2} < η. The map v ↦ Φ^E(v)↾P_{m+1} is a homomorphism
  G^E_m → EH(ω_{m+1}, ω), because the block count in Lemma 8.1(b) gives a_{m+1} ≤ ℵ_m < ℵ_{m+1}. This is
  [PCF] Lemma G(i), which reads rows. (Referee 2: the first version used v ↦ E^m_v, which is wrong, because
  |S_{xα}| bounds the joint agreement of (d, E), not that of E; take E^m constant.)
- (iii) *Consequence.* If χ(EH(ω_{m+1}, ω)) ≤ ℵ_k for all m ∈ I, Opponent adds ⟨γ_m(Φ^E(v)↾P_{m+1})⟩_{m∈I}, with
  ≤ ℵ_k^{ℵ0} < η values, and kills (UC^E). In the Eskew–Hayut model χ(EH(ω_m, ω)) = ℵ1 ([E] §2, via [D] 8.5(b)), which is
  consistent with Theorem 2.2. This is subsumed by ¬(K), and is not a new obstruction.
- So the top's data and its arms' data must lie in the same class of every countable partition of ω^{ω_{m+1}}.
  Separation must be relational, as [R] concludes for heights.

### 8.2 Forcing the data

**Lemma 8.3 (distributive extensions are a Row tool) [PROVED, from Lemma 2.1].** Let W be a model of ZFC, and let
R ∈ W be a forcing that adds no sequence of ordinals of length < λ (for example, λ-closed). Let Γ be a game covered
by Lemma 2.1; its proof covers 𝔖^{υ,T} verbatim, since target sets are moves in H(λ). If ⊩_R "Opponent has no
winning strategy in Γ", then W ⊨ "Opponent has no winning strategy in Γ".

*Proof.* A winning σ ∈ W would remain winning in W[G] by Lemma 2.1. ∎

*Use.* Let W = L[K][G_P]. P adds no ℵ_ω-sequences, so (ω^{ω_{m+1}})^W = (ω^{ω_{m+1}})^{L[K]}. The forcing R of
partial maps v ↦ ⟨E^m_v⟩_{m∈I} on ≤ η vertices, with values in L[K], is λ-closed, lies in L[K], and P × R is a
product over L[K]. So a fusion in P × R, in the style of [LABEL] Theorem 4.4, that forces (UC^E) would show that
Opponent has no winning strategy in 𝔖^{0,T} in L[K][G_P]. (By Remark 2.4 and Theorem 1.1, the target game 𝔊 needs
the reply layer in addition; see Remark 3.6.) W refutes (K): the first line of the proof of [F] Theorem 9.7 (Theorem D) works in L[K][G]. So Theorem 2.2 does not
apply. The
values of E are old and only the assignment is generic, which is what lets a fusion decide E_v at the moment the
vertex v is placed.

### 8.3 The static picture in L

**Lemma 8.4 (static unbalanced stars) [PROVED].**
- (a) (ZFC) Let μ be infinite, Y a graph with χ(Y) > μ, and g: V(Y) → μ. Then some vertex has more than μ
  neighbours u with g(u) = g(v).
- (b) (ZFC) Let V(Y) be well-ordered, κ infinite, and g: V(Y) → μ. If every vertex has ≤ κ earlier neighbours of
  its own label, then χ(Y) ≤ μ·κ⁺.
- (c) In L, and in L[K][G_P], χ(EH(ω_{m+1}, ω)) ≥ ℵ_{m+1} for every m ≥ 1. So every labelling of ω^{ω_{m+1}} with
  ≤ ℵ_m labels has a vertex f with ℵ_{m+1} same-label g, each with |agree(f, g)| ≤ ℵ_m.
- (d) If χ(EH(ω_{m+1}, ω)) = ℵ_{m+2} (fullness), then for every well-order of ω^{ω_{m+1}} and every labelling with
  ≤ ℵ_{m+1} labels, some f has ℵ_{m+1} *earlier* same-label neighbours.

*Proof.*
- (a) Otherwise Y′ = {uv ∈ Y : g(u) = g(v)} has maximum degree ≤ μ. Its components have size ≤ μ, being countable
  unions of breadth-first layers of size ≤ μ. So Y′ has a proper colouring c′ with μ colours, and (g, c′) properly
  colours Y with μ colours.
- (b) Inside a label class, colour greedily along the well-order, avoiding the ≤ κ colours of the earlier
  neighbours. That uses κ⁺ colours per class.
- (c) In L: [F] Theorem 10.2 (Theorem W) at k = m′ = m + 1 gives χ(A(ω_{m+1}, ω_{m+1})) ≥ ℵ_{m+1}, and
  A(μ, μ) = EH(μ, ω). That case is Theorem W's base case, Shelah's graph (Sh) with the EH map, so in L the claim is
  PROVED modulo (Sh), which [F] §10.1 did not check at the source. In L[K][G_P]: χ(G^{(m)}) = ℵ_{m+1} ([O2] Prop
  O8.4), and G^{(m)} maps into EH(ω_{m+1}, ω) by [O2] Remark O8.1, first bullet, since its initial segments are
  countably chromatic (LIT-LHR with [F] Lemma 6.3). Then apply (a) with μ = ℵ_m. Agreement < ℵ_{m+1} means ≤ ℵ_m.
- (d) By (b) with κ = ℵ_m and μ ≤ ℵ_{m+1}, a counterexample would give χ ≤ ℵ_{m+1}. ∎

*Meaning.*
- (c) is UCP at width ω_{m+1} against the labels that a block-m capture has to beat (labels < ω_m; [R], "What (UC)
  asks of a capture"). It holds in L with no fullness hypothesis. So the data graph can carry block-m stars that no
  block-m label separates.
- (c) is unordered, and it is a statement about labellings of data *values*. Opponent labels vertices, online.
  The ordered version (d) needs fullness, which is open in L.
- What is missing is a mechanism that assigns data to the capture's arms and top so that the top's value is the
  centre of such a star inside its own label class.

### 8.4 Three placements of the data, and where each stops

- **Heights at coordinate m** (d^{m+1}_ζ = c^{(m)}_ζ ∘ h(m), that is, Γ_m): [R]'s self-witnessing obstruction and
  Lemma Γ [SKETCH/PROVED there]. The top's m-height χ(m) is fixed at stage ω_m, and stability can control the arms'
  m-heights only up to inequality (the U² trick).
- **Heights at coordinate m + 1** (E^m = F ∘ h(m+1)): the arms are captured *before* the top χ(m+1) is chosen, so
  adjacency is automatic at the capture. It works for *every* level-(m+1) H-edge because H has adjacency at all
  coordinates ≥ lev. It costs a homomorphism G^{(m+1)} → EH(ω_{m+1}, ω), that is (AD^G_{m+1}) = [O2] (Q-AD). My D1 is this.
  - It needs fullness at ω_{m+1} for infinitely many m, since χ(G^{(m+1)}) = ℵ_{m+2} ([O2] O8.4).
  - [E] Lemma 5.1 would give (AD^G_i) from a spectrum gap: no subgraph of G^{(i)} with ℵ0 < χ ≤ ℵ_i.
    Observation 8.5 shows that this gap fails, modulo its part (b) (SKETCH).
- **Free data** (Lemma 8.1 with E^m not factoring through heights) [SKETCH; the obstruction is HEURISTIC]. Row
  places E_v when v is placed in the fusion of §8.2.
  - *Top first.* Fix e* before block m, give it to the top when the top is placed (R assigns data freely), and
    capture arms with data in N_EH(e*). The stability property must then say "E^m_v ∈ N_EH(e*)". The
    top fails it, because EH is irreflexive, so ċ(α) need not be a stable colour for it. This is [R]'s
    self-witnessing obstruction, by analogy (the difference follows). The U² trick gives arms with data ≠ e*. Here that would be
    adjacency, if the property were "E^m_v ∈ N_EH(e*) ∪ {e*}". But the U² contradiction in [R] comes from the top's
    value differing from every value definable from the parameters of the stabilisation (χ(n) is a supremum outside
    M′^{(n)}). Here e* is a parameter of the property, so the unique value can be e* itself, and no contradiction
    arises.
  - *Arms first.* Give the arms data that avoids a value in every column (for example eventually 0), and then choose
    the top's data off the columns (eventually 1). Adjacency is then free, but the distinction is a static tag.
    Remark 8.2(i) absorbs it: the top's label then differs from the labels of all its arms. Avoiding tags means
    that the arms' columns {E_{x_ν}(ζ) : ν < ζ} must omit a value that the top can take inside its own label
    class. That is [O2] O8.1's column condition, now for data, against labels that read the data.
  - So free data move the problem from heights to data, but do not by themselves break the circle. The gain is
    (c) of Lemma 8.4: at the level of data values, the stars that are needed exist in L (modulo (Sh)).
  - §8.6 breaks the circle with a third option: put no adjacency in the property, stabilise for every value at
    once, and choose the top's value afterwards (Lemma 8.7).

**Observation 8.5 (Spec(G^{(i)}) has no gap) [upper bounds PROVED; lower bounds SKETCH].** For i ≥ 1 and
0 ≤ j < i, let Y_j ⊆ G^{(i)} consist of the edges {t, β} with t ∈ N_β and |C_β| ≤ ℵ_j.
- (a) χ(Y_j) ≤ ℵ_{j+1}. The earlier Y_j-neighbours of β lie in N_β ⊆ C_β, so there are ≤ ℵ_j of them. Colour
  greedily along ω_{i+1}.
- (b) In L[K] and L[K][G_P], χ(Y_j) > ℵ_j. This is [O2] O8.4's fusion with length ω_j and colours in ω_j. The top
  η_{ω_j} has C = {t_ζ} ∪ {η_λ} of size ℵ_j, so its edges lie in Y_j. Run the fusion in Q_{≥j′}, which is
  ω_{j+1}-strategically closed (j′ = max(j, 1)), and pass Q_{<j′}, of size ≤ ℵ_j, by the (p, k)-colouring
  argument of O8.4. P adds no subsets of ω_{i+1}. For j = 0 this is [O2]'s "natural chain fails" sketch.
- Hence, given (b), Spec(G^{(i)}) ⊇ {ℵ1, …, ℵ_{i+1}}, and [E] Lemma 5.1 (with θ = ω_i, σ = ω) applied to G^{(i)}
  cannot yield (AD^G_i). This closes that route to (Q-AD), not (Q-AD) itself. It stays open for the subgraph of
  edges at tops with |C_β| = ℵ_i, which contains LABEL's captured edges and lies outside every Y_j. For that
  subgraph a homomorphism into EH(ω_i, ω) would serve the capture-only form of [R] Theorem U.

### 8.5 The design that remains [HOPE], and the answer to (c)

- **Model.** W = L[K][G_P] (or the product L[K][G_P × G_R] of §8.2). (K) fails there and GCH holds. The rows are
  the Φ^E of Lemma 8.1, with E generic for R.
- **Principle needed (the exact form LL uses, for these rows).** (UC^E) of Corollary 8.2, which follows from (S)
  for [PCF]'s system (G^E_m, m). By Proposition 3.3, LL at the diagonal top would follow if the capture at δ produced
  such a star in the top's own label class.
- **Forcing.** Run [LABEL] 4.4 in P × R. Arms x_ν of block m are placed with E^m_{x_ν} decided at placement. At the
  top, decide E^m_α for all m before ċ(α). What is needed is a **stabilisation of (colour, data) pairs** in which
  the top's data are the centre of a Lemma 8.4(c)-star inside the class of ċ(α), without naming the top's value in
  the stability property (so as to avoid §8.4, top first) and without a static tag (so as to avoid Remark 8.2(i)).
  §8.6 supplies it for E^m = c^{(m)}_· ∘ π_m (SKETCH). (Before §8.6:) the nearest working analogue is the capture at coordinate m + 1, where the adjacency is created
  by the *top's* ladder, chosen after the arms. A data analogue would need data whose "ladders" can be chosen after
  ℵ_{m+1} arms. If the data factor through a C-sequence structure on ω_{m+2}, that is the coordinate-(m+1) route,
  and it brings back (Q-AD) and fullness. Whether data can do this without such a structure is the open point.
- **Answer to (c).**
  - (1) The capturing principle in the form LL needs is (UC^E), or (UC) for Γ_m ([R] Theorem U). Lemma 8.1 makes
    (W) free of level data.
  - (2) Forcing the data is legitimate (Lemma 8.3), and L[K][G_P] carries the static stars (Lemma 8.4(c)); so does L, modulo (Sh).
  - (3) A fusion producing (UC^E) is sketched in §8.6 (Theorem 8.6; SKETCH, unchecked steps U1–U3). It gives
    Row's win of 𝔖^{0,T} in L[K][G_P × G_R], hence no Opponent winning strategy in 𝔖^{0,T} in L[K][G_P].
  - (4) No GCH impossibility is known. Every obstruction found is to a *mechanism* (self-witnessing, tags, columns,
    the [E] Lemma 5.1 route), not to the principle. The necessary conditions known are ¬(K), and fullness of
    EH(ω_{m+1}, ω) for infinitely many m for the coordinate-(m+1) route only. L[K][G_P] satisfies the first.
    Fullness is open there and in L.

### 8.6 A free coordinate with chromatic choice: Row wins 𝔖^{0,T} in L[K][G_P × G_R]; no Opponent w.s. in L[K][G_P] [PROVED; written out in §8.8; Referee 4]

*Found after §8.4–8.5 were written. It resolves the "(colour, data) stabilisation" asked for in §8.5, for the data
E^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 1 below. Referee 3 found no failing step (§8.7). The sketch below is written out line
by line in §8.8, and Referee 4 (§8.12) found every step to hold.*

**Data.** For m ≥ 1 let c^{(m)}_ζ (ζ < ω_{m+1}) be countable proper colourings of G^{(m)}↾ζ (LIT-LHR, in L[K]).
A *free coordinate* is a map π_m: λ → ω_{m+1}, unrelated to the heights. Put E^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 1 for
ζ > π_m(v), and 0 otherwise. If {π_m(x), π_m(α)} ∈ G^{(m)}, then E^m_x and E^m_α differ at every
ζ > max(π_m(x), π_m(α)). So |S_{xα}| ≤ ℵ_m, and Lemma 8.1(b) gives windows ≤ ℵ_m on level-(m+1) H-edges.

**Lemma 8.7 (chromatic choice) [PROVED; elementary].** Let G be a graph on Z, μ an infinite cardinal with
χ(G) > μ, and V: Z → P(μ) any map. Let S be the set of θ ∈ Z with V(θ) ⊄ ⋃_{β∈N_G(θ)} V(β). Then χ(G↾S) ≤ μ. In
particular, some θ* ∈ Z has V(θ*) ⊆ ⋃_{β∈N_G(θ*)} V(β).

*Proof.* For θ ∈ S let b(θ) = min(V(θ) ∖ ⋃_{β∈N(θ)} V(β)) < μ. If d, e ∈ S are adjacent and b(d) = b(e) = κ,
then κ ∈ V(d) ⊆ ⋃_{β∈N(e)} V(β), since d ∈ N(e). This contradicts κ = b(e). So b properly colours G↾S with μ
colours. If S = Z, then χ(G) ≤ μ. ∎

**Theorem 8.6 (free-coordinate capture) [PROVED modulo LIT-ρ, SCP_ω ([LABEL] 3.1), LIT-LHR, [O2] O8.4 and the refereed
[F] 5.1–5.6; proof in §8.8; Referee 4].** Let R ∈ L[K] be the forcing of partial maps
v ↦ ⟨π_m(v)⟩_{m≥1} on ≤ η vertices v < λ, with π_m(v) < ω_{m+1}. It is λ-closed. In L[K][G_P × G_R], let Φ^π be
the rows of Lemma 8.1 with E^m as above (I = ω ∖ {0}), and take the H-realisation rows with targets the
H-neighbours. P × R is (ℵ_ω + 1)-strategically closed over L[K], so □_{ℵ_ω}, hypothesis (A), H, GCH and the
cardinals are as in L[K][G_P]. Lemma 8.3's Use paragraph applies verbatim to R with values π_m(v). Then (UC^E)
holds. So Row wins 𝔖^{0,T} there (Corollary 8.2). By Lemma 8.3, **Opponent has no
winning strategy in 𝔖^{0,T} in L[K][G_P]**. That is the Opponent half of the conclusion [O2] O6′ draws from
(Q-AD) ("Row wins"), here without (Q-AD). So no Opponent strategy in the υ ≡ 0 targeted sparse game is winning in
L[K][G_P]. I have not checked how this bears on FABLE9's (Opp) as stated ([O2] O5′).

*Sketch (the full proof is §8.8).* Fix a P × R-name ċ for a labelling λ → ℵ_ω and a condition. Follow [LABEL] §4 with these changes.
- **Sets.** For a level-m triple t = (q, y, g) as in [LABEL] 4.1 and β < ω_{m+1}, let V^m_t(β) be the set of k < ω_m
  such that some r ≤ q and some v with y <_{m+1} v ≤ γ_r and min C^{(i)}_{h_v(i)} > g(i) for i ∈ I_m have
  r ⊩ ċ(v) = k ∧ π_m(v) = β. These are monotone under ≤_m, like U_m.
- **(PS_m): stabilisation for all β at once.** Enumerate ω_{m+1} as ⟨β_ξ : ξ < ω_{m+1}⟩. Start at
  (q*_{m−1}, y*_{m−1}, g*_{m−1}↾I_m), as in [LABEL] 4.2. Build one ≤_m-chain, indexed by a single ordinal. At every
  step attach (F3), so that the tops increase strictly. At every limit, apply F1 with the ladder of *all* earlier
  tops, not only those of the current substage; this keeps C_z coherent (Referee 3).
  - at stage ξ, stabilise V^m(β_ξ) by CS_m ([LABEL] 4.1), in fewer than ω_{m+1} steps, since subsets of ω_m cannot
    strictly decrease ω_{m+1} times;
  - stability is hereditary below a stable triple, so the earlier β stay stable;
  - at limits λ < ω_{m+1}, use the F1 limit of CS_m;
  - at ω_{m+1} itself, put a top z with ladder {y_ν : ν < ω_{m+1}} (tops attached by F3 at every step). Then
    ρ(y_ν, z) ≤ max({ν} ∪ finitely many consecutive values) < ω_{m+1}, as in [LABEL] Lemma 4.3(b), so z is a
    ≤_m-lower bound. Take g = sup g_ν on I_m, which is < ω_{i+1} for i ≥ m + 1.

  - [F] Def 5.0 allows ladders of order type ≤ ℵ_ω. NOTK F1_m is stated for λ < ω_{m+1}, but its proof uses only
    tp(C ∩ y_ν) = ν < ω_{m+1} and consecutive ρ < ω_{m+1}, so it also works at λ = ω_{m+1} (Referee 3).
  - Attach after z. Then ρ(y*_{m−1}, y*_m) < ω_{m+1}, so [LABEL] 4.2's bounds ρ(y*_k, y*_{k+1}) < ω_{k+2} and
    ρ(y*_n, α_0) < ω_{n+1} are unchanged.

  This gives a triple t*_m at which every V^m(β) is stable. Do this inside the staircase of [LABEL] 4.2, level by
  level. U_m = ⋃_β V^m(β) is then stable automatically.
- **Choice.** Put V(β) = V^m_{t*_m}(β). By [O2] Prop O8.4, χ(G^{(m)}) = ℵ_{m+1} > ℵ_m in L[K]. Lemma 8.7 with
  μ = ℵ_m gives θ*_m with V(θ*_m) ⊆ ⋃_{β∈N(θ*_m)} V(β). Put ⟨V^m_{t*_m}, θ*_m⟩_m into the parameter x of SCP_ω,
  and enlarge the task set X by the triples (m, k, β).
- **Tasks.** Add the colour tasks (m, k, β) with β ∈ N_{G^{(m)}}(θ*_m) and k ∈ V(β): the set A of h_v↾I_m for which
  some r ≤ p and v with w <_{m+1} v ≤ γ_r have r ⊩ ċ(v) = k ∧ π_m(v) = β. A ∈ M′^{(m+1)}, because ω_{m+1} ⊆ M′_ν
  for ν ∈ B_m, since A is definable from p, w, ċ and the task (§8.8). A is large-min-C cofinal by the stability of V(β), exactly as in [LABEL]'s colour task. There are
  ≤ ℵ_{m+1} such tasks, each recurring at ℵ_{m+1} stages of B_m ([O2] O5, step 3). The captured x_ν has
  π_m(x_ν) = β, decided by the ◁-least witness r ≥ p_{ν+1}.
- **R-domains.** After each capture, extend the P-part past sup dom(f_r) ([F] 5.1(b)), then attach as in [F] 5.5(a)
  with C = {x_ν} ∪ an ω-tail. This keeps ρ(x_ν, w_{ν+1}) = 0. Do the same for w_0 over the R-part of r_ω. Then the
  final top α lies in no earlier R-domain, and α ↦ ⟨θ*_m⟩_m is a legal extension.
- **Top.** Extend the union condition by π_m(α) = θ*_m for every m. Then decide ċ(α) = κ, and let
  m = max(1, n(κ)). α lies in every stable cone ([LABEL], "α lies in every stable class"), so α witnesses
  κ ∈ V(θ*_m) ⊆ ⋃_{β∈N(θ*_m)} V(β). Take β ∈ N(θ*_m) with κ ∈ V(β). The task (m, κ, β) was handled at ℵ_{m+1}
  stages of B_m. It gave ℵ_{m+1} distinct arms x_ν ∈ (w_ν, w_{ν+1}) with colour κ, π_m(x_ν) = β,
  lev(x_ν, α) = m + 1 ([O2] O5, step 5) and {x_ν, α} ∈ H ([LABEL], "Edges").
- **Windows.** {π_m(x_ν), π_m(α)} = {β, θ*_m} ∈ G^{(m)}, so Lemma 8.1(b) gives windows ≤ ℵ_m. That is (UC^E) at α.
  ∎ (sketch)

**Why this escapes §8.4.**
- The stability property ("π_m(v) = β") never mentions the top's value, so the top does not need to satisfy an
  adjacency property (no self-witnessing).
- The top's value θ*_m is chosen after the stabilisation. This is possible only because the coordinate is free:
  at coordinate m the ρ-height χ(m) is dictated by SCP_ω.
- Adjacency comes from Lemma 8.7: the set of bad tops is ℵ_m-chromatic, and G^{(m)} is not.
- Tags (Remark 8.2(i)) are harmless, because the argument works against every name.
- This is the "one cardinal" that the balance law ([O2] O4) puts exactly here: the colours of block m are fewer than
  ω_m, but χ(G^{(m)}) = ℵ_{m+1}.
- For heights the choice is not available, because χ(m) is dictated by SCP_ω. [HEURISTIC] Nothing prevents every
  possible top from lying in the bad set S.

**Formerly unchecked; now written out in §8.8 and refereed (Referee 4, §8.12).**
- Referee 3 checked (U1)–(U3) against the sources and found them routine: F1_m at λ = ω_{m+1}, the R-domains, and
  the O5 recurrence. §8.8 writes them out (Lemma 8.8, Corollary 8.8′, (U2), (U3)).
- (U1) (PS_m) inside [LABEL]'s staircase: the ≤_m-chain of length ω_{m+1} with a ladder of type ω_{m+1} at the end,
  and the passage to level m + 1 below t*_m.
- (U2) The P × R form of [LABEL] 4.4. The ◁-least choices and membership in M′^{(b(ν)+1)} are unchanged, because
  R-parts have size ≤ η and unions of ≤ ℵ_ω of them are conditions.
- (U3) Recurrence: ℵ_{m+1} stages for each of the ≤ ℵ_{m+1} tasks (m, k, β) within B_m ([O2] O5, step 3).
- *Free strengthening.* Also no Opponent winning strategy in 𝔖^{0,T} in L[K]: apply Lemma 8.3 to P × R over L[K]. P × R
  adds no sequences of length ≤ η.
- (U4) Scope. This is 𝔖^{0,T} only (hence also 𝔖^0). Corollary M.1 needs 𝔖^υ for every first-reply rule υ, and GUESS Theorem 1.1's
  target 𝔊 needs the reply layer (Remark 3.6). Neither is addressed.

### 8.7 Referee record (phase 2)

**Referee 2** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 13:59–14:08 CET). It was given §8.0–8.5 and
the sources [F], [R], [O2], [PCF] and [E], with attack points but no conclusions.
- Lemma 8.1: HOLDS. The Inc bound and the window bound were checked against [F] 4.1(iii), LIT-ρ and [E] Lemmas 8.1–8.2.
  Nits: the realisation needs x ≥ 1; special case 1 needs d^j_ζ = c^{(j−1)}_ζ ∘ h(j−1); special case 2 needs LABEL's H.
- Corollary 8.2: HOLDS WITH FIX. G^E_m must be restricted to H-edges, and the implication runs only one way,
  (S) ⇒ (UC^E). Fixed.
- Remark 8.2: (i) HOLDS. (ii) and (iii) HOLD WITH FIX: v ↦ E^m_v is not a homomorphism (take E^m constant); use
  v ↦ Φ^E(v)↾P_{m+1}. Fixed.
- Lemma 8.3 and its Use paragraph: HOLD. The ¬(K) citation was corrected.
- Lemma 8.4: (a), (b), (d) HOLD. (c) HOLDS WITH FIX: in L it is modulo (Sh); in L[K][G_P] it is fine, with
  LIT-LHR and [F] 6.3 cited. Fixed, and the §8.0 and §8.5 wording was adjusted.
- Observation 8.5: (a) HOLDS. (b) is a plausible SKETCH with a fair label; only j = 0 is needed. "Closed" is now
  stated modulo 8.5(b).
- Attribution: "D1 = [O2] O6 with (Q-AD)" is fair, and the descriptions of [R]'s self-witnessing obstruction and U²
  trick match [R]. "Word for word" was softened to "by analogy", and the "every edge" remark was corrected.
- §8.6 was written after this pass and is not covered by Referee 2.

**Referee 3** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 14:10–14:25 CET). It was given §8.6 with
[LABEL] §3–4, [F], [O2] and [R], and asked to find a fatal flaw.
- Lemma 8.7: HOLDS.
- Theorem 8.6: no failing step found. (a)–(e) and (g) HOLD. (f) HOLDS WITH FIX: the raise step for the R-domains and
  the strategic closure of P × R had to be stated. SKETCH is a fair, conservative label.
- Fixes applied:
  - the single-ordinal chain, with F1 over all earlier tops;
  - the starting triple and the ρ bound in the staircase;
  - U_m stable automatically;
  - X enlarged;
  - the R-domain raise step;
  - the (ℵ_ω + 1)-strategic closure of P × R;
  - O5 steps 3 and 5 cited;
  - the title and the O6′ comparison reworded: here Row wins only in L[K][G_P × G_R], while in L[K][G_P] we only
    have "no Opponent w.s.";
  - the undefined Ψ_m removed.
- Its free strengthening (the same conclusion in L[K]) was added.

### 8.8 Phase 3: (U1)–(U3) of Theorem 8.6 written out

*Written 1 Jan 2027 from 14:30 CET. Sources as in §8.6, plus [NOTK] = p1175N2/NOTK.md §8 (F1_m, CS_m), [ALIGN] =
p1175N2/ALIGN.md §1 (F1–F3), [F] Lemmas 5.1, 5.5, 5.6 (= F3 and F1_m in the form used by [F]), [LABEL] §§3–4,
[O2] O5. This section replaces the sketch of §8.6 line by line; where it says "verbatim", the cited text is used
with no change other than the one stated.*

**Conventions.** Conditions of P × R are pairs q = (q^P, q^R); γ_q := γ_{q^P}, and dom q := dom(q^R) ⊆ λ. F1, F3
and F1_m act on the P-part; the R-part of a lower bound is the union of the R-parts. A *level-m triple* is
t = (q, y, g) with q ∈ P × R, a node y ≤ γ_q, and g ∈ ∏_{i∈I_m} ω_{i+1}. (r, y′, g′) ≤_m (q, y, g) means r ≤ q,
y ≤_{m+1} y′ (equal, or y <_{m+1} y′), and g′ ≥ g on I_m. ≤_m is transitive, because <_{m+1} is a tree order
(LIT-ρ (b)). A map F from level-m triples to P(ω_m) is *monotone* if t′ ≤_m t implies F(t′) ⊆ F(t). A triple t is
*stable for F* if F(t′) = F(t) for every t′ ≤_m t. Stability is hereditary: if t is stable for F and t″ ≤_m t, then
every t′ ≤_m t″ is ≤_m t, so F(t′) = F(t) = F(t″). All ρ-values used are between ordinals ≤ the top of the condition
at hand, so they are computed in that condition and do not change later ([F] Def 5.0, Remark 5.1′).

**Lemma 8.8.0 (the product) [PROVED; standard].**
- (a) R is < λ-closed: a descending sequence ⟨s_ξ : ξ < δ⟩ in R with δ < λ has the lower bound ⋃_ξ s_ξ, a function
  on at most |δ| · η = η vertices. Under GCH |R| = λ^η = λ.
- (b) P adds no sequences of length ≤ ℵ_ω of elements of L[K] ([F] 5.1(a)). So R^{L[K][G_P]} = R, and R is still
  < λ-closed in L[K][G_P]. By the product lemma G_R is R-generic over L[K][G_P], so P × R ≅ P ∗ Ř.
- (c) P × R is (ℵ_ω + 1)-strategically closed over L[K]. In the game of length ℵ_ω + 1, II plays [F] 5.1(a)'s
  strategy on the first coordinate and the union on the second. At a limit stage ξ ≤ ℵ_ω the R-parts played so far
  form a descending sequence of length < λ, so by (a) their union is a condition. Hence P × R adds no sequences of
  ordinals of length ≤ ℵ_ω [I2]. It has size λ, so it is λ⁺-c.c. It preserves cardinals and GCH (closure below λ,
  chain condition above λ, and the count of nice names).
- (d) In L[K][G_P × G_R] we have the following, all as in L[K][G_P]: ⋃G_P, ρ, <_i, h_v, lev, H, the G^{(i)}, the
  colourings d^j_ζ and c^{(m)}_ζ, and hypothesis (A) for H ([LABEL] Lemma 1.1). The set ω^{ℵ_ω} is the same as in
  L[K] ([F] Lemma 5.2), and so is H(λ), by (c) and the proof of Lemma 2.1 (Referee 4). ∎

**Lemma 8.8 (parametrised stabilisation; this is (U1)) [PROVED modulo LIT-ρ; Referee 4].** Work over any GCH ground
in which [F] 5.1–5.6 hold (for instance L[K]), with P or with P × R. Fix m ≥ 1; the case m = 0 is the same, using
[F] Lemma 9.3's remark that Lemma 5.6 with D = ∅ holds for m = 0. Let ⟨F_β : β < ω_{m+1}⟩ be monotone maps from level-m triples to P(ω_m), and let t_0 = (q_0, y_0, g_0) be a
level-m triple with y_0 = γ_{q_0}. Then there is a level-m triple t* = (q*, y*, g*) ≤_m t_0 such that
y* = γ_{q*} > y_0, ρ(y_0, y*) = 0, and t* is stable for every F_β.

*Proof.*
- **(A) One map at a time.** Let F be monotone and t a triple. Then some t′ ≤_m t is stable for F. This is
  [NOTK] Lemma CS_m with F in place of U. The proof uses only monotonicity and F(·) ⊆ ω_m. Suppose no triple
  ≤_m t is stable. Build t_ν = (q_ν, y_ν, g_ν) ≤_m t for ν < ω_{m+1}, with y_ν = γ_{q_ν} strictly increasing,
  as follows.
  - t_0 is obtained from t by one attach (as in step (B) below).
  - *Successor.* t_ν is not stable, so some (r, y′, g′) ≤_m t_ν has F(r, y′, g′) ⊊ F(t_ν). Attach (F3) to get
    q_{ν+1} ≤ r with top y_{ν+1} and ρ(y′, y_{ν+1}) = 0, and put g_{ν+1} = g′. Then t_{ν+1} ≤_m (r, y′, g′), so
    F(t_{ν+1}) ⊊ F(t_ν). Also ρ(y_ν, y_{ν+1}) < ω_{m+1}: it is 0 if y′ = y_ν, and otherwise it is
    ≤ max(ρ(y_ν, y′), ρ(y′, y_{ν+1})) by LIT-ρ (b).
  - *Limit λ′ < ω_{m+1}.* Apply F1_m ([F] Lemma 5.6) with D = ∅, with the ladder {y_ν : ν < λ′}, and with the
    union of the R-parts. Its hypothesis (i) is the successor bound, (ii) holds by construction, and (iii) is
    vacuous. This gives y_ν <_{m+1} y_{λ′} for all ν < λ′. Put g_{λ′} = sup_ν g_ν, which is < ω_{i+1} for i ∈ I_m.
  - Choosing k_ν ∈ F(t_ν) ∖ F(t_{ν+1}) gives distinct k_ν < ω_m for ν < ω_{m+1}, which is impossible.
- **(B) The chain.** Build t_ξ = (q_ξ, y_ξ, g_ξ) for ξ ≤ ω_{m+1}, with y_ξ = γ_{q_ξ}. All choices are ◁-least.
  - ξ = 0: the given t_0.
  - *Successor ξ + 1.* By (A), take t′ = (r, y′, g′) ≤_m t_ξ stable for F_ξ. Attach (F3) to get q_{ξ+1} ≤ r with
    top y_{ξ+1} = γ_r + ω and ρ(y′, y_{ξ+1}) = 0 ([F] 5.5(a), which gives ρ = 0; ALIGN F3 states only <_1), and put g_{ξ+1} = g′. Then:
    - t_{ξ+1} ≤_m t′ ≤_m t_ξ;
    - y_{ξ+1} > γ_r ≥ y_ξ;
    - ρ(y_ξ, y_{ξ+1}) < ω_{m+1}, as in (A).
  - *Limit λ′ < ω_{m+1}.* Let q_{λ′} consist of:
    - the union of the P-parts, with the new top y_{λ′} = sup_{ξ<λ′} y_ξ and C_{y_{λ′}} = {y_ξ : ξ < λ′};
    - the union of the R-parts.

    Put g_{λ′} = sup_ξ g_ξ. By the successor bound and induction, the hypotheses of F1_m hold at λ′ ((ii): every
    earlier limit λ″ has C_{y_{λ″}} = {y_ξ : ξ < λ″}). So q_{λ′} is a condition and t_{λ′} ≤_m t_ξ for ξ < λ′.
    This is the point Referee 3 raised: the ladder at each limit is the set of *all* earlier tops, so F1_m (ii)
    holds at every later limit.
- **(C) The top at ω_{m+1}.** Let z = sup_{ξ<ω_{m+1}} y_ξ < λ and E = {y_ξ : ξ < ω_{m+1}}. Let q_z consist of the
  union of the P-parts plus (z, E), and the union of the R-parts. Put g_z = sup_ξ g_ξ. Then:
  - *Condition.* E is unbounded in z and closed, since y_{λ′} = sup_{ξ<λ′} y_ξ at limits. Its order type is
    ω_{m+1} ≤ ℵ_ω, which [F] Def 5.0 allows. Its accumulation points are the y_{λ′} (λ′ < ω_{m+1} limit), where
    C_{y_{λ′}} = {y_ξ : ξ < λ′} = E ∩ y_{λ′}. Every limit below z has its ladder, and its coherence, inside some
    q_ξ. The R-part is a union of ℵ_{m+1} conditions, so it is a condition by Lemma 8.8.0(a). So q_z ∈ P × R and
    q_z ≤ q_ξ for all ξ.
  - *ρ-bound.* This is the computation of [LABEL] Lemma 4.3(b) and of the ρ-bound in [F] Lemma 5.6, whose proof
    does not use λ′ < ω_{m+1} beyond the order type of E ∩ y_ξ. Fix ξ < ω_{m+1} and write ξ = μ + k, with μ = 0 or
    a limit and k < ω. Then:
    - tp(E ∩ y_ξ) = ξ;
    - min(E ∖ y_ξ) = y_ξ contributes ρ(y_ξ, y_ξ) = 0;
    - the largest accumulation point of E that is ≤ y_ξ is y_μ (none if μ = 0), and the finite tail is
      {y_μ, …, y_{ξ−1}}.

    So ρ(y_ξ, z) = max({ξ} ∪ {ρ(y_{μ+l}, y_ξ) : l < k}). Each ρ(y_{μ+l}, y_ξ) is at most the maximum of the
    consecutive values ρ(y_{μ+l′}, y_{μ+l′+1}) (LIT-ρ (b)), each of which is < ω_{m+1}. Hence ρ(y_ξ, z) < ω_{m+1},
    that is, y_ξ <_{m+1} z. For ξ = 0 the formula gives ρ(y_0, z) = 0.
  - *Thresholds.* For i ∈ I_m, ω_{i+1} ≥ ω_{m+2} is regular, so g_z(i) = sup of ℵ_{m+1} values < ω_{i+1} is
    < ω_{i+1}.

  So t_z = (q_z, z, g_z) is a level-m triple with t_z ≤_m t_ξ for every ξ < ω_{m+1}.
- **(D) Stability.** For each β < ω_{m+1}, the triple t′ chosen at step β + 1 is stable for F_β, and
  t_z ≤_m t_{β+1} ≤_m t′. By heredity, t_z is stable for F_β.
- **(E) Attach.** Attach (F3) to q_z at the node z. This gives q* ≤ q_z with top y* and ρ(z, y*) = 0. Put g* = g_z and
  t* = (q*, y*, g*). Then t* ≤_m t_z, so t* is stable for every F_β (heredity), with the same values, and
  ρ(y_0, y*) ≤ max(ρ(y_0, z), ρ(z, y*)) = 0. Also t* ≤_m t_0. ∎

*Remarks on Lemma 8.8.*
- The only new ingredient beyond [NOTK] CS_m is step (C): a ladder of order type exactly ω_{m+1}. F1_m is stated for
  λ < ω_{m+1} because CS_m never needs more. At λ = ω_{m+1}, the proof of the "Moreover" clause still gives
  y_ξ <_{m+1} z, because tp(E ∩ y_ξ) = ξ < ω_{m+1}. What fails at ω_{m+1} is only the claim
  otp(E) < ω_{m+1}, which is not needed: Def 5.0 allows ladders of type ≤ ℵ_ω, and a ladder of type ℵ_ω is used
  in the same way at the top of [LABEL] 4.3.
- The family may have any size ≤ ℵ_{m+1}. For a family of size ℵ_{m+2} the chain would need length ω_{m+2}, and
  then ρ(y_ξ, z) could reach ω_{m+1}. So ℵ_{m+1} is exactly the capacity of this argument at level m.

**Corollary 8.8′ (the staircase with parametrised stability; (U1) in place) [PROVED modulo LIT-ρ].** For
m ≥ 1, t = (q, y, g) and β < ω_{m+1}, let V^m_t(β) be as in §8.6. (The condition r there ranges over P × R, and
"r ⊩ π_m(v) = β" means v ∈ dom r with r^R(v)(m) = β.) Then there are triples (q*_n, y*_n, g*_n) (n < ω) and a
condition r_ω satisfying all of [LABEL] Lemma 4.2. In addition, for every m ≥ 1, t*_m := (q*_m, y*_m, g*_m) is
stable for every V^m(β) (β < ω_{m+1}) and for U_m.

*Proof.*
- *Monotonicity.* Let (r, y′, g′) ≤_m (q, y, g), and let (r″, v) witness k ∈ V^m_{(r,y′,g′)}(β). So r″ ≤ r ≤ q,
  y′ <_{m+1} v ≤ γ_{r″}, min C^{(i)}_{h_v(i)} > g′(i) ≥ g(i) on I_m, and r″ forces ċ(v) = k and π_m(v) = β. Since
  y ≤_{m+1} y′ <_{m+1} v, the same pair witnesses k ∈ V^m_{(q,y,g)}(β). U_m is monotone in the same way.
- *U_m = ⋃_β V^m(β) at every triple.* ⊇ is clear. For ⊆, let (r, v) witness k ∈ U_m(t). Extend r^R, if
  v ∉ dom r, by v ↦ (anything); the extension r′ ≤ r still witnesses k and decides π_m(v) = β for some β. So
  k ∈ V^m_t(β). Hence a triple stable for every V^m(β) is stable for U_m.
- *Recursion.*
  - Level 0 is [LABEL] 4.2 verbatim (CS_0, then attach).
  - At level m ≥ 1 apply Lemma 8.8 with t_0 = (q*_{m−1}, y*_{m−1}, g*_{m−1}↾I_m) (note y*_{m−1} = γ_{q*_{m−1}})
    and F_β = V^m(β). This gives t*_m ≤_m t_0, with y*_m = γ_{q*_m} > y*_{m−1} and ρ(y*_{m−1}, y*_m) = 0.
  - So the clauses of [LABEL] 4.2 hold: t*_m ≤_m (q*_{m−1}, y*_{m−1}, g*_{m−1}↾I_m); it is stable for level m
    (for U_m, by the previous bullet); y*_m = γ_{q*_m}; and y*_{m−1} <_{m+1} y*_m, since the ρ-value is 0.
- *r_ω.* As in [LABEL] 4.2: the union of the q*_n (the R-parts too, a countable union), plus the top
  α_0 = sup_n y*_n with ladder {y*_n : n < ω} (F1). Then ρ(y*_n, α_0) < ω_{n+1}, because every consecutive value
  ρ(y*_k, y*_{k+1}) is 0 < ω_{k+2}. ∎

**(U2) The fusion of Theorem 8.6 in P × R [PROVED modulo LIT-ρ and SCP_ω].**

*Setting up.*
- Take the staircase of Corollary 8.8′, with r_ω, α_0, U*_n, and g(i) = max_{n<i} g*_n(i).
- For m ≥ 1 put V^m(β) = V^m_{t*_m}(β). By Lemma 8.7 in L[K], with χ^{L[K]}(G^{(m)}) = ℵ_{m+1} > ℵ_m ([O2] O8.4),
  fix θ*_m < ω_{m+1} with V^m(θ*_m) ⊆ ⋃_{β∈N(θ*_m)} V^m(β), where N = N_{G^{(m)}}.
  θ*_m is a value of the free coordinate π_m. It is not a height; see §8.11 for FABLE10's D1.
- Let x = (P × R, ċ, p, ⟨(q*_n, y*_n, g*_n, U*_n)⟩_n, r_ω, ⟨V^m, θ*_m⟩_{m≥1}, ◁). Apply SCP_ω ([LABEL] Lemma 3.1) in
  L[K] to x and g. This gives M′_ν, t_ζ and χ.
- Let X = {(n, k) : k < ω_n} ∪ {(m, k, β) : m ≥ 1, k < ω_m, β < ω_{m+1}} ∪ ∏_{i≥1} ω_{i+1}. Define e′_ξ as in
  [LABEL] 4.4. For ν ∈ B_m every (m, k, β) lies in M′_ν: the ordinals are in M′_ν because ω_{m+1} ⊆ M′_ν, and
  M′_ν = M_ν[K] contains the value of the canonical name of the triple, since M_ν ≺ L_θ ([LABEL] 3.1, set-up).

*Invariant (J_ν).*
- p_ν ∈ M′^{(b(ν)+1)}, with top w_ν = γ_{p_ν};
- **every element of dom p_ν is < w_ν**;
- Lemma 4.3 (i) and (ii) hold for the part built so far.

*Steps.*
- **p_0.** Let p′ be the ◁-least extension of r_ω^P whose top exceeds sup dom r_ω ([F] 5.1(b)). Attach (F3) at the
  node α_0 ≤ γ_{p′}. This gives w_0 with ρ(α_0, w_0) = 0, and p_0 = (that P-part, r_ω^R). Then dom p_0 < w_0, and
  p_0 is definable from x, so p_0 ∈ M′^{(1)}.
- **Stage ν ∈ B_n** (p = p_ν, w = w_ν).
  - y*_n <_{n+1} w, exactly as in [LABEL] 4.4.
  - *Colour task (n, k), k ∈ U*_n:* [LABEL] 4.4 verbatim, except that the final attach is preceded by the domain
    step below.
  - *Colour task (m, k, β) with m = n ≥ 1, β ∈ N(θ*_m) and k ∈ V^m(β):*
    - Let A be the set of h_v↾I_m for which some r ≤ p and some v with w <_{m+1} v ≤ γ_r have r ⊩ ċ(v) = k and
      r ⊩ π_m(v) = β. A is definable from p, w, ċ, the task and P × R, so A ∈ M′^{(m+1)}.
    - *A is large-min-C cofinal on I_m.* Given f, raise ([F] 5.5(b)) to q ≤ p with top z′, ρ(w, z′) = 0 and
      h_{z′}(i) > f(i) for all i ≥ 1. Put g′ = max(g*_m, f) on I_m. Then (q, z′, g′) ≤_m t*_m:
      - q ≤ p ≤ r_ω ≤ q*_m;
      - ρ(y*_m, z′) ≤ max(ρ(y*_m, w), ρ(w, z′)) < ω_{m+1};
      - g′ ≥ g*_m.

      By stability, k ∈ V^m_{(q,z′,g′)}(β). So some r ≤ q and v with z′ <_{m+1} v ≤ γ_r have min C^{(i)}_{h_v(i)} >
      g′(i) ≥ f(i) on I_m, and r forces ċ(v) = k and π_m(v) = β. Then w <_{m+1} v, and h_v(i) > h_{z′}(i) > f(i)
      for i ≥ m + 1 ([F] 4.1(ii)).
    - By SCP_ω (e), take the least ζ ∈ B_m ∖ {0} with t_ζ ∈ A. Take ◁-least r, x_ν ∈ M′^{(m+1)} with
      h_{x_ν}↾I_m = t_ζ, w <_{m+1} x_ν ≤ γ_r, r ≤ p, and r ⊩ ċ(x_ν) = k ∧ π_m(x_ν) = β.
    - **Domain step.** Let p″ be the ◁-least extension of r^P whose top exceeds max(γ_r, sup dom r) ([F] 5.1(b)).
      Attach (F3) at the node x_ν ≤ γ_r ≤ γ_{p″}. This gives p_{ν+1} = (P-part with top w_{ν+1}, r^R), with
      ρ(x_ν, w_{ν+1}) = 0.
    - Then w < x_ν < w_{ν+1}, and ρ(w, w_{ν+1}) ≤ max(ρ(w, x_ν), 0) < ω_{m+1} (LIT-ρ (b)), which is (i) of 4.3.
      Every element of dom p_{ν+1} = dom r is < w_{ν+1}. And p_{ν+1} ∈ M′^{(m+1)}: it is ◁-least from parameters in
      M′^{(m+1)}, and M′^{(m+1)} is elementary.
  - *Function task f:* raise (F3). The R-part is unchanged, so dom p_{ν+1} = dom p_ν < w_ν < w_{ν+1}.
  - *Any other task* (including (m′, k, β) with m′ ≠ n, β ∉ N(θ*_m) or k ∉ V^m(β)): attach. The R-part is
    unchanged.
- **Limit λ′ < ℵ_ω.** p_{λ′} consists of the union of the P-parts with the top (w_{λ′}, {w_ν : ν < λ′}), and the
  union of the R-parts. This is a condition by [LABEL] 4.3(a) and Lemma 8.8.0(a).
  - Every element of dom p_{λ′} lies in some dom p_ν, so it is < w_ν < w_{λ′}.
  - p_{λ′} ∈ M′^{(b(λ′)+1)} by [LABEL] 4.4's regularity argument, verbatim. The extra ◁-least choices (domain
    steps) are definable from the same data.
- **Top.** Let α = sup_ν w_ν and s = ⋃_ν p_ν^R. Every element of dom s is < some w_ν < α, so α ∉ dom s. Let r have:
  - P-part: the union of the p_ν^P with (α, C_α), C_α = {w_ν : ν < ℵ_ω};
  - R-part: s ∪ {(α, ⟨θ*_m⟩_{m≥1})}.

  r is a condition ([LABEL] 4.3(a), Lemma 8.8.0(a)), and r ≤ p_ν for every ν.

*Verification.*
- *Heights, stable classes and Edges.* [LABEL] 4.4 verbatim. These facts concern P-parts only:
  - h_α(i) = χ(i);
  - r ≤ q*_n, y*_n <_{n+1} α, and min C^{(i)}_{h_α(i)} > g(i) ≥ g*_n(i) on I_n;
  - every x_ν captured at a stage of B_n gives an H-edge {x_ν, α} of level ≥ n + 1.
- *The star.* Let r′ ≤ r decide ċ(α) = κ, and let n_0 be least with κ < ω_{n_0}. Fix any m ≥ max(1, n_0).
  - Then κ < ω_m, and r′ ⊩ π_m(α) = θ*_m. The pair (r′, α) witnesses κ ∈ V^m_{(r′, y*_m, g*_m)}(θ*_m):
    - y*_m <_{m+1} α ≤ γ_{r′};
    - the min-C bounds hold;
    - (r′, y*_m, g*_m) ≤_m t*_m, since r′ ≤ q*_m.

    By monotonicity, κ ∈ V^m(θ*_m).
  - By the choice of θ*_m, κ ∈ V^m(β_m) for some β_m ∈ N(θ*_m). Fix the ◁-least such β_m.
  - By (U3) below, the task (m, κ, β_m) is the task of ℵ_{m+1} stages ν ∈ B_m. At each of them the colour-task
    clause ran and produced x_ν ∈ (w_ν, w_{ν+1}), with r′ ≤ r ≤ p_{ν+1} ⊩ ċ(x_ν) = κ ∧ π_m(x_ν) = β_m. These x_ν
    are pairwise distinct.
  - lev(x_ν, α) = m + 1, as in [O2] O5 step 5 verbatim:
    - ρ(x_ν, α) ≥ ν + 1 ≥ ω_m, by [LABEL] 4.3(d);
    - ρ(x_ν, α) ≤ max(0, ρ(w_{ν+1}, α)) < ω_{m+1}, by 4.3(b) with ν + 1 < ω_{m+1}.
  - {x_ν, α} ∈ H by *Edges*.
  - *Windows.* {π_m(x_ν), π_m(α)} = {β_m, θ*_m} is an edge of G^{(m)}. So for every ζ > max(β_m, θ*_m),
    c^{(m)}_ζ(β_m) ≠ c^{(m)}_ζ(θ*_m), and E^m_{x_ν}(ζ) ≠ E^m_α(ζ). Hence S_{x_ν α} ⊆ max(β_m, θ*_m) + 1 has size
    ≤ ℵ_m, and Lemma 8.1(b) gives |J_{x_ν α}| ≤ ℵ_m.
- So r′ forces: "for every m ≥ max(1, n_0), α has ℵ_{m+1} H-neighbours x < α with lev(x, α) = m + 1,
  ċ(x) = ċ(α), π_m(x) = β_m, {β_m, θ*_m} ∈ G^{(m)}, and |J_{xα}| ≤ ℵ_m". Density below every p gives (UC^E) in
  L[K][G_P × G_R]. ∎

**(U3) Recurrence [PROVED; [O2] O5 step 3 with a triple in place of a pair].** Fix m ≥ 1 and a task
a = (m, κ, β) ∈ X. For each ξ ∈ B_m, a ∈ M′_ξ ∩ X (shown above), and e′_ξ maps ω_{m+1} onto M′_ξ ∩ X. So there is
β_ξ < ω_{m+1} with e′_ξ(β_ξ) = a. The block-m pairing of [LABEL] Lemma 3.1 assigns the pair (ξ, β_ξ) to the stage
ν_ξ = ω_m + π⁻¹(ξ, β_ξ) ∈ B_m, whose task is a. Distinct ξ give distinct pairs, hence distinct stages, and
|B_m| = ℵ_{m+1}. ∎

*What changed relative to [LABEL] 4.4, in one list.*
- (1) The level-m stabilisation is Lemma 8.8 (one chain of length ω_{m+1} with a top) instead of CS_m.
- (2) There are extra tasks (m, k, β), and the extra data ⟨V^m, θ*_m⟩ are in x.
- (3) Conditions carry R-parts: unions at limits, and the domain step before each attach that follows a capture
  (and before p_0).
- (4) The top gets π_m(α) = θ*_m.

Nothing else in [LABEL] 4.4 mentions the forcing beyond "descending", "union at limits", "◁-least in M′", and
P-part computations of ρ and heights.

**Legitimacy of the free coordinate (Lemma 8.3) [PROVED].**
- Let W = L[K][G_P]. By Lemma 8.8.0(b), G_R is generic over W for R, and R adds no sequences of ordinals of length
  < λ over W.
- Suppose σ ∈ W were a winning strategy for Opponent in 𝔖^{0,T}. By Lemma 2.1, σ is still a winning strategy in
  W[G_R] = L[K][G_P × G_R].
- There, play the fixed rows of Theorem 8.6 (targets T_a = H-neighbours) against σ. This produces a labelling
  k ∈ W[G_R]. By (UC^E), at some α some m has ℵ_{m+1} targeted same-label pairs with windows ≤ ℵ_m. So Row wins
  the play at step α: the labelling is not sparse at α. This contradicts the choice of σ.
- The same argument over L[K] uses P × R (Lemma 8.8.0(c)).
- The rows depend on G_R, but only in the model in which they are played. Lemma 2.1 moves σ up, not the rows down.

### 8.9 Interface lemma: what the rows of Theorem 8.6 deliver (for the reply layer)

**Lemma 8.9 (interface) [PROVED, relative to Theorem 8.6 (§8.8), Lemma 8.1 and [U] Proposition 9.1; Referee 4].** Work in
V* = L[K][G_P × G_R]. Let:
- Φ^π be the map of Lemma 8.1 with I = ω ∖ {0} and E^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 1 for ζ > π_m(v), and 0
  otherwise;
- z_a (a ≥ 1) be the H-realisation rows of Φ^π, z_a(c, ξ) = ⟨Φ^π(a)(ψ_a(c)), Φ^π(a)(ξ)⟩ ([U] §9, p1175e 8.1–8.2),
  and z_0 = ∅;
- H^π be the set of H-edges b < a with lev(b, a) = m + 1 for some m ≥ 1 and {π_m(b), π_m(a)} ∈ G^{(m)};
- T^H_a = {b < a : {b, a} ∈ H} and T^π_a = {b < a : {b, a} ∈ H^π} ⊆ T^H_a;
- 𝒲_b be the family of [U] Proposition 9.1. It is defined from ρ, ρ̄, the pred_{j−1}(b), the e^{j−1}_b and ψ_b, and
  not from any row value. So 𝒲_b ∈ L[K][G_P], and it does not depend on G_R.

Then:
- **(a) Commitments; no faulty move.** 𝒲_b ⊆ [D_b]^{<η}, |𝒲_b| ≤ η, and every H-edge b < a has J_ba ⊆ W for some
  W ∈ 𝒲_b. So for any targets T_a ⊆ T^H_a, Row's moves (z_a, T_a, 𝒲_a) are never faulty, whatever Opponent does.
  This holds in 𝔊^{T,W}_η ([U] Def 1.1) and in [O3]'s 𝔖^{υ,T,W} and 𝔖^{υ,T,W}_{CT}.
- **(b) Windows.** Every H-edge b < a has |J_ba| ≤ ℵ_{lev(b,a)} < η, so every targeted pair is dangerous. Every
  H^π-edge b < a has |J_ba| ≤ ℵ_{lev(b,a)−1}. In [O2]'s terms, with targets T^π the rows satisfy
  **(SL^T): every targeted pair (b, a) has lev(b, a) ≥ 2 and |J_ba| ≤ ℵ_{lev(b,a)−1}**.
- **(c) Capture: [O2] O5's conclusion, for T^π.** Let k: λ → η be a labelling in V*. Then there is α < λ with the
  following property. Let κ = k(α) and let n_0 be least with κ < ω_{n_0}. For *every* m ≥ max(1, n_0) there are
  ℵ_{m+1} vertices b ∈ T^π_α with:
  - lev(b, α) = m + 1 and k(b) = κ;
  - one common free value π_m(b) = β_m;
  - |J_bα| ≤ ℵ_m.

  So no labelling is sparse on the T^π-targeted pairs, and Row wins 𝔖^{0,T} and 𝔖^{0,T,W} with (z, T^π, 𝒲).
- **(d) Not delivered.** [O2]'s (SL_I) in its literal form (for *all* H-edges of the levels in I) is not delivered.
  A level-(m+1) H-edge whose free values are not G^{(m)}-adjacent has no window bound beyond ℵ_{m+1}. For example,
  if π_m(b) = π_m(a), then E^m_b = E^m_a.

*Proof.*
- (a) The proof of [U] Proposition 9.1 applies to Φ^π verbatim. It uses the proof of Theorem B only for blocks
  j > i = lev(b, a), in the form "an agreement ζ ∈ P_j has ζ ≤ h^{(j)}, and for ζ < h^{(j)} either ξ^b_ζ ∈ Inc or
  the agreement is coherent" ([F] Theorem 4.2). For Φ^π:
  - *Above both (j−1)-heights.* Equality of 2·⟨d^j_ζ(b), E^{j−1}_b(ζ)⟩ and 2·⟨d^j_ζ(a), E^{j−1}_a(ζ)⟩ gives
    d^j_ζ(b) = d^j_ζ(a). Theorem B's proof excludes this, because {b, a} ∈ H_{j−1}.
  - *Between the heights:* parity.
  - *Below:* the copy clause is unchanged. The Inc/coherent dichotomy depends only on ρ̄ and the pred sets. A
    coherent agreement gives an agreement of the (modified) block j − 1 at e_b(ξ), which lies in W_{j−1} by
    induction.
  - W(b, r̄) and Δ′(b, r) are defined without row values, and |𝒲_b| ≤ η because r, r̄ < η.
- (b) By Lemma 8.1(a), |agree(Φ^π b, Φ^π a)| ≤ ℵ_{lev}. The window bound J_ba ⊆ (ψ_b⁻¹[A] ∪ Δ′) × A, with
  |Δ′| ≤ ℵ_{lev−1}, gives |J_ba| ≤ ℵ_{lev}. For an H^π-edge of level m + 1, G^{(m)}-adjacency makes c^{(m)}_ζ
  separate the two free values for every ζ > max(π_m(b), π_m(a)). So |S_{ba}| ≤ ℵ_m, and Lemma 8.1(b) applies.
- (c) This is §8.8 (verification, "the star") plus density: every P × R-name for a labelling is handled below
  every condition. Every arm is an H^π-edge by the *Windows* bullet there. ∎

**How to use it as a black box (for p1175opp).**
- *Where (SL_I) enters O5.* [O2] O5 uses (SL_I) only in its step 7, and only for the arms x_ν of the fusion. Here
  the arms are produced by the P × R fusion of §8.8, and they are T^π-targeted. So an argument built on O5 can run
  on (z, T^π, 𝒲) in V* if it uses (SL_I) only for the arms of an O5-type fusion, and if it runs §8.8's fusion
  (tasks (m, k, β), domain steps, π_m(α) = θ*_m) in place of [LABEL] 4.4's.
- *What the fusion can absorb.* The fusion handles any P × R-name ċ: λ → η. So extra Opponent information is covered
  if it can be coded as an η-valued function of the vertex. Information with more than η values per vertex, such as
  a whole reply u_a: D_a → ω1, is not covered; that is the reply layer.
- *The game form.* By [U] Cor 8.3, Row wins 𝔊^{T,W}_η in V* with the fixed moves (z_a, T^π_a, 𝒲_a) if every
  assignment a ↦ (k_a < η, u_a: D_a → ω1) in V* has a T^π-targeted match. By (c), the labels alone always give
  stars. What is missing is exactly the reply layer for these rows: u_b↾J_bα = u_α↾J_bα for some arm b of some
  star. By [O3] P2, for fixed rows this is equivalent to "Row wins 𝔖^{υ,T} for every υ". And by [O3] (M2), the
  stars of (c) violate sparseness, not CT.
- *One concentration fact, for [O3] Q1/Q2/Q6.* All arms of one star have the same free value β_m, hence the same
  E^m-data. So on block P_{m+1}, above both m-heights, every arm's agreement with α lies in the single set
  agree(e(β_m), e(θ*_m)) ⊆ max(β_m, θ*_m) + 1, where e(β) = E^m for free value β. This set is the same for the
  whole star. The other parts of the windows are not concentrated by this construction:
  - the lower blocks;
  - the coordinates ≤ max(h_b(m), h_α(m));
  - the higher blocks, through Inc;
  - the first factor ψ.

### 8.10 R in the global design (task 3; GLOBAL.md)

**Proposition 8.10 (placement) [PROVED modulo GLOBAL's own hypotheses; (iv) SKETCH; Referee 4].** At the singular η = ℵ_ω (and
at any singular η whose local theory uses a free coordinate), replace P^η in stage S_{η⁺} by P^η × R^η. Here R^η is
R computed in W_η: partial maps on ≤ η vertices of λ = η⁺, with values in ∏_{m≥1} ω_{m+1}. So

  S_{η⁺} = (P^η × R^η) ∗ Q(η⁺) ∗ A(η⁺) ∗ P_Λ^η,

and LH^glob(η) becomes **LH^{glob,R}(η): Row wins 𝔊^{T,W}_η in W_η[P^η × R^η]**. Then:
- **(i) R commutes with P^η.** P^η × R^η is a product of two forcings of W_η. P^η is (η + 1)-strategically closed,
  so it adds no η-sequences. Hence R^η is the same poset in W_η[P^η] and is still < λ-closed there
  (Lemma 8.8.0(b)). R^η adds no ≤ η-sequences, so P^η is the same in W_η[R^η], with the same strategy. So
  P^η ∗ Ř^η ≅ P^η × R^η ≅ R^η ∗ P̌^η.
- **(ii) The [Elc26] stage at η⁺.** R^η goes *before* Q(η⁺) ∗ A(η⁺). It does not commute with them in the literal
  sense: Q(η⁺) and A(η⁺) are computed in the current model, and R^η adds subsets of λ. It does not need to:
  - W_η[P^η × R^η] ⊨ GCH, and (E2) holds over any ZFC + GCH model. So Q(η⁺) ∗ A(η⁺) still forces the width-η⁺
    preparation (Prep(η⁺) in GLOBAL's current notation). Its survival across P_Λ^η is (E5)(i) ([ELC] Thm 6.4),
    used over the GCH ground W_η[P^η × R^η]; I have not read [ELC].
  - Row's win passes from W_η[P^η × R^η] to W_η⁺ by Lemma 5.2, since Q(η⁺) ∗ A(η⁺) is λ-strategically closed. This
    is Theorem G, step 3.
  - The other order (R^η after A(η⁺)) would add a clause to (E5): the width-η⁺ preparation would have to survive a
    < λ-closed forcing that adds subsets of λ. This is plausible, by the argument given for (E5)(ii)–(iii), but
    it is not needed.
- **(iii) Scheduling.** R^η is < λ-closed, so it adds subsets of λ and of no smaller cardinal.
  - Every killer built earlier is a killer of some σ < η, so it survives (Lemma 5.1).
  - R^η precedes the builder P_Λ^η at η⁺, as (SC1) requires (R^η adds subsets of η⁺; Referee 4).
  - No builder has R^η between its preparation and itself. The preparations of width σ < η, and their builders,
    lie below η; the preparation of width η⁺ comes after R^η.

  So there is no new clause in (E5) and no new scheduling constraint.
- **(iv) Lemma 6.1.** R^η has a profile already present in GLOBAL §3.1: size λ, and at least the closure of P^η.
  So the profile-by-profile proof of Lemma 6.1 covers it [SKETCH: routine; not rewritten].
- **(v) Theorem G** holds with LH^{glob,R}(η) in place of LH^glob(η): in step 3 put P^η × R^η for P^η; nothing else
  changes.

**What the local theorem then needs in W_η (transport) [(T0) open for 𝔻1/𝔻2; for 𝔻4 at η = ℵ_ω see §8.15; (T^χ) PROVED modulo GLOBAL (E1)].** Theorem 8.6's proof uses, in the ground where
P × R is forced:
- **(T0)** the inputs of [LABEL] 4.4: SCP_ω, LIT-ρ, GCH, and P. This is GLOBAL's open transport T_𝔻(η) (§9.4–9.6),
  unchanged by R.
- **(T^χ) [new].** For infinitely many m, a graph Z_m ∈ W_η *on ω_{m+1}* with χ(Z_m) > ℵ_m and countably chromatic
  initial segments, or more generally with a homomorphism e_m: Z_m → EH(ω_{m+1}, ω). Restrict the construction to
  those m; the star needs only one m ≥ n_0.
  - *Vertex set.* The vertex set must have size ℵ_{m+1}, because Lemma 8.8 stabilises at most ℵ_{m+1} sets.
  - *Why EH(ω_{m+1}, ω) itself does not serve.* It has ℵ_{m+2} vertices. "χ(EH(ω_{m+1}, ω)) > ℵ_m" suffices only
    if it has a subgraph of size ℵ_{m+1} with χ > ℵ_m.
  - *In L[K].* Z_m = G^{(m)}, with the LHR colourings c^{(m)}_ζ and [O2] O8.4.
- **(T^χ) in the designs [PROVED modulo GLOBAL (E1), (E4); corrected after Referee 4].**
  - *Every design, via the killers.* By GLOBAL (E1) (as corrected from [ELC] Thm 5.1), B(ℵ_m) forces a killer
    Z_m of ℵ_{m+1} on ω_{m+1} in which every subgraph on < ℵ_{m+1} vertices is countably chromatic. So its initial
    segments Z_m↾ζ have countable proper colourings c_ζ, and e_m(β)(ζ) = c_ζ(β) + 1 (ζ > β), 0 otherwise, is a
    homomorphism Z_m → EH(ω_{m+1}, ω). By Lemma 5.1 it keeps χ = ℵ_{m+1} > ℵ_m up to W_η, since the later forcing
    adds no subsets of ℵ_{m+1}; the colourings persist. So (T^χ) holds at every m in 𝔻1, 𝔻1′ and 𝔻2. Theorem 8.6
    is then run with Z_m and e_m in place of G^{(m)} and c^{(m)}: only χ(Z_m) > ℵ_m and the homomorphism are used.
  - *𝔻2, via G^{(m)}.* The draft said that B(ℵ_m) is only < ℵ_{m+1}-strategically closed. GLOBAL (E4) ([ELC]
    Prop 7.1) gives more: B(ν) is σ-strategically closed (σ = ν⁺ = ℵ_{m+1}). That is what [D] Lemma 5.6 in strategic
    form needs, so G^{(m)} survives as well. This is not needed, given the killers.
- **In one line.** R itself costs the global design nothing. Its local use needs (T^χ), which the design already
  supplies through the [Elc26] killers. What remains is the tower transport (T0), which was already open.

### 8.11 FABLE10 (p1175ideas/IDEAS-FABLE10.md): D1 and I1 [Corollary 8.11 refereed (Referee 4); the rest are remarks]

- **D1.** θ*_m is the value π_m(α) of the free coordinate. It is chosen in L[K] after the stabilisation, and the
  heights are untouched (h_α(i) = χ(i), as in [LABEL]). So the construction is of the kind D1 allows. I read D1's
  lemma once and found no error: it is an Erdős–Rado-style argument with a <ω_m-closed M of size ℵ_m. I have not
  had it refereed. If it holds, it turns §8.6's [HEURISTIC] remark "for heights the choice is not available" into a
  ZFC + GCH statement.
- **I1 ((Q-lev⁺)).** Its stabilisation step is Lemma 8.8 applied to the single-bit maps F_k(t) = {0} if
  k ∈ U^+_m(t), and ∅ otherwise (k < ω_{m+1}). Here U^+_m(t) ⊆ ω_{m+1} is the set of colours < ω_{m+1} realised in
  the level-m cone at t. These maps are monotone, with values in P(ω_m), and there are ℵ_{m+1} of them. A triple
  stable for all F_k is stable for U^+_m. So I1's stabilisation stands or falls with (U1).
  - **Corollary 8.11 (non-specialness) [PROVED modulo LIT-ρ; Referee 4].** In V[G_P], for any GCH ground V in
    which [F] 5.1, 5.5 and 5.6 hold, there is no f: λ → ω_{m+1} that is injective on <_{m+1}-chains (m ≥ 0; for
    m = 0 see the remark on m = 0 in Lemma 8.8).
    *Proof.* Suppose p ⊩ "ḟ is such". Use triples without thresholds, and put U^+(q, y) = {k : some r ≤ q and v
    with y <_{m+1} v ≤ γ_r have r ⊩ ḟ(v) = k}. Lemma 8.8 gives (q*, y*) ≤ (p, γ_p) stable for every bit F_k. Attach
    a top v above y*, and let r ≤ q* decide ḟ(v) = k. Then k ∈ U^+(q*, y*), and (r, v) ≤ (q*, y*). By stability
    k ∈ U^+(r, v): some r_1 ≤ r and v_1 with v <_{m+1} v_1 have r_1 ⊩ ḟ(v_1) = k = ḟ(v). This contradicts injectivity
    on chains. ∎
  - *How Corollary 8.11 bears on [O3].* It answers [O3] Remark Q4.1's question in the negative: T_{m+1} is not
    ℵ_{m+1}-special. So the cheapest route to refuting (Q-lev) is closed, modulo (U1).
  - *A sharp test of (U1).* Referee 4 found the derivation correct and the conclusion believable. It sits at the
    capacity boundary: each T_{m+1}↾L^{m+1}_ζ (ζ < ω_{m+2}) is ℵ_{m+1}-special via ht_{m+1}, and wide trees need not
    be special even in ZFC (Kurepa's σℚ). For ℵ_{m+2} colours the statement is false, since v ↦ h_v(m+1) is injective on chains,
    and Lemma 8.8 correctly does not extend: a chain of length ω_{m+2} would give ρ-values ≥ ω_{m+1}. Non-specialness
    of the trees of a generic □ fits the known phenomenon that adding □ by initial segments adds Suslin-type
    trees. I know this from memory; it is not checked.
  - **(Q-lev⁺) itself [SKETCH here; written out and upgraded in §8.13].** Run §8.8 with no R, with the tasks (m, k) for k < ω_{m+1} (they lie in M′_ν for
    ν ∈ B_m), and with stability of the F_k at t*_m. The steps are §8.8's "large-min-C cofinal", capture, (U3) and
    the star, word for word with "k ∈ U^+_m(t*_m)" in place of "k ∈ V^m(β)". They give, for every c: λ → ω_{m+1}
    in L[K][G_P], a vertex α with ℵ_{m+1} level-(m+1) H-neighbours of colour c(α). Then χ(H_{m+1}) = ℵ_{m+2}, and by
    Theorem B (level-(m+1) edges have ρ < ω_{m+1}) χ(A(ℵ_ω, ω_{m+2})) ≥ ℵ_{m+2} in L[K][G_P], hence in L[K]
    ([F] Lemma 5.2). This contradicts nothing known (Referee 4). I have checked it only at the level of the step list.
    It is not in my brief, and it is left to p1175opp.

### 8.12 Referee record (phase 3)

**Referee 4** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 14:40–14:51 CET). It was given §§2,
8.1–8.2 and 8.6–8.11, with all the cited sources ([LABEL] §§3–4, [NOTK] §8, [ALIGN] §1, [F] §§2, 4, 5, 9.3, [O2] O5
and O8.4, [U] Def 1.1 and Prop 9.1, GLOBAL §§2–7, [D] 5.6, FABLE10). It was told that (U1) is the weakest step, and
asked to find a fatal flaw. **No fatal flaw found.**
1. Lemma 8.8 and Corollary 8.8′ (U1): HOLDS.
   - Step (C) is a direct walk computation, and F1_m's bound λ < ω_{m+1} is never used.
   - The top is legal, stability is hereditary, and the staircase bounds hold.
   - U_m = ⋃_β V^m(β) is correct.
2. Corollary 8.11: the derivation is correct and the conclusion is believable. It sits at the capacity boundary, and
   no ZFC specialness argument applies (Kurepa's σℚ). Fix: state Lemma 8.8 over any GCH ground, and cite [F] 9.3
   for m = 0. Applied.
3. Lemma 8.8.0: HOLDS. Nit: [F] 5.2 does not cover H(λ); use (c) and Lemma 2.1. Applied.
4. Legitimacy of the free coordinate (Lemma 8.3, Lemma 2.1): HOLDS.
5. Choice of θ*_m: HOLDS. θ*_m enters only the R-part; the heights stay χ(i).
6. (U2): HOLDS. This covers the large-min-C cofinality, the domain step (α ∉ dom s), membership in M′, lev = m + 1
   and the windows. Nit: ρ = 0 in attach and raise is [F] 5.5, not ALIGN F3. Applied.
7. (U3): HOLDS.
8. Lemma 8.9 (a)–(d): HOLD. The [O3] game variants in (a) were not checked.
9. Proposition 8.10 (i)–(v): HOLD. Fixes: (SC1), not (SC3); name (E5)(i) over W_η[P^η × R^η]. Applied.
   - (T^χ) was too pessimistic. GLOBAL (E4) makes B(ν) σ-strategically closed.
   - GLOBAL (E1) says that the killer's subgraphs on < σ vertices are countably chromatic. So the [Elc26] killer of
     ℵ_{m+1} serves as Z_m in every design.
   - Rewritten accordingly. I checked both statements in the current GLOBAL.md §4, which was updated during this
     phase.
10. Precision fixes:
    - the reason for A ∈ M′^{(m+1)} in §8.6;
    - the stale "Unchecked" and §8.0 wording;
    - in §8.11, the consequence χ(A(ℵ_ω, ω_{m+2})) ≥ ℵ_{m+2} of (Q-lev⁺) is now stated.

    All applied.

**Overall verdict:** Theorem 8.6 can be labelled PROVED, modulo LIT-ρ, SCP_ω ([LABEL] 3.1), LIT-LHR, [O2] O8.4 and
the refereed [F] 5.1–5.6 and Lemma 8.1. Upgraded.

### 8.13 Phase 4: (Q-lev⁺), the capacity of block m raised to ℵ_{m+1} colours

*Written 1 Jan 2027 from 14:58 CET, at the coordinator's request (FABLE10 I1, taken off p1175opp's list).
H_{m+1} denotes the set of level-(m+1) H-edges. All notation is that of §8.8.*

**Theorem 8.13 ((Q-lev⁺)) [PROVED modulo LIT-ρ, SCP_ω ([LABEL] 3.1), LIT-LHR and the refereed [F] 5.1–5.6; Referee 5].**
In L[K][G_P], let m ≥ 1 and c: λ → ω_{m+1}. Then there is α < λ with ℵ_{m+1} vertices x < α such that
{x, α} ∈ H, lev(x, α) = m + 1 and c(x) = c(α). Hence χ(H_{m+1}) = ℵ_{m+2}. The same holds in
L[K][G_P × G_R], with the same proof carrying R-parts, and there the arms lie in T^H_α.

*Proof.* Let p ⊩ "ċ: λ → ω_{m+1}", with ċ a P-name. Work in L[K].
- **Stabilisation.** For a level-m triple t = (q, y, g) let U^+(t) be the set of k < ω_{m+1} such that some r ≤ q
  and some v with y <_{m+1} v ≤ γ_r have min C^{(i)}_{h_v(i)} > g(i) for all i ∈ I_m and r ⊩ ċ(v) = k.
  - U^+ is monotone, by the monotonicity argument of Corollary 8.8′ (transitivity of ≤_{m+1}, g′ ≥ g).
  - For k < ω_{m+1} let F_k(t) = {0} if k ∈ U^+(t), and F_k(t) = ∅ otherwise. Each F_k is monotone, with values in
    P(ω_m), and there are ℵ_{m+1} of them.
  - Lemma 8.8, with t_0 = (p, γ_p, 0), gives t* = (q*, y*, g*) ≤_m t_0 with y* = γ_{q*}, stable for every F_k.
    Since U^+(t) = {k : F_k(t) ≠ ∅}, t* is stable for U^+. Put U* = U^+(t*) ⊆ ω_{m+1}.
  - Extend g* by 0 to all i ≥ 1, and call the result g.
- **Setting up.**
  - Let ◁ be a well-order of H(ℵ_{ω+2})^{L[K]}, and x = (P, ċ, p, t*, U*, ◁).
  - Apply SCP_ω to x and g, getting M′_ν, t_ζ and χ.
  - Let X = {(m, k) : k < ω_{m+1}} ∪ ∏_{i≥1} ω_{i+1}, with e′_ξ and the block pairing as in [LABEL] 4.4. For
    ν ∈ B_m, (m, k) ∈ M′_ν, since ω_{m+1} ⊆ M′_ν and M′_ν = M_ν[K] with M_ν ≺ L_θ (§8.8).
- **Fusion** ([LABEL] 4.4 with one level).
  - *p_0.* Attach ([F] 5.5(a)) to q* at y*, getting a top w_0 with ρ(y*, w_0) = 0. p_0 is definable from x, so
    p_0 ∈ M′^{(1)}.
  - *Stage ν ∈ B_n* (p = p_ν, w = w_ν). There are three kinds of task.
    - *Colour task (m, k) with n = m and k ∈ U*.* First, y* <_{m+1} w: ρ(y*, w) ≤ max(ρ(y*, w_0), ρ(w_0, w)) =
      ρ(w_0, w) < ω_{m+1}, by LIT-ρ (b) and [LABEL] 4.3(b) for ν ∈ B_m. Let A be the set of h_v↾I_m for which some
      r ≤ p and v with w <_{m+1} v ≤ γ_r have r ⊩ ċ(v) = k. Then A ∈ M′^{(m+1)}, by definability from p, w, ċ and k.
      - *A is large-min-C cofinal on I_m.* Given f, raise ([F] 5.5(b)) to q ≤ p with top z′, ρ(w, z′) = 0 and
        h_{z′}(i) > f(i) for all i ≥ 1. Put g′ = max(g*, f) on I_m. Then (q, z′, g′) ≤_m t*: q ≤ p ≤ p_0 ≤ q*;
        ρ(y*, z′) ≤ max(ρ(y*, w), 0) < ω_{m+1}; and g′ ≥ g*.
      - So F_k(q, z′, g′) = F_k(t*) = {0}, i.e. k ∈ U^+(q, z′, g′). So some r ≤ q and v with z′ <_{m+1} v ≤ γ_r
        have min C^{(i)}_{h_v(i)} > g′(i) ≥ f(i) on I_m and r ⊩ ċ(v) = k. Then w <_{m+1} v, and
        h_v(i) > h_{z′}(i) > f(i) for i ≥ m + 1.
      - By SCP_ω (e), take the least ζ ∈ B_m ∖ {0} with t_ζ ∈ A. Take ◁-least r, x_ν ∈ M′^{(m+1)} with
        h_{x_ν}↾I_m = t_ζ, w <_{m+1} x_ν ≤ γ_r, r ≤ p and r ⊩ ċ(x_ν) = k. Attach at x_ν, getting p_{ν+1} ≤ r with top
        w_{ν+1} and ρ(x_ν, w_{ν+1}) = 0. Then w < x_ν < w_{ν+1}, and ρ(w, w_{ν+1}) < ω_{m+1}.
    - *Function task f:* raise ([F] 5.5(b)).
    - *Any other task:* attach.

    In all cases p_{ν+1} ∈ M′^{(b(ν)+1)}, by ◁-leastness and elementarity.
  - *Limits λ′ < ℵ_ω:* [LABEL] 4.3(ii). Membership in M′^{(b(λ′)+1)} follows by [LABEL] 4.4's regularity
    argument, verbatim. Captures happen only in B_m, so for λ′ < ω_m no t_ζ is used at all.
  - *Top:* α = sup_ν w_ν with C_α = {w_ν : ν < ℵ_ω}, and the condition r, as in [LABEL] 4.3.
- **Verification.**
  - h_α(i) = χ(i) for every i ≥ 1, by [LABEL] 4.4 ("Heights"), verbatim.
  - *α lies in the stable cone:*
    - r ≤ p_0 ≤ q*;
    - ρ(y*, α) ≤ max(ρ(y*, w_0), ρ(w_0, α)) = 0, because w_0 = min C_α;
    - min C^{(i)}_{h_α(i)} = min C^{(i)}_{χ(i)} > g(i) = g*(i) on I_m, by SCP_ω (b).
  - Let r′ ≤ r decide ċ(α) = κ < ω_{m+1}. Then (r′, α) witnesses κ ∈ U^+(r′, y*, g*) ⊆ U^+(t*) = U*, since
    (r′, y*, g*) ≤_m t*.
  - By (U3) (§8.8, verbatim with the pair (m, κ)), the task (m, κ) is the task of ℵ_{m+1} stages ν ∈ B_m. Each
    gave x_ν ∈ (w_ν, w_{ν+1}) with r′ ≤ r ≤ p_{ν+1} ⊩ ċ(x_ν) = κ. These x_ν are pairwise distinct.
  - lev(x_ν, α) = m + 1: ρ(x_ν, α) ≥ ν + 1 ≥ ω_m by [LABEL] 4.3(d), and ρ(x_ν, α) ≤ max(0, ρ(w_{ν+1}, α)) <
    ω_{m+1} by 4.3(b).
  - {x_ν, α} ∈ H by [LABEL] 4.4 ("Edges"): every i ≥ m + 1 lies in I_m, and h_{x_ν}(i) = t_ζ(i) ∈ N^{(i)}_{χ(i)}.
  - So r′ forces the conclusion for ċ. Density below p gives it in L[K][G_P].
- **χ(H_{m+1}) = ℵ_{m+2}.**
  - "≥": an ℵ_{m+1}-colouring has a monochromatic level-(m+1) edge by the above.
  - "≤": v ↦ h_v(m+1) is proper, because a level-(m+1) edge x < α has x <_{m+1} α, hence h_x(m+1) < h_α(m+1)
    ([F] 4.1(ii); [O2] O5″).
- **With R.** Run the same construction in P × R, as in §8.8 (U2), without the domain steps and without the
  assignment at α. Lemma 8.8 is stated for P × R. Raises and attaches leave the R-part unchanged. At a capture the new
  condition carries the R-part of the witness r. R-parts are unions at limits and at the top (Lemma 8.8.0(a)). ∎

**Corollary 8.13′ (all levels at once, η-valued colours) [PROVED modulo the same inputs; Referee 5].** In L[K][G_P], and in
L[K][G_P × G_R], let c: λ → η. Then there is α < λ with the following property. Let κ = c(α) and let n_0 be least
with κ < ω_{n_0}. For every m ≥ max(1, n_0 − 1) there are ℵ_{m+1} vertices x < α with {x, α} ∈ H,
lev(x, α) = m + 1 and c(x) = κ.

*Proof.* Combine Theorem 8.13 with the staircase of Corollary 8.8′.
- *Staircase.* Start at level 1 from (p, γ_p, 0); read y*_0 as γ_p. At each level m ≥ 1 apply Lemma 8.8 to
  t_0 = the previous stable triple (restricted to I_m) and the ℵ_{m+1} bit maps F^m_k (k < ω_{m+1}), where F^m_k is F_k of Theorem 8.13 at
  level m. This gives t*_m = (q*_m, y*_m, g*_m) with ρ(y*_{m−1}, y*_m) = 0, stable for U^+_m. Put
  U*_m = U^+_m(t*_m). Then r_ω, α_0 and g(i) = max_{1≤n<i} g*_n(i) are as in Corollary 8.8′.
- *Fusion.* Use the tasks (m, k) with m ≥ 1 and k < ω_{m+1} (the task (m, k) acts only in B_m), plus the function
  tasks. The SCP parameter x carries the t*_n, U*_n and r_ω. Build p_0 from r_ω and α_0 as in §8.8 (U2). A colour task (m, k) at ν ∈ B_m with k ∈ U*_m is the colour
  task of Theorem 8.13, with t*_m in place of t*. The required y*_m <_{m+1} w holds exactly as in [LABEL] 4.4.
- *Star.* As in [LABEL] 4.4, r ≤ q*_m, y*_m <_{m+1} α, and min C^{(i)}_{h_α(i)} > g(i) ≥ g*_m(i) on I_m, for
  every m ≥ 1. Let r′ ≤ r decide ċ(α) = κ, and let m ≥ max(1, n_0 − 1). Then κ < ω_{m+1}. The pair (r′, α)
  witnesses κ ∈ U^+_m(r′, y*_m, g*_m), so κ ∈ U*_m by stability. The rest is the verification of Theorem 8.13 at
  level m. ∎

*Remarks.*
- *Where the capacity comes from.* Block m has ℵ_{m+1} stages and models of size ℵ_{m+1}, so ℵ_{m+1} colour tasks
  were always affordable. LABEL's restriction to colours < ω_m came only from CS_m ("a subset of ω_m cannot
  decrease ω_{m+1} times"). Lemma 8.8 replaces it with ℵ_{m+1} independent bits along one chain of length ω_{m+1}.
- *Sharpness.* ℵ_{m+2} colours fail, by v ↦ h_v(m+1). This is the same boundary as Corollary 8.11.
- *Consequence for [F]'s main theorem [PROVED modulo Theorem 8.13, i.e. LIT-ρ, LIT-LHR, SCP_ω ([LABEL] 3.1 = [F]
  9.2), [LABEL] 4.3–4.4 ([F] 9.5–9.6) and Lemma 8.8; Referee 5]*. These are not all among [F] Theorem 1.1's inputs,
  which use SCP_m⁺. The literature inputs are the same (LIT-ρ, LIT-LHR).
  - H_{m+1} is exactly [F]'s H^{(m)} (Def 7.0: ω_m ≤ ρ(u, v) < ω_{m+1}, and G^{(i)}-adjacent heights for all i > m).
  - Rerun [F] §8's proof of Theorem 1.1 with ω_{m+1} colours in place of ω_m, and with Theorem 8.13 in place of
    Theorem 7.2(b). By Theorem 7.2(a) and Theorem 4.2 with i₀ = m + 1 there is Φ: H^{(m)} → A(ℵ_ω, ω_{m+2}) in
    L[K][G]. A proper colouring c: A(ℵ_ω, ω_{m+2}) → ω_{m+1} in L[K] is still proper in L[K][G] (Lemma 5.2), and
    c ∘ Φ would contradict Theorem 8.13.
  - So in L[K], ℵ_{m+2} ≤ χ(A(ℵ_ω, ω_{m+2})) ≤ ℵ_{m+3} for every m ≥ 1. The upper bound is [D, Lemma 8.5(a)] with
    2^{ℵ_{m+2}} = ℵ_{m+3}.
  - [F] Theorem 1.1 gave > ℵ_m. The new lower bound follows the pattern of [F] Theorem W in L
    (χ(A(ω_k, ω_n)) ≥ ℵ_n for k ≥ n), now at k = ω.
- *m = 0 [SKETCH].* The same proof should give χ(H_1) = ℵ_2 in L[K][G_P]. It uses Lemma 8.8 for m = 0 ([F] 9.3)
  and block-0 captures ([LABEL] 3.1 (e) for n = 0). Every block-0 arm has lev = 1, since ρ < ω_1 by [LABEL]
  4.3(b). TOWER's base-1 tower (§8.15) has no block-0 captures.
- *Notation.* Here H_{m+1} is the set of H-edges of level exactly m + 1. In [F], H_i means the edges with ρ < ω_i.
  The clash is harmless: the chromatic numbers agree, since H_{m+1} = [F]'s H^{(m)}.

### 8.14 What (Q-lev⁺) gives the reply layer (RL^π)

(RL^π) ([O3] F1) says: for the fixed rows of Theorem 8.6 (Φ^π), every assignment a ↦ (k_a, u_a) in
V* = L[K][G_P × G_R] has a targeted match. [O3] F takes the targets T^H_a; Lemma 8.9 (c) certifies stars for T^π_a.
The mechanism at issue is [O3] Q4's form of FABLE9 B1:
- fix in advance sets T_j ⊆ η × η (j ≥ 1) with |T_j| = ℵ_j, and a countable F;
- at level j + 1, colour v by c_j(v) = (k_v, u_v↾T_j, u_v↾F), for v with T_j ∪ F ⊆ D_v;
- a targeted arm x < α with c_j(x) = c_j(α) and J_xα ⊆ T_j ∪ F is a match.

Write H^π_{m+1} for the level-(m+1) edges of H^π.

**Proposition 8.14 [(a)–(c) PROVED from Theorems 8.6, 8.13, Corollary 8.13′, Lemma 8.9 and [O3] Q4, except the
bullets marked HEURISTIC; (d) is a summary; Referee 5].**
- **(a) The count half of Q4 closes at one sub-level, for rows with literal (SL_I).**
  - For fixed k < ω_{j+1}, c_j takes ℵ1^{ℵ_j}·ℵ1^{ℵ0} = ℵ_{j+1} values (GCH). Code c_j(v) as an ordinal so that
    k_v < ω_{j+1} gives a code < ω_{j+1}; for instance use Gödel pairing of k_v with an injective code of the rest.
    Let c(v) be the code of c_{j(v)}(v), where j(v) ≥ 1 is least with k_v < ω_{j(v)+1} and j(v) + 1 ∈ I, for the
    infinite set I of levels on which (SL_I) holds (or assume I ⊇ [2, ω)). Still k_v < ω_{j(v)+1}, so the code of
    v is < ω_{j(v)+1}, and the rest reads as written with j = j(v). Equal codes give equal
    k, hence equal j(v), hence equal c_j.
  - Fix β_0 < λ with T_j ∪ F ⊆ D_v for all j and all v ≥ β_0 (the T_j have size < λ). Give the v < β_0 pairwise
    distinct codes of a separate form (Gödel pairs (e(v), 1) with e: β_0 → η injective, the regular codes being
    pairs (k, 2 + ·)). Then any vertex with the same code as another is ≥ β_0.
  - Apply Corollary 8.13′ to c. At the top α, with j = j(α), the code is < ω_{j+1}, so n_0 − 1 ≤ j, and we may take
    m = j. This gives ℵ_{j+1} level-(j+1) H-arms x with c(x) = c(α). Then k_x = k_α, so j(x) = j, and u_x, u_α agree
    on T_j ∪ F.
  - Under literal (SL_I) at level j + 1, these arms have windows ≤ ℵ_j = |T_j|. So B1 needs only one sub-level, as
    far as the count goes. What remains is concentration, J_xα ⊆ T_j ∪ F ([O3] Q1/Q2/Q6).
  - [O3] Q4's coding defence through h_v(j), or through any other ℵ_{j+1}-valued function of the vertex, pushes the
    arms only to level j + 1. It cannot push them to j + 2, because (Q-lev) holds at every level ≥ 2. Its clause
    "level ≥ ℓ + 2 if (Q-lev) fails at ℓ + 1" is void. Remark Q4.1's specialness route is closed as well
    (Corollary 8.11, and also Theorem 8.13).
- **(b) The π-coding barrier: for the rows of Theorem 8.6, (Q-lev⁺) does not close the count.**
  - The π-rows bound windows by ℵ_j at level j + 1 only on H^π-edges, i.e. when {π_j(x), π_j(α)} ∈ G^{(j)} (Lemma 8.9
    (b)). If π_j(x) = π_j(α), then E^j_x = E^j_α, and the only bound is ℵ_{j+1} (Lemma 8.9 (d)).
  - Opponent's defence:
    - choose pairwise disjoint T′_j ⊆ T_j with |T′_j| = ℵ_j (possible: remove ⋃_{j′<j} T′_{j′}, of size ≤ ℵ_{j−1});
    - play u_v↾T′_j := ι_j(π_j(v)) whenever T′_j ⊆ D_v, with ι_j: ω_{j+1} → ω1^{T′_j} injective (GCH), and anything
      elsewhere.

    This is a legitimate assignment, since (RL^π) quantifies over all assignments in V* and π ∈ V*.
  - Then c_j(x) = c_j(α) gives π_j(x) = π_j(α). So no B1-monochromatic pair at level j + 1 is an H^π-edge:
    - with targets T^π it is not targeted;
    - with targets T^H it is targeted, but its window is bounded only by ℵ_{j+1} > |T_j|, so J_xα ⊆ T_j ∪ F is not
      certified.
  - So on the π-rows, B1 with fixed T_j is back in [O3] Q4's situation. The certified stars (Theorem 8.6) are for
    ℵ_j-valued colours, which forces |T_j| ≤ ℵ_{j−1}. But the H^π-windows at level j + 1 have size up to ℵ_j, so
    they would have to be ≤ ℵ_{j−1}: Q4's "two levels below". The reason now is structural: (c) shows that it
    holds for any free coordinate with values in ω_{j+1} and a loopless adjacency graph.
  - *Scope.* Like [O3] Q4, this blocks the certification by the mechanism for sets fixed in advance. It does not show
    that the windows are actually large. It does not reach a map α ↦ T_α, nor
    a T chosen after σ (I1). It does not defeat Row: the coding uses up T′_j, and Opponent must still avoid every
    other match.
- **(c) The two chromatic numbers.** In V*, for every m ≥ 1:
  - χ(H_{m+1}) = ℵ_{m+2}, by Theorem 8.13;
  - χ(H^π_{m+1}) = ℵ_{m+1}. "≥": apply Lemma 8.9 (c) to a labelling into ω_m, so that n_0 ≤ m; it gives a
    same-label H^π-edge of level m + 1. "≤": v ↦ π_m(v) is proper on H^π_{m+1}, since G^{(m)} is loopless.

  So the part of H_{m+1} on which the π-rows control windows has chromatic number one cardinal lower, and (b)
  exploits exactly this.
  - [HEURISTIC] An escape inside this design would need Lemma 8.7 with more than ℵ_{m+1} colours. That needs
    χ(Z_m) > ℵ_{m+1}, hence ≥ ℵ_{m+2} free values, and ℵ_{m+2} sets V^m(β) stabilised at level m. This is beyond
    Lemma 8.8's capacity (Remarks on Lemma 8.8). Also, with ℵ_{m+2} free values the window bound S_{xα} ⊆
    max(β, θ*) + 1 would itself become ℵ_{m+1} (Referee 5).
  - Raising the free coordinate to level m + 1 moves the captures to block m + 1. Then the arms have level ≥ m + 2
    ([LABEL] 4.3 (d)), and the ratio between colours and windows is unchanged, as FABLE10 remarks. [HEURISTIC: I
    have no proof that no other design escapes.]
- **(d) What (RL^π) still needs, given Theorems 8.6, 8.13 and Corollary 8.13′.** One of:
  - (i) window control at level j + 1 that an ℵ_{j+1}-valued reply cannot code. By (c) it cannot come from a free
    coordinate at level j with ≤ ℵ_{j+1} values. Rows with literal (SL_I) ([O2] O6, (Q-AD)) would do, and then (a)
    gives the count.
  - (ii) T depending on the top (α ↦ T_α) or chosen after σ, which escapes (b). Then the open part is concentration:
    the arms' windows must lie in T_α ∪ F ([O3] Q1/Q2/Q6, F2–F5).
  - (iii) an argument that does not go through monochromatic captures of a colour fixed before the fusion, as in
    [O3] F5's nested target.

  This is stated here only; nothing is sent to p1175reply.

### 8.15 (T0) and design 𝔻4 (TOWER.md); the placement of R^η re-checked

*Source: [TOWER] = ../../p1175h/notes/TOWER.md (refereed there, R1). I record the check here and do not edit p1175glob or
p1175free.*

**Proposition 8.15 ((T0) in 𝔻4, at η = ℵ_ω) [PROVED modulo [TOWER] Thm 4.3, Lemmas 2.1, 2.4, 3.1–3.2, 4.1, 5.1, Cors
3.3, 4.4 (proof), 5.2, Thm 5.3 and its hypotheses; GLOBAL (E1); [LIT-IT]; [G] Lemmas 5.1–5.2; §8.10(i); Lemma
8.8.0(c); LIT-ρ and LIT-LHR through Theorems 8.6 and 8.13; Referee 5].** Let W_η be the model of 𝔻4 just before X_{η⁺} = P^η, with η = ℵ_ω.
- **(a) SCP.** [TOWER] Lemma 5.1 and Theorem 4.3, with δ = ω and base j_0 = 1 (|ω| ≤ ℵ_1), give SCP_ω with base 1
  in W_η. Compared with [LABEL] Lemma 3.1:
  - (a)–(c) agree:
    - B_pre = [0, ω_1) has models of size ℵ_1 containing ω_1, as [LABEL]'s B_0;
    - I_pre = J = {i ≥ 1} = [LABEL]'s I_0;
    - the M′^{(j)} (j ≥ 1) are elementary, and M′_ν = M_ν[Ġ] with M_ν ≺ H(Θ), so the triples of §8.8 lie in M′_ν.
  - (d) and (e) are given only for blocks n ∈ J = [1, ω). There are no captures in B_pre, and no (d) for
    λ < ω_1.
- **(b) That suffices for Theorems 8.6 and 8.13 (m ≥ 1).**
  - Both use captures only in the blocks B_m with m ≥ 1. Theorem 8.6's star uses m ≥ max(1, n_0), so colours
    < ω are handled at m = 1.
  - Drop [LABEL]'s level-0 colour tasks and the level-0 step of the staircase: start Corollary 8.8′ at level 1 from
    (p, γ_p, 0).
  - Then no t_ζ is used in B_pre, so p_λ ∈ M′^{(1)} for λ < ω_1 follows from (a) alone (definability from
    ⟨M′_η : η ≤ λ⟩ and x). The heights h_α(1) = χ(1) come from function tasks, which need only (a).
  - For limits in B_n (n ≥ 1), [LABEL] 4.4's regularity argument uses (d) for n ∈ J. Nothing else in §8.8
    mentions the capture model.
- **(c) The other inputs of [LABEL] 4.4 and §8.8, in W_η.**
  - GCH and cardinals: [TOWER] Lemma 4.1(d), 2.4.
  - P = P^η over W_η, with [F] 5.1–5.6 (over any GCH ground) and LIT-ρ.
  - The G^{(i)} and hypothesis (A) for H: LIT-LHR in W_η for the generic ⊑-coherent C⃗^{(i)} ([TOWER] Cor 4.4,
    proof).
  - The row lemmas ([G] Lemma 8.1, [U] Prop 9.1) use only □ (from P^η) and hypothesis (A) for H, which comes from
    LIT-LHR as in [COF] 10.6 (Lemma 6.1's proof) with (G1). ([F] 7.2(a) and [F] Lemma 9.1 are stated in L[K],
    through [F] 6.3, so they are not the citation for W_η; [ADG] BOUND 9.6 F7.)
  - Each M_ν of [TOWER] Theorem 4.3's proof is a Skolem hull, or a union of a chain of them, so M_ν ≺ H(Θ)^V. Hence
    M′_ν = M_ν[G] contains the value of every name in M_ν, in particular of the canonical names of the ordinal
    tuples (m, k, β) and (m, k) for ν ∈ B_m (ω_{m+1} ⊆ M_ν). This is all §8.8 needs. (That M′_ν itself is
    elementary is not claimed: [TOWER] proves genericity only for the M^{(j)}.)
  - (T^χ): the [Elc26] killer of ℵ_{m+1} from F_{ℵ_{m+1}} ([TOWER] Cor 3.3; GLOBAL (E1) for its countably chromatic
    initial segments). It survives to W_η by (SC1) and [G] Lemma 5.1. Use it as Z_m, in place of G^{(m)} and O8.4.
  - So (T0) holds in W_η of 𝔻4 at η = ℵ_ω. At other non-fixed-point η the same check would need a [COF]-style
    version of §8.8 (blocks indexed by J, base j_0), which I have not written.
- **(d) Placement of R^η in 𝔻4.** In 𝔻4 every Q(σ) is forced first (in 𝒬). The level at η⁺ is
  F_{η⁺} = X_{η⁺} ∗ C(η⁺) ∗ A(η⁺) ∗ P_Λ^η. Put R^η into its first factor:

    F_{η⁺} = (P^η × R^η) ∗ C(η⁺) ∗ A(η⁺) ∗ P_Λ^η, with R^η computed in W_η.

  §8.10's "before Q(η⁺) ∗ A(η⁺)" now reads "after Q(η⁺) (in 𝒬) and before C(η⁺) ∗ A(η⁺)". The checks:
  - *Commuting with P^η:* §8.10(i), verbatim.
  - *[TOWER] Lemma 3.2 at σ = η⁺.* A(η⁺) needs (H1) χ(H_{η⁺}) = η⁺⁺ and (H2) ω-colourable small parts. Between
    Q(η⁺) and A(η⁺) there are now the rest of 𝒬, the levels < η⁺, and (X_σ × R^η) ∗ C(σ). By [TOWER] Lemma 2.1(a)
    the last has dense size ≤ σ = η⁺, since |R^η| = λ = η⁺ under GCH. So Lemma 3.2's proof applies word for word,
    with T1 at κ = σ, and (H1), (H2) hold at A(η⁺).
  - *[TOWER] Cor 3.3 at ν = η⁺.* Build(η) = P_Λ^η still comes directly after A(η⁺) ([ELC] (D1), builder half), so
    [TOWER] Lemma 3.1(ii), (iii) give Prep(η⁺), and B(η⁺) builds the killer of η⁺⁺ as before.
  - *Lemma 2.4 and the level-iteration profile (LI1) for larger η′.* X_{η⁺} × R^η is (η + 1)-strategically closed
    (Lemma 8.8.0(c) over W_η), with dense size ≤ η⁺ = ℵ_{ω+1}. That is (LI1) for the coordinate i = ω of a level
    iteration for δ′ > ω (for example η′ = ℵ_{ω·2}). So [TOWER] Theorem 4.3 still applies at every larger
    non-fixed point, and cardinals and GCH are preserved.
  - *Scheduling.* R^η adds subsets of η⁺ only, and it precedes P_Λ^η, as (SC1) requires. It adds no subset of any
    τ ≤ η, so the earlier killers survive. It lies between no [Elc26] preparation and its builder: Prep(η⁺) is
    forced by A(η⁺) ∗ P_Λ^η, after R^η.
  - *Label layer first.* P^η × R^η precedes C(η⁺) ∗ A(η⁺) ∗ P_Λ^η, which is η⁺-strategically closed. So a Row
    winning strategy in W_η[P^η × R^η] survives to W_η⁺ ([G] Lemma 5.2), and [TOWER] Cor 5.2's label layer survives
    R^η by the same play argument.
  - *Conclusion.* The placement works in 𝔻4. [TOWER]'s LH^rep(η) is defined for [COF]'s rows. So at η = ℵ_ω
    Theorem 5.3 is to be read with "Row wins 𝔊^{T,W}_η in W_η[P^η × R^η]" in its place. That statement follows
    from (RL^π) in W_η[P^η × R^η], by Lemma 8.9(a) and [U] Cor 8.3; it is not literally (RL^π).
- **(e) What this gives.** In W_η[P^η × R^η] of 𝔻4 (η = ℵ_ω), Theorem 8.6 holds: Row wins 𝔖^{0,T} with the π-rows,
  commitments and no faults (Lemma 8.9). Theorem 8.13 holds in W_η[P^η] and W_η[P^η × R^η] for m ≥ 1. From
  Theorem 8.6 and Lemma 8.3, over W_η[P^η] Opponent has no winning strategy in 𝔖^{0,T} (a descent statement; see
  §8.16). What remains for ℵ_{ω+1} in 𝔻4 is
  (RL^π) there.

### 8.16 Audit points (p1175audit/AUDIT.md, relayed by the coordinator at about 15:10 CET)

- **8.13 at m = 0 in 𝔻4 [agreed; WORDING].** [TOWER] Theorem 4.3 with base j_0 has captures only in the blocks
  B_n with n ∈ J. So in W_η[P^η] of 𝔻4, Theorem 8.13 and Corollary 8.13′ hold for m ≥ 1 only. The m = 0 remark
  (χ(H_1) = ℵ_2) is a SKETCH in L[K] only, where [LABEL] 3.1 (e) has block-0 captures. Nothing in §§8.6–8.15 uses
  m = 0:
  - Theorem 8.6's star uses m ≥ max(1, n_0);
  - Corollary 8.13′ uses m ≥ max(1, n_0 − 1);
  - Proposition 8.14 uses j ≥ 1.

  If a reply-layer argument needs level 0, use [COF] 10.6's base-j_0 bookkeeping instead.
- **η-independence.** §§8.9, 8.13 and 8.14 are written only at η = ℵ_ω. What carries over to a non-fixed-point
  η = ℵ_δ with base j_0, J and J* as in [TOWER] 4.0 and [FREE] (= ../../p1175h/notes/FREE.md, read only; [COF] = ../../p1175h/notes/COF.md):
  - *Lemma 8.8* is η-independent. [FREE] §5.1 re-checks it at ℵ_δ for every m ∈ J, with [COF] Lemma 5.4 in place
    of [F] 5.1–5.6.
  - *Theorem 8.13 at ℵ_δ [SKETCH].*
    - Statement: for every m ∈ J, χ(H_{m+1}) = ℵ_{m+2} in W[G_{P^η}], for W satisfying SCP_δ with base j_0.
    - Proof: [COF] 10.6's fusion in place of [LABEL] 4.4, with the one stabilisation of Lemma 8.8 at ℵ_δ and
      colour tasks (m, k), k < ω_{m+1}, in B_m.
    - The level computation is unchanged: captures in B_m = [ω_m, ω_{m+1}) give ρ ∈ [ω_m, ω_{m+1}), hence
      lev = m + 1. This works for limit m ∈ J too, since ω_{m+1} is regular.
    - Upper bound: v ↦ h_v(m+1) is proper on H_{m+1}, as at ℵ_ω.
    - Not written: [COF] 10.6's "Heights" and regularity arguments with the extra tasks. These are verbatim at ℵ_ω.
  - *Corollary 8.13′ at ℵ_δ [SKETCH].* The levels run through m ∈ J, and the staircase is [FREE] §5.2's. The
    consequence for [F] needs a Theorem B at ℵ_δ ([COF]), and I have not checked its form.
  - *Lemma 8.9 at ℵ_δ.*
    - (c) is [FREE] Theorem F.4, which passed Referee F1.
    - (b) is [FREE] Lemma F.1's window bound.
    - (a), the commitments via [U] Prop 9.1, is not written at ℵ_δ [SKETCH]. Its proof uses only Theorem B's block
      structure, which [FREE] F.1 reproduces at ℵ_δ.
  - *Proposition 8.14 at ℵ_δ.* The structure is cardinal-free, with j ∈ J* in place of j ≥ 1:
    - (b) and the "≤" half of (c) need only |ω1^{T_j}| = ℵ_{j+1} (GCH) and π_j < ω_{j+1};
    - the "≥" half of (c) is [FREE] F.4;
    - (a) needs Corollary 8.13′ at ℵ_δ (SKETCH).

    At cf η > ω the reply layer itself may behave differently ([COF] (Q-C2)). I have not examined that.
- **(W) for the π-rows.** Lemma 8.9 (a) gives the commitments for the π-rows directly, by [U] Prop 9.1 (PROVED at
  ℵ_ω). For these rows, this supersedes [O3] F1's "(W) SKETCH" (the [R] Lemma 2.2 count). So at ℵ_ω the gap from
  𝔖^{0,T} to 𝔊^{T,W} for the π-rows is exactly (RL^π). I leave [O3] unedited.
- **Descent versus design (audit (a)).** §8.15(e)'s sentence "over W_η[P^η] Opponent has no winning strategy in
  𝔖^{0,T}" is a descent result, by Lemma 8.3. On its own it does not give the statement in W_η⁺. The
  design-relevant statement is the Row win in W_η[P^η × R^η] (R^η placed as in §8.15(d)). It survives to W_η⁺ by
  [G] Lemma 5.2, because C(η⁺) ∗ A(η⁺) is η⁺-strategically closed.

### 8.17 Late free value: the down-neighbour chromatic choice and (Club-χ) (FABLE11 I1; requested about 15:20 CET)

*Source: p1175ideas/IDEAS-FABLE11.md, I1. [FREE] Lemma F.2 is the model for Lemma 8.17A. C⃗^{(m)} is the generic
⊑-coherent C-sequence on ω_{m+1}, with C_{α+1} = {α}. G^{(m)} is its LHR graph, and N^{(m)}_γ is the set of G^{(m)}-neighbours of γ
below γ.*

**Lemma 8.17 (down-neighbour chromatic choice) [PROVED; ZFC; Referee 6].** Let G be a graph on a set Z of ordinals, μ a
cardinal, and V: Z → P(μ). Put

  S = {θ ∈ Z : V(θ) ⊄ ⋃{V(β) : β ∈ N_G(θ) ∩ θ}}.

Then b(θ) = min(V(θ) ∖ ⋃{V(β) : β ∈ N_G(θ) ∩ θ}) is a proper colouring of G↾S into μ. So χ(G↾S) ≤ μ.
Consequently, if D ⊆ Z and χ(G↾D) > μ, then some θ ∈ D has

  V(θ) ⊆ ⋃{V(β) : β ∈ N_G(θ) ∩ θ ∩ D}.

*Proof.* b is defined on S, since the set it minimises is non-empty there. Let d < e in S be adjacent, and suppose
b(d) = b(e) = κ. Then κ ∈ V(d), and d ∈ N_G(e) ∩ e, so κ ∈ ⋃{V(β) : β ∈ N_G(e) ∩ e}. This contradicts the choice of
b(e). For the consequence, apply the first part to G↾D and V↾D. If every θ ∈ D failed the inclusion, then the set
S of G↾D would be all of D, and χ(G↾D) ≤ μ. ∎

(Lemma 8.7 is the same argument with all neighbours. Only the smaller neighbour is needed.)

**Lemma 8.17A ((Club-χ)) [PROVED from SCP alone; GCH not used; Referee 6].** Let W ⊨ ZFC satisfy one of:
- (i) SCP_δ with base j_0 for the C⃗^{(i)} (i ∈ J), i.e. (a)–(e) of [TOWER] Theorem 4.3;
- (ii) SCP_ω of [LABEL] Lemma 3.1. Here δ = ω, and captures exist in every block n ≥ 0, at stages ζ ≠ 0.

In both cases C^{(i)}_{α+1} = {α} for all i ([F] §2).

Let m = n + 1, where n is a block with captures: n ∈ J in case (i), any n ≥ 0 in case (ii). Then for every
D ⊆ ω_{m+1} in W that contains a club, χ^W(G^{(m)}↾D) > ℵ_m.

*Proof.* We may assume D is a club, since χ is monotone under subgraphs. Let c: D → ω_m be in W; we find a
monochromatic G^{(m)}-edge inside D. Write C = C⃗^{(m)} and S_k = c⁻¹(k) ⊆ D.
- *Thin colours.* Call k thin if some f_k < ω_{m+1} is such that no β ∈ S_k has β ≥ f_k and min C_β > f_k. There
  are ≤ ℵ_m thin colours, and ω_{m+1} is regular. So f* = sup{f_k : k thin} < ω_{m+1}.
- *The top.* Apply SCP to x = c (D = dom c is definable from c) and to g with g(m) = f* and g(i) = 0 for i ≠ m
  (m ∈ J in case (i), since n ∈ J). Let χ(m) = sup(M′^{(m)} ∩ ω_{m+1}).
  - *χ(m) < ω_{m+1}.* M′^{(m)} = ⋃_{ν<ω_m} M′_ν, and each M′_ν with ν < ω_m has size ≤ ℵ_m by (a).
  - *χ(m) ∈ D.* By (a), M′^{(m)} ≺ H(Θ)^W, and D ∈ M′^{(m)}. For γ ∈ M′^{(m)} ∩ ω_{m+1}, both γ + 1 and
    min(D ∖ (γ + 1)) lie in M′^{(m)} ∩ ω_{m+1}. So D ∩ χ(m) is unbounded in χ(m), and χ(m) is a limit below ω_{m+1}.
    D is closed, so χ(m) ∈ D.
  - By (b), min C_{χ(m)} > g(m) = f*, hence χ(m) > f*.
  - Let k = c(χ(m)). Then k is not thin: otherwise β = χ(m) ∈ S_k would have β > f* ≥ f_k and min C_β > f* ≥ f_k.
- *The set to capture.* A = {t ∈ ∏_{i∈I_n} ω_{i+1} : t(m) ∈ S_k}. Note m ∈ I_n.
  - *A is large-min-C cofinal on I_n.* Given f, take β ∈ S_k with β ≥ f(m) and min C_β > f(m), which exists since k
    is not thin. Put t(m) = β and t(i) = f(i) + 2 for the other i ∈ I_n. Then min C^{(i)}_{f(i)+2} = f(i) + 1 > f(i).
  - *A ∈ M′^{(n+1)} = M′^{(m)}.* A is definable from c, k, n and g, with I_n = {i ∈ dom g : i > n}. Here k < ω_m =
    ω_{n+1} ⊆ M′_ν for ν ∈ B_n (by (a)). Elementarity of M′^{(m)} is (a) at the index j = m (m ∈ J in case (i);
    m ≥ 1 in case (ii)).
- *Capture.* By (e) at block n, some ζ ∈ B_n has t_ζ ∈ A (ζ ≠ 0: automatic in case (i), since ω_n ≥ ω_{j_0};
  stated in case (ii)). By (c), t_ζ(m) ∈ N^{(m)}_{χ(m)}. So t_ζ(m) < χ(m) are
  G^{(m)}-adjacent, both lie in D, and both have colour k. ∎

*Where it holds.*
- In L[K] ([LABEL] 3.1): for every m ≥ 1, and every D containing a club.
- In W_η of 𝔻4 at η = ℵ_ω ([TOWER] 4.3 with j_0 = 1, J = [1, ω)): for every m ≥ 2. At ℵ_δ it holds for every
  m ∈ J*, exactly where [FREE] F.2 holds. For m = 1 in W_η, the tower gives nothing (no captures in B_pre).
- The proof does not reach stationary D that contain no club: nothing forces χ(m) ∈ D. I claim nothing there.

**Corollary 8.17B (Theorem 8.6 with a late free value) [PROVED modulo Theorem 8.6's inputs without [O2] O8.4, and
Lemma 8.17A; Referee 6].** Run
§8.8 (U2) in L[K] (case (ii); every m ≥ 1) with three changes:
- (1) the colour-task clause acts on every task (m, k, β) with m = n and k ∈ V^m(β), for all β < ω_{m+1}, not
  only β ∈ N(θ*_m);
- (2) θ*_m is removed from the SCP parameter x and from the set-up (Lemma 8.7 and O8.4 are not used). The clause
  "any other task" now reads "(m′, k, β) with m′ ≠ n or k ∉ V^m(β)";
- (3) at the top, after the whole fusion is built, fix clubs D_m ⊆ ω_{m+1} (m ≥ 1) with ⟨D_m : m ≥ 1⟩ ∈ L[K]. They
  may depend on everything in r except the R-value at α: the sequence ⟨p_ν⟩, α and s. They may not depend on
  anything decided only by extensions of r, such as κ = ċ(α), or replies that the p_ν do not decide. By Lemma 8.17A and Lemma 8.17 (with μ = ℵ_m and V = V^m), choose θ*_m ∈ D_m with
  V^m(θ*_m) ⊆ ⋃{V^m(β) : β ∈ N(θ*_m) ∩ θ*_m ∩ D_m}. Then give the top the R-part s ∪ {(α, ⟨θ*_m⟩_{m≥1})}.

Then the conclusion of Theorem 8.6 holds with, in addition, β_m ∈ D_m and β_m < θ*_m ∈ D_m.

*Proof.* θ*_m entered (U2) only through the set-up line, x, the colour-task clause, the "any other task" clause and
the top. With (1) and (2), the set-up, the invariant (J_ν),
the steps, the limits and the top's P-part are as before. The tasks (m, k, β) are in X already, and (U3) is
unchanged, since its count does not depend on which tasks act. (3) happens after the last stage. α ∉ dom s as
before, so r is a condition.
- *The star.* Let r′ ≤ r decide ċ(α) = κ, and let m ≥ max(1, n_0). As in (U2), (r′, α) witnesses
  κ ∈ V^m(θ*_m), since r′ ⊩ π_m(α) = θ*_m.
- By the choice of θ*_m there is β_m ∈ N(θ*_m) ∩ θ*_m ∩ D_m with κ ∈ V^m(β_m); take the ◁-least.
- By (U3), the task (m, κ, β_m) acts at ℵ_{m+1} stages ν ∈ B_m, by (1). Each gives x_ν with π_m(x_ν) = β_m.
- lev, *Edges* and *Windows* are verbatim, since {β_m, θ*_m} ∈ G^{(m)}. ∎

*Remarks.*
- [SKETCH; superseded: PROVED as Corollary 8.25C, through [FREE]'s fusion rather than §8.15(b)'s] In W_η of 𝔻4
  (η = ℵ_ω), Corollary 8.17B should hold for m ≥ 2 and every m ≥ max(2, n_0). This uses:
  - Lemma 8.17A (i);
  - Z_m = G^{(m)} with its LHR colourings ([FREE] Cor F.2′), in place of §8.15(c)'s killers;
  - the fusion of §8.15(b).

  It is not written out. The star needs only one level, so m = 1 can simply be dropped.
- [SKETCH; at δ = ω this is done in 8.25B (L) and 8.25C, where X uses all β ∈ C_m; other δ not written] At ℵ_δ
  (m ∈ J*) with [FREE]'s fusion, change (1) must be made to [FREE]'s task set X itself. There X is
  defined from N(θ*_m) and lies in x, so it must use all β with k ∈ V^m(β). Not written.
- What the late choice buys, according to FABLE11, is that everything below α is known before θ*_m. Once an Opponent
  strategy is fixed, that includes the arms' replies. I have checked only that the P × R-part below α is fixed before
  step (3). Whether the fusion's conditions decide the replies is for the user of the corollary (p1175reply). I
  have not checked FABLE11's I2–I4.

### 8.18 Referee record (phase 4)

**Referee 5** (blind, Claude Opus 5.5, read-only, no web; about 15:08–15:21 CET) on §§8.13–8.15. No failing step.
- Theorem 8.13: CORRECT. Nit applied: at a capture, the R-part is the witness's.
- Corollary 8.13′: CORRECT. Nits applied: y*_0 = γ_p, and the contents of x.
- Consequence for [F]: CORRECT WITH FIXES. The dependency list now names SCP_ω and [LABEL] 4.3–4.4 rather than
  "Theorem 1.1's inputs".
- Proposition 8.14:
  - (a) CORRECT WITH FIXES: j(v) + 1 ∈ I, since (SL_I) is assumed only on an infinite I. Applied.
  - (b) CORRECT. Wording applied: "T′_j ⊆ D_v", and "blocks the certification" instead of "defeats".
  - (c) CORRECT. The escape bullet is now HEURISTIC, with the referee's note on the window bound.
- Proposition 8.15:
  - (a), (b), (d), (e) CORRECT.
  - (c) fix: M′_ν is not claimed to be elementary; M_ν ≺ H(Θ)^V suffices. Applied.
  - (d) fix: [TOWER] 5.3 is read with "Row wins 𝔊^{T,W}_η in W_η[P^η × R^η]", which (RL^π) implies by Lemma 8.9(a) and
    [U] Cor 8.3. Applied.
  - The label now lists all inputs.
- The m = 0 wording and the notation clash (H_{m+1} versus [F]'s H_i) are fixed.

**Referee 6** (blind, Claude Opus 5.5, read-only, no web; about 15:24–15:35 CET) on §8.17. No failing step.
- Lemma 8.17: CORRECT. V(θ) = ∅ makes the inclusion vacuous. That cannot happen in 8.17B, where the witness puts κ
  into V^m(θ*_m).
- Lemma 8.17A: CORRECT. Nits applied: C_{α+1} = {α} at every i; I_n read from dom g; ζ ≠ 0 in case (ii). The
  range (m ≥ 1 in L[K], m ≥ 2 for TOWER with base 1) is confirmed.
- Corollary 8.17B: CORRECT WITH FIXES, all applied.
  - θ*_m also entered the "any other task" clause, which has been reworded.
  - The admissible dependence of the D_m is now stated, with ⟨D_m⟩ ∈ L[K].
  - [O2] O8.4 is no longer an input, since 8.17A with D = ω_{m+1} gives χ(G^{(m)}) > ℵ_m.
- The remarks on W_η and ℵ_δ are now labelled SKETCH.

### 8.19 Phase 5: the π-coding barrier of 8.14(b) and the choice of targets

*Written 1 Jan 2027 from about 15:45 CET, at the coordinator's request. V* is the model in which the π-rows are
played: L[K][G_P × G_R], or W_η[P^η × R^η] in 𝔻4 (§8.15). An **assignment** is a sequence ⟨(k_a, u_a) : a < λ⟩
with k_a < η and u_a: D_a → ω1. For fixed rows z, a pair b < a is **dangerous** if |J_ba| < η. A **match** of an
assignment at (b, a) means k_b = k_a and u_b↾J_ba = u_a↾J_ba.*

Two different things were called "T" in §8.14:
- the **game targets** T_a ⊆ a of Row's moves ([U] Def 1.1);
- the **coordinate sets** T_j ⊆ η × η of the B1 mechanism, which are internal to a proof of (RL^π).

§8.19.1 treats the first (constraint (i)), §8.19.2 the family to which 8.14(b) and the echo attack belong
(constraint (ii)), §8.19.3 what Row can do, and §8.19.4 the coordinator's note on [OPP4]
(p1175opp/OPP4.md).

#### 8.19.1 Targets: what transfers, and what target choice can buy

**Lemma 8.19A (fixed rows: targets and commitments reduce to assignments) [PROVED].** Work in a model M. Fix rows
z = ⟨z_a : a < λ⟩ ∈ M.
- (a) Suppose some assignment A ∈ M has no match at any dangerous pair. Let σ_A be the Opponent strategy "at step a
  play A(a)". Then no Row strategy and no single Row play in M whose row at every step is z_a wins against σ_A.
  This holds whatever the targets and commitments are, and however they depend on the history or on σ_A.
- (b) Fix 𝒲 = ⟨𝒲_b : b < λ⟩ with 𝒲_b ⊆ [D_b]^{<η} and |𝒲_b| ≤ η. Put
  T^𝒲_a = {b < a : (b, a) dangerous and J_ba ⊆ W for some W ∈ 𝒲_b}.
  Then the fixed moves (z_a, T^𝒲_a, 𝒲_a) are never faulty. They form a winning strategy for Row iff every
  assignment in M has a match at some (b, a) with b ∈ T^𝒲_a.
- (c) If fixed moves (z_a, T_a, 𝒲_a) win, then so do (z_a, T^𝒲_a, 𝒲_a).

*Proof.*
- (a) Row wins a play only at a match at a targeted dangerous pair. With rows z against σ_A, that would be a match
  of A at a dangerous pair.
- (b) No fault, by the definition of T^𝒲. Against fixed Row moves, an Opponent strategy is the same as an
  assignment: along the unique play, its moves form one, and the constant strategy σ_A realises any A.
- (c) A winning fixed sequence of moves has no faulty move. Suppose the move at a_0 were faulty. Row could then win
  only by a match at some step a < a_0. But |a_0| ≤ η, so the assignment with k injective on a_0 has no match there.
  A non-faulty move targets only dangerous pairs whose windows are committed, so T_a ∩ {dangerous} ⊆ T^𝒲_a. Matches
  are defined only at targeted dangerous pairs ([U] Def 1.1). So every match of the old moves is a match of the new
  ones. ∎

**Consequence for the π-rows [PROVED].** Lemma 8.9(a)'s 𝒲 commits the window of every H-edge. So for targets
inside the H-edges, choosing targets per top, from the history, or after reading σ gains nothing over the fixed
targets T^H. A device with targets ⊆ T^H wins against every Opponent strategy only if every assignment in V* has
an H-match: run (a) with "dangerous" replaced by "H-edge" (all H-edges are dangerous by 8.9(b)). The fixed moves
(z, T^H, 𝒲) win iff this holds, by 8.9(a) and (b). That is (RL^π) with targets T^H. Outside the H-edges, target
choice can only add dangerous pairs whose windows fit into ≤ η commitments per row, up to T^𝒲 ⊇ T^H. (Referee 7
fix.)

**Lemma 8.19B (transfer to W_η⁺) [PROVED from GLOBAL Lemma 5.2, Lemma 2.1 and 8.19A].** Let S be λ-strategically
closed in M. For instance, M = W_η[P^η × R^η] and S = C(η⁺) ∗ A(η⁺), so that M[G_S] = W_η⁺ with R^η placed as in
§8.15(d).
- On the side route of [FREE] F.8(b), M = W_η[P^η][G_R] and M[G_S] = W_η⁺[G_R]. There (a) and (b) hold in
  W_η⁺[G_R]. The rows are not in W_η⁺, so Lemma 2.1 gives only "Opponent has no winning strategy in W_η⁺", and not
  (a) or (b) in W_η⁺ itself. (Referee 7 fix.)
- (a) Every Row winning strategy in M remains winning in M[G_S] (GLOBAL Lemma 5.2). This covers fixed moves, and
  also moves that depend on the history: targets, commitments, and even rows computed at step a from the position.
  Audit item 6 excludes only rows that depend on a first-reply rule υ; a single Row strategy is fine.
- (b) In particular, "every assignment in M has a T^𝒲-match" implies the same in M[G_S], by (a) and 8.19A(b).
- (c) A σ-dependent Row argument ("for each Opponent strategy σ ∈ M there is a play beating σ") does not transfer
  by (a), since M[G_S] has new σ. It must be rerun in M[G_S], or in M[G_S][G_R] followed by Lemma 2.1 (the route
  of [FREE] F.8(b)). If the rows and the commitments are fixed and only the targets vary (with σ or with the
  history), 8.19A turns the argument into (b), which does transfer. Commitments that vary with σ are not covered.

**Verdict on constraint (i).**
- Per-top and σ-dependent **game targets** survive the transfer in the only form in which they are useful. Once
  the rows are fixed, they are dominated by the fixed targets T^𝒲, and the win of those transfers by 8.19B(b).
  They also give nothing new: they are not an escape from 8.14(b).
- The escape of 8.14(d)(ii) is the **coordinate set** T_α of B1, chosen per top (or per assignment) inside a proof
  of (RL^π). (RL^π) is a statement about all assignments in V*. Any choice made inside its proof, after the
  assignment is given, is legitimate and needs no transfer. Once (RL^π) holds in W_η[P^η × R^η], 8.19B(b) carries
  the fixed moves to W_η⁺.
- What does not transfer is rows that depend on a first-reply rule υ (audit item 6). Nothing here uses them.

#### 8.19.2 The π-reading family: 8.14(b), the echo attack, and a cheaper member

**Definition 8.19C.** A **π-reading rule at level j** is a set Y of reply coordinates (pairs (c, ξ) ∈ λ × η)
together with maps g_t: ω_{j+1} → ω1 (t ∈ Y). The Opponent plays u_v(t) = g_t(π_j(v)) for t ∈ Y ∩ D_v, and anything
elsewhere. Put Agr_g(β, θ) = {t ∈ Y : g_t(β) = g_t(θ)}.

**Lemma 8.19D (exact criterion, and three members) [PROVED].** Let (x, α) be a targeted pair with π_j(x) = β and
π_j(α) = θ. Under a π-reading rule at level j, (x, α) can be a match only if J_xα ∩ Y ⊆ Agr_g(β, θ). (This is a necessary
condition. It is exact for the Y-part of the reply.) In particular:
- (i) *[G] 8.14(b)'s coding.* Y = T′_j, and β ↦ ⟨g_t(β)⟩_{t∈T′_j} is injective. Then Agr_g(β, θ) ≠ Y for β ≠ θ,
  so every pair with β ≠ θ (for example, every H^π-pair) and T′_j ⊆ J_xα is blocked. If β = θ, then Agr_g = Y and
  nothing is blocked.
- (ii) *The echo attack (FABLE11 I3).* Y is all coordinates, and g_t(β) = E^j_β(Ω_j(t)), with E^j_β(ζ) = c^{(j)}_ζ(β) + 1
  for ζ > β and 0 otherwise. For G^{(j)}-adjacent β ≠ θ, Agr_g(β, θ) = Ω_j⁻¹[min(β, θ) + 1].
  - For ζ ≤ min(β, θ), both values are 0.
  - Between the two values, one side is 0 and the other is ≥ 1.
  - Above both, c_ζ is proper on the edge {β, θ} ⊆ ζ.

  This is FABLE11's Lemma I3.1 ([OPP4] E1). The separating set Y ∖ Ω_j⁻¹[min(β, θ) + 1] depends only on the smaller
  value. *The rest of (ii) is SKETCH and not covered by this lemma's label (it rests on [OPP4] E4).* This is why
  the late choice of Corollary 8.17B helps: it picks both θ* and the arm value β after the fusion,
  with β in a club D_m, so it can make β exceed every tag of the protected part of the windows ([OPP4] E4, which
  defeats E3). It does not control tags at unprotected, climbing window points ([OPP4] E4, second bullet).
- (iii) *The neighbour indicator (new).* Let ζ̂ be the ζ-th coordinate of block P_{j+1}, Y = λ × {ζ̂ : ζ < ω_{j+1}},
  and g_{(c,ζ̂)}(θ) = 1 if ζ ∈ N(θ) ∩ θ (N = N_{G^{(j)}}), and 0 otherwise. For adjacent β < θ, g_{(c,ζ̂)} separates
  β from θ exactly at ζ ∈ {β} ∪ ((N(β) △ N(θ)) ∩ β) ∪ (N(θ) ∩ (β, θ)), for every c.
  - Let (x, α) be an H^π-edge of level j + 1 with these values, and write A_x = agree(Φx, Φα). Above both j-heights
    and for ζ ≤ β, both E-values are 0 (§8.6's E), so ζ̂ ∈ A_x iff d^{j+1}_ζ(x) = d^{j+1}_ζ(α). This is [OPP4] E6's
    untagged part of the window.
  - J_xα = J¹_x × A_x always ([O3] Q6). So if J¹_x ≠ ∅, the indicator blocks the match as soon as E6's part
    contains β or a point of (N(β) △ N(θ)) ∩ β.
  - The rule reads one bit of π_j per coordinate. Unlike the echo with E6's tag Ω(c, ζ̂) = ζ (those tags are
    ≤ min(β, θ) in E6's part, so it does not bite there, [OPP4] E6), it does reach E6's part.

*Proof.* The first sentence holds because a match needs u_x(t) = u_α(t) on J_xα. (i)–(iii) are the computations
given. ∎

So 8.14(b) and the echo are the same family, the π-reading rules (FABLE11 I4's "general form"). They differ only in
where Agr_g(β, θ) fails: on all of T′_j; on the tag-tail; or, for (iii), on the set
{β} ∪ ((N(β) △ N(θ)) ∩ β) ∪ (N(θ) ∩ (β, θ)). (Referee 7 fix.)

**Remark 8.19E (what a change of E can and cannot do against (iii)) [PROVED for the computation; the last bullet is
HEURISTIC].** Replace §8.6's E by

  E′^m_v(ζ) = 0 for ζ < π_m(v), E′^m_v(π_m(v)) = 1, and E′^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 2 for ζ > π_m(v).

Lemma 8.1 allows arbitrary E. For G^{(m)}-adjacent β < θ:
- E′_β and E′_θ agree for ζ < β;
- they differ at ζ = β (1 against 0), on (β, θ) (≥ 2 against 0), at ζ = θ (≥ 2 against 1), and above θ (c_ζ is
  proper).

- So agree(E′_β, E′_θ) = min(β, θ). Hence S_{xα} ⊆ min(β, θ) ⊆ max(β, θ) + 1, and every use of the Windows bullet
  in §§8.6–8.17 (which needs only S_{xα} ⊆ max(β_m, θ*_m) + 1) holds verbatim.
- With E′, the coordinate β̂ (β = min(β, θ)) leaves every such window when β is above both j-heights. The indicator
  keeps the points of (N(β) △ N(θ)) ∩ β that lie in E6's part, where E and E′ are both 0.
- A fixed ω-valued π-reading that does not depend on c, on block P_{j+1} coordinates above the heights (the
  indicator included), can be folded into E in the same way: pair it into E on ζ < π_j(v). This fails for
  readings g_{(c,ζ̂)} that depend on c, since E acts only on the second factor A_x and one column cannot carry many
  c-dependent ω-values. It also fails for ω1-valued readings; the Opponent chooses its reading after the rows.
  (Referee 7 fix.) Shrinking E6's part for all of them at once is [O2]'s (AD^G_j) for Row (O6), which is
  open for j ≥ 2. *HEURISTIC:* no fixed E closes E6's part.

#### 8.19.3 Row's side: the lower levels fold; the star level is a trace question; the levels above regress

**Lemma 8.19F (the lower levels fold) [PROVED from Lemma 8.9(c)].** Let (k, u) be an assignment in V*, and let
τ: λ → η be any η-valued tag in V*. Put n(v) = max(1, n_0(k_v), n_0(τ_v)). Then there are α, m = n(α) ≥ 1 and
ℵ_{m+1} arms b ∈ T^π_α of level m + 1 with:
- k_b = k_α and τ_b = τ_α;
- π_i(b) = π_i(α) for all 1 ≤ i < m;
- π_m(b) = β_m with {β_m, π_m(α)} ∈ G^{(m)}, and |J_bα| ≤ ℵ_m.

Hence Row wins against every assignment with u_v = G(k_v, τ_v, π_{<n(v)}(v))↾D_v for a fixed G.

*Proof.*
- For n ≥ 1 fix an injection ι_n: ∏_{1≤i<n} ω_{i+1} → ω_n (the product has size ℵ_n). Let Γ be Gödel pairing, so
  Γ[ω_n × ω_n] = ω_n.
- Put ℓ(v) = Γ(Γ(k_v, τ_v), ι_{n(v)}(π_{<n(v)}(v))). Then ℓ(v) < ω_{n(v)}, and ℓ ∈ V* is an η-valued labelling.
- Apply Lemma 8.9(c) to ℓ. At its α, n_0(ℓ(α)) ≤ n(α) =: m and m ≥ 1, so 8.9(c) gives the star at level m + 1.
  Its arms b have ℓ(b) = ℓ(α), and they are H^π-edges, so {π_m(b), π_m(α)} ∈ G^{(m)}.
- Γ is injective, so k_b = k_α and τ_b = τ_α. Hence n(b) = m, and then π_{<m}(b) = π_{<m}(α), because ι_m is
  injective.
- For the last sentence: equal arguments of G give u_b↾J = u_α↾J. So the arm is a targeted match. ∎

This extends [O3] F5's folding by the lower free values. *Consequence.* Among the π-reading rules, those that
factor through (k, an η-valued tag, π_{<n}) lose. A beating π-reading must separate arm and top through π_i for some
i ≥ m = n(α). This says nothing about rules that separate by other data, such as heights or [OPP4] G2′'s
ω_2-valued walk data. (Referee 7 fix: the first version said "must read π at level ≥ m" for every beating rule.)

**Lemma 8.19G (chromatic choice with a trace) [PROVED; ZFC + GCH].** Let G be a graph on ω_{m+1} with
χ(G↾D) > ℵ_m for every club D. Let V: ω_{m+1} → P(ω_m), let Y_0 be a set with |Y_0| ≤ ℵ_{m−1}, and let
g: ω_{m+1} → ω1^{Y_0}. Then for every club D there is θ ∈ D such that every k ∈ V(θ) lies in V(β) for some
β ∈ N_G(θ) ∩ θ ∩ D with g(β) = g(θ). The bound on Y_0 is sharp: for |Y_0| = ℵ_m and g injective, no θ works unless
V(θ) = ∅.

*Proof.* Apply Lemma 8.17 to V′(θ) = V(θ) × {g(θ)}. This is a subset of ω_m × ω1^{Y_0}, a set of size
ℵ_m · ℵ1^{ℵ_{m−1}} = ℵ_m, and μ = ℵ_m. Sharpness: with g injective, g(β) = g(θ) forces β = θ ∉ N(θ). ∎

**Proposition 8.19H (the star level: what late choice can do) [SKETCH, with a substantive gap (Referee 7): an
application of 8.17B and 8.19G that is not established].**
- *Setting.* Suppose the assignment is π-reading at level m on Y (Definition 8.19C). Suppose also that, for the tops
  of Corollary 8.17B's fusion, the traces J_xα ∩ Y of all arms of the level-(m+1) star lie in one set Y_0(α) with
  |Y_0(α)| ≤ ℵ_{m−1}, and that Y_0(α) is determined by the fusion before θ*_m is chosen.
- *Claim.* Then the level-m part of the reply does not block. Choose θ*_m by Lemma 8.19G with g = ⟨g_t⟩_{t∈Y_0(α)},
  instead of Lemma 8.17.
- *Why it is only a sketch: the gap (Referee 7).*
  - When |Y| = λ, ⟨g_t⟩_{t∈Y} is a λ-sequence, and P × R adds λ-sequences. So ġ cannot be decided at the start and
    put into x. Only g↾Y_0(α) is small.
  - Y_0(α) is known only after the fusion, while V^m is stabilised during it.
  - Deciding g↾Y_0(α) before θ*_m is chosen may require extending r at α, which 8.17B(3) forbids.
  - If these were settled, V^m would have to be refined by g(β)↾Y_0. That is still ℵ_{m+1} sets, within Lemma 8.8's
    capacity. None of this is written.
- *Sharpness (restricted).* An injective coding (i) defeats the late choice for arms whose trace contains the whole
  coding set, by 8.19G's sharpness. Traces of size ℵ_m that are proper subsets of the coding set are not covered by
  that argument. For them the Opponent needs a coding that separates on the traces that occur. Against all traces of
  size ℵ_m this is clique-robust coding (8.19J). Against G^{(m)}-edges only, it is g: G^{(m)} → A_{ω1}(ω_m, ω_m),
  the ω1-valued (AD^G_m) of [O2] O6–O7 with the roles reversed, which is open for m ≥ 2.

**Remark 8.19I (the levels above the star: an upward regress) [HEURISTIC, with the reason made precise].**
- *Source.* By 8.19F, only π_i with i ≥ m can separate. For i > m, the arms of the level-(m+1) star and the top
  generally differ in π_i. In §§8.6–8.17 the arms' π_i (i > m) is whatever the capture witness has. A reply can code
  an ℵ_{m+1}-valued function F(π_{>m}(v)) on a set Y_m of size ℵ_m inside the level-(m+1) windows.
- *Fix 1: make the arms copy the top's π_{>m}.* This needs the top's values before the fusion, i.e. early θ*_i for
  all i > m. It also needs V^m refined by π_{>m} = θ*_{>m}. But θ*_i is chosen by the chromatic choice on V^i,
  which is refined by θ*_{>i}. So the choices regress upwards through infinitely many levels, with no starting
  point.
- *Fix 2: fold F's value into V^m.* This gives ℵ_{m+1} × ℵ_{m+1} sets, which is within capacity. But the late choice
  of θ*_m then needs F(θ*_{>m}) first. The same regress appears.
- *Fix 3: choose π_{>m}(α) late, equal to an arm's.* π is R-data, so [OPP4] G1 does not forbid this. But it needs
  the star level m before π(α) is fixed. [OPP4] E2(ii) lets Row take any m ≥ max(1, n(κ)). Still, the label κ = k_α,
  and hence the lower bound n(κ), is decided only by extensions of the top condition after π(α) is assigned, and it
  may depend on π(α).
- *What would break the regress.* One of:
  - (a) a design in which the top's label level is known before π(α), for example labels decided on a club of tops
    before the R-values are assigned;
  - (b) a fixed-point lemma giving θ* ∈ ∏_i ω_{i+1} in which every coordinate θ*_i is good for the chromatic choice
    relative to the others, together with a stabilisation of V^i at all the θ*_{≠i} involved (beyond Lemma 8.8's
    capacity as stated);
  - (c) windows of level-(m+1) arms that provably avoid every set of reply coordinates on which an ℵ_{m+1}-valued
    function of π_{>m} can be read, for instance if the traces on any fixed set of size ℵ_m are ≤ ℵ_{m−1} (then
    8.19G's trace count applies to the joint code as well).

  I have no proof that any of (a)–(c) holds, and no proof that the regress is a real Opponent win.

  (Phase 6, 8.21I–8.21K: against the hat labelling of [F12] I4.1, in the form fixed by Referee 9, Fixes 1–3 are
  impossible. Exit (a) does not help them. Exit (b) is false in its abstract form. (Up) folds into 8.19H's
  confinement gap [SKETCH].)

**Lemma 8.19J (the clique form of the Opponent's coding does not exist for m ≥ 3; it exists at m = 1) [PROVED (a),
(b); ZFC].** (Referee 7: retitled. Existence at m = 2 rests only on the cited Kurepa tree below.)
- (a) For m ≥ 3, every family F of functions ω_m → ω1 with |agree(f, g)| < ℵ_m for distinct f, g ∈ F has |F| ≤ ℵ1.
- (b) There are ℵ_2 functions ω_1 → ω_1 with pairwise countable agreement. There are ℵ_2 functions ω_2 → ω_1 with
  pairwise agreement of size ≤ ℵ_1.
- (c) *Consequence.* Call a coding at level m *clique-robust* if it is ι: ω_{m+1} → ω1^{Y} with |Y| = ℵ_m and
  pairwise agreement < ℵ_m. It separates every arm whose trace on Y has size ℵ_m, whatever the windows are.
  - By (a), it does not exist for m ≥ 3.
  - 8.9(c) gives stars at every m ≥ max(1, n_0), and Row may choose m ≥ 3.
  - A coding meant to separate on every trace of size ℵ_m, for all pairs of free values, must be clique-robust. So
    from level 3 on, the Opponent's coding must use the graph. It needs φ: ω_{m+1} → ω1^{Y} with small agreement
    only across G^{(m)}-edges, or only on the traces that actually occur. This is the ω1-valued (AD^G_m) with the roles
    reversed.
  - O7(b)'s necessary condition does not exclude it: subgraphs of G^{(m)} on ≤ ℵ_m vertices are countably
    chromatic (the c^{(m)}_ζ).

*Proof.*
- (a) This is [O2] O7(a) with ω1 values. Take F_0 ⊆ F with |F_0| = ℵ_2. Each agreement set is bounded in ω_m. There
  are ℵ_2 < ℵ_m pairs, so γ* = sup of the bounds, plus 1, is < ω_m. At γ* the ℵ_2 functions take pairwise distinct
  values in ω1, which is impossible.
- (b), first part. Recursion on i < ω_2. Enumerate {f_j : j < i} as ⟨g_ν : ν < ω1⟩, and let f_i(ζ) be the least
  value not in {g_ν(ζ) : ν < ζ}, a countable set. Then agree(f_i, g_ν) ⊆ ν + 1.
- (b), second part. For ζ < ω_2 fix injections e_ζ: ζ → ω1, and put f_i(ζ) = e_ζ(i) for i < ζ and 0 otherwise. For
  i < j, agree(f_i, f_j) ⊆ j + 1. ∎

An ℵ_3-sized family at m = 2, as injective coding of π_2 would need, follows from an ω_2-Kurepa tree with levels of
size ≤ ℵ_1 (Kurepa trees of this kind exist in L by Jensen; cited, not checked here; preservation to L[K][G_P] not
checked). So level 2 may be Opponent-codable in the clique form. That is harmless for the same reason as [OPP4] E2:
Row takes m ≥ 3.

#### 8.19.4 Answer to the coordinator's note on [OPP4] (E3, E5, E6, G1)

- **Do per-top targets T_α help with E5? No.** E5 asks whether, after late θ*, the top's ω-valued R-data (fixed after
  the arms, before ċ(α)) can clean one designated arm per relevant task at the shared old points. That is a
  question about windows and replies. Targets change neither.
  - By 8.19A(a), a targeted match is a match of the assignment at a dangerous pair. Selecting targets per top, from
    the history, or after σ creates no match.
  - Cleaning creates no fault. E5's cleaning data (τ′_α, τ_α of [OPP4] R1 and [O3] F4) are not Lemma 8.1 E-data, since
    τ changes the copy clause. So the reason is not 8.9(a)'s proof. It is [O3] F4(i): every agreement set of the
    cleaned rows is a subset of the old one, so windows stay inside committed sets. (Referee 7 fix.)
  - T^H is maximal among targets inside the H-edges. The maximal admissible set is T^𝒲 ⊇ T^H. Dropping targets can
    only lose matches; adding committed non-H pairs adds no H-star.
  - The per-top freedom that E5 needs is a *timing*: the top's data are chosen after the arms' replies and before
    its own. This is exactly the game's timing of z_α. A history-dependent Row strategy has it, and it transfers
    (8.19B(a)). Against a ρ-datum Opponent, whose replies at the shared points are static, it adds nothing to the
    density argument.
  - *One licence (remark).* If the cleaning ever needs data outside Lemma 8.1's format (changing ψ or the copy
    clause) and does not shrink agreements, windows with non-designated neighbours may leave 𝒲. Then per-top targets
    T_α = {designated arms} keep the moves non-faulty at no cost, *provided the designated arms' own windows stay
    committed*, since matches are needed only at designated arms. This is a licence for such data, not a way to
    resolve E5.
- **E6 is the region where π-reading rules other than the echo bite.** [OPP4] E6's untagged part of block m + 1,
  {ζ ∈ (heights, min(β, θ*)] : d^{m+1}_ζ(x) = d^{m+1}_ζ(α)}, carries no echo separation. The neighbour indicator
  (8.19D(iii)) separates there on (N(β) △ N(θ*)) ∩ β, and at β itself under §8.6's E.
  - The 2-valued indicator can be folded into E (8.19E), as can any fixed ω-valued reading that does not depend on
    c. c-dependent readings cannot.
  - An ω1-valued reading on E6's part is the ω1-valued (AD^G_m) reversed (8.19J(c)).
  - The late choice would defeat it when E6's parts of the star's windows lie in one set of size ≤ ℵ_{m−1} (8.19G
    PROVED; its use in 8.19H is a SKETCH with a gap).
    [OPP4] E6 says they can have size exactly ℵ_m. Then the Row repair is [O2]'s (AD^G_m) for Row (d^{m+1}_ζ, or a
    tag in E, splitting the captured pairs below min(β, θ*)).
  - So both sides of FABLE11 I4's sub-question meet at E6: Row wants (AD^G_m) ω-valued, the Opponent wants
    (AD^G_m) ω1-valued reversed. I have neither.
- **E3/E4 and G1.** 8.19D(ii) is now stated in the form of [OPP4] E1/E4. Late θ* with β in a club above the protected
  tags defeats E3. G1 (the top's ρ-data are early) does not affect 8.19F–8.19I, which move only R-data (π, E).

#### 8.19.5 Summary of phase 5

- Constraint (i): per-top and σ-dependent game targets transfer in the only useful sense, but for fixed rows they
  buy nothing (8.19A, 8.19B). The usable per-top freedom is inside the proof of (RL^π), and it needs no transfer.
- Constraint (ii): 8.14(b) and the echo are both π-reading rules (8.19C, 8.19D). The neighbour indicator is a
  cheaper member, and it reaches [OPP4] E6's untagged part, where the echo does not. E → E′ removes only its point β.
  Fixed c-independent ω-valued readings fold into E; c-dependent or ω1-valued ones do not (8.19E).
- Clique-robust coding does not exist for m ≥ 3, and exists at m = 1 (8.19J). From level 3 the Opponent needs the
  ω1-valued (AD^G_m) reversed.
- OPP4 E5: per-top targets do not help (§8.19.4). E5 is about windows and replies, which targets do not change.
- Row's side: the levels below the star fold (8.19F, PROVED). At the star level, late choice beats any π-reading
  whose traces on the arms' windows have size ≤ ℵ_{m−1} (8.19G PROVED; its application 8.19H is a SKETCH with a
  substantive gap). Traces of size ℵ_m leave an
  (AD^G_m)-type question for the Opponent. The levels above the star create an upward regress (8.19I), which none
  of the current devices breaks.
- So 8.14(b) is not yet beaten. Its residue, as far as I can see, is (Tr_m) + (Up), together with the gap in 8.19H:
  - (Tr_m): traces ≤ ℵ_{m−1} on the Opponent's coding sets;
  - (Up): a way out of the upward regress.
  This is not claimed to be exact while 8.19H is a SKETCH. (Referee 7 fix.)

### 8.20 Referee record (phase 5)

**Referee 7** (blind, Claude Opus 5.5, read-only, no web; about 15:55–16:05 CET) on §8.19. No PROVED item fails.
- CORRECT: 8.19A (a)–(c); 8.19D (ii), (iii); the 8.19E computation; 8.19F; 8.19G; 8.19J (a), (b); the conclusion of
  §8.19.4 (per-top targets do not help with [OPP4] E5).
- CORRECT WITH FIX (all applied):
  - "Consequence for the π-rows": only "⇒" for devices with fewer targets; "iff" for the fixed (z, T^H, 𝒲).
  - 8.19B: on the side route, (a) and (b) hold in W_η⁺[G_R] only; Lemma 2.1 gives "no Opponent w.s. in W_η⁺".
  - 8.19D: the criterion is a necessary condition; (i) needs β ≠ θ; J_xα = J¹_x × A_x always.
  - 8.19E: β̂ leaves the window only above the heights; the indicator keeps only the points of the symmetric
    difference that lie in E6's part.
  - §8.19.4: the reason for "no fault" is [O3] F4(i) (τ changes the copy clause); T^𝒲 ⊇ T^H is the maximal target
    set; the licence remark needs the designated arms' windows committed.
- Overclaims corrected:
  - 8.19J retitled (no clique-robust coding for m ≥ 3; exists at m = 1; m = 2 only via the cited Kurepa tree);
  - 8.19F's consequence restricted to π-reading rules;
  - the sentence after 8.19D ("single coordinate");
  - "any fixed ω-valued reading folds into E" restricted to c-independent readings;
  - 8.19D(ii)'s late-choice sentence marked SKETCH (rests on [OPP4] E4);
  - the "exact residue" in §8.19.5 softened.
- 8.19H: the label is honest, but the gap is substantive, not bookkeeping: λ-sequence g, Y_0(α) known only after the
  fusion, and 8.17B(3). It is recorded in 8.19H, and its Sharpness bullet is restricted.
- 8.19I and 8.19J's last paragraph: honest.

### 8.21 Phase 6: the untagged regions, the ω-valued (AD^G_m) that Row would need, and (Q-AD)

*Written 1 Jan 2027 from about 16:20 CET, at the coordinator's request. Notation as in §8.19. V* is L[K][G_P × G_R]
or W_η[P^η × R^η] (𝔻4). m ≥ 1. A level-(m+1) H^π-pair (x, α) has β = π_m(x), θ = π_m(α) and {β, θ} ∈ G^{(m)}. Write
h* = max(h_x(m), h_α(m)).*

#### 8.21.1 The untagged regions of a star window

With the rows of Lemma 8.1 and any E:
- **Reg^{m+1}(x, α)** = {ζ : h* < ζ ≤ min(β, θ), d^{m+1}_ζ(x) = d^{m+1}_ζ(α), E^m_x(ζ) = E^m_α(ζ)}. This is [OPP4] E6's
  untagged part of block m + 1. With §8.6's E the last condition always holds.
- **Reg^m(x, α)** = {ζ ∈ P_m : ζ above both (m−1)-heights, R_m(x)(ζ) = R_m(α)(ζ)}, the untagged part of block m.
  - If π_{m−1}(x) = π_{m−1}(α), then E^{m−1}_x = E^{m−1}_α (E depends only on π_{m−1}), so Reg^m(x, α) = {ζ : d^m_ζ(x) =
    d^m_ζ(α)} above the heights. d^m_ζ separates only H_{m−1}-edges, so this set can have size ℵ_m.
  - At the least star level m = n(α) the Opponent can force π_{<m}(x) = π_{<m}(α) by folding (8.19F). At higher star
    levels Row may avoid the fold by the two-level choice of Remark 8.21H (SKETCH).
- [SKETCH] The window J_xα = J¹_x × A_x has further parts of size up to ℵ_m:
  - the Inc parts of blocks ≥ m + 2 (|Inc| ≤ |ρ̄(x, α)| + ℵ0, Lemma 8.1(b));
  - the copies of lower blocks;
  - the first factor J¹_x (ψ-data, the protected points of [OPP4]).

  These are outside this section; they are [OPP4] E5 and p1175reply's "incoherent zone". So fixing Reg^{m+1} (the
  coordinator's "E6 region") is at most one of several necessary steps.

#### 8.21.2 The free-value fix: the exact statement

**Definition 8.21A.** For F: ω_{m+1} → ω^{ω_{m+1}}, let E^F be Lemma 8.1's data with
  E^{F,m}_v(ζ) = 2·F(π_m(v))(ζ) for ζ ≤ π_m(v), and E^{F,m}_v(ζ) = 2·c^{(m)}_ζ(π_m(v)) + 1 for ζ > π_m(v).

Put agree_≤(β, θ) = {ζ ≤ min(β, θ) : F(β)(ζ) = F(θ)(ζ)} and

  G′_F = {{β, θ} ∈ G^{(m)} : |agree_≤(β, θ)| < ℵ_m}.

**(AD*_m) in a model W:** there is F ∈ W such that χ(G′_F↾D) > ℵ_m for every club D ⊆ ω_{m+1} in W.

**Proposition 8.21B [PROVED; (b) modulo Corollary 8.17B, (c) modulo [QAD] Theorem 1(b) and Lemma 8.17A].**
- (a) *Windows.* For every F, the Windows bullet of §§8.6–8.17 holds for E^F, and every level-(m+1) H^π-pair has
  Reg^{m+1}(x, α) ⊆ agree_≤(β, θ).
- (b) *What it buys.* If (AD*_m) holds in L[K] for every m in a set I, run Corollary 8.17B with G′_F in place of G^{(m)}
  in step (3), with ⟨F_m⟩_{m∈I} ∈ L[K] fixed before the fusion. Then for m ∈ I every arm of the level-(m+1) star has |Reg^{m+1}(x_ν, α)| < ℵ_m.
- (c) *Comparison with (Q-AD).* In L[K], (Q-AD_m) ⇒ (AD*_m).
- (d) *Cost.* (GCH; W contains the LHR colourings c^{(m)}_ζ, as L[K] does and W_η does by [FREE] F.2′. Without
  them F̃ is undefined and the part above θ is not separated. Referee 8.) (AD*_m) in W implies χ(EH(ω_m, ω)) = ℵ_{m+1} in W, i.e. fullness at ω_m ([QAD] Theorem 1(c)).
- (e) *Model.* (AD*_m) and fullness at ω_m hold in W_η[P^η × R^η] iff they hold in W_η, and in L[K][G_P × G_R] iff in
  L[K]. So no forcing that adds no new < λ-sequences, R in particular, can add F.

*Proof.*
- (a) Lemma 8.1 allows any E. For β < θ adjacent:
  - for min < ζ ≤ max, one value is even and the other odd;
  - for ζ > max, c^{(m)}_ζ is proper on the edge.

  So agree(E^F_x, E^F_α) = agree_≤(β, θ) ⊆ max(β, θ) + 1, which is all the Windows bullet uses. Reg^{m+1} is a subset
  of the E-agreement.
- (b) 8.17B uses its graph only in step (3): Lemma 8.17 with μ = ℵ_m needs χ(graph↾D_m) > ℵ_m, and the arms must be
  G^{(m)}-neighbours for *Edges* and *Windows*. G′_F ⊆ G^{(m)} supplies both, the first by (AD*_m). Apply (a).
- (c) [QAD] Theorem 1(b) turns (Q-AD_m) into F: G^{(m)} → A(ω_{m+1}, ω_m). Then agree_≤ ⊆ agree(F(β), F(θ)) has size
  < ℵ_m on every edge, so G′_F = G^{(m)}. 8.17A(ii) gives (Club-χ) for G^{(m)} in L[K].
- (d) Let F̃ = E^{F,m} read as a function of the free value. For an edge β < θ of G′_F,
  agree(F̃(β), F̃(θ)) = agree_≤(β, θ), as in (a). This set has size < ℵ_m, so it is bounded in ω_m. So
  β ↦ F̃(β)↾ω_m is a homomorphism G′_F → EH(ω_m, ω), and χ(EH(ω_m, ω)) ≥ χ(G′_F) > ℵ_m. The upper bound is
  |ω^{ω_m}| = ℵ_{m+1}.
- (e) F, the clubs of ω_{m+1}, the colourings ω_{m+1} → ω_m and EH(ω_m, ω) are all coded by subsets of ω_{m+1},
  hence by sequences of length < λ. W_η[P^η] adds none over W_η ([FREE] F.8(b)), P adds no subsets of ω_{m+1} over
  L[K] ([O2], via RAISING), and R stays < λ-closed in L[K][G_P] (alternatively, P × R is (ℵ_ω + 1)-strategically
  closed; Referee 8). ∎

*Reading.* (AD*_m) is formally weaker than (Q-AD_m) in two ways:
- only a subgraph G′_F has to map into A(ω_{m+1}, ω_m), and only the agreement below min(β, θ) counts;
- G′_F needs (Club-χ), not SCP-captures, so [QAD] Lemma 3 and Corollary 3.2 (which use captures of G^{(m)} or
  Y^top) do not apply as stated. They would apply if G′_F contains the captured edges.

(Both are needed only for infinitely many m, so that is no difference; Referee 8.)

Its known cost is the same, fullness of EH(ω_m, ω), a Todorcevic Problem 8.17 instance ([QAD] §1). I do not know
whether (AD*_m) is strictly weaker than (Q-AD_m), or equivalent to fullness.

#### 8.21.3 Why the free-value fix does not close 8.19H

**Lemma 8.21C (multi-trace chromatic choice) [PROVED; ZFC + GCH].** Let G be a graph on ω_{m+1}, D ⊆ ω_{m+1} with
χ(G↾D) > ℵ_m, V: D → P(ω_m), 𝒴 a family of at most ℵ_m sets each of size ≤ ℵ_{m−1}, Z = ⋃𝒴, and g: D → ω1^Z.
Then some θ ∈ D has the following property. For every k ∈ V(θ) and every Y ∈ 𝒴 there is β ∈ N_G(θ) ∩ θ ∩ D with
k ∈ V(β) and g(β)↾Y = g(θ)↾Y.

*Proof.* Let X = ω_m × {(Y, p) : Y ∈ 𝒴, p ∈ ω1^Y}. Then |X| ≤ ℵ_m · ℵ_m · ℵ1^{ℵ_{m−1}} = ℵ_m. Put
V′(θ) = V(θ) × {(Y, g(θ)↾Y) : Y ∈ 𝒴} ⊆ X. Apply Lemma 8.17 (μ = ℵ_m, via a bijection X → ω_m) to G↾D and V′. The
resulting θ has V′(θ) ⊆ ⋃{V′(β) : β ∈ N(θ) ∩ θ ∩ D}. The element (k, Y, g(θ)↾Y) lies in V′(β) iff k ∈ V(β) and
g(β)↾Y = g(θ)↾Y. ∎

8.19G is the case 𝒴 = {Y_0}. To use 8.21C against a π-reading, the star's traces must be confined: the trace of
the arm chosen for (k, Y) must lie in Y. That forces all traces into Z, a set of size ≤ ℵ_m fixed before the
choice. For the F-factor of free-value data this is impossible (8.21D).

**Lemma 8.21D (no confinement) [PROVED; ZFC].** Let G′ be a graph on ω_{m+1} and F: ω_{m+1} → ω^{ω_{m+1}}. Let
ζ_0 < ω_{m+1}, and let G‴ be the set of edges β < θ of G′ with agree_≤(β, θ) ⊆ ζ_0. Then F(·)(ζ_0) properly colours
G‴↾(ζ_0, ω_{m+1}) with ω colours. So χ(G‴) ≤ ℵ_m, since the vertices ≤ ζ_0 are only ℵ_m many. Lemma 8.17 needs
χ(G‴↾D) > ℵ_m for some D, so it cannot be run on G‴. The same holds for the edges whose agree_≤, read as
block-(m+1) coordinates, lies in a set Z of reply coordinates with |Z| ≤ ℵ_m: take ζ_0 = (sup of the block-(m+1) coordinates ζ̂
occurring in Z) + 1 < ω_{m+1}.

*Proof.* For an edge β < θ of G‴ with both ends above ζ_0, ζ_0 ≤ min(β, θ) and ζ_0 ∉ agree_≤(β, θ), so
F(β)(ζ_0) ≠ F(θ)(ζ_0). So χ(G‴↾(ζ_0, ω_{m+1})) ≤ ℵ0 and χ(G‴) ≤ ℵ_m. ∎

*Consequence [PROVED from 8.21B–D, for the F-factor].* Even under (Q-AD_m), the free-value fix gives each arm a
trace of size < ℵ_m (8.21B(b)). But the chromatic choice cannot be run on edges whose F-agreement is confined to a
set of size ℵ_m fixed in advance. Reg^{m+1} = agree_≤ ∩ (d^{m+1}-agreement) ∩ (above h*), and 8.21D controls only
the first factor. Any confinement would have to come from the vertex-level factors, from d^{m+1} and the heights, or by replacing E^F
with vertex data (§8.21.4). So the free-value fix alone does not bring 8.19G or 8.21C into play, and it does not close 8.19H's gap.

What would handle the confinement part is a trace-aware chromatic choice [HOPE]. The other items of 8.19H's gap
would remain: g decided before θ*, Y_0 known only after the fusion, and 8.17B(3). (Referee 8.)
- (TA_m): for every g: ω_{m+1} → ω1^{ω_{m+1}} in V*, the subgraph
  G″_g = {β < θ ∈ G′_F : g(β)↾agree_≤(β, θ) = g(θ)↾agree_≤(β, θ)} still has (Club-χ).
- Its failure for some g is a club-χ-almost-everywhere form of the ω1-valued (AD^G_m) reversed of 8.19J(c),
  restricted to traces of size < ℵ_m.

#### 8.21.4 The vertex-data fix (the R-forcing and Row's choice of rows)

Here E^m_v(ζ) for ζ ≤ π_m(v) is R-data of v, chosen in the density argument. The top's data t are chosen at step
(3) of 8.17B, after the arms and before ċ(α). This is allowed: 8.17B fixes only the top's R-part at step (3), and
8.9(a) covers any E.

**Lemma 8.21E (capacity) [PROVED; ZFC].** Let m ≥ 2, let Z be a set of ordinals of order type ω_m with increasing
enumeration ⟨z_ν : ν < ω_m⟩, and let f_k: Z → ω for k < ω1. Suppose that for every γ < ω_m some ν ≥ γ has
{f_k(z_ν) : k < ω1} = ω. Then every f: Z → ω has |agree(f, f_k)| = ℵ_m for some k.

*Proof.* Otherwise each agree(f, f_k) is bounded in Z, say below z_{γ_k}. Let γ = sup_k γ_k < ω_m (ℵ_1 < ℵ_m = cf ω_m).
Take ν ≥ γ as in the hypothesis. Then f(z_ν) = f_k(z_ν) for some k, with ν ≥ γ_k. This is a contradiction. ∎

So a top cannot be cleaned against a fixed set of ℵ_1 arms whose values cover ω cofinally. The same proof works for
any fixed set of fewer than ℵ_m arms. Row must choose, for
each task, which arm to clean against, after the top's data are fixed.

**Remark 8.21F (what the vertex route needs) [SKETCH; the last bullet is HOPE].**
- *Many candidates.* In 8.17B each task (m, κ, β_m) acts at ℵ_{m+1} stages, each with a new arm x_ν. If the arms'
  data on a common interval I range over a family that, for every t, contains a member agreeing with t on < ℵ_m
  points (ω^I itself, of size ℵ_{m+1}, does: take t + 1), then every top data t can be cleaned against one
  candidate per task.
- *The obstacle is the label.* The candidate must also have label κ, and the Opponent's label may depend on the
  data. Lemma 8.17 is symmetric: it needs the top's possible labels to be realised by arms of the same kind. A
  2-valued invariant separating "cleaned top" data from "arm" data kills the route. Examples:
  - a reserved value for tops;
  - a parity class;
  - "takes the value n cofinally below π_m(v)".

  This is why constant ranks and parity reservations fail.
- *Asymmetry in Row's favour.* For an arm, the common region (h*, β] is a final segment of its own region
  (h_x(m), β]. For the top, it is an inner segment of (h_α(m), θ*]. A label has ≤ ℵ_m values and cannot name the
  inner segments of the ℵ_m arms.

  Example: the labelling "least n whose fibre is of size ℵ_m in every ℵ_m-sized final segment of the region" is
  beaten. Take t with both parities of position ℵ_m-often near every β. Take the arm a = n where t ≠ n, and
  a = n + 1 where t = n. Then agree(a, t) = ∅, and a still has label n.
- **(Rich_m) [HOPE].** For every labelling name, the top's data t can be chosen so that for every possible top label
  κ ∈ V^m(θ*), some β ∈ N(θ*) ∩ θ* ∩ D and some witness arm of (m, κ, β) agree with t on < ℵ_m points of the common
  region.
  - Lemma 8.8's capacity allows refining V^m(β) by the arm's data, since there are ℵ_{m+1} data on a region of
    size ℵ_m.
  - I have neither a proof nor a refuting labelling.

  The vertex route is not known to pay fullness. The argument of 8.21B(d) and 8.21G needs the graph of cleaned
  pairs to have χ > ℵ_m, and per-star cleaning does not obviously need that.

**Proposition 8.21G (all-edge cleaning of Reg^m costs fullness) [PROVED modulo Lemma 8.9(c)].** Let K_m be the graph
of level-(m+1) H^π-edges (x, α) with π_{<m}(x) = π_{<m}(α). If the rows make |Reg^m(x, α)| < ℵ_m for *every* K_m-edge,
then χ(EH(ω_m, ω)) = ℵ_{m+1} in V*, hence in L[K][G_P] (or W_η).

*Proof.*
- χ(K_m) > ℵ_m. Given b: λ → ω_m, let ℓ(v) = Γ(b(v), ι_m(π_{<m}(v))) < ω_m, with ι_m as in 8.19F. 8.9(c) at
  level m + 1 (n_0(ℓ(α)) ≤ m) gives arms with ℓ(x) = ℓ(α), hence b(x) = b(α) and π_{<m}(x) = π_{<m}(α). These arms
  are H^π-edges of level m + 1, so K_m-edges with one colour.
- v ↦ R_m(v) ∈ ω^{ω_m} (the block-m row) sends a K_m-edge to a pair agreeing on < ℵ_m points of the tail above the
  (m−1)-heights. Below them there are < ℵ_m coordinates, since the heights are < ω_m. So the agreement is bounded,
  and this is a homomorphism K_m → EH(ω_m, ω). The rest is 8.21B(d) and (e). ∎

So cleaning every K_m-edge costs fullness on Reg^m. For Reg^{m+1} only the F-factor version (8.21B(d)) is proved.
There is no 8.21G analogue for block m + 1, because the agreement below h* need not be bounded in ω_m (Referee 8).
Only the per-star cleaning of 8.21F might avoid the cost. (In
𝔻4, use [FREE] F.4 in place of 8.9(c). If R is enlarged for vertex data, 8.9(c) must be rerun for that forcing;
Referee 8.)

**Remark 8.21H (Reg^m can be reduced to ≤ ℵ_{m−1}; of the two regions, Reg^{m+1} is the essential one) [computation
PROVED; the two-level choice is SKETCH, and in its tensor-product form impossible (8.23A); superseded in 𝔻4 by the
slice of 8.24A].**
- *Computation.* (m ≥ 2, E^{m−1} of §8.6 or of E^F type, not vertex data.) If {π_{m−1}(x), π_{m−1}(α)} ∈ G^{(m−1)}, then E^{m−1} agrees only at ζ ≤ min(π_{m−1}(x), π_{m−1}(α)) < ω_m
  (as in 8.19D(ii)). The (m−1)-heights are < ω_m. So |Reg^m(x, α)| ≤ ℵ_{m−1} and |A_x ∩ P_m| ≤ ℵ_{m−1}. The J¹_x
  factor of the window can still have size ℵ_m (Referee 8).
- *Getting such arms.* [OPP4] E2(ii) lets Row take the star level m = n(α) + 1, where the Opponent's fold does not
  fix π_{m−1}. Then the arms of task (m, κ, β_m) must also have π_{m−1} adjacent to θ*_{m−1}. This is a two-level late
  choice: Lemma 8.17 on the tensor product G^{(m−1)} ⊗ G^{(m)} (pairs adjacent in both coordinates, well-ordered by a
  pairing), with tasks refined by pairs (ℵ_{m+1} sets, within Lemma 8.8's capacity). It needs (Club-χ) for the
  tensor product. 8.17A's method should give it, since SCP captures are vectors adjacent at every coordinate of I_n
  ([F] Lemma 9.2(c)). Not written.
- *Why Reg^{m+1} is different.* Its bound is min(β, θ*) < ω_{m+1}, that is ℵ_m, exactly the star's window size. No
  adjacency at a lower level improves it. Only a bounded star (β < ω_m, FABLE11 I2) or the fixes of §§8.21.2–8.21.4
  would. [HEURISTIC]
- So, modulo the two-level choice, the coordinator's E6 region is the essential one of the two untagged regions
  Reg^m, Reg^{m+1} at the star level. The other ℵ_m parts of 8.21.1 are not covered here.
  8.21G's cost applies only to the least star level with π_{<m} folded.

#### 8.21.5 Answers to the coordinator's three questions

- **(1) A sufficient form (necessary only for cleaning by the F-factor alone).**
  - For free-value data: (AD*_m) for cofinally many m. This is proved in L[K] (8.21B(b)). In W_η (equivalently
    W_η[P^η × R^η], 8.21B(e)) it rests on the SKETCH remark after 8.17B. It gives |Reg^{m+1}| < ℵ_m, not E6 closed.
    - Graph: a (Club-χ) subgraph G′_F of G^{(m)}.
    - Region: only Reg^{m+1} below min(β, θ*).
    - Colours: ω.
  - It is formally weaker than (Q-AD_m), which implies it (8.21B(c)), and it escapes [QAD]'s capture-based
    constraints. It pays the same known price, fullness of EH(ω_m, ω) (8.21B(d)). Strict weakness is open.
  - It treats only Reg^{m+1}. Reg^m is untagged as well (8.21.1), and cleaning it on all edges also costs fullness
    (8.21G). But Reg^m can be reduced to ≤ ℵ_{m−1} by adjacency at level m − 1 at star level n(α) + 1 (8.21H, modulo
    the two-level choice SKETCH). So of the two regions Reg^{m+1} is the essential one.
- **(2) Forcing it.**
  - R cannot add free-value F (8.21B(e)). F and fullness must already hold in W_η.
  - Per-vertex data can be added by R and chosen after the arms. But the top cannot be cleaned against a fixed set
    of fewer than ℵ_m arms whose values cover ω cofinally (8.21E), and reservations appear to be killed by label folding (8.21F, SKETCH).
  - The remaining route is (Rich_m) (HOPE), which is not known to pay fullness.
- **(3) 8.19H is not closed.**
  - The free-value fix gives small traces per arm but no confinement (8.21C, 8.21D).
  - (Rich_m) as stated gives agreement < ℵ_m with no confinement, the same situation as the free-value fix. Only
    a strengthening to empty agreement (as in the t + 1 and n/n + 1 examples) would remove Reg^{m+1} from the
    designated arms' windows, so that 8.19H is not needed for that region (Referee 8). It would still be needed for Reg^m and the parts in 8.21.1's SKETCH
    bullet.

#### 8.21.6 The literature input ([LIT] = p1175lit/LIT.md)

- **Fullness is an open problem, so the free-value route costs one.** (AD*_m) implies χ(EH(ω_m, ω)) = ℵ_{m+1}
  (8.21B(d)). For m ≥ 3 this value is open in L and in general ([To11] Problems 8.17, 8.20). Its consistency is
  known at m = 1 (in L, by a Kurepa family, [O2] O7(c)) and at m = 2 ([Ko92] Thm 4). So the region-restricted free-value form is no cheaper than (Q-AD) in this
  respect. The region restriction does not lower the cost, because 8.21B(d) uses only the region below min(β, θ). The
  only route found that is not known to pay fullness is the vertex route (8.21F, (Rich_m)).
- **Komjáth's generic F and [QAD] Cor 3.2 [SKETCH; from [LIT]'s summary of [Ko92], paper not read by me].**
  - Cor 3.2's density proof adds new vertices with N = ∅ and free F-values. It applies to forcings that add C⃗ and F
    together. Komjáth's P adds no vertices: X and its ladders are in L, and P adds only (s, f, θ, F). So the
    density proof does not apply to P.
  - What does apply is Cor 3.2's general form ([QAD] Lemma 3, Cor 3.1): in any model in which X has an SCP-type
    capture, meaning every positive set in M is captured at tops, every homomorphism F has, for each unbounded S, a
    null class {v : F(v) =* n on S}.
  - Komjáth's Lemma 3 proves χ(X) = ω_3 in V^P by an elementary-submodel capture at δ with otp C_δ = ω_2. If that
    capture is of SCP-type, then his F is automatically thin in this sense. The check "positive constant classes?"
    then answers itself *no*, and nothing is dead. If it is weaker, the classes may be positive, but then V^P has no
    SCP-type capture for X and there is nothing to merge.
  - So Cor 3.2 does not rule out the template. What remains open is the transfer:
    - from ω_2 to ω_m, at cofinally many m simultaneously (an Easton-type product of < ω_m-closed, ω_{m+1}-cc factors);
    - from Komjáth's ◇-in-□ graph to a graph with SCP_ω and the LHR colourings c^{(m)}_ζ that Lemma 8.1 needs;
    - the preservation of Theorem 8.6's fusion inputs.

    For (AD*_m) the forcing could also drop edges (put f(x, y) = ∞ off G′). This helps density, but Lemma 3's capture
    must then produce G′-edges. [HOPE]
- **Shift map [LIT §3, unrefereed there; corrected by Referee 8 and FABLE12 §0 O1].** The two forms are nested, not
  separate:
  - The ω-valued form implies the ω1-valued reversed form (the Opponent's, 8.19J(c)) for the same graph, since
    ω^{ω_m} ⊆ ω1^{ω_m} with the same agreement sets. In particular (Q-AD_m) gives it, and F̃ of 8.21B(d) gives it
    on G′_F.
  - Only the converse, from the ω1-valued to the ω-valued form, is open. The shift route turns the ω1-valued
    form only into χ(EH(ω_m)) ≥ ℵ_m, which is known.
  - So a model with Row's ω-valued form also has the Opponent's coding map. There it has nothing to bite on,
    provided Row's cleaning works.

#### 8.21.7 The FABLE12 input ([F12] = p1175ideas/IDEAS-FABLE12.md)

**Lemma 8.21I (the hat labelling; [F12] I4.1) [PROVED; ZFC; [F12]'s proof, checked here].**
- *Setting.* Let Ψ = ∏_{i≥1} ω_{i+1}, let ≈ be eventual equality on Ψ, and let r ∈ V* choose a representative of each
  ≈-class. For ψ ∈ Ψ and i ≥ 1 put F_i(ψ_{>i}) = r([ψ])_i. This is well defined, because [ψ] depends only on ψ_{>i}.
  Put c(ψ) = {i : ψ_i ≠ F_i(ψ_{>i})}. This set is finite, because ψ ≈ r([ψ]).
- *Labelling (as fixed by Referee 9).* Let N = max c(π(v)) + 1, with max ∅ = 0. Let
  k_v = code⟨c(π(v)), ι_N(π_{<N}(v))⟩ < ω_{N+1}, where ι_N injects ∏_{i<N} ω_{i+1} into ω_N.
  - This is a function of v in V*. r can be taken in L[K], because Ψ gets no new elements.
  - It is one of the η-valued labellings that Lemma 8.9(c) allows.
  - The second component matters. With c alone the labelling is countably-valued, and Row could recode it into ω and
    get same-label stars at every m ≥ 1, including the levels in c.
- *Claim.* Let k_x = k_α and {π_m(x), π_m(α)} ∈ G^{(m)}. Then:
  - m ≥ N;
  - if π_{>m}(x) = π_{>m}(α), then π_m(x) = π_m(α).

*Proof.* Equal labels give equal c, hence equal N, and π_{<N}(x) = π_{<N}(α). G^{(m)} has no loops, so
π_m(x) ≠ π_m(α), and therefore m ≥ N > max c. Then m ∉ c(π(x)) = c(π(α)), so
π_m(x) = F_m(π_{>m}(x)) = F_m(π_{>m}(α)) = π_m(α). ∎

**Corollary 8.21J (the copy fixes of 8.19I are impossible) [PROVED from 8.21I].** Use the hat labelling of 8.21I. A level-(m+1) H^π-arm x of a top α
has {π_m(x), π_m(α)} ∈ G^{(m)}. So same-label arms occur only at m ≥ N, however Row recodes the labels. Then:
- (i) No same-label arm has π_{>m}(x) = π_{>m}(α). So Fix 1 and Fix 3 of 8.19I fail, in every design with free
  coordinates. Fixing the label before π(α) (exit (a)) does not help: the claim holds for any π(α) with c(π(α)) = c_0.
- (ii) Fix 2 fails. Let the Opponent's upward code be F(π_{>m}(v)) = F_m(π_{>m}(v)). This equals π_m(v) for every
  vertex whose label has level ≤ m. So the refined requirement "the arm's F-value equals the top's" asks for
  π_m(x) = π_m(α), which G^{(m)}-adjacency excludes.
- (iii) The abstract form of the fixed-point exit (b) is false. The chromatic-choice version, with V^i stabilised,
  is not refuted. Take the bad sets B_i(ψ_{>i}) = {F_i(ψ_{>i})}, which are singletons.
  Every ψ ∈ Ψ has ψ_i ∈ B_i(ψ_{>i}) for all i > max c(ψ).

So the copy fixes are dead. Exit (a) does not help them. Exit (b) survives only in the chromatic-choice form, which is
8.21K's route, and exit (c) is open. This is not an Opponent win: 8.21I constrains only the copy strategies. It
also shows that the upward code F_m(π_{>m}) is a level-m code, not a new obstruction.

**Remark 8.21K ((Up) folds into the star-level gap) [SKETCH; in 𝔻4 with the (M)-π-rows the gap itself closes on the
coherent window, and (Up) does not arise (8.24G, 8.24H′ (b))].** The Opponent's reply on a level-(m+1) window is a
per-vertex pattern p_v = u_v↾Y. Lemma 8.21C needs no reference to π_{>m}. Apply it with
V′(β) = {(k_v, Y′, p_v↾Y′) : π_m(v) = β, Y′ ∈ 𝒴}. Since p_v is per vertex, this is a direct application of Lemma
8.17, not of 8.21C verbatim. This is within capacity when every Y′ ∈ 𝒴 has size ≤ ℵ_{m−1} and
|𝒴| ≤ ℵ_m. It then folds any upward code together with the level-m code.

So the upward regress is not an independent obstruction. It is the same as 8.19H's confinement requirement: the
star's traces must lie in ≤ ℵ_m ground sets of size ≤ ℵ_{m−1}. The step "witness arms realise the refined pairs" is
the unwritten part of 8.19H, so this inherits 8.19H's gap. [F12] also says that 8.14(b) suffices for the Opponent when traces have size ℵ_m. That is false in general:
8.14(b) beats only traces that contain the whole coding set (8.19H, restricted sharpness). Other traces of size ℵ_m
need the ω1-valued (AD^G_m) reversed, which for m ≥ 3 cannot be clique-robust (8.19J) (Referee 9).

**The other items of [F12], checked briefly.**
- **§0 O1 (nesting) [PROVED; trivial].** It is incorporated in 8.21.6.
- **§0 O2.** This is 8.21D, found independently.
- **§0 O3 (shift attack) [computation PROVED; the necessity of (Stat-agree) is SKETCH].**
  - Let the Opponent reply at ζ with u_v(ζ) = code⟨E_v(F_n(ζ))⟩_n. An edge is unseparated on a region a iff
    F_n[a] ⊆ agree(E_x, E_α) for every n.
  - With F_0(ζ) = ζ + 1, the region a = agree(E_x, E_α) is separated whenever it has a maximum, and so is any
    a ⊆ agree that contains that maximum. This fails for a proper subregion whose maximum + 1 is still in agree
    (Referee 9).
  - This is consistent with 8.21C: confined small traces fold the shift pattern as well. So O3 is a second face of
    8.21D. Small agreement alone does not suffice. Survival needs agreement sets closed under the F_n, which is the
    (Stat-agree) question.
- **I1 ((Full⁺_m)) [reduction SKETCH; forcing HOPE].**
  - (AD*_m) gives (Full⁺_m) without (Stat-agree): take Z = G′_F and e = E^F.
  - In §§8.6–8.17, G^{(m)} enters through four things:
    - H^π-adjacency;
    - (Club-χ), via 8.17A;
    - the colourings c^{(m)}_ζ above π_m;
    - the stars of 8.9(c), via 8.17B.

    d^{m+1} and the heights do not depend on π_m.
  - So any Z with (Club-χ) in W, countably chromatic initial segments and an e of small agreement on Z-edges plausibly
    replaces G^{(m)} in the E-slot. Z need not be tied to C⃗, and then [QAD] Lemma 3 does not apply. I have not
    checked this against 8.9(c)'s proof.
  - By 8.21B(e), R cannot add (Z, e). They must be added before P. The fullness cost for a general (Z, e) follows by the same restriction to ω_m as in
    8.21B(d).
    Forcing them is p1175ehfull's question and is not pursued here.
- **I2 (g-first) [SKETCH].**
  - For a π-reading rule with |Y| ≤ η, ⟨g_t⟩_{t∈Y} is a sequence of at most η subsets of ω_{m+1}. P × R adds none
    (8.21B(e)), so some condition decides it, and the fusion can start below that condition with g in x. This removes
    the first and third bullets of 8.19H's gap for such rules.
  - The second bullet stays. [Y]^{≤ℵ_{m−1}} has size λ when |Y| = η (cf η = ω), so 8.21C still needs the traces
    confined to ≤ ℵ_m ground sets. That is 8.21D's problem and [F12]'s (A_Z).
  - Whether the Opponent loses nothing by using only rules with |Y| ≤ η rests on [R] 3C.8(b). That is p1175reply's
    part and is not checked here.
- **I5 R1.** Consistent with 8.21B(d) and 8.21G: on the E6 side, both of Row's cleanings that are proved costly cost
  exactly fullness of EH(ω_m, ω). The reversal statement is not checked here (p1175ehfull).

### 8.22 Referee record (phase 6)

**Referee 8** (blind, Opus 5.5, read-only, no web) on §8.21.1–8.21.6.
- Verdicts:
  - 8.21B(a), (b), (c) and (e): CORRECT.
  - 8.21B(d): CORRECT WITH FIX. W must contain the c^{(m)}_ζ.
  - 8.21C: CORRECT.
  - 8.21D: CORRECT, with two nits. χ(G‴) ≤ ℵ_m outright; the Z-version needed rephrasing.
  - The consequence of 8.21D: CORRECT WITH FIX (wording).
  - 8.21E: CORRECT.
  - 8.21G: CORRECT modulo 8.9(c).
  - 8.21H computation: CORRECT WITH FIX. It needs m ≥ 2 and E of §8.6 or E^F type. Only |A_x ∩ P_m| ≤ ℵ_{m−1} holds; J¹_x can have size ℵ_m.
- Overclaims, all fixed in the text:
  - 8.21.5(3): (Rich_m) as stated gives no confinement.
  - "does not pay fullness" now reads "not known to pay".
  - 8.21E's hypotheses were restored in 8.21.5(2).
  - 8.21.5(1) now says "sufficient form". Its W_η case is marked as resting on a SKETCH.
  - "Reg^{m+1} essential" is now restricted to the two regions. The bounded-star sentence is marked HEURISTIC.
  - After 8.21G: for Reg^{m+1} only the F-factor cost is proved.
  - (TA_m) handles confinement only. Its failure is a club-χ-a.e. form of the reversed (AD^G_m).
  - 8.21.1's "cannot" now rests on the 8.21H SKETCH.
  - The shift-map bullet was false in one direction: the ω-valued form implies the ω1-valued form.
  - Fullness is consistent at m = 1 (L) as well as at m = 2.
  - "Cofinally many m" is no difference from (Q-AD).
  - "[QAD] Lemma 3 / Cor 3.2 do not constrain" now reads "do not apply as stated".
- Labels: honest apart from the overclaims above.

**Referee 9** (blind, Opus 5.5, read-only, no web) on §8.21.7.
- Verdicts:
  - 8.21I: CORRECT (nit: max ∅ = 0).
  - 8.21J, preamble and (iii): CORRECT.
  - 8.21J (i) and (ii): CORRECT WITH FIX. A countably-valued c-label can be recoded by Row into ω, which gives stars
    at levels in c. So the label must also carry ι_N(π_{<N}(v)). Applied.
  - O3 computation: CORRECT WITH FIX (restrict to a ∋ max agree). Applied.
  - O1 nesting: CORRECT.
- Overclaims, all fixed:
  - the 8.19I parenthetical on exits (a) and (b);
  - "small agreement without confinement loses";
  - 8.21K's "8.14(b) suffices for traces of size ℵ_m", which contradicts 8.19H and 8.19J(c);
  - the V′ triples and the Lemma 8.17 application.
- I1 and I2 are within their labels. The bullets 1 and 3 of I2 are confirmed, with the count λ = ℵ_ω^{ℵ_{m−1}}.

### 8.23 Phase 7: a conditional for the π-reading replies

*Written 1 Jan 2027 from about 17:15 CET. [RE] = REPLY.md.*

*Route.* 3C.8 (c) and 3C.7 (d) are refuted ([RE] 3D.2; [O5] Proposition S), so the ⊴-arms are dropped. The route is
[RE] Theorem 3D.3. ◇ guesses the top's row and reply on W′(ν). Matching uses exact windows M_z(v) = J_{vα} ∩ W′(ν),
and the arms are (U2)-arms. [RE] 3D.5 lists what then remains for ⊩ (RL^π):
- (R0): F4's (Stat) and (Sp);
- (R1.1): the label transfer, by 8.17B;
- (R1.2): cone liveness and the parity cleaning of the old layer;
- (R1.3): the pattern transfer on the window.

This section handles the π-reading part of (R1.3), at the star level.

#### 8.23.1 The chain, with status (cited, not redone)

1. Rows: Lemma 8.1 (any E), with §8.6's free coordinates π. Faults: none, by [RE] 3C.1 (W). Commitments: Lemma 8.9
   (a) covers any E-data.
2. Stars and late θ*: Lemma 8.9 (c) and Corollary 8.17B. These are PROVED modulo [G] §8.8 and, in W_η, the remark
   after 8.17B.
3. Windows: [RE] 3C.3 (b), J_{xα} ⊆ W′(ν). This needs (Sp), so it is (R0).
4. ◇-reduction: [RE] Theorem 3D.3. (LIVE^ex_f) at one m ≥ max(1, n_0(κ)) and one β ∈ N(θ*_m) gives a targeted match
   at the top. Densely many such tops give ⊩ (RL^π), and then the fixed rows win ([RE] 3C.4, last step).
5. LIVE^ex splits as (R1.1) + (R1.2) + (R1.3) ([RE] 3D.5).
6. Lower levels: for a π-reading rule, the levels below the star fold into Row's labels (8.19F, [RE] 3C.5 (c)).
7. Upper levels: the copy strategies are impossible (8.21I–J).

What follows replaces the confinement of 8.19H/8.21K at level m by one game-free hypothesis on (G^{(m)}, F_m).

#### 8.23.2 A correction to Remark 8.21H

**Observation 8.23A [PROVED].** χ(G^{(m−1)} ⊗ G^{(m)}) ≤ χ(G^{(m−1)}) ≤ ℵ_m. So the tensor product never has
(Club-χ) at μ = ℵ_m, and the two-level choice of 8.21H cannot be run as sketched there.

*Proof.* Colour (β′, β) by a proper colouring of G^{(m−1)} at β′. Adjacent pairs have adjacent first coordinates.
G^{(m−1)} lives on ω_m. ∎

So the tensor-product route to Reg^m is closed (only that route is refuted). Definition 8.23B handles Reg^m instead, by letting block m carry level-m
data. This is [F12] I1's placement, extended.

#### 8.23.3 Paired rows

**Definition 8.23B.** Let I ⊆ ω ∖ {0, 1} (Referee 10: block 1 carries no E-slot, so (ii) below needs m ≥ 2) and F_m: ω_{m+1} → ω^{ω_{m+1}} (m ∈ I). In Lemma 8.1, let the E-datum of block j
be the pairing (an ω-valued code) of up to three components:
- §8.6's E^{j−1} (from π_{j−1});
- if j − 1 ∈ I, E^{F_{j−1}} of Definition 8.21A (from π_{j−1});
- if j ∈ I, F_j(π_j(v))↾ω_j.

Each block has finitely many components, so the values stay in ω. For m ∈ I and β, θ < ω_{m+1} put

  a_m(β, θ) = agree(F_m(β), F_m(θ)) ∩ (ω_m ∪ [0, min(β, θ)]).

**Lemma 8.23C (the E-regions are F-controlled) [PROVED].** Let m ∈ I and let (x, α) be a level-(m+1) H^π-pair with
π_m(x) = β < θ = π_m(α) and {β, θ} ∈ G^{(m)}. Then:
- (i) at a block-(m+1) coordinate ζ > h* = max(h_x(m), h_α(m)), z_x = z_α at ζ implies ζ ∈ a_m(β, θ);
- (ii) at a block-m coordinate ζ above both (m−1)-heights, z_x = z_α at ζ implies ζ ∈ a_m(β, θ).

Lemma 8.1, 8.9 (c), 8.17B and the window bound |J| ≤ ℵ_m hold for these rows.

*Proof.*
- (i) The E^{F_m} component decides the coordinate, as in 8.21B (a). For min < ζ ≤ max the parity differs. For
  ζ > max, c^{(m)}_ζ is proper on the edge. For ζ ≤ min, agreement forces F_m(β)(ζ) = F_m(θ)(ζ).
- (ii) Equal pairings have equal third components, so F_m(β)(ζ) = F_m(θ)(ζ) with ζ < ω_m.
- The rest: Lemma 8.1 allows any E, and 8.9 (a) covers any E-data. Lemma 8.1 (b) needs |S_{xα}| ≤ ℵ_m, which holds
  because S_{xα} ⊆ [0, β]. ∎

Extra components only shrink agreement sets. So every earlier bound in §§8.6–8.21 survives, and Reg^m, Reg^{m+1} ⊆ a_m.

#### 8.23.4 The hypothesis

For g: ω_{m+1} → ω1^{ω_{m+1}} put

  G_{F,g} = {{β, θ} ∈ G^{(m)} : g(β)↾a_m(β, θ) = g(θ)↾a_m(β, θ)}.

**(RA_m) (robust agreement, list form), in a model W.** There is F ∈ W with the following property. For every sequence
⟨g_i : i < ω_m⟩ ∈ W of maps ω_{m+1} → ω1^{ω_{m+1}} and every club D ⊆ ω_{m+1} in W, D is not a union ⋃_{i<ω_m} C_i in
which each C_i is independent in G_{F,g_i}.

*Single form.* When all g_i are equal, this says χ(G_{F,g}↾D) > ℵ_m for every club D.

**Remarks 8.23D [PROVED unless marked].**
- (a) *Game-free.* (RA_m) mentions only G^{(m)}, F and ω1-valued maps on ω_{m+1}. Every object in it is coded by a
  subset of ω_{m+1}. So, as in 8.21B (e), it holds in L[K] iff it holds in L[K][G_P × G_R], and in W_η iff in
  W_η[P^η × R^η]. This matters: the Opponent's g lives in V*, and V* has no new ones.
- (b) *Strengthens (Club-χ).* Constant g_i give (Club-χ) for G^{(m)} (8.17A).
- (c) *It contains the shift condition.* Apply (RA_m) to the shift readers g(β)(ζ) = code⟨E^{F}_β(s_n(ζ))⟩_n. The
  edges whose a_m is closed under the s_n inside the agreement set must have (Club-χ). This is a form of [F12] O3's
  (Stat-agree) (no equivalence is shown), and by [RE] 3D.4 (b) the shift is a π-reading rule.
- (d) *Small agreement is not required.* The window bound needs only S_{xα} ⊆ [0, β]. So (RA_m) does not include
  |a_m| < ℵ_m. With that clause added, it implies fullness of EH(ω_m, ω) (8.21B (d)). Without it, no cost is known:
  8.21B (d)'s derivation needs bounded agreement. Whether (RA_m) implies fullness is open.
- (e) *The ω_{m+1}-valued strengthening is false.* Replace ω1 by ω_{m+1} as the value set, for instance by allowing ℵ_m
  reply columns at one coordinate. Take g(β)(ζ) = β. It kills every edge with a_m ≠ ∅. The remaining edges are
  properly ω-coloured by F(·)(0). So (RA_m) cannot absorb π-readers that use ℵ_m first coordinates separately (see
  8.23.6 (iii)).
- (f) *Relation to (Q-AD) [not known].* I know of no implication between (Q-AD_m) and (RA_m), in either direction.

#### 8.23.5 The list chromatic choice

**Lemma 8.23E [PROVED; ZFC].** Let D ⊆ ω_{m+1}. Let X be a set of indices, with graphs G_i (i ∈ X) on ω_{m+1} and
V: D → P(X). Suppose D is not a union ⋃_{i∈X} C_i in which each C_i is G_i-independent. Then some θ ∈ D has the
following property: for every i ∈ V(θ) there is β ∈ N_{G_i}(θ) ∩ θ ∩ D with i ∈ V(β).

*Proof.* Otherwise pick, for each θ ∈ D, some i(θ) ∈ V(θ) that no G_{i(θ)}-neighbour β ∈ θ ∩ D has in V(β). Put
C_i = {θ : i(θ) = i}. Suppose β < θ both lie in C_i and are G_i-adjacent. Then i = i(β) ∈ V(β) with
β ∈ N_{G_i}(θ) ∩ θ ∩ D, which contradicts the choice of i(θ). So each C_i is G_i-independent, and D = ⋃ C_i. ∎

Lemma 8.17 is the case G_i = G, and 8.21C is the case of static refinements of V.

#### 8.23.6 The conditional

**Definition.** Let Y ⊆ η. A reply u̇ is *level-m π-reading on Y* (uniform in the first coordinate) if there are maps
G_ξ: η × ∏_{j≤m} ω_{j+1} → ω1 (ξ ∈ Y) with u_v(c, ξ) = G_ξ(k_v, π_{≤m}(v)) for all v, c and ξ ∈ Y. It may be
arbitrary at ξ ∉ Y. This is Definition 8.19C, uniform in c, and allowed to read k and π_{<m} as well.

This includes 8.14 (b)'s level-m coding in [RE] 3C.5 (b)'s uniform form, the neighbour indicator (8.19D) and the shift
(8.23D (c)). It does not include [OPP4] E3's echo, whose tag Ω_m(c, ξ) = ht_m(c) depends on c through ℵ_{m+1} classes
(Referee 10).

**(Geo_m), the interface with (R0)/(R1.2) [assumed, not proved here].** After the kills of F4 and the parity
cleaning, the agreement set A_{xα} of every candidate of the task cone at each ν ∈ T_a (measured against the final
top row; a large-min-C-cofinal set of candidates suffices) lies in the union of:
- Z_0, the block coordinates of P_{<m} and their copies under the copy clause, a fixed set of size ≤ ℵ_{m−1};
- the block-m coordinates below max(h_x(m−1), h_α(m−1));
- the E-regions of Lemma 8.23C, that is block m above the (m−1)-heights and block m + 1 above h*;
- the images of the last two items under the copy maps, assumed index-preserving, with agreement at a copy
  implying agreement at its source;
- a countable set Π_α that depends only on the top's ρ-data, such as χ(m).

In words, the old layer below the m-heights contributes nothing beyond copies of these.

**Theorem 8.23F (conditional) [PROVED modulo (R0), (R1.2), (Geo_m), the stabilisation of the δ-refined sets V^m_δ
(see (4)), and the inputs of 8.17B and Theorem 3D.3].**
Work in L[K]. Let I be infinite, and let (RA_m) hold for m ∈ I, with witnesses F_m ∈ L[K]. Let Row play the π-rows
with the paired E-data of 8.23B. Let u̇ be level-m π-reading on Y for some m ∈ I. Then the fusion can be run so that every top α
whose label κ has n_0(κ) ≤ m has the following property. There is β ∈ N(θ*_m) whose (U2)-arms x of the task (m, ℓ, β)
with h_x(m−1) ≤ δ, for some δ ≥ h_α(m−1), satisfy u_x(c, ξ) = u_α(c, ξ) at every window point (c, ξ) ∈ J_{xα} with ξ ∈ Y. If in addition every window coordinate
lies in Y, then α gets a targeted match. So 8.19H's claim (the level-m part of the reply does not block) holds for
uniform rules, with (RA_m) in place of its confinement hypothesis.

*Proof.*
- *(1) The rule is a ground object.* ⟨G_ξ : ξ ∈ Y⟩ is an η-sequence of functions with domain of size ≤ η, so it is coded
  by a subset of η. P × R adds none (8.21B (e), or the (ℵ_ω + 1)-strategic closure of P × R, Referee 8). So some
  q_0 decides it, and the fusion runs below q_0 with ⟨G_ξ⟩ in the SCP parameter x. This removes items 1 and 3 of
  8.19H's gap (the λ-sequence, and deciding g before θ*), as in 8.21.7 on [F12] I2.
- *(2) Row's labels.* Apply 8.17B to ℓ(v) = ⟨k_v, ι(π_{<m}(v))⟩ < ω_m. This is a labelling of level ≤ m, since
  n_0(κ) ≤ m. Same-ℓ pairs have equal k and π_{<m}. On a star with index ℓ, u_v(c, ξ) = G_ξ(ℓ, π_m(v)) =: g^ξ_ℓ(π_m(v)).
- *(3) Packaging.* For ζ < ω_{m+1} let Σ(ζ) be the countable set of coordinates ξ that are:
  - the block-m coordinate ζ (if ζ < ω_m);
  - the block-(m+1) coordinate ζ;
  - their images under the copy maps.

  Put g_ℓ(β)(ζ) = code⟨g^ξ_ℓ(β) : ξ ∈ Σ(ζ)⟩ ∈ ω1 (CH). The rest of the window is handled by static tags:
  - t_ℓ(β) = g_ℓ^·(β)↾(Z_0 ∪ Π_α), with ≤ ω1^{ℵ_{m−1}} = ℵ_m values;
  - for δ < ω_m, p_{ℓ,δ}(β) = the pattern on the block-m coordinates below δ and on their images under the copy
    maps (≤ ℵ_{m−1} coordinates, by index preservation), also ≤ ℵ_m values (Referee 10 fix).
- *(4) The late choice.* At step (3) of 8.17B (the top's ρ-data, hence Π_α, are early: [OPP4] G1), use Lemma 8.23E in
  place of Lemma 8.17. The setting is D_m, the indices X = {(ℓ, δ, t, p)} (|X| = ℵ_m), and G_{(ℓ,δ,t,p)} = G_{F_m, g_ℓ}.
  Let
  V′(β) = {(ℓ, δ, t_ℓ(β), p_{ℓ,δ}(β)) : ℓ ∈ V^m_δ(β)}.
  Here V^m_δ(β) is the stabilised set of labels of the task (m, ℓ, β) whose witnesses have h(m−1) ≤ δ. These are ℵ_m
  refinements per β. Their stabilisation is assumed within Lemma 8.8's capacity, as in 8.19H (SKETCH there). If
  (Geo_m) is strengthened so that the block-m part below the (m−1)-heights consists of copies of Z_0, δ is not needed.
  - Lemma 8.23E's hypothesis is (RA_m) for the family ⟨g_ℓ⟩ re-indexed by X, in L[K] (the club D_m is in L[K]).
  - It gives θ*_m such that, for every (ℓ, δ, …) ∈ V′(θ*_m), some β ∈ N_{G_{F,g_ℓ}}(θ*_m) has ℓ ∈ V^m_δ(β) and the
    same tags.
- *(5) The match.* Let r′ decide the top's label ℓ and its row. Take δ ≥ h_α(m−1). The top realises its own entry
  (R1.1, (U2) stability), so (ℓ, δ, t_ℓ(θ*), p_{ℓ,δ}(θ*)) ∈ V′(θ*). Let β be as in (4), and let the task
  a = (m, ℓ, β) supply (U2)-arms x with h_x(m−1) ≤ δ (from the δ-stabilisation, jointly with (R1.2)'s parity cone). By (Geo_m) and Lemma 8.23C, every
  point of J_{xα} is one of the following:
  - in Z_0 ∪ Π_α, where the tags agree;
  - a block-m point below δ, or a copy of one, where p agrees;
  - in Σ(ζ) for some ζ ∈ a_m(β, θ*), where g_ℓ(β)(ζ) = g_ℓ(θ*)(ζ) because {β, θ*} ∈ G_{F,g_ℓ}.

  So u_x = u_α at every window point with ξ ∈ Y. This holds for every such candidate. If all window coordinates lie
  in Y, LIVE^ex(ν, a, ·) therefore fails at no ν at which candidates exist, and Theorem 3D.3 gives the targeted
  match. ∎

**Remark 8.23F′ (why the theorem is a component, not a win) [PROVED].** Let u̇ read only (k_v, π_{≤m_0}(v))
everywhere. At any star level m′ > m_0 with m′ ≥ n_0(κ), Row's label ⟨k, ι(π_{<m′})⟩ (with 8.19F's per-vertex level n(v)) gives same-label star pairs with u_x = u_α at every
point. So 8.9 (c) and 8.17B already give a targeted match, with no hypothesis on G^{(m)}. Hence the π-readers that
matter read unboundedly many levels, for example [RE] 3C.5 (b)'s coding ι_j(π_j(v)) on every block j. At star level m
such a reader is level-m π-reading on Y = blocks ≤ m only. On block m + 1 it reads π_{m+1}, and on the copies in
higher blocks it reads π_j. So 8.23F handles its level-m component, and the rest is (Up) below.

**What 8.23F does not cover [SKETCH unless marked].**
- (i) *Upward π-reading, (Up).* Some replies read π_j with j > m at window coordinates in blocks ≥ m + 1: the
  E-region of block m + 1 itself, and its copies in higher blocks. An example is [RE] 3C.5 (b)'s coding ι_j(π_j(v)) on
  every block. Against 8.21I's label, arms and tops differ at infinitely many such j, because their tails are not
  eventually equal [PROVED, for same-label G^{(m)}-adjacent pairs: if π(x) ≈ π(α), then π_m(x) = F^{hat}_m(π_{>m}(x)) = π_m(α), with
  8.21I's hat map F^{hat}_m, not 8.23B's F_m]. On such copies the reply is a per-vertex pattern, not a
  function of β, so (RA_m) does not apply.
  - 8.21K's fold needs confined traces. In block m + 1 confinement is impossible (8.21D).
  - So 8.21K's remark that "(Up) folds into 8.19H" does not survive with (RA_m) in place of confinement. (Up) is a
    separate open item of (R1.3), inside the π-reading family.
  - *What (Up) asks [HEURISTIC].* For the block-local coding, Row needs ι_j(π_j(x)) = ι_j(π_j(α)) on the block-j part
    of the window, for every j > m with π_j(x) ≠ π_j(α).
    - At level j no graph links π_j(x) to θ*_j, so no chromatic choice at level j applies. The level-j stars are
      other pairs.
    - Row's only handle is the choice of the arm's ≈-class. Against 8.21I's label, π(x) agrees with r([π(x)]) above
      N. So Row needs a class K with r(K)_m = β and r(K)_j in the ι_j-pattern class of θ*_j for all j > m.
    - ◇ supplies the patterns at stage ν ([RE] 3D.3). Whether such a class exists depends on the Opponent's r. I
      found neither a proof nor an r that defeats it.
- (ii) *Other data.* Replies that read heights, C⃗ or walk data on A belong to [O6] ([RE] 3D.5).
- (iii) *Non-uniform first coordinates.* Some rules that depend on c are not absorbed by any (RA)-type
  hypothesis [PROVED for these]: for example, an injective coding of π_m across a fixed post-kill first factor of size
  ℵ_m makes the packaged g injective, which 8.23D (e) rules out for every F. Rules whose dependence on c factors through
  countably many classes are covered by the same packaging.
- (iv) *(Geo_m).* It is an assumption about what (R0)/(R1.2) leave in A. If the old layer below the m-heights keeps
  agreement points that are neither copies of the E-regions nor confined, the π-reader codes there, and (RA_m) does
  not reach them.

#### 8.23.7 The cleanest statement, and the converse

**Corollary 8.23G (the conditional in one line) [PROVED modulo the same inputs].**

(R0) + (R1.2) + (Geo_m) + (RA_m) for infinitely many m ⇒ at every star level m ∈ I, the level-m component of every
uniform π-reading reply is met on the designated arms' windows.

This closes 8.19H only for uniform rules, with (RA_m) + (Geo_m) + the δ-stabilisation in place of confinement, and only
for arms with h(m−1) ≤ δ. Row's win against the π-reading family needs (Up) in addition, because of Remark 8.23F′. The
full reply layer also needs [O6]'s part of (R1.3). I do not have

"(R0) + (R1.2) + X_m ⇒ Row wins against π-reading replies"

for any X_m about G^{(m)} alone. (Up) concerns π_j for j > m on the copies, so no level-m hypothesis reaches it by the
present argument.

(RA_m) is as weak as this route allows, in the following limited sense (necessity is argued for the single form only):
- It is needed in the single form for every single π-reader that this route must beat. If some g makes
  χ(G_{F,g}↾D) ≤ ℵ_m, then Lemma 8.23E cannot be run with it.
- It is not needed in any stronger form: the list form is what Lemma 8.23E uses.
- It is not known to cost fullness (8.23D (d)).

It is not a standard principle. It is a robust (Club-χ) for the F-agreement subgraphs of G^{(m)}, and its failure is
a list-decomposition of G^{(m)} along agreement sets ([F12] I2's (A_Z), in list form).

**Converse [PROVED where marked].**
- (a) If the rows clean Reg^m on every K_m-edge, or (AD*_m) is used, fullness at ω_m follows (8.21B (d), 8.21G).
  Contrapositively, non-fullness at ω_m refutes those two cleanings. It is not known to refute (RA_m) without its small
  agreement clause, since 8.23D (d) needs bounded agreement.
- (b) An Opponent fold of an ℵ_m-valued invariant (for instance a colouring of EH(ω_m, ω), or a list partition
  witnessing the failure of (RA_m)) gives a label of level m. So it bites only at the least star level. Row moves to
  m + 1 (E2 (ii)) [PROVED: the label-level count of 8.9 (c)]. So "non-fullness at all large m ⇒ the π-rows lose" does
  not follow from label folding. It would need replies that defeat every level above the label, which is
  p1175adg's reversal question. I claim nothing there.

### 8.24 Phase 7b: the (M)-π-rows in 𝔻4, and the key check of [F13] I4

*Written 1 Jan 2027 from about 17:35 CET, after the coordinator's FABLE13 input. [F13] = p1175ideas/IDEAS-FABLE13.md
(refereed: p1175ideas/review/REFEREE-FABLE13.md). [EH] = EHFULL.md (two blind referees). [FR] =
../../p1175h/notes/FREE.md.*

*Setting.* Work in 𝔻4, with V* = W_η[P^η × R^η]. For m ≥ 1, let H_m be the graph of Q(ℵ_m) on ω_{m+1}, and let
z^{(m)}_β: D_β = β × ω_m → E* ⊆ ω be [ELC]'s matrix rows. For β < θ, J_{βθ} = {j ∈ D_β : z_β(j) = z_θ(j)}.

Inputs, cited and not redone:
- (M1) [F13] I2(⇒), [EH] Prop 1.3: every H_m-edge has |J_{βθ}| < ℵ_m.
- (M2) [EH] Theorem 2A.1, with Theorem 2.5 and Cor 2.6: (M^{<ω})^{club}_{ℵ_m}, in the club, H-edge form, for patterns
  on D_a^{<ω}, together with its set-valued choice (Cor 2.6's proof run over Theorem 2A.1; Cor 2.6 itself is stated for
  u: D_β → θ). It holds in W_η and V* for every m ≥ 1, and it contains (M^{≤2})
  and (Club-χ)(H_m).
- (M3) [ELC] 2.5(b): each H_m↾(ζ + 1) has a proper ω-colouring c^m_ζ in W_η.
- (M4) [EH] Prop 2B.1: the pull-back maps of v have canonical names fixed by any condition with γ_p ≥ v. These are b,
  the slice, the copy injections, ψ_v, the split points h_v and the block coding. So patterns do not depend on the
  fusion.
- (M5) *Covering*, [F13] I4's claim that the coherent part of J_{xα} lies in the pull-back of J_{βθ*}. The coordinator
  reports that p1175ehfull settles it. Its file did not yet contain it at 17:35 CET. Lemmas 8.24B and 8.24E below
  prove the form used here, as an independent cross-check. The conditional may cite either.

§8.23's (RA_m) route is for G^{(m)} in L[K]. In 𝔻4 it is superseded; its list hypothesis holds for H_m (8.24H′ (a)).

#### 8.24.1 The rows

**Definition 8.24A ((M)-π-rows: [F13] I4 with a pairing).** For m ≥ 1:
- fix a bijection b_m: ω_{m+1} → ω_{m+1} × ω_m, and let C_m = {β ≥ 1 : b_m[β] = β × ω_m}, a club;
- for a vertex v with β = π_m(v), put
  - F^m_v(ζ) = 2·z^{(m)}_β(b_m(ζ)) if b_m(ζ) ∈ D_β, and 2·c^m_ζ(β) + 1 otherwise (ζ < ω_{m+1});
    [Referee 16: c^m_ζ(β) needs β ≤ ζ. For β ∉ C_m and ζ < β with b_m(ζ) ∉ D_β, put the value 1. The case β ∈ C_m is
    unaffected, and so is every use in §§8.24–9.]
  - σ^m_v(ζ) = z^{(m)}_β(0, ζ) for ζ < ω_m (the slice), and 0 if β = 0.

In Lemma 8.1 (I = ω ∖ {0}), block j + 1 (j ≥ 1) gets the E-datum E^j_v(ζ) = ⟨F^j_v(ζ), σ^{j+1}_v(ζ)⟩, where σ^{j+1} is
read on ω_{j+1} ⊆ ω_{j+2}. Both components are ω-valued. The targets are

  T^M_a = {b < a : {b, a} ∈ H, lev(b, a) = m + 1 for some m ≥ 2, π_m(b), π_m(a) ∈ C_m, {π_m(b), π_m(a)} ∈ H_m}.

The commitments are those of Lemma 8.9 (a).

So block m + 1 carries levels m (F^m) and m + 1 (σ^{m+1}), and block m carries levels m − 1 and m. One H_m-adjacency
controls the E-parts of both blocks m and m + 1.

**Lemma 8.24B (the E-parts pull back into J) [PROVED from (M1), (M3) and Lemma 8.1; cross-check of (M5)].** Let
(x, α) ∈ T^M have level m + 1. Let β = π_m(x) and θ = π_m(α), put β′ = min and θ′ = max, and let
A = agree(Φx, Φα).
- (i) If ζ ∈ A ∩ P_{m+1} with ζ > max(h_x(m), h_α(m)), then ζ < β′ and b_m(ζ) ∈ J_{β′θ′}.
- (ii) If ζ ∈ A ∩ P_m with ζ > max(h_x(m−1), h_α(m−1)), then (0, ζ) ∈ J_{β′θ′}.
- (iii) |J_{xα}| ≤ ℵ_m, and Lemma 8.9 (a) holds for these rows (no move is faulty).

*Proof.*
- (i) Equal values 2·⟨d, E⟩ give equal F^m-components.
  - For ζ < β′: both are even, because β, θ ∈ C_m. So z_β(bζ) = z_θ(bζ), that is, b(ζ) ∈ J.
  - For β′ ≤ ζ < θ′: one is odd and the other even.
  - For ζ ≥ θ′: both are odd, and c^m_ζ is proper on the edge {β, θ} ⊆ ζ + 1.
- (ii) Equal pairs give equal σ^m-components, with (0, ζ) ∈ D_{β′} since β′ ≥ 1.
- (iii) By (i), S_{xα} ⊆ b^{-1}[J_{β′θ′}], which has size < ℵ_m by (M1). Lemma 8.1 (b) then applies. Lemma 8.9 (a)'s
  proof does not read E. ∎

**Lemma 8.24C (8.9 (c), [FR] F.4 and 8.17B with Z_m = H_m) [PROVED modulo [FR] F.4's inputs, (M1) (via 8.24B (iii)),
(M2), (M3), and the W_η form of 8.17B, which is SKETCH (remark after 8.17B): FREE's task set X must list all β, and
θ* must be taken out of x, as 8.24H (2) does].** Lemma
8.9 (c), [FR] Theorem F.4 (a)–(c) and Corollary 8.17B hold for the (M)-π-rows at every m ≥ 2. G^{(m)} is replaced by
H_m↾C_m, and the clubs D_m of 8.17B are taken inside C_m.

*Proof.* G^{(m)} enters [FR] §§3–5 (and GUESS §§8.6–8.8) in exactly four places:
- [FR] l. 116, the ground ω-colourings of G^{(m)}↾ζ. Use (M3).
- [FR] l. 377–379 and 8.17B (3), χ(G^{(m)}↾D) > ℵ_m on clubs. Use (Club-χ)(H_m) from (M2). [FR] Lemma F.2 only
  supplied that bound. (At ℵ_ω this adds nothing, since J* = [2, ω). At other ℵ_δ nothing is claimed: for limit m,
  ℵ_m is singular and there is no H_m.)
- [FR] l. 462, the windows. Use 8.24B (iii).
- The adjacency in the targets. Use T^M.

The heights, stable classes, tasks and the levels of arms concern only P-data and β as an ordinal ([FR] 5.5). This
agrees with §8.10 (T^χ) ("only χ(Z_m) > ℵ_m and the homomorphism are used"), here with the club form. Since
β_m, θ*_m ∈ D_m ⊆ C_m, the arms of the star lie in T^M_α. ∎

#### 8.24.2 Chains, the incoherent zone, (Clean_m)

The copy clause has the form of [EH] 2B.1: R_j(v)(ζ) = 2·R_{j−1}(v)(κ^j_v(ζ)) + 1 for ζ ≤ h_v(j − 1), where
κ^j_v(ζ) = e^{j−1}_v(ξ^v_ζ). κ^j_v is injective ([COF] 5.1 (iii)). Only three facts are used:
- targets lie in earlier blocks;
- each κ^j_v is injective;
- each copy has the form 2·(source value) + 1.

So [COF] 5.2's variant, which copies through π_i into P_{<i}, works the same way after the index shift (COF's P_i is
[F]'s P_{i+1}). In COF's own indexing P_{<m} has size ℵ_m, and the fold count below would break.

**Definition 8.24D.** Fix m ≥ 2 and a vertex v.
- *Chains.* For ζ in a block ≥ m + 1, put ζ_0 = ζ and ζ_{i+1} = κ_v(ζ_i). The chain continues while ζ_i lies in a
  block ≥ m + 1 and at or below v's height there. It stops at the first ζ_k in P_{≤m}, or above v's height in its
  block.
  - addr_v(ζ) = (ζ_k, the sequence of blocks visited). By injectivity the address determines ζ, and there are
    countably many block sequences.
  - For ζ ∈ P_{≤m}, addr_v(ζ) = (ζ, ∅).
- *Zones.*
  - Z(v) = P_{<m} ∪ (P_m ∩ [0, h_v(m−1)]), of size ≤ ℵ_{m−1}.
  - The E-endpoints of v are the points of P_m above h_v(m−1) and those of P_{m+1} above h_v(m).
  - For an E-endpoint q: t_v(q) = (0, q) if q ∈ P_m; t_v(q) = b_m(q) if q ∈ P_{m+1} and b_m(q) ∈ D_{π_m(v)}; otherwise
    t_v(q) is undefined.
- *Pairs.* For (x, α) ∈ T^M of level m + 1:
  - a coordinate in a block ≥ m + 1 is *coherent* if its x-chain and α-chain coincide, with the same stop;
  - Inc*_{xα} is the set of non-coherent coordinates in blocks ≥ m + 1;
  - Coh¹_{xα} = {c : ψ_x(c) = ψ_α(c)}.

Inc* contains:
- those of [F] Theorem B's Inc-points whose chains differ, and the points s_u of blocks ≥ m + 2 (Inc-points whose
  chains coincide by accident are coherent and are handled by the addresses);
- the incoherent part of block m + 1's old layer;
- the between-heights points (no agreement there, by parity).

So Inc* is [F13]'s incoherent zone. The complement of Coh¹ is contained in Δ′ ([E] Lemma 8.2).

**Definition ((Clean_m)).**
- Clean(x, α) holds iff A_{xα} ∩ Inc*_{xα} = ∅ and J¹_{xα} ⊆ Coh¹_{xα} (J¹ = the first coordinates of J_{xα}).
- *(Clean_m)*: the fusion of 8.24C, run with the pattern tasks of 8.24H (2), can be arranged so that every top α and
  every live level-m task a = (m, k, β, p) with β ∈ N_{H_m}(π_m(α)) ∩ D_m have an arm x with Clean(x, α).

Clean reads only rows, ψ and ρ. This is [F13] I6's (Clean_m). [F13] asks for ℵ_{m+1} clean arms; one suffices.

**Lemma 8.24E (coherent agreement is E-agreement) [PROVED; cross-check of (M5)].** Let (x, α) ∈ T^M have level m + 1,
and let ζ be coherent with endpoint q.
- ζ ∈ A iff q ∈ A.
- If ζ ∈ A, then q ∈ P_{<m}, or q ∈ P_m ∩ [0, min(h_x(m−1), h_α(m−1))], or q is an E-endpoint of both x and α with
  t_x(q) = t_α(q) ∈ J_{β′θ′}.

*Proof.*
- Along a coherent chain, each step reads R(·)(ζ_i) = 2·R(·)(ζ_{i+1}) + 1 with the same ζ_{i+1} for x and α. So
  agreement passes both ways.
- The stops coincide. A stop above both heights in a block j ≥ m + 2 is separated by d^j, because x and α are
  H_{j−1}-adjacent (Lemma 8.1 (a)). So it is not in A.
- A stop in P_{m+1} lies above both m-heights, and 8.24B (i) applies.
- A point of P_m above exactly one (m−1)-height is separated by parity. Above both, 8.24B (ii) applies. ∎

#### 8.24.3 Patterns and the conditional

**Definition 8.24F (fold and pattern).** Fix m ≥ 2 and a vertex v. fold_m(v) does not depend on β. P_v is defined
when β = π_m(v) ∈ C_m.
- For (c, ξ) ∈ D_v, its address pair is (addr_v(ψ_v(c)), addr_v(ξ)). By injectivity it determines (c, ξ).
- An address with endpoint q is Z-type if q ∈ Z(v), E-type if t_v(q) is defined, and dead otherwise.
- fold_m(v) = ⟨h_v(m−1), the map (a, a′) ↦ u_v on Z-type × Z-type address pairs⟩. It has ≤ ω_m · ℵ_m^{ℵ_{m−1}} = ℵ_m
  values (GCH, m ≥ 2; the slot domains vary with v, so partial functions are counted).
- P_v: D_β ∪ D_β² → ω_m.
  - P_v(t) codes u_v on the address pairs (Z-type, E-type with pull-back t) and (E-type with pull-back t, Z-type):
    ℵ_{m−1} slots with ω1 values.
  - P_v(s, t) codes u_v on the countably many address pairs of E-types with pull-backs s and t.
  - Slots are indexed by addresses, not by coordinates. Coordinate-indexed codes would have η^{ℵ0} > ℵ_m values.

By (M4), fold_m(v) and P_v are names determined by v and u̇ alone.

**Lemma 8.24G (pull-back) [PROVED from 8.24B, 8.24E].** Let (x, α) ∈ T^M have level m + 1, and write
J = J_{β′θ′}. Suppose fold_m(x) = fold_m(α), Clean(x, α), and P_x = P_α on J ∪ J², read through D_{β′}. Then
u_x↾J_{xα} = u_α↾J_{xα}.

*Proof.* Let (c, ξ) ∈ J_{xα}.
- By Clean, ψ_x(c) = ψ_α(c) =: ξ′. Equality of z_x(c, ξ) = ⟨Φx(ξ′), Φx(ξ)⟩ and z_α(c, ξ) gives ξ, ξ′ ∈ A.
- By Clean, ξ and ξ′ are coherent, or they lie in P_{≤m}. So their addresses are the same for x and α. Since
  ψ_x⁻¹(ξ′) = c = ψ_α⁻¹(ξ′), (c, ξ) occupies the same slot for both.
- Equal folds give h_x(m−1) = h_α(m−1). So Z(x) = Z(α), and P_m has no between-heights part.
- For a coordinate in a block ≥ m + 1, 8.24E shows that its endpoint is in Z, or is an E-endpoint with pull-back in J;
  it is never dead. A coordinate q ∈ P_{≤m} is its own endpoint. If q lies in P_m above the common (m−1)-height, it is
  E-type with pull-back (0, q) ∈ J, by 8.24B (ii). Otherwise q ∈ Z (Referee 11 fix).
- Cases:
  - (Z, Z): the value is read from the fold;
  - (Z, E) or (E, Z): it is read from P(t), t ∈ J;
  - (E, E): it is read from P(s, t), s, t ∈ J.

  All three agree. ∎

**Theorem 8.24H (the conditional) [superseded by Theorem 8.24H* in §8.25, whose only open input is (Clean^{joint}); PROVED modulo (M2), (M5) or 8.24B/E, [FR] F.4's inputs, the pattern-indexed
stabilisation (Lemma 8.8 with ℵ_{m+1} indices (β, p); REFEREE-FABLE13's capacity check), the W_η form of 8.17B
(SKETCH), and (Clean_m) jointly].** Let I_c ⊆ ω ∖ {0, 1} be infinite, and suppose that one fusion can be arranged so
that (Clean_m) holds for all m ∈ I_c simultaneously. This is needed because m(α) is known only after r′ decides
k_α (Referee 11). In V*, every assignment (k, u) against the fixed
(M)-π-rows, targets T^M and 8.9 (a)'s commitments has a targeted match. So Row wins 𝔊^{T,W}_η with these fixed moves
in V*. By Lemma 8.19B and [FR] Prop F.8 (b), Opponent has no winning strategy in W_η⁺. This step is modulo F.8 (b)'s
full-game bullet ([G8] Theorem 1.1, [G] Lemma 5.2). The final model of 𝔻4 is not claimed here: it needs, in addition,
a citation for the λ-strategic closure of the tail.

*Proof.*
- *(1) Labels.* Let m(v) = min{m ∈ I_c : m ≥ max(2, n_0(k_v))}, and ℓ(v) = code⟨k_v, fold_{m(v)}(v)⟩ ∈ [ω_{m(v)−1}, ω_{m(v)}).
  The code is injective on the disjoint union over m.
  Equal ℓ gives equal k, equal m(·) and equal folds.
- *(2) Tasks.* Run 8.24C's fusion for ℓ̇ with tasks (m, κ, β, p, ι), p: D_β ∪ D_β² → ω_m. A realiser forces
  ℓ̇(v) = κ, π_m(v) = β and Ṗ_v = p; by (M4) this concerns v alone.
  - There are ℵ_{m+1} tasks per m, and each V^m(β, p) ⊆ ω_m (Lemma 8.8's capacity).
  - Pattern entries are sets of size ℵ_m, not ordinals. So FREE 5.3's membership argument needs more: the set of
    patterns on D_β^{<ω} has size ℵ_{m+1} (GCH), its ◁-least enumeration lies in M′^{(m+1)}, and
    ω_{m+1} ⊆ M′^{(m+1)}. So tasks are indexed by ordinals < ω_{m+1} (Referee 11).
  - Arrange (Clean_m) for all m ∈ I_c in the same fusion.
- *(3) Late choice.* At 8.17B's step (3), put 𝒜(β) = {(k, p) : k ∈ V^m(β, p)} for β ∈ D_m. The set-valued choice of
  (M2) ([EH] Cor 2.6 for D^{<ω}-patterns) gives θ*_m ∈ D_m with the following property: every (k, p) ∈ 𝒜(θ*_m) has
  some β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ D_m and (k, p′) ∈ 𝒜(β) with p′ = p on J_{βθ*} ∪ J²_{βθ*}.
- *(4) The top.*
  - r′ decides ℓ(α) = κ and Ṗ_α = p*. This is possible because P × R adds no ℵ_m-sequences; P_α has ℵ_{m+1}
    possible values, but it is an ℵ_m-sequence.
  - Let m = m(α) ∈ I_c, so n_0(κ) ≤ m. As in [FR] 5.5, κ ∈ V^m(θ*_m, p*).
  - Take β and p′ as in (3). The tasks (m, κ, β, p′, ι) ran at ℵ_{m+1} stages. Their arms x have ℓ(x) = κ,
    π_m(x) = β, P_x = p′ and lev(x, α) = m + 1, and {x, α} ∈ H ([FR] 5.5). So x ∈ T^M_α.
  - By (Clean_m), some arm is clean with α.
- *(5) The match.* k_x = k_α, fold_m(x) = fold_m(α), and P_x = p′ = p* = P_α on J ∪ J². Lemma 8.24G gives
  u_x↾J_{xα} = u_α↾J_{xα}, and |J_{xα}| ≤ ℵ_m < η by 8.24B (iii).
- Density and the fixed-move transfer finish the proof. ∎

**Remarks 8.24H′.**
- (a) *The (RA)-form in 𝔻4 [PROVED from (M2)].* For maps g_i(β): D_β → ω_m (i < ω_m), no club is a union ⋃ C_i with
  C_i independent in {β < θ ∈ H_m : g_i(β)↾J_{βθ} = g_i(θ)↾J_{βθ}}. Otherwise apply (M)^{club} to
  θ ↦ (i(θ), g_{i(θ)}(θ)).
- (b) *Absorbed.*
  - [RE] (R0) is not used: there is no ◇-guess, no W′(ν) and no 3C.3 (b). It enters only if (Clean_m) is proved via
    F4.
  - (R1.1) is step (4). (R1.2)'s π_m = β holds by task, and its parity cleaning is replaced by (Clean_m).
  - (R1.3) holds on the controlled window for every reply, π-reading or not ([F13] I4′).
  - 8.19H's three gap bullets do not arise.
  - 8.21K's confinement and §8.23's (Up) are not needed, because the patterns are per vertex.
  - The hat labelling (8.21I) constrains only π_{>m}, which nothing here uses. 8.21H is unnecessary.
- (c) *Not used.* (Q-AD), (AD*_m) or (RA_m) for G^{(m)}, the ◇-guesses and the ⊴-arms.

#### 8.24.4 The key check of [F13] I4, decided

**Answer [PROVED as 8.24B, 8.24E and 8.24G, with 8.24H, modulo the inputs of 8.24H other than (Clean_m)].** Yes. Under I3(a) + (M^{≤2}) (form (M2)), the gap of
8.19H/8.21K closes for Reg^m, Reg^{m+1} and all their coherent copies in every block, for every reply. [F13] gave
this 50%. The residue is contained in Inc*_{xα} together with the first coordinates outside Coh¹. Clean is shown sufficient,
not necessary, and (Clean_m) is the stronger statement that the fusion can be arranged.

Three points are used beyond [F13] (design observations, not proved necessary):
- *Fold the (m−1)-height.* This makes Z(x) = Z(α) and removes block m's between-heights zone. Without it, block m's old layer would apparently be a second incoherent zone.
- *Block m's old layer.* It is Z-type for both vertices, at the same coordinates, so it needs no coherence.
- *Address slots.* They are needed for the value count.

**Necessary side [cited].** [F13] I5's echo u_v(c, ζ) = E^{j−1}_v(ζ) forces A ∩ P_j ⊆ agree(E^{j−1}_x, E^{j−1}_α) on
every match with J¹ ≠ ∅. On the controlled part this is automatic (8.24G), so it constrains only accidental agreement
on Inc*. Whether (Clean_m) can fail at all large m so that the Opponent wins is [F13]'s (Acc_m), which is p1175adg's
question. Fullness holds in 𝔻4 ([F13] I1), so no converse goes through non-fullness, and the cost in 8.21B (d) and
8.21G is paid.

#### 8.24.5 Referee record (Phase 7)

**Referee 10 (blind, Opus, read-only, no web) on §8.23.** No item WRONG.
- CORRECT: 8.23A, 8.23D (a), (b), (d), 8.23E, 8.23F′, 8.23.6 (i)'s bracketed claim, Converse (b).
- CORRECT WITH FIX: 8.23C (I ⊆ ω ∖ {0, 1}), 8.23D (c), (e), 8.23F, 8.23.6 (iii), 8.23G, Converse (a).
  - 8.23F needed four things: δ in the statement, the δ-stabilisation in the label, copies below δ in p, and
    (Geo_m) for all candidates.
- Overclaims fixed: the echo is not uniform; "8.19H closed"; "(Stat-agree)"; "does not refute"; the 8.23A follow-up.
  All 18 fixes are applied.

**Referee 11 (blind, Opus, read-only, no web) on §8.24.** No failing step.
- CORRECT: 8.24B (add (M3) to the label), 8.24E, 8.24H′ (a), and the claim that (R0) is not needed.
- CORRECT WITH FIX:
  - 8.24C: the label needs the W_η-form SKETCH of 8.17B, and the J* overclaim is removed.
  - 8.24G: the case of coordinates in P_{≤m}.
  - 8.24H:
    - (Clean_m) jointly in one fusion;
    - level-disjoint label codes;
    - ordinal indexing of the pattern tasks;
    - "ℵ_m-sequence" in place of "ℵ_m values";
    - the final model is not claimed.
  - The Answer: label it modulo 8.24H's inputs other than (Clean_m); write "contained in" for "exactly"; write
    "used" for "needed".
- Nits applied: partial-function counts, fold_m for all v, the Inc* wording, the COF index shift, and the citation of
  the set-valued choice.
  All 18 fixes are applied.

### 8.25 Phase 8: the two technical inputs of 8.24H proved, and the exact remaining hypothesis

*Written 1 Jan 2027 from about 18:00 CET. Notation as in §8.24. [FR] §5 is the fusion of Theorem F.4 over a good
ground W. Here W = W_η of 𝔻4, δ = ω, j_0 = 1, J = [1, ω) and J* = [2, ω).*

*A correction to 8.24A.* [FR] Setting F.0's R gives π_m only for m ∈ J* = [2, ω). So F^1 := 0: block 2's E-datum is
⟨0, σ^2⟩. The star levels are m ≥ 2 anyway, and nothing in §8.24 uses F^1.

#### 8.25.1 Pattern-indexed stabilisation

For a P × R-name τ̇ and v, write "r ⊩ τ̇(v) = t" in the usual way. Fix, in W:
- the labelling name ℓ̇ of 8.24H (1);
- the pattern names Ṗ_v of 8.24F. By [EH] 2B.1, Ṗ_v is a canonical name, computed from u̇ and v's maps.
- for β < ω_{m+1}, the ◁-least surjection e^m_β: ω_{m+1} → Pat(β) onto the patterns p: Ω(D_β) → ω_m, with
  Ω(d) = d^{<ω}. |Pat(β)| ≤ ℵ_m^{ℵ_m} = ℵ_{m+1} (GCH; Pat(0) has size ℵ_m, hence "surjection").
- Conventions (Referee 12): Ṗ^m_v := 0 when π_m(v) ∉ C_m, and P_v is extended from D_β ∪ D_β² to Ω(D_β) by 0.
  Ṗ_v depends on m; write Ṗ^m_v when the level matters.

For a level-m triple t = (q, y, g) ([FR] 5.1), β < ω_{m+1} and j < ω_{m+1}, let V^m_t(β, j) be the set of k < ω_m for
which some r ≤ q and v satisfy [FR] 5.1's four clauses (with ċ = ℓ̇) and, in addition, r ⊩ Ṗ_v = e^m_β(j).

**Lemma 8.25A (pattern-indexed Lemma 8.8) [PROVED from [FR] 5.1–5.2, (M4) = [EH] 2B.1, and the fact that P × R adds no
ℵ_m-sequences].**
- (a) Each V^m_·(β, j) is monotone: t′ ≤_m t implies V^m_{t′}(β, j) ⊆ V^m_t(β, j).
- (b) V^m_t(β) = ⋃_{j<ω_{m+1}} V^m_t(β, j), where V^m_t(β) is [FR] 5.1's set for ċ = ℓ̇.
- (c) [FR] 5.2's staircase can be built so that, for every m ∈ J*, t*_m is stable for every V^m(β, j)
  (β, j < ω_{m+1}) and for U_m.

*Proof.*
- (a) A witness (r, v) for t′ = (q′, y′, g′) is a witness for t. Indeed, by §8.8's definition (l. 781: r ≤ q, y ≤_{m+1} y′, g′ ≥ g), we have
  r ≤ q′ ≤ q, y ≤_{m+1} y′ <_{m+1} v (so y <_{m+1} v, since <_{m+1} is a tree order), and g ≤ g′ on I_m. The pattern
  clause concerns only r and v, and is kept. This is [G8] Cor 8.8′'s "Monotonicity" with one
  more clause, which is inherited.
- (b) "⊇": drop the pattern clause. "⊆": let (r, v) witness k ∈ V^m_t(β). Ṗ_v is a name for an ℵ_m-sequence of
  ordinals < ω_m, and P × R adds none. So some r″ ≤ r decides Ṗ_v = p for some p ∈ Pat(β), and p = e^m_β(j) for some
  j. The clauses y <_{m+1} v ≤ γ_{r″}, the min-C bounds, r″ ⊩ ℓ̇(v) = k and r″^R(v)(m) = β are all kept by
  extension. So (r″, v) witnesses k ∈ V^m_t(β, j).
- (c) [FR] Lemma 8.8 at ℵ_δ takes a family ⟨F_γ : γ < ω_{m+1}⟩ of monotone maps into P(ω_m). Re-index
  ⟨V^m(β, j) : β, j < ω_{m+1}⟩ by a bijection ω_{m+1} → ω_{m+1} × ω_{m+1} in W. Then run [FR] 5.2 verbatim, with this
  family at the successor level m. Stability for U_m follows as in [FR] 5.2, since by (b)
  U_m = ⋃_β V^m(β) = ⋃_{β,j} V^m(β, j). ∎

So the capacity count is ℵ_{m+1} maps into P(ω_m), which is exactly what [FR] Lemma 8.8 allows. The address slots and
the fold of h(m−1) enter only through the definitions of ℓ̇ and Ṗ_v. Those are names in W, by [EH] 2B.1, so they
impose no condition on the stabilisation.

#### 8.25.2 The fusion with pattern tasks: early and late θ*

Write 𝒜_m(β) = {(k, e^m_β(j)) : k ∈ V^m(β, j)} for β ∈ C_m, where V^m(β, j) := V^m_{t*_m}(β, j). It is a set in W,
fixed once the staircase is built.

**Proposition 8.25B (F.4 with pattern tasks) [PROVED modulo [FR] F.4's inputs, (M1)–(M4), and (M2)'s set-valued choice
(Cor 2.6's proof run over [EH] Theorem 2A.1; checked directly by Referee 12)].** In W = W_η, run [FR] §§5.2–5.4 for ċ = ℓ̇, with the staircase of
8.25A (c), and with one of the following two versions.
- **(E) Early θ*.** At the set-up ([FR] 5.3), in place of Lemma F.2 and F.3(a), for each m ∈ J* apply (M2)'s choice
  to 𝒜_m on the club C_m. It gives θ*_m ∈ C_m such that every (k, p) ∈ 𝒜_m(θ*_m) has some
  β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m and (k, p′) ∈ 𝒜_m(β) with p′ = p on Ω(J_{βθ*_m}). The tasks are (2, m, k, β, j, ι),
  for β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m, j < ω_{m+1}, k ∈ V^m(β, j) and ι < ω_{m+1}.
- **(L) Late θ*.** θ* is not in x and not in the set-up. The tasks are (2, m, k, β, j, ι), for all β ∈ C_m,
  j < ω_{m+1}, k ∈ V^m(β, j) and ι < ω_{m+1}. After the last stage, fix clubs D_m ⊆ C_m in W. They may depend on
  ⟨p_ν⟩, α and s, but not on extensions of r. Then apply (M2)'s choice to 𝒜_m↾D_m, to get θ*_m ∈ D_m with the
  property of (E) and β ∈ D_m. The top gets the R-part s ∪ {(α, ⟨θ*_m⟩_{m∈J*})}.

In both versions, x additionally contains ℓ̇, u̇, ⟨e^m_β : m ∈ J*, β < ω_{m+1}⟩, and the name map v ↦ Ṗ^m_v together
with its ground parameters (b_m and the code bijections of [EH] 2B.1). V^m is replaced by ⟨V^m(β, j)⟩_{β,j}. The
proof uses nothing about Ṗ beyond its being a W-name with values in Pat(π_m(v)) that is definable from x. So the
proposition holds verbatim for any such name, in particular for the patterns e^m_{π_m(v)}(j̇(v)) induced by a type name
(8.25.3). At a stage ν ∈ B_m with task (2, m, k, β, j, ι), the set A of [FR] 5.4 is

  A = {h_v↾I_m : some r ≤ p_ν and v with w_ν <_{m+1} v ≤ γ_r have r ⊩ ℓ̇(v) = k ∧ π_m(v) = β ∧ Ṗ_v = e^m_β(j)}.

Then the following holds. Let r′ ≤ r decide ℓ̇(α) = κ and ⟨Ṗ^m_α : m ∈ J*⟩, an ℵ_ω-sequence, which P × R does not
add. Let m ∈ J* satisfy m ≥ n_0(κ), and put p* = P^m_α. Then there
are β < θ*_m with {β, θ*_m} ∈ H_m and β ∈ C_m, and ℵ_{m+1} arms x with:
- r′ ⊩ ℓ̇(x) = κ, π_m(x) = β and Ṗ_x = p′, where p′ = p* on Ω(J_{βθ*_m});
- lev(x, α) = m + 1 and {x, α} ∈ H (the graph on λ).

So x ∈ T^M_α, and |J_{xα}| ≤ ℵ_m by 8.24B (iii). In (L), also β, θ*_m ∈ D_m.

*Proof.* This lists every place of [FR] §§5.2–5.5 that changes. Everything else is verbatim.
- *Staircase:* 8.25A (c).
- *Tasks and x.*
  - Each (2, m, k, β, j, ι) has entries in ω ∪ ω_{m+1} ⊆ M′^{(m+1)}.
  - The sets V^m(β, j), e^m_β and (in (E)) θ*_m and C⃗ are in x, so they are in M′_0.
  - So each task lies in M′^{(m+1)}, as in [FR] 5.3.
  - The fusion bookkeeping makes every element of M′^{(m+1)} ∩ X the task of some stage of B_m.
  - Remark 5.2 (recurrence) is verbatim: the ι-copies are pairwise distinct. In (L), X is defined without θ*, so
    "X uses N(θ*_m)" (the referee fix in [FR] 5.3) no longer applies. Keeping C⃗ and X in x is harmless.
- *A stage with task (2, m, k, β, j, ι).*
  - A is definable from p_ν, w_ν, ℓ̇, u̇, e^m_β, the task and P × R. Ṗ_v is definable from u̇ and v by [EH] 2B.1.
    So A ∈ M′^{(m+1)}.
  - A is large-min-C cofinal by [FR] 5.4's argument verbatim. Given f, Raise gives (q, z′, g′) ≤_m t*_m, and
    k ∈ V^m(β, j) = V^m_{(q,z′,g′)}(β, j) by stability. The witness (r, v) then has h_v↾I_m ∈ A above f.
  - The ◁-least witnesses r, x_ν ∈ M′^{(m+1)} force ℓ̇(x_ν) = k ∧ π_m(x_ν) = β ∧ Ṗ_{x_ν} = e^m_β(j). The domain step
    and attach follow, as in [FR].
- *Other stages, limits:* verbatim.
- *Top.*
  - In (E): [FR]'s top, with π(α) = θ*.
  - In (L): [FR]'s top, with the R-value at α assigned only at step (L). This is legitimate: α ∉ dom s ([FR] 5.4),
    and r is a condition for any value ⟨θ*_m⟩ ∈ ∏_{m∈J*} ω_{m+1}. The clubs D_m and 𝒜_m are in W, and the choice
    is made in W, so r ∈ W.
- *Verification ([FR] 5.5).* The heights, stable classes and edges are verbatim, since they concern P-parts only.
  - r′ ⊩ π_m(α) = θ*_m and r′ ⊩ Ṗ_α = p*. Take j* with e^m_{θ*}(j*) = p*. Then (r′, α) witnesses
    κ ∈ V^m(θ*_m, j*), exactly as [FR] 5.5 has (r′, α) witness κ ∈ V^m(θ*_m). So (κ, p*) ∈ 𝒜_m(θ*_m).
  - By the choice of θ*_m there are β and j with κ ∈ V^m(β, j) and e^m_β(j) = p* on Ω(J_{βθ*}). Take the ◁-least.
  - The tasks (2, m, κ, β, j, ι), ι < ω_{m+1}, are in X in both versions. By Remark 5.2 they ran at ℵ_{m+1} distinct
    stages. Each gave x_ν with p_{ν+1} ⊩ ℓ̇(x_ν) = κ ∧ π_m(x_ν) = β ∧ Ṗ_{x_ν} = e^m_β(j), and r′ ≤ r ≤ p_{ν+1}.
  - lev(x_ν, α) = m + 1 and {x_ν, α} ∈ H, verbatim from [FR] 5.5. The windows follow from 8.24B (iii), since
    {β, θ*_m} ∈ H_m and β, θ*_m ∈ C_m. ∎

**Corollary 8.25C (the W_η form of 8.17B: the ℵ_ω SKETCH of the remark after 8.17B, PROVED through [FR]'s fusion
rather than §8.15 (b)'s; the ℵ_δ remark only at δ = ω) [PROVED modulo [FR] F.4's inputs and Lemmas 8.17 and 8.17A].**
In W_η of 𝔻4, version (L) of 8.25B, with the following changes:
- Z_m = G^{(m)} and [FR] Setting F.0's E in place of H_m and the (M)-rows, with C_m replaced by ω_{m+1}, so that the
  clubs D_m ⊆ ω_{m+1} are arbitrary, as in 8.17B;
- no patterns (drop j, or equivalently take ℓ̇ = ċ and Ṗ constant);
- Lemma 8.17 with μ = ℵ_m and Lemma 8.17A (i) on D_m in place of (M2)'s choice.

This proves Corollary 8.17B's conclusion for every m ∈ J* = [2, ω) with m ≥ n_0(κ), with β_m < θ*_m both in D_m.

*Proof.* This is 8.25B's proof with patterns removed. The chromatic choice at the top is Lemma 8.17 applied to V^m on
D_m. By Lemma 8.17A (i) its hypothesis χ(G^{(m)}↾D) > ℵ_m holds for every club D in W_η, for m ≥ 2. ∎

*Consequence for 8.24H.* Theorem 8.24H holds with either version of 8.25B in place of "8.24C's fusion with 8.17B's
step (3)". In version (E) no late choice is used, so the input "the W_η form of 8.17B (SKETCH)" is simply not needed.
In version (L) it is 8.25C's pattern form, i.e. 8.25B (L) itself. The input "pattern-indexed stabilisation" is 8.25A.
So:

**Theorem 8.24H* [PROVED modulo (M1)–(M4) and (M2)'s set-valued choice, the covering (M5) (or equivalently 8.24B and
8.24E), [FR] F.4's inputs (among them LIT-ρ and LIT-LHR), and (Clean^{joint}) of 8.25.3].** In V*, Row wins
𝔊^{T,W}_η with the fixed (M)-π-rows, targets T^M and 8.9 (a)'s commitments. Hence, by 8.19B, Opponent has no
winning strategy in W_η⁺. A fixed-row Row win in W_η⁺ itself would need R^η placed in the iteration ([FR] F.8 (c),
§8.15 (d)) and 8.19B (a). That is not claimed here (Referee 12).

*Proof.* As in 8.24H, with the fusion of 8.25B (E) or (L). Step (4) there is 8.25B's conclusion. ∎

#### 8.25.3 The exact remaining hypothesis

This section introduces no game and no reply. An Opponent's labelling and patterns enter the fusion only through
*which vertices realise which task*. So the hypothesis quantifies over all possible "type" names.

**Data.**
- Rows: the (M)-π-rows Φ of 8.24A, with the correction of 8.25 (F^1 = 0). The realisation rows are
  z_v(c, ξ) = ⟨Φ(v)(ψ_v(c)), Φ(v)(ξ)⟩.
- For a pair x < α with lev(x, α) = m + 1:
  - A_{xα} = agree(Φx, Φα);
  - J¹_{xα} = {c < x : Φ(x)(ψ_x(c)) = Φ(α)(ψ_α(c))};
  - Inc*_{xα} (8.24D);
  - Coh¹_{xα} = {c : ψ_x(c) = ψ_α(c)}.

  All four are computed from the P × R-generic and the fixed rows. None depends on any reply. (Referee 12: they are
  not computed locally from ⟨C_γ : γ ≤ α⟩, since A and J¹ read row values, and [EH] 2B.1's fix F6 says that the
  d^j_ζ are not locally determined. Taking d^i_ζ(v) := c^{(i)}_ζ(h_v(i)), as in COF Lemma 6.1's proof, would make them
  local. The hypothesis is stated with "r′ ⊩ Clean", so it is well posed either way.)
- *Clean(x, α)* holds iff both:
  - (C1) *No accidental block agreement:* if J¹_{xα} ≠ ∅, then for every ζ ∈ Inc*_{xα}, Φ(x)(ζ) ≠ Φ(α)(ζ). (If
    J_{xα} = ∅, the pair is a match without any cleanness.) By the copy clause, at a
    point ζ of block j below both heights whose copy targets differ, κ_x(ζ) ≠ κ_α(ζ), this reads
    R_{j−1}(x)(κ_x(ζ)) ≠ R_{j−1}(α)(κ_α(ζ)): the rows differ when read at different coordinates. At an incoherent
    point further down the chain it reads the same way at the first step where the chains differ.
  - (C2) *No accidental first-coordinate agreement:* if A_{xα} ≠ ∅, then for every c < x with ψ_x(c) ≠ ψ_α(c),
    Φ(x)(ψ_x(c)) ≠ Φ(α)(ψ_α(c)). If A_{xα} = ∅, then J_{xα} = ∅ and (C2) is vacuous.
- *Types.* A type name is a P × R-name τ̇ = (k̇, j̇) in W_η with k̇: λ → η and j̇(v) < ω_{n(k̇(v))+1}, where
  n(κ) = min{m ∈ I_c : m ≥ max(2, n_0(κ))} for a fixed infinite I_c ⊆ [2, ω). The type plays the role of
  (ℓ(v), the index of P_v).

**(Clean^{joint}) [the hypothesis; OPEN].** There is an infinite I_c ⊆ [2, ω) with the following property. For every
type name τ̇ and every condition p_0, the fusion of 8.25B can be run below p_0 so that its lower bound r satisfies
the following. The fusion is taken in version (E) or (L), with x holding τ̇ in place of (ℓ̇, u̇), with the sets
V^m_τ̇(β, j) defined by "r ⊩ τ̇(v) = (k, j)", and with (M2)'s choice run over
𝒜_m(β) = {(k, e^m_β(j)) : k ∈ V^m_τ̇(β, j)}. A run is any run of 8.25B's recursion whose choices are ◁-least from
parameters in x, so that the limit stages lie in M′, as in [FR] 5.4. A task (2, m, κ, β, j) is *live* if
κ ∈ V^m_τ̇(β, j).
- Let r′ ≤ r decide k̇(α) = κ, and put m = n(κ) ∈ I_c.
- For every live task (2, m, κ, β, j) with β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m (∩ D_m in (L)), some arm x_ν of that task
  satisfies r′ ⊩ Clean(x_ν, α).

The proof uses only the task that 8.25B's verification selects, and only type names of the form (ℓ̇, j̇). The
statement for all adjacent live tasks with label κ, and for all τ̇, is the clean form; it asks for more than is used. Since κ is not known while the fusion runs, the hypothesis is in effect about every m ∈ I_c at once:
that is the "joint" in the name.

**Informal reading (a paraphrase, not a proved equivalence).** The Opponent is absent from (Clean^{joint}). It asks that the one fusion Row builds, for an
arbitrary assignment of vertices to ≤ ℵ_{m+1} task classes per level, can always place, at every level m ∈ I_c at
once, an arm that has no accidental agreement with the top on Inc* or in the first coordinates. The top is formed
only at the end (and θ*_m even later in (L)).

**Reduction [PROVED: Theorem 8.24H* with (Clean^{joint})].** If (Clean^{joint}) holds, Row wins 𝔊^{T,W}_η with the
fixed (M)-π-rows in V*, and Opponent has no winning strategy in W_η⁺. This is modulo the inputs listed in 8.24H*:
LIT-ρ, LIT-LHR, F.4's other cited inputs, [ELC], and [EH] §§2, 2A, 2B (refereed), with §2C refereed according to the
coordinator. Apply (Clean^{joint}) to τ̇ = (ℓ̇, j̇), where j̇(v) is an index of Ṗ^{m(v)}_v in e^{m(v)}_{π_{m(v)}(v)}.
By 8.25B's last remark, the τ̇-fusion has the induced patterns e^m_{π_m(v)}(j̇(v)). These equal Ṗ^{m(v)}_v, and every
arm with label κ has m(x) = n(κ) = m(α). So 8.24G applies at the selected task.

**What is known about it (cited, nothing new).**
- Inc* is non-empty: by [RE] 3D.2′ (c), every (U2)-arm's old layer is incoherent at ≥ ℵ1 points. So (C1) asks for
  disagreement on Inc*, not that Inc* be empty. This holds in L[K] and, by [RE] Proposition 3E.10C, also in W_η of
  𝔻4 for [FR] §5's fusion and for 8.25B's, with type names that fold ℓ (8.25.4).
- Necessary side: [F13] I5's echo forces, on every match with J¹ ≠ ∅, A ∩ P_j ⊆ agree(E^{j−1}_x, E^{j−1}_α). So an
  Opponent can force any accidental agreement on Inc* to be E-consistent. (Clean^{joint}) is sufficient, not known to
  be necessary.
- Opponent-side counterpart: [F13]'s (Acc_m) (p1175adg).
- Possible Row tools (HOPE, [F13] I6): a second free value placed on the private zone, and a shifted (Diff) in A(θ).
  I do not pursue them here.

#### 8.25.4 Addendum ([F14] J5–J7): the constant low blocks, and tagged rows

*Added at about 18:12 CET. [F14] = p1175ideas/IDEAS-FABLE14.md (unrefereed).*

**[F14] J7 (correction withdrawn).** At about 18:12 I wrote that 3D.2 is proved only in L[K], so that "Inc* ≠ ∅ in
𝔻4" was open. That correction is withdrawn. [RE] Proposition 3E.10C (referee E: nothing fails) proves 3D.2 and
3D.2′ for [FR] §5's fusion in W_η[P^η × R^η], for type names that fold ℓ. Its inputs are the B_pre function tasks
with Raise ([COF] 10.3) and [COF] 6.5 (b), (c). 8.25B's pattern tasks act only at stages of B_m with m ≥ 2, so the
proof covers 8.25B as well. Consequences: 8.25.3's citation is justified in 𝔻4, and ⊴-arms are not live against
3D.2's labelling (3D.2 (e)).

**Observation 8.25D ((Clean^{joint}) implies (Low)) [PROVED from [OPP4] G2; this is [F14] J5, checked].** For the
rows of Lemma 8.1 with any E, so for the (M)-π-rows, R_0(v) = R_1(v) = 0 for every v ([OPP4] G2). Hence:
- (C2) fails at every c < x with ψ_x(c) ≠ ψ_α(c) and ψ_x(c), ψ_α(c) ∈ P_0 ∪ P_1. Both first components are 0, and
  A ⊇ P_0 ∪ P_1 ≠ ∅.
- (C1), which applies only when J¹_{xα} ≠ ∅ (8.25.3), fails at every ζ ∈ Inc* whose *full* copy chains both reach
  block 2's copy zone. A full chain iterates the copy step while the position is a copy position, as in [RE] 3E.10A;
  8.24D's chains stop in P_{≤m} and never reach P_0 ∪ P_1 when m ≥ 2 (Referee 13). Each copy step lowers the block
  by one, and every copy value of block 2 is 2·R_1 + 1 = 1. So both values are f^{j−2}(1), with f(n) = 2n + 1,
  whatever the two paths are. This is [RE] 3E.10A (a), which is sharper.

So (Clean^{joint}) contains **(Low)**: the arms it supplies have no such c, and, when J¹ ≠ ∅, no such ζ. Whether
such points occur for matching arms is open ([RE] 3E.10A (d)). The first bullet uses the natural ψ-coding fixed in
8.25.6 (P_0 ∪ P_1 identified with ω_1).

**Tagged rows.** A *tag* is a P × R-name ϑ with the following properties:
- (T1) ϑ_v(c) ∈ ω for c < v;
- (T2) ϑ_v is computed from ⟨C_γ : γ ≤ v⟩, π(v) and ground parameters, so any condition with γ_p ≥ v and v ∈ dom s
  decides it.

The *ϑ-tagged realisation rows* are z^ϑ_v(c, ξ) = ⟨⟨Φ(v)(ψ_v c), ϑ_v(c)⟩, Φ(v)(ξ)⟩. [F14] J6's absolute matrix
anti-tag is an example: ϑ_v(c) = ⟨i, z^{(i)}_{π_i v}(g_i c), z^{(i+1)}_{π_{i+1} v}(g_{i+1} c)⟩, with i the level
of ρ(c, v) and g_i ground maps. I do not check J6's own claims here.

**Proposition 8.25E (Theorem 8.24H* survives any tag) [PROVED].** Let ϑ satisfy (T1) and (T2). Define Clean^ϑ(x, α) by
(C1) together with:

  (C2^ϑ) for every c < x with ψ_x(c) ≠ ψ_α(c): ⟨Φ(x)(ψ_x c), ϑ_x(c)⟩ ≠ ⟨Φ(α)(ψ_α c), ϑ_α(c)⟩.

Define (Clean^{joint,ϑ}) as in 8.25.3, with Clean^ϑ in place of Clean. Then the following hold for the ϑ-tagged rows,
verbatim:
- Lemmas 8.24B (iii), 8.24E and 8.24G, the last with Clean^ϑ;
- Lemma 8.9 (a);
- 8.25A, 8.25B;
- Theorem 8.24H*, with (Clean^{joint,ϑ}) as its only open input.

*Proof.*
- *Windows shrink.* J^ϑ_{xα} = J_{xα} ∩ {(c, ξ) : ϑ_x(c) = ϑ_α(c)} ⊆ J_{xα}.
  - So |J^ϑ| ≤ ℵ_m (8.24B (iii)).
  - Every commitment W ∈ 𝒲_x with J_{xα} ⊆ W also contains J^ϑ_{xα}. 8.9 (a) defines 𝒲 without row values.
  - The rows stay ω-valued, by (T1), and they are names in V*. So the moves are legitimate fixed moves, and no move
    is faulty.
- *8.24E* concerns Φ only, and Φ is unchanged.
- *8.24G.* Let (c, ξ) ∈ J^ϑ_{xα}.
  - If ψ_x(c) ≠ ψ_α(c), the first components differ by (C2^ϑ), so (c, ξ) ∉ J^ϑ. Hence c ∈ Coh¹.
  - Equality of the first components gives Φx(ξ′) = Φα(ξ′) at ξ′ = ψ(c), so ξ′ ∈ A, and ξ ∈ A as before.
  - From here the proof is verbatim. The patterns P_v and the fold read u_v through addresses and ψ_v. They do not
    read z, so they are unchanged.
- *8.25A, 8.25B* read rows only in the windows bullet, which is covered above.
- *8.24H*'s proof* is unchanged, with the new windows. The hypothesis is stated as r′ ⊩ Clean^ϑ. ∎

**Effect on (Low).** A tag removes (Low)'s first-coordinate half exactly where ϑ_x(c) ≠ ϑ_α(c). It does nothing for
(Low)'s (C1) half, which is block agreement along full chains through block 2's copy zone. That half is repaired
without touching P_0 ∪ P_1, by E-tags on copy positions (σ^j = z^{(j)}_{π_j}(0, ·) inside every copy value of the
blocks ≥ 2), as in the κ̂-rows ([RE] 3E.10B). My earlier claim that a datum in Φ↾(P_0 ∪ P_1) would be needed was
wrong (Referee 13). The final family of 8.25.6 carries these tags.

#### 8.25.5 Compatibility with [EH] §2C, and the hypothesis ladder

*Added at about 18:20 CET, after the coordinator's [EH] §2C input. [EH] §2C (Theorem 2C.2, Cor 2C.3, Prop 2C.4,
Lemma 2C.5; blind referee, no gap) proves [F13] I4's covering claim for (U2)-arms, with two corrections to [F13] I4's
rows. [RE] §3E.5, §3E.8 locate the residue after tags.*

**Check of the two corrections [PROVED by inspection].**
- (a) *Strict "<" in block m + 1.* 8.24A puts the even value 2·z_β(b_m ζ) exactly when b_m(ζ) ∈ D_β. For
  β ∈ C_m, b_m[β] = D_β and b_m is a bijection, so this holds iff ζ < β. At ζ = β the value is odd. So 8.24A already
  has [EH]'s "<". 8.24B (i)'s case split (ζ < β′ even; β′ ≤ ζ < θ′ mixed; ζ ≥ θ′ odd) is the strict one, and [EH]
  2C.5 (a)'s endpoint does not arise. Only [G] 8.21A had "≤", and §8.24 does not use 8.21A's format.
- (b) *Block m's copy range in the values.* 8.24D's zone Z(v) = P_{<m} ∪ (P_m ∩ [0, h_v(m−1)]) is [EH]'s
  S_v = P_{<m} ∪ [0, ht_{m−1}(v)]. Z-type addresses go into fold_m (Z × Z) and into the values of P_v (Z × E). Their
  coherent copies are indexed by address (endpoint, block sequence), which is [EH]'s index n. So 8.24F and 8.24G
  already use (b).
- [EH]'s side effect, "matches force h_x(m−1) = χ(m−1)", appears in §8.24 as "equal folds give
  h_x(m−1) = h_α(m−1)". In 8.25B it needs no separate liveness argument. The top's label κ encodes h_α(m−1), and the
  (M)-choice gives κ ∈ V^m(β, j). So the stabilised task (m, κ, β, j) has realisers with that height by definition,
  and 8.25B's recurrence captures ℵ_{m+1} of them.
- One wording fix. 8.24E's "ζ ∈ A iff q ∈ A" holds for the untagged copy clause. With tagged copy values, as in [EH]'s
  Φ^{π,τ} or [RE]'s Φ^κ, only "ζ ∈ A ⇒ q ∈ A" holds, and that is the only direction 8.24G uses.

So 8.24A, 8.24B, 8.24E and 8.24G are consistent with [EH] §2C, and nothing in §8.24 needs fixing. The wording fix
above concerns only tagged extensions. [EH] 2C.2 is the covering
input (M5) in the (U2)/exact-window setting. 8.24B and 8.24E are its counterpart for 8.25B's fusion, with no (IK) and
no F4.

**The hypothesis ladder (record; the final statement is in 8.25.6).** Each rung is a pure statement about fixed
rows, the fusion and the top, with no game and no reply. No implication between rungs 2 and 3 is claimed, and none
is "the weakest" (Referee 13).

1. **(Clean^{joint})** (8.25.3), for the untagged (M)-π-rows.
   - Reduction: Theorem 8.24H* [PROVED, Referees 11–12]. With any first-component tag it is (Clean^{joint,ϑ}), by
     Prop 8.25E [PROVED, Referee 13].
   - By 8.25D it carries (Low).
2. **(Clean^{κ,joint})** ([RE] 3E.8H), for [RE]'s κ̂-rows. Only agreement at *critical* points is forbidden: nodes
   and first coordinates of level exactly m + 1 for both x and α, whose reads differ.
   - Reduction: [RE] Theorem 3E.8E with 8.25A and 8.25B [PROVED there].
   - Rung 1 implies rung 2 by [RE] 3E.8F. 8.25.3's (C1) carries the guard J¹_{xα} ≠ ∅ and Clean^κ's A-clause does
     not, so read both with the guard "J_{xα} = ∅ or …", since a match with J_{xα} = ∅ needs no cleanness.
   - Rung 2 does not forbid (Low)'s points. First coordinates with both ψ-values in P_0 ∪ P_1 have level ≤ 1 under
     the natural ψ-coding, so they are not critical. Modified chains jump at nodes of level ≤ m and never reach
     P_0 ∪ P_1 ([RE] 3E.10B). Whether rung 2 implies (Low) is not claimed.
3. **(Res^{joint})** ([RE] 3E.11E (b); [EH] 2C.4, 2D.4; [RE] 3E.5 (c)). For one arm per live adjacent task, jointly
   for m ∈ I_c, the window misses the shared residue and its ψ- and copy-images. The residue is
     Res^{m+1}_x(ν) = {c ∈ E(ν) : lev(c, x) = lev(c, α) = m + 1, ψ_x(c) ≠ ψ_α(c)}
       ∪ {ξ ∈ Ē(ν) ∩ pred_{j−1}(x) : j ≥ m + 2, lev(ξ, x) = lev(ξ, α) = m + 1, e_x(ξ) ≠ e_α(ξ)},
   or, in [RE] 3E.11E (b)'s form for the rows Φ^{κτ}, the critical points of S_ν(x). It is a non-agreement
   statement, like rung 2.
   - With Φ^{κτ} and (IK^κ), [RE] 3E.11D–E reduce it to a Row win. 8.25.6 records the status.
   - The reduction through [EH] §2C with F4 + (Sp) is not needed there. I did not check it for 8.25B's fusion: (Stat),
     (Sp) and (R0) are proved for the §8.8 / [RE] fusion, [EH] 2C assumes (U2)-arms, and combining Φ^{π,τ}'s tags
     with the κ̂-tags is what 8.25.6 does.
   - S_ν(x) = ∅ when w_ν <_m x ([RE] 3E.5″, 3E.8G (a)), so (Cap^{joint}_{<m}) implies rung 3 for Φ^{κτ}.

These statements are what the Row-side agent, the Opponent-side agent and a Fable round can attack.

#### 8.25.6 Consolidation: the final row family, its counts, and the single residual hypothesis

*Added at about 18:50 CET at the coordinator's request. Sources: [OPP7] = OPP7.md (Opponent-side adversary,
referee rounds 12–13, no escape found); [RE] 3E.8, 3E.10, 3E.11 (referees D, E; F running on 3E.11); [EH] §§2C, 2D.
This is the one place where the rows and the open hypothesis of Theorem 8.24H* are fixed. 8.25.1–8.25.5 stay as the
record.*

**Fixes to Theorems 8.24H and 8.24H* ([OPP7] 7.1, OPP6 6.10).**
- GCH in V* is an input. It gives ℵ_m^{ℵ_{m−1}} = ℵ_1^{ℵ_{m−1}} = ℵ_m for m ≥ 2 in 8.24F, and |Pat(β)| ≤ ℵ_{m+1} in
  8.25A. It holds in every model of 𝔻4 ([TOWER] Lemma 2.4), and P^η × R^η adds no sequences of length ≤ η.
- The set-valued choice is [OPP7] Lemma 7.2, one line from the single-valued (M)^club, or [EH] Cor 2.6's proof.
- *Quantifiers.* For every assignment (k, u), and hence for every pair of names ℓ̇, Ṗ, there are an infinite I_c and
  a fusion such that … . Row's moves (rows, T^M, commitments) depend on neither. 8.25.3 is already stated per type
  name τ̇.
- The star level is m ≥ 2: T^M needs m ≥ 2, level 1 must be excluded ([OPP6] 6.10), and I_c ⊆ [2, ω).
- 8.9 (c), the capture for T^π, is not checked for the (M)-π-rows or for the family below. 8.24H* does not use it,
  since 8.25B is its capture.

**Definition 8.25F (the final row family Φ^fin := [RE]'s Φ^{κτ}, in W_η[P^η × R^{η,τ}]).**
- *Forcing.* R^{η,τ} is R^η with the entry (⟨π_m(v)⟩_m, τ′_v, τ_v) at each vertex, where τ′_v: v → ω and
  τ_v: ⋃_{j≥2} {j} × ω_j → ω ([RE] 3E.11A). By [RE] 3E.11B it satisfies Lemma 8.8.0 (a)–(d), and 8.25A–C hold for it
  verbatim.
- *Base.* The (M)-π-rows of 8.24A, with F^1 = 0 and [EH] (D)'s strict "<". Both are already in 8.24A (8.25.5).
- *Copy values.* For j ≥ 2 and ζ ≤ h_v(j−1), put ξ = ξ^v_ζ and i = lev(ξ, v). Then
    R^fin_j(v)(ζ) = 2·⟨R^fin_{j−1}(v)(κ^j_v ζ), E^{j−1}_v(ζ), i, T^j_v(ζ), τ_v(j, ζ)⟩ + 1.
  Here:
  - E^{j−1}_v = ⟨F^{j−1}_v, σ^j_v⟩, read on all of ω_j;
  - T^j_v(ζ) = Φ^fin(v)(κ̂_i(ξ)) if i ≤ j − 2, and 0 if i = j − 1;
  - κ̂_i(ξ) is the coordinate ht_i(ξ) of P_{i+1}.

  Upper parts and parity ranges are as in 8.24A.
- *First components.*
    F^fin_a(c) = ⟨Φ(a)(ψ_a c), Φ^fin(a)(ψ_a c), lev(c, a), Φ^fin(a)(κ̂_{lev(c,a)}(c)), τ′_a(c)⟩,
  and z^fin_a(c, ξ) = ⟨F^fin_a(c), Φ^fin(a)(ξ)⟩.
  - The untagged entry keeps the pinning fold.
  - The tagged entry Φ^fin(a)(ψ_a c) is [EH] 2D.3 (e)'s one requirement. [ADG] 11.2's untagged first component
    would leave ψ⁻¹[A^Z] × A uncovered.
- *Top rule (IK^κ)* ([RE] 3E.11A). The top's τ′_α, τ_α are chosen after the fusion. Each coordinate has one forbidden
  value: that of the arm x_ν whose interval contains the point.
- *ψ-coding (a design choice).* p1175e 8.2 leaves the coding of ψ_v into η open. Fix the natural one: P_0 ∪ P_1 is
  identified with ω_1, and ψ_v(c) is a Gödel code that lies in P_0 ∪ P_1 whenever ρ(c, v) < ω_1, as in [RE]
  3E.10A (b).
  - 8.24B–G and 8.25A–G use only that ψ_v is injective and is computed from ⟨C_γ : γ ≤ v⟩.
  - The coding matters only for the level claims about (Low).

*Where each tag proposal sits.*
- *The E-datum E^{j−1}_v on copy positions* covers:
  - [ADG] 11.2's E-tag;
  - [OPP7] 7.4 (F^m in block m + 1's copy clause);
  - [EH] 2C.5 (b), which is one datum with 11.2's by [EH] 2D.3 (d);
  - [RE] 3E.5 (a).
- *Level tags* ([RE] 3E.4 (c), [OPP7] 7.3): the entries i and lev(c, a).
- *Self tags* ([OPP7] 7.6, [EH] 2D.2 (b)) are subsumed.
  - At the self point s_x = h_x(j−1) of a block j ≥ m + 2, x reads itself with lev(x, x) = 0, while α reads x with
    lev(x, α) = m + 1 ([RE] 3E.8F).
  - In blocks ≤ m + 1 the self point is a Z- or E-endpoint.
- *κ̂-tags*: [RE] 3E.8A.
- *Anti-tags τ, τ′*: [RE] 3E.11A. They also realise [RE] 3C.3's (IK) and [EH] 2D.1's kill of label-forced points in
  [w_ν, x). [O3] F4's N_x-kill is not included; 8.25B's fusion has no (Sp).
- *Not included:*
  - [F14] J6's anti-tags. By 8.25E any tag with (T1) and (T2) can be added at no cost.
  - [ADG] 11.8's q-tags. Their use needs [ADG] 11.8's open hypothesis (Spec⁻_m). For level ≤ m the κ̂-tags read the
    same slot ([EH] 2D.3 (f)). Adding q-tags as one more paired component would again only shrink windows, but I have
    not checked this [REMARK].

**Proposition 8.25G (the counts fit 8.24B/E/G and 8.8) [(a)–(e) PROVED here; (f) cited].** For Φ^fin:
- **(a) Windows shrink.** The decoder is g_j(n) = n for even n and g_j(2·⟨a, e, i, t, n⟩ + 1) = 2·g_{j−1}(a) + 1.
  Every block ≥ 2 has the same format, so one recursion suffices. The first entry of F^fin is untagged. Hence
  A^fin ⊆ A and J^fin ⊆ J, and the following survive:
  - 8.24B (iii), |J| ≤ ℵ_m;
  - Lemma 8.1's window induction;
  - 8.9 (a)'s commitments. 𝒲 is defined without row values (8.25E), as in [RE] 3E.4 (c) (i).
- **(b) Addresses are local.** A modified address ([RE] 3E.8C) is computed from ξ^v_ζ, e^j_v, lev and κ̂, which read
  only ⟨C_γ : γ ≤ v⟩. The endpoint type (E-type or dead) also reads π_m(v), through D_{π_m(v)}. No row value enters:
  neither d^j_ζ ([EH] 2B.1, fix F6) nor τ. So fold_m and Ṗ_v are canonical names by (M4), decided by every
  condition p with γ_p ≥ v and v ∈ dom p^R, as in [RE] 3E.8E (Referee 14).
- **(c) Endpoints.** A jump at a node ξ of level i ≤ m lands at κ̂_i(ξ) ∈ P_{i+1}.
  - For i + 1 < m this is in P_{<m} ⊆ Z(v).
  - For i = m − 1, ξ ∈ pred_{m−1}(v) gives ht_{m−1}(ξ) < h_v(m−1), so κ̂_{m−1}(ξ) ∈ Z(v).
  - For i = m it lands in P_{m+1}: an E-type endpoint with pull-back b_m(·), or dead.

  So the endpoint types are those of [RE] 3E.8E.
- **(d) Each endpoint has countably many records.** An address is an endpoint together with a finite sequence of
  (block, step kind, level). Each step is injective on its domain: copy steps by [S] Claim 4.0 (iii), and jumps
  because κ̂_i is injective on the chain pred_i(v).
- **(e) Counts.**
  - fold_m(v) has ≤ ω_m · (ω_1 + 1)^{ℵ_{m−1}} = ℵ_m values, since |Z(v)| ≤ ℵ_{m−1}.
  - Each t ∈ D_β has ≤ 2 endpoints with countably many records. So P_v(t) is a function from ℵ_{m−1} indices into
    ω_1 + 1, with ℵ_m choices, and P_v(s, t) is a function from ℵ_0 indices, with ℵ_1 choices.
  - So P_v: Ω(D_β) → ω_m after a ground coding, |Pat(β)| ≤ ℵ_{m+1}, and 8.25A–B hold verbatim.
  - Tags never enter a pattern value ([EH] 2D.3 (b)).
- **(f) 8.24E and 8.24G with addr* and Clean^κ.** 8.24E holds in its "⇒" direction, which is all that 8.24G uses.
  This is [RE] Theorem 3E.8E with Lemma 3E.11C. Its ingredients are 3E.8B (ii) (agreement in block m + 1 gives
  b_m(q) ∈ J, as in [OPP7] 7.4 (a)) and 3E.8D.

*Proof of (a)–(e).*
- (a): each tag is a further entry of an injective pairing.
- (b): the definitions of ξ^v_ζ, e^j_v, lev and κ̂ mention only walk data.
- (c)–(e): as stated, with |pred_i(v)| ≤ ℵ_i and GCH. ∎

**The single residual hypothesis: (Cap^{joint}_{<m})** ([RE] 3E.11E (a)), as first recorded. **[Corrected after [F16]
G3 and Referee 14: in the "every live task" form below it is FALSE, by [F16]'s counter-type j̇(v) = ρ(ξ_0, v). The
form actually needed and proved is the selected form (Cap^{sel}) of 8.26.1. Theorem 8.26G proves the win directly
from it, in one convention.]** There is an infinite I_c ⊆ [2, ω) with the
following property. For every type name τ̇ and every condition p_0, some admissible run of 8.25B below p_0 (E or L,
with (IK^κ) at the top) satisfies: if r′ ≤ r decides k̇(α) = κ and m = n(κ), then every live task (2, m, κ, β, j) with
β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m (∩ D_m) has an arm x_ν **at a limit stage ν with w_ν <_m x_ν**.
- "Admissible run" and "live" are as in 8.25.3.
- Only the task that 8.25B's verification selects is used.

**Theorem 8.25H (the final form of 8.24H*) [PROVED modulo [RE] 3E.11C–D and 3E.8E (referee F running on 3E.11), the
inputs of 8.24H* with the fixes above, and (Cap^{joint}_{<m})].** Row wins 𝔊^{T,W}_η in V* with the fixed moves
(z^fin, T^M, 8.9 (a)'s commitments). Hence Opponent has no winning strategy in W_η⁺.

*Proof.*
- Every arm at a limit stage ν with w_ν <_m x_ν has r ⊩ Clean^κ(x_ν, α) for Φ^fin ([RE] 3E.11D).
- So (Cap^{joint}_{<m}) gives (Clean^{κ,joint}) for Φ^fin.
- 8.25G supplies 8.24B (iii), the names and the counts, and 8.24G with Clean^κ.
- The rest is 8.24H*'s proof, with τ̇ = (ℓ̇, j̇) as in 8.25.3's Reduction. ∎

*The weaker alternative.* **(Res^{joint})** ([RE] 3E.11E (b)) is the same statement, except that the arm need only
avoid agreement at the critical points of the shared set S_ν(x_ν) below w_ν.
- (Cap^{joint}_{<m}) ⟹ (Res^{joint}), since S_ν(x) = ∅ when w_ν <_m x.
- p1175ehfull attacks (Res^{joint}). §8.26 treats (Cap^{joint}_{<m}).

*What the rows absorb, so that (Cap^{joint}_{<m}) need not handle it:*
- (Low)'s points (3E.10B, with the natural ψ-coding);
- 3D.2′'s forced ℵ_1 splits, which have unequal levels;
- block m + 1 (3E.8B (ii));
- every point of level ≤ m;
- the self points;
- the label-forced points of [EH] 2D.1;
- the private critical points (3E.11D).

### 8.26 Phase 8 (continued): (Cap^{joint}_{<m}) by a diagonal system of stable triples

*Written 1 Jan 2027 from about 18:35 CET, at the coordinator's request. [F15] = IDEAS-FABLE15.md,
unrefereed; L1 is its idea, and it is checked and written out here. [ADG] §13 = ADG.md §13: Lemma 13.1 is
the limit lemma (In2), and Lemma 13.2 gives □_{ℵ_m} in 𝔻4. [RE] 3E.5″ (c) gives ρ(y*_m, α) ≤ m and ρ(y*_m, w_ν) ≤ m
at limit stages.*

**Conventions.**
- *The order ⊑_m.* Triples are t = (q, y, g) with g ∈ ∏_{i∈I_m} ω_{i+1}. (q′, y′, g′) ⊑_m (q, y, g) means q′ ≤ q,
  g′ ≥ g on I_m, and y ≤_m y′, i.e. ρ(y, y′) < ω_m. This is [G] §8.8's ≤_{m−1}, with the threshold coordinates
  restricted to I_m. ⊑_m refines ≤_m, because <_m ⊆ <_{m+1}.
- *Star level and types.* n(κ) = min{m ∈ I_c : m ≥ max(3, n_0(κ) + 1)}, so a label κ of star level m is < ω_{m−1}.
  The label in the fusion is the Opponent's k̇(v) alone. fold_m(v) becomes a task index f < ω_m. This follows
  [F15] L2; m ≥ 2 may suffice for the argument below, but I keep [F15]'s 3.
- *The maps.* Let m ≥ 3, β ∈ C_m, J ∈ [D_β]^{<ℵ_m}, p̄: Ω(J) → ω_m and f < ω_m. Then V_t(β, J, p̄, f) is the set of
  k < ω_{m−1} for which some r ≤ q and v satisfy:
  - y <_m v ≤ γ_r;
  - min C^{(i)}_{h_v(i)} > g(i) for every i ∈ I_m;
  - r ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ_v↾Ω(J) = p̄.

  For a full pattern p ∈ Pat(β), V_t(β, p, f) is the same set with Ṗ_v = p. Clearly
  V_t(β, p, f) ⊆ V_t(β, J, p↾Ω(J), f).
- **Monotone [PROVED].** If t′ ⊑_m t, then V_{t′} ⊆ V_t: a witness v with y′ <_m v has y <_m v, because <_m is a
  tree order (LIT-ρ (b)).
- **ℵ_m maps per β [PROVED].** |D_β| = |β × ω_m| ≤ ℵ_m and |Ω(J)| = |J^{<ω}| < ℵ_m. So GCH and the regularity of
  ω_m give ℵ_m^{<ℵ_m} = ℵ_m choices of J, ℵ_m^{|Ω(J)|} = ℵ_m choices of p̄, and ℵ_m choices of f.

**(In1) [PROVED: [G] Lemma 8.8 (Referee 4) at level m − 1, with [RE] Corollary 3F.3's lifting g(m) := 0 (referee
G)].** Let t_0 = (q_0, y_0, g_0) with y_0 = γ_{q_0}, and
let ⟨F_ε : ε < ω_m⟩ be ⊑_m-monotone maps into P(ω_{m−1}). Then some t* ⊑_m t_0 with ρ(y_0, y*) = 0 and y* = γ_{q*}
is stable for every F_ε.
- *Proof.* This is Lemma 8.8 with m − 1 ≥ 2 in place of m. The triples there are level-(m − 1) triples, with order
  ≤_{m−1}, which is y ≤_m y′, and the family has size ℵ_m, which is the capacity there.
- The threshold index set is I_m ⊆ I_{m−1}. Lift a triple to level m − 1 with g(m) := 0, and read stability back by
  extending g″ by g̃′(m). This is [RE] 3F.3's lifting, which referee G checked; Referee 4 refereed Lemma 8.8
  itself, not this level-shifted use.

**Construction 8.26A (the diagonal system) [PROVED modulo (In1) and [ADG] Lemmas 13.1, 13.2].** Work in W_η (with
R^{η,τ}), at the set-up of level m, after [FR] 5.2's Lemma 8.8 step for level m has produced s_0 = (q, b_0, g) with
b_0 = γ_q. Fix a □_{ℵ_m}-sequence ⟨S_θ : θ < ω_{m+1} limit⟩ in W_η ([ADG] 13.2), with 0 ∈ S_θ. By recursion on
θ < ω_{m+1}, all choices ◁-least:
- *Successor.* t_θ ⊑_m s_θ is the (In1)-triple for the ℵ_m maps V(θ, J, p̄, f), J ∈ [D_θ]^{<ℵ_m} (if θ ∉ C_m, take
  t_θ = s_θ). It has ρ(b_θ, y_{t_θ}) = 0. Then s_{θ+1} is an attach (F3) above t_θ that keeps g, with top b_{θ+1}
  and ρ(y_{t_θ}, b_{θ+1}) = 0. Keeping g is what [ADG] 13.1 (iv)'s second clause needs to give s_θ ⊑_m t_ξ.
- *Limit θ.* s_θ = (q_θ, b_θ, g_θ) is [ADG] 13.1's bound of ⟨s_ξ : ξ < θ⟩:
  - b_θ = sup_ξ b_ξ;
  - the P-part is ⋃_ξ q^P_ξ ∪ {(b_θ, {b_ξ : ξ ∈ S_θ})};
  - the R-part is the union;
  - g_θ = sup_ξ g_ξ.

  Then t_θ is chosen as in the successor case.

*Claims.*
- (a) Each s_θ and t_θ is a condition-triple. ⟨t_θ⟩ is ⊑_m-decreasing: ξ < θ implies t_θ ⊑_m t_ξ.
- (b) For every θ, ρ(b_0, y_{t_θ}) = 0.
- (c) *(Heredity.)* For β ∈ C_m with β ≤ θ, t_θ is stable for every map V(β, J, p̄, f) with J ∈ [D_β]^{<ℵ_m}.

*Proof.*
- (a) Successor steps: t_θ ⊑_m s_θ by (In1), and s_{θ+1} ⊑_m t_θ, since the attach has ρ = 0. So
  ρ(b_θ, b_{θ+1}) ≤ max(ρ(b_θ, y_{t_θ}), ρ(y_{t_θ}, b_{θ+1})) = 0 by LIT-ρ (b).
- Limits: the hypotheses (a)–(c) of [ADG] 13.1 hold for ⟨s_ξ : ξ < θ⟩ by induction. So s_θ is a condition, and by
  13.1 (iv) s_θ ⊑_m t_ξ for every ξ < θ.
- (b) ρ(b_0, b_θ) = 0: by 13.1 (ii) at limits, and by the successor step otherwise. Also ρ(b_θ, y_{t_θ}) = 0.
  Apply LIT-ρ (b).
- (c) t_β is stable for these maps. t_θ ⊑_m t_β, and stability is hereditary ([G] §8.8's conventions). ∎

The nodes b_θ form a <_m-chain of length ω_{m+1} with no upper bound. None is needed: only one t_θ is used below,
and it has ≤ ℵ_m predecessors in the system.

**Proposition 8.26B (the diagonal choice; [F15] L1's core) [PROVED modulo (In1), [ADG] 13.1–13.2, (M1) and (M2)'s
set-valued choice ([OPP7] Lemma 7.2)].** For θ ∈ C_m put

  𝒜(θ) := {((k, f), p) : p ∈ Pat(θ), f < ω_m, k ∈ V_{t_θ}(θ, p, f)}.

Then there is a limit θ* ∈ C_m with the following property. For every ((k, f), p) ∈ 𝒜(θ*) there is
β ∈ N_{H_m}(θ*) ∩ θ* ∩ C_m with

  k ∈ V_{t_{θ*}}(β, J_{βθ*}, p↾Ω(J_{βθ*}), f),

and t_{θ*} is stable for this map.

*Proof.*
- 𝒜 ∈ W_η, and its labels (k, f) are coded below ω_m. Apply (M2)'s set-valued choice on the club C_m ∩ Lim.
- This gives θ* such that every ((k, f), p) ∈ 𝒜(θ*) has β ∈ N(θ*) ∩ θ* ∩ C_m and ((k, f), p′) ∈ 𝒜(β) with p′ = p
  on Ω(J), where J = J_{βθ*}.
- So k ∈ V_{t_β}(β, p′, f) ⊆ V_{t_β}(β, J, p′↾Ω(J), f) = V_{t_β}(β, J, p↾Ω(J), f).
- J ⊆ D_β, and |J| < ℵ_m by (M1). So this map is one of those stabilised at step β.
- By 8.26A (c), t_{θ*} is stable for it, with the same value. ∎

*Why the known obstructions do not bite.*
- REPLY 3E.8H's circularity (the choice of θ* needs all β at once, but only ℵ_m maps fit into one stabilisation) is
  broken because each β's ℵ_m neighbour maps are stabilised at β's own step. The system is ⊑_m-decreasing, so
  heredity carries each value down to t_{θ*}.
- The capacity bound |pred_m(z)| ≤ ℵ_m is respected: t_{θ*} lies below only |θ*| ≤ ℵ_m earlier triples.
- Remark 8.26C below shows that, for one labelling, no single triple is stable for all the maps V^{<m}(β),
  β ∈ C_m. So a single-triple approach cannot work in general (Referee 14: this is not a proof that the diagonal
  is the only way).

**Proposition 8.26D ((In3): capture in the <_m-cone at limit stages) [PROVED modulo 8.26B, [RE] 3E.5″ (c), [COF]
10.3 (Raise), [FR] 5.4's SCP capture and the limit-stage bookkeeping below].** Run [FR] §5 / 8.25B (E) as follows.
- *Staircase.* Level m ∈ J* (m ≥ 3) is Lemma 8.8 for [FR]'s own maps (U_m, and V^m if wanted), followed by 8.26A
  below it. Put t*_m := t_{θ*} and θ*_m := θ*. The next level starts with an attach above t*_m.
  - Every consecutive ρ is 0, by 8.26A (b) and Lemma 8.8. So [COF] 6.4's and [LABEL] 4.2's ρ-inputs hold, and
    3E.5″ (c) gives ρ(y*_m, α) ≤ m and ρ(y*_m, w_ν) ≤ m for every limit stage ν.
  - t*_m ⊑_m s_0, so t*_m is still stable for [FR]'s ≤_m-maps.
- *Pattern tasks.* These are (2, m, k, f, β, ȷ̄) with β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m, ȷ̄ < ω_m the index of a pattern
  p̄ on Ω(J_{βθ*_m}) in a ◁-least enumeration in x, f < ω_m, and k ∈ V_{t*_m}(β, J_{βθ*_m}, p̄, f).
  - There are ℵ_m of them. Each lies in M′^{(m+1)}, whose entries are ordinals < ω_{m+1}.
  - x contains the system's parameters, t*_m, θ*_m and the enumerations.
- *Bookkeeping [PROVED: [RE] 3F.2's fix, referee G].* Every task of X, pattern tasks included, is given to a limit
  stage, through ξ ↦ ω_n + ω·ξ with the same pairing π_n and the same e′. Successor stages get the null task "attach
  at w_ν with ρ = 0". My earlier variant (pattern tasks at limits, the rest at successors) is withdrawn ([F16] G6).
- *A limit stage ν ∈ B_m with task (2, m, k, f, β, ȷ̄).* Put

    A := {h_v↾I_m : some r ≤ p_ν and v with w_ν <_m v ≤ γ_r have r ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧
         Ṗ_v↾Ω(J) = p̄}.

  A is large-min-C cofinal on I_m:
  - Raise gives q ≤ p_ν and z′ with ρ(w_ν, z′) = 0 and heights above a given f′ on J.
  - Put g′ = max(g*_m, f′). Then (q, z′, g′) ⊑_m t*_m: q ≤ p_ν ≤ q*_m, and ρ(y*_m, z′) ≤ max(ρ(y*_m, w_ν), 0) ≤ m.
  - By stability, k ∈ V_{(q,z′,g′)}(β, J, p̄, f). A witness v has z′ <_m v, hence w_ν <_m v, and h_v(i) > f′(i) on
    I_m by [COF] 5.1 (ii).
- SCP_δ (e) then gives the ◁-least capture x_ν ∈ M′^{(m+1)} with w_ν <_m x_ν, as in [FR] 5.4, followed by the domain
  step and an attach.
- *Verification.* Let r′ ≤ r decide k̇(α) = κ, fold_m(α) = f* and ⟨Ṗ^m_α⟩_m, and let m = n(κ).
  - (r′, α) witnesses κ ∈ V_{t*_m}(θ*_m, P^m_α, f*). The clauses are r′ ≤ q*_m, y*_m <_m α (3E.5″ (c)), the
    thresholds on I_m ([FR] 5.5, ĝ), π_m(α) = θ*_m and κ < ω_{m−1}.
  - So ((κ, f*), P^m_α) ∈ 𝒜(θ*_m). 8.26B gives β and a pattern task (2, m, κ, f*, β, ȷ̄) with
    p̄ = P^m_α↾Ω(J_{βθ*_m}).
  - That task ran at a limit stage ν ∈ B_m and produced x_ν with:
    - w_ν <_m x_ν;
    - k̇(x_ν) = κ, π_m(x_ν) = β and fold_m(x_ν) = f*;
    - Ṗ_{x_ν} = P^m_α on Ω(J_{βθ*_m});
    - lev(x_ν, α) = m + 1 ([FR] 5.5: ρ(x_ν, α) ≥ ν + 1 > ω_m, and < ω_{m+1});
    - {x_ν, α} ∈ H and x_ν ∈ T^M_α ([FR] 5.5's Edges, with π_m values β, θ*_m ∈ C_m H_m-adjacent);
    - ν ∈ Ar, since x_ν ∈ dom p^R_{ν+1} ([RE] 3E.11B (b)). 3E.11D needs this (Referee 14).
  - These are all the arm data that 8.24G uses. The fold equality replaces the fold inside the label ([F15] L2,
    item 6). ∎

**Theorem 8.26E ((Cap^{joint}_{<m}) in version (E)) [superseded by 8.26.1. 8.26B and 8.26D prove the selected form
(Cap^{sel}), not the "every live task" form of 8.25.6, which is false ([F16] G3; Referee 14)].** With the
conventions above, (Cap^{joint}_{<m}) of 8.25.6 holds for every assignment, with I_c = [3, ω): for every type name and
every p_0, the run of 8.26D below p_0 has, for m = n(κ), the arm x_ν required, at a limit stage with w_ν <_m x_ν.
- The construction is level by level at the set-up, so one fusion serves every m ∈ I_c at once.
- Only the task that 8.26B selects is used, as in 8.25.3.

**Corollary 8.26F (Row wins) [superseded by Theorem 8.26G. It composed 8.26E with 8.25H across two conventions
([F16] G4; Referee 14). Original label: PROVED modulo: [RE] 3E.8E, 3E.11C, 3E.11D (referee F running); [ADG] 13.1–13.2; [G]
Lemma 8.8 (Referee 4); [RE] 3E.5″ (c); 8.26D's bookkeeping (SKETCH); and the inputs of 8.24H* with 8.25.6's
fixes: (M1)–(M4), (M5) or 8.24B/E, [FR] F.4's inputs (LIT-ρ, LIT-LHR, (G2)), GCH].** In V*, Row wins 𝔊^{T,W}_η with
the fixed moves (z^fin, T^M, 8.9 (a)'s commitments), and Opponent has no winning strategy in W_η⁺.

*Proof.* Theorem 8.26E gives (Cap^{joint}_{<m}), and Theorem 8.25H turns it into the win. ∎

[Stale, kept for the record: the bookkeeping is now [RE] 3F.2's refereed fix, referee F reported on 3E.11 (REPLY,
sixth session), [ADG] 13.4 records referee P3-1, and Referee 14 is in 8.26.2.] No OPEN hypothesis is left in this
chain. Every input is either PROVED here or in a sibling file, or it is the bookkeeping step marked SKETCH. What has
not yet been done:
- blind referees on 8.26A–D (Referee 14, running);
- referee F's report on [RE] 3E.11;
- a referee record for [ADG] §13;
- the line-by-line check of the bookkeeping.

**Remark 8.26C (no triple is <_m-stable for all β) [PROVED modulo [COF] 10.3 and the domain step].** Take the
labelling k_v := {n ≥ 2 : π_n(v) ≥ ht_n(v)}, coded below ω_1. Then no triple t is ⊑_m-stable for every map
V^{<m}(β) := ⋃_{J, p̄, f} V(β, J, p̄, f), β < ω_{m+1}.

*Proof.*
- Given t = (q, y, g), first take [FR] 5.4's domain step, so that dom q^R lies below the top. Then Raise gives
  r ≤ q and a vertex v above the old top, so v ∉ dom r^R, with ρ(y, v) = 0 and the thresholds. The order matters:
  [OPP9] 9.1's referee fix, which found the same gap in [F16]'s "the vertex is new". Take β ∈ C_m with β ≥ ht_m(v), and extend r^R by π_m(v) := β. Then m ∈ k_v, so k_v ∈ V^{<m}_t(β).
- Above v build a ⊑_m-chain of attaches of length β + 1, with [ADG] 13.1's bounds at limits, and let t′ = (r″, y′, g)
  be its last triple. Then t′ ⊑_m t and ht_m(y′) > β (Referee 14's fix: β must lie in C_m).
- Every witness v′ at t′ has y′ <_m v′, so ht_m(v′) > β. If π_m(v′) = β, then m ∉ k_{v′}, so k_{v′} ≠ k_v.
- Hence k_v ∉ V^{<m}_{t′}(β), and t is not stable for V^{<m}(β). ∎

This is why 8.26A stabilises each β only at its own step. The labelling does not refute (Cap^{joint}_{<m}). By 8.26E,
modulo its inputs, no labelling does.

#### 8.26.1 The selected form, and the Row win at ℵ_ω in one convention (after [F16] G3, G4 and Referee 14)

*Written 1 Jan 2027, about 18:45–18:55 CET. [F16] = IDEAS-FABLE16.md (a global gap hunt, unrefereed).
Referee 14 reached the same two points independently (8.26.2). This subsection replaces 8.26E–F.*

**One convention, fixed for the rest of §8.26.** The conventions are:
- η = ℵ_ω and λ = ℵ_{ω+1};
- W_η is computed in 𝔻4 over L⁻. The truncation 𝔻4↾ℵ_{ω·2} over L enters only in 8.26.1G, with its own SKETCH
  (Referee 15);
- the forcing is V* = W_η[P^η × R^{η,τ}] ([RE] 3E.11A–B);
- I_c = [3, ω), and the star level is n(κ) = max(3, n_0(κ) + 1), so κ < ω_{n(κ)−1};
- the fusion label is k̇ alone, and fold_m and Ṗ^m are names built from v and u̇ by (M4) (8.25G (b));
- pattern tasks are (2, m, k, f, β, ȷ̄) with a pattern restricted to Ω(J_{βθ*_m}), and there are ℵ_m of them per m;
- the fusion is [FR] §5.4, with:
  - the staircase of 8.26D (Lemma 8.8 for [FR]'s own ≤_m-maps, then 8.26A at each m ∈ I_c);
  - every task at a limit stage and null attaches at the successors ([RE] 3F.2's fix);
  - the top's tags chosen last by (IK^κ);
- Row's fixed moves are the rows Φ^fin = Φ^{κτ} (8.25F), the targets T^M (8.24A; T^M does not depend on labels) and
  8.9 (a)'s commitments.

Version (L), full-pattern tasks and the ℓ-label of 8.24H/8.25.3 are not used anywhere below.

**Definition 8.26.1A ((Cap^{sel}), the selected form; [F16] G3).** (Cap^{sel}) says: for every assignment (k̇, u̇) and
every p_0, the fusion can be run below p_0 so that the following holds. If r′ ≤ r decides κ = k̇(α), f* = fold_m(α)
and p* = P^m_α, with m = n(κ), then for some β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m there is an arm x = x_ν at a limit stage
ν ∈ Ar ∩ B_m with the following, all forced by r′ (Referee 15's nit):
- w_ν <_m x;
- r′ ⊩ k̇(x) = κ, π_m(x) = β and fold_m(x) = f*;
- P_x = p* on Ω(J_{βθ*_m});
- lev(x, α) = m + 1, {x, α} ∈ H and x ∈ T^M_α.

**Proposition 8.26.1B ((Cap^{sel}) holds) [PROVED modulo 8.26A, 8.26B, 8.26D and their inputs (list in 8.26.1D)].**
This is the verification of 8.26D, with Referee 14's additions (H-edge, T^M, ν ∈ Ar).

**Remark 8.26.1C (the "every live task" form is false) [[F16] G3, PROVED-HERE there, unrefereed; I checked the two
LIT-ρ steps, not the walk computation].**
- 8.25.6 and [RE] 3E.11E (a) state (Cap^{joint}_{<m}) for every live task (2, m, κ, β, j), where j is a
  full-pattern index and "live" is a <_{m+1}-cone notion.
- Counter-type: k̇ ≡ 0, and j̇(v) = ρ(ξ_0, v) if this is < ω_{m+1}, and 0 otherwise. The cap makes j̇ a type name.
  Here ξ_0 = ω_m + 3, and p_0 has top ω_m + 4 (so ξ_0 < w_0), as in [F16] G3 (Referee 15).
- The two LIT-ρ steps:
  - (c) gives r_0 := ρ(ξ_0, w_ν) ≤ max(ρ(ξ_0, x), ρ(w_ν, x)), and (b) gives ρ(ξ_0, x) ≤ max(r_0, ρ(w_ν, x)).
  - With ρ(w_ν, x) < ω_m, it follows that j̇(x) = r_0 when r_0 ≥ ω_m, and j̇(x) < ω_m otherwise.
  - r_0 does not depend on ν, because w_0 = min C_{w_ν} > ξ_0.
- [F16]'s walk computation shows that both ω_m + 1 and ω_m + 2 are live. So one live task has no arm in any <_m-cone.
- The fix is to state and use only the selected form: the win needs only the task that the top selects, with its
  pattern on Ω(J). REPLY owns 3E.11E (a) and should restate it the same way.
- Refereed independently: [OPP9] Proposition 9.1 HOLDS WITH FIX (round 15). The fix is that the witness vertex must
  lie outside dom q^R, so the domain step precedes Raise.
  - I checked §8.26 for the same gap. Only Remark 8.26C creates a new vertex, and it is fixed.
  - 8.26D and 8.26.1 take their witnesses from stability and need no newness.
  - The top's π_m(α) = θ*_m is free by [FR] 5.4's invariant dom p^R_ν ⊆ w_ν.
- *Why the Opponent cannot escape (Cap^{sel}) this way* [[OPP9], round 15, nothing fails]:
  - 9.4 isolates 8.26D's capture step: ⊑_m-live tasks have witnesses above every limit-stage node.
  - Remark 9.5: every invariant built from ρ(ξ, ·), ξ < w_ν, is constant on the <_m-cone of w_ν, and equals the
    top's value. So G3-type invariants, put into the label, fold or replies, help the match.
  - 9.2 and 9.3: for limit ν ≥ ω_m, w_ν is a T_m-twin of the top. The cheapest separating label, ht_m, has level
    m + 1, two levels above the labels of star level m (≤ m − 1).
  - [OPP9] also notes that restoring the copy index ι < ω_{m+1} in the pattern tasks gives ℵ_{m+1} arms per task
    for free, at distinct limit stages (as in [RE] 3F.2). 8.26.1D needs only one.

**Theorem 8.26.1D (Row wins 𝔊^{T,W}_{ℵ_ω}) [PROVED modulo the inputs listed below, with the conventions above.
The limit-stage bookkeeping is [RE] 3F.2's refereed fix (referee G), so no SKETCH remains in this chain. [OPP9]
round 15 found no escape. Blind Referee 15 on the composed statement: CORRECT WITH FIX, fixes applied (8.26.2)].** In V* = W_η[P^η × R^{η,τ}], every assignment has a
targeted match against (Φ^fin, T^M, 8.9 (a)'s commitments). So Row wins 𝔊^{T,W}_η with these fixed moves. Hence
Opponent has no winning strategy in W_η[P^η]: this is [FR] Lemma F.3 (c) and [G8] Lemma 2.1's descent. It also has
none in W_η⁺, built with X = P^η: this is [FR] Prop F.8 (b)'s full-game bullet, modulo [G] Theorem 1.1 (I1) and
GLOBAL Lemma 5.2, with Lemma 8.19B. For which W_η⁺, see 8.26.1F.

*Proof.* Row's moves are fixed. So a play is an Opponent's assignment, and it suffices to find, below any p_0, a
condition forcing a targeted match for given P × R^{η,τ}-names (k̇, u̇) in W_η.
- (1) *Fusion.* Run the fusion of the conventions below p_0, for all m ∈ I_c at once. The staircase is built level by
  level at the set-up, so m need not be known in advance (Referee 11's point). Let r be its lower bound with top α.
- (2) *The top's data.* Let r′ ≤ r decide κ = k̇(α), f* = fold_m(α) and p* = P^m_α, where m = n(κ) ≥ 3. This is
  possible because P^η × R^{η,τ} adds no new ℵ_m-sequences (8.24H step (4); 3E.11B).
- (3) *The arm.* By 8.26.1B there are β and an arm x = x_ν as in 8.26.1A. So (x, α) ∈ T^M has level m + 1, ν is a
  limit stage in Ar ∩ B_m, and w_ν <_m x.
- (4) *Cleanness.* [RE] Theorem 3E.11D is stated for the fusion of 8.25B. It transfers to this fusion by [RE] 3F's
  Consequence. Its proof uses only that ν is a limit, w_ν <_m x, (x, α) ∈ T^M, (IK^κ), dom p^R_ν ⊆ w_ν and 3E.8G (a),
  and all of these hold here (Referee 15 checked this). So r ⊩ Clean^κ(x, α) for Φ^{κτ}, and hence r′ forces it
  too.
- (5) *Pull-back.* Apply 8.24G in the form of [RE] 3E.8E and 3E.11C (rows Φ^{κτ}, addr*, the types of 3E.8E, Clean^κ).
  - Its hypotheses are: (x, α) ∈ T^M of level m + 1; fold_m(x) = fold_m(α) = f*; Clean^κ(x, α); and P_x = P_α on
    J ∪ J², read through D_{β′}.
  - Here β′ = min(β, θ*_m) = β and J = J_{βθ*_m}, with J ∪ J² ⊆ Ω(J). All of these hold under r′.
  - So r′ ⊩ u_x↾J^{κτ}_{xα} = u_α↾J^{κτ}_{xα}.
  - [F16] G4 checked, and I re-checked against 8.24G's proof (the fold for h(m − 1) and the (Z, Z) slots; P(t) and
    P(s, t) for the rest), that nothing there reads the ℓ-label, a full pattern or the star-level convention. 8.24A–G
    need only m ≥ 2.
- (6) *The match.* k̇(x) = κ = k̇(α). The window is J^{κτ}_{xα}.
  - J^{κτ}_{xα} ⊆ J_{xα} (8.25G (a), 3E.11C), and 8.24B (iii) gives |J_{xα}| ≤ ℵ_m < η.
  - 8.9 (a)'s commitments enter through 8.25G (a) (Referee 15).
  - So r′ forces that (x, α) is a targeted match.
- (7) *Density.* The set of such r′ is dense below p_0. So every assignment has a targeted match in V*.
- *Transfer.* The descent to W_η[P^η] is [FR] F.3 (c) with [G8] 2.1 (= Lemma 2.1 of this file). The step to W_η⁺
  is [FR] F.8 (b)'s full-game bullet (modulo [G8] Theorem 1.1 = Theorem 1.1 of this file, and [FR]'s [G] Lemma 5.2
  = GLOBAL Lemma 5.2) with 8.19B (Referee 15's citation fix). ∎

*Inputs, with their referee records.*
- **Diagonal system and capture** (this section):
  - 8.26A, 8.26B: Referee 14 CORRECT.
  - 8.26D: Referee 14 CORRECT modulo the bookkeeping, which is now [RE] 3F.2's fix (referee G).
  - 8.26C: not an input.
- **(In1)**: [G] Lemma 8.8 (Referee 4) at level m − 1, via [RE] Corollary 3F.3's lifting (referee G).
- **(In2)**: [ADG] Lemma 13.1 (the □-guided limit lemma) and Lemma 13.2 (□_{ℵ_m} in the models of 𝔻4), referee
  P3-1 (HOLDS; 13.1 HOLDS WITH FIXES, applied). Modulo Jensen's □ in L and [H] 3.4.
- **(In3) and (St)**: [RE] 3F.1–3F.2 (referee G). 8.26D's capture is the same argument. 3E.5″ (c) gives
  ρ(y*_m, w_ν) ≤ m.
- **(M1)**: [EH] Proposition 1.3 (|J_{βθ}| < ℵ_m on H_m-edges).
- **(M2)**: [EH] Theorem 2A.1 with Theorem 2.5 and Corollary 2.6, the club form of (M^{<ω}) for H_m-patterns (two
  blind referees, per [F16] §1). The set-valued choice is [OPP7] Lemma 7.2 (OPP7 round 12).
  - Confirmed against the files: (M1) is EHFULL Prop 1.3, not Thm 2.5. (M2) is Thm 2A.1 / 2.5 / Cor 2.6.
- **(M3), (M4)**: Lemma 8.1; [EH] 2B.1 (with fix F6).
- **Rows, targets, counts**:
  - 8.24A–B, 8.24E, 8.24G, 8.9 (a) (Referees 4 and 11; OPP7);
  - 8.25G (a)–(e) (Referee 14 CORRECT);
  - [RE] 3E.8 (referee D; OPP8) and 3E.11A–D (referee F, sixth session);
  - (IK^κ) with one anti-tag in block m + 2 ([OPP8] 8.1).
- **Fusion**:
  - [FR] §5 (referee F1) with F.4's inputs: good ground, LIT-ρ, LIT-LHR, (G2);
  - [COF] 6.5 and 10.3 (Raise);
  - SCP_ω (e) in W_η ([TOWER] 4.3, 5.1; [G] 8.15, Referee 5);
  - GCH in W_η ([TOWER] 2.4).
- **V* ⊨ ZFC + GCH** (Lemma 9.1 = [G] 8.8.0 with [RE] 3E.11B (a); [OPP10] F1). [G5]'s consumer needs it in V*,
  and not only in W_η.
- **Transfer**: [FR] F.3 (c), [G8] Lemma 2.1, [FR] F.8 (b)'s full-game bullet (modulo [G8] Theorem 1.1 and GLOBAL
  Lemma 5.2), and [G] Lemma 8.19B. [RE] 3F's Consequence transfers 3E.11D to this fusion (referee G).
- **Not used** ([F16] G7, checked here):
  - version (L), Corollary 8.25C, Lemmas 8.17/8.17A and the W_η form of 8.17B;
  - the full-pattern, ≤_m-stabilised maps V^m(β, j) of 8.25A–B;
  - (Stat), (Sp), F4, [RE] (R0) and the ◇-clause (8.24H′ (b); 3E.9);
  - [EH] §§2C–2D (superseded by 8.24B/E and 3E.8B; 8.25.5 checked that they agree);
  - 8.9 (c);
  - the natural ψ-coding, which only the (Low) remarks of 8.25.4 use.

**8.26.1E Scope: which singulars are covered.** [F16] G1 and G2 apply.
- **Covered: η = ℵ_ω only.** Every step from §8.24 on, and [RE] 3E–3F and [ADG] 13, is written with δ = ω, blocks
  m < ω and ω-valued level tags.
- **Non-fixed ℵ_δ with δ countable** (ℵ_{ω·2}, ℵ_{ω²}, …): not covered. [F16] G1 (a) expects a port at SKETCH
  level. It needs limit blocks in 8.24B/E/G and 3E.8C–D (FREE F.1), and star levels m with m − 1 ∈ J*.
- **Non-fixed ℵ_δ with δ ≥ ω_1**: not covered. It needs, in addition, G2 (the level tag is no longer ω-valued) and
  8.16's open cf η > ω question.
- **Fixed points, cf ω and cf > ω**: not covered. LH^glob is posed in W_η[P^η], with no free coordinate. The rows
  would be the windowed and hybrid rows, and G2 applies.

So the requested theorem "Row wins 𝔊^{T,W}_η in W_η[X_{η⁺}] at every singular η" is **not** proved here. What is
proved is its instance at η = ℵ_ω (8.26.1D).

**8.26.1F Which model (the X-slot; [F16] G5).** 8.26.1D's Row win is in W_η[P^η × R^{η,τ}]. README Def 3.3 puts
X_{η⁺} = P^η × R^η. Two consistent closings:
- **(B).** Put X_{ℵ_{ω+1}} := P^η × R^{η,τ}. Then the Row win holds literally in W_η[X_{η⁺}]. This needs
  README Theorem A (i)–(iii) re-read for the new slot. They use only its profile (dense size ≤ η⁺, < λ-closure of the
  R-factor), which R^{η,τ} shares ([RE] 3E.3 (b), 3E.11B). [First SKETCH ([F16] G5 (B)). It is now [ADG] BOUND.md
  Proposition B.6, for the truncation; referee P5-1 pending.]
- **(A).** Keep README's slot. [Corrected after [OPP10] F5 and Remark 10.3: the order "descend, then rise by 8.19B"
  written here first is not justified by 8.19B, whose part (c) blocks it. The correct order is "rise a Row win, then
  descend".] This is [OPP10] Proposition 10.2 (round 16: HOLDS WITH FIX):
  - R^{η,τ} embeds densely in R^η × T, with T < λ-closed (Lemma 10.2A);
  - Row's win in V* rises to W_η⁺[G_T] (README Lemma 2.8);
  - "no Opponent w.s." descends to README's own W_η⁺ ([G] Lemma 2.1).

  This is LH^0(ℵ_ω) in README's unchanged 𝔻4, and README Theorem 7.11 gives the killer of ℵ_{ω+1}. [PROVED there.]
- *Update (Phase 9).* Both closings are now written. (A) is [OPP10] Proposition 10.2 (refereed), in README's unchanged
  𝔻4, and §9 uses it (9.12B). (B) is BOUND.md's, which the bounded corollary uses (9.13).

**Corollary 8.26.1G (the bounded theorem; [F16] N1) [SKETCH. It is PROVED modulo: Theorem 8.26.1D and its inputs;
README Corollary 9.3's proof with φ_0 replaced by ℵ_{ω·2}, and its modulo list ((L) and the working notes behind
Theorem A (ii)–(iii)); and two SKETCH steps, namely closing (B) or (A) of 8.26.1F, and the transfer of the inputs to
the truncation (end of the proof) (Referee 15)].** Let 𝔻4↾ℵ_{ω·2} be the
truncation of README Cor 9.3: first the Q(σ), then the levels F_σ, for successors σ < ℵ_{ω·2}. It is a set forcing
over L, with the X-slot at ℵ_{ω+1} as in 8.26.1F. In L^{𝔻4↾ℵ_{ω·2}}:
- (i) ZFC + GCH hold, with the cardinals and cofinalities of L;
- (ii) every successor μ with ℵ_2 ≤ μ < ℵ_{ω·2} has a killer;
- (iii) in particular ℵ_{ω+1} has a killer;
- (iv) no cardinal ≤ ℵ_{ω·2} is a witness for ℵ_1.

*Proof.* As README Cor 9.3, with the bound ℵ_{ω·2} < φ_0, so L replaces L⁻ and no class forcing enters.
- The only singular cardinal below the bound is ℵ_ω. Its hypothesis is supplied by 8.26.1D, through closing (B)
  (LH^free-form) or (A) (LH^0-form, Remark 9.2′).
- The successors of regulars are Cor 4.12 / Cor 9.3 (ii).
- (iv) is Lemma 9.0's case analysis, with the limit cardinals ≤ ℵ_{ω·2} as disjoint unions, as in Cor 9.3.
- The inputs of 8.26.1D are read in the truncation's W_η, as Cor 9.3 reads W_η. The pieces above the bound enter only
  through their closure. [SKETCH for this transfer of the sibling lemmas (EH 2.5, ADG 13.2, TOWER 4.3) to the
  truncation: each is stated for the models of 𝔻4 and uses only closure of the later pieces. I have not re-checked
  each.] ∎

This is the deliverable at ℵ_ω. If the two SKETCH steps are closed, it would be a model in which ℵ_{ω+1} has a
killer and no cardinal ≤ ℵ_{ω·2} is a witness for ℵ_1. [F16] N1 calls it the first such model. That priority claim
has not been checked here (Referee 15).

**G6 ([F16], two bookkeepings).** Settled: 8.26D now cites [RE] 3F.2's fix. My own variant is withdrawn. Colour tasks
at limit stages still capture in the <_{m+1}-cone, which is harmless for 3E.11D ([F16] G6).

#### 8.26.2 Referee record (§§8.25.6, 8.26)

**Referee 14** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 18:35–18:52 CET) on 8.25.6 and 8.26.
**No claim WRONG.**
- 8.25G (a)–(e): CORRECT. Nit on (b), applied: the E-type or dead decision reads π_m(v) through D_{π_m(v)}, so the
  names are decided by conditions with v ∈ dom p^R.
- 8.25H: CORRECT as a conditional.
- Monotonicity: CORRECT. Count of the maps: CORRECT, with the two size facts added.
- (In1): CORRECT WITH FIX, applied. The lifting g(m) := 0 is [RE] 3F.3's, and the attribution is corrected.
- 8.26A (a)–(c): CORRECT. Applied: ρ(b_0, b_θ) = 0 for every θ, and β ∈ C_m in (c). I also added "the attach keeps
  g", which 13.1 (iv) needs.
- 8.26B: CORRECT. There is no circularity, since 𝒜(β) uses t_β's unstable full-pattern value only through its
  inclusion in a restricted map stabilised at step β.
- 8.26D: CORRECT modulo the bookkeeping SKETCH, now replaced by [RE] 3F.2. Applied: the arm data now include
  {x_ν, α} ∈ H, x_ν ∈ T^M_α and ν ∈ Ar. θ* < χ(m) is forced in version (E), and this is harmless (3E.8B (ii),
  OPP7 7.4).
- 8.26E: CORRECT WITH FIX. It proves only the selected form (the same as [F16] G3). Now 8.26.1A–C.
- 8.26F: CORRECT WITH FIX. Chain directly (the same as [F16] G4). Now Theorem 8.26.1D.
- 8.26C: CORRECT WITH FIX, applied. V(β, ·) is defined only for β ∈ C_m, so take β ∈ C_m above ht_m(v) and raise y′.
- Overclaims, all corrected:
  - "discharged" and "holds" for (Cap^{joint}_{<m});
  - "8.25H turns it into the win";
  - "the diagonal is necessary";
  - the Referee 4 attribution;
  - claim (c) for all β.

**Referee 15** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 18:57–19:07 CET) on the composed Theorem
8.26.1D and 8.26.1A–G. **CORRECT WITH FIX. The fixes are citations and labels, with no mathematical gap.**
- The single convention holds throughout. No step uses ℓ, full patterns, version (L) or 8.25H.
- Steps (1), (2), (3), (5), (7): CORRECT. (2) works because P^η is (η+1)-strategically closed and R^{η,τ} is
  < λ-closed, and the (IK^κ) tags are fixed in r before r′ decides the names.
- Step (4): CORRECT WITH FIX, applied. 3E.11D reaches this fusion through [RE] 3F's Consequence, which is now cited.
- Step (6): CORRECT WITH FIX, applied. The window is J^{κτ} ⊆ J (8.25G (a), 3E.11C).
- Transfer: the citations are fixed. The W_η[P^η] claim is F.3 (c) with [G8] 2.1. F.8 (b)'s full-game bullet is modulo
  [G8] 1.1 and [G] 5.2.
- 8.26.1B: CORRECT. 8.26.1C's LIT-ρ steps: CORRECT. Applied: the cap on j̇, and p_0's top (ξ_0 < w_0).
- 8.26.1E: honest.
- 8.26.1G: HONEST WITH FIX, applied. Its label is now SKETCH, with its two SKETCH steps and Cor 9.3's modulo list.
  "The first model" now reads "would be" and is attributed to [F16] as unchecked.
- Overclaims, all corrected: the truncation in 8.26.1D's conventions (now only in 8.26.1G); "exactly the hypotheses
  of 3E.11D"; the transfer attributions; 8.26.1G's label; the priority claim.
- Harmless: 3E.8E is cited with a broader modulo list than step (5) uses.

**[OPP9] round 15** (coordinator's report; OPP9.md, refereed there): nothing fails. It confirms G3 (9.1 HOLDS WITH
FIX: the domain step comes before Raise, applied to 8.26C here), 8.26C's β ∈ C_m fix, and 9.4, 9.5, 9.2 and 9.3 (cited
in 8.26.1C).

## 9. A linear exposition: Row wins 𝔊^{T,W}_{ℵ_ω} in W_η[P^η × R^{η,τ}]

*Phase 9, written 1 Jan 2027 from about 19:10 CET, at the coordinator's request. It is the source for the next
public package. §9 is self-contained modulo the cited items. Each item gives its statement, then either a proof or a
precise citation (file, section, item) with its referee record. The reader is assumed to know [G5] and README
§§2–3 (../../p1175h/README.md). §§0–8 of this file are working notes. §9 supersedes them wherever the two differ.*

### 9.0 What is proved, and how to read §9

**Main theorem (Theorem 9.11; = 8.26.1D).** Let η = ℵ_ω and λ = ℵ_{ω+1}. Let W_η be the model of 𝔻4 over L⁻ just
before X_{η⁺} (README §3). In V* := W_η[P^η × R^{η,τ}], Row wins the game 𝔊^{T,W}_η of [G5] Def 2.1 with fixed moves:
- the rows z^fin (9.4);
- the targets T^M (9.4E);
- the commitments 𝒲 (9.4E).

Hence Opponent has no winning strategy in 𝔊^{T,W}_η in README's own W_η⁺ (X_{η⁺} = P^η × R^η, unchanged 𝔻4). That is
LH^0(ℵ_ω), and README Theorem 7.11 turns it into a killer of ℵ_{ω+1} (9.12, closing (A), [OPP10] Proposition 10.2).

**Scope.** Only η = ℵ_ω. No other singular is claimed (8.26.1E): not the non-fixed ℵ_δ with δ > ω, and not the
fixed points of either cofinality. The port is p1175port's.

**Citations.** The following abbreviations are used.

| Abbreviation | File or reference |
|---|---|
| [G] | this file |
| [RE] | REPLY.md |
| [FR] | ../../p1175h/notes/FREE.md |
| [EH] | EHFULL.md |
| [ADG] | ADG.md |
| [OPP7], [OPP9], [OPP10] | OPP7.md, OPP9.md, OPP10.md |
| [COF] | ../../p1175h/notes/COF.md |
| [TOWER] | ../../p1175h/notes/TOWER.md |
| [F], [G5] | the fourth and fifth follow-ups (README §15; p1175f, p1175g) |
| [G8] | [FR]'s name for §§1–8 of this file: [G8] Theorem 1.1 = [G] Theorem 1.1 (I1), [G8] Lemma 2.1 = [G] Lemma 2.1 |
| [GLOBAL] | ../../p1175h/notes/GLOBAL.md (called [G] inside [FR]) |
| [U], [R], [O2] | ../../p1175h/notes/U.md, REPLY.md §3B, ../../p1175h/notes/OPP2.md |
| [ELC] | [Elc26], re-proved in README §4 |
| README = [H] | ../../p1175h/README.md |
| [E] | the third follow-up (README §15); Lemma 8.2 there is CI_η |
| [F15], [F16] | IDEAS-FABLE15.md, IDEAS-FABLE16.md (ideas, unrefereed) |
| [OPP8] | OPP8.md |

A label such as "[RE] 3E.11D (referee F)" names the item and the blind referee who checked it. §9.14 collects the
records.

**Dependency order.** The sections build on each other as follows.
- 9.1 Setting.
- 9.2 The game.
- 9.3 The graphs H_m and (M1)–(M4).
- 9.4 Row's moves.
- 9.5 Windows.
- 9.6 Opponent's data: labels, folds, patterns.
- 9.7 Cleanness and pull-back.
- 9.8 Stabilisation and the diagonal system.
- 9.9 The fusion.
- 9.10 The selected form, and the private kill. The capture step itself is 9.9E and 9.9H.
- 9.11 Assembly.
- 9.12 Transfer.
- 9.13 What the bounded corollary still needs.
- 9.14 Referee records.

**Superseded, and not used in §9.** Each entry below is one line: the item, and why it is superseded.
- §§8.5–8.7, 8.10–8.14, 8.19 (incl. 8.19H; only Lemma 8.19B is still cited, in 9.12's FREE-design reading), 8.21,
  8.23: earlier routes. These are π-coding, (Q-lev⁺), the untagged
  regions with (AD^G_m), and the (RA_m) conditional in L[K]. All are superseded by the (M)-rows of 𝔻4 (8.24).
- 8.17/8.17A/8.17B (late free value; W_η form) and Corollary 8.25C: not used. The (M2) choice is made on the diagonal
  system instead (9.8G).
- 8.24H (Clean_m), 8.24H* (Clean^{joint}), 8.25.3, 8.25.5 (ladder), the (Low) parts of 8.25D–E: superseded by Clean^κ
  (9.7) and the private kill (9.10D). Still cited: 8.24H's step (4) (deciding the top's names) and 8.25E's
  "legitimate fixed moves" bullet (9.4D).
- 8.25A–B: full-pattern ≤_m-stabilisation, versions (E) and (L). 8.25H: the conditional. Superseded by 9.8–9.9,
  which use version (E) only.
- (Cap^{joint}_{<m}) in the "every live task" form (8.25.6; [RE] 3E.11E (a)): **false** ([F16] G3; [OPP9] 9.1). It is
  replaced by the selected form (Cap^{sel}) (9.10B–C).
- 8.26E–F: superseded by 8.26.1 = 9.10B–9.11.
- Not inputs: (Stat), (Sp), F4, [RE] (R0), the ◇-clause, [EH] §§2C–2D, 8.9 (c), the natural ψ-coding (used only by
  the (Low) remarks), and 8.26C (a remark).

### 9.1 Setting

- **Cardinals and blocks.** η = ℵ_ω, λ = η⁺ = ℵ_{ω+1}, and GCH holds ([TOWER] 2.4).
  - The base is j_0 = 1, J = [1, ω), J* = [2, ω), and I_m = (m, ω).
  - The blocks of a fusion of length ℵ_ω are B_pre = [0, ω_1) and B_n = [ω_n, ω_{n+1}) for n ≥ 1 (README §2.4).
  - The coordinates η = ⋃_j P_j of a row are grouped into blocks P_j. Block P_j (j ≥ 1) is indexed by ζ < ω_j.
    Here ω_0 = ω.
- **The ground W_η.** This is the model of 𝔻4 over L⁻ just before X_{η⁺} (README §3). It is a *good ground* for
  (ω, 1) ([FR] F.0, [TOWER] Lemma 5.1):
  - ZFC + GCH, with a fixed well-order ◁ of H(Θ′) for some Θ′ < Θ, so that ◁ ∈ H(Θ) and ◁ can go into 9.9B's 𝐱
    ([ADG] BOUND 9.6 F5);
  - ⊑-coherent C-sequences C⃗^{(i)} on ω_{i+1} with C_{γ+1} = {γ} (i ≥ 1);
  - (G1): every G^{(i)}↾β is countably chromatic, by LIT-LHR;
  - (G2): SCP_ω with base 1, in the form (a)–(e) of [TOWER] Theorem 4.3.
- **P^η and walks.** P = P^η adds a □_η-sequence by initial segments (README §2.3). In W_η[G_P] we have:
  - ρ, ρ̄ with LIT-ρ (a)–(c);
  - the tree orders u <_i v ⟺ ρ(u, v) < ω_i;
  - pred_i(v) and ht_i(v) = otp pred_i(v);
  - h_v = ⟨ht_i(v)⟩_i and lev(u, v) = least i with ρ(u, v) < ω_i.
  - *Two conventions for lev* ([ADG] BOUND 9.6 F10). They coexist correctly:
    - i ≥ 1, so lev ≥ 1, in Theorem B, [U] 9.1 and the block bounds;
    - ω_0 = ω, so that lev can be 0, in the tags of 9.4C and [RE] 3E.8A.

  Conditions q have a top γ_q.
- **The graph H and the colourings.** H = H^{(J,ω)} ([COF] 10.6; the G^{(i)} are [F] §2's, with
  N^{LHR}_β = {t ∈ C_β : min C_t > sup(C_β ∩ t) ≥ min C_β}, not README §2.3's formula; [ADG] BOUND 9.6 F1): u < v are adjacent iff
  {h_u(i), h_v(i)} ∈ G^{(i)} for every i ≥ max(1, lev(u, v)). The d^j_ζ are [COF] Theorem 10.2's proper
  ω-colourings, with one fixed choice ([ADG] BOUND 9.6 F3): d^j_ζ(v) := c^{(j−1)}_ζ(h_v(j−1)), where c^{(j−1)}_ζ is
  the ◁-least proper ω-colouring of G^{(j−1)}↾ζ. 9.4D needs this local choice: an arbitrary proper colouring is not
  locally determined ([EH] 2B.1 fix F6; Referee 12). The win itself needs only ⟨z^fin_a⟩ ∈ V*.
- **R^{η,τ}** ([RE] 3E.11A; [FR] F.0 for R^η). A condition is a function s with dom s ∈ [λ]^{≤η}. Its entry at v is
  s(v) = (⟨π_m(v)⟩_{m≥2}, τ′_v, τ_v), where:
  - π_m(v) < ω_{m+1};
  - τ′_v: v → ω;
  - τ_v: ⋃_{j≥2} {j} × ω_j → ω.

  The order is extension. In V*, π_m, τ′ and τ are total.
- **Lemma 9.1 (the product)** [PROVED: over W_η, [FR] F.3 (b) with [RE] 3E.11B (a) (referee F). [G] Lemma 8.8.0
  (a)–(d) (Referee 4) is the same statement in L[K], so it is not the citation here ([ADG] BOUND 9.6 F6)].
  - R^{η,τ} is < λ-closed, and |R^{η,τ}| = λ.
  - P^η × R^{η,τ} is (η + 1)-strategically closed and λ⁺-c.c. So it adds no sequences of ordinals of length ≤ η,
    and it preserves cardinals and GCH.
  - ρ, <_i, h_v, lev, H, the G^{(i)}, d^j_ζ and [FR]'s G^{(m)}-colourings c^{(m)}_ζ are the same in V* as in
    W_η[G_P]. (These differ from the H_m-colourings c^m_ζ of (M3).)
  - V* := W_η[G_P × G_R].

### 9.2 The game

𝔊^{T,W}_η is [G5] Def 2.1 (README §2.2). At step a < λ:
- Row plays a row z_a: D_a → ω (D_a = a × η), targets T_a ⊆ a, and commitments 𝒲_a ⊆ [D_a]^{<η} with |𝒲_a| ≤ η;
- Opponent plays a label k_a < η and a reply u_a: D_a → ω_1.

The pair (b, a) has:
- window J_ba = {j ∈ D_b : z_b(j) = z_a(j)};
- (b, a) is *dangerous* if |J_ba| < η;
- (b, a) is a *match* if, moreover, k_b = k_a and u_b↾J_ba = u_a↾J_ba.

A move is *faulty* if some targeted dangerous (b, a) has J_ba ⊄ W for every W ∈ 𝒲_b. Opponent wins at the first
faulty move. Row wins at the first targeted match after non-faulty moves.

*Fixed moves.* Row's moves below are names in W_η that do not depend on the play. So a play is an assignment
a ↦ (k_a, u_a) in V*. Row wins with these fixed moves iff no move is faulty (9.5) and every assignment in V* has a
targeted match. Then "Opponent has no w.s." follows, because a strategy yields an assignment. ([U] Corollary 8.3 = [G5] Cor 8.2;
[OPP10] Proposition 10.1 (H6).)

### 9.3 The graphs H_m and the inputs (M1)–(M4)

Fix m ≥ 1.
- Q(ℵ_m) ∗ A(ℵ_m) is [ELC]'s stage at ℵ_m (README §4). It gives matrix rows z^{(m)}_β: D_β = β × ω_m → E* ⊆ ω
  (β < ω_{m+1}) and a graph H_m on ω_{m+1}.
- For β < θ put J_{βθ} := {j ∈ D_β : z^{(m)}_β(j) = z^{(m)}_θ(j)}.
- N_{H_m}(θ) is the set of H_m-neighbours of θ.
- For d ⊆ D_β put Ω(d) := d^{<ω}.

All four inputs hold in W_η ([EH] 2A.1 (c)). The stages differ ([ADG] BOUND 9.6 F2): (M1) holds from A(ℵ_m) on,
(M2)'s local part at F_{ℵ_m}, (M3) from Q(ℵ_m) on, and (M4) is not tied to a stage. They also hold in V*.
- (M2) survives ω_{m+1}-strategically closed forcing ([EH] 2.5, 2A.1 (b), where EH's λ is θ⁺ = ℵ_{m+1}).
- P^η × R^{η,τ} is (η + 1)-strategically closed, and adds no sequences of length ≤ η (Lemma 9.1). (An earlier
  remark that it is not λ-strategically closed is withdrawn: it was unproved, nothing used it, and in W_η it is
  probably false; [ADG] BOUND 9.6 F2.)
- [EH] states this for R^η. R^{η,τ} has the same closure ([RE] 3E.11B (a)).
- (M2) and (M2′) are used only in W_η, at the set-up.
- **(M1)** [PROVED: [EH] Proposition 1.3, modulo [ELC] 2.5 (b), 3.2, 3.4; EHFULL Referee 1]. Every
  H_m-edge β < θ has |J_{βθ}| < ℵ_m.
- **(M2)** [PROVED: [EH] Theorem 2A.1 (EHFULL Referee 2) with Theorem 2.5 and Corollary 2.6 (EHFULL Referee 1)]. This is
  (M^{<ω})^{club}_{ℵ_m}. Let a club D ⊆ ω_{m+1} be given, with θ ↦ (k_θ, p_θ), k_θ < ω_m and p_θ: Ω(D_θ) → ω_m. Then
  there is an H_m-edge β < θ in D with k_β = k_θ and p_β = p_θ on Ω(J_{βθ}).
- **(M2′) Set-valued choice** [PROVED: [OPP7] Lemma 7.2, from (M2); OPP7 round 12]. Let D ⊆ ω_{m+1} be a club, and let
  𝒜(β) (β ∈ D) be sets of pairs (k, p), with k < ω_m and p: Ω(D_β) → ω_m. Then some θ* ∈ D has the following property. Every
  (k, p) ∈ 𝒜(θ*) has some β ∈ N_{H_m}(θ*) ∩ θ* ∩ D and (k, p′) ∈ 𝒜(β) with p′ = p on Ω(J_{βθ*}).
- **(M3)** [[ELC] 2.5 (b)]. Each H_m↾(ζ + 1) has a proper ω-colouring c^m_ζ in W_η.
- **(M4)** [PROVED: [EH] Proposition 2B.1, with fix F6 (EHFULL Referee 2), for R^η and the rows of 9.4A. It is
  extended to τ by [RE] 3E.11C (referee F), and to lev and κ̂ by [RE] 3E.8E and 3E.4 (c) (iv) (referee D)]. The
  pull-back maps of a vertex v have canonical names,
  decided by any condition p with γ_p ≥ v and v ∈ dom p^R. These maps are b_m, the slice, the copy injections, ψ_v,
  h_v and the block coding. Row values, including d^j_ζ and τ, are not among them.

### 9.4 Row's moves

**9.4A Base rows** ([G] Lemma 8.1, from [F] Theorem B; Referee 2). For a vertex v < λ, the row Φ(v): η → ω is built
block by block. R_j(v) := Φ(v)↾P_j.
- *Upper range* (even values): for ζ > h_v(j − 1), R_j(v)(ζ) = 2·⟨d^j_ζ(v), E^{j−1}_v(ζ)⟩. Here E^{j−1} is the
  E-datum of 9.4B.
- *Copy range* (odd values): for ζ ≤ h_v(j − 1), R_j(v)(ζ) = 2·R_{j−1}(v)(κ^j_v(ζ)) + 1.
  - κ^j_v(ζ) = e^{j−1}_v(ξ^v_ζ) = ρ̄(ξ^v_ζ, v) ∈ P_{j−1}.
  - ξ^v_ζ is the ζ-th element of pred_{j−1}(v) ∪ {v}, the node *read* at ζ. The self point is ζ = h_v(j − 1)
    (referee D).
  - κ^j_v is injective ([COF] 5.1 (iii)).
- Blocks P_0, P_1 are as in [F] Theorem B.

**9.4B The E-datum** ([G] 8.24A; Referees 11–12, OPP7). For m ≥ 1:
- fix a bijection b_m: ω_{m+1} → ω_{m+1} × ω_m, and let C_m = {β ≥ 1 : b_m[β] = β × ω_m}, a club;
- with β = π_m(v), let F^m_v(ζ) = 2·z^{(m)}_β(b_m ζ) if b_m(ζ) ∈ D_β. Otherwise F^m_v(ζ) = 2·c^m_ζ(β) + 1 if
  β ≤ ζ, and 1 if β > ζ. The last case occurs only for β ∉ C_m, and 8.24A omits it (Referee 16);
- σ^m_v(ζ) = z^{(m)}_β(0, ζ) for ζ < ω_m (the slice), and 0 if β = 0;
- F^1 := 0, since π_1 is not free;
- E^j_v(ζ) := ⟨F^j_v(ζ), σ^{j+1}_v(ζ)⟩ is used in block j + 1, with σ^{j+1} read on ω_{j+1}.

So block m + 1 carries levels m and m + 1 of the free data.

**9.4C The final rows Φ^fin** ([G] 8.25F = [RE] 3E.8A + 3E.11A; referees D and F, Referee 14).
- The *κ̂-coordinate*: κ̂_i(ξ) := the coordinate ht_i(ξ) of P_{i+1}, well defined by LIT-ρ (a). At i = 0 this
  uses [F] 4.1 (i), (ii) at i = 0 (3E.8A). It reads only ⟨C_γ : γ ≤ ξ⟩.
- *Copy values.* For j ≥ 2, ζ ≤ h_v(j − 1), ξ = ξ^v_ζ and i = lev(ξ, v) ≤ j − 1:

    R^fin_j(v)(ζ) = 2·⟨R^fin_{j−1}(v)(κ^j_v ζ), E^{j−1}_v(ζ), i, T^j_v(ζ), τ_v(j, ζ)⟩ + 1,

  - T^j_v(ζ) = Φ^fin(v)(κ̂_i(ξ)) if i ≤ j − 2, and 0 if i = j − 1;
  - the recursion is well founded, since κ̂_i(ξ) lies in block i + 1 ≤ j − 1;
  - the 5-tuple code is injective on ω⁵;
  - the upper ranges are those of 9.4A.
- *First components.* For c < a with i = lev(c, a):

    F^fin_a(c) = ⟨Φ(a)(ψ_a c), Φ^fin(a)(ψ_a c), i, Φ^fin(a)(κ̂_i(c)), τ′_a(c)⟩.

  Here ψ_a: a → η are CI_η's injections (README §2.1), computed from ⟨C_γ : γ ≤ a⟩.
- **Row's rows** are z^fin_a(c, ξ) = ⟨F^fin_a(c), Φ^fin(a)(ξ)⟩ for (c, ξ) ∈ D_a, and z^fin_0 = ∅.
- The tags depend on no level m, so one row family serves every m.
- Notation for a pair x < α:
  - A_{xα} := agree(Φ^fin x, Φ^fin α);
  - J_{xα} := the window of z^fin;
  - J¹_{xα} := its set of first coordinates.
- For the statements of 9.4–9.8, the anti-tags τ_v, τ′_v are arbitrary values of the generic. The fusion of 9.9
  fixes the top's anti-tags by a rule (IK^κ) (9.9F). That is a choice of condition, not an input of 9.4–9.8.

**9.4D Legitimacy** [PROVED: [RE] 3E.11C last bullet, [G] 8.25E; referee F]. The rows are ω-valued names in W_η. For
each a, z^fin_a is decided by every condition p with γ_p ≥ a and a ∈ dom p^R, with 9.1's choice of the d^j_ζ
(local pull-backs of ◁-least colourings; [ADG] BOUND 9.6 F3). So they are fixed moves.

**9.4E Targets and commitments.**
- *Targets* ([G] 8.24A):

    T^M_a = {b < a : {b, a} ∈ H, lev(b, a) = m + 1 for some m ≥ 2, π_m(b), π_m(a) ∈ C_m, {π_m(b), π_m(a)} ∈ H_m}.

  T^M does not read labels.
- *Commitments*: 𝒲_b is the family of [G] Lemma 8.9 (a) ([U] Proposition 9.1). It is defined from ρ, ρ̄,
  pred_{j−1}(b), e^{j−1}_b and ψ_b, with no row value (Referee 4).

### 9.5 Windows; no move is faulty

**Lemma 9.5** [PROVED: [G] 8.24B (iii) (Referee 11); [RE] 3E.8B (i) and 3E.11C (referees D, F); [G] 8.25G (a)
(Referee 14)].
- (a) Let the *base realisation rows* be z_a(c, ξ) := ⟨Φ(a)(ψ_a c), Φ(a)(ξ)⟩, and let agree(f, g) = {ζ : f(ζ) = g(ζ)}.
  For every pair, A_{xα} ⊆ agree(Φx, Φα), and J_{xα} ⊆ the window of the base realisation rows. The proof uses recursive
  decoders that strip the tags.
- (b) If (x, α) ∈ T^M has level m + 1, then |J_{xα}| ≤ ℵ_m < η. So every targeted pair is dangerous.
- (c) Every H-edge b < a has J_ba ⊆ W for some W ∈ 𝒲_b. So no move of Row is faulty, whatever Opponent plays
  ([G] Lemma 8.9 (a), Referee 4; its proof reads no row values, and (a) transfers it).

### 9.6 Opponent's data: labels, star levels, folds, patterns

- **Labels and star levels.** A label is κ < η. n_0(κ) is the least n ≥ 1 with κ < ω_n. Put I_c := [3, ω) and the
  star level n(κ) := max(3, n_0(κ) + 1) ∈ I_c. So κ < ω_{n(κ)−1}.
- **Modified addresses** ([RE] 3E.8C; referee D). Fix m ≥ 2 and a vertex v.
  - *Chains.* For ζ in a block j ≥ m + 2 with ζ ≤ h_v(j − 1), let ξ = ξ^v_ζ and i = lev(ξ, v).
    - If i ≤ m, *jump* to κ̂_i(ξ) ∈ P_{≤m+1} and stop.
    - If i ≥ m + 1, take the *standard step* to κ^j_v(ζ) = ρ̄(ξ, v).
    - The chain stops in P_{≤m+1}, or above v's height in its block.
  - addr*_v(ζ) is the endpoint together with the finite record of blocks and step types. For ζ ∈ P_{≤m+1},
    addr*_v(ζ) = (ζ, ∅).
  - *First coordinates* c < v with i = lev(c, v): addr*_v(c) = (i, κ̂, addr*_v(κ̂_i(c))) if i ≤ m, and
    (i, ψ, addr*_v(ψ_v(c))) if i ≥ m + 1.
  - Given v, addr* determines the point.
- **Types of endpoints** ([RE] 3E.8E; [G] 8.24D). Let Z(v) = P_{<m} ∪ (P_m ∩ [0, h_v(m − 1)]), of size ≤ ℵ_{m−1}. An
  endpoint q is:
  - *Z-type* if q ∈ Z(v);
  - *E-type with pull-back (0, q)* if q ∈ P_m and q > h_v(m − 1);
  - *E-type with pull-back b_m(q)* if q ∈ P_{m+1} and b_m(q) ∈ D_{π_m(v)};
  - *dead* otherwise, which includes every endpoint above a height in a block ≥ m + 2.
- **Fold and pattern** ([G] 8.24F with 3E.8E's addresses and types; the conventions of 8.25.1). Each (c, ξ) ∈ D_v has
  the address pair (addr*_v(c), addr*_v(ξ)).
  - fold_m(v) := ⟨h_v(m − 1), the map sending Z-type × Z-type address pairs to the value of u_v there⟩.
  - Let β = π_m(v) ∈ C_m. The pattern P^m_v: Ω(D_β) → ω_m is defined by:
    - P^m_v(t) codes u_v on the pairs (Z-type, E-type with pull-back t) and (E-type with pull-back t, Z-type);
    - P^m_v(s, t) codes u_v on the pairs of E-types with pull-backs s and t;
    - 0 elsewhere.
  - P^m_v := 0 if π_m(v) ∉ C_m.
  - Pat(Ω(d)) denotes the set of such patterns on Ω(d).

**Lemma 9.6 (counts and names)** [PROVED: [G] 8.25G (b), (e) (Referee 14); [RE] 3E.8E's counts (referee D);
[G] 8.24F (Referee 11)]. For m ≥ 2 and every v:
- (a) fold_m(v) takes ≤ ω_m · ℵ_1^{ℵ_{m−1}} = ℵ_m values (GCH). Fix a ground coding of them by ordinals < ω_m.
- (b) Each value P^m_v(t) codes ≤ ℵ_{m−1} slots with ω_1 values, so it is < ω_m after coding. Each P^m_v(s, t)
  codes countably many slots.
- (c) If |d| < ℵ_m, then |Ω(d)| < ℵ_m and |Pat(Ω(d))| = ℵ_m^{<ℵ_m} = ℵ_m.
- The codings of (a)–(c) are fixed in W_η. They cover the values taken in V* because P^η × R^{η,τ} adds no
  sequences of ordinals of length ≤ η, in particular none of length ≤ ℵ_{m−1} (Lemma 9.1; [ADG] BOUND 9.6 F8).
- (d) fold_m(v) and P^m_v are names built from v and u̇ alone. They are decided by every condition p that decides u̇_v
  and has γ_p ≥ v and v ∈ dom p^R. The endpoint types read π_m(v) through D_{π_m(v)}. Addresses read only
  ⟨C_γ : γ ≤ v⟩ and (M4)'s maps, and never row values.

### 9.7 Cleanness and the pull-back

Fix m ≥ 2 and (x, α) ∈ T^M of level m + 1. Let β′ < θ′ be π_m(x) and π_m(α) in increasing order, and put
J := J_{β′θ′}.
- **Critical points** ([RE] 3E.8C).
  - A node ξ is *critical* if lev(ξ, x) = lev(ξ, α) = m + 1 and ρ̄(ξ, x) ≠ ρ̄(ξ, α).
  - A first coordinate c is *critical* if lev(c, x) = lev(c, α) = m + 1 and ψ_x(c) ≠ ψ_α(c).
- **Clean^κ(x, α)**, read for Φ^fin ([RE] 3E.8C, 3E.11C), holds iff:
  - no c ∈ J¹_{xα} is critical; and
  - no x-chain of a point of A_{xα} in a block ≥ m + 2, and none of ψ_x(c) for c ∈ J¹_{xα} of level ≥ m + 1, reads a
    critical node by a standard step.

**Lemma 9.7A (coherence up to critical points)** [PROVED: [RE] 3E.8D (referee D), for Φ^fin by 3E.11C (referee F)].
Assume Clean^κ(x, α).
- (a) Every ζ ∈ A_{xα} in a block j ≥ m + 2 lies below both (j − 1)-heights. The node read at ζ is the same for x and
  for α, with the same level.
- (b) Every node or first coordinate of level ≥ m + 2 for x or for α is coherent.
- (c) For every (c, ξ) ∈ J_{xα}:
  - addr*_x(c) = addr*_α(c) and addr*_x(ξ) = addr*_α(ξ);
  - these addresses name the same points for x and for α;
  - every endpoint lies in A_{xα} ∩ P_{≤m+1}.

**Lemma 9.7B (E-endpoints pull back into J)** [PROVED: [RE] 3E.8B (ii) (referee D), for Φ^fin by 3E.11C (referee F);
[G] 8.24B (Referee 11)].
- Every ζ ∈ A_{xα} ∩ P_{m+1} has ζ < β′ and b_m(ζ) ∈ J.
- Every ζ ∈ A_{xα} ∩ P_m has (0, ζ) ∈ J.

The proof uses (M3), the parity of F^m and the properness of c^m_ζ on the edge {β, θ}.

**Lemma 9.7C (pull-back)** [PROVED: [G] Lemma 8.24G (Referee 11), in the form of [RE] 3E.8E (referee D) and 3E.11C
(referee F)]. Suppose:
- fold_m(x) = fold_m(α);
- Clean^κ(x, α);
- P^m_x = P^m_α on J ∪ J², read through D_{β′}.

Then u_x↾J_{xα} = u_α↾J_{xα}.

*Proof (outline of the cited proof).*
- Let (c, ξ) ∈ J_{xα}. By 9.7A (c), (c, ξ) has the same address pair for x and for α, and both endpoints lie in
  A_{xα} ∩ P_{≤m+1}.
- Equal folds give h_x(m − 1) = h_α(m − 1), so Z(x) = Z(α). By 9.7B every E-type endpoint has its pull-back in J,
  and no endpoint in A is dead.
- So the u-value at (c, ξ) is read:
  - from the fold, if both endpoints are Z-type;
  - from P(t), t ∈ J, if one is Z-type and one E-type;
  - from P(s, t), s, t ∈ J, if both are E-type.

  These agree for x and α. ∎

Nothing in 9.7 reads the label, the star-level convention or a full pattern (Referee 15).

### 9.8 Stabilisation and the diagonal system

**Triples** ([G] §8.8 conventions, Referee 4; [RE] §3F, referee G). Fix m ≥ 1. ⊑_m is used only for m ≥ 2.
- A *level-m triple* is t = (q, y, g), with q ∈ P × R^{η,τ}, a node y ≤ γ_q, and g ∈ ∏_{i∈I_m} ω_{i+1}.
- (r, y′, g′) ≤_m (q, y, g) iff r ≤ q, y ≤_{m+1} y′ and g′ ≥ g.
- (r, y′, g′) ⊑_m (q, y, g) iff r ≤ q, y ≤_m y′ (that is, ρ(y, y′) < ω_m or y = y′) and g′ ≥ g.
  - ⊑_m refines ≤_m.
  - Both orders are transitive, since <_i are tree orders (LIT-ρ (b)).
- A map F is *monotone* for an order if t′ below t implies F(t′) ⊆ F(t).
- t is *stable* for F if F(t′) = F(t) for every t′ below t.
- Stability is hereditary: if t is stable and t″ is below t, then t″ is stable with the same value.

**Lemma 9.8A (parametrised stabilisation)** [PROVED: [G] Lemma 8.8 (Referee 4), over W_η by [FR] §5.1]. Let t_0 be a
level-m triple with y_0 = γ_{q_0}, and let ⟨F_β : β < ω_{m+1}⟩ be ≤_m-monotone maps into P(ω_m). Then some
t* ≤_m t_0 with y* = γ_{q*} and ρ(y_0, y*) = 0 is stable for every F_β.

**Lemma 9.8B ((In1): one level down)** [PROVED: [RE] Corollary 3F.3 (referee G), from 9.8A at level m − 1]. Let t_0
be a level-m triple with y_0 = γ_{q_0}, and let ⟨F_ε : ε < ω_m⟩ be ⊑_m-monotone maps into P(ω_{m−1}). Then some
t* ⊑_m t_0 with y* = γ_{q*} and ρ(y_0, y*) = 0 is stable for every F_ε.

*Proof.*
- On nodes, ⊑_m is ≤_{m−1}.
- Lift a level-m triple to level m − 1 with g(m) := 0. Then apply 9.8A at level m − 1, whose capacity is ℵ_m maps
  into P(ω_{m−1}).
- Read stability back by extending g″ with the lifted coordinate (m). ∎

**Lemma 9.8C (□-guided limits)** [PROVED: [ADG] Lemma 13.1 (referee P3-1: HOLDS WITH FIXES, applied)]. Fix m ≥ 1,
and let ⟨S_θ : θ < ω_{m+1} limit⟩ be a □_{ω_m}-sequence with 0 ∈ S_θ. (ADG writes D_θ. Here D_θ = θ × ω_m.) Let θ < ω_{m+1} be a limit, and let
⟨(q_ξ, b_ξ, g_ξ) : ξ < θ⟩ satisfy:
- (a) the q_ξ decrease, the g_ξ increase, and b_ξ = γ_{q_ξ} increases strictly;
- (b) ρ(b_ξ, b_{ξ′}) < ω_m for all ξ < ξ′;
- (c) at limits ζ < θ, b_ζ = sup_{ξ<ζ} b_ξ, and q_ζ's P-part is ⋃_{ξ<ζ} q^P_ξ ∪ {(b_ζ, {b_ξ : ξ ∈ S_ζ})}.

Define q_θ in the same way, with b_θ = sup_{ξ<θ} b_ξ and g_θ = sup_{ξ<θ} g_ξ. Then:
- q_θ is a condition below every q_ξ;
- ρ(b_ξ, b_θ) < ω_m for all ξ < θ, and ρ(b_0, b_θ) = 0;
- (q_θ, b_θ, g_θ) ⊑_m (q_ξ, b_ξ, g_ξ), and ⊑_m every t with (q_{ξ+1}, b_{ξ+1}, g_{ξ+1}) ⊑_m t.

**Lemma 9.8D (□_{ℵ_m} in W_η)** [PROVED: [ADG] Lemma 13.2 (referee P3-1: HOLDS), modulo Jensen's □ in L and [H] 3.4].
For every m ≥ 1, W_η has a □_{ω_m}-sequence on ω_{m+1}.

**Definition 9.8E (the task maps)** ([G] §8.26; Referee 14). Let m ∈ I_c, β ∈ C_m, J ∈ [D_β]^{<ℵ_m},
p̄ ∈ Pat(Ω(J)) and f < ω_m. V_t(β, J, p̄, f) is the set of k < ω_{m−1} for which some r_w ≤ q and v satisfy:
- y <_m v ≤ γ_{r_w};
- min C^{(i)}_{h_v(i)} > g(i) for all i ∈ I_m;
- r_w ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ^m_v↾Ω(J) = p̄.

V_t(β, p, f) is the same set, for a full pattern p ∈ Pat(Ω(D_β)) in place of p̄.

Facts [PROVED, 8.26; Referee 14]:
- these maps are ⊑_m-monotone;
- V_t(β, p, f) ⊆ V_t(β, J, p↾Ω(J), f);
- for each β there are ℵ_m maps V(β, J, p̄, f), because |D_β| ≤ ℵ_m and by 9.6 (c).

**Construction 9.8F (the diagonal system)** [PROVED: [G] 8.26A (Referee 14), modulo 9.8B, 9.8C, 9.8D]. Let
s_0 = (q, b_0, g) be a level-m triple with b_0 = γ_q. Fix a □_{ω_m}-sequence ⟨S_θ⟩ by 9.8D. By recursion on
θ < ω_{m+1}, with all choices ◁-least:
- t_θ ⊑_m s_θ is 9.8B's triple for the ℵ_m maps V(θ, J, p̄, f), J ∈ [D_θ]^{<ℵ_m}. If θ ∉ C_m, then t_θ := s_θ.
- s_{θ+1} is an attach above t_θ that keeps g, with ρ = 0.
- At limits, s_θ is 9.8C's bound.

Then:
- ⟨t_θ⟩ is ⊑_m-decreasing;
- ρ(b_0, y_{t_θ}) = 0 for every θ;
- *heredity*: for β ∈ C_m with β ≤ θ, t_θ is stable for every map V(β, J, p̄, f), with the value it has at t_β.

No lower bound of the whole system is needed, and none exists ([ADG] Theorem 12.3 and §13.3, ZFC).

**Proposition 9.8G (the diagonal choice; [F15] L1)** [PROVED: [G] 8.26B (Referee 14), modulo 9.8F and (M1), (M2′)].
For θ ∈ C_m put

  𝒜(θ) := {((k, f), p) : p ∈ Pat(Ω(D_θ)), f < ω_m, k ∈ V_{t_θ}(θ, p, f)},

with (k, f) coded below ω_m. 𝒜 ∈ W_η, since V_t is defined from the forcing relation of W_η. Then some limit
θ* ∈ C_m has the following property. For every ((k, f), p) ∈ 𝒜(θ*)
there is β ∈ N_{H_m}(θ*) ∩ θ* ∩ C_m with

  k ∈ V_{t_{θ*}}(β, J_{βθ*}, p↾Ω(J_{βθ*}), f),

and t_{θ*} is stable for this map.

*Proof.* Apply (M2′) on the club C_m ∩ Lim. This gives β and p′ = p on Ω(J), where J = J_{βθ*}. Then
k ∈ V_{t_β}(β, p′, f) ⊆ V_{t_β}(β, J, p↾Ω(J), f). J ⊆ D_β and |J| < ℵ_m by (M1), so this map was stabilised at
step β. Heredity carries it to t_{θ*}. ∎

This is how the capacity bound |pred_m(z)| ≤ ℵ_m is respected: each β's ℵ_m maps are stabilised at β's own step,
and only t_{θ*} is used.

### 9.9 The fusion

The fusion is [FR] §5.4, that is, [COF] 10.6 / Theorem 6.6 with [G8] (U2)'s changes, with four modifications. They
are the staircase (9.9A), the pattern tasks (9.9C), the bookkeeping (9.9D) and the top's anti-tags (9.9F). Fix
P × R^{η,τ}-names (k̇, u̇) in W_η for an assignment, and a condition p̂. Then build everything below p̂.

**9.9A Staircase** ([FR] §5.2; [G] 8.26D; [RE] 3F.1 (referee G)). This is a recursion on the levels n ∈ J = [1, ω),
as in [COF] Lemma 6.4 with base 1, starting below p̂.
- At level n, take 9.8A's triple for [COF]'s colour map U_n. For n + 1, start from (q*_n, y*_n, g*_n↾I_{n+1}).
- If n ∈ I_c, continue with 9.8F below it, where s_0 is the 9.8A-triple and θ*_n is given by 9.8G.
  - Put t*_n := t_{θ*_n}. For n ∈ I_c, **(q*_n, y*_n, g*_n) denotes t*_n**; otherwise it is the 9.8A-triple.
  - The next level starts with an attach above it, with ρ = 0.
- For n ∉ I_c, θ*_n ∈ C_n is arbitrary: pairs of level 3 are never used. Put θ* := ⟨θ*_n⟩_{n≥2}.
- The limit r_ω, with top α_0, comes from [COF] 6.4's limit rule. Put ĝ(i) := sup_{n<i} g*_n(i) < ω_{i+1}.

**Lemma 9.9A (the staircase)** [PROVED: [RE] Lemma 3F.1 (a), (d) (referee G); [COF] 6.4].
- Every consecutive ρ-value in the staircase is 0. So [COF] 6.4 gives y*_n <_{n+1} α_0 for every n.
- For m ∈ I_c, ρ(y*_m, α_0) < ω.
- t*_m ≤_m its 9.8A-triple, so t*_m is still stable for U_m.
- The conditions descend: r_ω ≤ q*_n for every n.

**9.9B Set-up** ([FR] 5.3). 𝐱 uses X and the enumerations of 9.9C. These are defined from 9.8 and 9.9A data only,
so this forward reference is not circular. Let 𝐱 be the tuple of the following:
- P × R^{η,τ}, k̇, u̇ and p̂;
- the staircase data, the systems ⟨t_θ⟩ and θ*;
- ⟨C⃗^{(i)}⟩, X and r_ω;
- b_m, the fold coding of 9.6 (a), z^{(m)} and H_m, which 9.9E's A reads ([ADG] BOUND 9.6 F5);
- ◁ (a well-order of H(Θ′), Θ′ < Θ, so ◁ ∈ H(Θ); 9.1) and the enumerations of 9.9C.

Apply SCP_ω ((G2); [TOWER] Theorem 4.3) to 𝐱 and ĝ. This gives submodels M′_ν (ν < ℵ_ω), whose unions M′^{(j)}
are elementary ([TOWER] 4.3 (a)); only the unions are used ([ADG] BOUND 9.6 F4). It also gives points
t^S_ζ ∈ ∏_{i∈I_n} ω_{i+1} for ζ ∈ B_n, and χ ∈ ∏_i ω_{i+1}.
- For ν ∈ B_n write bl(ν) := n, and bl(ν) := 0 for ν ∈ B_pre. So p_ν ∈ M′^{(1)} there ([FR] 5.4: M′^{(j_0)}).
- M′^{(n)} denotes the model that SCP attaches to block n ([TOWER] 4.3 (a)–(e); [FR] 5.3–5.4). Clause (e) is the
  capture clause: if A ∈ M′^{(m+1)} is large-min-C cofinal on I_m, then t^S_ζ ∈ A for some ζ ∈ B_m.

**9.9C Tasks.** X consists of:
- [COF] 10.6's colour tasks (0, n, k) and function tasks (1, f);
- the *pattern tasks* (2, m, k, f, β, ȷ̄) for m ∈ I_c, where:
  - β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m;
  - ȷ̄ < ω_m indexes p̄ ∈ Pat(Ω(J_{βθ*_m})) in the ◁-least enumeration (by 9.6 (c));
  - f < ω_m;
  - k ∈ V_{t*_m}(β, J_{βθ*_m}, p̄, f).

  Optionally, a copy index ι < ω_{m+1} may be added. This gives ℵ_{m+1} arms per task ([OPP9]).

Each pattern task lies in M′^{(m+1)} ([RE] 3F.2 (4)): its entries are ordinals < ω_{m+1}, and the enumerations are
in 𝐱.

**9.9D Bookkeeping** [PROVED: [RE] 3F.2's fix (referee G)]. Every task of X is given to a limit stage of some block
B_n. This uses the bijection ξ ↦ ω_n + ω·ξ between ω_{n+1} and the limit stages of B_n, with [F] Theorem 9.6's
pairing π_n and e′. Each pattern task (2, m, …) is given to a limit stage of B_m. Successor stages get the null
task: attach at w_ν with ρ = 0.

**9.9E The stages** ([FR] 5.4; [COF] 6.5, 10.3).
- The fusion ⟨p_ν : ν < ℵ_ω⟩ starts with p_0 := an attach at α_0 below r_ω, after the domain step, with top w_0
  and ρ(α_0, w_0) = 0. It has
  p_ν ∈ M′^{(bl(ν)+1)} and tops w_ν.
- It keeps the invariant dom p^R_ν ⊆ w_ν by the *domain step*: before p_0, and before each attach that follows a
  capture, the P-part is extended past sup dom p^R.
- *Pattern task (2, m, k, f, β, ȷ̄) at a limit stage ν ∈ B_m* (the capture step). Put J := J_{βθ*_m}. Let A be the
  set of h_v↾I_m for which some condition r_w ≤ p_ν and vertex v with w_ν <_m v ≤ γ_{r_w} have
  r_w ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ^m_v↾Ω(J) = p̄.
  - A is large-min-C cofinal on I_m. Lemma 9.9H shows this using p_ν, w_ν, the staircase and 9.8F.
  - So SCP's clause (e) gives the least ζ ∈ B_m with t^S_ζ ∈ A. Take the ◁-least witnesses r_w and x_ν ∈ M′^{(m+1)}
    with h_{x_ν}↾I_m = t^S_ζ. Then x_ν ∈ dom r_w^R, because r_w decides π_m(x_ν).
  - Then take the domain step, and attach at x_ν with ρ(x_ν, w_{ν+1}) = 0.
- *Colour tasks*: [COF] 10.6's capture (in the <_{n+1}-cone), then the domain step and an attach.
- *Function tasks*: Raise ([COF] Lemma 10.3).
- *Null tasks, and tasks at a stage of another block*: attach.
- *Limits λ′*: the P-part is given by [COF] 6.5 (ii), with the limit rule C_{w_{λ′}} = {w_ξ : ξ < λ′}. The R-part
  is the union.

**9.9F The top and (IK^κ)** ([FR] 5.4 Top; [RE] 3E.11A). Let α := sup_ν w_ν, C_α := {w_ν : ν < ℵ_ω} and
s := ⋃_ν p^R_ν. Let Ar be the set of stages ν at which an attach took place at some x_ν ∈ (w_ν, w_{ν+1}) ∩ dom p^R_{ν+1}.
The top entry is (θ*, τ′_α, τ_α), where:
- τ′_α(c) is the least n ≠ τ′_{x_ν}(c) if c ∈ [w_ν, x_ν) for some ν ∈ Ar, and 0 otherwise;
- for j ≥ 2 and ζ < ω_j, τ_α(j, ζ) is the least n ≠ τ_{x_ν}(j, ζ) if ζ ≤ h_α(j − 1) and ξ^α_ζ ∈ [w_ν, w_{ν+1}) for
  some ν ∈ Ar, and 0 otherwise.

Let r := (⋃_ν p^P_ν ∪ {(α, C_α)}, s ∪ {(α, (θ*, τ′_α, τ_α))}).

**Lemma 9.9F (legality)** [PROVED: [RE] 3E.11B (b) (referee F); [FR] 5.4]. r is a condition below every p_ν.
- The intervals [w_ν, w_{ν+1}) are disjoint, so at most one value is forbidden at each point.
- p_{ν+1} decides x_ν's entry, because x_ν ∈ dom p^R_{ν+1}.
- α ∉ dom s, by the invariant.

**Lemma 9.9G (verification facts)** [PROVED: [FR] 5.5 (referee F1); [COF] 6.5 (d), 6.6; [RE] 3F.1 (b), (c) (referee
G)]. Write u ⊴ w for C_u = C_w ∩ u.
- (a) *Stage-local.* At every limit stage ν, the limit rule gives C_{w_ν} = {w_ξ : ξ < ν}, so w_0 = min C_{w_ν} and
  ρ(w_0, w_ν) = 0. With ρ(α_0, w_0) = 0 (9.9E), ρ(y*_m, α_0) < ω (9.9A) and LIT-ρ (b) applied twice, this gives
  ρ(y*_m, w_ν) < ω_m for m ∈ I_c. It is fixed at stage ν, before ν's task runs.
- (a′) *At the top.* w_ν ⊴ α for every limit ν, since C_α = {w_ν : ν < ℵ_ω}.
- (b) ρ(y*_m, α) < ω_m for m ∈ I_c, since w_0 = min C_α.
- (c) h_α(i) = χ(i). For every n: r ≤ q*_n, y*_n <_{n+1} α, and min C^{(i)}_{h_α(i)} > ĝ(i) ≥ g*_n(i) on I_n.
- (d) If x_ν was captured at a stage ν ∈ B_m, then ω_m < ν + 1 ≤ ρ(x_ν, α) < ω_{m+1}. So lev(x_ν, α) = m + 1, and
  {x_ν, α} ∈ H, because h_{x_ν}↾I_m = t^S_ζ.

**Lemma 9.9H (the capture step is possible)** [PROVED: [G] 8.26D (Referee 14); [RE] Proposition 3F.2 (referee G);
isolated as [OPP9] Proposition 9.4 (round 15). Modulo 9.8F's heredity, (M1), 9.9G (a), [COF] 10.3 and 5.1 (ii)]. In
the capture step of 9.9E, A is large-min-C cofinal on I_m, and A ∈ M′^{(m+1)}. So the stage produces
x_ν ∈ (w_ν, w_{ν+1}) ∩ dom p^R_{ν+1}, with:
- w_ν <_m x_ν;
- p_{ν+1} ⊩ k̇(x_ν) = k ∧ π_m(x_ν) = β ∧ fold_m(x_ν) = f ∧ Ṗ^m_{x_ν}↾Ω(J) = p̄.

In particular ν ∈ Ar.

*Proof.*
- A is definable from p_ν, w_ν, the names, the task and P × R^{η,τ}, all in M′^{(m+1)}. So A ∈ M′^{(m+1)}.
- *Stability.* J = J_{βθ*_m} ⊆ D_β has size < ℵ_m by (M1). So V(β, J, p̄, f) is one of the maps stabilised at step β
  of 9.8F. By heredity, t*_m = t_{θ*_m} is stable for it.
- *Cofinality.* Let a bound h be given.
  - Raise gives q ≤ p_ν with top z′, ρ(w_ν, z′) = 0 and heights above h.
  - Put g′ := max(g*_m, h). Then (q, z′, g′) ⊑_m t*_m, because q ≤ p_ν ≤ q*_m and
    ρ(y*_m, z′) ≤ max(ρ(y*_m, w_ν), 0) < ω_m by 9.9G (a).
  - By stability, k ∈ V_{(q,z′,g′)}(β, J, p̄, f). A witness v has z′ <_m v, hence w_ν <_m v, and its heights on I_m
    exceed h ([COF] 5.1 (ii)). By 9.8E's threshold clause, also min C^{(i)}_{h_v(i)} > g′(i) ≥ h(i) on I_m. So A is
    large-min-C cofinal; this is why g′ includes h.
- The rest is 9.9E's capture step. ∎

### 9.10 The selected form, and the private kill

**Definition 9.10B ((Cap^{sel}), the selected form).** (Cap^{sel}) is the following statement about the run of 9.9
below p̂. Suppose r′ ≤ r decides κ = k̇(α), f* = fold_m(α) and p* = P^m_α, with m = n(κ). Then for some
β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m there is an arm x = x_ν, at a limit stage ν ∈ Ar ∩ B_m, with:
- w_ν <_m x;
- r′ ⊩ k̇(x) = κ ∧ π_m(x) = β ∧ fold_m(x) = f* ∧ P^m_x↾Ω(J_{βθ*_m}) = p*↾Ω(J_{βθ*_m});
- lev(x, α) = m + 1, {x, α} ∈ H and x ∈ T^M_α.

**Proposition 9.10C ((Cap^{sel}) holds)** [PROVED: [G] 8.26.1B / 8.26D's verification (Referees 14, 15), modulo
9.8G, 9.9C–D, 9.9G and 9.9H].
- *The top is a witness.* (r′, α) witnesses κ ∈ V_{t*_m}(θ*_m, p*, f*):
  - r′ ≤ r ≤ q*_m, by 9.9G (c);
  - y*_m <_m α, by 9.9G (b);
  - the thresholds hold on I_m, by 9.9G (c);
  - π_m(α) = θ*_m;
  - κ < ω_{m−1}.

  So ((κ, f*), p*) ∈ 𝒜(θ*_m).
- 9.8G gives β with κ ∈ V_{t*_m}(β, J, p*↾Ω(J), f*), where J = J_{βθ*_m}. So the pattern task
  (2, m, κ, f*, β, ȷ̄), with p̄ = p*↾Ω(J), is in X.
- By 9.9D it ran at a limit stage ν ∈ B_m, and 9.9H gives its arm x_ν. Also r′ ≤ r ≤ p_{ν+1}.
- 9.9G (d) gives the level and the H-edge. β and θ*_m lie in C_m and are H_m-adjacent, so x_ν ∈ T^M_α. ∎

*Remark (why only the selected form).*
- The "every live task" form, stated with full patterns and <_{m+1}-liveness, is false ([F16] G3; [OPP9]
  Proposition 9.1, round 15: HOLDS WITH FIX).
- The only use of capture is the task that the top selects.
- [OPP9] Remark 9.5 (not yet refereed there) adds that invariants built from ρ(ξ, ·), ξ < w_ν, are constant on the
  <_m-cone of w_ν, and that their constant is the top's value.

**Theorem 9.10D (the private kill)** [PROVED: [RE] Theorem 3E.11D (referee F). It is stated there for the fusion of
[G] 8.25B. [RE] §3F's Consequence (referee G) transfers it to the present fusion. That Consequence is labelled
conditional on L1's inputs, and these are discharged here by 9.8B–G. Referee 15 checked the transfer]. Let m ≥ 2,
let ν ∈ Ar ∩ B_m be a limit stage, and let x = x_ν with (x, α) ∈ T^M of level m + 1 and w_ν <_m x. Then
r ⊩ Clean^κ(x, α).

*Proof (outline of the cited proof).*
- w_ν ⊴ α (9.9G (a′)). So [RE] 3E.8G (a) (referee D) places every critical node and every critical first coordinate
  of (x, α) in [w_ν, x).
- *First clause.* A critical c lies in [w_ν, x). (IK^κ) gives τ′_α(c) ≠ τ′_x(c), so F^fin_x(c) ≠ F^fin_α(c), and
  c ∉ J¹_{xα}.
- *Chains.* Suppose a chain from a point of A_{xα} reads a critical node ξ_k by a standard step, and let k be the
  first such step.
  - Up to step k the positions are common and stay in A_{xα}, by 3E.8D (a), (b).
  - At step k, ξ_k ∈ [w_ν, w_{ν+1}), so (IK^κ) gives τ_α(j_k, ζ_k) ≠ τ_x(j_k, ζ_k). So the copy values at ζ_k differ,
    which contradicts ζ_k ∈ A_{xα}.
- *First coordinates* of level ≥ m + 1 reduce to the chain case.
- The combinatorial data are decided by r, so r forces Clean^κ. ∎

The proof uses only the following, and all of them hold in 9.9: ν is a limit; w_ν <_m x; (x, α) ∈ T^M; (IK^κ);
dom p^R_ν ⊆ w_ν; and 3E.8G (a).

### 9.11 Assembly

**Theorem 9.11 (Row wins 𝔊^{T,W}_{ℵ_ω})** [= Theorem 8.26.1D. PROVED modulo the items of 9.1–9.10 and their inputs
(9.14). The records are:
- Referee 15 refereed the composed statement as 8.26.1D (CORRECT WITH FIX, fixes applied).
- Referee 16 refereed §9's exposition, including the proof texts of 9.6, 9.7C, 9.8B and 9.11 (no step WRONG or GAP;
  fixes applied, 9.15).
- [OPP9] round 15 and [OPP10] round 16 found no escape]. In V* = W_η[P^η × R^{η,τ}], no move of Row's fixed moves (z^fin, T^M, 𝒲) is faulty, and every assignment
has a targeted match. So Row wins 𝔊^{T,W}_η with these fixed moves.

*Proof.* No move is faulty, by 9.5 (c). Fix names (k̇, u̇) for an assignment and a condition p̂. It suffices to find
r′ ≤ p̂ forcing a targeted match.
- (1) *Fusion.* Run 9.9 below p̂, for all m ∈ I_c at once. This is possible because the staircase is built level by
  level at the set-up, so m need not be known in advance. Let r be the top condition, with top α (9.9F).
- (2) *The top's data.* Take r′ ≤ r deciding κ = k̇(α), then m := n(κ) ≥ 3, then f* := fold_m(α) and
  p* := P^m_α. This is possible because these are ≤ ℵ_m-sequences of ordinals, which P × R^{η,τ} does not add
  (Lemma 9.1). The anti-tags of α are already fixed in r (9.9F).
- (3) *The arm.* (Cap^{sel}) (9.10C) gives β and x = x_ν, with:
  - ν ∈ Ar ∩ B_m a limit stage, and w_ν <_m x;
  - (x, α) ∈ T^M of level m + 1;
  - r′ forces k̇(x) = κ, π_m(x) = β, fold_m(x) = f* and P^m_x = p* on Ω(J_{βθ*_m}).
- (4) *Cleanness.* By 9.10D, r ⊩ Clean^κ(x, α), so r′ forces it too.
- (5) *Pull-back.* Here β′ = β < θ′ = θ*_m and J = J_{βθ*_m}, with J ∪ J² ⊆ Ω(J). So 9.7C applies under r′, and gives
  r′ ⊩ u_x↾J_{xα} = u_α↾J_{xα}.
- (6) *The match.* The labels are equal (κ), x ∈ T^M_α, and |J_{xα}| ≤ ℵ_m < η by 9.5 (b). So (x, α) is a targeted
  dangerous pair with equal labels and equal replies on the window: a targeted match, forced by r′.
- (7) *Density.* Such r′ exist below every p̂. So every assignment in V* has a targeted match. ∎

*One convention.* Steps (1)–(7) use only the conventions of 9.6 and 9.9: the label k̇ alone; n(κ) = max(3,
n_0(κ) + 1); I_c = [3, ω); pattern tasks with patterns restricted to Ω(J_{βθ*}); every task at a limit stage.
9.7C reads only equal folds, equal patterns on J ∪ J², Clean^κ and (x, α) ∈ T^M (Referee 15).

### 9.12 Transfer, and closing (A)

**Proposition 9.12 (the [G5] interface)** [PROVED: [OPP10] Proposition 10.1 (round 16: HOLDS)]. Every hypothesis of
[G5] Theorem 8.1, in the fixed-row form of [G5] Cor 8.2, holds in V := V* with Row's moves (z^fin, T^M, 𝒲):
- (H0) V* ⊨ ZFC + GCH, cf η = ω and λ = η⁺. This is Lemma 9.1.
- (H1)–(H3) The rows, targets and commitments are of the right form, by 9.4C–E.
- (H4) Every targeted dangerous pair is covered by a commitment. Indeed 8.9 (a) covers every H-edge (9.5 (c)).
- (H5) Every assignment has a targeted match, by 9.11.
- (H6) The play rule holds, by 9.2.

So [G5] Theorem 8.1 applies over V*, or over any λ-strategically closed extension of V* (README Lemma 2.8).

**Corollary 9.12A (descent to W_η[P^η])** [PROVED: [FR] Lemma F.3 (c) with [G] Lemma 2.1 (Referee 1), and Lemma 9.1;
Referee 15]. In W_η[P^η], Opponent has no winning strategy in 𝔊^{T,W}_η. A strategy there is still one in V*, and
there it loses.

**Theorem 9.12B (closing (A): LH^0(ℵ_ω) in README's 𝔻4)** [PROVED: [OPP10] Lemma 10.2A and Proposition 10.2 (round 16:
HOLDS WITH FIX, applied), modulo Theorem 9.11, README Lemma 2.8, [G] Lemma 2.1, README §3.3's λ-strategic closure of
S = C(λ) ∗ A(λ), and README Lemma 7.5 (b). The killer is also modulo README Theorem 7.11 (itself modulo [G5] §§4–7
and [COF] 2.1, 2.3), Lemma 3.4, (SC1), Lemma 2.7 and [LIT-CF]]. Let W_η⁺ = W_η[G_P × G_{R^η}][G_S] be README's model, with X_λ =
P^η × R^η (Def 3.3). (Here G_{R^η} is R^η-generic. Elsewhere in §9, G_R is R^{η,τ}-generic.) Then Opponent has no winning strategy in 𝔊^{T,W}_η in W_η⁺. So LH^0(ℵ_ω) holds in README's
unchanged 𝔻4, and after P_Λ^η there is a killer of ℵ_{ω+1}, which survives to the final model.

*Proof (outline of [OPP10] 10.2).*
- *Splitting.* T is the poset of the anti-tag parts t(v) = (τ′_v, τ_v), with dom t ∈ [λ]^{≤η}, ordered by extension.
  s ↦ (s_π, s_τ) embeds R^{η,τ} densely into R^η × T. T is < λ-closed, and stays so in W_η⁺, since W_η⁺ adds no
  sequences of length < λ of elements of W_η.
- *Genericity.* Let G_T be T-generic over W_η⁺. Then G′ := e⁻¹[G_{R^η} × G_T] is R^{η,τ}-generic over W_η[G_P]. So
  V* := W_η[G_P × G′] = M[G_T] is a model of Theorem 9.11, where M = W_η[G_P × G_{R^η}].
- *Rise.* G_S is S-generic over V*, by the product lemma (S and T lie in M). S is still λ-strategically closed in
  V*, since T is < λ-closed in M, so partial plays of length < λ in V* lie in M ([OPP10] 10.2 (2), (4)). By README Lemma 2.8, Row's fixed
  moves still win in V*[G_S] = W_η⁺[G_T].
- *Descend.* W_η⁺[G_T] adds no sequences of length < λ over W_η⁺. So a winning Opponent strategy in W_η⁺ would still
  win in W_η⁺[G_T] ([G] Lemma 2.1), which is a contradiction.
- *Killer.* README Theorem 7.11 (I1: "Opponent has no w.s." suffices), applied in W_η⁺, gives a killer of λ after
  P_Λ^η. It survives by README Lemma 2.7, with [LIT-CF] for the class tail ([OPP10] 10.2 (7)). ∎

The order matters. "Descend, then rise by 8.19B", as first sketched in 8.26.1F (A) and [F16] G5 (A), is not
justified: 8.19B (c) blocks it ([OPP10] Remark 10.3).

*Other readings.*
- In FREE's design, where the slot is X_λ = P^η alone, the same conclusion is [FR] Prop F.8 (b)'s full-game bullet.
  That bullet is modulo [G] Theorem 1.1 (I1) and GLOBAL Lemma 5.2, with [G] Lemma 8.19B.
- In FREE's design this also needs [RE] 3E.11B (a), which gives F.8 (b) for R^{η,τ}.
- *Closing (B)* [not proved in this file; [ADG] BOUND.md Proposition B.6, referee P5-1: HOLDS, for the truncation].
  With X_λ := P^η × R^{η,τ}, Theorem 9.11 is literally README's (RL) at ℵ_ω. For the full 𝔻4 over L⁻, the re-reading
  of README Theorem A for the new slot is still SKETCH (8.26.1F).

### 9.13 The bounded theorem: what it still needs

**Corollary 9.13 (= 8.26.1G; [ADG] BOUND.md Theorem B)** [not proved in this file. BOUND.md labels it PROVED modulo
its §7 inputs, among them (Red) below. Referee P5-1 found no failing step, and a second pass P5-2 was pending]. Let 𝔻^b := 𝔻4↾ℵ_{ω·2} with X_{ℵ_{ω+1}} := P^η × R^{η,τ}
(closing (B)). This is a set forcing over L. In L^{𝔻^b}:
- ZFC + GCH hold, with the cardinals and cofinalities of L;
- every successor μ ∈ [ℵ_2, ℵ_{ω·2}) has a killer, in particular ℵ_{ω+1};
- no cardinal ≤ ℵ_{ω·2} is a witness for ℵ_1.

*Status.* The two SKETCH steps of 8.26.1G are:
- (i) closing (B) of the X-slot;
- (ii) the transfer of the inputs of Theorem 9.11 from W_η of 𝔻4 over L⁻ to the W_η of 𝔻^b.

[ADG] BOUND.md (p1175adg, Phase 5) addresses both:
- (ii) is reduced to **(Red)** by Lemma B.4 and Corollary B.5. (Red) says that the proof of Theorem 9.11 uses W_η
  only through the facts (W1)–(W7). It has been checked three times at the level of citations: by BOUND, by P5-1,
  and by [OPP10] §3. It has not been checked line by line;
- (i) is Proposition B.6;
- the killer of ℵ_{ω+1} is Theorem B.7 ([G5] Theorem 8.1 at cf ω);
- Lemma 9.0 in bounded form is Lemma B.8;
- the successors of regulars are B.3, whose [COF 2.1–2.3] cases are vacuous below the bound.

BOUND.md labels Theorem B PROVED modulo four groups of inputs:
- Theorem 9.11 with its inputs;
- (Red), listed separately;
- the list (L) of README §2.5, without [LIT-CF];
- the working notes behind README Theorem A (i)–(ii), read in 𝔻^b.

*Update (1 Jan 2027, about 20:20 CET, from [ADG] BOUND.md §§8–9).* P5-2 is done: every PROVED item of BOUND holds
relative to its stated inputs. (Red) is now BOUND Proposition B.9, a line-by-line verification of §§9.1–9.11 (referee
P6-1: HOLDS WITH FIXES; no use of the ground beyond (W1)–(W7)). So items (1) and (2) below, and the "modulo (Red)" in
(3), are discharged. P6-1's flags on §9 (BOUND 9.6 F1–F10) are applied above; none changes a conclusion. B.9 reads
§9 as it stood at about 19:50 CET.

**What 9.13 still needs, precisely.**
- (1) BOUND.md's second referee pass P5-2, on its additions after [OPP10]. P5-1 is done: no failing step, with its
  fixes applied.
- (2) (Red), which is checked at the level of citations only.
- (3) The inputs of Theorem 9.11 (9.14). All are PROVED and refereed for 𝔻4 over L⁻. Their transfer to 𝔻^b is
  BOUND B.4–B.5, modulo (Red).
- (4) The cited literature (L): [LIT-IT], [LIT-ℵ1], LIT-ρ, LIT-LHR, [E] Lemma 8.2, Jensen's □ in L, [G5] Def 2.5,
  Lemma 4.3 and Theorem 8.1 (cf ω), and [F] Lemmas 5.1–5.6, 6.1, 9.2 and Theorems 4.2, 9.6.
- (5) The working notes behind README Theorem A (i)–(ii), with their README referee records (T-R1, E-R1, GL-R1,
  F-R1).

Not needed on BOUND.md's route: closing (A), README Theorem 7.11 / Remark 9.2′, and [COF 2.1–2.3]. [LIT-CF] and class
forcing are not needed either, but only in the sense of BOUND §7 I′: the [LIT-CF]-dependent clauses of the cited
notes are replaced by B.1 and B.4.

*With closing (A) instead.* In the full 𝔻4, 9.12B gives the killer of ℵ_{ω+1} with no change of design. It is modulo
README Theorem 7.11 ([G5] §§4–7, [COF] 2.1, 2.3) and, for the class tail, [LIT-CF]. A bounded version on this route is
BOUND.md Remark B.6′, which reads Proposition 10.2 in the truncation. It is modulo 10.2A, 10.2, B.5 (so (Red)),
B.1–B.3, B.8, README 2.7, and README 7.11 at cf ω. It is one of BOUND's additions awaiting P5-2. So the bounded
corollary is stated on closing (B), and the unbounded killer of ℵ_{ω+1} on closing (A) (9.12B).

Whether this is the first model with a killer at ℵ_{ω+1} ([F16] N1) is not checked.

### 9.14 Inputs of Theorem 9.11, with referee records

| Item | Where | Referee record |
|---|---|---|
| Good ground, GCH, SCP_ω (e) | [FR] F.0; [TOWER] 2.4, 4.3, 5.1; [G] 8.15 | F1; R1 (TOWER 4.3: HOLDS); Referee 5 |
| Lemma 9.1 (product) | [G] 8.8.0; [RE] 3E.11B (a) | Referee 4; referee F |
| (M1), (M2), (M3), (M4) | [EH] 1.3, 2.5, 2A.1, Cor 2.6, 2B.1; [ELC] 2.5 (b); [RE] 3E.11C, 3E.8E | EHFULL Referee 1 (1.3, 2.5, 2.6) and Referee 2 (2A.1, 2B.1), fixes applied; README §4 (E-R1); referees D, F |
| (M2′) set-valued choice | [OPP7] Lemma 7.2 | OPP7 round 12 |
| Base rows, windows | [G] Lemma 8.1, 8.24A–B; [F] Theorem B; [R] Prop W | Referees 2, 11; OPP7 |
| Commitments, no faults | [G] Lemma 8.9 (a); [U] Prop 9.1; W_η reading [G] 8.15 (c) | Referee 4; Referee 5 (8.15 (c)); [OPP10] 10.1 (H4): covers every H-edge |
| κ̂-rows, 3E.8B–D, 3E.8G (a) | [RE] 3E.8A–D, G | referee D; OPP8 |
| Φ^fin, R^{η,τ}, (IK^κ) legality, 3E.11C | [RE] 3E.11A–C; [G] 8.25F–G | referee F; Referee 14 |
| Folds, patterns, counts | [G] 8.24F, 8.25G; [RE] 3E.8E | Referees 11, 14; referee D |
| Pull-back 9.7C | [G] 8.24G in [RE] 3E.8E / 3E.11C form | Referee 11; referees D, F |
| 9.8A Lemma 8.8 | [G] §8.8; [FR] §5.1 | Referee 4; F1 |
| 9.8B (In1) | [RE] Cor 3F.3 | referee G |
| 9.8C–D (In2) | [ADG] 13.1–13.2 | P3-1 (HOLDS; 13.1 with fixes, applied) |
| 9.8F–G diagonal system and choice | [G] 8.26A–B | Referee 14 |
| 9.9A staircase, 9.9G (a)–(b) | [RE] 3F.1; [COF] 6.4 | referee G |
| 9.9D bookkeeping | [RE] 3F.2 fix | referee G |
| 9.9E–G fusion, top, verification | [FR] §§5.3–5.5; [COF] 6.5, 6.6, 10.3, 10.6 | F1; referee F (3E.11B) |
| 9.9H capture step | [G] 8.26D; [RE] 3F.2; [OPP9] 9.4 | Referee 14; referee G; OPP9 round 15 |
| 9.10C (Cap^{sel}) | [G] 8.26.1B | Referees 14, 15 |
| 9.10D private kill | [RE] 3E.11D; [RE] §3F Consequence | referee F; referee G; Referee 15 |
| 9.11 assembly | [G] 8.26.1D | Referee 15 |
| 9.12 interface, descent, closing (A) | [OPP10] 10.1, 10.2A, 10.2; README 2.8, 7.11; [FR] F.3 (c), F.8 (b); [G] 1.1, 2.1, 8.19B; [GLOBAL] 5.2 | OPP10 round 16 (10.1 HOLDS; 10.2A HOLDS; 10.2 HOLDS WITH FIX); F1; Referee 1 ([G] 1.1, 2.1); Referee 7 ([G] 8.19B, side-route fix); GLOBAL R1 (Lemma 5.2: HOLDS); Referee 15 (citations) |

No OPEN hypothesis and no SKETCH remain in Theorem 9.11. What it is still modulo:
- *Literature:* LIT-ρ, LIT-LHR, [E] Lemma 8.2, Jensen's □ in L, [LIT-IT], and [ELC]'s and [F]'s items as
  re-proved or cited in README §§2.5, 4.
- *W_η of 𝔻4 over L⁻:* this follows the class forcing 𝒬. So [TOWER] 2.4 and README Lemma 3.4 (T-R1, a
  working-note lemma) are also modulo [LIT-CF] ([I1], [I2]) (Referee 16). The [LIT-CF] dependence of W_η's
  (M)-inputs enters at two places ([ADG] BOUND 9.6 F9): [EH] 2.2 / [H] 4.11B (the rest of 𝒬), and [H] 3.4. It does
  not enter through [EH] 2.5's L⁻ clause, which concerns L⁻^{𝔻4}.
- *In the truncation 𝔻^b (9.13):* [LIT-CF] is replaced by BOUND.md B.1 and B.4. (Red) was an input here; it is now
  BOUND Proposition B.9 (9.13's update).

### 9.15 Referee record (§9)

**Referee 16** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 19:13–19:27 CET) on §9 as first written.
The restructured 9.9A–H and 9.10B were refereed only by Referee 17, below.
**No step WRONG, no GAP.**
- Steps (1)–(7) of 9.11, and the outlines of 9.7C and 9.10D, agree with 8.24G, 3E.8E, 8.26D/8.26.1D and 3E.11D.
- Eleven referee records were spot-checked, and all are borne out: Referees 4, 5, 7, 11, 14, 15; REPLY's D, F, G; ADG's
  P3-1; OPP7 round 12; OPP9 round 15; TOWER R1; GLOBAL R1.
- The fixes below were all applied.
  - 9.0: the "not used" list now names what is still cited (8.19B, 8.24H step (4), 8.25E's legitimacy bullet). The
    abbreviations [H], [E], [F15], [F16] and [OPP8] are added.
  - 9.1: c^{(m)}_ζ is distinguished from c^m_ζ.
  - 9.2: [U] Cor 8.3 = [G5] Cor 8.2 is cited instead of 8.24H.
  - 9.3: (M2) survives ω_{m+1}-strategically closed forcing. The fact that P^η × R^{η,τ} is (η+1)-strategically closed
    is what makes this apply. (M4) is extended by 3E.11C and 3E.8E/3E.4 (c) (iv). The club is named in (M2′). The
    EHFULL referees are attributed per item (Referee 1: 1.3, 2.5, 2.6; Referee 2: 2A.1, 2B.1), not as "two referees".
  - 9.4: the self point in pred_{j−1}(v) ∪ {v}; F^m_v when β > ζ (the same slip is in 8.24A); κ̂_0; the anti-tag
    forward pointer is reworded.
  - 9.5: the base realisation rows and agree are defined.
  - 9.7B: 3E.11C is cited, and (M1) is dropped.
  - 9.8:
    - m ≥ 1;
    - the □-sequence is renamed S_θ, to avoid the clash with D_θ;
    - J ∈ [D_θ]^{<ℵ_m} is restored;
    - 𝒜 ∈ W_η.
  - 9.9 is restructured:
    - (q*_n, y*_n, g*_n) := t*_n for n ∈ I_c;
    - the given condition is renamed p̂, the SCP parameter 𝐱, the SCP points t^S_ζ, and the witness r_w;
    - M′^{(n)} and bl are defined;
    - the capture step is defined in 9.9E, and its possibility is proved in 9.9H, after the verification facts
      (9.9G (a)–(b) now hold the limit-stage ρ-bounds);
    - stability now cites 9.8F's heredity and (M1);
    - 3E.5″ (c) is dropped, since 3F.1 suffices.
  - 9.10:
    - (Cap^{sel}) is reworded as a definition;
    - OPP9 Remark 9.5 is marked not yet refereed;
    - 3F's Consequence is discharged by 9.8B–G;
    - ⊴ is defined.
  - 9.11–9.14: the labels now separate the Referee 15, Referee 16 and OPP records.
    - Closing (B) is labelled separately: BOUND B.6, not proved here.
    - 9.13 carries an explicit label: BOUND's, with (Red), and P5-2 pending. It adds "cofinalities", and says that
      the inputs are refereed only for 𝔻4 over L⁻.
    - 9.14 adds [LIT-CF] and [LIT-IT] for W_η of 𝔻4 over L⁻.

**[OPP10] round 16** (coordinator's report; refereed in OPP10 §R): the composed theorem and Cor 8.26.1G hold, with the
fixes F1–F5, all applied:
- F1: V* ⊨ ZFC + GCH is in 8.26.1D's list.
- F2: 8.15 (c) (Referee 5) is cited in 9.14.
- F3: the closure statement in 9.3 is corrected.
- F4: README's own W_η⁺ is now 9.12B.
- F5: 8.26.1F (A) is corrected to "rise, then descend".

§9 uses closing (A), [OPP10] Proposition 10.2, for README's unchanged 𝔻4.

**Referee 17** (blind; Claude Opus 5.5; read-only, no web; about 19:30–19:36 CET) on §§9.9–9.13 after the
restructuring. **None WRONG, no GAP.** 9.11 CORRECT. 9.9, 9.10, 9.12 and 9.13 CORRECT WITH FIX. All fixes were applied:
- 9.9:
  - 9.9G (a) is split into a stage-local part (a) and the top part (a′);
  - ρ(α_0, w_0) = 0 is stated in 9.9E;
  - r_ω ≤ q*_n is added to 9.9A;
  - bl is set to 0 on B_pre;
  - the forward use of X in 9.9B is noted;
  - x_ν ∈ dom r_w^R;
  - the missing threshold clause of 9.9H's cofinality step is added: min C^{(i)}_{h_v(i)} > g′(i) ≥ h(i).
- 9.10: the modulo list gets 9.9C–D, and r′ ≤ q*_m is cited to 9.9G (c).
- 9.12B: the R^η-generic is renamed G_{R^η}; the product-lemma and closure reasons of [OPP10] 10.2 (2), (4) are
  added; [LIT-CF] is added for the class tail.
- 9.13: BOUND's four input groups, with (Red) separate; [F] 4.2 and 9.2 are added to (L); "not needed" is qualified by
  BOUND §7 I′; the truncation reading of closing (A) is BOUND Remark B.6′ (P5-2 pending).
- Outline and 9.0 pointers are corrected.

*Flags from [ADG] BOUND.md §9.6 (referee P6-1), applied at about 20:26 CET.* F1 (9.1: G^{(i)} cited to [F] §2, with
the correct N^{LHR}), F2 (9.3: the λ-strategic-closure remark withdrawn; stages of (M1)–(M4)), F3 (9.1, 9.4D: the
colouring choice), F4 (9.9B: only the unions M′^{(j)} are elementary), F5 (9.1, 9.9B: 𝐱 and ◁), F6 (Lemma 9.1's
citation), F7 (8.15 (c)'s citation), F8 (9.6: the coding covers V*), F9 (9.14: where [LIT-CF] enters), F10 (9.1: the
two lev conventions). Wording and citations only; no conclusion of §9 changes.


## 10. Phase 10: S3 and S4 of [PT] at the non-fixed singulars ℵ_δ, δ > ω

*Started viernes 1 ene 2027, 19:40 CET. The brief was narrowed at about 19:52: make [PT]'s scope items S3 and S4
PROVED, reading [PT]'s statement of them first; S2 is p1175port's; do not redo Theorem P.9's other steps. §9 is not
changed. More sources:
- [PT] = PORT.md: §1, §2 ("Late θ*, pattern tasks, the diagonal system" and "Targets and commitments"),
  P.1, P.2, P.7, P.9, the open list §5, and its two referee rounds (§6: nothing WRONG);
- [FR] §2 (Lemma F.1) and §5 (Referee F1);
- [COF] 5.3–5.4, Corollary 6.8 (b), and 10.5's "Corollary 6.8 with a base";
- [RE] 3F.1 (d), 3F.3, 3G.6;
- [EH] 2F.1 (Referee 6);
- [OPP7] Lemma 7.2;
- README Lemma 3.4, Prop 8.2 (b), Prop 8.8, Cor 8.9.

Labels are as in §9. [COF]'s block indexing is used, as in [PT]: P_b has size ℵ_{b+1}.*

### 10.0 Results

[PT] §5 states the two items as follows:
- **S3**: "[G] 8.26A, 8.26B (the diagonal system and (M2)'s diagonal choice) and 8.25B's pattern tasks at infinite m";
- **S4**: "README Prop 8.8 / Cor 8.9 (a) (commitments) for [FR] F.1's rows, read as the design with all blocks full".

Both are now PROVED.
- **S3** [PROVED modulo S2 and refereed inputs]. It is proved by the following:
  - 10.3, the task maps and their count;
  - Construction 10.4A, the diagonal system at a star level m ∈ I_c;
  - Proposition 10.4B, the diagonal choice;
  - Lemma 10.5, the pattern tasks at η, with the zero links that [PT] P.2 assumes at the star levels.

  The stabilisation inputs are:
  - (In1), which is Lemma 10.2B (re-proved at η, since its level arithmetic must be checked for infinite m);
  - (In2) = [ADG] 13.1–13.2 at η, which is S2. S2 is p1175port's item, and 10.2C–D state only the form used here.
- **S4** [PROVED modulo LIT-ρ, [COF] 5.1 (ii)–(iii), [E] Lemma 8.2, [FR] F.1's first bullet and [PT] P.7 (a)]. This is
  Lemma 10.6A, agreement covering for [PT]'s base rows Φ^0, and Corollary 10.6B, commitments for Row's rows z^{ρK}.
  - The proof is the full-block case of README Prop 8.8. This is also [COF] 6.8 (b) with a base ([COF] 10.5), with
    [FR] F.1's E-data in the upper ranges.
  - README Prop 8.2 (b) (refereed there) states the same for the π-rows at every non-fixed η. 10.6 writes the proof
    out for [PT]'s rows.
- **Consequence.** With S1 (closed by [EH] §2F) and S3, S4 as here, [PT] Theorem P.9 is PROVED modulo S2 and its
  listed refereed inputs. That is Row's win in 𝔊^{T,W}_η at every non-fixed singular η of cofinality ω, in
  W_η[P^η × R^{η,τ}], and, by [PT] Cor P.9A, LH^0(η) in README's W_η⁺. This is not re-proved here.
- **The levels used** (the coordinator's check in the first Phase-10 brief). The 8.24F/3E.8E count ((X6)) is used in S3
  only at the star level m itself: in 10.3 (c), in Definition 10.3 (pattern values < ω_m), in 10.4B (the patterns
  p_θ: Ω(D_θ) → ω_m that (M)^club takes) and in 10.5 (e) (Referee 18).
  - At m, it makes every β carry ≤ ℵ_m task maps, which is (In1)'s capacity.
  - It also makes (k, f) code below ω_m, which is the form (M2′) needs.
  - Non-star levels n ∈ J use only Lemma 8.8 with [COF]'s colour map U_n, and no count.
  - Every m ∈ I_c has m − 1 ∈ J*, so m − 1 > j_0 and |δ| ≤ ℵ_{j_0} < ℵ_{m−1}. So S3 needs only levels at which the
    count holds.
  - S4 uses no count.
- *Cofinality.* S3's proof (10.2–10.5) and Lemma 10.6A do not use cf δ = ω, and their inputs are stated at ℵ_δ of
  every cofinality. S2's re-reading is assumed at the same generality. Corollary 10.6B is stated for [PT]'s rows
  z^{ρK}, whose coarse level (P.5) is defined at cf δ = ω. It uses only P.7 (a)'s inclusion J^ρ ⊆ J^0, so it holds
  for any rows with that inclusion.

### 10.1 Setting

This is [PT] §1, with its referee fixes.
- *The cardinal.* η = ℵ_δ is non-fixed and singular, with δ > ω, and λ = η⁺.
  - The base j_0 is 1 or a successor, with |δ| ≤ ℵ_{j_0}.
  - J = [j_0, δ); J* is the set of successors in (j_0, δ); I_n = (n, δ).
  - The star set I_c ⊆ J* is cofinal in δ, with (I1): m − 1 ∈ J* for every m ∈ I_c.
  - The star level of a label is n(κ) = min{m ∈ I_c : m ≥ n_0(κ) + 1}. So κ < ω_{m−1}.
- *Forcing.* V*_η = W_η[P^η × R^{η,τ}], with W_η the model of 𝔻4 over L⁻ just before X_{η⁺}.
  - P^η is [COF] 5.3's P: ⊑-coherent ⟨C_γ : γ ≤ γ_p⟩, with γ_p < λ and otp(C_γ) ≤ η.
  - R^{η,τ} has entries (⟨π_m(v)⟩_{m∈J*}, τ′_v, τ_v), with τ_v defined on ⋃_{b∈J} {b} × ω_{b+1}.
- *Rows.*
  - Φ^0 is [FR] F.1's map with I = J* and 8.24A's E-data in the upper ranges. F^i := 0 unless i ∈ I_c, and
    σ^{i+1} := 0 unless i + 1 ∈ I_c.
  - The copy positions of v in P_b are ζ ≤ ht_b(v). For ζ < ht_b(v), ζ reads ξ^{v,b}_ζ, the ζ-th element of
    pred_b(v), with copy value 2·Φ^0(v)(π_b(ρ̄(ξ, v))) + 1. The self point ζ = ht_b(v) reads v.
  - Row plays z^{ρK} ([PT] P.3, P.5) with targets T^M_η ⊆ T^H ([PT] §2).
- *Opponent's data at a star level m.* fold_m(v) and P^m_v are §9.6's, with [PT] P.7′'s addresses and types, and
  Z(v) = P_0 ∪ P_{<m−1} ∪ (P_{m−1} ∩ [0, ht_{m−1}(v)]).
- *Facts at ℵ_δ used below.* Each is stated at ℵ_δ in its source.
  - (X1) [COF] Lemma 5.4: attach with ρ = 0, continuous limits, (η + 1)-strategic closure. LIT-ρ (a)–(c) for ρ and
    ρ̄ at every ordinal level ([COF] 12.8). [COF] 5.1 (iii): ρ̄(ξ, v) < ω_{lev(ξ,v)}, and e^b_v = ρ̄(·, v) is
    injective on pred_b(v).
  - (X2) R^{η,τ} is < λ-closed ([EH] 2F.1 (d); [RE] 3E.11B (a) at η). P^η × R^{η,τ} adds no sequences of length ≤ η
    ([FR] F.3 (b)).
  - (X3) README Lemma 3.4: GCH, and the cardinals of L⁻. So ω_{i+1} is regular, and ℵ_m^{<ℵ_m} = ℵ_m for successor
    m.
  - (X4) [FR] §5: Lemma 8.8 at every level of J (5.1); the staircase (5.2); SCP_δ and task membership (5.3); the
    fusion (5.4).
  - (X5) [EH] 2F.1 (a)–(c): in W_η and at every successor m < δ, (M1) at ℵ_m and (M)^club_{ℵ_m} with Ω(d) = d^{<ω}
    and values < ω_m. H_m, b_m and C_m are ground objects.
  - (X6) [PT] P.1 (c) at m ∈ I_c: fold_m(v) and the pattern values take ≤ ℵ_m values. They are coded below ω_m by
    fixed ground codings.

### 10.2 Stabilisation inputs at a star level

Fix m ∈ I_c. The following are read as in 9.8, with I_n = (n, δ) and P^η × R^{η,τ} over W_η:
- triples, with (r, y′, g′) ≤_n (q, y, g) iff r ≤ q, y ≤_{n+1} y′ and g′ ≥ g on I_n;
- (r, y′, g′) ⊑_m (q, y, g) iff r ≤ q, y ≤_m y′ and g′ ≥ g on I_m;
- monotone maps, stability and heredity.

**Lemma 10.2A (Lemma 8.8 at η)** [PROVED: [FR] §5.1 (Referee F1), which is written over P × R^η. For R^{η,τ}, only the
< λ-closure of the R-factor is used ((X2); [RE] 3F.3's last bullet)]. Let n ∈ J, and let ⟨F_β : β < ω_{n+1}⟩ be
≤_n-monotone maps into P(ω_n). Let t_0 be a triple with y_0 = γ_{q_0}. Then some t* ≤_n t_0 with y* = γ_{q*} and
ρ(y_0, y*) = 0 is stable for every F_β.

**Lemma 10.2B ((In1) at η; = 9.8B)** [PROVED from 10.2A at level m − 1, by [RE] Corollary 3F.3's lifting (referee G)].
Let t_0 be a level-m triple with y_0 = γ_{q_0}, and let ⟨F_ε : ε < ω_m⟩ be ⊑_m-monotone maps into P(ω_{m−1}). Then some
t* ⊑_m t_0 with y* = γ_{q*} and ρ(y_0, y*) = 0 is stable for every F_ε.

*Proof.*
- *The level.* m − 1 ∈ J* ⊆ J by (I1), so 10.2A applies at level m − 1. There it handles ω_{(m−1)+1} = ω_m maps into
  P(ω_{m−1}).
- *The arithmetic.* m is a successor ordinal, so (m − 1) + 1 = m and I_{m−1} = {m} ∪ I_m. Hence the node clause of
  ≤_{m−1} (y ≤_{(m−1)+1} y′) is the node clause of ⊑_m (y ≤_m y′). This is the only point where m < ω could have
  mattered, and it does not.
- *The lift.* For a level-(m − 1) triple (q, y, g̃), put F̃_ε(q, y, g̃) := F_ε(q, y, g̃↾I_m).
  - If (q′, y′, g̃′) ≤_{m−1} (q, y, g̃), then (q′, y′, g̃′↾I_m) ⊑_m (q, y, g̃↾I_m). So each F̃_ε is ≤_{m−1}-monotone.
  - Lift t_0 with g̃_0(m) := 0, and take 10.2A's t̃* for the F̃_ε. Then t* := (q*, y*, g̃*↾I_m) ⊑_m t_0, with
    y* = γ_{q*} and ρ(y_0, y*) = 0.
- *Stability.* Let t″ ⊑_m t*. Lift t″ with g̃″(m) := g̃*(m). The lift is ≤_{m−1} t̃*. So
  F_ε(t″) = F̃_ε(lift) = F̃_ε(t̃*) = F_ε(t*). ∎

**10.2C–D (the form of S2 used here)** [input; S2 is p1175port's item]. For every successor m < δ:
- (10.2C) [ADG] Lemma 13.1 holds at η, as stated in 9.8C. The triples are level-m triples, or level-(m − 1) triples
  with the coordinates of g at i ≥ m.
- (10.2D) W_η has a □_{ω_m}-sequence on ω_{m+1}.

*What 10.4A takes from S2.* It takes no more than 9.8C–D's statements at ℵ_ω, read at m.
- *Points of [ADG] 13.1 that mention the ambient cardinal (for p1175port's check).*
  - The new ladder E_θ must satisfy P^η's bound otp ≤ η. Here its order type is ≤ ω_m.
  - The R-part is a union of < ℵ_{m+1} conditions, which (X2) allows.
  - The g-suprema need ω_{i+1} to be regular for i ≥ m, which (X3) gives.
- *Point of 13.2 that mentions the ambient cardinal.* Jensen's theorem holds in L⁻ at ω_m^{L⁻} for every ordinal m,
  and (X3) preserves ω_m and ω_{m+1}.

### 10.3 The task maps at a star level

**Definition 10.3 (= 9.8E at η).** Let m ∈ I_c, β ∈ C_m, J ∈ [D_β]^{<ℵ_m}, p̄ ∈ Pat(Ω(J)) and f < ω_m. For a
level-m triple t = (q, y, g), V_t(β, J, p̄, f) is the set of k < ω_{m−1} for which some r_w ≤ q and v satisfy:
- y <_m v ≤ γ_{r_w};
- min C^{(i)}_{h_v(i)} > g(i) for every i ∈ I_m;
- r_w ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ^m_v↾Ω(J) = p̄.

V_t(β, p, f) is the same, with a full pattern p ∈ Pat(Ω(D_β)) in place of p̄. Pattern values are < ω_m, by (X6).

**Lemma 10.3 (= 9.8E's facts at η)** [PROVED].
- (a) *Monotone.* If t′ ⊑_m t, then V_{t′}(·) ⊆ V_t(·). A witness (r_w, v) for t′ is one for t:
  - r_w ≤ q′ ≤ q;
  - y ≤_m y′ <_m v gives y <_m v, because <_m is a tree order (LIT-ρ (b));
  - g′ ≥ g.
- (b) V_t(β, p, f) ⊆ V_t(β, J, p↾Ω(J), f), with the same witnesses.
- (c) *The count.* For each β ∈ C_m there are ≤ ℵ_m quadruples (β, J, p̄, f). The pairs (k, f) lie in
  ω_{m−1} × ω_m, so they code below ω_m.
  - |D_β| ≤ ℵ_m, and |[D_β]^{<ℵ_m}| = ℵ_m^{<ℵ_m} = ℵ_m (X3).
  - For |J| < ℵ_m, |Ω(J)| < ℵ_m. So |Pat(Ω(J))| ≤ ℵ_m^{|Ω(J)|} = ℵ_m, because pattern values are < ω_m.
  - f < ω_m.
  - The last two facts are (X6), that is, [PT] P.1 (c) at level m. P.1 (c) rests on |Z(v)| ≤ ℵ_{m−1}. That in turn
    needs |δ| ≤ ℵ_{m−1}, which (I1) gives.
  - **This is the only use of the count in S3, and it is made at the star level m.**
- (d) The maps are defined in W_η from the forcing relation of P^η × R^{η,τ}, from k̇ and u̇, and from ground data
  (C⃗^{(i)}, b_m, C_m, the codings). ∎

### 10.4 The diagonal system and the diagonal choice (S3, first part)

**Construction 10.4A (the diagonal system at η; = 9.8F = 8.26A)** [PROVED modulo 10.2B, S2 (10.2C–D), 10.3 (a),
(c), (X1) (attach) and LIT-ρ (b)]. Work in W_η, at m ∈ I_c. Let s_0 = (q, b_0, g) be a level-m triple with b_0 = γ_q. Fix a □_{ω_m}-sequence ⟨S_θ⟩
with 0 ∈ S_θ (10.2D). By recursion on θ < ω_{m+1}, with all choices ◁-least:
- t_θ ⊑_m s_θ is 10.2B's triple for the maps V(θ, J, p̄, f), J ∈ [D_θ]^{<ℵ_m}. There are ≤ ℵ_m of them by 10.3 (c),
  and they are ⊑_m-monotone with values ⊆ ω_{m−1} by 10.3 (a). If θ ∉ C_m, put t_θ := s_θ.
- s_{θ+1} is an attach above t_θ that keeps g, with ρ(y_{t_θ}, b_{θ+1}) = 0 ((X1)).
- At limits θ, s_θ is 10.2C's bound for ⟨s_ξ : ξ < θ⟩, with b_ξ := y_{s_ξ}.

Then:
- (a) the recursion runs through every θ < ω_{m+1};
- (b) ⟨t_θ⟩ is ⊑_m-decreasing;
- (c) ρ(b_0, y_{t_θ}) = 0 for every θ;
- (d) *heredity*: for β ∈ C_m with β ≤ θ, t_θ is stable for every map V(β, J, p̄, f), with the value it has at t_β.

*Proof.*
- (a), (c) By induction on θ, ⟨s_ξ : ξ < θ⟩ satisfies 10.2C's hypotheses, and ρ(b_0, b_θ) = 0.
  - The q's decrease and the g's increase: attach keeps g, and 10.2B only extends.
  - b_ξ = γ_{q_{s_ξ}} increases strictly: attach raises the top, and 10.2C's bound has top b_θ = sup.
  - ρ(b_ξ, b_{ξ+1}) ≤ max(ρ(b_ξ, y_{t_ξ}), ρ(y_{t_ξ}, b_{ξ+1})) = 0, by LIT-ρ (b).
  - So ρ(b_ξ, b_{ξ′}) < ω_m for ξ < ξ′ < θ. Successors use LIT-ρ (b), and limits use [ADG] 13.1 (ii).
  - [ADG] 13.1's limit clause (c) holds by construction.
  - ρ(b_0, b_θ) = 0 holds at limits by [ADG] 13.1 (ii), and at successors by LIT-ρ (b).
  - So s_θ exists, and y_{s_θ} = γ_{q_{s_θ}}. Hence 10.2B applies to s_θ and gives ρ(b_θ, y_{t_θ}) = 0. So
    ρ(b_0, y_{t_θ}) = 0.
- (b) t_{θ+1} ⊑_m s_{θ+1} ⊑_m t_θ. At limits, [ADG] 13.1 (iv) gives s_θ ⊑_m t_ξ for ξ < θ. This is its clause for the
  triples t with (q_{ξ+1}, b_{ξ+1}, g_{ξ+1}) ⊑_m t, which applies because the attach keeps g. Transitivity does the
  rest.
- (d) t_θ ⊑_m t_β by (b). t_β is stable for these maps, and stability is hereditary. ∎

No lower bound of the system is needed, and none exists ([ADG] Theorem 12.3, ZFC).

**Proposition 10.4B (the diagonal choice at η; = 9.8G = 8.26B)** [PROVED modulo 10.4A, and (M1) and (M)^club at ℵ_m in
W_η (X5), through [OPP7] Lemma 7.2]. For θ ∈ C_m put

  𝒜(θ) := {((k, f), p) : p ∈ Pat(Ω(D_θ)), f < ω_m, k ∈ V_{t_θ}(θ, p, f)},

with (k, f) coded below ω_m (10.3 (c)). Then 𝒜 ∈ W_η (10.3 (d)), and some limit θ* ∈ C_m has the following property.
For every ((k, f), p) ∈ 𝒜(θ*) there is β ∈ N_{H_m}(θ*) ∩ θ* ∩ C_m with

  k ∈ V_{t_{θ*}}(β, J_{βθ*}, p↾Ω(J_{βθ*}), f),

and t_{θ*} is stable for this map.

*Proof.*
- *(M2′) at ℵ_m.* [OPP7] 7.2's proof uses only the single-valued (M)^club at θ = ℵ_m, and AC. (X5) gives
  (M)^club_{ℵ_m} in W_η, for assignments θ ↦ (k_θ, p_θ) with k_θ < ω_m and p_θ: Ω(D_θ) → ω_m. So (M2′) holds at
  ℵ_m in W_η.
- Apply (M2′) to 𝒜 on the club C_m ∩ Lim. This gives β ∈ N_{H_m}(θ*) ∩ θ* ∩ C_m and ((k, f), p′) ∈ 𝒜(β), with
  p′ = p on Ω(J), where J = J_{βθ*}.
- Then k ∈ V_{t_β}(β, p′, f) ⊆ V_{t_β}(β, J, p↾Ω(J), f), by 10.3 (b).
- J ⊆ D_β and |J| < ℵ_m, by (M1) at ℵ_m. So this map was stabilised at step β of 10.4A.
- 10.4A (d) carries its value to t_{θ*}. ∎

### 10.5 The pattern tasks at η, and the zero links (S3, second part)

**Lemma 10.5 (8.25B's pattern tasks at η, in 9.9C's version (E); with [RE] 3F.1 (d)'s zero links)** [PROVED modulo S2
(through 10.4A), from 10.2A, 10.3, 10.4A–B, (X2), (X4), (X5) ((M1) in (d)), (X6) (in (e)), [COF] 6.4 (in (b)) and
LIT-ρ (b)]. Run [FR] 5.2's staircase with 10.2A at every level n ∈ J. At each
m ∈ I_c, continue with 10.4A below 10.2A's triple s^{(m)}_0, take θ*_m from 10.4B, and put
t*_m := t_{θ*_m} = (q*_m, y*_m, g*_m). The next level starts from t*_m (9.9A attaches first; either is fine, since y*_m = γ_{q*_m}). For m ∈ J* ∖ I_c, θ*_m ∈ C_m is ◁-least. Then:
- (a) *Zero links.* ρ(y*_k, y*_{k+1}) = 0 for k, k + 1 ∈ J, and ρ(y_λ, y*_λ) = 0 at limit levels λ. These are [PT]
  P.2's hypotheses. So P.2 holds: ρ(y*_m, α_0) < ω_{j_0+1} ≤ ω_{m−1} for m ∈ I_c.
- (b) *The staircase clauses* of [FR] 5.2 still hold:
  - the conditions descend;
  - y*_n <_{n+1} α_0 for every n ∈ J;
  - each t*_n is stable for U_n.
- (c) *The tasks.* For m ∈ I_c, the pattern tasks are the tuples (2, m, k, f, β, ȷ̄) such that:
  - β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m;
  - ȷ̄ < ω_m indexes p̄ ∈ Pat(Ω(J_{βθ*_m})) in the ◁-least enumeration, which has length ≤ ω_m by 10.3 (c);
  - f < ω_m;
  - k ∈ V_{t*_m}(β, J_{βθ*_m}, p̄, f).

  Their set is definable from 𝐱, where 𝐱 contains the staircase, the systems ⟨t_θ⟩, θ*, the codings and ◁ ([FR] 5.3,
  with these entries added). Each task lies in M′^{(m+1)}: its entries are in δ ∪ ω_{m+1} ⊆ M′^{(m+1)}, and
  M′^{(m+1)} is elementary with 𝐱 ∈ M′_0.
- (d) *The stability that the capture uses.* For each such task, the map V(β, J_{βθ*_m}, p̄, f) is stable at t*_m.
  This is [RE] 3F.2 (3)'s hypothesis.
- (e) *The top's data are decided.* For the top α and m = n(κ), the names k̇(α), fold_m(α) and P^m_α name
  ≤ ℵ_m-sequences of ordinals. "Decide ⟨Ṗ^m_α⟩" is a decision of an η-sequence at most, and P^η × R^{η,τ} adds no
  sequences of length ≤ η (X2). So conditions deciding them are dense below the top condition. This is [PT] §2's
  item.

*Proof.*
- (a) Three cases.
  - *A level k + 1 ∉ I_c.* 10.2A, started at y*_k, gives ρ(y*_k, y*_{k+1}) = 0.
  - *A level m = k + 1 ∈ I_c.* 10.2A gives ρ(y*_k, b_0) = 0 for the top b_0 of s^{(m)}_0. 10.4A (c) gives
    ρ(b_0, y*_m) = 0. So ρ(y*_k, y*_m) = 0, by LIT-ρ (b). This is [RE] 3F.1 (d). Its two ρ-clauses are
    ρ(b_θ, y_{t_θ}) = 0, from 10.2B, and 0 ∈ S_θ, from 10.2C–D (S2). The first link ρ(y*_k, b_0) = 0 comes from
    10.2A.
  - *A limit level λ.* λ ∉ I_c, since I_c consists of successors. So y*_λ comes from 10.2A started at y_λ, and
    ρ(y_λ, y*_λ) = 0.

  P.2 then follows by its own proof, which [PT]'s referee passed. Re-checked here:
  - C_{α_0} = {y*_n : n ∈ J} ∪ {y_λ : λ ∈ J limit, λ > j_0}.
  - In the walk formula at (y*_m, α_0):
    - the type term is otp(C_{α_0} ∩ y*_m), of cardinality ≤ |δ| ≤ ℵ_{j_0};
    - the step term is ρ(y*_m, y*_m) = 0;
    - the tail terms are at most the largest link along y_μ, y*_μ, …, y*_m, which is 0.
  - So ρ(y*_m, α_0) < ω_{j_0+1} ≤ ω_{m−1}.
- (b) t*_m ⊑_m s^{(m)}_0, so the conditions descend and ⊑_m refines ≤_m. So [COF] 6.4's ρ-bound, with links 0,
  gives y*_n <_{n+1} α_0. Stability for U_m passes to t*_m by heredity.
- (c) The enumeration and the maps are defined from 𝐱 (10.3 (d)), and each task is a finite tuple of ordinals
  < ω_{m+1} together with m < δ. So [FR] 5.3's membership argument applies verbatim.
- (d) J_{βθ*_m} ⊆ D_β has size < ℵ_m by (M1) at ℵ_m. So the map is one of those stabilised at step β of 10.4A, and
  heredity (10.4A (d)) gives stability at t*_m = t_{θ*_m}. Also β ≤ θ*_m.
- (e) fold_m(α) < ω_m and p* ∈ Pat(Ω(D_{θ*_m})) by (X6). §9.6 (d) is read at η: these are names built from α and u̇,
  and they are decided once u̇_α is. (X2) gives the density. ∎

So 8.25B's and 8.26's level-m data use only the following:
- the trees <_m, <_{m+1} and pred_m;
- H_m, C_m, b_m on ω_{m+1};
- labels < ω_{m−1};
- the block B_m;
- ℵ_m^{<ℵ_m} = ℵ_m;
- the count (X6) at m.

[PT] §3 lists these, and 10.2–10.5 check each at η.

### 10.6 The commitments at η (S4)

*The design with all blocks full.* Every block P_b (b ∈ J) copies all of pred_b(v). There are no windows, and the
only special block is the base P_0 (Φ^0↾P_0 ≡ 0). For r̄ < η put l(r̄) := max(j_0, the least i ≥ 1 with r̄ < ω_i).

**Definition 10.6 (the covering sets; README Prop 8.8's recursion for full blocks, = [COF] 6.8 (b) with a base).**
Let b < λ and r̄ < η, and write l = l(r̄). Define W_i = W_i(b, r̄) ⊆ P_i by recursion on i:
- W_0 := P_0;
- W_i := P_i for i ∈ J with i < l;
- for i ∈ J with i ≥ l, W_i is the union of three sets:
  - {ht_i(b)};
  - {ζ < ht_i(b) : ρ̄(ξ^{b,i}_ζ, b) ≤ r̄};
  - {ζ < ht_i(b) : π_i(ρ̄(ξ^{b,i}_ζ, b)) ∈ W_{<i}}.

  Here W_{<i} := W_0 ∪ ⋃_{k∈J∩i} W_k.

Put W(b, r̄) := W_{<δ}. It is defined from b, r̄, ρ, ρ̄, the pred-sets and the π_i, with no row value.

**Lemma 10.6A (agreement covering for Φ^0 at η)** [PROVED from LIT-ρ (a)–(c) for ρ and ρ̄, [COF] 5.1 (ii), (iii),
ρ ≤ ρ̄ (README Lemma 8.7), (β1) of [COF] §10, (X3) and [FR] F.1's proof (its first bullet)].
- (a) |W(b, r̄)| ≤ ℵ_{l(r̄)} < η.
- (b) Let b < a be an H-edge with ρ̄(b, a) = r̄. Then agree(Φ^0(b), Φ^0(a)) ⊆ W(b, r̄).

*Proof.*
- (a) By induction on i ∈ J ∪ {0}, |W_{<i}| ≤ ℵ_l.
  - |P_0| = ℵ_{j_0} ≤ ℵ_l.
  - For i < l, |P_i| = ℵ_{i+1} ≤ ℵ_l.
  - At i ≥ l, the first set is one point. The second has size ≤ |r̄| + ℵ0 ≤ ℵ_l, by LIT-ρ (a) for ρ̄.
  - The third has size ≤ |W_{<i}|, because ζ ↦ π_i(ρ̄(ξ^{b,i}_ζ, b)) is injective on ζ < ht_i(b). It composes
    three injections:
    - ζ ↦ ξ^{b,i}_ζ;
    - e^i_b = ρ̄(·, b) on pred_i(b) ([COF] 5.1 (iii));
    - π_i.
  - At limits, the union has ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_l terms.
  - Finally, l < δ, so ℵ_l < η.
- (b1) *The level.* ρ(b, a) ≤ ρ̄(b, a) < ω_{lev(b,a)} ([COF] 5.1 (iii)). So the least i with r̄ < ω_i is lev(b, a),
  and l = max(j_0, lev(b, a)) = lev*(b, a). This is [COF] 10.5's remark, or README Lemma 8.7.
- (b2) *The covering.* Let A_i = agree ∩ P_i. By induction on i, A_i ⊆ W_i.
  - For i = 0 and for i < l, this is trivial.
  - Let i ∈ J with i ≥ l. Then ρ(b, a) < ω_l ≤ ω_i. So b <_i a and {b, a} ∈ H_i, and:
    - pred_i(b) = pred_i(a) ∩ b, and ht_i(b) < ht_i(a), by [COF] 5.1 (ii) ([F] 4.1 (ii) at ordinal levels);
    - for ζ < ht_i(b), a reads at ζ the same node ξ = ξ^{b,i}_ζ, and at ζ = ht_i(b) it reads b.
  - *Above ht_i(b).* Take ζ ∈ P_i with ζ > ht_i(b).
    - If ζ ≤ ht_i(a), then b's value at ζ is even (an upper value) and a's is odd (a copy value).
    - If ζ > ht_i(a), both values are upper values, 2·d^i_ζ(·) or 2·⟨d^i_ζ(·), E^i_·(ζ)⟩. Here d^i_ζ(b) ≠ d^i_ζ(a),
      because b, a ∈ L^i_ζ are H_i-adjacent ([FR] F.1's first bullet). The pairing is injective.
    - This is the only place where the E-data of Φ^0 enter, and they cannot create an agreement. So A_i ⊆ [0, ht_i(b)].
  - *At ζ = ht_i(b).* ζ lies in W_i.
  - *At ζ < ht_i(b) with ρ̄(ξ, b) ≤ r̄.* ζ lies in W_i.
  - *At ζ < ht_i(b) with ρ̄(ξ, b) > r̄ = ρ̄(b, a).* By LIT-ρ for ρ̄:
    - ρ̄(ξ, a) ≤ max(ρ̄(ξ, b), ρ̄(b, a)) = ρ̄(ξ, b);
    - ρ̄(ξ, b) ≤ max(ρ̄(ξ, a), ρ̄(b, a)), so ρ̄(ξ, b) ≤ ρ̄(ξ, a).

    So ρ̄(ξ, a) = ρ̄(ξ, b), and the two copy values have the same source q := π_i(ρ̄(ξ, b)) ∈ P_{<i}. These values
    are 2·Φ^0(b)(q) + 1 and 2·Φ^0(a)(q) + 1. Since ζ ∈ A_i, they are equal, so q ∈ agree ∩ P_{<i} ⊆ W_{<i} by the
    induction hypothesis. Hence ζ is in the third set.
  - The recursion is well founded, because π_i maps into strictly earlier blocks. This includes the limit blocks,
    whose π_i may land in any earlier block. ∎

**Corollary 10.6B (commitments for z^{ρK}; S4)** [PROVED from 10.6A, [E] Lemma 8.2 (CI_η, cofinality-free; [COF]
Cor 1.3) and [PT] P.7 (a)]. Put

  W*(b, r, r̄) := (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄), where Δ′(b, r) := {c < b : ρ(c, b) ≤ r},

and 𝒲_b := {W*(b, r, r̄) : r, r̄ < η}. Then:
- (a) 𝒲_b ⊆ [D_b]^{<η} and |𝒲_b| ≤ η. 𝒲_b is defined from b, ρ, ρ̄, the pred-sets, the π_i and ψ_b, with no row
  value. So it is a legitimate fixed move, decided by every condition p with γ_p ≥ b (as in 9.4D). Here π_i are the ground block injections ω_i → P_{<i}, not the
  R-entries π_m(v).
- (b) Every H-edge b < a has J^ρ_{ba} ⊆ W*(b, ρ(b, a), ρ̄(b, a)). Here J^ρ is the window of z^{ρK}.
- (c) So Row's moves (z^{ρK}_a, T^M_η(a), 𝒲_a) are never faulty in 𝔊^{T,W}_η.

*Proof.*
- (a) |Δ′(b, r)| ≤ |r| + ℵ0 < η (LIT-ρ (a)). ψ_b is injective, so |ψ_b⁻¹[W]| ≤ |W| < η by 10.6A (a). There are η
  pairs (r, r̄).
- (b) Let J^0_{ba} be the window of the base realisation rows z^0_v(c, ξ) = ⟨Φ^0(v)(ψ_v c), Φ^0(v)(ξ)⟩.
  - Let (c, ξ) ∈ J^0_{ba}. Then ξ ∈ agree(Φ^0 b, Φ^0 a) ⊆ W(b, r̄), by 10.6A (b).
  - If c ∉ Δ′(b, ρ(b, a)), then ψ_a(c) = ψ_b(c) (CI_η, as in [COF] 6.8 (b) and README 8.9 (a)). So
    ψ_b(c) ∈ agree ⊆ W(b, r̄).
  - Hence J^0_{ba} ⊆ W*(b, ρ(b, a), ρ̄(b, a)). [PT] P.7 (a) gives J^ρ_{ba} ⊆ J^0_{ba}.
- (c) A move is faulty only if some targeted dangerous (b, a) has J_ba ⊄ W for every W ∈ 𝒲_b (README §2.2). Every
  target is an H-edge, because T^M_η ⊆ T^H. Apply (b). ∎

*Remarks.*
- README Prop 8.2 (b) (O-R1, O-R5, GS-R4) states (b)–(c) for the π-rows at every non-fixed η. README Remark 8.10 makes
  the same exchange of E-data at fixed points. 10.6A writes out the full-block case for [PT]'s rows, with 8.24A's
  E-data.
- At ℵ_ω, §9.5 (c) cites [G] Lemma 8.9 (a), which is the same proof.
- 10.6B (a) with [PT] P.7 (a) also gives the window bound |J^ρ_{ba}| < η for every H-edge. The level-exact bound ≤ ℵ_m on the T^M-pairs
  is [PT] P.7 (a), from [FR] F.1 (b).

### 10.7 Status

| Item of [PT] | Here | Label |
|---|---|---|
| S3: 8.26A at infinite m | 10.2B, 10.3, 10.4A | PROVED modulo S2 (10.2C–D) |
| S3: 8.26B at infinite m | 10.4B | PROVED modulo 10.4A, (X5), [OPP7] 7.2 |
| S3: 8.25B's pattern tasks at infinite m | 10.5 (c)–(e) | PROVED modulo S2 |
| P.2's zero links at I_c | 10.5 (a) | PROVED modulo S2 (from 10.4A (c)) |
| S4: commitments, full blocks | 10.6A, 10.6B | PROVED modulo LIT-ρ, [COF] 5.1 (ii)–(iii), [E] 8.2, [FR] F.1, [PT] P.7 (a) |
| S2: [ADG] 13.1–13.2 at infinite m | 10.2C–D (the form used; the ambient points listed) | input; p1175port |

With this, [PT] Theorem P.9 is PROVED modulo S2 and its listed refereed inputs. Its other steps are [PT]'s and are
not redone here.

### 10.8 Referee record (§10)

**Referee 18** (blind; Claude Opus 5.5; read-only, no web; about 19:58–20:08 CET), on §10 as written at 19:57.
**Nothing WRONG, no GAP, no silent use of m < ω.**
- CORRECT: 10.2B, 10.3, 10.4A, 10.4B, 10.6A, 10.6B.
- CORRECT WITH FIX (labels only): 10.5.
- Fixes, all applied:
  - 10.5's modulo list now has S2 (through 10.4A), (X5), (X6) and [COF] 6.4. The table rows for the pattern tasks
    and the zero links now read "PROVED modulo S2".
  - 10.0: the count (X6) is used only at the star level m, but in four places (10.3 (c), Definition 10.3, 10.4B's
    patterns, 10.5 (e)), not in one.
  - 10.6A's list has [COF] 5.1 (ii), ρ ≤ ρ̄ (README 8.7) and (β1).
  - 10.2A: [FR] §5.1 is written over P × R^η; only the < λ-closure of the R-factor is used, so it applies to R^{η,τ}.
  - 10.4A cites [ADG] 13.1 (ii), (iv), (c) by number, and its label has (X1) and LIT-ρ (b).
  - 10.5 (a): the two ρ-clauses of [RE] 3F.1 (d) are ρ(b_θ, y_{t_θ}) = 0 (10.2B) and 0 ∈ S_θ (S2).
  - 10.6B: the π_i are the ground injections, not the R-entries.
  - The window-bound remark cites 10.6B (a) with P.7 (a).
  - The status row for S4 has its modulo list.
  - The doubled "(b)" in 10.6A is now (b1), (b2).
- The referee also confirmed:
  - 10.2B needs only m − 1 ∈ J;
  - the (I1) check and the walk computation for P.2;
  - the covering induction at limit blocks;
  - CI_η's direction.
