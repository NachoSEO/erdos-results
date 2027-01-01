# GUESS.md: can we build the model for Row? (Erdős #1175, κ = ℵ1, η = ℵ_ω)

Written 1 Jan 2027 (started 12:25 CET). Labels: **PROVED** (complete argument here, self-checked), **SKETCH**,
**HOPE**. Referee record: §7. Text only; no web used; no code run.

Notation as in p1175U/U.md (=[U]), p1175reply/REPLY.md (=[R]), KC.md, p1175opp/OPP.md (=[O]), p1175d README (=[D]),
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

*Sources added in phase 2: [R] = p1175reply/REPLY.md §3B (Proposition W, Theorem U, Lemma Γ, self-witnessing,
promises, absorption); [O2] = p1175opp/OPP2.md (O4, O6, O7, O8); [PCF] = p1175pcf/PCF.md §5 (window systems,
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

*Source: [TOWER] = p1175glob/TOWER.md (refereed there, R1). I record the check here and do not edit p1175glob or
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
    LIT-LHR as in [F] 7.2(a).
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
  η = ℵ_δ with base j_0, J and J* as in [TOWER] 4.0 and [FREE] (= p1175free/FREE.md, read only; [COF] = p1175cof/COF.md):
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
- [SKETCH] In W_η of 𝔻4 (η = ℵ_ω), Corollary 8.17B should hold for m ≥ 2 and every m ≥ max(2, n_0). This uses:
  - Lemma 8.17A (i);
  - Z_m = G^{(m)} with its LHR colourings ([FREE] Cor F.2′), in place of §8.15(c)'s killers;
  - the fusion of §8.15(b).

  It is not written out. The star needs only one level, so m = 1 can simply be dropped.
- [SKETCH] At ℵ_δ (m ∈ J*) with [FREE]'s fusion, change (1) must be made to [FREE]'s task set X itself. There X is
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

