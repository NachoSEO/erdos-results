# OPP3.md: phase 3, from O5 to every first reply, and what I1 actually needs

Started 1 Jan 2027, 13:35 CET. Text only, no code run, no web used. Labels: **PROVED** (complete argument here,
self-checked; blind referee verdict in §P9), **SKETCH**, **HOPE**. Notation as in OPP.md (=[O]), OPP2.md (=[O2]),
GUESS.md (p1175guess, =[G]), REPLY.md (p1175reply, =[R]), LABEL.md, IDEAS-FABLE9.md (=[F9]) and U.md (p1175U, =[U]).
η = ℵ_ω, λ = η⁺, GCH. D_a = a × η, J_ba = agree(z_b, z_a) ∩ D_b, dangerous = |J_ba| < η.
(Q-AD) itself belongs to p1175QAD and is not treated here; sub-level rows (SL_I) are used as a black box.

**Games.** 𝔊^{T,W} = 𝔊^{T,W}_η of [U] Def 1.1. For a first-reply rule υ (any function of the history of Row's and
Opponent's moves, including Row's current move; [O] Theorem M), R_υ = {(b, a) : b < a, |J_ba| < η,
υ_b↾J_ba = υ_a↾J_ba}.
- 𝔖^{υ,T,W}: Row plays (z_a, T_a, 𝒲_a) as in 𝔊^{T,W}, Opponent plays labels k_a < η only, and υ is evaluated on the
  history. A faulty Row move (in the sense of [U] Def 1.1) ends the play, and Opponent wins. Otherwise Row wins at the
  first step a at which the labelling is **not sparse** at a on the targeted pairs of R_υ ([O2] §0 definition of
  𝔖^{υ,T}). 𝔖^{υ,T} is the same game with no 𝒲 and no faults.
- 𝔖^{υ,T,W}_{CT}: the same, except that Row wins at the first non-faulty step a at which the set
  P_a = {b < a : b ∈ T_a, k_b = k_a, (b, a) ∈ R_υ} has **no countable-to-one transversal**. Such a transversal is a
  choice b ↦ j(b) ∈ J_ba on P_a (so every J_ba, b ∈ P_a, is nonempty) with every fibre {b : j(b) = j} countable.

## P0. Answers to the brief

**(1) The gap between "Row wins every 𝔖^{υ,T}" and "Opponent has no w.s. in 𝔊^{T,W}".**
- **There is no gap** (Proposition P1, PROVED). Opponent has a winning strategy in 𝔊^{T,W} iff for some first-reply
  rule υ he has a winning label strategy in 𝔖^{υ,T,W}. (⇐) is Theorem M. (⇒) takes υ := σ's own replies. So
  "Opponent has no w.s. in 𝔊^{T,W}" ⟺ "for every υ, Opponent has no w.s. in 𝔖^{υ,T,W}". With [G] Theorem 1.1 this is
  exactly the hypothesis I1 needs, and "Row wins 𝔖^{υ,T,W} for every υ" (one Row strategy per υ) is **sufficient**.
  No determinacy is used anywhere.
- Theorem M is one-way only for a **fixed** υ: "Opponent wins 𝔊" is not known to give "Opponent wins 𝔖^0". Two
  corrections follow.
  - [R] §3B.3 says that "winning 𝔖^υ for every υ is necessary, not sufficient". In fact it is **sufficient** for
    "Opponent has no w.s." (P1′). It is necessary for a Row *winning strategy* in 𝔊 ([O] Corollary M.1). It is not
    known to be necessary for "no Opponent w.s.", since that would need determinacy.
  - The parenthesis of [G] §0 ("not conversely") holds only for a fixed υ. Quantified over all υ, the implication
    between Opponent strategies goes both ways.
- **What is missing is therefore the content, not the logic.**
  - (M1) For **fixed** rows, "Row wins 𝔖^{υ,T} for every υ" is equivalent to "the rows beat every assignment
    (k, u)", i.e. to the whole reply layer for those rows (Proposition P2, PROVED). Extending O5 from υ ≡ 0 to all υ
    is therefore not an extension of O5's proof. It is [R]'s (Q3) for the (SL_I) rows.
  - (M2) **Even υ ≡ 0 is not finished by O5.** The true υ-free Opponent layer is "countable-to-one transversals"
    (Theorem P3, PROVED): a label strategy under which every P_a has a countable-to-one transversal already wins
    𝔊^{T,W}, with greedy replies and no first reply. Sparse ⇒ CT, and CT is a strictly weaker requirement at a single
    step. O5 shows that no labelling is *sparse*, not that none is *CT*. So Row must beat 𝔖^{υ,T,W}_{CT}, whose
    Row side is stronger than 𝔖^{υ,T,W}.
  - (M3) The window commitment 𝒲. O5 is stated for 𝔖^{0,T}. For 𝔊^{T,W} the (SL_I) rows also need [R] Lemma 2.2 (at
    most η windows per row). This is SKETCH for the O6 rows: the count of Lemma 2.2 goes through with the smaller
    Inc bound (Remark P4).

**(2) Closing the gap for sub-level rows.** Not closed. What I can prove is what any "replies cannot separate
sub-level windows" argument must deliver, and two obstructions.
- At a step a where every answer with label k is matched, the targeted same-label dangerous predecessors have
  **no countable-to-one transversal** (Lemma Q1, PROVED). Against an Opponent who uses Q1's answer whenever one
  exists, this holds at every step where Row wins. So sub-level size alone is useless to Row. If each window contains a point that lies in only
  countably many windows of the class, all of them are separated, whatever the earlier replies. Row needs **concentration**. One sufficient form is regressive windows along a stationary set of
  capture stages (Lemma Q2, PROVED, Fodor). For realisation rows, concentration must already hold both for the
  agreement sets agree(Φx, Φα) of the arms and for their first factors J¹ (Lemma Q6, PROVED). Theorem B and O6 do
  not arrange it (SKETCH).
- **Label-coded exact windows are impossible** (Lemma Q3, PROVED). Suppose the set T in FABLE9 B1, and the reservoir
  W_n, are functions of the label *value*, fixed independently of the labelling. Then every labelling has a
  refinement in which every same-label window contains a point outside T_k ∪ W_n. So FABLE9's (PW_n), *read that way*,
  contradicts LABEL 4.4. FABLE9's own wording ("W_n fixed before the staircase", "T_k coded by k") allows W_n and
  T_k to depend on ċ, and then there is no contradiction (referee). T must depend on the Opponent's labelling (e.g. T ⊆ M ∩ D
  for a model M ∋ ċ), or on σ itself (I1 lets Row read σ).
- **B1 at a level-(m+1) top with LABEL's block-m captures needs windows ≤ ℵ_{m−1}**: two levels below, one more
  than (SL_I) gives (Q4, SKETCH: the count is PROVED, the capacity of block m is LABEL's CS_m). Theorem-B-type rows
  do not certify a second level ([R] Remark W.2), and at the coordinate level G^{(i)} ↛ A(ω_i, ν) for ν < ω_i
  ([O2] O8.4 with the one-cardinal-short bullet).
- Independently of LABEL (coding defence in Q4, PROVED): if one T is fixed before the Opponent and |T| = ℵ_ℓ (ℓ ≥ 1), the
  Opponent can code h_v(ℓ) into u_v↾T. Then B1's monochromatic captures need arms of level ≥ ℓ + 1, and of level
  ≥ ℓ + 2 if χ(H_{ℓ+1}) ≤ ℵ_{ℓ+1}. So one sub-level suffices for B1 only if (Q-lev), "χ(H_{ℓ+1}) > ℵ_{ℓ+1}",
  holds, or if T is chosen after σ.
- So for sub-level rows the reply layer is still exactly one cardinal short. That cardinal has to come from
  labelling-dependent (or σ-dependent) concentration sets, not from the rows alone (§Q5, HOPE).

**(3) The free-coordinate rows of [G] §8.6 as the concrete sub-level rows (§F).**
- The logic (F1, PROVED).
  - These rows are fixed, so "all υ" for them is exactly (RL^π), the reply layer.
  - Lemma 8.3 transfers "no Opponent w.s." for 𝔊^{T,W} itself from L[K][G_P × G_R] to L[K][G_P].
  - (W) is the [R] Lemma 2.2 count, SKETCH.
- The CT layer (F2–F4): **closable**.
  - F2 (PROVED). Every arm's block-(m+1) agreement lies in one fixed set of size ℵ_m, because the arms' E-data
    depend only on π_m. Its Inc and Δ′ parts split exactly into an old layer, cut out by ρ(·, α) < ν or
    ρ̄(·, α) < ν, and a new layer.
  - F3 (PROVED). Once the new layers are killed, the windows lie in a continuous chain W(ν).
  - F4 (SKETCH, inheriting 8.6). Anti-tags chosen at the top, a stationary bookkeeping and a spacing club kill the
    new layers. So Row wins 𝔖^{0,T}_{CT}. [F10] I2's first test passes, and (Opp-Inc) is false for these rows.
- The reply layer (F5): **not closed**.
  - Replies determined by an η-valued tag are beaten by folding (PROVED given [G] 8.6 alone). This includes the Q4
    coding defence once it is completed to a tag-determined reply, so the "one cardinal short" of (2) concerns B1's count, not these rows.
  - What remains is a guessing-plus-liveness statement for the top's reply along W(ν) (HOPE).

| item | label |
|---|---|
| P1 (Opponent w.s. in 𝔊^{T,W} ⟺ ∃υ Opponent w.s. in 𝔖^{υ,T,W}); Corollary P1′ (the exact I1 target) | PROVED |
| P2 (fixed rows: all υ ⟺ reply layer) | PROVED |
| P3 (CT label strategies win 𝔊^{T,W}); Corollary P3′ (hierarchy, and Row must beat 𝔖_{CT}) | PROVED |
| Remark P3″ (CT strictly weaker than sparse at one step) | PROVED |
| Remark P4 ((W) for the (SL_I) rows of O6) | SKETCH |
| Q1 (a Row-winning step has no countable-to-one transversal) | PROVED |
| Q2 (regressive windows along a stationary set ⇒ no countable-to-one transversal) | PROVED |
| Q3 (label refinement: label-coded exact windows refute themselves) | PROVED; its (PW_n) consequence PROVED only for the labelling-independent reading |
| Q4 (B1 at a level-(m+1) top needs windows ≤ ℵ_{m−1}; (Q-lev); coding defence) | count and coding defence PROVED; capacity SKETCH; bounds on χ(H_{m+1}) (m ≥ 1) PROVED relative to O5″ |
| Q5 (what would close it) | HOPE |
| Observation Q5.1 (the Δ′-parts of the arms' windows lie in a filtered set of size ℵ_{m+1}) | inclusion PROVED; use SKETCH |
| Lemma Q6 (realisation rows: CT of the agreement sets, or of the J¹, ⇒ CT of the windows); where the arms' agreements live | Q6 PROVED; the decomposition SKETCH |
| Remark Q4.1 (a special <_{m+1}-tree refutes (Q-lev)) | implication PROVED; specialness open |
| F1 (free-coordinate rows: all υ ⟺ (RL^π); transfer to 𝔊^{T,W}) | PROVED; (W) count SKETCH |
| F2, F3 (exact layers; block m+1 concentrated by the shared π; regressive chain W(ν)) | PROVED |
| F4 (anti-tags + stationary bookkeeping + spacing club ⇒ Row wins 𝔖^{0,T}_{CT}; (Opp-Inc) false for these rows) | window part PROVED; construction SKETCH |
| F5 (tag-determined replies beaten; what remains of (RL^π)) | folding PROVED given [G] 8.6; rest HOPE |

## P1. The logic: no gap for I1

**Proposition P1 [PROVED].** In each of the pairs (𝔊_η, 𝔖^υ), (𝔊^T_η, 𝔖^{υ,T}) and (𝔊^{T,W}, 𝔖^{υ,T,W}),
Opponent has a winning strategy in the 𝔊-game iff there is a first-reply rule υ such that Opponent has a winning
strategy in the 𝔖-game with parameter υ. The same holds with 𝔖_{CT} in place of 𝔖.

*Proof.* We give the (𝔊^{T,W}, 𝔖^{υ,T,W}) case; the others drop 𝒲 and/or targets.
- (⇐) Let τ be a winning label strategy in 𝔖^{υ,T,W}. In 𝔊^{T,W} Opponent answers Row's move at a by k_a = τ(Row's
  moves so far) and u_a = ⟨υ_a, d_a⟩, with d_a built as in the proof of [O] Theorem M (targeted version). Take any play
  by this strategy in which Row's moves at all steps ≤ a are non-faulty. The Row moves form a play of 𝔖^{υ,T,W}
  consistent with τ, so the labelling is sparse at every step ≤ a. By the proof of Theorem M there is no targeted
  match at a. So Row never wins: either a faulty move comes first (Opponent wins), or none ever comes (Opponent wins).
  For 𝔖_{CT} use Theorem P3 in place of Theorem M.
- (⇒) Let σ = (σ_k, σ_u) be a winning strategy in 𝔊^{T,W}. A sequence of Row moves determines Opponent's moves
  under σ. Extend σ arbitrarily to positions after a 𝔊-play has stopped. Define υ_a := σ_u(that position) and
  τ(Row's moves) := σ_k(that position). Both are functions of Row's moves alone. So υ is defined on every
  𝔖-history (Row's moves and labels; it ignores the labels and reads no replies), and it is a first-reply rule. Suppose a play of 𝔖^{υ,T,W} consistent with τ is won by Row at step a. Then Row's
  moves at all steps ≤ a are non-faulty, and at a some targeted b < a has k_b = k_a and (b, a) ∈ R_υ. (Non-sparseness
  gives more than ℵ_n such b or one with an empty window, and the absence of a CT transversal implies P_a ≠ ∅,
  since the empty function is a transversal of the empty family.) That is a
  targeted dangerous pair with equal labels and u_b↾J_ba = υ_b↾J_ba = υ_a↾J_ba = u_a↾J_ba, i.e. a match in the
  𝔊^{T,W}-play in which Row makes the same moves and Opponent follows σ. Faultiness depends only on Row's moves,
  so no step ≤ a of that play is faulty. An earlier 𝔊-match need not stop the 𝔖-play, so Row wins the 𝔊-play at a
  or earlier, contradicting that σ wins. ∎

**Corollary P1′ (the exact target for I1) [PROVED].** The hypothesis of [G] Theorem 1.1, "Opponent has no winning
strategy in 𝔊^{T,W}", is equivalent to each of:
- (i) for every υ, Opponent has no winning strategy in 𝔖^{υ,T,W};
- (ii) for every υ, Opponent has no winning strategy in 𝔖^{υ,T,W}_{CT};
- (iii) for every strategy σ = (k, u), some play according to σ has a targeted match at a step a with no faulty
  Row move at any step ≤ a.

It follows from "for every υ Row has a winning strategy in 𝔖^{υ,T,W}" (or in 𝔖^{υ,T,W}_{CT}); Row's strategy may
depend on υ.
- The conditions are (i) and (ii) by P1, and (iii) by definition. Sufficiency uses only that Row and Opponent
  cannot both have winning strategies in 𝔖^υ. Row strategies are never combined, and no determinacy is needed. The limit-step problem of Gale–Stewart ([G] §1, Remarks) does not arise.
- The converse, from "no Opponent w.s." to "Row w.s. in each 𝔖^υ", would need determinacy. It is not needed.

**Proposition P2 (fixed rows) [PROVED].** Fix rows z_a and targets T_a, independent of Opponent's moves. Then the
following are equivalent:
- (a) Row, playing these rows, wins 𝔖^{υ,T} for every υ;
- (b) the same with 𝔖^{υ,T}_{CT};
- (c) every assignment a ↦ (k_a, u_a) has a targeted match ([R] Lemma 3.1 (i) fails).

*Proof.* Against fixed rows an Opponent strategy in any of these games reduces to a function of a, since the
history is determined. So an Opponent strategy is a labelling k together with (in 𝔊) replies u.
- (a) ⇒ (c) and (b) ⇒ (c): given (k, u) with no targeted match, take υ := u. Then R_υ has no targeted same-label
  pair, so k is sparse and CT on it, and Row does not win 𝔖^{υ,T} or 𝔖^{υ,T}_{CT}.
- (c) ⇒ (b) ⇒ (a): suppose some k is CT on the targeted pairs of R_υ. Run the construction in the proof of
  Theorem P3 along the single fixed play: at each a take the CT transversal and put u_a = ⟨υ_a, d_a⟩. (Theorem P3's
  hypothesis quantifies over all plays. Here only the one play is needed, and the one-step argument applies at each
  a.) These replies have no targeted match, against (c). Sparse ⇒ CT, so (b) ⇒ (a). ∎

So for the fixed (SL_I) rows of O5, "extend O5 to every υ" **is** [R]'s reply layer (Q3) for those rows.
O5 is the case υ ≡ 0 of (a), and the brief's question (1) has no answer short of (Q3).

## P3. The υ-free layer is CT, not sparseness

**Theorem P3 (transversal Opponent) [PROVED].** Let υ be a first-reply rule and τ a label strategy such that along
every play, at every non-faulty step a, P_a = {b < a : b ∈ T_a, k_b = k_a, (b, a) ∈ R_υ} has a countable-to-one
transversal. Then Opponent wins 𝔊^{T,W} (and 𝔊^T, and 𝔊 with T_a = a).

*Proof.* At step a let j: P_a → D_a be a countable-to-one transversal, chosen by a fixed well-order. For each
coordinate j′ in the range of j, the set V_{j′} = {d_b(j′) : b ∈ P_a, j(b) = j′} is a countable subset of ω1. Let
d_a(j′) = min(ω1 ∖ V_{j′}); put d_a = 0 elsewhere, and u_a = ⟨υ_a, d_a⟩ under a pairing ω1 × ω1 → ω1. (d_b(j′) is
defined because j′ ∈ J_ba ⊆ D_b.) Let b be targeted and dangerous with k_b = k_a.
- If (b, a) ∉ R_υ, υ and hence u differ somewhere on J_ba.
- If (b, a) ∈ R_υ, then b ∈ P_a and d_a(j(b)) ≠ d_b(j(b)) with j(b) ∈ J_ba.

So there is no targeted match at a. ∎

**Corollary P3′ (hierarchy) [PROVED].**
- Sparse on R_υ ⇒ CT on R_υ. This is the proof of Theorem M: the b with ℵ_{n−1} < |J_ba| ≤ ℵ_n are chosen
  injectively, and Q_0 is countable.
- Hence: Opponent wins 𝔖^{υ,T,W} ⇒ Opponent wins 𝔖^{υ,T,W}_{CT} ⇒ Opponent wins 𝔊^{T,W}, and conversely on the Row
  side: Row wins 𝔊^{T,W} ⇒ Row wins every 𝔖^{υ,T,W}_{CT} ⇒ Row wins every 𝔖^{υ,T,W}. The first implication is the
  simulation of [O] Corollary M.1 run with the Theorem P3 Opponent.
- For υ ≡ 0 this is the honest label layer: (SL) should be read as "Row wins 𝔖^{0,T}_{CT}". O5 gives only
  "Row wins 𝔖^{0,T}".

**Remark P3″ (strictness at one step) [PROVED].** Take ℵ1 same-label predecessors of a with pairwise disjoint
one-point windows. The labelling is not sparse at a (n = 0), but the windows have an injective transversal, so the
Theorem P3 Opponent survives a. More generally, if every window in P_a has size ≥ |P_a|, a recursion along an
enumeration of P_a of type |P_a| gives an injective transversal. Non-CT at a implies non-sparse at a (P3′), so the
balance law [O2] O4 constrains it, but the converse fails. Non-CT is a statement about **overlap** of the windows,
not about their size.
- Whether CT is strictly weaker than sparseness as a *game* (some rows with a CT labelling and no sparse one) is
  not settled here. In particular I do not know whether the O5 capture configuration has a countable-to-one
  transversal (question (Q-CT) in §Q5).

**Remark P4 ((W) for the (SL_I) rows) [SKETCH].** [R] Lemma 2.2 counts, for the Theorem-B rows, at most ℵ_{i+1}
level-i windows per row, using the inside of the proof of Theorem B (Inc has size ≤ ℵ_{i−1}, the A_j are determined
level by level). The O6 rows change only the values above the heights at blocks i ∈ I, and the proof of O6 keeps the same three
ranges with |Inc| ≤ ℵ_{i′−1}. The count of Lemma 2.2 then goes through unchanged. So these rows meet the window commitment
of 𝔊^{T,W}, and O5 holds for 𝔖^{0,T,W}. Not re-proved line by line. (SL_I) alone does not obviously give (W). A row has η^{ℵ_i} = λ candidate
windows of size ℵ_i, and by a diagonal argument across the intervals [ℵ_n, ℵ_{n+1}) no η sets of size < η cover
all countable subsets of η.

## Q. Sub-level rows: can replies separate sub-level windows?

**Lemma Q1 (what a Row-winning step must look like) [PROVED].** Fix the history before a, Row's move at a and a
label k. Let P = {b < a : b ∈ T_a, k_b = k, |J_ba| < η}. If P has a countable-to-one transversal, Opponent has an
answer (k, u_a) with no targeted match at a, **whatever the earlier replies were**. If the earlier replies have
the form u_b = ⟨υ_b, d_b⟩ (d_b arbitrary), the same holds with P replaced by P ∩ {b : (b, a) ∈ R_υ}.

*Proof.* The first part is [O] Lemma 1.1 (⇐) with countable fibres: u_a(j) avoids the countably many values
u_b(j) with j(b) = j. The second part is the one-step argument of Theorem P3. ∎
- *Referee's counterexample to the unqualified υ-form.* Let υ_b ≡ 1 for b < a, υ_a ≡ 0, and let the ℵ1 targeted
  same-label b have J_ba = {j_0}, with the u_b(j_0) enumerating ω1. Then P ∩ R_υ = ∅, yet every u_a is matched.
  So the υ-form needs the earlier replies to carry υ.

So at every step a where every answer with label k is matched, the targeted same-label dangerous class of label k
has **no** countable-to-one transversal. Against an Opponent who uses Q1's answer whenever one exists, this holds
at every step where Row wins. In particular:
- ℵ_{m+1} same-label predecessors with windows ≤ ℵ_m (what O5 produces) are not enough by themselves. Suppose each
  of those windows contains a point that lies in only countably many windows of the class. Then Opponent separates
  all of them at once, whatever the reply history.
- A Row argument of the form "replies cannot separate sub-level windows" must first prove **concentration** of the
  captured windows, and only then a covering of the earlier replies ([O] Lemma 1.1 (⇒)).

**Lemma Q2 (regressive windows) [PROVED].** Let θ be a regular uncountable cardinal, S ⊆ θ stationary, and
⟨E_ν : ν < θ⟩ an increasing sequence of sets with |E_ν| < θ and E_ν = ⋃_{ν′<ν} E_{ν′} for limit ν. Let
⟨J_ν : ν ∈ S⟩ be sets with J_ν ⊆ E_ν. Then ⟨J_ν : ν ∈ S⟩ has no countable-to-one transversal. In fact every
transversal has a fibre of size θ.

*Proof.* Let j(ν) ∈ J_ν. For limit ν ∈ S, j(ν) ∈ E_ν = ⋃_{ν′<ν} E_{ν′}, so f(ν) = least ν′ with j(ν) ∈ E_{ν′} is
< ν. S ∩ Lim is stationary, so by Fodor f is constant, = ν*, on a stationary S′. Then j maps S′, of size θ, into
E_{ν*}, of size < θ. θ is regular, so some fibre has size θ ≥ ℵ1. ∎

- *Use.* In O5's block-m fusion the capture stages ν_ξ (ξ ∈ B_m) are ℵ_{m+1} stages below ω_{m+1}. Lemma Q2 with θ
  = ω_{m+1} would make the O5 configuration non-CT if (i) the stages ν_ξ carrying the task (m, κ) were stationary
  in ω_{m+1}, and (ii) J_{x_ν α} ⊆ E_ν for a continuous chain of sets of size ≤ ℵ_m fixed during the fusion (for
  example coordinates decided by stage ν). Neither is provided by LABEL as written. (i) is a bookkeeping change
  (SKETCH). (ii) is a genuinely new requirement on the rows: the window of a stage-ν capture with the top must use
  only coordinates that were "visible" before stage ν.
- Lemma Q2 gives non-CT only, not the covering. Covering still needs the reply count of Q4.

**Lemma Q3 (label refinement kills label-coded exact windows) [PROVED].** Fix rows (z_a)_{a<λ}, any family
⟨T_k : k < η⟩ of subsets of λ × η with |T_k| ≤ η, and any set W ⊆ λ × η with |W| ≤ η. Then for every labelling
k_0: λ → η there is a labelling k′: λ → η, refining k_0, such that every pair x < y with k′(x) = k′(y) has a point
of J_xy outside T_{k′(x)} ∪ W.

*Proof.* The set T_* = W ∪ ⋃_k T_k has size ≤ η < λ, so T_* ⊆ b × η for some b < λ. Put j_0 = (b, 0), so
j_0 ∉ T_* and j_0 ∈ D_y for every y > b. Fix an injection π: η × ω → η that leaves η values outside its range,
and give the ≤ η rows y ≤ b pairwise distinct private labels among those values. k′ is η-valued and can be
played online. For y > b put k′(y) = π(k_0(y), z_y(j_0)). If x < y and
k′(x) = k′(y), then both are > b, and z_x(j_0) = z_y(j_0) with j_0 ∈ D_x. So j_0 ∈ J_xy ∖ (T_{k′(x)} ∪ W). ∎

*Consequence for FABLE9's (PW_n) [PROVED for the labelling-independent reading only].* Read (PW_n) with T_k and
W_n depending only on the label value k and on n, not on the labelling. This reading is stronger than FABLE9's
text (referee). There W_n is fixed only "before the staircase", which is built after ċ is given, so W_n may depend
on ċ. And "T_k coded by k" most naturally means the Opponent's own code, as in the label (m, z↾X_m). On that
reading k′ simply codes T_{k_0} ∪ {j_0}, and nothing is contradicted. Under the labelling-independent reading:
(PW_n) asks that every block-n capture edge for the task (k, F, v) have window inside
T_k ∪ F, with F ∈ [W_n]^{≤ℵ0}. Apply Q3 with W = ⋃_n W_n. For the refined labelling k′, LABEL Theorem 4.4 still
gives captured same-label edges. k′ is a labelling in the extension, because the rows are there. Their windows
contain j_0 ∉ T_{k′(x)} ∪ W_n ⊇ T_{k′(x)} ∪ F. So (PW_n) fails for k′. **T and W must depend on the Opponent's labelling
(or strategy).** One example is T ⊆ M ∩ D for an elementary submodel M containing the name ċ, which is the form
LABEL's models can provide. This also matches [F9] B1's "Why a common window per cone is impossible", which is the
case of a single T.

**Q4 (the count for B1 at a level-(m+1) top) [count PROVED; capacity SKETCH].** In [F9]'s consequence of B1 the
mechanism is a monochromatic capture. Colour v by c(v) = (k_v, u_v↾T, F, u_v↾F), for v with T ∪ F ⊆ D_v, and
require T ∪ F ⊆ D_x for the captured arms x. A captured arm x < α with c(x) = c(α) and J_xα ⊆ T ∪ F is a match,
since u_x and u_α agree on T ∪ F ⊇ J_xα.
- *Count [PROVED].* For fixed k and F, c takes ℵ1^{|T|} values, which is ℵ_{r+1} if |T| = ℵ_r (GCH). Opponent
  chooses u_v↾T freely, so c can realise any function into a set of that size.
- *Capacity [SKETCH; LABEL's CS_m].* LABEL's block-m captures produce monochromatic edges only for colours from a
  stable set of size ≤ ℵ_m (the tasks (m, k) have k < ω_m). Every block-m capture has level ≥ m + 1 (LABEL
  4.3 (d)), and exactly m + 1 in O5. So B1 run through block-m captures needs ℵ1^{|T|} ≤ ℵ_m, i.e.
  |T| ≤ ℵ_{m−1}. The captured level-(m+1) windows must then be ≤ ℵ_{m−1} plus a countable F. That is two levels
  below, while (SL_I) gives one ([F9] Push B, Proposition B3: the shortfall is invariant).
- With |T| = ℵ_m one would need monochromatic level-(m+1) captures for ℵ_{m+1}-valued colours. What is known is
  only ℵ_m < χ(H_{m+1}) ≤ ℵ_{m+2} for m ≥ 1, in L[K][G_P]. Here H_{m+1} is the set of level-(m+1) H-edges.
  - The lower bound [PROVED relative to LABEL 4.4] is the argument of [O2] O5″ (⇐) with a colouring into ω_m. Then
    κ < ω_m, so n_0 ≤ m, κ ∈ U*_m, the task (m, κ) occurs in B_m, and O5 step 5 gives level exactly m + 1. It
    needs m ≥ 1.
  - The upper bound [PROVED] is v ↦ h_v(m+1) ([O2] O5″ (⇒)).
  - Whether χ(H_{m+1}) > ℵ_{m+1} (question (Q-lev)) is open.
- *Coding defence [PROVED, for one T fixed in advance].* Let ℓ ≥ 1. Suppose T is fixed before the Opponent's
  strategy, |T| = ℵ_ℓ, and the mechanism is a monochromatic capture of c. Suppose also that Opponent knows which
  H-vertex is played at step v, which holds if Row plays H in the order of λ, or via OPP Remark 3.1′. For v with
  T ⊆ D_v, Opponent may set u_v↾T := e(v) = ι(h_v(ℓ)), where ι: ω_{ℓ+1} → ω1^T is injective and
  |ω1^T| = ℵ_{ℓ+1} (GCH). Then c(x) = c(α) forces h_x(ℓ) = h_α(ℓ), and
  G^{(ℓ)} is loopless. Every H-edge of level ≤ ℓ is G^{(ℓ)}-adjacent at coordinate ℓ, so c is proper on all of
  them. If (Q-lev) fails at ℓ + 1, with a proper c′: λ → ω_{ℓ+1} of H_{ℓ+1}, use e(v) = code(h_v(ℓ), c′(v))
  instead. Then c is proper on every H-edge of level ≤ ℓ + 1.
  - So the arms of such a B1 have level ≥ ℓ + 1, and level ≥ ℓ + 2 if (Q-lev) fails at ℓ + 1. Their windows lie
    in T ∪ F, of size ℵ_ℓ.
  - Hence if (Q-lev) fails at ℓ + 1, B1 through monochromatic captures with T fixed in advance needs windows
    ≤ ℵ_{lev−2} on its arms, independently of LABEL's capacity.
  - Scope: this covers one T fixed in advance. A fixed map α ↦ T_α is not covered, because one u_v cannot in general
    code h_v(ℓ) injectively on every T_α at once. If (Q-lev) holds, one sub-level is not excluded by this
    argument [SKETCH: that (Q-lev) is then also needed is heuristic].
  - This defeats the mechanism only, not Row: the coding uses T, and Opponent must still avoid every other match.
    A T chosen after σ (I1) escapes it.
- *Remark Q4.1 ((Q-lev) and specialness) [the implication PROVED; the rest SKETCH].* Pairs of level ≤ m + 1 are
  exactly the <_{m+1}-comparable pairs (SINGULAR Claim 4.0 (i): <_{m+1} is a tree order). So if the tree
  (λ, <_{m+1}) is **special**, i.e. there is f: λ → ω_{m+1} with f(u) ≠ f(v) whenever u <_{m+1} v, then f is a
  proper colouring of all level-≤(m+1) pairs, and (Q-lev) fails at m + 1. The coding defence then applies with
  ι∘f in place of ι∘h(ℓ) (ℓ = m, |T| = ℵ_m), and it makes c proper on every edge of level ≤ m + 1.
  - [PROVED] A <_{m+1}-branch of length ω_{m+2} prevents specialness, since f is injective on chains. The converse
    fails: a tree can be non-special without a long branch.
  - [PROVED] The tree is special iff there are injections e_v: pred_{m+1}(v) ∪ {v} → ω_{m+1} with e_u ⊆ e_v for
    u <_{m+1} v. Given f, take e_v = f↾(pred(v) ∪ {v}); given e, take f(v) = e_v(v). The ρ̄-injections of Claim 4.0
    (iii) can never cohere exactly: e_u(u) = 0 while e_v(u) = ρ̄(u, v) ≥ 1. They cohere only modulo sets of size ≤ ℵ_m.
  - I could not decide specialness for the generic □ of L[K][G_P]. It is the cheapest route to *refuting* (Q-lev).
    Non-specialness would not prove (Q-lev), since H_{m+1} is only a subgraph of the comparability graph.
- Theorem-B-type rows do not certify a second level ([R] Remark W.2: the copy parts along incomparable branches
  are uncontrolled, and controlling them needs a trace property that fails for the generic □, KC Lemma K.12).
- At the coordinate level a second level is impossible: a map G^{(i)} → A(ω_i, ν) with ν < ω_i would give
  χ(G^{(i)}) ≤ ℵ_i, against [O2] O8.4. This constrains rows built as G^{(i)}-pullbacks only.

**Q5. What would close it [HOPE], and one open question.**
- (Q-CT) Do the O5 capture arms {x_{ν_ξ} : ξ ∈ B_m} at α have a countable-to-one transversal of their windows in the
  O6 realisation rows? If yes for every labelling, O5's configuration does not beat even the υ-free Theorem P3
  Opponent, and the label layer itself is open again for these rows. If no, Lemma Q2's regressive form is the likely
  reason, and it would also supply the "exact window" half of B1.
- The missing cardinal must come from a concentration set that depends on the Opponent's labelling (Q3). Under I1
  Row may read σ, so the natural candidate is T = M ∩ D_α with M ≺ H(θ), M ∋ σ, |M| = ℵ_{m−1}, and rows whose
  stage-ν arms agree with the top **only** inside T ∪ F. This is a σ-dependent row family. It escapes Q3 and Push B
  (which concern rows fixed before σ), but no construction is known.
- Cheapest next check: run Lemma Q2 on LABEL's block-m bookkeeping. First make the task-(m, κ) stages stationary
  (bookkeeping only), then ask whether Theorem B⁺'s windows J_{x_ν α} lie in coordinates decided before stage ν.

**Observation Q5.1 (where the arms' windows live) [the inclusion PROVED from LIT-ρ; its use SKETCH].** Take O5's
arms x = x_ν of level m + 1 at the top α, with the realisation rows (p1175e Lemma 8.1: J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A,
A = agree(Φx, Φα), Δ′ = {c < x : ρ(c, x) ≤ ρ(x, α)}). For c ∈ Δ′, LIT-ρ (b) gives
ρ(c, α) ≤ max(ρ(c, x), ρ(x, α)) = ρ(x, α). So
Δ′_ν ⊆ E(ρ(x_ν, α) + 1), where E(ζ) = {c < α : ρ(c, α) < ζ}.
- ⟨E(ζ) : ζ < ω_{m+1}⟩ is increasing and continuous, and |E(ζ)| ≤ ℵ_m by LIT-ρ (a). So the first coordinates of
  the Δ′-parts of all ℵ_{m+1} arm windows lie in one filtered set of the shape Lemma Q2 needs.
- What is missing for Q2 is **regressiveness**: window points of arm ν with ρ(c, α) < g(ν) for a continuous g with
  g(ν) ≤ ρ(x_ν, α) on a stationary set. Points with ρ(c, α) = ρ(x_ν, α) exactly are harmless to the Opponent when
  the values ρ(x_ν, α) are pairwise distinct, because their fibres are then disjoint.
- Also missing: control of the second coordinates (A_ν) and of the copy part ψ_x⁻¹[A_ν] ∖ Δ′, which can lie
  anywhere below x_ν.
- *Finer split [SKETCH; the walk computation of LABEL 4.3 (b), (d) redone for x_ν].* At limit ν the walk from α to
  x_ν gives ρ(x_ν, α) = max(ν + 1, ρ(w_ν, x_ν)), and ρ(w_ν, α) = ν. So w_ν ∈ Δ′_ν, and Δ′_ν splits into two parts.
  - The *old part* {c : ρ(c, α) < ν} is regressive in the sense of Q2.
  - The *band* {c : ν ≤ ρ(c, α) ≤ ρ(x_ν, α)} belongs to stage ν alone whenever the bands of distinct stages are
    disjoint, for example if ρ(w_ν, x_ν) ≤ ν.
  - Whether the window contains a point (c, ξ) with c in the band (for instance c = w_ν) depends on the values
    Φα(ψ_α c) and Φx_ν(ψ_{x_ν} c), which Row designs.
  - Even with regressive first coordinates, the second coordinates ξ ∈ A_ν must be controlled as well. Sufficient:
    A_ν inside a fixed set of size ≤ ℵ_m, or inside a continuous chain of such sets (Q2). Neither is necessary. What
    Row must avoid is a choice of ξ_ν ∈ A_ν with each ξ held by only countably many arms, since (c*, ξ_ν) would then
    be a countable-to-one transversal.

**Lemma Q6 (for realisation rows, CT reduces to the agreement sets) [PROVED].** Let Row play realisation rows
z_a(c, ξ) = ⟨Φa(ψ_a c), Φa(ξ)⟩ with an injective pairing (p1175e Lemma 8.1). Then J_ba = J¹_ba × A_ba exactly,
where A_ba = agree(Φb, Φa) ⊆ η and J¹_ba = {c < b : Φa(ψ_a c) = Φb(ψ_b c)}. Hence, for any set P of predecessors
of a with nonempty windows: if {A_ba : b ∈ P} has a countable-to-one transversal in η, then so does
{J_ba : b ∈ P}.

*Proof.* (c, ξ) ∈ D_b lies in J_ba iff both pairing coordinates agree, i.e. iff c ∈ J¹_ba and ξ ∈ A_ba. A nonempty
window makes J¹_ba nonempty. Given a countable-to-one ξ: P → η with ξ_b ∈ A_ba, pick any c_b ∈ J¹_ba. Then
(c_b, ξ_b) ∈ J_ba, and the fibres of b ↦ (c_b, ξ_b) lie inside those of b ↦ ξ_b. ∎
- *Symmetric half [PROVED, same proof].* If {J¹_ba : b ∈ P} has a countable-to-one transversal, so does
  {J_ba : b ∈ P}. The converse of either half fails: both factor families being non-CT does not make the windows
  non-CT.
- An empty window in the class is already a Row win, so the nonemptiness assumption costs Row nothing.
- *Meaning.* For Row to make O5's configuration non-CT, the ℵ_{m+1} arms' **agreement sets** agree(Φx_ν, Φα) must
  have no countable-to-one transversal in η, and neither may the J¹'s. The first is a property of Φ restricted to
  the arms, and the arms depend on ċ.
- *Where the agreements of a level-(m+1) arm live [SKETCH, read off [R] Proposition W's proof].* The pieces are:
  - A ∩ P_{≤m}, inside a fixed set of size ℵ_m;
  - the low part of P_{m+1} (ζ ≤ min(h_x(m), h_α(m))), inside h_α(m) + 1, of size ≤ ℵ_m and fixed once α is;
  - the high part of P_{m+1} (ζ above both heights, where the colourings agree; the F_m-agreement in O6);
  - in each block P_j with j ≥ m + 2: the Inc part; the copy part (ζ with ρ̄(ξ^x_ζ, x) ∈ A_{j−1}); and one
    undetermined point at ζ = h_x(j−1) ([R] Lemma 2.2; referee).

  The first two are automatically concentrated. Non-CT needs every other piece concentrated, or empty, on the
  arms, since each of them can hold stage-private points. Nothing in Theorem B or O6 arranges this.
- This is the concrete form of (Q-CT) for the O6 rows. Row must rule out stage-private points in both coordinates:
  first coordinates in the band, and second coordinates held by only countably many arms.

## F. The free-coordinate rows of [G] §8.6 (added 14:25–14:58 CET, at the coordinator's request)

**Setting.** Work in L[K][G_P × G_R] with [G] Theorem 8.6's rows.
- Φ^π = Φ^E of [G] Lemma 8.1, with E^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 1 for ζ > π_m(v), and 0 otherwise.
- z_a(c, ξ) = ⟨Φa(ψ_a c), Φa(ξ)⟩ are the realisation rows (p1175e Lemma 8.1), with
  ψ_a(c) = ⟨ρ(c, a), otp{c′ < c : ρ(c′, a) = ρ(c, a)}⟩. The targets T_a are the H-neighbours.
- Fix a top α of the 8.6 fusion, m ≥ 1 and θ* = π_m(α). An *arm* is x = x_ν ∈ (w_ν, w_{ν+1}), ν ∈ B_m ⊆ [ω_m, ω_{m+1}),
  with {x, α} ∈ H, lev(x, α) = m + 1 and π_m(x) ∈ N_{G^{(m)}}(θ*).
- Write A_x = agree(Φx, Φα), A^{(j)}_x = A_x ∩ P_j and J¹_x = {c < x : Φα(ψ_α c) = Φx(ψ_x c)}, so J_{xα} = J¹_x × A_x
  (Q6).
- For ζ < ω_{m+1} put E(ζ) = {c < α : ρ(c, α) < ζ} and Ē(ζ) = {c < α : ρ̄(c, α) < ζ}. Both are increasing and
  continuous in ζ, and have size ≤ ℵ_m (LIT-ρ (a) and (2.4)).

**F1 (the logic for these rows) [PROVED from P1, P2 and [G] Lemmas 2.1, 8.3].**
- The rows depend on π, not on the Opponent's moves, so they are fixed in the sense of P2. Hence "these rows win
  𝔖^{υ,T} (or 𝔖^{υ,T}_{CT}) for every υ" is equivalent to
  - (RL^π): every assignment a ↦ (k_a, u_a) in L[K][G_P × G_R] has a targeted match.

  [G] Theorem 8.6 is the case "υ ≡ 0, sparse". It does not by itself address the υ-free CT Opponent of P3.
- [G] Lemma 8.3 already covers every game of Lemma 2.1, including 𝔊^{T,W}. R stays λ-closed over L[K][G_P], because
  P adds no sequences of length ≤ ℵ_ω. So if ⊩_R "Opponent has no w.s. in 𝔊^{T,W}", the same holds in L[K][G_P].
- For these fixed rows, (RL^π) + (W) gives Row a winning strategy in 𝔊^{T,W} directly, without P1. So the gap from
  𝔖 to 𝔊^{T,W} for these rows is exactly (RL^π) together with (W).
- (W) [SKETCH, the count of [R] Lemma 2.2 redone]. Fix b, and let a be a targeted pair of level i = lev(b, a).
  - The E-data change only block m + 1, and only above the heights, where for i ≤ m the d-colourings already
    separate. So they matter only in blocks j ≤ i. There the agreement is some subset of P_{≤i}, with ≤ ℵ_{i+1}
    choices.
  - In blocks j ≥ i + 1 the agreement is determined by ρ̄(b, a), by one subset of Inc ∪ {s_b} (size ≤ ℵ_i), and by
    the previous block's agreement (the copy part).
  - J¹ is determined by ρ(b, a), by a subset of Δ′ (size ≤ ℵ_{i−1}) and by A (J¹ ∖ Δ′ = ψ_b⁻¹[A] ∖ Δ′).
  - So each row has ≤ η · ℵ_{i+1}^{ℵ0} = η windows per level, and ≤ η in all. F4's anti-tags only intersect these
    sets with further subsets of sets of size ≤ ℵ_i, so the same count holds.

**F2 (exact layers of an arm's window) [PROVED from LIT-ρ (a)–(c), (2.4), (2.5), [LABEL] Lemma 4.3 (d), the three
ranges of [F] Theorem 4.2, and block m + 1 of [G] Lemma 8.1].** Let x = x_ν be an arm.
- (a) Δ′_x := {c < x : ρ(c, x) ≤ ρ(x, α)} = E(ρ(x, α) + 1) ∩ x, and E(ν) ⊆ Δ′_x.
- (b) For every j ≥ m + 2, Inc^{(j)}_x := {ξ ∈ pred_{j−1}(x) : ρ̄(ξ, x) ≤ ρ̄(x, α)} equals Ē(ρ̄(x, α)) ∩ x. It is
  the same vertex set for every j, and Ē(ν) ⊆ Inc_x.
- (c) A^{(m+1)}_x ⊆ K_1 := max(h_α(m), θ*) + 1. This set has size ≤ ℵ_m and does not depend on x.
- (d) For j ≥ m + 2, A^{(j)}_x ⊆ ht_{j−1}[Inc_x ∪ {x} ∪ (e^{j−1}_α)⁻¹[A^{(j−1)}_x]]. Here ht_{j−1} is injective on
  the chain pred_{j−1}(α) ∪ {α}, which contains x: coordinates of P_j up to s_x correspond one-to-one to vertices.
- (e) J¹_x ⊆ Δ′_x ∪ ψ_α⁻¹[A_x].

*Proof.*
- (a) For c < x < α, LIT-ρ (b) gives ρ(c, α) ≤ max(ρ(c, x), ρ(x, α)), and (c) gives ρ(c, x) ≤ max(ρ(c, α), ρ(x, α)).
  So ρ(c, x) ≤ ρ(x, α) ⟺ ρ(c, α) ≤ ρ(x, α).
  - Let c ∈ E(ν). Every u ∈ [w_ν, α) has ρ(u, α) ≥ ν: for u = w_μ this is tp(C_α ∩ w_μ) = μ, and for
    u ∈ (w_μ, w_{μ+1}) it is ≥ μ + 1 by 4.3 (d). So c < w_ν < x.
  - ρ(c, α) < ν < ν + 1 ≤ ρ(x, α) by 4.3 (d). So c ∈ Δ′_x.
- (b) The same two inequalities for ρ̄ ((2.4)) give ρ̄(ξ, x) ≤ ρ̄(x, α) ⟺ ρ̄(ξ, α) ≤ ρ̄(x, α). By injectivity of
  ρ̄(·, α) this is ρ̄(ξ, α) < ρ̄(x, α) for ξ ≠ x.
  - Membership in pred_{j−1}(x) is automatic. ρ ≤ 2^ρ ≤ ρ̄ gives ρ(ξ, α) < ρ̄(x, α) < ω_{m+1} ([F] Lemma 4.1 (iii)).
    Then ρ(ξ, x) ≤ max(ρ(ξ, α), ρ(x, α)) < ω_{m+1} ≤ ω_{j−1}.
  - Ē(ν) ⊆ E(ν) ⊆ x by (a), and ν ≤ ρ(x, α) ≤ ρ̄(x, α).
- (c) Use [G] Lemma 8.1's definition of block m + 1.
  - At ζ ≤ min(h_x(m), h_α(m)), both values come from the copy clause. This range lies inside h_α(m) + 1.
  - At min < ζ ≤ max, parity separates.
  - At ζ > max(h_x(m), h_α(m)), agreement needs E^m_x(ζ) = E^m_α(ζ). Write β = π_m(x). For ζ ∈ (min(β, θ*),
    max(β, θ*)], one side is 0 and the other is ≥ 1. For ζ > max(β, θ*), c^{(m)}_ζ is proper on G^{(m)}↾ζ and
    {β, θ*} ∈ G^{(m)}, so c_ζ(β) ≠ c_ζ(θ*). So agreement needs ζ ≤ min(β, θ*) < θ* + 1.
- (d) x <_{j−1} α, since ρ(x, α) < ω_{m+1} ≤ ω_{j−1}. Use [F] Theorem 4.2's three ranges with u = x, v = α.
  - Above s_α, d^j_ζ separates ({x, α} ∈ H_{j−1}). Between s_x and s_α, parity separates.
  - At ζ = s_x, ξ = x.
  - At ζ < s_x, ξ = ξ^x_ζ ∈ pred_{j−1}(x). Either ξ ∈ Inc_x, or ρ̄(ξ, x) > ρ̄(x, α). In the second case (2.5) gives
    e_x(ξ) = ρ̄(ξ, α) = e_α(ξ), and agreement needs e_α(ξ) ∈ A^{(j−1)}_x.
- (e) p1175e's proof that the ψ's witness CI_η shows that ψ_x and ψ_α agree off Δ′_x. So for c ∉ Δ′_x, agreement
  means ψ_α(c) ∈ A_x. ∎

*New layers.* Put N_x = {c < x : ν ≤ ρ(c, α) ≤ ρ(x, α)} and N̄_x = {ξ ≤ x : ν ≤ ρ̄(ξ, α) ≤ ρ̄(x, α)}. Note that x ∈ N̄_x.
By (a) and (b), Δ′_x = E(ν) ⊔ N_x and Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x. The old layers E(ν) and Ē(ν) are shared by every
later arm, by (a) and (b) applied to it.

**Lemma F3 (regressive chain) [PROVED from F2].** For ν < ω_{m+1} define:
- Y^{(j)}(ν) = P_j for j ≤ m, and Y^{(m+1)}(ν) = K_1;
- Y^{(j)}(ν) = ht_{j−1}[Ē(ν) ∪ (e^{j−1}_α)⁻¹[Y^{(j−1)}(ν)]] for j ≥ m + 2;
- Y(ν) = ⋃_j Y^{(j)}(ν), Z(ν) = E(ν) ∪ ψ_α⁻¹[Y(ν)] and W(ν) = Z(ν) × Y(ν).

Then ⟨W(ν) : ν < ω_{m+1}⟩ is increasing and continuous, and each W(ν) has size ≤ ℵ_m.

Let x = x_ν be an arm whose *new layers are killed*: Φx and Φα disagree at the block-j coordinate ht_{j−1}(ξ) for
every j ≥ m + 2 and every ξ ∈ N̄_x, and the first components disagree at every c ∈ N_x. Then J_{xα} ⊆ W(ν).

*Proof.*
- Size and continuity: images and preimages under the fixed injections ht_{j−1}, e^{j−1}_α and ψ_α commute with
  increasing unions, and preserve size ≤ ℵ_m.
- A^{(j)}_x ⊆ Y^{(j)}(ν), by induction on j. For j ≤ m + 1 this is F2 (c). For j ≥ m + 2, F2 (d) and the
  decomposition Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x leave only (the ht-images of) points of
  Ē(ν) ∪ (e_α)⁻¹[A^{(j−1)}_x] ⊆ Ē(ν) ∪ (e_α)⁻¹[Y^{(j−1)}(ν)].
- J¹_x ⊆ Z(ν) by F2 (e), since Δ′_x = E(ν) ⊔ N_x. ∎

**F4 (anti-tags: [F10] I2's first test) [the window part PROVED by F3; the construction SKETCH].**
- **Rows.** Add R-coordinates τ_v(j, ζ), τ′_v(c) ∈ ω. Use R_j(v)(ζ) = 2·⟨R_{j−1}(v)(e^{j−1}_v(ξ^v_ζ)), τ_v(j, ζ)⟩ + 1 in
  the copy clause, and first components ⟨Φa(ψ_a c), τ′_a(c)⟩.
  - Every agreement set of the new rows is a subset of the old one (PROVED, with the referee's fix). Use a pairing
    with ⟨a, b⟩ ≥ a, and define f: ω → ω by f(n) = n for n even and f(n) = 2·f(π_1((n − 1)/2)) + 1 for n odd. This
    is well founded because π_1((n − 1)/2) < n. By induction on blocks, old value = f(new value) at every
    coordinate. The decoder is one map for all blocks, as it must be, because J¹ compares values at the different
    coordinates ψ_α(c) and ψ_x(c). So new agreement implies old agreement, and [G] Lemma 8.1, Corollary 8.2 and
    the window bounds of Theorem 8.6 survive.
- **(Stat)** [SKETCH, bookkeeping only]. Each task (m, k, β) is handled on a stationary set of limit stages of B_m.
  Partition B_m ∩ cof(ω) into ℵ_{m+1} stationary sets, take the ◁-least partition, and put it into x. The
  bookkeeping must still leave stages for every other task (function tasks and the rest), not only the reserved
  stationary ones. For example, reserve only stages of cofinality ω and keep the successor stages for the rest.
- **(Sp)** [spacing; SKETCH].
  - C_m = {δ < ω_{m+1} : ρ̄(x_ν, α) < δ for every capture stage ν < δ of B_m} is a club in L[K]. The map
    ν ↦ ρ̄(x_ν, α) is computed from the final condition r in L[K], so the club needs nothing more. That ρ̄(x_ν, α) is
    already decided by p_{ν+1} is plausible (the walk from α to x_ν passes through w_{ν+1}) but is not used.
  - For capture stages ν < ν′ with ν′ ∈ C_m, the intervals [ν, ρ̄(x_ν, α)] and [ν′, ρ̄(x_ν′, α)] are disjoint
    (PROVED). So N̄_{x_ν} ∩ N̄_{x_ν′} = ∅, and likewise for N, since ρ ≤ ρ̄. Blocks m ≠ m′ use disjoint intervals
    inside [ω_m, ω_{m+1}).
  - Hence, among all arms at stages in ⋃_m C_m, every vertex lies in at most one new layer.
  - Without the club this fails. At limit ν the walk gives ρ(x_ν, α) = max(ν + 1, ρ(w_ν, x_ν)), and ρ(w_ν, x_ν) < ω_{m+1} is
    not controlled by the capture.
- **Top.** Before ċ(α) is decided, consider only the arms at stages in ⋃_m C_m; uniqueness is proved only for them.
  For each such arm x and each ξ ∈ N̄_x, set τ_α(j, ht_{j−1}(ξ)) ≠ τ_x(j, ht_{j−1}(ξ)); x is the unique such arm for
  ξ. Likewise set τ′_α(c) ≠ τ′_x(c) for c ∈ N_x. Elsewhere τ_α and τ′_α are arbitrary.
  - This is legal: α lies in no earlier R-domain ([G] 8.6, "R-domains").
  - No stability set mentions τ, so "α lies in every stable class" is unaffected.
  - Stationarity of subsets of ω_{m+1} survives P × R, which adds no new subsets of ω_{m+1}.
- **Conclusion** [SKETCH: inherits [G] 8.6 (U1)–(U3), (Stat) and (Sp)].
  - For the task (m, κ, β) used at α, S′ = (its stages) ∩ C_m ∩ Lim is stationary.
  - By F3, J_{x_ν α} ⊆ W(ν) for ν ∈ S′. By Q2 the arm family has no countable-to-one transversal; in fact every
    transversal has a fibre of size ℵ_{m+1}.
  - So **Row wins 𝔖^{0,T}_{CT}** in L[K][G_P × G_R], and by Lemma 8.3 Opponent has no w.s. in 𝔖^{0,T}_{CT} in
    L[K][G_P]. This upgrades 8.6 from sparse to CT, which is the layer P3 demands.
  - Lemma 2.1 does not list 𝔖_{CT}, but its proof covers it: "P_a has a countable-to-one transversal" is a
    statement about H(λ), which the extension does not change. Hence Lemma 8.3 applies (referee).
- **Verdict on I2's first test.**
  - (a) New layers are pairwise disjoint on C_m, though not in general.
  - (b) The old/new decomposition is F2.
  - (c) The old layers form a continuous chain automatically, because they are cut out by strict inequalities on
    ρ(·, α) and ρ̄(·, α), not by stages. Block coordinates are never "reused": they correspond injectively to
    vertices of pred_{j−1}(α).
  - [F10]'s feared "far first coordinates" enter only through ψ_α⁻¹[A_x] (F2 (e)).
  - So [F10]'s (Opp-Inc) is **false for the anti-tagged rows**, modulo the SKETCH steps. Old layers are harmless by
    Fodor, whatever vertices they contain.
- **Without anti-tags** the question is undecided. The visible obstacle is the private point ζ = s_x of each block
  j ≥ m + 2, with values 2R_{j−1}(x)(0) + 1 and 2R_{j−1}(α)(ρ̄(x, α)) + 1, together with the rest of N̄_x.
- **Block m + 1 needs no anti-tag** (F2 (c)). The E-data of an arm are a function of π_m(x) alone. Any two values
  adjacent in G^{(m)} give E-functions that agree exactly on min(π_m(x), θ*) + 1.

**F5 (what is still missing for every υ) [the folding PROVED given [G] 8.6; the rest HOPE].**
- With F4, P3's υ-free Opponent is beaten. Already by [G] 8.6 alone (F4 is not needed), so is every Opponent whose
  replies are determined by an η-valued tag: u_a = G(t_a)↾D_a, with t: λ → η and G fixed.
  - *Proof.* Apply the 𝔖^{0,T} win to the labelling (k, t). Equal folded labels give equal replies on the window,
    hence a match. (This is p1175e 8.3 (a) and [R] absorption (i).)
  - This covers the Q4 coding defence once it is completed off T to a tag-determined reply, for example
    u_v = G(h_v(ℓ))↾D_v with G(h)↾T = ι(h). This works because h_v(ℓ) has ℵ_{ℓ+1} < η values. The coding defence
    constrained B1's count; in that completed form it does not survive captures made against every labelling.
- What remains is Opponents whose replies have more than η types, for example u_a(c, ξ) depending on ρ(c, a) or on
  the position of c in pred(a). Against an Opponent who plays an unmatched answer whenever one exists, Row needs a top α at which the
  same-label arms' pieces u_x↾J_{xα} cover ω1^{D_α}. By Q1 this already requires non-CT, which F4 supplies. By F3 a sufficient target is an arm x_ν, ν ∈ S′, with u_{x_ν} = u_α on W(ν) ∩ D_{x_ν}. This is the
  nested form [F10] D3 predicts.
- Let W_x(ν) be W(ν) with each Y^{(j)} restricted to vertices ≤ x_ν, and the first factor restricted to c < x_ν.
  A_x needs only these, since its block-j coordinates are ≤ s_x, so J_{xα} ⊆ W_x(ν) still holds.
  - W_x(ν) is plausibly decided by p_{ν+1} (SKETCH).
  - The unrestricted trace W(ν) ∩ D_{x_ν} is **not** decided then (referee). Y(ν) contains ht-images of vertices
    such as w_μ, μ ∈ B_{m+1}, with ρ̄(w_μ, α) ∈ [ω_{m+1}, ω_{m+2}). Those are fixed long after stage ν.
  - So a reply task (m, k, β, s) with s ∈ ω1^{W_x(ν)} can be stated at stage ν, modulo the SKETCH.
  - One more catch: W_x(ν) depends on the arm x, which the task itself chooses. A task stated before x is known
    can only use the part coming from vertices < w_ν. Through the copy part, the arm's window can also meet
    coordinates of vertices in (w_ν, x_ν), where the top's reply has to be guessed as well.
  - There are ℵ_{m+1} values of s.
  - Their colour sets cannot be stabilised before the fusion, because W(ν) is not known then.
  - The top witnesses its own value s_α(ν) in every cone above w_ν, but only with min C_{χ(i)} > g(i) for the
    fixed g. That is not the large-min-C cofinality SCP_ω (e) needs (HEURISTIC, my reading of why LABEL stabilises
    at all).
- So for these rows the gap is one guessing-plus-liveness statement. A ◇_{ω_{m+1}}(S)-sequence in L[K] guesses the
  top's branch ⟨u_α↾W(ν)⟩ on a stationary set. What is missing is that the guessed colour is live at the guessing
  stage (HOPE).
- *Where an Opponent would attack [HEURISTIC].* Anti-tags remove only the new layers. The old layers E(ν) and Ē(ν)
  are shared by ℵ_{m+1} arms, whose τ-values are fixed by their witnesses, so no value chosen at the top avoids all
  of them.
  - Old-layer window points are of two kinds.
    - *Coherent* points: ψ_x(c) = ψ_α(c), or e_x(ξ) = e_α(ξ). There the agreement is inherited from A.
    - *Accidental* points: x and α read c through different ρ-data, and the values merely coincide.
  - An Opponent whose replies u_a(c, ξ) read countable-valued functions of (ρ(c, a), otp) can try to separate the
    arms at accidental points.
  - So a closing argument must make the old-layer agreements coherent, or cover the replies there.
  - The nested target above is the second option. The first would be a new design requirement on Theorem-B-type
    copying. It cannot be met by a single tag function f: η → ω: at one old-layer point the top would have to
    avoid ℵ_{m+1} values f(ψ_{x_ν}(c)).
  - This is the candidate form of an Opponent reversal for these rows. I have no argument either way.

## P9. Referee record

**Round 1, 1 Jan 2027, about 13:58–14:07 CET** (blind referee, Claude Opus 5.5, read-only, no web, no code; given
only the file paths and the item list). Verdicts, with the fixes now applied above:
- **P1: CORRECT.** Cosmetic fixes: υ reads 𝔖-histories (Row's moves and labels) and no replies; σ is extended
  arbitrarily after the 𝔊-play stops; "at a or earlier" covers an earlier 𝔊-match. Applied.
- **P1′: CORRECT WITH FIXES.** (iii) now reads "no faulty Row move at any step ≤ a". Sufficiency uses only that both
  players cannot have winning strategies in 𝔖^υ. Applied.
- **P2: CORRECT.** Fix: in (c) ⇒ (b), run P3's construction along the one fixed play. Applied.
- **P3, P3′, P3″, Q2, Q3: CORRECT.** Fix in Q3: π leaves η values outside its range. Applied.
- **Q1: CORRECT WITH FIXES; as first stated (with R_υ and "whatever the earlier replies") it was FALSE.** The
  counterexample is quoted under Q1. Q1 now has a υ-free first part and a υ-part that assumes the earlier replies
  have the form ⟨υ_b, d_b⟩. "Private points" is reworded. Applied.
- **Q3 consequence: the logic is valid, but the reading is stronger than FABLE9's text.** Relabelled "PROVED for the
  labelling-independent reading only". P0 is qualified, and FABLE9's own reading (W_n and T_k may depend on ċ) is
  stated. Applied.
- **Q4: count CORRECT** (fix: T ∪ F ⊆ D_x for the arms; applied). **Bounds CORRECT**, the lower bound relative to
  LABEL 4.4 and for m ≥ 1 only (applied). The unlabelled "necessary for one-level B1" sentence was at most SKETCH. It
  is replaced by the coding defence (new, PROVED, sent to round 2).
- **Further.** "Opponent wins 𝔊 does not give Opponent wins 𝔖^0" had no witness; it now reads "is not known to
  give". [R] §3B.3's sentence is corrected rather than reinterpreted. The GUESS §0 parenthesis is fine as a fixed-υ
  statement.

**Round 2, about 14:10–14:14 CET** (same referee; revised Q1, coding defence, check of the round-1 fixes). All
round-1 fixes were confirmed applied.
- **Q1 (revised): CORRECT WITH FIXES.** "At every step where Row wins" is false against an Opponent who answers
  badly. It now reads "at every step a where every answer with label k is matched", here and in P0. Applied.
- **Q4 bounds (m ≥ 1): CORRECT.** The lower bound holds relative to LABEL 4.4; the upper bound is unconditional.
- **Coding defence: CORRECT WITH FIXES.** The fixes: e = ι∘h(ℓ) with ι injective; ℓ ≥ 1; "fails at ℓ+1"; Opponent
  knows which H-vertex is played at each step; the scope is one T fixed in advance, not a map α ↦ T_α. PROVED is fair
  for that scope. Applied.
- **Q3 consequence: cosmetic fixes** ("Under the labelling-independent reading:"; T_{k′(x)}). Applied.
- Observation Q5.1 was not refereed; its only PROVED part is a one-line LIT-ρ (b) inclusion.

**Round 3, about 14:12–14:16 CET** (same referee; Lemma Q6, the Q5.1 inclusion, and two SKETCH bullets).
- **Lemma Q6: CORRECT.** Fixes: state the symmetric half (J¹'s CT ⇒ windows CT), which is the real reason the first
  coordinates must concentrate; note that the converse fails; note that an empty window is already a Row win; read
  "a property of Φ alone" as "of Φ on the arms, which depend on ċ". Applied.
- **Q5.1 inclusion: CORRECT.**
- **"Finer split": SKETCH fair.** The formula for ρ(x_ν, α) needs SINGULAR 5.3's η_{x_ν α} = w_ν, which is not
  checked. Content fix: a fixed small set for the ξ's is sufficient for Q2, not necessary; Row must avoid
  ξ's held by only countably many arms. Applied.
- **"Where the agreements live": SKETCH fair but incomplete.** Added, for j ≥ m+2, the copy part and the one
  undetermined point at ζ = h_x(j−1). Applied.

**Round 4, about 14:20–14:25 CET** (same referee; Remark Q4.1).
- **Implication "special <_{m+1} ⇒ (Q-lev) fails, and the coding defence runs with ι∘f": CORRECT.** The defence's
  standing assumptions (T fixed in advance, Opponent knows the H-vertex, f in the model) still apply.
- **"Level ≤ m+1 pairs = <_{m+1}-comparable pairs": CORRECT**, from the definitions alone. Claim 4.0 (i) is needed
  only to call <_{m+1} a tree order.
- **SKETCH bullets: CORRECT WITH FIXES.**
  - The branch bullet is trivial and was relabelled PROVED; its converse fails.
  - The coherence remark is in fact an equivalence (special ⟺ coherent injections e_v). The ρ̄-injections can never
    cohere exactly, since e_u(u) = 0 < ρ̄(u, v) = e_v(u).
  - "Cheapest route to (Q-lev)" was reworded to "to refuting (Q-lev)". Non-specialness would not prove it.
  - All applied.

**Round 5, about 14:41–14:47 CET** (same referee; §F). No PROVED item of §F fails.
- **F1 logic: CORRECT.** Lemma 8.3 already covers 𝔊^{T,W}, and P1 is not needed for fixed rows. "Does not reach
  the CT Opponent" is reworded to "does not by itself address". Applied.
- **F2 (a)–(e) and the layer decompositions: CORRECT.**
- **Lemma F3: CORRECT.** The wording of the induction step is fixed. Applied.
- **F4 (i) "agreements only shrink": CORRECT WITH FIXES.** State the global decoder f (old value = f(new value)),
  which needs a pairing with ⟨a, b⟩ ≥ a. Block-wise decoders would not do, because J¹ compares different
  coordinates. Applied.
- **F4 (ii) disjointness on C_m: CORRECT.** The "Top" step now restricts to arms at C_m-stages. Applied.
- **F5 folding: CORRECT.** [G] 8.6 alone suffices. The coding defence is covered only once it is completed to a
  tag-determined reply off T. Applied.
- **SKETCH items: fair.** The fixes are all applied:
  - (W) count; (Stat) must leave stages for the other tasks; (Sp)'s club needs only the final condition.
  - The F4 conclusion needs Lemma 2.1's proof for 𝔖_{CT}, which goes through because the CT condition is a
    statement about H(λ).
  - The F5 diagnosis is fair as HEURISTIC/HOPE, except that "W(ν) ∩ D_{x_ν} decided by p_{ν+1}" was false as stated.
    It is now restricted to W_x(ν) (vertices ≤ x_ν), with the dependence on x noted.
