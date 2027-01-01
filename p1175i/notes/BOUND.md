# BOUND.md: the bounded theorem at ℵ_{ω·2} (p1175adg, Phases 5–8)

*Written 1 Jan 2027, from 18:56 CET (see STATUS.md P5.x). Labels: **PROVED** (complete argument, self-checked, blind
referee in §8), **SKETCH**, **HOPE**. I read the sources listed below and edited none of them.*

**Sources.**
- [H] = ../../p1175h/README.md, with §§2.5, 2.7, 3, 4.3–4.12, 7.1 (Lemma 7.5), 9.
- [T] = ../../p1175h/notes/TOWER.md, with Setting 4.0, Lemma 4.1, Theorem 4.3, Lemma 5.1, Corollary 5.4.
- [G] = GUESS.md, with §8.15 and §8.26.1 (Theorem 8.26.1D, 8.26.1F, Corollary 8.26.1G).
- [RE] = REPLY.md, with 3E.3 and 3E.11A–B.
- [EH] = EHFULL.md, with §§1, 2, 2A.
- [FR] = ../../p1175h/notes/FREE.md, with good grounds, F.3, F.7 and F.8.
- [F16] = IDEAS-FABLE16.md, with G5 and N1.
- [ADG] = ADG.md (this folder), with §13.

## 0. Result

*Later results in this file (Phases 7–8).*
- **Theorem B′** (§10, the bound ℵ_{ω_1}): PROVED modulo its listed inputs, with no open input since [RE] 3J.1–3J.2
  (referee K; §10.7). In L^{𝔻4↾ℵ_{ω_1}} no cardinal ≤ ℵ_{ω_1} is a witness for ℵ_1.
- **Theorem C** (§11, the conditional full assembly in (L⁻)^{𝔻4}): PROVED modulo its hypothesis at the singulars of
  uncountable cofinality and the inputs listed in 11.4; what remains is listed in 11.5.

**Theorem B (the bounded theorem).** Let 𝔻^b be the truncation 𝔻4↾ℵ_{ω·2}, with the X-slot at ℵ_{ω+1} changed to
P^{ℵ_ω} × R^{ℵ_ω,τ} (closing (B) of [G] 8.26.1F). It is defined in Definition B.0, and it is a set forcing in L. Let
V^b = L^{𝔻^b}. Then:
- (i) V^b and every intermediate model satisfy ZFC + GCH and have the cardinals and cofinalities of L.
- (ii) In W_{ℵ_ω}[X_{ℵ_{ω+1}}] of 𝔻^b, Row wins 𝔊^{T,W}_{ℵ_ω} with fixed moves. This is README's (RL) at ℵ_ω, in the
  slot of closing (B).
- (iii) Every successor cardinal μ with ℵ_2 ≤ μ < ℵ_{ω·2} has a killer in V^b. In particular ℵ_{ω+1} has one.
- (iv) No cardinal μ ≤ ℵ_{ω·2} is a witness for ℵ_1 in V^b.

**Label: PROVED modulo the inputs listed in §9.5 (Phase 6).** These are:
- Theorem 8.26.1D (= [G] Theorem 9.11) with its inputs, as proved;
- the literature list (L) of [H] §2.5 without [LIT-CF];
- the refereed working-note results behind [H] Theorem A (i)–(ii).

*Phase 6.* Phase 5 also had **(Red)** as an input: the claim that 8.26.1D's proof uses W_η only through the facts
(W1)–(W7) of §4, which had been checked only at the level of citations. It is now Proposition B.9 (§9), a line-by-line
verification of [G] §§9.1–9.11 and of every lemma in its dependency chain. No fact beyond (W1)–(W7) is used, so no
(W8) is needed, and several of the facts are used in weaker forms. So no citation-level input remains. §§0–8 are kept
as written in Phase 5, and §9.4 lists what changes in them.

BOUND's own arguments use no class forcing and no [COF 2.1–2.3] item. The [LIT-CF]-dependent clauses of the cited
notes are replaced by B.1 and B.4 (§7, I′). Of the two SKETCH steps of [G] 8.26.1G:
- closing (B) is closed here (§5);
- the transfer of the inputs to the truncation was reduced to (Red) in Phase 5 (§4), and (Red) is proved in Phase 6
  (Proposition B.9, §9).

Closing (A) is [OPP10] Prop 10.2, and its truncation reading is Remark B.6′.

What is new here, compared with [H] Cor 9.3, [T] Cor 5.4 and [G] 8.26.1G:
1. The cardinal arithmetic of the truncation at the bound ℵ_{ω·2}, written out (Lemma B.1).
2. The scheduling facts in the truncation, each with its one-line reason (Lemma B.2).
3. **The interface (W1)–(W7)** (§4). These are the facts about W_η that 8.26.1D's inputs cite. They are read off
   its input list and the design citations found by the grep of §4, whose scope is stated there. Lemma B.4 shows
   that each fact holds in 𝔻^b. So Theorem 8.26.1D holds in 𝔻^b (Corollary B.5), in Phase 5 modulo (Red), and since
   Phase 6 by Proposition B.9.
4. Closing (B) checked against [H] Theorem A (i)–(ii) and the scheduling (Proposition B.6).
5. The [COF 2.1–2.3] cases of [H] Cor 4.12 are vacuous below ℵ_{ω·2} (Proposition B.3).
6. Lemma 9.0 in bounded form, including the limit step at ℵ_ω and ℵ_{ω·2} (Lemma B.8).

## 1. The design

Below ℵ_{ω·2}:
- The successor cardinals ≥ ℵ_1 are σ_k = ℵ_{k+1} (k < ω) and σ_{ω+n} = ℵ_{ω+n+1} (n < ω). Their order type is ω·2,
  and σ_k⁺ = σ_{k+1} for every k < ω·2. Write σ_k = ν_k⁺.
- ℵ_ω is the only singular cardinal below ℵ_{ω·2}, since ω is the only limit ordinal below ω·2. ℵ_{ω·2} is singular
  of cofinality ω.
- There are no fixed points ℵ_δ = δ below ℵ_{ω·2}, and no inaccessibles.
- Put η = ℵ_ω and λ = ℵ_{ω+1} = σ_ω.

**Definition B.0 (𝔻^b).** Work in L.
- **𝒬^b** is the full-support iteration ⟨Q(σ_k) : k < ω·2⟩ of [H] Definition 4.2's graph orders. Each Q(σ) is
  computed in the current model, and its graph H_σ lies on σ⁺.
- **𝕃^b** is the full-support iteration over L[𝒬^b] of the levels ⟨F_{σ_k} : k < ω·2⟩, where
  F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν) for σ = ν⁺, each factor computed in the current model.
  - X_σ is trivial for σ ≠ λ. For σ = λ it is **X_λ := P^η × R^{η,τ}**, computed in W_η: P^η is the □_η-forcing
    ([H] §2.3), and R^{η,τ} is [RE] Definition 3E.11A's R^η with anti-tag entries.
  - C(σ) is [F]'s C-adder on σ for σ ≥ ℵ_2, and trivial at ℵ_1.
  - A(σ) is [Elc26]'s matrix × ♦ forcing on H_σ ([H] Def 4.5).
  - Build(ν) is B(ν) ([H] Theorem 4.9) for ν regular uncountable. At ν = ℵ_ω it is P_Λ^{ℵ_ω} ([G5] Def 2.5, the
    case cf ω). At ν = ℵ_0 it is trivial.
- **𝔻^b := 𝒬^b ∗ 𝕃^b.** Both iterations have length ω·2, and every iterand is a set in its model. So 𝔻^b ∈ L is a
  set forcing.
- *Models.*
  - M^Q_k and M_k are the models after the first k factors of 𝒬^b, resp. of 𝕃^b (M_0 = L[G_{𝒬^b}]).
  - W_η := M_ω, the model just before X_λ.
  - V* := W_η[X_λ].
  - W_η⁺ := V*[C(λ)][A(λ)], the model just before P_Λ^η.
  - V^b := M_{ω·2}.

*Comparison with 𝔻4.* 𝔻^b is [H] Cor 9.3's truncation with φ_0 replaced by ℵ_{ω·2}, and with README's slot
X_λ = P^η × R^η replaced by P^η × R^{η,τ}. Truncation removes two things from 𝔻4. The first is the Q(σ) with
σ ≥ ℵ_{ω·2}, which in 𝔻4 sit between 𝒬^b and the levels. The second is all levels σ ≥ ℵ_{ω·2}.

*L versus L⁻.* If L has an inaccessible κ_0, then 𝔻^b ∈ L_{κ_0} and P(𝔻^b)^L ⊆ L_{κ_0}. So generic over L and generic
over L⁻ = L_{κ_0} mean the same, and the models agree below κ_0. Everything below is over L.

## 2. Profiles, arithmetic and scheduling

**The profiles used.** Each holds over a ZFC + GCH model, the model in which the piece is computed.
- (P-Q) Q(σ) is σ⁺-strategically closed and has size σ⁺ ([H] Lemma 4.3, E-R1).
- (P-X) P^η × R^{η,τ} is (η+1)-strategically closed and of size λ, and its R-factor is < λ-closed. This is [H]
  Lemma 7.5 (b) (F-R1) with [RE] 3E.11B (a) (referee F: "Lemma 8.8.0 (a)–(d) verbatim"; |R^{η,τ}| = λ^η = λ under
  GCH).
- (P-C) C(σ) is σ-strategically closed, of size σ ([F] Lemma 6.1; [H] §2.3).
- (P-A) A(σ) is < σ-closed and σ-centred, so σ⁺-Knaster, of size σ⁺. This is [H] Lemma 4.7 with θ = σ (E-R1), valid
  for every regular uncountable σ, including ℵ_1 and λ. [H] Prop 4.11.2 states it only for σ = ν⁺ with ν regular.
- (P-B) B(ν) is σ-strategically closed and σ⁺-Knaster, of size σ⁺ ([H] Prop 4.11.2). P_Λ^{ℵ_ω} is λ-strategically
  closed with arbitrary moves, λ⁺-Knaster ([G5] Lemma 4.3 in the form of [H] Lemma 4.3 (a) and Cor 4.11.1; [H]
  §3.3), and of size ≤ λ⁺ ([U]/[G5] Theorem 8.1: "of size ≤ λ⁺").

*Consequences for one level* (σ = ν⁺, over a GCH model):
- X_σ ∗ C(σ) has dense size ≤ σ ([H] 3.2 (a)), hence is σ⁺-c.c.
- F_σ is (ν+1)-strategically closed. Each factor is: < σ-closed, σ-strategically closed and
  (η+1)-strategically closed (at σ = λ) all imply (ν+1)-strategic closure. Then [LIT-IT].
- F_σ is σ⁺-c.c., since A(σ) ∗ Build(ν) is, and its dense size is ≤ σ⁺.

**Lemma B.1 (ZFC, GCH, cardinals) [PROVED modulo the profiles above, [H] Lemma 3.2 and [LIT-IT]].** Every model
M^Q_k, M_k (k ≤ ω·2), and every model between two factors of one level, satisfies ZFC + GCH and has the cardinals and
cofinalities of L.

*Proof.* ZFC holds because 𝔻^b is a set forcing. Run the same argument for 𝒬^b over M^Q_0 = L, then for 𝕃^b over
M_0 = L[G_{𝒬^b}]. Write R_k for the first k factors, T_k for the k-th factor and N_k for the model after R_k.
Induction on k ≤ ω·2, with these claims:
- (1) *Dense size.* R_k has dense size ≤ σ_k for k < ω·2, and R_{ω·2} has dense size ≤ ℵ_{ω·2+1}.
  - k = 0 is trivial.
  - Successor step: by [H] 3.2 (a), R_{k+1} = R_k ∗ T_k has dense size ≤ σ_k · σ_k⁺ = σ_{k+1}.
  - Limits k ∈ {ω, ω·2}: by [H] 3.2 (b), with GCH in the ground, the bound is ∏_{j<k} (σ_j⁺)^{σ_j}. This is a
    countable product of cardinals below μ_k, where μ_ω = ℵ_ω and μ_{ω·2} = ℵ_{ω·2}. So it is
    ≤ μ_k^{ℵ_0} = μ_k⁺, and μ_k⁺ = σ_ω = λ for k = ω, and ℵ_{ω·2+1} for k = ω·2.
- (2) *Tails.* For j < k, the factors T_i with i > j are (σ_j + 1)-strategically closed in their models:
  - for 𝒬^b, Q(σ_i) is σ_i⁺-strategically closed with σ_i ≥ σ_j⁺;
  - for 𝕃^b, F_{σ_i} is (ν_i+1)-strategically closed with ν_i ≥ σ_j.

  By [LIT-IT], the remainder of R_k over N_{j+1} adds no σ_j-sequences. Every factor is at least
  (ℵ_0+1)-strategically closed (F_{ℵ_1} = A(ℵ_1) is countably closed), so no ω-sequence of ordinals is ever added.
- (3) *Successor step.* T_k preserves ZFC + GCH, cardinals and cofinalities over the GCH model N_k.
  - Q(σ) is σ⁺-strategically closed, so it adds no σ-sequences and keeps the cardinals ≤ σ⁺. It has size σ⁺, so it
    is σ⁺⁺-c.c. With nice names this gives 2^{σ⁺} ≤ (σ⁺⁺)^{σ⁺} = σ⁺⁺ and 2^τ ≤ (σ⁺⁺)^τ = τ⁺ for τ ≥ σ⁺⁺. This is
    [H] Lemma 4.3 (c).
  - F_σ adds no ν-sequences, so it keeps the cardinals ≤ σ and 2^τ for τ ≤ ν. It is σ⁺-c.c. with dense size ≤ σ⁺,
    so nice names give 2^σ ≤ (σ⁺)^σ = σ⁺ and 2^τ ≤ (σ⁺)^τ = τ⁺ for τ ≥ σ⁺. The same holds for each initial part
    X_σ, X_σ ∗ C(σ) and X_σ ∗ C(σ) ∗ A(σ) of the level, which gives the models between its factors. It also holds
    for the factor P^η of X_λ, which is (η+1)-strategically closed of size λ; this gives W_η[P^η].
- (4) *Limit step k ∈ {ω, ω·2}*, assuming the claims for all N_j with j < k.
  - *Regular κ < μ_k.* Then κ = ℵ_0 or κ = σ_j for some j < k. κ is regular in N_{j+1}, and by (2) no sequence of
    length < κ is added after N_{j+1}. So κ stays regular.
  - *μ_k* is singular of cofinality ω in L, and an ω-sequence stays cofinal.
  - *μ_k⁺.* Suppose cf(μ_k⁺) = κ′ < μ_k⁺ in N_k. Then κ′ is regular in N_k, so κ′ ≠ μ_k, hence κ′ < μ_k. This also
    covers a collapse of μ_k⁺. Pick j < k with σ_j > κ′. By (2) the cofinal κ′-sequence is in N_{j+1}. But R_{j+1} has
    dense size ≤ σ_{j+1} < μ_k⁺ by (1), so it is μ_k⁺-c.c., and μ_k⁺ is regular in N_{j+1}. This is a contradiction.
  - *Cardinals ≥ μ_k⁺⁺.* R_k is μ_k⁺⁺-c.c. by (1).

  So every regular cardinal of L stays regular, and all cardinals and cofinalities are preserved.
  - *GCH below μ_k.* For κ ≤ σ_j, every subset of κ in N_k lies in N_{j+1} by (2), and N_{j+1} ⊨ 2^κ = κ⁺.
  - *At μ_k.* μ_k is a strong limit, so 2^{μ_k} = μ_k^{ℵ_0}. This is computed in the ground, since no ω-sequences
    are added, so it equals μ_k⁺.
  - *Above μ_k.* For κ ≥ μ_k⁺, nice names over a dense set of size ≤ μ_k⁺ with μ_k⁺⁺-c.c. give
    2^κ ≤ ((μ_k⁺)^{μ_k⁺})^κ = κ⁺.

Both iterations have been treated. 𝕃^b's factors are computed in GCH models by the induction, so the profiles apply.
∎

*Remark.* This is [H] Lemma 3.4's proof (T-R1) and [H] Cor 9.3's "cardinal arithmetic at φ_0" (T-R1, two passes),
with φ_0 replaced by ℵ_{ω·2}. Those proofs use only cf φ_0 = ω and GCH in L, and both hold for ℵ_{ω·2}. I wrote the
argument out because ℵ_ω is now an interior limit stage, where (4) is used as well.

**Lemma B.2 (scheduling in 𝔻^b) [PROVED from the profiles, B.1 and [LIT-IT]].**
- (a) *Pieces between Q(σ) and A(σ)* ([H] 4.11B's list, truncated), for a successor σ < ℵ_{ω·2}:
  - the rest of 𝒬^b, that is, the Q(τ) with σ < τ < ℵ_{ω·2}, is (σ⁺+1)-strategically closed, since each Q(τ) is
    τ⁺-strategically closed with τ⁺ ≥ σ⁺⁺;
  - the levels F_τ with τ < σ, of joint dense size ≤ σ (B.1 (1));
  - X_σ ∗ C(σ), of dense size ≤ σ. At σ = λ this uses |P^η × R^{η,τ}| = λ (P-X).
- (b) *(SC1).*
  - After B(ν), the builder of a killer of σ = ν⁺ with ν regular, come F_{σ⁺} and the later levels. F_{σ⁺} is
    σ⁺-strategically closed: X_{σ⁺} is trivial since σ is regular, and C(σ⁺), A(σ⁺) and B(σ) are. The later levels
    are (σ⁺+1)-strategically closed. So the whole tail adds no subset of σ.
  - After P_Λ^η come F_{λ⁺} and the later levels, all (λ+1)-strategically closed. So no subset of λ is added.
- (c) For m ≥ 1 and λ_m := ℵ_{m+1}, every piece after F_{ℵ_m} is λ_m-strategically closed. This includes
  C(λ_m) ∗ A(λ_m) ∗ B(ℵ_m), the higher levels, and X_λ = P^η × R^{η,τ}, which is (η+1)-strategically closed. So
  every segment of 𝕃^b after F_{ℵ_m} is λ_m-strategically closed [LIT-IT].
- (d) C(λ) ∗ A(λ), computed in V*, is λ-strategically closed (P-C, P-A, [LIT-IT]; [H] §3.3 "(Label layer first)").
- (e) (D1), builder half: each Build(ρ) comes directly after A(ρ⁺) in F_{ρ⁺}, over the same model. This is the
  definition of the level.

*Proof.* Each item is the profile list read on the pieces that 𝔻^b actually contains. Truncation deletes factors,
and no argument uses a dense-size bound on a segment that contains a deleted Q(τ) (τ ≥ ℵ_{ω·2}). ∎

*What the X-slot's closure is used for ([OPP10] F3).* [H] 7.5 (b) gives (η+1)-strategic closure of P^η × R^{η,τ}
(no new sequences of length ≤ η) and the < λ-closure of its R-factor. No step here uses more. Every use of the
X-slot's closure in this file is one of the following, and each needs only (P-X):
- B.1 (2)–(4): no ν_i-sequences, with ν_λ = η; this also keeps λ regular at the limit step k = ω·2;
- (W1) and (W4) in V*: cardinal preservation;
- B.2 (b): no subset of σ < η;
- B.2 (c) and (W5): λ_m-strategic closure with λ_m = ℵ_{m+1} < η;
- (W7), 8.26.1D step (2) and [RE] 3E.3: no ℵ_m- or ω_{m+1}-sequences;
- B.3 at σ = λ: dense size only;
- B.6 (c);
- [OPP10] 10.2's steps (1) and (4), inside Remark B.6′.

The λ-strategically closed pieces used in survival steps are C(λ) ∗ A(λ) (B.2 (d), B.7 step 2) and the tail after
P_Λ^η (B.7 step 5). X_λ is not one of them.

## 3. Killers at successors of regulars

**Proposition B.3 [PROVED modulo the list of [H] Cor 4.12 without [LIT-CF] and without [COF 2.1–2.3]: [H] Lemmas
3.1 (T1), 4.4, 4.7, Theorems 4.8, 4.9, 4.11, Cor 4.11.1, Lemmas 4.10, 4.11A, [LIT-IT]; with B.1 and B.2 in place of
[H] 3.4 and of 4.11B's list of pieces].** For every regular uncountable ν < ℵ_{ω·2}, B(ν) in F_{ν⁺} adds a killer of ν⁺, and it survives to V^b.
Here ν ranges over ℵ_n (1 ≤ n < ω) and ℵ_{ω+n} (1 ≤ n < ω). Both F_ν and F_{ν⁺} lie in 𝔻^b, since ν⁺ < ℵ_{ω·2}.

*Proof.* This is [H] Cor 4.12's proof, read in 𝔻^b.
- *Prep(ν) after F_ν.*
  - For ν = ℵ_1, F_{ℵ_1} = A(ℵ_1), and Lemma 4.11A applies with 4.11B (B.2 (a)).
  - For ν = ρ⁺, Build(ρ) comes directly after A(ν) (B.2 (e)), and Lemma 4.11A applies with Cor 4.11.1:
    - (a) for ρ regular uncountable;
    - (b) for ρ = ℵ_ω, the case cf ρ = ω, with P_Λ^ρ from [G5] Def 2.5.
  - ρ = ℵ_ω is the only singular predecessor below the bound, and it has cofinality ω. So the case
    "ρ singular of cf ρ > ω", the only place where [H] 4.12 uses [COF 2.1–2.3], does not occur.
  - At ν = ℵ_{ω+1} = λ, Lemma 4.11B needs only that X_λ ∗ C(λ) has dense size ≤ λ (B.2 (a)). So closing (B)
    changes nothing here (the same check as [FR] F.8 (c) and [G] 8.15 (d)).
- *Survival to B(ν).* Between F_ν and B(ν) come X_{ν⁺} (trivial), C(ν⁺) (ν⁺-strategically closed) and A(ν⁺)
  (< ν⁺-closed). So Prep(ν) survives by Lemma 4.10.
- *The killer.* Theorem 4.9 gives a killer of ν⁺ in the model after B(ν).
- *Survival to V^b.* The killer survives by B.2 (b) and [H] Lemma 2.7: a killer survives forcing that adds no subsets
  of its size, and the tail here is a set forcing. ∎

## 4. The interface of the chain with W_η, and its transfer to 𝔻^b

[G] 8.26.1D is stated with W_η computed in 𝔻4 over L⁻ (its conventions, after Referee 15). Its proof is a density
argument over W_η in the forcing X_λ = P^η × R^{η,τ}. I list the facts about W_η that its inputs use. The list is
read off two places:
- 8.26.1D's input list;
- the design citations in [G] §§8.24–8.26, [RE] §§3E–3F and [FR] §5. I grepped them for "TOWER", "[T]", README,
  "[ELC] 2.5", "𝔻4", "L⁻", "𝒬" and "LIT-CF". The hits are [TOWER] 2.4, [TOWER] 4.3 with 5.1, [ELC] 2.5 (b), the
  [EH] items, [ADG] 13.2 and [G] 8.15.

**The interface (W1)–(W7).**
- **(W1)** W_η ⊨ ZFC + GCH, with the cardinals and cofinalities of L. The same holds in V* and W_η⁺. Used as "GCH in
  W_η ([TOWER] 2.4)", and in 8.25.6's count ℵ_m^{ℵ_{m−1}} = ℵ_m.
- **(W2)** W_η = V_1[G] for a level iteration for (δ, j_0) = (ω, 1) ([T] Setting 4.0) over the model V_1 after the
  levels ≤ ℵ_1. So SCP_ω with base 1 holds in W_η in the form (a)–(e) of [T] Theorem 4.3, together with the internals
  of its proof: at every block ([G] 8.15 (c): the M_ν are Skolem hulls), and at B_pre ([RE] 3E.3 (c)). Used as
  "SCP_ω (e) in W_η ([TOWER] 4.3, 5.1; [G] 8.15)".
- **(W3)** W_η is a good ground for (ω, 1) ([FR] §1: GCH, a well-order of H(Θ), ⊑-coherent C⃗^{(i)} from the
  C(ω_{i+1}), with (G1) LIT-LHR and (G2) = (W2)). Used by the fusion [FR] §5 and [G] 8.25.
- **(W4)** □_{ℵ_m} holds in W_η, V*, W_η⁺ and V^b for every m ≥ 1. Used as (In2) through [ADG] 13.2.
- **(W5)** The [Elc26]-stage facts at θ = ℵ_m (m ≥ 1):
  - H_m is the graph of Q(ℵ_m), the matrix rows z^{(m)} come from A(ℵ_m), and H_m↾(ζ+1) has ω-colourings c^m_ζ
    ([ELC] 2.5 (b) = [H] Lemma 4.4 (b)). This is (M3).
  - (M1): [EH] Prop 1.3.
  - (M2): the club forms (M)^club_{ℵ_m} and (M^{<ω})^club_{ℵ_m}, and (Club-χ)(H_m). These are [EH] Lemma 2.4,
    Theorems 2.5 and 2A.1, and Cor 2.6, with the set-valued choice of [OPP7] Lemma 7.2. They hold in W_η and in V*.
- **(W6)** (T^χ): the killer of ℵ_{m+1} built in F_{ℵ_{m+1}} survives to W_η ([G] 8.15 (c)).
- **(W7)** X_λ = P^η × R^{η,τ} over W_η has the profile (P-X) and adds no sequences of length ≤ η. C(λ) ∗ A(λ) is
  λ-strategically closed in V*. Used in 8.26.1D step (2), [RE] 3E.11B and the survival steps.

The rest of 8.26.1D's inputs are stated in one of three settings:
- for "a good ground W" ((W3));
- for "W_η[P^η × R^{η,τ}] with the fusion";
- in ZFC.

They cite W_η's design only through the items above. The list:
- the fusion of [FR] §5, with [COF] 6.5, 10.2, 10.3 and 10.6;
- 8.24A–G and 8.25G;
- 8.26A–D;
- [RE] 3E.8, 3E.11 and 3F;
- [ADG] 13.1;
- [G] 8.1 (rows: □ from P^η, hypothesis (A) for H, and [COF] 10.2's colourings over a good ground);
- [G] 8.8 and 3F.3's lifting;
- [EH] 2B.1;
- [OPP7] 7.2;
- [OPP8] 8.1.

*Two exceptions, stated in L[K] and carried to W_η by [G] 8.15 (Referee 5).*
- 8.9 (a), the commitments, is proved in L[K][G_P × G_R]. [G] 8.15 (c) carries it: the row lemmas use only □ from
  P^η and hypothesis (A) for H, from LIT-LHR. This is (W3). [OPP10] F2 records the same reading.
- [LABEL] 4.2–4.4 are stated in L[K]. [G] 8.15 (b)–(c) carry them to W_η, through SCP_ω with base 1 ((W2)), GCH
  ((W1)), P^η over W_η, and LIT-LHR ((W3)).

*Phase 6 correction.* There are more than two such items: [LABEL] 1.1, 4.2 and 4.3, [G] 8.7, 8.8′, (U2) and 8.8.0 also
enter the path. §9.2's L[K] table lists each item with what replaces it in W.

*Scope of the grep.* The grep for design citations covered [G] §§8.24–8.26, [RE] §§3E–3F and [FR] §5. It did not
cover [EH], [ADG] §13, [G] §§8.1–8.15, [COF], [LABEL] or [OPP7/8]. For those, the facts used are the ones listed
above and in (W1)–(W7), as their own statements give them.

**Lemma B.4 (the interface holds in 𝔻^b) [PROVED modulo the cited lemmas' local parts and [LIT-IT]].** With W_η,
V*, W_η⁺ and V^b as in Definition B.0, (W1)–(W7) hold.

*Proof.*
- **(W1)** Lemma B.1.
- **(W2)** This is [T] Lemma 5.1's proof in 𝔻^b.
  - V_1 := M_1 = L[G_{𝒬^b}][G_{A(ℵ_1)}] ⊨ ZFC + GCH by B.1.
  - The levels F_{ℵ_{i+1}} (i ∈ J = [1, ω)) are consecutive in 𝕃^b, and no Q(τ) lies among them, since all of
    𝒬^b precedes 𝕃^b. So M_ω = V_1[G] for the iteration ⟨F_{ℵ_{i+1}} : i ∈ J⟩.
  - It is a level iteration for (ω, 1). j_0 = 1 is a base: 1 < ω and |ω| ≤ ℵ_1.
    - (LI1): X_i is trivial, since ℵ_i is regular.
    - (LI2): C_i = C(ℵ_{i+1}), computed after X_i.
    - (LI3): E_i = A(ℵ_{i+1}) ∗ B(ℵ_i) is (ω_i+1)-strategically closed (P-A, P-B), ℵ_{i+2}-c.c. (both
      ℵ_{i+2}-Knaster), and of dense size ≤ ℵ_{i+2} ([H] 3.2 (a)).
    - The profiles are evaluated in GCH models (B.1).
  - [T] Theorem 4.3 is stated for a level iteration over an arbitrary V ⊨ ZFC + GCH with a well-order of H(Θ)
    (Setting 4.0; AC gives the well-order). So SCP_ω with base 1 holds in M_ω = W_η. Its proof's internals are
    available too, and nothing in them depends on what V is. They are used in two places:
    - at every block, by [G] 8.15 (c): each M_ν is a Skolem hull, or a union of a chain of them, so M_ν ≺ H(Θ)^V;
    - at B_pre, by [RE] 3E.3 (c).
- **(W3)** From (W1) and (W2). LIT-LHR gives (G1) for the generic ⊑-coherent C⃗^{(i)}. A well-order of H(Θ) exists by
  AC. This is [FR]'s Example (ii), which [FR] F.7 already states for the truncation 𝔻4↾φ_0.
- **(W4)** [ADG] 13.2's proof with L in place of L⁻ and B.1 in place of [H] 3.4.
  - Jensen gives a □_{ω_m}-sequence D⃗ ∈ L.
  - Every model of 𝔻^b has ω_m^L and ω_{m+1}^L as its ω_m and ω_{m+1}.
  - "Club in θ", "otp ≤ ω_m" and coherence are absolute.
- **(W5)** Each [EH] item has a local part at the stage F_{ℵ_m}, plus survival through a later segment.
  - *Local parts.* [EH] 1.3 is at A(ℵ_m) and holds in every later model ("the rows and H are fixed"). [EH] 2.4 and
    2A.1 (a) run [ELC] 3.4 and 6.4 over the model before A(ℵ_m) and B(ℵ_{m−1}). They use:
    - GCH there (B.1);
    - [EH] Lemma 2.1 (after Q(ℵ_m), over a GCH model: B.1) and Lemma 2.3 (λ-c.c. pieces, ZFC);
    - (Club-χ)(H_m) up to A(ℵ_m), which is [EH] Lemma 2.2.

    Lemma 2.2's proof uses exactly [H] 4.11B's list of pieces between Q(ℵ_m) and A(ℵ_m): "the rest of 𝒬 is
    (λ_m+1)-strategically closed", "the levels τ < θ and X_θ ∗ C(θ) have dense size ≤ θ". B.2 (a) gives both in 𝔻^b.
    [ELC] 2.5 (b) is [H] Lemma 4.4 (b), in the model after Q(ℵ_m), and colourings persist.
  - *Survival.* [EH] 2.5 and 2A.1 (b): (M)^club and (M^{<ω})^club survive λ_m-strategically closed forcing. In 𝔻^b
    every segment from F_{ℵ_m} to W_η, V*, W_η⁺ or V^b is λ_m-strategically closed (B.2 (c)). It is a set
    iteration, so [LIT-CF] is not needed; [EH] 2.5 needs [LIT-CF] only for L⁻^{𝔻4}.
  - Cor 2.6 and [OPP7] 7.2 are derived from the club form in the same model.
  - (M4) = [EH] Prop 2B.1 (canonical names of the pull-back maps) is definitional in W_η[P^η × R^η] and uses no
    design fact.
- **(W6)** Proposition B.3 at ν = ℵ_m, with survival to W_η by B.2 (b).
- **(W7)** (P-X) and B.2 (d). "No sequences of length ≤ η": (η+1)-strategic closure. ∎

**Corollary B.5 (Theorem 8.26.1D in 𝔻^b) [PROVED modulo Theorem 8.26.1D and its inputs as listed in [G] 8.26.1D,
Lemma B.4, and (Red); since Phase 6, (Red) is Proposition B.9].** Here **(Red)** is the claim that the proof of 8.26.1D, with its inputs, uses W_η only through
(W1)–(W7). In Phase 5 it was an input, not a theorem of this file (see the paragraph after the proof). Since Phase 6 it
is Proposition B.9 (§9). In V* = W_η[P^η × R^{η,τ}] of 𝔻^b, every assignment has a targeted match against Row's fixed moves
(Φ^fin, T^M, 8.9 (a)'s commitments), and no move is faulty. So Row wins 𝔊^{T,W}_η in V* with these fixed moves.

*Proof.* 8.26.1D's proof, steps (1)–(7), run over W_η of 𝔻^b. Its inputs use W_η only through (W1)–(W7), which hold
by Lemma B.4. Every other step is a density argument in P^η × R^{η,τ} over W_η. Row's moves are P^η × R^{η,τ}-names
defined in W_η: the rows read π_m, τ′, τ and the P-part, T^M reads H, H_m and π_m, and the commitments read
only walk data: ρ, ρ̄, the pred sets, e and ψ, with no row value ([G] 9.4E, G:3997–3998; corrected after P6-1). So they are fixed moves in V*. No move is faulty, by 8.9 (a)'s commitments, as in 8.26.1D step (6). Since
Row's moves are fixed, every play is an assignment, and a targeted match with no earlier fault is a Row win. ∎

*Phase 6 update.* (Red) is now Proposition B.9 (§9). So B.5 is PROVED modulo 8.26.1D and its inputs as proved, B.4
and B.9, with no citation-level input. The Phase 5 record follows.

*The status of (Red) (Phase 5).* B.5 is exactly as strong as (Red). (Red) has been checked three times at the level of
citations, not line by line through every proof:
- by me, through 8.26.1D's list and the grep above;
- by referee P5-1 (§8), item by item through 8.26.1D's input list. It found no uncovered design dependence. The two
  unlisted inputs it found, (M4) (design-free) and [EH] 2.1/2.3 (covered by B.1), are now listed;
- by [OPP10] §3 (round 16, refereed). It found "no other use of the ground beyond BOUND.md's (W1)–(W7)".

The place where a hidden use is most likely to sit is a transfer from another model, such as 8.9 (a)'s from L[K]
through [G] 8.15 (c). That one is covered by (W3).

*A route not taken.* One could compare 𝔻4 and 𝔻^b directly. The Q(σ) with σ ≥ ℵ_{ω·2} are
ℵ_{ω·2+2}-strategically closed, so they add no element of H(ℵ_{ω·2+2}). The levels below ℵ_{ω·2} are then the same
posets, with the same generics. Turning this into "true in every 𝔻^b extension" needs class generics over L⁻ and
[LIT-CF], which is what the truncation is meant to avoid. [T] Cor 5.4's Remark records the same comparison as a
SKETCH. It is not used.

## 5. The G5 closing: option (B)

**Proposition B.6 (closing (B)) [PROVED modulo (P-X), [RE] 3E.11B and the [H] lemmas cited].** Put
X_λ := P^η × R^{η,τ} in F_λ, as in Definition B.0.
- (a) *[H] Theorem A (i) for 𝔻^b* is Lemma B.1. The X-slot enters only through its profile: (ν+1)-strategic closure
  and dense size ≤ σ, at σ = λ, ν = η. P^η × R^{η,τ} has it (P-X), as README's P^η × R^η does ([H] 7.10 (c)).
- (b) *[H] Theorem A (ii) for 𝔻^b* is Proposition B.3. The slot enters only through B.2 (a), at σ = λ (4.11B: dense
  size ≤ λ), and through B.2 (b)–(c) (closure).
- (c) *Scheduling.* R^{η,τ} adds subsets of λ only (< λ-closed). It precedes C(λ) ∗ A(λ) ∗ P_Λ^η ("label layer
  first"), and P_Λ^η still comes directly after A(λ) (B.2 (e)). (SC1) for the killers of σ < η holds because
  P^η × R^{η,τ} adds no subsets of η (B.2 (b)).
- (d) *No other singular is affected.* ℵ_ω is the only singular below the bound. So there is no level iteration
  through the slot λ at a larger non-fixed point, and no (LI1) check is owed. ([G] 8.15 (d) made it for 𝔻4; it is
  not needed in 𝔻^b.)
- (e) *The hypothesis of [H] Theorem 9.2 step (3) at ℵ_ω holds literally.* In W_η[X_λ] = V*, Row has a winning
  strategy in 𝔊^{T,W}_η, namely the fixed moves of Corollary B.5. This is (RL) at ℵ_ω for this slot: LH^free(ℵ_ω) in
  the form "Row wins 𝔊^{T,W}_η in W_η[X_{η⁺}]", with Φ^fin in place of Theorem 7.8's rows.

*Proof.* (a)–(d) are the cited items. (e) is Corollary B.5, since V* = W_η[X_λ] by definition. ∎

*Not used.*
- [H] Theorem A (iii)–(iv) at ℵ_ω, in the new slot. (iii) would carry over by [T] Cor 5.2's R^η addendum, which uses
  only < λ-closure. (iv)'s Theorem 7.8 rows are not re-checked.
- Closing (A) is not needed for Theorem B. It is now [OPP10] Prop 10.2, and its truncation reading is Remark B.6′.
  [F16] G5 (A)'s order "descend, then rise" is not used; [OPP10] F5 corrects it to "rise, then descend".

**Remark B.6′ (closing (A) in the truncation) [PROVED modulo the following (P5-2 wording):
- [OPP10] Lemma 10.2A and Prop 10.2 steps (1)–(6), with inputs [H] 2.8, 7.5 (b), GUESS 2.1 and the closure of
  C(λ) ∗ A(λ) over M (round 16: 10.2A HOLDS, 10.2 HOLDS WITH FIX);
- B.5 (so, in Phase 5, (Red); since Phase 6, B.9);
- B.1–B.3 and B.8 for 𝔻^b_A;
- [H] 2.7;
- [H] 7.11 at cf ω (modulo [G5] §§4–7; GS-R1).

Prop 10.2's step (7) and its 𝔻4/L⁻ label are not imported; step (7) is redone below].** Let 𝔻^b_A be 𝔻4↾ℵ_{ω·2} with README's own slot X_λ = P^η × R^η. Then in L^{𝔻^b_A}:
- Theorem B (i), (iii) and (iv) hold;
- in place of (ii), Opponent has no winning strategy in 𝔊^{T,W}_η in W_η⁺ of 𝔻^b_A, which is LH^0(ℵ_ω).

*Proof.*
- 𝔻^b_A and 𝔻^b agree up to W_η, so W_η is the same model in both. Hence Corollary B.5 holds over it:
  8.26.1D's Row win holds in W_η[G_P × G′] for every P^η × R^{η,τ}-generic G_P × G′ over W_η.
- B.1–B.3 hold for 𝔻^b_A verbatim. P^η × R^η has the profile (P-X) ([H] Lemma 7.5 (b), Prop 7.10 (c)), and the
  paragraph on the X-slot's closure after B.2 applies unchanged.
- [OPP10] Prop 10.2, steps (1)–(6), now runs over this W_η with M = W_η[G_P × G_R]. Its inputs are:
  - 8.26.1D over W_η (above);
  - [H] Lemma 2.8 and GUESS Lemma 2.1;
  - the λ-strategic closure of C(λ) ∗ A(λ) over M (B.2 (d)'s argument, over M);
  - [H] Lemma 7.5 (b) and Lemma 10.2A, in W_η, which satisfies ZFC + GCH by B.1.

  Each is a statement about arbitrary generics over the models named, so it holds in 𝔻^b_A. This gives
  LH^0(ℵ_ω) in W_η⁺.
- Step (7): W_η⁺ ⊨ ZFC + GCH (B.1). [H] Theorem 7.11 at cf ω gives a killer of λ after P_Λ^η. At cf ω its builder
  and trial lemma are [G5]'s, so [COF] 2.1 and 2.3 are not needed. The killer survives by B.2 (b) and [H] Lemma 2.7,
  through a set tail, so [LIT-CF] is not needed either.
- (iv) is then B.8, as in Theorem B. ∎

So the bounded theorem holds in either closing, modulo the stated inputs. In Phase 5 both closings were modulo (Red);
since Phase 6, (Red) is Proposition B.9 (§9). Closing (B) needs
[G5] Theorem 8.1. Closing (A) needs Theorem 7.11 and [OPP10]'s splitting instead, and keeps README's design
unchanged.

**Theorem B.7 (the killer of ℵ_{ω+1}) [PROVED modulo Corollary B.5, [G5] Theorem 8.1 (cf ω, in (L)), [OPP10] Prop
10.1 (round 16: HOLDS) and [H] Lemmas 2.7–2.8 (GL-R1)].** In V^b, ℵ_{ω+1} has a killer.

[OPP10] Prop 10.1 checks, clause by clause ((H0)–(H6)), that the hypothesis of [G5] Theorem 8.1 holds in V*, in the
fixed-row form of [G5] Cor 8.2. Its (C2) is the route below. Prop 10.1 is stated for V* of 𝔻4 over L⁻, modulo
Theorem 9.11's items. In 𝔻^b it is read through B.5. In Phase 5 that made it modulo (Red); since Phase 6 it is covered
by B.9 (§9.2, part C). (H0) in W_η⁺ of 𝔻^b is B.1.

*Proof.*
1. By B.6 (e), Row has a winning strategy S in 𝔊^{T,W}_η in V*. S is the fixed moves, a set in V*.
2. W_η⁺ = V*[G_{C(λ) ∗ A(λ)}], and C(λ) ∗ A(λ) is λ-strategically closed in V* (B.2 (d)). By [H] Lemma 2.8, S is
   still a winning strategy for Row in W_η⁺.
3. W_η⁺ ⊨ ZFC + GCH (B.1), and cf η = ω.
4. By [G5] Theorem 8.1, P_Λ^η over W_η⁺ adds a killer G of λ: triangle-free, χ(G) = λ, with no subgraph of chromatic
   number exactly ℵ_1. This is [H] §2.5's entry (L), case cf ω, with Build(η) = P_Λ^η defined over any GCH model.
5. After P_Λ^η come F_{λ⁺}, F_{λ⁺⁺}, …, the levels below ℵ_{ω·2}. Their full-support iteration is
   (λ+1)-strategically closed (B.2 (b), [LIT-IT]), so it adds no subset of λ. By [H] Lemma 2.7, G is a killer of λ
   in V^b. ∎

## 6. Lemma 9.0 below the bound

**Lemma B.8 (bounded killer lemma) [PROVED modulo [LIT-ℵ1]].** Let M ⊨ ZFC, and let κ be a limit cardinal such that
every successor cardinal μ with ℵ_2 ≤ μ < κ has a killer in M. Then no cardinal μ ≤ κ is a witness for ℵ_1 in M.

*Proof.* Recall ([H] §2.1) that μ is a witness for ℵ_1 iff every graph of chromatic number μ has a triangle-free
subgraph of chromatic number exactly ℵ_1. A killer of μ is a graph with χ = μ and no such subgraph. Take μ ≤ κ.
- *μ finite or μ = ℵ_0.* K_μ has chromatic number μ, and every subgraph of it has chromatic number ≤ μ < ℵ_1.
- *μ = ℵ_1.* [LIT-ℵ1] gives a graph of chromatic number ℵ_1 whose triangle-free subgraphs are all countably
  chromatic.
- *μ a successor ≥ ℵ_2.* μ < κ, since κ is a limit, so μ has a killer by hypothesis.
- *μ an uncountable limit cardinal, μ ≤ κ.*
  - Choose successor cardinals μ_i (i < cf μ), each ≥ ℵ_2, increasing and cofinal in μ. Each μ_i < μ ≤ κ, so it has a
    killer G_i in M. Let G be the disjoint union of the G_i.
  - *χ(G) = μ.* Colour each G_i properly with χ(G_i) = μ_i ≤ μ colours from one palette of size μ; so χ(G) ≤ μ.
    Each G_i is a subgraph of G, so χ(G) ≥ sup μ_i = μ.
  - *No triangle-free subgraph of G has chromatic number exactly ℵ_1.* Let G′ ⊆ G be triangle-free with χ(G′) = ℵ_1,
    and put G′_i = G′ ∩ G_i.
    - A disjoint union has chromatic number equal to the supremum of its pieces' chromatic numbers. So
      sup_i χ(G′_i) = ℵ_1.
    - No piece has χ(G′_i) > ℵ_1, since its chromatic number is at most the supremum ℵ_1. If every piece had
      χ(G′_i) ≤ ℵ_0, the supremum would be ≤ ℵ_0.
    - So some G′_i is a triangle-free subgraph of the killer G_i with χ(G′_i) = ℵ_1. This is impossible.
  - So G is a killer of μ.

So no μ ≤ κ is a witness. ∎

*At the bound.* In V^b take κ = ℵ_{ω·2}. The limits involved are μ = ℵ_ω, with μ_i = ℵ_{i+2}, and μ = ℵ_{ω·2}, with
μ_i = ℵ_{ω+i+2}. All the μ_i are successors in [ℵ_2, ℵ_{ω·2}). Their killers are in V^b by B.3 and B.7, and the
disjoint unions are formed in V^b. ℵ_{ω·2+1} needs no killer for the statement "≤ ℵ_{ω·2}", and 𝔻^b builds none.

## 7. The final theorem, with its inputs

**Theorem B (restated) [PROVED modulo the inputs below].** Let 𝔻^b be 𝔻4↾ℵ_{ω·2} with X_{ℵ_{ω+1}} :=
P^{ℵ_ω} × R^{ℵ_ω,τ} (Definition B.0), a set forcing in L, and V^b = L^{𝔻^b}. Then:
- (i) V^b and its intermediate models satisfy ZFC + GCH, with the cardinals and cofinalities of L (B.1);
- (ii) Row wins 𝔊^{T,W}_{ℵ_ω} with fixed moves in W_{ℵ_ω}[X_{ℵ_{ω+1}}] (B.5, B.6 (e));
- (iii) every successor μ with ℵ_2 ≤ μ < ℵ_{ω·2} has a killer in V^b (B.3; B.7 for μ = ℵ_{ω+1});
- (iv) no cardinal μ ≤ ℵ_{ω·2} is a witness for ℵ_1 in V^b (B.8 with κ = ℵ_{ω·2}).

*Proof.* (i) is B.1. (ii) is B.5 with B.6 (e). (iii): the successors in [ℵ_2, ℵ_{ω·2}) are ν⁺ with ν regular
uncountable (B.3), and ℵ_{ω+1} (B.7). (iv) is B.8 applied in V^b with κ = ℵ_{ω·2}, using (iii). ∎

**Inputs and their referee records.**
- **I. The Row win at ℵ_ω.** [G] Theorem 8.26.1D, PROVED modulo its list. Its referee record:
  - the composed statement: Referee 15 (CORRECT WITH FIX, applied);
  - 8.26A, 8.26B, 8.26D and 8.25G: Referee 14 (CORRECT, with the bookkeeping now [RE] 3F.2's fix, referee G);
  - the limit-stage bookkeeping: [RE] 3F.1–3F.3 (referee G; adversarial referee [ADG] §14.2, all HOLD);
  - (In1): [G] 8.8 (Referee 4) via 3F.3;
  - (In2): [ADG] 13.1–13.2 (P3-1: HOLDS; 13.1 WITH FIXES, applied);
  - (M1), (M2): [EH] Prop 1.3, Theorems 2.5 and 2A.1, Cor 2.6 (two blind referees; EHFULL §10, fixes applied), with
    [OPP7] 7.2 (OPP7 round 12);
  - the rows and targets: [G] 8.24A–G and 8.9 (a) (Referees 4, 11; OPP7); [RE] 3E.8 (referee D; OPP8); [RE] 3E.11A–D
    (referee F); (IK^κ) with [OPP8] 8.1;
  - the fusion: [FR] §5 (F-R1) with [COF] 6.5 and 10.3;
  - SCP: [T] 4.3 (R1: HOLDS) and [G] 8.15 (a)–(c) (Referee 5);
  - [EH] Lemmas 2.1–2.4 and Prop 2B.1 ((M4)), with (M1)–(M2) above;
  - [OPP10] Prop 10.1, the [G5] interface in V* (round 16: HOLDS), read in 𝔻^b through B.5.
  - [OPP9] round 15 found no escape. [OPP10] round 16 (the composed theorem): HOLDS WITH FIXES, none mathematical.

  8.26.1D is proved for W_η of 𝔻4 over L⁻. It enters here through B.4–B.5 (this file, referee P5-1). In Phase 5 that
  made it **modulo (Red)**, the claim that its proof uses W_η only through (W1)–(W7), which was checked three times,
  but only at the level of citations: by me, by P5-1 item by item, and by [OPP10] §3. *Phase 6:* (Red) is now
  Proposition B.9, proved line by line (§9).
- **I′. [LIT-CF]-dependent clauses of the cited notes, and what replaces them.** Read literally, some items in I lead
  back to [LIT-CF] or to [COF] Theorem 2.1 through their own modulo lists:
  - [TOWER] 2.4 / [H] 3.4, the GCH input of 8.25.6;
  - [ADG] 13.2's 𝔻4 clause;
  - [EH] 2.5's L⁻^{𝔻4} clause;
  - [EH] 2.2, which is modulo [T] 3.2's list of pieces, and [T] 3.2 = [H] 4.11B is modulo [LIT-CF] and [H] 3.4;
  - [G] 8.15, whose label lists [TOWER] Theorem 5.3's hypotheses.

  Here only [G] 8.15 (a)–(c) is used. Each of these items is replaced by its re-derivation in 𝔻^b:
  - B.1 replaces [TOWER] 2.4 / [H] 3.4;
  - (W4) replaces [ADG] 13.2's clause;
  - (W5) replaces [EH] 2.5's clause;
  - B.2 (a) within (W5) replaces [EH] 2.2's route through [T] 3.2 / [H] 4.11B;
  - (W1), (W2), (W3) and (W6) replace 8.15 (a)–(c). Since Phase 6, (W1), (W2°) and (W3°) suffice (§9.4).

  That is the sense in which no class forcing and no [COF 2.1–2.3] is used.
- **II. Literature, (L) of [H] §2.5 without [LIT-CF].**
  - [LIT-IT]; [LIT-ℵ1]; LIT-ρ; LIT-LHR; [E] Lemma 8.2; Jensen's □ in L.
  - [G5] Def 2.5, Lemma 4.3 and Theorem 8.1, the case cf ω only. This is the builder at ℵ_ω and "Row wins ⇒ killer
    of η⁺".
  - [F] Lemmas 5.1–5.6 and 6.1 (the □-forcing and the C-adders), Theorem 4.2 and Lemma 9.2 (Theorem B and the
    capture skeleton: the skeleton of [T] 4.3 and the basis of [G] Lemma 8.1), Theorem 9.6 (bookkeeping).
- **III. The working notes behind [H] Theorem A (i)–(ii), read in 𝔻^b.**
  - [H] Lemmas 3.1 (T1) and 3.2 (T-R1).
  - The [ELC] items of [H] §4: Lemmas 4.3, 4.4, 4.7, 4.10, Theorems 4.8, 4.9, 4.11, Cor 4.11.1 (a)–(b) at cf ω,
    Prop 4.11.2 (E-R1).
  - [H] Lemma 4.11A and the proofs of 4.11B and 4.12 (T-R1).
  - [H] Lemmas 2.7–2.8 (GL-R1; REFEREE-2 re-derived 2.8).
  - [H] Lemma 7.5 (b) (F-R1) and [RE] 3E.11B (referee F), for the X-slot.
  - [H] Lemma 3.4, Cor 9.3 and Lemma 9.0 (T-R1, GL-R1) are not cited. They are re-proved as B.1 and B.8.
- **IV. Not needed**, once I′ is applied:
  - [LIT-CF] and every class-forcing fact;
  - [COF 2.1–2.3], since no singular of uncountable cofinality lies below the bound;
  - [H] Remark 9.2′. [H] Theorem 7.11 (I1) at cf ω is used only by Remark B.6′ (closing (A)), directly;
  - [H] Theorem A (iii)–(v) beyond ℵ_ω.

*Scope.* Theorem B says nothing about ℵ_{ω·2+1} or above. There, the first open case is ℵ_{ω·2}'s reply layer
([G] 8.26.1E: the port to δ = ω·2 is not written). Whether Theorem B gives the first model with a killer at ℵ_{ω+1}
is [F16] N1's claim. It is not checked here, as Referee 15 noted.

## 8. Referee record

**Referee P5-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 19:12–19:26 CET) on §§0–7 as first
written. It read the sources directly. **No failing mathematical step. Every PROVED item holds relative to its stated
inputs, some only after citation or list fixes. The real problem was labelling.**
- Def B.0 and §1: HOLDS.
- B.1: HOLDS WITH FIX. The dense-size counts, the tails, the nice-name counts, the regularity of μ_k⁺ and 2^{μ_k} were
  all checked. Applied:
  - (P-B) now states |P_Λ^η| ≤ λ⁺ ([U]/[G5] 8.1), which "F_λ has dense size ≤ λ⁺" needs;
  - (P-A) now cites [H] Lemma 4.7, since Prop 4.11.2 excludes σ = ℵ_1 and σ = λ;
  - (P-C) now cites [H] §2.3.
- B.2: HOLDS. Nit applied: B.6 (c) reads "σ < η".
- B.3: HOLDS WITH FIX. The [COF 2.1–2.3] cases are confirmed vacuous, and the ν = λ case holds. Applied: [H] Lemmas
  3.1 (T1) and 4.7 added to the modulo list and to §7 III.
- (W1), (W3), (W4), (W6), (W7): HOLD.
- (W2): HOLDS WITH FIX, applied. [G] 8.15 (c) also uses [T] 4.3's proof internals at every block (Skolem hulls), not
  only at B_pre.
- (W5): HOLDS WITH FIX, applied. [EH] Lemmas 2.1 and 2.3 are added. (M4) = [EH] 2B.1, which is design-free, is
  listed.
- Search for an uncovered design dependence in 8.26.1D's input list, item by item: none found. 8.9 is stated in
  L[K] and is carried to W_η only by [G] 8.15 (c).
- B.5: the mathematics HOLDS as a conditional, but the label was not honest. Applied: (Red) is now an explicit input
  in B.5, §0, Theorem B's label and §7 I. The weak heuristic ("a hidden use would have to be uncited") is replaced by
  the record of the three citation-level checks, and the 8.9 transfer is named.
- B.6, B.7: HOLD. Lemma 2.8 applies to fixed moves, W_η⁺ is the builder's ground, and [G5] 8.1 needs only
  ZFC + GCH and a Row strategy. Note, not BOUND's error: [U] 8.1 says P_Λ is "< λ-strategically closed". The
  λ-strategic closure with arbitrary moves that Prep(λ) needs is README's (Cor 4.11.1, E-R1), inherited.
- B.8: HOLDS.
- Theorem B and §7: HOLDS modulo the inputs, with list fixes, all applied:
  - [F] Theorem 4.2 and Lemma 9.2 added to II;
  - [H] 3.1 and 4.7 added to III;
  - [EH] 2.1–2.4 and 2B.1 added to I;
  - the new item I′ records that only [G] 8.15 (a)–(c) is used, and which re-derivations replace the
    [LIT-CF]-dependent clauses. Without I′, IV's "not needed: [LIT-CF], [COF 2.1–2.3]" would contradict the literal
    closure of I.
- Overclaims, all corrected:
  - "the two SKETCH steps are closed" now reads: closing (B) closed, the transfer reduced to (Red);
  - "the only facts … every design citation": the grep's scope is now stated;
  - the "everything else" list is completed, and 8.9's L[K] setting is named;
  - "no class forcing, no [COF 2.1–2.3]" is now qualified by I′;
  - §8 was a stub and is now this record.

**Coordinator input after P5-1** (about 19:25): [OPP10] (round 16, nothing fails). Applied:
- B.7 now cites [OPP10] Prop 10.1 for the [G5] interface in V*.
- Remark B.6′ reads [OPP10] Prop 10.2 (closing (A)) in the truncation.
- The paragraph after B.2 lists every use of the X-slot's closure, answering [OPP10] F3: each use needs only
  (η+1)-strategic closure and the < λ-closure of the R-factor.

These additions went to P5-1 for a second pass (P5-2, below).

**Referee P5-2** (the same referee, second pass; about 19:29–19:40 CET) on the fixes and the three additions. **Every
fix holds, (Red) is now honest, and no mathematical step fails.** One false sentence and some small fixes remained,
all applied:
- The X-slot paragraph: HOLDS WITH FIX.
  - "It is not λ-strategically closed" was unproved, and in W_η probably false. L's □_η survives, and II can then
    win G_λ(P^η) along a ground □_η-sequence. The sentence is replaced by "[H] 7.5 (b) gives (η+1)-strategic
    closure; no step here uses more".
  - The list of uses is completed: (W1) and (W4) in V*, 8.26.1D step (2) and 3E.3, B.3 at λ, and [OPP10] 10.2
    (1), (4).
- B.7's [OPP10] 10.1 citation: HOLDS WITH FIX, applied. It is read through B.5, hence modulo (Red), and it is moved
  to §7 I.
- Remark B.6′: HOLDS WITH FIX (label only), applied.
  - W_η is the same model in both truncations.
  - B.5 is a forcing statement over W_η for every generic.
  - Prop 10.2 (1)–(6) check out.
  - Theorem 7.11 at cf ω is [GS 1.1], modulo [G5] §§4–7 only.
  - The label now imports only 10.2's steps (1)–(6).
- List and wording fixes, applied:
  - §4's intro now names the grepped sections;
  - (W2)'s item now names the internals at every block;
  - the (Red) record sentence is reworded;
  - [LABEL] 4.2–4.4 are moved to the L[K] exceptions, carried by [G] 8.15 (b)–(c);
  - I′ adds [EH] 2.2 via [T] 3.2 / [H] 4.11B, replaced by B.2 (a).
- Overclaims, corrected:
  - "either closing" now says "modulo the stated inputs, (Red) in both";
  - §7 IV no longer says that B.6′ uses Remark 9.2′.

**Verdict after P5-1 and P5-2: every PROVED item HOLDS relative to its stated inputs, with (Red) explicit.**

## 9. Phase 6: (Red) discharged

*Written 1 Jan 2027, from 19:36 CET (STATUS P6.x). It reads [G] §9 as it stood at about 19:50 CET: GUESS.md had 4595
lines, §9 was lines 3774–4595, and 9.9G was split into (a) and (a′). If p1175guess changes §9 later, B.9 is about
this version.*

### 9.0 Method

(Red) is a claim about a proof, so it is discharged by walking the proof. [G] Theorem 9.11 is Theorem 8.26.1D in
linear form, and its proof is [G] §§9.1–9.11. §§9.12–9.15 are the transfer, the bounded corollary, the input table
and the referee records; they are not part of the proof. 9.2 (the game) is definitional ([G5] Def 2.1).

I split §§9.1–9.11 into three parts. Each part was walked by a read-only audit reader (Claude Opus 5.5, no web),
line by line and through every lemma it cites, down to ZFC or an item of (L). The readers were told to record every
use of a property of the ground model: the model in which the cited statement is stated, the property, file:line,
and its class. The classes are:
- (Z): ZFC, a definition, or a fact about a forcing over any ZFC + GCH model;
- one of (W1)–(W7) of §4;
- (OTHER): anything else.

I then re-read the critical transfers myself (9.3). The walk and its integration were refereed blind (P6-1, 9.7).
- *Part A* covers 9.1, 9.4A–E (rows), 9.5 (windows, no faults) and 9.7A–C (cleanness, pull-back). It walked [G] 8.1,
  8.9 (a) = [U] Prop 9.1, 8.15 (c), 8.24A–G, 8.25E and G, [RE] 3E.8A–E and 3E.11A–C, [COF] 10.2 and 10.6, [F] 7.2 (a)
  and 9.1, [EH] 2B.1 and [TOWER] Cor 4.4.
- *Part B* covers 9.1, 9.8A–G (stabilisation, the diagonal system) and 9.9A–H (the fusion). It walked [G] 8.8, 8.8.0,
  8.26A–D, [RE] 3E.3 and 3F.1–3F.3, [FR] §5 and F.3, [COF] 6.4–6.6, 10.3 and 10.6, [F] 9.6, [TOWER] 4.3,
  [ADG] 13.1–13.2 and [OPP9] 9.4.
- *Part C* covers 9.3 ((M1)–(M4), (M2′)), 9.6 (labels, folds, patterns), 9.10B–D (the selected capture, the private
  kill) and 9.11 (assembly). It walked [EH] 1.3, 2.1–2.6, 2A.1 and 2B.1, [OPP7] 7.2, [OPP9] 9.1–9.5, [OPP10] 10.1,
  [G] 8.24F, 8.24H (4), 8.25G, 8.26.1A–D and 8.26D's verification, and [RE] 3E.5″, 3E.8D–G, 3E.11D and §3F's
  Consequence.

**Result of the walk.** No entry is (OTHER), so no (W8) is needed. Several of (W1)–(W7) are used in a weaker form
than §4 states. The weakened forms are the hypotheses of B.9.

### 9.1 The reduction

**Proposition B.9 ((Red) as a theorem) [PROVED: a verification. The line-by-line walk was delegated to three audit
readers, then integrated and spot-checked by me (9.0, 9.3). It is tabulated in 9.2 and refereed blind by P6-1 (9.7),
with fixes applied].** Let W be a model, put η = ℵ_ω^W and λ = η⁺, and let X := P^η × R^{η,τ} be computed in W. Let
Θ be as in [T] Setting 4.0. Assume:
- **(W1)** W ⊨ ZFC + GCH. Used: the GCH counts, the regularity of the ω_{i+1}, and cf η = ω with η a strong limit.
  §4's clause "with L's cardinals and cofinalities" is not used by 9.11. B.4 gives it anyway.
- **(W2°)** SCP_ω with base 1 holds in W for the C⃗^{(i)} of (W3°), in the form of the statement clauses (a)–(e) of
  [T] Theorem 4.3 (TOWER:337–349). Clauses (a), (b), (c), (d) and (e) are all used. No internal of its proof is used.
- **(W3°)** W has:
  - ⊑-coherent C-sequences C⃗^{(i)} on ω_{i+1} (i ≥ 1) with C_{γ+1} = {γ};
  - (G1), which is LIT-LHR for [F] §2's graphs G^{(i)} (see flag F1). It gives hypothesis (A) / (A_J) for
    H = H^{(J,ω)}, and [COF] 10.2's colourings d^j;
  - a well-order ◁ of some H(Θ′), with Θ′ < Θ.

  That the C⃗^{(i)} are generic is not used.
- **(W4°)** □_{ℵ_m} holds in W for every m ≥ 1.
- **(W5°)** For every m ≥ 1, W has a graph H_m on ω_{m+1} and rows z^{(m)}_β: D_β = β × ω_m → E* ⊆ ω
  (β < ω_{m+1}; [G] 9.3), such that in W:
  - (M3) every H_m↾(ζ+1) has a proper ω-colouring c^m_ζ;
  - (M1) every H_m-edge β < θ has |J_{βθ}| < ℵ_m;
  - (M2) (M^{<ω})^{club}_{ℵ_m} holds.

  (M2′) then follows in W by [OPP7] 7.2, which is AC applied to (M2). (M4) is not a hypothesis: it is definitional
  in W[X] ([EH] 2B.1).
- **(W7°)** X has the profile (P-X) over W. In particular it adds no sequence of length ≤ η, and |X| = λ (Lemma 9.1).
  This follows from (W1), by [H] 7.5 (b) and [RE] 3E.11B (a), which hold over any ZFC + GCH model. It is listed
  separately because it is the form in which the proof uses it.

Then the proof of [G] Theorem 9.11 runs over W. Row's fixed moves are X-names defined in W from these data:
- Φ^fin, with the d^j_ζ taken as the local pull-backs of flag F3;
- T^M;
- 8.9 (a)'s commitments.

Two conclusions follow:
- (a) In W[X], every assignment has a targeted match against these moves, and no move is faulty.
- (b) [OPP10] Prop 10.1 holds with V := W[X]: the hypotheses (H0)–(H6) of [G5] Theorem 8.1, in the fixed-row form of
  [G5] Cor 8.2, hold with these moves.

*Compared with §4.* (W1)–(W7°) are (W1)–(W7) with parts dropped:
- the clause "with L's cardinals and cofinalities" in (W1);
- the proof internals in (W2);
- the genericity in (W3);
- (W4) in V*, W_η⁺ and V^b;
- (M2) in V*;
- all of (W6);
- the second clause of (W7), about C(λ) ∗ A(λ). That clause is used by B.7, not by Theorem 9.11.

*Proof.* The tables of 9.2 list every property of the ground used by each step of §§9.1–9.11, by every lemma in its
dependency chain, and by [OPP10] 10.1, with its class. Every entry is (Z) or one of the hypotheses. None is (OTHER).
Row's moves are X-names defined in W, as in B.5's proof. This gives (a). For (b), part C's [OPP10] row gives the
classes of (H0)–(H6), and (H5) is (a). ∎

### 9.2 The tables

The file:line references are to the files as of about 19:50 CET: G = GUESS.md, RE = REPLY.md, EH = EHFULL.md,
T = TOWER.md, COF = COF.md and FR = FREE.md. "V*" means W[X].

**Part A: rows, windows, pull-back.**

| Item | Stated in | Ground properties used | Class |
|---|---|---|---|
| 9.1: G^{(i)}, H, (A_J), d^j_ζ | W | ⊑-coherence with C_{γ+1} = {γ}; LIT-LHR for [F]'s N^{LHR}; ω_{i+1} regular. [COF] 10.2 is ZFC from □ and (A_J) (COF:936–950) | W3°, W1, Z |
| 9.4A: base rows, [G] 8.1, 8.24A–B | V* | □_η from P^η ([F] 5.1–5.6, over any GCH ground); CI_η from □_η ([E] 8.2); hypothesis (A) for H | Z, W1, W3° |
| 9.4B–C: κ̂-rows, Φ^fin, anti-tags, [RE] 3E.8A–C, 3E.11A | V* | LIT-ρ (a), which gives \|Z(v)\| ≤ ℵ_{m−1}; [COF] 5.1 (iii); the z^{(m)} and H_m | Z, W5° |
| 9.4D: decidability | V* | (M4) ([EH] 2B.1 fix F6; [RE] 3E.11C; the tags read only ⟨C_γ⟩, [RE] 3E.4 (c) (iv)). It needs the pull-back choice of d^j_ζ (flag F3), whose colourings c^{(j−1)}_ζ come from (G1) and ◁ in W | Z, W3° |
| 8.24D: the definition of Inc* | V* | a definition | Z |
| 9.4E: targets T^H, T^M | V* | H and H_m as parameters | W3°, W5° |
| 9.5: windows; no faults by 8.9 (a) = [U] 9.1 | 8.9 (a) in L[K][G_P × G_R], read in V* | □_η from P^η, hypothesis (A) for H, CI_η and LIT-ρ (a). This is [G] 8.15 (c)'s reading, and [T] Cor 4.4's proof lists the same ground needs (T:505–522). Also (M1) for the windows of H_m-edges | Z, W1, W3°, W5° |
| 9.7A–C: cleanness and pull-back, = 8.24G, 3E.8E, 3E.11C | V* | (M4); ℵ_m^{ℵ_{m−1}} = ℵ_m; a fixed ground bijection ω_1^{ℵ_{m−1}} → ℵ_m (EH:359); (M3) | W1, W5°, Z |
| Support: 8.24E, 8.25E, 8.25G (b)–(e) | V* | Lemma 8.1 (a); \|pred_i(v)\| ≤ ℵ_i; GCH | W3°, W1, Z |

**Part B: stabilisation and fusion.**

| Item | Stated in | Ground properties used | Class |
|---|---|---|---|
| Lemma 9.1 (the product) | W | (P-X), through [FR] F.3 (b) and [RE] 3E.11B (a); not [G] 8.8.0, which is stated in L[K] (flag F6) | W1, W7° |
| 9.8A = [G] Lemma 8.8, with [FR] 5.1 | any GCH ground | GCH. [G] Lemma 8.7, Cor 8.8′ and (U2) are stated in L[K]. They enter as text re-run over a good ground ([FR] F.4's label, "the text of [G8] …", FR:296, 401, 413), so only their ZFC content and the hypotheses are used | W1, Z |
| 9.8B: (In1), [RE] 3F.3 | W | 9.8A one level down | W1, Z |
| 9.8C–D: (In2), [ADG] 13.1 and 13.2 | W | □_{ℵ_m} in W | W4° |
| 9.8E–F: task maps, diagonal system, [G] 8.26A | W | □_{ℵ_m} through 9.8D; the count \|D_β\| ≤ ℵ_m; 9.6 (c) | W4°, W1 |
| 9.8G: diagonal choice, [G] 8.26B | W | (M2′) and (M1) in W. 𝒜 ∈ W because it is defined from the forcing relation (G:4175, 4183) | W5° |
| 9.9A: staircase, [RE] 3F.1, [COF] 6.4 | W | the C⃗^{(i)}; LIT-ρ | W3°, Z |
| 9.9B: set-up | W | SCP applied to 𝐱 and ĝ; ◁ ∈ H(Θ) (flag F5) | W2°, W3° |
| 9.9C–D: tasks, bookkeeping, [RE] 3F.2 (4), [F] 9.6 | W | membership in M′^{(m+1)} by clause (a): M′^{(m+1)} ≺ H(Θ), ω_{m+1} ⊆ M′_ν on B_m, 𝐱 ∈ M′_0; \|Pat(Ω(J))\| = ℵ_m (GCH) | W2°, W1 |
| 9.9E: the stages, [FR] 5.4, [COF] 6.5, 10.3 | W | SCP (e). SCP (d), for p_λ ∈ M′^{(n+1)} at limits (G:1441; FR:435; COF:562–563) and for t^S_ζ ∈ M′^{(m+1)} in the ◁-least capture. Raise, the limit rule and [LABEL] 4.3 are ZFC facts about walks and the fusion | W2°, Z |
| 9.9F: the top, (IK^κ), legality, [RE] 3E.11B (b) | W | disjoint intervals; the R-factor is < λ-closed | Z, W7° |
| 9.9G: verification | W | SCP (b) and (c); [COF] 6.6 and 10.6 through [T] Cor 4.4; [F] 4.1, including i = 0 (walk facts) | W2°, W3°, Z |
| 9.9H: capture, [G] 8.26D, [OPP9] 9.4 | W | SCP (d) and (e) (G:4252); 9.8F; 8.26D's [LABEL] 4.2 ρ-inputs (G:3457), which are walk computations | W2°, W4°, Z |

**Part C: the (M)-inputs, Opponent's data, capture, private kill, assembly.**

| Item | Stated in | Ground properties used | Class |
|---|---|---|---|
| (M1) = [EH] 1.3 | proved at A(ℵ_m), then carried up | only the direction (⇒) is used (G:4184, 4297), in W and, at 9.5 (b) through 8.24B (iii) (G:2686), in V*. "\|J\| < ℵ_m" for fixed rows and H_m is upward absolute | W5° |
| (M2) = [EH] 2.4 and 2A.1 (a) (local part), with 2.5 and 2A.1 (b) (carry) | F_{ℵ_m}, then W | needed only in W, at 9.8G | W5° |
| (M2′) = [OPP7] 7.2 | W | AC on (M2) | Z, from W5° |
| (M3) = [ELC] 2.5 (b) | W | the colourings are in M_0 and persist | W5° |
| (M4) = [EH] 2B.1, [RE] 3E.11C, 3E.8E | V* | definitional; the ground coding uses GCH | Z, W1 |
| 9.6: labels, folds, patterns; Lemma 9.6 (a)–(d) | W, with values in V* | GCH counts; 3E.8C's injectivity by [COF] 5.1 (iii); LIT-ρ (a). The W-coding covers the V*-values because X adds no ≤ ℵ_{m−1}-sequences (flag F8) | W1, W7°, Z |
| 9.10B | V* | a definition | Z |
| 9.10C: (Cap^{sel}), = 8.26.1B and 8.26D's verification | forced over W | SCP (b), (c) and (e), through 9.9G–H; 9.8G's (M2′) and (M1); 9.8F's □; p* ∈ W by W7° | W1, W2°, W3°, W4°, W5°, W7° |
| 9.10D: the private kill, = [RE] 3E.11D, with §3F's Consequence (its transfer to the present fusion, RE:2988) | forced over W | the limit rule [COF] 6.5 (ii); 3E.5″ (a) (LIT-ρ (b), (c); its label also cites Cor 8.8′ and [LABEL] 4.2–4.3, for walk computations only); (IK^κ); 3E.8D (a), d^j separates H_{j−1}-edges (from (A_J)); \|R^{η,τ}\| = λ^η = λ (GCH) | Z, W3°, W1, W7° |
| 9.11 (1)–(7) | W and V* | (1): the fusion of 9.9. (2): no ≤ ℵ_m-sequences are added (Lemma 9.1). (6): ℵ_m < η, with the cardinals preserved. (7): density | W7°, W1, Z, and part B |
| [OPP10] 10.1 (H0)–(H6) | V* | (H0): W1 and Lemma 9.1. (H4): 8.9 (a)'s reading, as in part A. (H5) is 9.11 | W1, W7°, W3° |
| [OPP9] 9.1–9.5 | | 9.4 is 9.9H; the rest are facts about walks and remarks | Z |

**The L[K]-stated items on the path, and how they reach W** (corrected after P6-1). Several items stated in L[K] are
on the path. Each is used only for ZFC content or for content that the hypotheses supply, as follows.

| L[K]-stated item | Where it enters the path | What is used, and where it comes from in W |
|---|---|---|
| 8.9 (a) = [U] Prop 9.1 | 9.5; [OPP10] 10.1 (H3)–(H4) | Its proof (U:535–557) uses ρ, ρ̄, the pred sets, e, ψ (from □_η via [E] 8.2), LIT-ρ (a), and [S] Theorem B's proof with hypothesis (A). (A) is (A_J) from (G1) (W3°) |
| [LABEL] Lemma 1.1 (hypothesis (A) for H) | [U] 9.1's label; 8.8.0 (d) (G:817) | replaced by (A_J) from (G1), as in [COF] 10.6 (Lemma 6.1's proof) |
| [G] Lemma 8.8.0 | Lemma 9.1 | [FR] F.3 (b) and [RE] 3E.11B (a), over any GCH ground |
| [G] Lemma 8.7, Cor 8.8′ and (U2) | 9.9's "[G8] (U2)'s changes" (G:4192); [FR] F.4 and §5.4 "verbatim" (FR:296, 401, 413); 3E.5″'s label (RE:2187–2188) | their text, re-run over a good ground ([FR] F.4 is stated for a good ground W). The content is the staircase, Raise, the domain step and the limit rule: ZFC facts about P × R, with SCP (a), (d), (e) for membership |
| [LABEL] 4.2 (staircase), 4.3 (diagonal ladder) | 3E.5″'s label; 8.26D (G:3457) | the ρ-computations of their proofs (LIT-ρ (b); RAISING's limit rule), which are ZFC facts about walks |

[G] 8.15 (c)'s Skolem-hull bullet ("This is all §8.8 needs", G:1450–1455) is not used. The selected form needs one
arm per task, and its membership comes from SCP (a). [G] Lemma 8.8 itself is stated over any GCH ground.

### 9.3 What I checked myself

- [G] 8.15 (c) (G:1440–1455): the row lemmas use only □ from P^η and hypothesis (A) from LIT-LHR. The Skolem-hull
  bullet serves §8.8 only.
- [T] 4.3's statement (T:337–349) and Cor 4.4 (T:505–522). Clause (a) supplies:
  - the M′_ν;
  - the elementarity of the unions M′^{(j)};
  - ω_{n+1} ⊆ M′_ν on B_n;
  - ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1}.

  [RE] 3F.2 (4) (RE:2901–2935) uses only these for task membership. [G] 9.9B–H (G:4214–4300) uses them together
  with clauses (b)–(e). In particular, P6-1 found that clause (d) is needed at limit stages and in the ◁-least
  capture. None of the uses goes beyond the statement.
- [U] Prop 9.1's proof (U:535–557), after P6-1: as in the L[K] table of 9.2.
- [COF] 10.2 (COF:936–950) is ZFC from □ and (A_J). [COF] 10.6 (COF:984–992) gets (A_J) through Lemma 6.1's proof.
- [EH] 2.2–2.5 (EH:223–272) and [G] 9.8 (G:4102–4189), as tabulated.
- [OPP10] 10.1 (OPP10:30–62), as tabulated.
- README §2.3 (README:230–231) against [F] §2 ([F]:189) and [FR] F.0 (FR:98–101): this is flag F1.
- [G] 9.3 (G:3919–3923) and 9.14 (G:4521–4524): flags F2 and F9.

*The readers on (W2).* Reader C wrote that 9.9C–D use "the internals of W2". The steps it cites, task membership
and bookkeeping, use only clause (a): the elementarity of M′^{(m+1)}, and ω_{m+1} ⊆ M′_ν. The rest of 9.9 also uses
(b)–(e), and these are statement clauses too. Reader B's finding, "statement clauses only", is the precise one. The internals that §4's (W2) lists served two other places, neither
on §9's path:
- [G] 8.15 (c)'s Skolem-hull bullet, for §8.8's fusion;
- [RE] 3E.3 (c), for 3D.2.

### 9.4 Consequences for §§4–7

- *Lemma B.4 proves more than B.9 needs.* One precision point for its (W5) survival step. [EH] 2.5's play needs II
  to survive G_λ(P) against arbitrary moves of I (EH:255–266). The pieces of B.2 (c) have that profile:
  - for the [Elc26] pieces, it is convention (D5) of [GLOBAL] and [ELC] (GLOBAL:213);
  - for C(σ), [F] Lemma 6.1 (b)'s strategy works against any moves of I ([F]:497–500).

  [EH] Thm 2.5's label names "[G]'s arbitrary-move profile of C(λ)" only for L⁻^{𝔻4}, but the carry to W_η passes
  through C(ℵ_{m+1}) too (reader C). (P-C) supplies the profile. The rest of the Q-part after Q(ℵ_m) is a set
  iteration in 𝔻^b, covered by B.2 (a). So neither step needs [LIT-CF].
- *Corollary B.5* is now PROVED modulo three things:
  - [G] Theorem 9.11 (= 8.26.1D) and its cited lemmas, as proved;
  - Lemma B.4;
  - Proposition B.9.

  (Red) is no longer an input. B.4 gives B.9's hypotheses for W = W_η of 𝔻^b: (W2°) ⊆ (W2), (W3°) ⊆ (W3), and so on.
- *Theorem B.7 and Remark B.6′.* B.9 (b) gives [OPP10] 10.1 over W_η of 𝔻^b. So B.7 reads 10.1 without (Red), and so
  does B.6′ through B.5.
- *§7 I′.* [G] 8.15 (a)–(c) is replaced by (W1), (W2°) and (W3°), and (W6) is not needed. The L[K]-stated items on
  the path, and what replaces each of them, are in 9.2's L[K] table.

### 9.5 Theorem B with no citation-level input

**Theorem B (final form) [PROVED modulo the inputs below].** Let 𝔻^b be 𝔻4↾ℵ_{ω·2} with X_{ℵ_{ω+1}} :=
P^{ℵ_ω} × R^{ℵ_ω,τ} (Definition B.0). It is a set forcing in L. Let V^b = L^{𝔻^b}. Then:
- (i) V^b and its intermediate models satisfy ZFC + GCH, with the cardinals and cofinalities of L;
- (ii) Row wins 𝔊^{T,W}_{ℵ_ω} with fixed moves in W_{ℵ_ω}[X_{ℵ_{ω+1}}];
- (iii) every successor μ with ℵ_2 ≤ μ < ℵ_{ω·2} has a killer in V^b; in particular ℵ_{ω+1} has one;
- (iv) no cardinal μ ≤ ℵ_{ω·2} is a witness for ℵ_1 in V^b.

*Inputs.* All of them are proved results with referee records, or literature:
- (1) [G] Theorem 9.11 (= 8.26.1D) and the lemmas in its dependency chain, as proved in their files, with the referee
  records of [G] 9.14. Also [OPP10] Prop 10.1 (round 16: HOLDS), which B.7 uses. All of them are read over any W that
  satisfies B.9's hypotheses; B.9 (a), (b) verifies that this reading is legitimate.
- (2) The literature (L) of [H] §2.5, without [LIT-CF] (§7 II).
- (3) The refereed working notes behind [H] Theorem A (i)–(ii) (§7 III).

*Proof.* As in §7: (i) is B.1; (ii) is B.5 with B.6 (e); (iii) is B.3 and B.7; (iv) is B.8. The only change is that
B.5, and B.7's use of [OPP10] 10.1, are now modulo B.4 and B.9 instead of (Red). ∎

### 9.6 Flags for other folders

These folders were not edited. The flags are for p1175guess (GUESS.md) and p1175h (README.md). F1 is a definitional
error in README, off §9's path. The others are wording or citation points. None affects a conclusion.
- **F1 (README §2.3, README:230–231; cited by [G] 9.1 at G:3873).** README defines t ∈ N^{LHR}_β iff t < β and
  sup(C_β ∩ t) < min C_t, "as in [F, §2]". But [F] §2 ([F]:189) and [GLOBAL] (GLOBAL:472) have
  N^{LHR}_β = {α ∈ C_β : min C_α > sup(C_β ∩ α) ≥ min C_β}. [FR] F.0 (FR:98–101) cites [F] §2 without stating the
  formula.
  - README's version drops "α ∈ C_β" and "≥ min C_β". So its graph is larger, and LIT-LHR as cited does not apply
    to it.
  - It is off §9's path. (W3°) and [T] 4.3 (c) use [F]'s graph, and README's own proof of the clause (README:807–809)
    already uses [F]'s form (P6-1).
  - [G] 9.1 should cite [F] §2 for G^{(i)}. README §2.3 should be corrected.
- **F2 ([G] 9.3, G:3921–3922).** "It is not λ-strategically closed ([OPP10] F3)" is unproved, and in W_η probably
  false (P5-2: L's □_η survives). Nothing uses it. A smaller point: 9.3's "from F_{ℵ_m} on" is loose. (M1) holds
  from A(ℵ_m) on, (M3) from Q(ℵ_m) on, and (M4) is not tied to a stage.
- **F3 ([G] 9.1 and 9.4D).** "z^fin_a is decided by every p with γ_p ≥ a" needs a specific choice of colouring:
  - the local pull-back d^j_ζ(v) := c^{(j−1)}_ζ(h_v(j−1)), with c^{(j−1)}_ζ the ◁-least ω-colouring of
    G^{(j−1)}↾ζ;
  - 9.1 allows any proper colouring, and [EH] 2B.1 fix F6 and Referee 12 (G:3045) record that an arbitrary choice is
    not locally determined;
  - so 9.1 should state the choice;
  - the win is unaffected, since (H1) needs only ⟨z^fin_a⟩ ∈ V*.
- **F4 ([G] 9.9B, G:4218).** "This gives elementary submodels M′_ν": only the unions M′^{(j)} are elementary
  ([T] 4.3 (a)), and only the unions are used.
- **F5 ([G] 9.9B).** 𝐱 should also list b_m, the fold coding, z^{(m)} and H_m, which 9.9E's A reads. ◁ should
  well-order some H(Θ′) with Θ′ < Θ, so that ◁ ∈ H(Θ) can go into 𝐱.
- **F6 ([G] Lemma 9.1).** It cites [G] 8.8.0, which is stated in L[K]. For W_η, cite [FR] F.3 (b) with [RE]
  3E.11B (a).
- **F7 ([G] 8.15 (c), G:1449).** It cites "[F] 7.2 (a)" for hypothesis (A). [F] Lemma 9.1 is the analogue for
  H^{(ω)}, but it too is stated in L[K], through [F] 6.3 ([F]:812–818). For W_η, cite [COF] 10.6 (Lemma 6.1's proof)
  with (G1).
- **F8 ([G] 9.6 (a)–(c)).** The ground coding covers the values in V* only because X adds no ≤ ℵ_{m−1}-sequences
  (Lemma 9.1). This should be said.
- **F9 ([G] 9.14, G:4523).** In 𝔻4 over L⁻, the [LIT-CF] dependence of W_η's (M)-inputs enters through two places:
  - [EH] 2.2 / [H] 4.11B (the rest of 𝒬);
  - [H] 3.4.

  It does not enter through "[EH] 2.5's L⁻ clause", which concerns L⁻^{𝔻4}. [EH] 2.5's label (EH:251) should also
  name the arbitrary-move profile of C(σ) for the carry to W_η.
- **F10 ([G] 9.1).** lev(u, v) is used under two conventions:
  - with i ≥ 1, in Theorem B, [U] 9.1 and the block bounds;
  - with ω_0 = ω, so that lev can be 0, in 9.4C and [RE] 3E.8A (the tags).

  The two coexist correctly, but 9.1 should state both.

### 9.7 Referee record P6-1

**Referee P6-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 20:00–20:13 CET) on §9 as first
written. It walked [G] §§9.1–9.11 independently of the tables. GUESS.md grew from 4595 to 5003 lines while it worked,
by a new §10 after line 4598, and §9's line numbers did not move. **Verdict: B.9 HOLDS WITH FIXES. No (OTHER) use of
the ground was found.**
- *Adversarial search:*
  - 8.9 (a) = [U] 9.1 uses only walk data, LIT-ρ (a) and (A);
  - 8.8 and 8.8.0 enter through [FR] 5.1 and F.3 (b);
  - no internal of [T] 4.3's proof is used;
  - □ is used only in W (9.8C–F), and (M2) only at 9.8G;
  - no killer is used (θ*_m comes from 9.8G);
  - of the C-sequences, only ⊑-coherence, LIT-LHR and SCP are used.
- *FIX, applied:* 9.2 had said that the L[K]-stated items other than 8.9 (a) are off the path, citing a grep. That was
  false: G:4192 cites "[G8] (U2)'s changes". [FR] F.4 and §5.4 use [G] 8.7, 8.8′ and (U2) "verbatim", and 3E.5″ and
  8.26D cite [LABEL] 4.2–4.3. 9.2 now has an L[K] table, with the content of each item and what replaces it. Each is
  used only for ZFC content, or in a form restated for a good ground.
- *FIX, applied:* SCP (d) is used at limit stages and in the ◁-least capture (9.9E, 9.9H). 9.3 had said "clause (a)
  only"; this is corrected. (d) is a statement clause, so (W2°) is unaffected.
- *FIX, applied:* B.9's conclusion now includes (b), [OPP10] 10.1 in W[X], which B.7 uses. §9.5's inputs list
  [OPP10] 10.1.
- *FIX, applied:* the label now names the method (a delegated walk, integrated and spot-checked) and this record.
- *FIXes, applied:*
  - 9.4D's class includes W3°, and B.9 fixes the d^j of F3 in Row's moves;
  - Θ is [T]'s, and (W1) drops the cardinal clause, which 9.11 does not use;
  - (W5°) states the rows' format;
  - (W7°) is noted to follow from (W1);
  - table gaps are filled: SCP (d), 9.9F's legality (3E.11B (b)), 3E.4 (c) (iv), §3F's Consequence, 8.24D, and
    [F] 4.1 at i = 0.
- *Stale Phase 5 text, applied:* §0's two "(Red)" sentences, B.5's "an input, not a theorem", B.5's "the commitments
  read the rows" (they read walk data only, G:3997–3998), and §7 I′'s (W2)/(W6) line. §4's "two exceptions" now
  points to §9.2's table.
- *Flags:*
  - F1 HOLDS, and it is off §9's path: README's own proof (README:807–809) uses [F]'s form. FR:98–101 only cites
    [F] §2, so GLOBAL:472 is now cited for the formula.
  - F7 is corrected: [F] 9.1 is L[K]-stated too, so cite [COF] 10.6 with (G1).
  - F2–F6 and F8–F10 HOLD.

I checked the new citations myself before applying them: U:535–557; FR:290–296; RE:2187–2188; G:3455–3459, 809–818
and 3995–3999; README:805–810; GLOBAL:471–473.

**Verdict after P6-1: B.9 HOLDS, with fixes applied. (Red) is discharged, and Theorem B (§9.5) has no
citation-level input.**

## 10. Phase 7: the bound ℵ_{ω_1} (Theorem B′)

*Written 1 Jan 2027, from 20:16 CET (STATUS P7.x). It follows the coordinator's split of the work. [RE] §3I
(Theorem 3I.1, Lemma 3I.3, Statement 3I.5) reduces the statement to (T1)–(T5). p1175reply writes the chain-side items
in [RE] §3J: the closing at each ℵ_{δ+1} with ω < δ < ω_1, and a B.9-type check of [PO]'s chain. This section does the
model side:
- B.1–B.4 at the bound ℵ_{ω_1} ((T4), and (T2)'s ℵ_ω part);
- the limit steps, at the countable limits and at ℵ_{ω_1};
- the closing (A) argument at every ℵ_{δ+1}, on the model side;
- the assembly.

Extra sources: [RE] §3I (REPLY.md:3768–4034); [PO] = PORT.md §§1, 3, 3A (Theorem P.9, Corollary P.9A).
When this section was written, [RE] §3J did not yet exist, and referee P7-1 found none at 20:26 either.*

### 10.0 Setting

Below ℵ_{ω_1}:
- The successor cardinals ≥ ℵ_1 are σ_α := ℵ_{α+1} (α < ω_1). Their order type is ω_1, σ_α⁺ = σ_{α+1}, and σ_α = ν_α⁺
  with ν_α = ℵ_α.
- The limit cardinals below ℵ_{ω_1} are the ℵ_δ with δ < ω_1 a limit. Each is singular of cofinality cf δ = ω. None
  is a fixed point, since ℵ_δ > δ. There are no inaccessibles.
- ℵ_{ω_1} is singular of cofinality ω_1.
- Every limit δ < ω_1 has the base j_0 = 1 ([T] Setting 4.0: 1 < δ and |δ| ≤ ℵ_0 ≤ ℵ_1).

**Definition B′.0 (𝔻^{ω_1}).** Work in L.
- 𝒬^{ω_1} is the full-support iteration ⟨Q(σ_α) : α < ω_1⟩.
- 𝕃^{ω_1} is the full-support iteration over L[𝒬^{ω_1}] of the levels ⟨F_{σ_α} : α < ω_1⟩. Here
  F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν) for σ = ν⁺, with every factor computed in the current model, as in Def B.0.
- The slots are [T] 2.2's, that is, README's. X_{ℵ_{δ+1}} := P^{ℵ_δ} × R^{ℵ_δ}_{J_δ} for each limit δ < ω_1, with any
  set J_δ of successor levels ([RE] 3I.1 and (K1)). X_σ is trivial at the other σ. Build(ℵ_δ) = P_Λ^{ℵ_δ} ([G5] Def
  2.5, the case cf ω). Build(ν) = B(ν) for ν regular uncountable, and Build(ℵ_0) is trivial.
- 𝔻^{ω_1} := 𝒬^{ω_1} ∗ 𝕃^{ω_1}. Every iterand is a set in its model, so 𝔻^{ω_1} ∈ L is a set forcing. V^{ω_1} := L^{𝔻^{ω_1}}.
- *Models.* M^Q_α and M_α are the models after the first α factors, as in Def B.0. Then:
  - W_{ℵ_δ} := M_δ, for δ < ω_1 a limit. This is the model just before X_{ℵ_{δ+1}}.
  - W⁺_δ := W_{ℵ_δ}[X_{ℵ_{δ+1}}][C(ℵ_{δ+1})][A(ℵ_{δ+1})], the model just before P_Λ^{ℵ_δ}.
  - V*_δ := W_{ℵ_δ}[P^{ℵ_δ} × R^{ℵ_δ,τ}_{J′}], a side model, not in the design, for any index set J′ of a chain.

𝔻^{ω_1} is 𝔻4↾ℵ_{ω_1} over L. [BD]'s L versus L⁻ remark (§1) applies verbatim.

B′.1–B′.5 use the slots only through the profile (P-X)_δ below. So they also hold for the variant with
X_{ℵ_{δ+1}} := P^{ℵ_δ} × R^{ℵ_δ,τ}, or for any mixture of the two slots. B′.6 uses Lemma 3I.3's regrouping of
coordinates, which is stated for slots P^η × R^η_{J_1}, so it is claimed for README's slots only (P7-1).

**The profiles.** They are (P-Q), (P-C), (P-A) and (P-B) of §2, at every successor σ < ℵ_{ω_1}, including the
successors of singulars. In addition:
- **(P-X)_δ** For δ < ω_1 a limit, η = ℵ_δ and λ = η⁺, over a ZFC + GCH model:
  - P^η × R^η_J and P^η × R^{η,τ}_J are (η+1)-strategically closed and of size λ;
  - their R-factors are < λ-closed.

  This is [T] 2.2 with [T] Lemma 9.3 and [EH] 2F.1 (d) for R^η_J, and [RE] 3E.11B (a) for R^{η,τ}. The R-facts use
  only two things. A union of fewer than λ conditions is a function on ≤ η vertices. And |R| = λ^η = λ under GCH.
  P^η's closure holds at every singular η ([COF] Lemma 5.4; [F] Lemma 5.1 at ℵ_ω; [T] 2.2). II plays P^η's strategy on the
  first coordinate and takes unions on the second.
- **(P-B) at ℵ_δ.** P_Λ^{ℵ_δ} is ℵ_{δ+1}-strategically closed with arbitrary moves, ℵ_{δ+2}-Knaster, and of size
  ≤ ℵ_{δ+2}. The sources are as in §2's (P-B): [G5] Lemma 4.3 in the arbitrary-move form of [H] Lemma 4.3 (a) and
  Cor 4.11.1 ([H] §3.3), [G5] Lemma 4.5 for the Knaster property, and [U]/[G5] Theorem 8.1 for the size.

*For one level* σ = ν⁺ (over a GCH model), as in §2:
- X_σ ∗ C(σ) has dense size ≤ σ;
- F_σ is (ν+1)-strategically closed, and σ⁺-c.c., with dense size ≤ σ⁺.

At σ = ℵ_{δ+1} this uses (P-X)_δ and (P-B) at ℵ_δ.

### 10.1 Cardinal arithmetic, with the limit steps

**Lemma B′.1 (ZFC, GCH, cardinals in 𝔻^{ω_1}) [PROVED modulo the profiles, [H] Lemma 3.2 and [LIT-IT]].** Every model
M^Q_α, M_α (α ≤ ω_1), and every model between two factors of one level, satisfies ZFC + GCH and has the cardinals
and cofinalities of L. The same holds for every side model V*_δ and every W⁺_δ.

*Proof.* ZFC holds because the forcing is a set forcing. Run the argument for 𝒬^{ω_1} over L, then for 𝕃^{ω_1} over
M_0 = L[G_{𝒬^{ω_1}}]. Write R_α for the first α factors, T_α for the α-th factor, N_α for the model after R_α, and
μ_α := sup_{β<α} σ_β = ℵ_α for α a limit. Induction on α ≤ ω_1, with these claims:
- (1) *Dense size.* R_α has dense size ≤ σ_α for α < ω_1, and R_{ω_1} has dense size ≤ ℵ_{ω_1+1}.
  - α = 0 is trivial.
  - Successor step: [H] 3.2 (a) gives ≤ σ_α · σ_α⁺ = σ_{α+1}.
  - Limit α: [H] 3.2 (b) and GCH in the ground give ≤ ∏_{β<α} σ_β^{σ_β} · (σ_β⁺)^{σ_β} = ∏_{β<α} σ_{β+1} ≤ μ_α^{|α|}.
    - *α < ω_1.* |α| = ℵ_0 = cf μ_α, so μ_α^{ℵ_0} = μ_α⁺ = ℵ_{α+1} = σ_α (GCH).
    - *α = ω_1.* |α| = ℵ_1 = cf μ_α, so μ_α^{ℵ_1} = μ_α⁺ = ℵ_{ω_1+1} (GCH).
- (2) *Tails.* For β < α, the factors T_γ with γ > β are (σ_β + 1)-strategically closed in their models:
  - Q(σ_γ) is σ_γ⁺-strategically closed;
  - F_{σ_γ} is (ν_γ + 1)-strategically closed with ν_γ = ℵ_γ ≥ ℵ_{β+1} = σ_β, at the successors of singulars too,
    by (P-X)_γ and (P-B).

  By [LIT-IT] (full support, any length), the rest of R_α over N_{β+1} adds no σ_β-sequences. Every factor is at
  least (ℵ_0+1)-strategically closed, so no ω-sequence of ordinals is ever added.
- (3) *Successor step.* It is B.1 (3) verbatim, at every σ_α, including σ_α = ℵ_{δ+1} with the slot X_{ℵ_{δ+1}}
  ((P-X)_δ) and Build = P_Λ^{ℵ_δ} ((P-B)). In detail:
  - F_σ adds no ν-sequences. It is σ⁺-c.c. with dense size ≤ σ⁺, so nice names give GCH.
  - The same holds for each initial part of the level, and for the factor P^{ℵ_δ} of the slot.
  - For V*_δ and W⁺_δ, use the same count with (P-X)_δ, and then (P-C) and (P-A).
- (4) *Limit step α ≤ ω_1.* Assume the claims for all N_β with β < α.
  - *Regular κ < μ_α.* The regular cardinals below μ_α are ℵ_0 and the σ_β (β < α): every limit cardinal below
    ℵ_{ω_1} is singular. Such a κ is regular in N_{β+1}, and by (2) no sequence of length < κ is added after N_{β+1}.
    So κ stays regular.
  - *μ_α.* cf^{N_0} μ_α = cf α (the same as in L, by the first pass), which is ω for α < ω_1 and ω_1 for α = ω_1. The sequence ⟨ℵ_β : β < α⟩ ∈ L stays
    cofinal. ω and ω_1 stay regular (the previous bullet, with κ = ℵ_1 = σ_0). So cf μ_α = cf α in N_α.
  - *μ_α⁺.* Suppose cf(μ_α⁺) = κ′ < μ_α⁺ in N_α. Then κ′ is regular in N_α. κ′ ≠ μ_α, since μ_α is singular by the
    previous bullet. So κ′ < μ_α. This also covers a collapse of μ_α⁺. Pick β < α with σ_β > κ′. By (2) the cofinal
    κ′-sequence lies in N_{β+1}. R_{β+1} has dense size ≤ σ_{β+1} < μ_α⁺ by (1), so it is μ_α⁺-c.c., and μ_α⁺ is
    regular in N_{β+1}. This is a contradiction.
  - *Cardinals ≥ μ_α⁺⁺.* R_α is μ_α⁺⁺-c.c. by (1).

  So every cardinal and cofinality of L is preserved. GCH at N_α:
  - *Below μ_α.* For κ ≤ σ_β with β < α, every subset of κ in N_α lies in N_{β+1} by (2), and N_{β+1} ⊨ 2^κ = κ⁺.
  - *At μ_α.* μ_α is a strong limit in N_α, so 2^{μ_α} = μ_α^{cf μ_α}.
    - For α < ω_1, cf μ_α = ω, and N_α adds no ω-sequences. So μ_α^{ℵ_0} is computed in N_0 ⊨ GCH, and equals μ_α⁺.
    - For α = ω_1, cf μ_α = ℵ_1 = σ_0. By (2) with β = 0, every ω_1-sequence of ordinals in N_{ω_1} lies in N_1.
      N_1 ⊨ GCH, so (μ_α^{ℵ_1})^{N_1} = μ_α⁺. The set of these sequences is the same in N_{ω_1}, and μ_α⁺ is still a
      cardinal there, so 2^{μ_α} = μ_α⁺.
  - *Above μ_α.* For κ ≥ μ_α⁺, nice names over a dense set of size ≤ μ_α⁺, with the μ_α⁺⁺-c.c., give
    2^κ ≤ ((μ_α⁺)^{μ_α⁺})^κ = κ⁺.

Both iterations are covered, and 𝕃^{ω_1}'s factors are computed in GCH models by the induction. ∎

*What is new compared with B.1.* There are two new cases.
- *The limit ℵ_{ω_1} has cofinality ω_1.* Both the dense-size bound and 2^{μ} = μ^{cf μ} now involve
  ℵ_1-sequences. In the 𝕃 pass these appear in the first factor A(ℵ_1), so they are counted in N_1 rather than in
  N_0. In the 𝒬 pass the first factor Q(ℵ_1) adds none.
- *The interior limits.* There are ω_1 of them, at all the countable limits, each of cofinality ω. Each is B.1's
  limit step at ℵ_ω. It uses (P-X)_δ at the level σ_δ that follows it.

### 10.2 Scheduling, killers at successors of regulars

**Lemma B′.2 (scheduling in 𝔻^{ω_1}) [PROVED from the profiles, B′.1 and [LIT-IT]].** Let σ < ℵ_{ω_1} be a successor,
and let δ < ω_1 be a limit.
- (a) *The pieces between Q(σ) and A(σ).*
  - The rest of 𝒬^{ω_1}, that is, the Q(τ) with σ < τ < ℵ_{ω_1}, is (σ⁺+1)-strategically closed. It is a set
    iteration, so [LIT-IT] applies and [LIT-CF] is not needed.
  - The levels F_τ with τ < σ have joint dense size ≤ σ (B′.1 (1)).
  - X_σ ∗ C(σ) has dense size ≤ σ. For σ = ℵ_{δ+1} this uses |X_σ| = σ ((P-X)_δ).
- (b) *(SC1).*
  - After B(ν), where σ = ν⁺ and ν is regular, come F_{σ⁺} (σ⁺-strategically closed, since X_{σ⁺} is trivial) and
    the later levels ((σ⁺+1)-strategically closed). So no subset of σ is added.
  - After P_Λ^{ℵ_δ} come F_{ℵ_{δ+2}} and the later levels, all (ℵ_{δ+1}+1)-strategically closed. So no subset of
    ℵ_{δ+1} is added.
- (c) For every successor θ < ℵ_{ω_1}, every piece after F_θ is θ⁺-strategically closed, with arbitrary moves of I
  (see §9.4). This includes every later slot X_{ℵ_{γ+1}}, which is (ℵ_γ+1)-strategically closed with ℵ_γ > θ⁺. So
  every segment of 𝕃^{ω_1} after F_θ is θ⁺-strategically closed [LIT-IT].
- (d) C(ℵ_{δ+1}) ∗ A(ℵ_{δ+1}), computed over W_{ℵ_δ}[X_{ℵ_{δ+1}}] or over any side model V*_δ, is
  ℵ_{δ+1}-strategically closed (P-C, P-A, [LIT-IT]).
- (e) *(D1), builder half.* Each Build(ρ) comes directly after A(ρ⁺) in F_{ρ⁺}, by the definition of the level.

*Proof.* B.2's proof, read on the pieces of 𝔻^{ω_1}. No argument uses a dense-size bound on a segment that contains a
deleted Q(τ) with τ ≥ ℵ_{ω_1}. ∎

**Proposition B′.3 (killers at successors of regulars) [PROVED modulo the same list as B.3, with B′.1 and B′.2 in
place of B.1 and B.2].** For every regular uncountable ν < ℵ_{ω_1}, B(ν) in F_{ν⁺} adds a killer of ν⁺, and it
survives to V^{ω_1}.

*Proof.* This is B.3's proof, that is, [H] Cor 4.12's proof read in 𝔻^{ω_1}. Here ν = ℵ_{α+1} with α < ω_1, so
ν⁺ < ℵ_{ω_1}.
- Prep(ν) after F_ν:
  - ν = ℵ_1: Lemma 4.11A with 4.11B (B′.2 (a)).
  - ν = ρ⁺: Build(ρ) comes directly after A(ν) (B′.2 (e)). Then Lemma 4.11A with Cor 4.11.1 (a) for ρ regular, and
    Cor 4.11.1 (b) for ρ = ℵ_δ, a singular of cofinality ω, with P_Λ^ρ.
  - The case "ρ singular with cf ρ > ω" does not occur. It is the only place where [H] 4.12 uses [COF 2.1–2.3].
    The only singular of uncountable cofinality at or below the bound is ℵ_{ω_1}, and ℵ_{ω_1}⁺ is not below the
    bound.
  - At ν = ℵ_{δ+1}, Lemma 4.11B needs only that X_ν ∗ C(ν) has dense size ≤ ν (B′.2 (a)).
- *Survival to B(ν).* X_{ν⁺} is trivial, C(ν⁺) is ν⁺-strategically closed, and A(ν⁺) is < ν⁺-closed. So Lemma 4.10
  applies.
- *The killer.* Theorem 4.9.
- *Survival to V^{ω_1}.* B′.2 (b) and [H] Lemma 2.7, through a set tail. ∎

### 10.3 The interface at every W_{ℵ_δ}

**Lemma B′.4 (the δ-interface) [PROVED modulo the cited lemmas' local parts, [T] 4.3 (with non-trivial slots), [EH]
2F.1–2F.2 and [LIT-IT]].** Let δ < ω_1
be a limit, η = ℵ_δ, λ = η⁺ and W = W_η = M_δ of 𝔻^{ω_1}. Then:
- **(W1)_δ** W, every side model V*_δ and W⁺_δ satisfy ZFC + GCH, with L's cardinals and cofinalities.
- **(W2)_δ** For every base j_0 of δ (1 or a successor j_0 < δ; every j_0 works, since δ is countable), W = M_{j_0}[G]
  for a level iteration for (δ, j_0) ([T] Setting 4.0) over M_{j_0}. So SCP_δ with base j_0 holds in W, in the form
  (a)–(e) of [T] Theorem 4.3, for the generic C⃗^{(i)} (i ∈ J = [j_0, δ)). This covers [PO] §1's arbitrary base
  (P7-1).
- **(W3)_δ** W is a good ground for (δ, j_0), for every base j_0 ([FR] §1):
  - GCH;
  - a well-order of H(Θ), hence, by restriction, of every H(Θ′) with Θ′ < Θ; [PO]'s chain uses only the latter, for
    a large enough Θ′ (flag F5; [RE] 3J.1, referee K: no wording change needed);
  - ⊑-coherent C⃗^{(i)} with (G1) LIT-LHR for [F] §2's graphs;
  - (G2), which is (W2)_δ.
- **(W4)_δ** □_κ holds in W, in V*_δ, in W⁺_δ and in V^{ω_1}, for every infinite cardinal κ < ℵ_{ω_1}.
- **(W5)_δ** For every successor ordinal m with 1 ≤ m < δ, and θ = ℵ_m, W has the [Elc26]-stage data H_m and z^{(m)}
  with (M3) and (M1), and (M2) (the club forms (M)^club_θ and (M^{<ω})^club_θ, and (Club-χ)(H_m)), hence (M2′). (M4)
  is definitional in V*_δ.
- **(W7)_δ**
  - X_{ℵ_{δ+1}}, and every side forcing P^η × R^{η,τ}_{J′}, have (P-X)_δ over W. In particular they add no sequence of
    length ≤ η.
  - C(λ) ∗ A(λ) is λ-strategically closed over W[X_{ℵ_{δ+1}}] and over every V*_δ (B′.2 (d)).

*Proof.*
- (W1)_δ is B′.1.
- (W2)_δ is [T] Lemma 5.1's proof, as in B.4. Fix a base j_0.
  - M_{j_0}, the model after the levels ≤ ℵ_{j_0}, satisfies ZFC + GCH, by B′.1.
  - The levels F_{ℵ_{i+1}} (i ∈ J = [j_0, δ)) are consecutive in 𝕃^{ω_1}, and no Q(τ) lies among them. So
    W = M_{j_0}[G] for ⟨F_{ℵ_{i+1}} : i ∈ J⟩. It is a full-support iteration, as Setting 4.0 requires.
  - δ is a limit and not a fixed point, and j_0 < δ with |δ| ≤ ℵ_0 ≤ ℵ_{j_0}.
  - (LI1): X_i = X_{ℵ_{i+1}} is trivial for i a successor. For i a limit it is the slot, which is
    (ω_i+1)-strategically closed with dense size ≤ ℵ_{i+1} ((P-X)_i). This is the (LI1) check for the earlier slots,
    which B.6 (d) could omit at ℵ_{ω·2}.
  - (LI2): C_i = C(ℵ_{i+1}), computed after X_i.
  - (LI3): E_i = A(ℵ_{i+1}) ∗ Build(ℵ_i). Build(ℵ_i) is B(ℵ_i) for i a successor and P_Λ^{ℵ_i} for i a limit. E_i is
    (ω_i+1)-strategically closed, ℵ_{i+2}-c.c. (A is ℵ_{i+2}-Knaster, and so is Build), and of dense size ≤ ℵ_{i+2}
    ([H] 3.2 (a); |P_Λ^{ℵ_i}| ≤ ℵ_{i+2}).
  - [T] Theorem 4.3 is stated over an arbitrary ZFC + GCH model with a well-order of H(Θ). So SCP_δ with base 1
    holds in W.
- (W3)_δ follows from (W1)_δ and (W2)_δ: LIT-LHR gives (G1) for the generic ⊑-coherent C⃗^{(i)}, and AC gives the
  well-order. This is [FR]'s Example (ii) in 𝔻^{ω_1}.
- (W4)_δ: Jensen gives a □_κ-sequence in L for every infinite κ. Every model named has L's cardinals, in particular
  κ and κ⁺ (B′.1). "Club in α", "otp ≤ κ" and coherence are absolute. This is [ADG] 13.2's proof, for every κ.
- (W5)_δ: as B.4's (W5), at θ = ℵ_m.
  - *Local part at F_θ.* [EH] 2.4 and 2A.1 (a) run over the model before A(θ) ∗ Build, using three things:
    - GCH there (B′.1);
    - [EH] 2.1 after Q(θ) and 2.3;
    - [EH] 2.2, whose two facts are B′.2 (a): the rest of 𝒬^{ω_1} is (θ⁺+1)-strategically closed, and the levels
      below θ together with X_θ ∗ C(θ) have dense size ≤ θ.

    If m = γ + 1 with γ a limit, then Build = P_Λ^{ℵ_γ}, which is of column type, as [EH] 2.4 allows. [EH] 1.3 holds
    from A(θ) on, and [ELC] 2.5 (b) from Q(θ) on.
  - *Survival.* Every segment after F_θ is θ⁺-strategically closed with arbitrary moves (B′.2 (c)). It is a set
    iteration, so [EH] 2.5 and 2A.1 (b) apply without [LIT-CF].
  - Cor 2.6 and [OPP7] 7.2 are derived from the club forms in the same model.
  - At infinite m, this rests on [EH] 2F.1's check that none of the [EH] items uses θ = ℵ_m with m < ω
    (EHFULL:1085). That check is an input here, not a parallel statement. (M4) at a general η is [EH] 2F.2.
- (W7)_δ: (P-X)_δ over W, which satisfies GCH by B′.1. Then B′.2 (d). ∎

**Corollary B′.5 ((T2) at ℵ_ω: the ℵ_ω chain in 𝔻^{ω_1}) [PROVED modulo [G] Theorem 9.11 and its cited lemmas as
proved, [OPP10] 10.1, B′.4 and B.9].** In every side model V*_ω = W_{ℵ_ω}[P^{ℵ_ω} × R^{ℵ_ω,τ}] of 𝔻^{ω_1}, Row wins
𝔊^{T,W}_{ℵ_ω} with fixed moves, and [OPP10] 10.1 (H0)–(H6) hold.

*Proof.* B′.4 at δ = ω gives B.9's hypotheses for W = W_{ℵ_ω} of 𝔻^{ω_1}:
- (W1) is (W1)_ω.
- (W2°) is the statement part of (W2)_ω.
- (W3°) is contained in (W3)_ω.
- (W4°) is (W4)_ω at the κ = ℵ_m.
- (W5°) is (W5)_ω at the finite m ≥ 1.
- (W7°) is (W7)_ω.

Then apply B.9 (a) and (b). ∎

This is the B.4 re-run that [RE] 3I.5 (T2) asks for. It uses no fact about 𝔻^b: W_{ℵ_ω} of 𝔻^{ω_1} follows the
longer 𝒬^{ω_1}, and B′.4 is proved for it directly.

*For ω < δ < ω_1.* (T1)_δ is [PO] Theorem P.9 at ℵ_δ, with S2–S4 ([PO] §Q, [G] §10). It is stated in 𝔻4 over L⁻.
(T2)_δ is its reading over W_{ℵ_δ} of 𝔻^{ω_1}. That reading is legitimate if [PO]'s chain uses W_{ℵ_δ} only through
(W1)_δ–(W5)_δ and (W7)_δ, which hold by B′.4. Checking that it does is [RE] §3J's B.9-type check (p1175reply). [PO]
P.9's own input list ((i)–(iv)) names exactly these kinds of fact:
- the good ground, SCP_δ, LIT-ρ and LIT-LHR ((ii));
- (M1)–(M4) and □ at the star levels ((i), with S2);
- GCH and the profile of the side forcing ((iv)).

If the check finds a further use, it has to be added to B′.4.

### 10.4 Closing (A) at every ℵ_{δ+1}, on the model side

**Proposition B′.6 (closing (A) in 𝔻^{ω_1}) [PROVED modulo [RE] Lemma 3I.3 (referee J), [H] Theorem 7.11 at cf ω
(modulo [G5] §§4–7; GS-R1), [H] Lemmas 2.7–2.8, [G] Lemma 2.1, B′.1, B′.2 and B′.4].** Let δ < ω_1 be a limit,
η = ℵ_δ, and let J′ be an index set of successor levels. Suppose that, over W_η of 𝔻^{ω_1},

  ⊩_{P^η × R^{η,τ}_{J′}} "Row wins 𝔊^{T,W}_η with the fixed moves".

Then LH^0(η) holds in W⁺_δ, and ℵ_{δ+1} has a killer in V^{ω_1}.

*Proof.*
- *LH^0(η) in W⁺_δ.* Apply Lemma 3I.3 with J_1 = J_δ (the slot's index set) and J_2 = J′. Its inputs hold over this
  W_η:
  - the product lemma (ZFC);
  - [H] Lemma 2.8 and [G] Lemma 2.1;
  - the slot's (η+1)-strategic closure and the < λ-closure of its R-factor ((P-X)_δ, B′.4 (W7)_δ);
  - the λ-strategic closure of S = C(λ) ∗ A(λ) over W_η[X_λ] (B′.2 (d));
  - GCH (B′.1).

  3I.3's statement and proof refer only to W_η, the generics over it and these profiles. So they hold for W_η of
  𝔻^{ω_1}.
- *The killer.* W⁺_δ ⊨ ZFC + GCH (B′.1). By [H] Theorem 7.11 at cf ω, P_Λ^η forces a killer of ℵ_{δ+1}. At cf ω its
  builder and trial lemma are [G5]'s, so [COF] 2.1 and 2.3 are not needed. P_Λ^η is Build(η) in F_{ℵ_{δ+1}}, over
  W⁺_δ.
- *Survival.* By B′.2 (b), nothing after P_Λ^η adds a subset of ℵ_{δ+1}. So the killer survives to V^{ω_1} by [H]
  Lemma 2.7, through a set tail, without [LIT-CF]. ∎

At δ = ω this is Remark B.6′ at the new bound, with Lemma 3I.3 in place of [OPP10] 10.2. Its hypothesis is B′.5. For
ω < δ < ω_1 its hypothesis is (T1)_δ + (T2)_δ. [RE] §3J's closing at ℵ_{δ+1} should agree with B′.6 on the model
side. B′.6 uses nothing about [PO]'s rows beyond the hypothesis.

### 10.5 The assembly

**Theorem B′ (the bound ℵ_{ω_1}) [PROVED modulo its listed inputs below; no open input. Phase 8 update: (T2)_δ, the
one input open when this section was first written, is [RE] Theorem 3J.1 with Proposition 3J.2 ((Red)_δ), refereed
by referee K (CORRECT WITH FIX, fixes applied; 10.7)].** Let
𝔻^{ω_1} = 𝔻4↾ℵ_{ω_1}, with README's slots (Definition B′.0). It is a set forcing in L. In V^{ω_1} = L^{𝔻^{ω_1}}:
- (i) ZFC + GCH hold, with the cardinals and cofinalities of L, and so in every intermediate model (B′.1);
- (ii) every successor μ with ℵ_2 ≤ μ < ℵ_{ω_1} has a killer;
- (iii) no cardinal μ ≤ ℵ_{ω_1} is a witness for ℵ_1.

*Proof.*
- (i) is B′.1.
- (ii) The successors in [ℵ_2, ℵ_{ω_1}) are of two kinds:
  - ν⁺ with ν regular uncountable: B′.3;
  - ℵ_{δ+1} with δ < ω_1 a limit: B′.6. Its hypothesis is B′.5 for δ = ω, and (T1)_δ + (T2)_δ for δ > ω.
- (iii) is B.8 in V^{ω_1} with κ = ℵ_{ω_1}, using (ii).
  - B.8 is stated for an arbitrary limit cardinal κ.
  - The limit cardinals μ ≤ ℵ_{ω_1} are the ℵ_δ (δ < ω_1 a limit) and ℵ_{ω_1} itself.
    - For ℵ_δ, take μ_n = ℵ_{δ_n+2} (n < ω), with δ_n increasing and cofinal in δ.
    - For ℵ_{ω_1}, take μ_i = ℵ_{i+2} (i < ω_1).

    All the μ_i are successors in [ℵ_2, ℵ_{ω_1}) (corrected after P7-1).
  - The disjoint unions are formed in V^{ω_1}.
  - ℵ_{ω_1+1} needs no killer for a statement about cardinals ≤ ℵ_{ω_1}, and 𝔻^{ω_1} builds none. ∎

*Inputs.*
- **(T1)_δ, ω < δ < ω_1.** This is [PO] Theorem P.9 at ℵ_δ, which is written, in 𝔻4 over L⁻. Its records:
  - [PO] referees 1 and 2;
  - S2 = [PO] §Q, whose Referee 3 found no failing step;
  - S3–S4 = [G] §10, whose Referee 18 found nothing wrong and no gap, with label fixes applied.
- **(T2)_δ, ω < δ < ω_1: [RE] Theorem 3J.1**, with **[RE] Proposition 3J.2 = (Red)_δ** (referee K). This is the
  reading of (T1)_δ over W_{ℵ_δ} of 𝔻^{ω_1}, through a B.9-type check against B′.4's δ-interface. (It was the one open
  input when this section was first written, at 20:26, before [RE] §3J existed.)
  - 3J.1: over W = W_{ℵ_δ} of 𝔻^{ω_1}, with J* the successors in (1, δ) and X^τ = P^η × R^{η,τ}_{J*},
    ⊩_{X^τ} "Row wins 𝔊^{T,W}_η with the fixed moves (z^{ρK}, T^M_η, 𝒲)". This is B′.6's hypothesis with J′ = J*.
  - 3J.2: [PO]'s chain uses W only through weakenings (W1°)_δ–(W5°)_δ, (W7°)_δ of B′.4's items. There is no (OTHER)
    use, and B′.4 needs no new item and, by referee K, no wording change: (W3)_δ gives (W3°)_δ by restriction, for a
    large enough Θ′ < Θ.
  - The [LIT-CF]-dependent inputs of [PO]'s chain are all replaced in 𝔻^{ω_1} ([RE] 3J.5): Q.2's use of README 3.4
    by B′.1 and (W4)_δ; [G] 10.1 (X3)'s use of README 3.4 by (W1)_δ; [EH] 2F.1's class tail by (W5)_δ's set-tail
    proof (REPLY.md:4441–4445).
- **ℵ_ω:** [G] Theorem 9.11 with its cited lemmas and [OPP10] 10.1, as proved and refereed ([G] 9.14). They are read in
  𝔻^{ω_1} by B.9 and B′.4 (B′.5).
- **Closing:** [RE] Lemma 3I.3 (referee J); [H] Theorem 7.11 at cf ω (modulo [G5] §§4–7); [H] Lemmas 2.7–2.8; [G]
  Lemma 2.1. [RE] Corollary 3J.3 is the closing at every ℵ_{δ+1} (B′.6 with 3J.1, or with B′.5 at δ = ω); its
  cross-check against 3I.3's proof finds B′.6's list complete (referee K: CORRECT).
- **(T4)**, **(T5)**, the profiles and B.3's list:
  - B′.1–B′.4, with [T] Theorem 4.3 for level iterations with non-trivial slots (Setting 4.0 allows them), and [EH]
    2F.1–2F.2 for (W5)_δ at infinite levels;
  - the list (L) of [H] §2.5 without [LIT-CF] and without [COF 2.1];
  - the working notes behind [H] Theorem A (i)–(ii) (§7 II–III);
  - (P-X)_δ via [T] 2.2 and 9.3, [EH] 2F.1 (d) and [RE] 3E.11B (a);
  - (P-B) at ℵ_δ via [G5] 4.3 and 8.1.
- **Not needed:**
  - [LIT-CF] and class forcing: B′.1–B′.6 are set forcing, and 3J.5 replaces every [LIT-CF]-dependent input of
    [PO]'s chain (above);
  - [FR2] D.0's V[K] grounds (i)–(ii), [FR] F.5's V[K], [EH] §§3–7 (the L[K] line), closing (B) and [OPP10] 10.1 at
    ℵ_δ ([RE] Remark 3J.4, referee K). D.0 is a setting for fixed points only, and in the full refutation every chain
    runs over W_η of 𝔻4, which is D.0 (iii);
  - [COF 2.1–2.3], since no singular of uncountable cofinality has its successor below the bound;
  - §3H (fixed points), since there are none below ℵ_{ω_1};
  - closing (B) and [G5] Theorem 8.1's consumer side, since closing (A) is used throughout.

*Relation to [RE] 3I.5.* The items of 3I.5 stand as follows:
- (T4) is B′.1–B′.3.
- (T2)'s ℵ_ω part is B′.5.
- (T3) under option (A), on the model side, is B′.6 at every δ.
- (T5) is the same as in §7.
- (T1)_δ + (T2)_δ for ω < δ < ω_1 are [RE] 3J.1–3J.2. So no item of 3I.5 remains open (Phase 8 update).

### 10.6 Referee record P7-1

**Referee P7-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 20:18–20:29 CET) on §10 as first
written. **Verdict: §10 HOLDS WITH FIXES. No mathematical step fails. One sentence was false, and the rest of the
fixes were scope, input list and attribution.** All of them are applied.
- *B′.1:* HOLDS. The referee checked:
  - the dense size at the countable limits and at ω_1;
  - the full-support tails;
  - the cofinalities, where it searched for a collapse at ω_1, ℵ_{δ+1}, ℵ_{ω_1}, ℵ_{ω_1+1} and above, and found none;
  - GCH at ℵ_{ω_1} (ω_1-sequences in N_1);
  - V*_δ and W⁺_δ.

  NITs, applied: cf^{N_0} in place of cf^L, and the 𝒬 pass's first factor.
- *B′.4:*
  - (W2)_δ (LI1) and (LI3) at limit i, and [T] 4.3 with non-trivial slots, HOLD.
  - (W2)/(W3) were stated for base 1 only, while [PO] §1 allows any base: HOLDS WITH FIX. They are now stated for
    every base j_0, by the same proof over M_{j_0}.
  - (W4)_δ HOLDS, singular κ included.
  - (W5)_δ HOLDS WITH FIX. At infinite levels it rests on [EH] 2F.1's check (EHFULL:1085), which is now cited as an
    input, with [EH] 2F.2 for (M4).
  - (W7)_δ HOLDS.
- *B′.5, B′.6:* HOLD. NIT, applied: the "variant or mixture" sentence is now restricted to B′.1–B′.5, since B′.6
  uses 3I.3's regrouping for README's slots.
- *Theorem B′:* coverage HOLDS. The sentence on B.8's cofinal sequences FAILED: μ_i = ℵ_{i+2} (i < ω) is cofinal only
  in ℵ_ω. It now uses ℵ_{δ_n+2} with δ_n ↑ δ. B.8's proof was unaffected.
- *Input list:* HOLDS WITH FIX, applied.
  - (T1)_δ is written: [PO] P.9, S2 = [PO] §Q (Referee 3: no failing step), and S3–S4 = [G] §10 (Referee 18: nothing
    wrong). It is separated from (T2)_δ, which was then the one open input (p1175reply, [RE] §3J, not yet written; now [RE] 3J.1–3J.2, see 10.7).
  - [T] 4.3 with slots and [EH] 2F.1–2F.2 are listed.
  - (L) is now "without [LIT-CF] and [COF 2.1]".
  - "[LIT-CF] not needed" is conditioned on (T2)_δ replacing [PO] Q.2's README 3.4 (PORT:719) by B′.1 and (W4)_δ.
- *B′.2, B′.3, (P-X)_δ, (P-B) at ℵ_δ:* HOLD. The [COF 2.1–2.3] cases are vacuous. NIT, applied: (P-B)'s sources are
  now as in §2.

I checked PORT:717–720, README:255–259, EHFULL:1083–1086, and the verdict lines of [PO] Referee 3 and [G] Referee 18
before applying the fixes.

**Verdict after P7-1: B′.1–B′.6 HOLD, with fixes applied. Theorem B′ is PROVED modulo (T2)_δ for ω < δ < ω_1 and the
listed inputs.** (Superseded in 10.7: (T2)_δ is now [RE] 3J.1–3J.2.)

### 10.7 Phase 8 update: [RE] §3J and referee K

*Recorded 1 Jan 2027, about 20:50 CET, from REPLY.md §3J (4035–4446) and its referee record (4985–5004).*
- **Referee K** (p1175reply's blind referee of [RE] §3J; Claude Opus 5.5; read-only, no web; about 20:33–20:44, on
  §3J as frozen at 20:32). It found no use of the ground outside 3J.2's hypotheses, no mathematical error, and no gap
  that breaks the argument. It sampled 14 table entries against the sources, and all were consistent. Verdicts: 3J.1,
  3J.2, 3J.4, 3J.5 CORRECT WITH FIX; 3J.3 CORRECT. All fixes were applied in [RE].
- Fixes that touch this file:
  - (W3°)_δ needs Θ′ large enough that H(Θ′) contains X^τ, the names and the witnesses. (W3)_δ gives it by
    restriction, so B′.4 needs no wording change. (My Phase 8 parenthesis in (W3)_δ only records this.)
  - (W5°)_δ keeps B.9's row format D_β = β × ω_m → E* ⊆ ω.
  - Two flags carry over to η, and neither is a new hypothesis: B.9's F3 (the local choice of the d^b_ζ), and the
    first half of F5 (H_m, b_m, z^{(m)} and the fold coding lie in [G] 10.5 (c)'s 𝐱).
  - 3J.2's label: the ℵ_ω items inherited from B.9 were classified by transfer, not re-walked.
- **Consequence.** Theorem B′ is PROVED modulo its listed inputs, with no open input. In L^{𝔻^{ω_1}}, a set forcing
  over L, ZFC + GCH hold and no cardinal ≤ ℵ_{ω_1} is a witness for ℵ_1. The inputs are the refereed working-note
  results listed in 10.5 and the literature (L) without [LIT-CF] and without [COF 2.1].
- *Reader note for p1175i.* Cite 3J.1 for (T2)_δ, 3J.2 for (Red)_δ, 3J.3 for the closing at every ℵ_{δ+1}, 3J.4 for
  the "not needed" list, and 3J.5 for the [LIT-CF] discharge.

## 11. Phase 8: the conditional full assembly (Theorem C)

*Written 1 Jan 2027, from 20:35 CET (STATUS P8.x). Its purpose is to find hidden gaps early. It assembles the full
class-length design 𝔻4, proves everything except the hypothesis at the singulars of uncountable cofinality, and lists
what remains.

Extra sources: [H] = ../../p1175h/README.md, the sixth follow-up, with Lemma 3.4, Cor 4.12, §§3.3, 7.11, 8.10, 9,
10; [RE] 3G.7, §3I and §3J (REPLY.md:3312–3374, 3768–4034, 4035–4446); [PO] §§4, Q, 5 (PORT.md:526–675, 980–1062);
[EH] §§2G–2H (EHFULL.md:1635–1905, referees 7 and 8); [COF] §2; [T] 12.3; [G] §10 (GUESS.md:4629 ff.).*

### 11.0 Setting

Let L⁻ = L_{κ_0}, where κ_0 is the least inaccessible of L, and L⁻ = L if there is none. Let 𝔻4 be [H] Definition 3.3.
It consists of the class iteration 𝒬 over L⁻, then 𝕃ev over L⁻[𝒬], with [T] 2.2's slots:
- P^η × R^η_{J_η} at non-fixed singulars;
- P^η at fixed points, or P^η × R^η_{J_η} in the variant 𝔻4^R.

Put V* = (L⁻)^{𝔻4}. W_η and W_η⁺ are as in [H] Def 3.3.

*"L^{𝔻4}" means (L⁻)^{𝔻4}.* The design is defined over L⁻, which has no inaccessibles, so every regular uncountable
cardinal is a successor ([H] §1.2 and §3.3, README:60, 344). If L has inaccessibles, the design over all of L would need a rule at each
inaccessible, and [H] gives none. (L⁻)^{𝔻4} is a model of ZFC whose ordinals are those of L⁻. This is the model of
[H] Theorem A. Only Con(ZFC) is needed.

**The hypothesis at a singular η of uncountable cofinality: "Row wins 𝔊^{T,W}_η with fixed moves".** It has three
forms. Each of the first two implies the third (Lemma C.2).
- **(H^slot_η)** Row has a winning strategy in 𝔊^{T,W}_η with fixed moves in W_η[X_{η⁺}]. This is the coordinator's
  form. It is a special case of [H]'s LH^free / LH^glob (README:1760–1767), which ask for any Row winning strategy.
- **(H^side_η)** For some index set J′ and a side forcing R^{η,τ}_{J′} of [RE] Lemma 3I.3's kind, over W_η:
  ⊩_{P^η × R^{η,τ}_{J′}} "Row wins 𝔊^{T,W}_η with the fixed moves". This is what the chains deliver ([PO] Cor P.14
  at non-fixed η).
- **(H^0_η)** LH^0(η): Opponent has no winning strategy in 𝔊^{T,W}_η in W_η⁺.

The slot and side forms are not known to be equivalent. The chains give the side form.

*Where the hypothesis comes from (status, Phase 8).*
- At non-fixed η, [PO]'s reduction (Cor P.14 with Cor Q.9 (c)) gives (H^side_η) from (Clean^{fc}) and, at
  cf δ ≥ ω_2, (Clean^{nd}), modulo Q.9 (c)'s list and item B3 of 11.5.
- At fixed points, [RE] 3G.7's two residues play the same role ([EH] 2H.6 restates them in [PO]'s form). There the
  chain itself is also unwritten (C5).
- All these residues remain **OPEN, with nonempty residue sets**. A proposed sufficient condition, (Tw)
  pred_{m−1}(x) = pred_{m−1}(α) for the selected arm, was **refuted**: the FABLE18 referee refuted it through [RE]
  3D.2's early-split label (relayed by the coordinator about 20:55; not re-checked here). So Theorem C's hypothesis is
  stated as the Row win itself, and not as (Cap^{sel}) + (Tw).

### 11.1 The class-length design: ZFC, GCH, and the limit steps

**Lemma C.1 (ZFC, GCH and cardinals in 𝔻4, with the limit steps in general form) [PROVED modulo [LIT-CF], [LIT-IT],
[H] Lemma 3.2 and the profiles, including the profile of P_Λ^ν at cf ν > ω ([H] §3.3, Cor 4.11.1 (b)); this is [H]
Lemma 3.4 (T-R1: HOLDS) with its limit step written out; referee P8-1: HOLDS WITH FIX, applied].** V* and every intermediate model, W_η, W_η[X_{η⁺}] and W_η⁺ included,
satisfy ZFC + GCH and have the cardinals and cofinalities of L⁻. So does every side model
W_η[P^η × R^{η,τ}_{J′}].

*Proof.*
- *ZFC.* This is [LIT-CF], used twice: for 𝒬 over L⁻, and for 𝕃ev over ⟨L⁻[G_𝒬], G_𝒬⟩. Both are full-support
  class iterations of progressively strategically closed pieces: the tail after the factor at σ is
  (σ+1)-strategically closed. [LIT-CF] also gives that every set of the extension is added by a set initial segment.
  So every statement about a given cardinal κ is decided by an initial segment R_{≤σ} with σ ≥ κ⁺, followed by a
  tail that adds no κ⁺-sequences.
- *The profiles.* These are [H] §3.3, at every cofinality:
  - P^ν is (ν+1)-strategically closed at every singular ν ([T] 2.2; [G] 8.10 (i)).
  - R^ν_J and R^{ν,τ}_J are < ν⁺-closed of size ν⁺ ([T] 9.3; [EH] 2F.1 (d); [RE] 3E.11B (a)).
  - P_Λ^ν is ν⁺-strategically closed with arbitrary moves, ν⁺⁺-Knaster, and of size ≤ ν⁺⁺, over any GCH model and
    whether or not Row wins there ([H] §3.3, README:354–364, "P_Λ^ν is defined over any GCH model; only its effect
    depends on whether Row wins there"; Cor 4.11.1 (b)). At cf ω this is (P-B) of §2 ([G5] 4.3, 4.5, [U]/[G5] 8.1).
    At cf ν > ω the builder is [COF] 2.1–2.3's. The size bound is [U]/[G5] 8.1's count of conditions under GCH, which
    does not use the cofinality; [COF] 2.1 states only closure and Knaster, and only under the Row-win hypothesis,
    so I cite [H] §3.3 for the profile.
  - Q, C, A and B are as in §2.
- *Successor steps.* These are B.1 (3), verbatim, at every successor σ = ν⁺, whatever the cofinality of ν.
- *Limit step at a limit cardinal μ.* μ is singular of some cofinality θ < μ, and it may be a fixed point. Let R_{<μ}
  be the initial segment of the factors at the successors σ < μ, and N_{<μ} its extension. Assume the claims below μ.
  - *Dense size.* [H] 3.2 (b) has ≤ μ factors, each contributing ≤ τ^τ·(τ⁺)^τ = τ⁺ < μ. So the bound is
    μ^μ = μ⁺, computed in the ground of the iteration (L⁻, resp. L⁻[G_𝒬]), which has full GCH, as in B.1 (4) and
    B′.1 (4). (GCH below μ alone would not give this at cf μ = ω.) This also covers fixed points, where there are μ
    factors.
  - *Regular κ < μ.* Such a κ is ℵ_0 or a successor σ < μ. It is regular after the factor at σ, and later factors add
    no sequences of length < σ⁺.
  - *μ.* cf μ = θ is preserved: θ is a regular κ < μ, and the L⁻-cofinal sequence of length θ stays cofinal. So μ
    stays singular.
  - *μ⁺.* Suppose cf(μ⁺) = κ′ < μ⁺. Then κ′ is regular, so κ′ < μ. Pick a successor σ ∈ (κ′, μ). The cofinal
    κ′-sequence is added by R_{≤σ}, since the rest adds no σ-sequences. R_{≤σ} has dense size ≤ σ⁺ < μ, so μ⁺ is
    regular after it. This is a contradiction, and it also excludes a collapse of μ⁺.
  - *GCH at μ.* μ is a strong limit, so 2^μ = μ^θ. Every θ-sequence of ordinals is added by R_{≤θ}, or by nothing if
    θ = ω, since the rest adds no θ-sequences. That model satisfies GCH, so μ^θ = μ⁺ there, and the set of θ-sequences
    is the same in N_{<μ}. Hence 2^μ = μ⁺.
  - *Above μ.* Nice names over a dense set of size ≤ μ⁺ with the μ⁺⁺-c.c.
- *The class tails.* The tail after the factor at σ adds no σ-sequences: [LIT-IT] for its set initial segments and
  [LIT-CF] for the union. So each fact above, proved in N_{<μ} or N_{≤σ}, holds in V*. ∎

The countable-cofinality instances are B.1 (4) and B′.1 (4). The cofinality-ω_1 instance is B′.1 (4) at ℵ_{ω_1}.
Nothing in the limit step depends on θ beyond "θ is regular and θ-sequences are added by R_{≤θ}".

### 11.2 Closing at uncountable cofinality

**Lemma C.2 (closing at cf η > ω) [PROVED modulo [RE] Lemma 3I.3 (referee J), [H] Lemmas 2.7–2.8, [G] Lemma 2.1,
[H] Theorem 7.11 (modulo [G5] §§4–7 and [COF] 2.1, 2.3; GS-R1, F-R2 "for every cofinality"), C.1 and [LIT-CF];
referee P8-1: HOLDS].**
Let η be singular of any cofinality, fixed or not, and λ = η⁺.
- (a) (H^slot_η) ⇒ (H^0_η). Row's strategy survives S = C(λ) ∗ A(λ), which is λ-strategically closed
  ([H] §3.3), to W_η⁺ ([H] Lemma 2.8). A Row winning strategy excludes an Opponent one.
- (b) (H^side_η) ⇒ (H^0_η). This is Lemma 3I.3 with J_1 = J_η (J_1 = ∅ for the slot P^η at fixed points) and
  J_2 = J′.
- (c) (H^0_η) ⇒ η⁺ has a killer in V*. W_η⁺ ⊨ ZFC + GCH (C.1). By [H] Theorem 7.11, P_Λ^η forces a killer of λ. It
  survives to V* by (SC1) and [H] Lemma 2.7, whose class case uses [LIT-CF].

*3I.3 does not use cf η = ω.* Each step of its proof (REPLY.md:3893–3940) was checked at uncountable cofinality:
- *The regrouping Q_K ↪ Q_{K′} × Q_{K″}.* Equal domains and padding with constants; cofinality-free.
- *Closure.* A union of fewer than λ conditions with domains of size ≤ η has a domain of size ≤ η, at every
  cofinality. |E| = λ^η = λ under GCH, since η < cf λ.
- *"W_η[G_X] adds no ≤ η-sequences."* P^η is (η+1)-strategically closed at every cofinality (C.1's profiles).
- *S λ-strategically closed; the product lemma; [H] 2.8; [G] 2.1.* None of them mentions cf η. [H] 2.8's proof uses
  only that R adds no < λ-sequences, and that II has a strategy at the limits of a λ-length play. [G] 2.1 uses only
  H(λ)^W = H(λ)^V.
- *The side forcing.* 3I.3 needs a side forcing "of the same kind": entries ⟨π_m(v)⟩_{m∈J_2} and ω-valued anti-tags,
  with domains in [λ]^{≤η}. [PO]'s R^{η,τ} at cf δ > ω ([PO] §1) is of that kind.

*7.11 at cf > ω.* [H] 7.11 is stated for "η singular of any cofinality" (README:1259–1264). Its builder and trial
lemma at cf θ > ω are [COF] 2.1–2.3: the graph order Q_η with tops of cofinality θ, and phases Φ_ξ (ξ < θ). These are
refereed in [COF] (R1: "Theorem 2.1/Lemma 2.3 … every use of …") and in [H] (F-R2). So closing (A) needs nothing at
cf > ω beyond [COF] 2.1–2.3, which are PROVED and refereed inputs, not open items.

### 11.3 The interface at a singular of uncountable cofinality

**Lemma C.3 (the interface at a non-fixed singular of any cofinality, in 𝔻4) [PROVED modulo the same inputs as B′.4,
with [H] Lemma 3.4 (C.1) in place of B′.1, and [LIT-CF] for the rest of 𝒬 and for the class tail; referee P8-1:
HOLDS WITH FIX, citations applied].** Let η = ℵ_δ be
singular and non-fixed, of any cofinality, and let j_0 be a base of δ. Then (W1)_η–(W5)_η and (W7)_η of B′.4 hold
for W_η of 𝔻4 over L⁻.

*Proof.* B′.4's proof, with these changes:
- (W1)_η is C.1.
- (W2)_η: the model V after the levels ≤ ℵ_{j_0} is a class-generic extension of L⁻, and satisfies ZFC + GCH by C.1.
  The levels from ℵ_{j_0+1} to η form a set forcing over V, and they are consecutive. So W_η = V[G] for a level
  iteration for (δ, j_0). (LI1) at the limit coordinates i < δ is the profile of the slot at ℵ_i, whatever cf i is.
  (LI3) at limit i uses P_Λ^{ℵ_i}, with [COF] 2.1's profile when cf i > ω. [T] Setting 4.0 and Theorem 4.3 put no
  condition on cf δ: "δ is a limit ordinal that is not a fixed point".
- (W4)_η: Jensen's □_κ holds in L⁻ for every κ, and it is preserved (C.1).
- (W5)_η: B′.4's (W5)_δ, at every successor θ = ℵ_m < η, with two changes. In [EH] 2.2 the rest of 𝒬 is now a class
  iteration, (θ⁺+1)-strategically closed by [LIT-CF]. In the survival, the segments after F_θ form a class iteration,
  so [EH] 2.5 and 2A.1 (b) are used with [LIT-CF] (as [EH] itself does, EHFULL:1111–1112). The tail's builders
  P_Λ^x with cf x > ω are x⁺-strategically closed with arbitrary moves ([H] §3.3, README:362–364), which the
  survival play needs. Build(ρ) at θ = ρ⁺ with
  cf ρ > ω is P_Λ^ρ of [COF] 2.1, which is θ-small of column type by [H] Cor 4.11.1 (b) "at every cofinality". The
  ordinal-m check is [EH] 2F.1 (EHFULL:1085).
- (W7)_η: the profiles of C.1. ∎

*Where C.3 is and is not needed.*
- Theorem C is stated in 𝔻4 itself, and so are the chains ([G] 9.11, [PO] P.9 and P.14, [RE] §3H). So no transfer,
  and hence no B.9-type check, is needed for Theorem C.
- C.3 lists the ground facts available to a future chain at cf > ω. A B.9-type check becomes necessary only if that
  chain is to be read in a truncation (for example below φ_0 or ℵ_{ω_2}). Then the check is against C.3, or against
  B′.4 in the truncation.
- At fixed points of cf > ω, the SCP is [T] Theorem 12.3, "at every fixed point below the least weakly
  inaccessible", which over L⁻ covers all of them. The ground there is W_η of 𝔻4, the cf > ω analogue of [FR2]
  D.0 (iii). D.0 itself is a setting for cf-ω fixed points only ([RE] 3J.4 (a), REPLY:4383). No chain exists there
  yet, so
  I do not write the interface for fixed points. It is item C7 of 11.4.

### 11.4 Theorem C

**Theorem C (the conditional full assembly) [PROVED modulo the hypothesis and the inputs listed below; referee P8-1:
HOLDS].** Assume that Row wins 𝔊^{T,W}_η with fixed moves at every singular η of uncountable cofinality, fixed or
not, in the form (H^slot_η) or (H^side_η); by C.2 the weaker form (H^0_η) is all that is used. Then, in V* = (L⁻)^{𝔻4}:
- (i) ZFC + GCH hold, with the cardinals and cofinalities of L⁻;
- (ii) every successor cardinal μ ≥ ℵ_2 has a killer;
- (iii) no cardinal is a witness for ℵ_1.

*Proof.*
- (i) is C.1.
- (ii) Write μ = ν⁺ with ν ≥ ℵ_1. In L⁻ every uncountable ν is regular (a successor) or singular (a limit).
  - *ν regular uncountable.* [H] Cor 4.12. If ν = ρ⁺ with ρ singular of cf ρ > ω, its Prep comes from P_Λ^ρ through
    Cor 4.11.1 (b), modulo [COF] 2.1–2.3. P_Λ^ρ is forced whether or not Row wins at ρ, and Prep uses only its column
    type. So this case does not depend on the hypothesis.
  - *ν singular of cofinality ω.* [RE] Theorem 3I.1 (c), with (a), (b):
    - [G] 9.11 and 9.12B at ℵ_ω;
    - [PO] P.9 and P.9A at the other non-fixed points, with S2–S4 ([PO] §Q; [G] §10);
    - [RE] 3H.6 and 3H.7 at fixed points;
    - closing (A) by Lemma 3I.3, and the killer by [H] 7.11 at cf ω ([G5] §§4–7).
  - *ν singular of uncountable cofinality.* The hypothesis, then C.2 (c).
- (iii) [H] Lemma 9.0 in V*, modulo [LIT-ℵ1]. The limit cardinals are handled by disjoint unions of killers. ∎

*Inputs of Theorem C, other than the hypothesis.* Each is proved and refereed in its file, or is literature.
- C.1 = [H] Lemma 3.4 (T-R1), with [LIT-CF], [LIT-IT] and the profiles, including [COF] 2.1 (R1).
- [H] Cor 4.12 (E-R1, T-R1), with [COF] 2.1–2.3 at ν = ρ⁺ for cf ρ > ω.
- [RE] Theorem 3I.1, with its input list 3I.6:
  - [G] 9.14;
  - [PO] P.9's list, with S2 = [PO] §Q (Referee 3) and S3–S4 = [G] §10 (Referee 18);
  - 3H.8 (referee I);
  - Lemma 3I.3 (referee J).
- C.2: [H] 2.7 and 2.8, [G] 2.1, and [H] 7.11 (GS-R1, F-R2), with [G5] §§4–7 and [COF] 2.1, 2.3.
- [H] Lemma 9.0 (GL-R1) with [LIT-ℵ1].
- The literature (L) of [H] §2.5, **with** [LIT-CF]. It is the one literature item whose theorem numbers are not
  pinned down ([H] §2.5, §11: an expert check is advised).

So, apart from the hypothesis, Theorem C has no open input. Its non-literature inputs are refereed working-note
results.

### 11.5 What remains at uncountable cofinality: the exact list

"Beyond the two residues" means beyond [PO]'s (Clean^{fc}) (O1) and (Clean^{nd}) (O2, at cf δ ≥ ω_2), and their
fixed-point analogues. These all remain OPEN with nonempty residue sets, and (Tw) is refuted (11.0). Owners are
suggestions. The coordinator reports that p1175port (non-fixed) and p1175reply (fixed points) are turning the rest
into PROVED. The list records the state at about 21:00 CET, after referee P8-1.

**A. Model side (Theorem C's proof outside the hypothesis): nothing open.**
- A1. [LIT-CF] (Friedman 2000): the class-forcing facts of C.1 and [H] 2.7. These are literature, not refereed here,
  and the theorem numbers are not pinned down. *Owner:* an external expert check, as [H] §11 advises. Below the
  bounds of Theorems B and B′ and of [H] Cor 9.3–9.4, set-forcing routes avoid it.

**B. Non-fixed η = ℵ_δ with cf δ > ω.** [PO] Cor P.14 gives (H^side_η) modulo Q.9 (c).
- B1. (Clean^{fc}) = [PO] O1: u_x = u_α on R^{fc}(x, α) for the selected arm. OPEN. *Owner:* p1175port. Its targets
  are (O1a)–(O1c). w_ν <_{m−1} x_ν suffices (P.12). (Tw) does not, since it is refuted.
- B2. (Clean^{nd}) = [PO] O2, at cf δ ≥ ω_2. OPEN. *Owner:* p1175port.
- B3. **S3 re-read at cf δ > ω with the extended folds** ([PO] Q.9 (c)). [G] §10 defines fold_m and the patterns with
  P.7′'s addresses. At cf δ > ω they are to be re-read with fold^X, P^X and [PO] Q.5 (c) in place of (X6). The count
  (X6) enters S3 at four points, and the re-reading must cover all four (GUESS:4670–4672, Referee 18):
  - 10.3 (c);
  - Definition 10.3 (pattern values < ω_m);
  - 10.4B (the patterns p_θ: Ω(D_θ) → ω_m);
  - 10.5 (e).

  [G] §10 states that its proof does not use cf δ = ω (GUESS:4679–4682), but the re-reading is not written.
  *Owner:* p1175guess with p1175port.
- B4. *Closed (referee P8-1): S4 for the rows used at cf δ > ω.* [G] Cor 10.6B holds for any rows with P.7 (a)'s
  inclusion J^ρ ⊆ J^0 (GUESS:4680–4682). P.11's rows satisfy it ("P.7 (a) holds verbatim"). So do Φ^{ρX}: [PO] Q.3,
  "What survives" (PORT:788–790), passed by PORT referee 3 and by OPP13.
- B5. The rest of Q.9 (c) is PROVED and refereed: P.9's inputs (i), (ii), (iv) read at η (S1–S2, [FR] F.4 at any
  cofinality, GCH), P.1–P.4, P.7, P.10–P.12, Q.5–Q.8, and B4. This item is for the record only.
- B6. *Watch item.* [PO] announces a §R for OPP13's N6: "the Opponent's room in §Q at cf δ > ω is exactly (Clean^{fc})
  and (Clean^{nd}), at arms with lev(w_ν, x_ν) = m" (PORT:1151–1152). §R is not written. If it proves N6, the
  hypothesis at non-fixed η reduces exactly to B1–B2 (plus B3) for these rows. *Owner:* p1175port.
- B7. *For a truncation only:* the B.9-type reading of the cf > ω chain against C.3 or B′.4. This is not needed for
  Theorem C. *Owner:* p1175reply, as for [RE] §3J.

**C. Fixed points η of cofinality θ > ω.** No chain exists yet, so the hypothesis is entirely open there. [RE] 3G.7
records what transfers for the hybrid design of [H] §7.6. [EH] §2H (Referee 8) has since moved its residues into
[PO]'s form.
- C1. [RE] 3G.7 Residue 2 (first coordinates). By [EH] 2H.6 (d), with P.11's components (t, T, X) in F^W, it would
  become R^{fc} ∪ R^{nd}_{Z,pair}, the analogue of B1 plus a pair residue. This is SKETCH in [EH] (not refereed in
  that form, and the interaction with 3G.2's other F^W entries is not re-checked). The residue itself is OPEN.
  *Owner:* p1175ehfull for the SKETCH, p1175reply for the residue.
- C2. [RE] 3G.7 Residue 1 (full blocks c_λ with cf λ > ω; these exist iff θ ≥ ω_2). With the X-device at the hybrid
  full blocks it reduces to R^{nd}_Z ([EH] 2H.6 (c), PROVED modulo (W1), (W1′), (IK) and 3G.4's first clause). R^{nd}_Z
  has the form and localisation of [PO]'s O2: lev(w_ν, x) = m, size ≤ ℵ_{m−1}, and it is empty when
  w_ν <_{m−1} x. OPEN. *Owner:* p1175reply (one capture of type (O1a) would settle B2 and C2 together).
- C3. *Partly closed.* 3G.7's ladder tag at the full blocks of countable cofinality is settled on the count and
  agreement side by [EH] 2H.3 (a), (b) (PROVED; Referee 8), and its x/α clause is 2H.3 (c), modulo (IK) and 3G.4's
  first clause. The recommended design [EH] 2H.7 was added after Referee 8 and is not refereed separately. *What
  remains:* (IK) and 3G.4's first clause at hybrid fixed points of cf > ω, as inputs to 2H.3 (c) and 2H.6 (c), and a
  referee of 2H.7. *Owner:* p1175reply (3G.4 and (IK)); p1175ehfull (2H.7).
- C4. *Closed (referee P8-1).* [EH] §2G's counts at cf > ω: 2G.6 HOLDS WITH FIX (Referee 7, EHFULL:2184–2215). It is
  an input now.
- C5. **The chain itself at fixed points of cf > ω.** This is (Cap^{sel}) at η and the assembly, i.e. [RE] 3H.1–3H.6
  at cf θ > ω, for the hybrid rows of [EH] 2H.7. It needs:
  - [T] 12.3 (SCP);
  - [COF] §§13–15 and [H] 7.17–7.18 (hybrid rows, free data);
  - the staircase with limit levels of every regular cofinality < η (3G.7's last line: (St) does not use it).

  By [EH]'s relay (2H.6), a capture with w_ν <_{m−1} x would have to be proved separately at hybrid fixed points. §3H
  is at cf ω only. Unwritten. *Owner:* p1175reply.
- C6. **Commitments (no faulty move) for the rows the chain will use.** For Lemma 7.17's hybrid rows this is [H]
  Remark 8.10 at cf η > ω, modulo [COF] 15.1 and 15.5 (C-R12). Rows changed by the chain ((T1) ladder, (T3) X-tags of
  [EH] 2H.7, P.11's first components) need the same S4-type re-check, as B4 did at non-fixed points. This is not
  (SL^T), which [H] O6 records as not delivered and which Prop 7.22 avoids. *Owner:* p1175guess (as for S4), or
  p1175reply.
- C7. The interface at fixed points of cf > ω ([T] 12.3; W_η of 𝔻4), if a truncation is ever used. *Owner:*
  p1175glob.
- C8. FABLE17's "based arms" are not used anywhere ([RE] §3I's scope line), since they are unrefereed.

**D. Nothing else was found** (confirmed by referee P8-1 against [PO] P.14, Q.9 (c) and §5, [H] O6 and Remark 8.10,
and [G] §10's cofinality note). In particular:
- killers at successors of regulars (including ρ⁺⁺ for cf ρ > ω), the builder at cf > ω, closing (A) at cf > ω, and
  the limit steps at every cofinality are proved (C.1, C.2, [H] 4.12, [COF] 2.1–2.3);
- Lemma 9.0 needs nothing at cf > ω.

*On "equivalently" in the brief.* The hypothesis is not known to reduce to the two residues alone.
- At non-fixed η, the residues B1 and B2 are sufficient, modulo the re-reading B3. They are not known to be necessary,
  and B6 would make them exactly the Opponent's room for these rows.
- At fixed points of cf > ω they do not apply as stated. After [EH] 2H.6 the fixed-point residues have the same form
  (C1, C2), so one capture of type (O1a) could serve both kinds of point. That needs C3's remaining inputs, C5 and C6.

### 11.6 Referee record P8-1

**P8-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 20:39–20:50 CET; it read §11 as first
written, with README, REPLY, PORT, GUESS, COF, TOWER and EHFULL at the cited lines; PORT, REPLY and EHFULL changed
between 20:37 and 20:44). **No ERROR.**
- **C.1: HOLDS WITH FIX.**
  - The dense-size bound was said to follow from "GCH below μ". That is false at cf μ = ω. It now uses GCH in the
    ground of the iteration.
  - The profile of P_Λ^ν was cited to [COF] 2.1. It is now cited to [H] §3.3 and Cor 4.11.1 (b), with |P_Λ^ν| ≤ ν⁺⁺
    added.
  - The rest is correct at every θ, fixed points included. Beyond the cited inputs, C.1 uses only B.1 (3), ZFC
    cardinal arithmetic, and GCH with no inaccessibles in L⁻.
- **C.2: HOLDS.**
  - 3I.3, [H] 7.11, 2.7–2.8 and [G] 2.1 use no cofinality. J_1 = ∅ is explicit in 3I.3.
  - Two fixes applied: "each implies the next" became "each of the first two implies the third"; H^slot is a special
    case of LH^free / LH^glob.
- **C.3: HOLDS WITH FIX** (citations).
  - EHFULL:1111–1112.
  - The arbitrary-move closure of the tail's P_Λ^x at cf x > ω.
  - The fixed-point ground is the cf > ω analogue of [FR2] D.0 (iii), since D.0 is for cf ω only (REPLY:4383).
  - "Not needed for Theorem C" is confirmed.
- **Theorem C: HOLDS.**
  - The case split is complete.
  - (iii) via [H] 9.0 is correct.
  - "No open input apart from the hypothesis" is accurate by the labels. [LIT-CF]'s theorem numbers are the caveat.
  - [G] 9.12B was added at ℵ_ω.
- **11.5: HOLDS WITH FIX.**
  - B4 and C4 were already closed: PORT:788–790; [EH] 2G.6 (Referee 7).
  - C3 is partly closed by [EH] 2H.3 (Referee 8).
  - C1 and C2 are restated in [EH] 2H.6's terms.
  - B3's count enters at four points.
  - [PO]'s announced §R (N6) is added as a watch item.
  - "Not equivalent" is weakened to "not known to reduce".
- **Citations.** §3I and §10 line numbers; A1's "below any bound" narrowed to the bounds proved.

I checked these sources before applying the fixes: PORT:786–791 and 1145–1152; GUESS:4668–4673; REPLY:4381–4385;
EHFULL:1110–1113, 1738–1765, 1810–1905, 2184, 2219; README:354–365.

Also applied are the coordinator's two later inputs. Referee K's clean verdict on [RE] §3J is recorded in §10.7.
(Tw) is refuted, so Theorem C's hypothesis is stated as the Row win itself (11.0).

**Verdict after P8-1: Lemmas C.1–C.3 and Theorem C HOLD, with fixes applied. Theorem C is PROVED modulo its
hypothesis (the Row win with fixed moves at every singular of uncountable cofinality) and the refereed inputs of
11.4, with [LIT-CF] as the one unpinned literature item. 11.5 is the list of what remains.**
