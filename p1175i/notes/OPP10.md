# OPP10: adversary of the composed theorem (GUESS 8.26.1D = §9 Theorem 9.11, and Cor 8.26.1G)

*Phase 10, 1 Jan 2027, from 19:02 CET. Labels: PROVED (complete argument, self-checked, blind referee in §R), SKETCH,
HOPE. Sources read, none edited: GUESS §§8.9, 8.15, 8.19B, 8.24A–G, 8.25F–G, 8.26.1, §9 (in its 19:15 state, lines
3770–4409); REPLY 3E.11A–F, 3F; FREE F.3, F.8, §8; [G5] = ../../p1175g/README.md Def 2.1, Thm 8.1, Cor 8.2; README =
../../p1175h/README.md Def 3.3, Lemmas 2.7–2.8, 3.4, 7.5, 7.10, Thm 7.11, §9; IDEAS-FABLE16 G5; BOUND.md
(read to avoid duplication; its closing (B) and truncation transfer are not re-done here). Independent of Referee 15.*

## 0. Verdict

**HOLDS WITH FIXES.** No step of Theorem 8.26.1D / 9.11 fails. The fixes are four citation or wording points
(§3, F1–F4) and one wrong order of transfer in the recorded sketch of closing (A) (F5). None is a mathematical gap
in the theorem itself.
- (2) **The conclusion is exactly what [G5] consumes.** [G5] Cor 8.2's hypothesis holds verbatim in V := V*
  (Proposition 10.1). So [G5] Theorem 8.1 applies over V* itself, or over any λ-strategically closed extension of V*
  (README Lemma 2.8). In README's own design (slot P^η × R^η) no Row strategy is delivered in README's W_η⁺, because
  the rows read τ. What is delivered there is "no Opponent w.s." (Proposition 10.2). That is README's LH^0(ℵ_ω), and
  its consumer is README Theorem 7.11, not [G5] Theorem 8.1.
- (1) **The input list is complete up to F1–F3.** No hidden hypothesis was found. The conventions agree throughout
  (§3 table). The three items named as possibly SKETCH are settled as follows:
  - 8.26D bookkeeping: 9.9D = [RE] 3F.2's fix, refereed (G). Not SKETCH.
  - G5 closing: (B) is BOUND.md B.6 (p1175adg, referee pending). (A) is Proposition 10.2 here.
  - README Cor 9.3's transfer: BOUND.md B.4–B.5 (not re-checked here).
- **New, PROVED (refereed, §R): closing (A).** Opponent has no winning strategy in 𝔊^{T,W}_{ℵ_ω} in README's own
  W_η⁺. The proof splits R^{η,τ} as R^η × T and runs FREE F.8 (b)'s order, rise then descend. [F16] G5 (A) and
  8.26.1F (A) instead sketch "descend, then rise by 8.19B". 8.19B does not justify that order (8.19B (c)).

## 1. What [G5] consumes, clause by clause

**Proposition 10.1 (the [G5] interface) [PROVED modulo Theorem 9.11's items as cited; a verification; round 16: HOLDS].** Let
η = ℵ_ω, λ = ℵ_{ω+1} and V* = W_η[P^η × R^{η,τ}]. Each hypothesis of [G5] Theorem 8.1, in the fixed-row form of
[G5] Cor 8.2, holds in V := V* with Row's moves (z^fin, T^M, 𝒲):
- (H0) *V ⊨ ZFC + GCH, cf η = ω, λ = η⁺.* W_η ⊨ ZFC + GCH (README Lemma 3.4; BOUND (W1) in the truncation).
  P^η × R^{η,τ} is (η+1)-strategically closed of size λ (Lemma 9.1), so it preserves cardinals, cofinalities and GCH.
- (H1) *Rows z_a: D_a → ω, D_a = a × η, in V.* These are 9.4C, with ω-valued 5-tuple codes. They are decided by every
  p with γ_p ≥ a and a ∈ dom p^R (9.4D), so ⟨z^fin_a : a < λ⟩ ∈ V*. Also z^fin_0 = ∅.
- (H2) *Targets T_a ⊆ a.* T^M_a ⊆ T^H_a ⊆ a (9.4E).
- (H3) *Commitments 𝒲_a ⊆ [D_a]^{<η} with |𝒲_a| ≤ η.* These are 8.9 (a), from [U] Prop 9.1. They read no row value.
- (H4) *Every targeted dangerous (b, a) has J_ba ⊆ W for some W ∈ 𝒲_b.* 8.9 (a) covers **every H-edge**, dangerous
  or not. So the following possible mismatch does not arise: a pair that is dangerous for z^fin but not for the base
  rows. Chain of facts:
  - J^fin_ba ⊆ J^base_ba (9.5 (a): the decoders strip the tags; base copy values are 2·R + 1, 9.4A);
  - J^base_ba ⊆ W for some W ∈ 𝒲_b (8.24B (iii): 8.9 (a)'s proof reads no E-datum);
  - T^M ⊆ T^H.

  8.9 (a) is proved in L[K][G_P × G_R]. Its W_η reading is 8.15 (c): the row lemmas use only □ from P^η and
  hypothesis (A) for H, from LIT-LHR (Referee 5). See F2.
- (H5) *Every assignment a ↦ (k_a < η, u_a: D_a → ω_1) in V has a targeted match.* 9.11 (1)–(7) cover this:
  - an arbitrary name pair (k̇, u̇) is treated by density;
  - k_a ∈ η is arbitrary, and n(κ) ∈ [3, ω) is defined for every κ < η;
  - u_a is ω_1-valued, and the fold and pattern counts allow ω_1 + 1 values (8.25G (e));
  - the window in steps (5)–(6) is the window of the rows actually played, J_{xα} := the z^fin-window (9.4C notation);
  - the pair is targeted (x ∈ T^M_α, from 9.10B) and dangerous (|J_{xα}| ≤ ℵ_m, 9.5 (b)).
- (H6) *The play rule.* The play stops at the first faulty move or the first targeted match. With fixed moves and
  (H4), a play is an assignment, and its least targeted match is a Row win ([G5] Cor 8.2; GUESS 9.2).

So [G5] Cor 8.2 holds verbatim in V*.

*Consequences for the consumer.*
- (C1) [G5] Theorem 8.1 with V := V* gives P_Λ ∈ V* and, in V*[F], a triangle-free G on λ with χ(G) = λ and no
  subgraph of chromatic number exactly ℵ_1. This uses no X-slot closing. It says nothing about the cardinals above λ.
- (C2) In any design in which the model before P_Λ^η is V*[G_S] with S λ-strategically closed in V*, README
  Lemma 2.8 gives the Row strategy there, and [G5] 8.1 applies. This is BOUND.md B.7's route, with
  X_λ = P^η × R^{η,τ}.
- (C3) In README's design (X_λ = P^η × R^η), the rows are not in README's W_η⁺, since τ is not there. Only
  Proposition 10.2's "no Opponent w.s." is delivered, and it is consumed by README Theorem 7.11 (LH^0, Remark 9.2′).
  This uses [G5] §§4–7 and [COF] 2.1, 2.3, not [G5] 8.1.

## 2. Closing (A): README's own slot

**Lemma 10.2A (R^{η,τ} splits) [PROVED; round 16: HOLDS].** Work in W_η. Let T be the poset of functions t with dom t ∈ [λ]^{≤η} and
t(v) = (τ′_v, τ_v), where τ′_v: v → ω and τ_v: ⋃_{j≥2} {j} × ω_j → ω, ordered by extension. Define
e: R^{η,τ} → R^η × T by e(s) = (s_π, s_τ), where s_π(v) is the π-component of s(v), s_τ(v) = (τ′_v, τ_v), and
dom s_π = dom s_τ = dom s. Then:
- e is an order isomorphism onto its range, and it preserves incompatibility;
- its range is dense;
- T is < λ-closed in W_η, and |T| = λ.

*Proof.* R^η is README §3.3's: conditions are functions with domain in [λ]^{≤η} and entries ⟨π_m(v)⟩_{m∈J*} with
π_m(v) < ω_{m+1}, ordered by extension. R^{η,τ} has entries (⟨π_m(v)⟩, τ′_v, τ_v) with the same J* = [2, ω)
([RE] 3E.11A).
- s′ ⊇ s iff s′_π ⊇ s_π and s′_τ ⊇ s_τ, because the domains are equal.
- s ∪ s′ is a function iff both s_π ∪ s′_π and s_τ ∪ s′_τ are.
- *Density.* Given (a, b) ∈ R^η × T, let D = dom a ∪ dom b, a set of size ≤ η. Extend a and b to D by constant
  values (π_m = 0, τ′ = 0, τ = 0). The combined function s is a condition with e(s) ≤ (a, b).
- *T.* A union of < λ conditions in a chain is a function on ≤ η vertices. There are 2^η = λ entries, so
  |T| = λ^η = λ (GCH). ∎

**Proposition 10.2 (closing (A)) [PROVED modulo Theorem 9.11, README Lemma 2.8, GUESS Lemma 2.1, README §3.3's
λ-strategic closure of S = C(λ) ∗ A(λ) over W_η[X_λ], and Lemma 7.5 (b). The last two sentences (the killer and its
survival) are also modulo README Theorem 7.11 (itself modulo [G5] §§4–7 and [COF] 2.1, 2.3), Lemma 3.4, (SC1) and
Lemma 2.7. Referee round 16: HOLDS WITH FIX, label fix applied].** Let η = ℵ_ω and let README's
W_η⁺ = W_η[G_P × G_R][G_S], with X_λ = P^η × R^η (README Def 3.3). Then Opponent has no winning strategy in
𝔊^{T,W}_η in README's W_η⁺. So LH^0(ℵ_ω) holds in README's 𝔻4. README Theorem 7.11 in W_η⁺ gives a killer of
ℵ_{ω+1} after P_Λ^η. By README Lemma 2.7 it survives to the final model.

*Proof.* Put M := W_η[G_P × G_R].
- (1) *T in W_η⁺.* M adds no sequences of ordinals of length ≤ η over W_η, because P^η × R^η is
  (η+1)-strategically closed (Lemma 7.5 (b)). W_η⁺ adds none of length < λ over M, because S is λ-strategically
  closed in M. So every sequence of length < λ of elements of W_η that lies in W_η⁺ lies in W_η. Hence T is still
  < λ-closed in W_η⁺, and forcing with it adds no sequences of ordinals of length < λ.
- (2) *Genericity.* Let G_T be T-generic over W_η⁺. S and T lie in M, so by the product lemma:
  - G_S × G_T is S × T-generic over M;
  - G_T is T-generic over M;
  - G_S is S-generic over M[G_T].

  G_R is R^η-generic over W_η[G_P], and G_T is T-generic over M = W_η[G_P][G_R]. So G_R × G_T is R^η × T-generic
  over W_η[G_P].

  R^{η,τ}, R^η and T are the same posets in W_η[G_P], since P^η adds no η-sequences. So by Lemma 10.2A,
  G′ := e⁻¹[G_R × G_T] is R^{η,τ}-generic over W_η[G_P], with W_η[G_P][G′] = M[G_T]. Hence G_P × G′ is
  P^η × R^{η,τ}-generic over W_η, and V* := W_η[G_P × G′] = M[G_T] is a model of Theorem 9.11. Its free values π_m
  are G_R's.
- (3) *Row wins in V*.* This is Theorem 9.11, which is a forcing statement over W_η valid for every generic.
- (4) *S in V*.* II's strategy for S lies in M. A partial play of length < λ in V* = M[G_T] lies in M, because T is
  < λ-closed in M, by (1)'s argument applied to M (M adds no sequences of length ≤ η over W_η). So II's strategy
  still answers it, and S is λ-strategically closed in V*.
- (5) *Rise.* By (2), G_S is S-generic over V*. By README Lemma 2.8, Row's fixed moves still win in
  V*[G_S] = M[G_T][G_S] = M[G_S][G_T] = W_η⁺[G_T]. So Opponent has no winning strategy there.
- (6) *Descend.* By (1), W_η⁺ ⊆ W_η⁺[G_T] adds no sequences of ordinals of length < λ. If σ ∈ W_η⁺ were a winning
  Opponent strategy in W_η⁺, it would still be winning in W_η⁺[G_T], by GUESS Lemma 2.1. That contradicts (5).
- (7) *The killer.* W_η⁺ ⊨ ZFC + GCH (README Lemma 3.4), and P_Λ^η is forced over it. README Theorem 7.11
  (I1: "Opponent has no w.s." suffices) gives a killer of λ after P_Λ^η. The later levels add no subset of λ, so it
  survives by README Lemma 2.7 ([LIT-CF] for the class tail). ∎

*Scope.* This settles closing (A) at ℵ_ω in README's 𝔻4, with no design change. It does not give README Theorem 9.2
or Remark 9.2′, which need LH^0 at every singular. BOUND.md's Theorem B takes closing (B) and does not need this.
With closing (A) in its place, the bounded theorem would need README Theorem 7.11 (modulo [G5] §§4–7, [COF] 2.1,
2.3), and Proposition 10.2 read in the truncation. I did not do the truncation reading.

**Remark 10.3 (the recorded order of (A) is not justified) [a citation point, from GUESS 8.19B (c); round 16:
HOLDS, with "invalid" weakened to "not justified"].**
- [F16] G5 (A) sketches two steps:
  - "no Opponent w.s." in W_η[P × R^{η,τ}] descends to W_η[P × R^η] ([FR] F.3 (c)). This step is fine, by 10.2A
    and Lemma 2.1 (referee);
  - it then "rises to W_η⁺ by 8.19B".
- The second step is not justified by 8.19B. 8.19B (a) and (b) lift Row wins. 8.19B (c) says that a σ-dependent
  argument does not transfer upward, because W_η⁺ has new Opponent strategies. This blocks the derivation. It does
  not refute the conclusion, which Proposition 10.2 proves another way.
- 8.26.1F (A)'s first sentence ("'No Opponent w.s. in W_η[P^η]' and 8.19B give LH^0 in the W_η⁺ built over P^η")
  reads the same way. Its conclusion is still right, because 9.12 (b) derives it correctly from FREE F.8 (b): a Row
  win in V*, then rise by Lemma 5.2, then descent.
- The correct order is always "rise a Row win, then descend". For README's slot this is exactly Proposition 10.2,
  and its splitting 10.2A is what makes the product identity V*[G_S] = W_η⁺[G_T] available.

## 3. Is the input list complete? Conventions and hidden hypotheses

| Point | Finding |
|---|---|
| Model | W_η is the model just before X_{η⁺}. It does not depend on the slot (README Def 3.3). V* = W_η[P^η × R^{η,τ}] everywhere in 9.1–9.11. W_η⁺ appears only in 9.12 and 9.13, and there it is named with its slot. Consistent. |
| Label | k̇ alone (9.6, 9.8E, 9.9C, 9.10B, 9.11). The fold and pattern are separate names, (M4). The ℓ-label of 8.24H is not used. Consistent. |
| Star level | n(κ) = max(3, n_0 + 1) ≥ 3, so κ < ω_{m−1}. 9.8B (In1) needs m − 1 ≥ 2. 3E.11D and 8.24A–G need m ≥ 2. T^M needs m ≥ 2. Consistent. |
| Task format | 9.9C's pattern tasks carry β ∈ N(θ*) ∩ θ* ∩ C_m and k ∈ V_{t*_m}(β, J_{βθ*}, p̄, f). This is exactly what 9.10C produces from 9.8G. Entries are ordinals < ω_{m+1}, so the tasks lie in M′^{(m+1)}. Consistent. |
| Fusion | □-guided limits (9.8C) are used only in the set-up system 9.8F, and no lower bound of it is needed. The fusion's limits keep C_{w_ν} = {w_ξ : ξ < ν} (9.9E). That is what 3E.11D / 9.10D needs for w_ν ⊴ α. Every task is at a limit stage (9.9D). Consistent. |
| G5 game | 9.2 is [G5] Def 2.1 (c) verbatim, and Prop 10.1 checks every clause. |
| (IK^κ) order | α ∉ dom s (the invariant). τ_α is fixed in r, and r′ ≤ r decides κ, f*, p* after it. The arm data are forced by p_{ν+1} ≥ r, so they do not depend on τ_α. Consistent. |
| Hidden hypotheses | Only F1–F3 below. I found no other use of the ground beyond BOUND.md's (W1)–(W7). |

**Fixes.**
- **F1** (8.26.1D's input list). The [G5] consumer needs V* ⊨ ZFC + GCH, not only W_η ⊨ GCH. §9 has it (Lemma 9.1,
  9.14 row 2). 8.26.1D's list already contains [RE] 3E.11A–D, which includes 3E.11B (a), and its step (2) cites
  3E.11B. What is missing is only an explicit line "V* ⊨ ZFC + GCH (Lemma 9.1)". Add that line (wording per round 16).
- **F2** (9.14, row "Commitments, no faults"). Referee 4 checked 8.9 (a) in L[K][G_P × G_R]. The reading in W_η is
  GUESS 8.15 (c), by Referee 5: the row lemmas use only □ from P^η and hypothesis (A) via LIT-LHR. Cite it. (BOUND.md's
  (W3) covers the same ground.)
- **F3** (9.3, parenthesis "and after λ-strategically closed forcing"). P^η × R^{η,τ} is only
  (η+1)-strategically closed. The right reason that (M1)–(M4) hold in V* is that it adds no sequences of length ≤ η
  (Lemma 9.1). In any case (M2) is used only in W_η, at the set-up.
- **F4** (9.0 and 9.12 (b); a clarity suggestion, not a correction). "The model W_η⁺ built with X_{η⁺} = P^η" is
  not README's W_η⁺. 9.0 and 9.12 (b) already name that design. Optionally, cite Proposition 10.2 for README's own
  W_η⁺.
- **F5** (8.26.1F (A); [F16] G5 (A)). Replace "descend, then rise by 8.19B" with Proposition 10.2's
  "rise, then descend" (Remark 10.3).

**What I tried that did not break it.**
- A pair that is dangerous for z^fin but not for the base rows, which might escape the commitments: excluded, since
  8.9 (a) covers every H-edge (H4).
- An Opponent who reads τ_α in u̇: P_α is decided after τ_α. The top witnesses ((κ, f*), p*) ∈ 𝒜(θ*) whatever p* is
  (9.10C, first bullet), so every value of p* is covered.
- Row 0 ([G5] Remark 2.2): if 0 ∈ T^M_a, then J_{0a} = ∅ and 𝒲_0 must be non-empty. 8.9 (a) states the cover for
  every H-edge b < a, b = 0 included, so this is part of (H4). A targeted pair (0, a) with equal labels is then a
  trivial match, which only helps Row.
- The descent 9.12 (a): a position of length < λ is coded by a set of ≤ η ordinals, so it lies in W_η[P^η]
  (GUESS Lemma 2.1's proof). It holds.

## 4. Cor 8.26.1G (the bound ℵ_{ω·2})

Its two SKETCH inputs are BOUND.md's (B.4–B.6), and I do not duplicate them. On the interface, BOUND.md Theorem B.7
consumes [G5] 8.1 in W_η⁺ = V*[G_{C ∗ A}] through README Lemma 2.8. This matches (C2): the hypotheses of B.7 steps
1–3 are Prop 10.1 (H0)–(H6) plus Lemma 2.8. One point for its referee: B.7 needs (H0) in W_η⁺ of 𝔻^b, which is
BOUND B.1. It is listed there.

## R. Referee record

**Round 16** (blind referee a4b8d7fb9582b0387, Claude Opus 5.5, read-only, no web; report received about 19:25 CET). Nothing FAILS; the fixes are labels and wording only.
- Lemma 10.2A: HOLDS. The embedding is dense and compatibility-preserving; padding with 0 gives density; |T| = λ and < λ-closure hold.
- Proposition 10.2: HOLDS WITH FIX. Steps (2), (4), (5) and (6) were checked, and the argument is README 7.10 (b′) / FREE F.8 (b) with T for R. Fixes applied: the label now also lists Theorem 7.11 (with [G5] §§4–7, [COF] 2.1, 2.3), Lemma 3.4, (SC1) and Lemma 2.7 for the killer; step (4) now cites (1)'s argument applied to M.
- Remark 10.3: HOLDS. Fix applied: "invalid" now reads "not justified", since 8.19B (c) blocks the derivation but does not refute its conclusion; it is relabelled as a citation point. G5 (A)'s first step (the descent) is valid.
- Proposition 10.1: HOLDS, including (H4) and row 0.
- F1: HOLDS WITH FIX, reworded to ask only for an explicit line "V* ⊨ ZFC + GCH (Lemma 9.1)". F2, F3 and F5: HOLD. F4: HOLDS, relabelled as optional.

Final verdict after round 16: **HOLDS WITH FIXES** (F1–F5, none mathematical). Closing (A) is PROVED (Prop 10.2).

