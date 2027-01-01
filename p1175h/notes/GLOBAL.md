# GLOBAL.md: Erdős #1175 at κ = ℵ1, global assembly over L, assuming the local pieces

Started 1 Jan 2027, 12:05 CET; this version 1 Jan 2027, 15:00 CET (after referee R1, fixes in §12; phase 2: [ELC]'s
remarks (D1)–(D7) applied, pointers to TOWER.md, §13). Labels: **PROVED** (complete argument,
self-checked, blind-refereed, see §12), **SKETCH**, **HOPE**. "PROVED modulo X" means that X is used as a black box.
The sources are cited as in the pipeline: [F] = p1175f/repo/README.md, [U] = p1175U/U.md, [D] = p1175d/repo/README.md,
[COF] = p1175cof/COF.md, [Elc26] = p1175sing/ext/elc (reviewed in p1175full/review/REVIEW-ELC.md), [R] = p1175reply,
[ELC] = p1175elc/ELC.md (re-proves (E1)–(E5), refereed), [TOWER] = TOWER.md (this folder, phase 2).

> **Superseded as a design document (15:18 CET, after p1175audit).** The live design is **𝔻4** (TOWER §2). The live
> global theorem is **TOWER Theorem 5.3**. Its hypothesis at non-fixed η is LH^free(η), Row winning 𝔊^{T,W}_η in
> W_η[P^η × R^η], with X_{η⁺} = P^η × R^η. The master open list is MAP.md.
> - 𝔻1, 𝔻1′ and 𝔻2 (§§3, 7, 9.3–9.6, 10 here) are kept only as a record: of the obstructions (§9.4 dense level,
>   §9.5 beyond-ω2) that 𝔻4 was built to avoid, and of the refereed lemmas that TOWER cites (1.1, 5.1–5.2, 6.1, §3.1
>   profiles). They are not on the path.
> - Theorem G below, for 𝔻1/𝔻1′/𝔻2, is replaced by TOWER 5.3.
> - "Q(η⁺) ∗ A(η⁺)" in its proof is 𝔻1's stage. In 𝔻4 the stage is X_{η⁺} ∗ C(η⁺) ∗ A(η⁺) ∗ P_Λ^η.

## 0. Summary

| item | status |
|---|---|
| Lemma 1.1: if every successor μ ≥ ℵ2 has a killer, no cardinal is a witness for ℵ1 | PROVED modulo [LIT-ℵ1] |
| §3: the design: stages S_σ at every successor σ; variants 𝔻1 (C-product first, the [COF] Cor 6.7 template), 𝔻1′ (S_{ℵ1} first) and 𝔻2 (C(σ) interleaved before S_σ) | definitions |
| Lemma 5.1 (K1): killers survive any forcing that adds no subsets of their size | PROVED |
| Lemma 5.2: a winning strategy for Row in 𝔊^{T,W}_η survives λ-strategically closed forcing | PROVED |
| Lemma 5.3 (K2): columns survive small forcing with few names; (S_ℵ1) survives countable forcing | PROVED |
| Lemma 5.4: small forcing of size < cf η keeps χ = η⁺, of size < η keeps χ ≥ η; χ = η⁺ unknown in between | PROVED (the first two); **superseded** by [TOWER] Lemma 1.1: dense size ≤ η keeps χ = η⁺ |
| Lemma 6.1: each design preserves ZFC, cardinals, cofinalities and GCH, also in every intermediate model | PROVED modulo [LIT-IT], [LIT-CF], profiles (E4) |
| §4: (E1)–(E4) and (E5) | **PROVED in [ELC]** (Thms 3.4, 5.1, 6.4, Cor 6.5, Prop 7.1, Cor 9.1; refereed there), in the positional form (D1); (E5)(iii) needs K^glob computed in L⁻[G_{S_ℵ1}] (D7) |
| **Theorem G (global assembly)**: under the hypotheses of §7 (now: [LIT-*], the C(σ)/P^ν/P_Λ^ν profiles, and LH^glob(η) at every singular η), no cardinal is a witness for ℵ1 in the extension of L⁻ | **PROVED modulo the listed hypotheses** |
| [TOWER]: design 𝔻4 (all Q(σ) first, then the levels X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν)); Theorem 4.3: the capture tower after a level iteration; Cor 5.2: the label layer in W_η[P^η] of 𝔻4 at every non-fixed-point singular η; Theorem 5.3 (G4); Cor 5.4 (set forcing over L below the least fixed point φ_0) | PROVED modulo the listed hypotheses; blind referee R1 in [TOWER] §8 found no FAILS, and its fixes are applied |
| Corollary G′: the same below ℵ_{ω2}, by a set forcing over L: S_{ℵ1}, then [COF] Cor 6.7's product, then the stages | PROVED modulo the same, restricted to η < ℵ_{ω2} |
| Lemmas 9.1 (P1), 9.2 (P2): the single-level capture principle survives (μ+1)-strategically closed forcing, and small c.c. forcing of size below the captured coordinates | PROVED |
| Prop 9.3: [F]'s single-level SCP_m⁺ (the capture input of Theorem R_m and of ¬(K)) survives the whole design below η, for countable frames, dense frames included | PROVED modulo the profiles |
| §9.4: the tower SCP_ω ([F] 9.2, [COF] 6.2; the capture input of Theorem D): block n captures at μ_n⁺, and the stage at μ_n has a piece of size μ_n⁺, where the (P2) argument fails. Tower versions of (P1)/(P2) are not written | observation PROVED; transport of the tower open (SKETCH/HOPE) |
| §9.5: [COF]'s beyond-ω2 obstruction (C2) in this language, and why 𝔻1 cannot avoid it | PROVED that ground capture points cannot work once a new subset of the captured index set is added (modulo a property of C⃗); repairs HOPE |
| §9.6: design 𝔻2 removes both obstructions, if the local capture theorem holds for interleaved iterations | SKETCH; for 𝔻2 itself still open (its Q(σ) sit inside the low parts and are not c.c.); realised for 𝔻4 by [TOWER] Theorem 4.3 |
| §9.7: sparse frames vs. Theorem B (which needs consecutive levels) | HOPE |

**Bottom line.**
- The global assembly itself has no obstruction. Theorem G reduces the refutation of #1175 at ℵ1 (in a
  class-forcing extension of L⁻ = L cut at its least inaccessible) to one local statement per singular η:
  **LH^glob(η): Row wins 𝔊^{T,W}_η in W_η[P^η]**, where W_η is the model of the design just before P^η. There is
  one new survival requirement (E5), of the same kind as [Elc26]'s own delicate point.
- By [COF] Theorem 2.1 the same P_Λ forcing works at every cofinality, so no black box remains for cf η > ω.
- The gap is the transport of the local results to W_η. W_η contains the small [Elc26] stages below η (needed for
  the killers at θ⁺, θ regular), and by (SC1)–(SC3) they must come before the builder at η⁺. The P_Λ^{η′} (η′ < η)
  have the profile of [Elc26]'s builders and add no new difficulty.
  - What survives (PROVED): the single-level capture SCP_m⁺ (the input of ¬(K)), for countable frames
    (Prop 9.3).
  - What is not known to survive: the tower SCP_ω (the input of Theorem D, i.e. of the label layer). Block n
    captures at μ_n⁺, and the [Elc26] stage at μ_n has a piece of size μ_n⁺ (§9.4). For captured index sets of
    size ≥ ℵ2, ground capture fails outright in 𝔻1 ([COF]'s beyond-ω2 obstruction, §9.5).
- The common repair is "small forcing first": design 𝔻2 (§9.6, SKETCH). For the C-adders alone [COF] §11 has now
  PROVED it (the segment iteration). The missing piece is a local capture theorem for an iteration in which the
  C-adders alternate with the [Elc26] stages (LC^{it}).
- The reply layer (N2) is open at every η, as before. Nothing here settles #1175.

**Phase 2 update (15:00 CET; details in [TOWER] and §13).**
- (E1)–(E5) are PROVED in [ELC], so Theorem G's [Elc26] hypotheses are gone (§7, restated). Four points of [ELC] §8
  are now built into the text:
  - (D1) positional (E3), §3.2;
  - (D2) Prep(ν), §4;
  - (D3) (E1)'s hypothesis, §4;
  - (D7) K^glob in 𝔻1′, §3.3.

  (D4) is addressed by [TOWER] Lemma 2.1 (§6).
- The missing capture lemma LC^{it} is PROVED for the re-ordered design 𝔻4 of [TOWER] §2 (Theorem 4.3: maximal
  antichains of the low part replace [F]'s answers). In 𝔻4 the label layer holds in W_η[P^η] at every singular η
  that is not a fixed point ([TOWER] Cor 5.2).
- What remains for a refutation of #1175 at ℵ1 (via 𝔻4, [TOWER] Thm 5.3):
  - the reply layer (N2) in W_η[P^η];
  - LH^glob at fixed points;
  - [LIT-*].

## 1. What has to be killed

A **witness** for κ is a cardinal μ such that every graph G with χ(G) = μ has a triangle-free subgraph H with
χ(H) = κ. A **killer of μ** is a graph G with χ(G) = μ satisfying

(S_ℵ1) every subgraph Y of G with χ(Y) ≤ ℵ1 has χ(Y) ≤ ℵ0

(equivalently: G has no subgraph, triangle-free or not, of chromatic number exactly ℵ1).

**Lemma 1.1 [PROVED modulo LIT-ℵ1].** If every successor cardinal μ ≥ ℵ2 has a killer, then no cardinal is a
witness for ℵ1.

*Proof.* The four cases are those of REVIEW-ELC §4.
- μ finite or ℵ0: K_μ has no subgraph of chromatic number ℵ1.
- μ = ℵ1: [LIT-ℵ1] (ZFC; Land/Beltran injection tree, re-derived in REVIEW-ELC §4). There is a graph with χ = ℵ1
  all of whose triangle-free subgraphs are countably chromatic.
- μ ≥ ℵ2 a successor: the killer.
- μ a limit: choose successors θ_ξ cofinal in μ. The disjoint union of killers G_ξ of θ_ξ has χ = μ. If a subgraph
  Y has χ(Y) ≤ ℵ1, each Y ∩ G_ξ has χ ≤ ℵ1, hence a colouring by ω colours; one palette ω serves all components, so
  χ(Y) ≤ ℵ0. ∎

So only successors μ ≥ ℵ2 need work: μ = θ⁺ with θ regular ([Elc26]) and μ = η⁺ with η singular ([U], [COF]).

## 2. Conventions and cited standard facts

- **Games.** For an ordinal γ, in G_γ(R) players I and II build a descending sequence ⟨r_ξ : ξ < γ⟩; I plays at 0
  and at successor ξ, II at limit ξ; II wins if the play reaches length γ. R is **γ-strategically closed** if II
  has a winning strategy, **< γ-strategically closed** if it is γ′-strategically closed for every γ′ < γ, and
  **< γ-closed** if every descending sequence of length < γ has a lower bound (this implies γ-strategically closed).
- [I1] Full-support iterations and products (of any length, set or class) of forcings each forced to be
  γ-strategically closed are γ-strategically closed. So are two-step iterations. [LIT-IT]
- [I2] A (δ+1)-strategically closed forcing adds no new δ-sequences of elements of the ground. [LIT-IT]
- [LIT-CF] Class forcing (S. Friedman, *Fine Structure and Class Forcing*, 2000; REVIEW-ELC §3): full-support
  (= Easton, below a model without inaccessibles) class products and iterations that are progressively
  strategically closed preserve ZFC, and their forcing relations are definable. Every set of the extension lies in
  the extension by a set-sized initial segment.
- [LIT-ℵ1] as in Lemma 1.1. [LIT-ρ], [LIT-LHR]: as in [F], [COF].
- **L⁻** = L_{κ0} for κ0 the least inaccessible of L, or L if there is none. L⁻ ⊨ ZFC + V = L + "no inaccessible",
  so GCH holds and every regular uncountable cardinal is a successor. This is [Elc26]'s cut, needed there because
  a regular limit θ has no earlier stage at which to prepare width θ.

## 3. The forcings and the two designs

**3.1 Profiles.** σ = ν⁺ is a successor cardinal, and Γ is the set of all successor cardinals ≥ ℵ2 (the possible
C-coordinates; [COF]'s Q_i at limit i sit on successors of singulars, so Γ must contain those too).

| forcing (at σ = ν⁺) | closure | chain condition | size | source |
|---|---|---|---|---|
| C(σ), σ ∈ Γ: ⊑-coherent C-sequence on σ by initial segments | σ-strategically closed | — | σ | [F] Def 6.0, Lemma 6.1; [COF] Lemma 5.3(a) |
| Q(σ): [Elc26] graph order (auxiliary graph H_σ) | < σ⁺-strategically closed | — | σ⁺ | (E4) |
| A(σ): [Elc26] matrix × ♦-adder, forces (M)_σ, ♦_σ | < σ-closed | σ⁺-Knaster | σ⁺ | (E4) |
| B(ν), ν regular: [Elc26] columns, builds the killer of σ | < σ-strategically closed | σ⁺-c.c. (only the c.c. is used) | σ⁺ | (E4) |
| P^ν, ν singular: □_ν by initial segments | (ν+1)-strategically closed | — | σ | [F] Lemma 5.1; [COF] Lemma 5.4 |
| P_Λ^ν, ν singular: [U] §4, [COF] Def 2.2 | < σ-strategically closed | σ⁺-Knaster | ≤ σ⁺ | [U] Thm 8.1; [COF] Thm 2.1 |

P_Λ^ν is [U] Def 4.1 / [COF] Def 2.2. It is defined over any GCH model, and only its effect depends on the game
(TOWER 2.2; corrected 15:18 after p1175audit §2(a)). If Row has a winning strategy in the model where P_Λ^ν is
forced, [U] Thm 8.1 (cf ν = ω) and [COF] Thm 2.1 (any cofinality) say that it adds a killer of ν⁺. (The earlier
text made P_Λ^ν trivial when Row has no winning strategy. That breaks the "no Opponent w.s." route of GUESS I1, which
needs P_Λ^ν forced regardless. In 𝔻4 a genuine Row w.s. is obtained instead: TOWER 2.2, Theorem 5.3.)

**3.2 Stages.**
- S_{ℵ1} = Q(ℵ1) ∗ A(ℵ1) (prepares width ℵ1; B(ℵ0) is not needed).
- For ν regular uncountable: S_σ = Q(σ) ∗ A(σ) ∗ B(ν) ([Elc26]'s order: the next width's graph and matrix come
  first, because A(σ) adds subsets of σ = |G_ν|).
- For ν singular (any cofinality): **S_σ = P^ν ∗ Q(σ) ∗ A(σ) ∗ P_Λ^ν.** P^ν goes first: it supplies □_ν for the
  local theory at ν ([F] Thm D, [COF] Cor 6.8 use the generic □). Q(σ) ∗ A(σ) come next, before the builder, for the
  same reason as in [Elc26]. Lemma 5.2 carries Row's win across Q(σ) ∗ A(σ).
- **Positional requirement (P-pos)** ([ELC] (D1)). At every ν = ρ⁺ (ρ ≥ ℵ1, regular or singular):
  - nothing is forced between Q(ν) and A(ν);
  - the builder B(ρ), resp. P_Λ^ρ, is forced directly after A(ν), over the same model.

  The survival of Prep(ν) through the builder at ν is not a preservation theorem. It is a re-proof of (M)_ν for the
  two-factor order A(ν) ∗ B(ρ), resp. A(ν) ∗ P_Λ^ρ ([ELC] Thm 6.4, Cor 6.5, Cor 9.1), which uses χ(H_ν) = ν⁺ at
  A(ν). (P-pos) is sufficient for this, not necessary. 𝔻1, 𝔻1′ and 𝔻2 satisfy it (each stage at ν is
  [C(ν) ∗] Q(ν) ∗ A(ν) ∗ B(ρ), or P^ρ ∗ Q(ν) ∗ A(ν) ∗ P_Λ^ρ).
  - Any redesign has to re-check it.
  - [TOWER]'s 𝔻4 keeps the second half. It replaces the first half by [TOWER] Lemmas 3.1–3.2: [ELC]'s argument
    needs only χ(H_ν) = ν⁺ and ω-colourable small parts at A(ν), and what 𝔻4 forces in between does not destroy
    these.

**3.3 Designs.**
- **𝔻1** (the [COF] Cor 6.7 template). First K^glob = ∏_{σ∈Γ} C(σ), a full-support class product computed in L⁻.
  Then, over L⁻[K^glob], the full-support class iteration R of the stages S_σ, σ running through all successor
  cardinals in increasing order.
- **𝔻1′** = 𝔻1 with S_{ℵ1} moved to the front (before K^glob). This is needed for cofinality ω1; see §9.5.
  **K^glob is then computed in L⁻[G_{S_ℵ1}], not in L⁻** ([ELC] (D7); Lemma 6.1 and Prop 9.3 already read it so).
  The L⁻-version would not do: C(ℵ2)^{L⁻} need not stay ℵ2-strategically closed after A(ℵ1) adds ω1-sequences.
- **𝔻2** (interleaved). One full-support class iteration over L⁻: at each successor σ in increasing order, force
  C(σ) (computed in the current model) if σ ≥ ℵ2, then S_σ.

For a singular η let **W_η** be the model just before P^η (that is, after all stages σ < η, in 𝔻1 after K^glob, and
in 𝔻2 after C(η⁺)). **W_η⁺** = W_η[P^η][Q(η⁺) ∗ A(η⁺)] is the model over which P_Λ^η is forced.

**3.4 Scheduling constraints** (why the order is forced; from §5).
- (SC1) After the builder of a killer of σ, only forcings adding no new subsets of σ may follow (Lemma 5.1 allows
  them; small forcing and < σ-closed forcing adding subsets of σ are not known to be safe, §5).
- (SC2) The preparation of width σ (Q(σ) ∗ A(σ)) must precede the builder at σ⁺, and it adds subsets of σ; so it
  must also precede the builder at σ itself, by (SC1). This is [Elc26]'s order.
- (SC3) Every forcing that adds subsets of some σ < η, in particular every [Elc26] stage below η and every C(σ) with
  σ < η, must precede the builder at η⁺, by (SC1), since a new subset of σ < η is a new subset of η⁺. So **the local theory at η has to work in W_η,
  after all the small forcing**, and not in L[K]. This is where the transport problem (§8–§9) comes from.

(SC1) is a sufficient rule, not a necessary one: countable forcing is safe for (S_ℵ1) (Lemma 5.3), and for χ = θ⁺
when θ^{ℵ0} = θ. None of the designs contains countable forcing. All three designs satisfy (SC1)–(SC3): after the builder at σ come only stages at σ′ > σ and C(σ′) with σ′ > σ.
These are (σ+1)-strategically closed by §3.1 and [I1].

## 4. Black boxes from [Elc26], and the requirement (E5) — now PROVED in [ELC]

*Phase 2.* [ELC] re-proves (E1)–(E4) in our notation and closes (E5) (Cor 9.1). It was refereed there, and 7 small
fixes were applied. The statements below are the corrected ones, following [ELC] §8.

**Prep(ν)** ([ELC] (D2); replaces "the width-ν preparation") is (M)_ν for the rows of A(ν), together with a
functional ♦_ν-sequence. H_ν is not part of it: it is used only inside stage ν, by the re-proof of (M)_ν ([ELC]
Thm 6.4). So the old plan "for H_ν, use the strategic form of [D] Lemma 5.6" is unnecessary. [ELC] Remark 6.6 gives
it anyway.
- (E1) [PROVED, [ELC] Thm 5.1] Let W ⊨ ZFC + GCH + Prep(ν), with ν regular uncountable and σ = ν⁺. Then B(ν) forces
  a killer of σ. Every subgraph with χ ≤ ν, and every subgraph on < σ vertices, is countably chromatic.
  - ([ELC] (D3)) The earlier clause "and Q(σ) ∗ A(σ) has been forced over it" is not a hypothesis. It only records
    where B(ν) sits in the designs.
- (E2) [PROVED, [ELC] Thm 3.4] Over any ZFC + GCH model, Q(σ) ∗ A(σ) forces Prep(σ), and χ(H_σ) = σ⁺ in V^{Q(σ)}.
- (E3) [PROVED in positional form, [ELC] Cor 6.5]
  - (a) If (P-pos) holds at ν = ρ⁺ (§3.2), ρ regular, then Q(ν) ∗ A(ν) ∗ B(ρ) forces Prep(ν). This is not a
    preservation theorem for B(ρ) ([ELC] (D1)).
  - (b) Q(ℵ1) ∗ A(ℵ1) forces Prep(ℵ1).
  - (c) Prep(ν) survives Q(σ) ∗ A(σ) (σ = ν⁺), which is σ-strategically closed ([ELC] Lemmas 6.1, 6.2).
- (E4) [PROVED, [ELC] Prop 7.1] The profiles of Q(σ), A(σ), B(ν), in slightly stronger form: Q(σ) is
  σ⁺-strategically closed; A(σ) is σ-centred; B(ν) is σ-strategically closed and σ⁺-Knaster; T_σ has a dense
  subset of size σ⁺. GCH is preserved.
- **(E5) [PROVED, [ELC] Cor 9.1, modulo the profile of C(σ) in §3.1 and [LIT-CF]].** Prep(ν) survives:
  - (i) P_Λ^ρ, when ν = ρ⁺ with ρ singular. P_Λ^ρ is ν-small of column type, so P^ρ ∗ Q(ν) ∗ A(ν) ∗ P_Λ^ρ forces
    Prep(ν) ([ELC] Thm 6.4). This needs (P-pos).
  - (ii) in 𝔻2, C(σ) for σ = ν⁺: C(σ) is σ-strategically closed ([ELC] Lemmas 6.1, 6.2).
  - (iii) in 𝔻1′, the product K^glob for ν = ℵ1, **with K^glob computed in L⁻[G_{S_ℵ1}]** ([ELC] (D7)). There it is
    ω2-strategically closed. For the class product, [LIT-CF] places each assignment of length ℵ2 in a set-sized
    sub-product.
- (D5, D6 of [ELC]) Strategic closure is meant with arbitrary moves of player I. The non-decreasing-length fusion of
  [ELC] Lemma 2.4(a) and §4 supplies it. The local copy of [Elc26] lacks §§6–8 and §11; [ELC] re-proves what is
  used from them.

## 5. Robustness (task 2)

Throughout, G is a graph on λ, where λ = σ or λ = η⁺.

**Lemma 5.1 (K1) [PROVED].** Let G ∈ V be a killer of λ, and let R add no new subsets of λ. For example, R could
be (λ+1)-strategically closed, or a class forcing every set initial segment of which is (λ+1)-strategically
closed. Then G is a killer of λ in V[G_R].

*Proof.* V and V[G_R] have the same subsets of λ, hence the same subgraphs of G (coded as subsets of λ) and the
same functions λ → λ; in particular λ and all cardinals ≤ λ are the same. A proper colouring of G with μ < λ colours
in V[G_R] would lie in V, so χ(G) = λ still. Let Y ⊆ G with χ(Y) ≤ ℵ1 in V[G_R]. Its ω1-colouring lies in V, so
χ^V(Y) ≤ ℵ1; by (S_ℵ1) in V there is a proper ω-colouring of Y in V, and it is still proper. For class R, a new
subset of λ would already be added by a set initial segment [LIT-CF], and the tail after the relevant point adds
none. ∎

**Lemma 5.2 (Row's win) [PROVED].** Let η be singular, λ = η⁺, and let Row have a winning strategy S in 𝔊^{T,W}_η
([U] Def 1.1) in V. If R is λ-strategically closed, then S is still a winning strategy in V[G_R].

*Proof.* R adds no sequences of length < λ [I2]. Opponent's moves (k_a, u_a) (u_a: a × η → ω1) and all partial
plays of length < λ are therefore in V, so S is defined on every partial play of V[G_R].
- *No faulty move.* Faultiness of Row's move at a depends only on the partial play up to a, which is in V; it is
  absolute. A partial play by S with a fault at a before any match would, extended arbitrarily in V, give a play
  won by Opponent, contradicting that S wins in V.
- *A match occurs.* Suppose r_0 ⊩ "ṗ is a full play against S with no match". In V build a descending sequence
  ⟨r_a : a < λ⟩ below r_0:
  - r_{a+1} ≤ r_a decides ṗ↾(a+1) (possible, since ṗ↾(a+1) is forced to be in V);
  - at limits, II's strategy in G_λ(R) gives r_a.

  The decided values cohere to a play p* ∈ V of length λ, consistent with S (consistency is absolute). S wins in V,
  so p* has a match (b, a) at some a < λ. Then r_{a+1} ⊩ ṗ↾(a+1) = p*↾(a+1), which contains the match. This
  contradicts r_0. ∎

**Definition.** For g: V(G) → ρ, a **countable column** is f: V(G) → ω such that every edge {t, y} with
f(t) = f(y) has g(t) = g(y) (equivalently, f properly colours G_g, the edges on which g differs; [D] §3,
[U] Lemma 4.7). (Col_ρ): every g: V(G) → ρ has a countable column. By [D] Fact 3.1(b), (Col_ω1) ⇔ (S_ℵ1).

**Lemma 5.3 (K2) [PROVED].** Let G ∈ V satisfy (Col_ρ) in V. Suppose that, below some condition, the nice R-names
for countable ordinals can be injected into ρ. Then (Col_ω1), hence (S_ℵ1), holds in V[G_R] whenever G_R contains
that condition. (For |R| ≥ ℵ1 the names are for ordinals < ω1^{V[G_R]} ≤ ν⁺; the count is the same.) In
particular, under CH:
- (Col_ω1) survives every countable R, and every c.c.c. R of size ℵ1;
- under GCH, (Col_{ν⁺}) suffices for |R| = ν ≥ ℵ1.

*Proof.* Let g ∈ V[G_R], g: V(G) → ω1, and fix p ∈ G_R and a name ġ. For each y choose in V a nice name τ_y with
p ⊩ ġ(y) = τ_y, and let c(y) ∈ ρ be its index. Then c ∈ V; let f ∈ V be a countable column for c. If {t, y} is an
edge and f(t) = f(y), then c(t) = c(y), so τ_t = τ_y and g(t) = g(y). So f is a countable column for g in V[G_R].
The count: a countable R has ≤ ℵ1^{ℵ0} = ℵ1 nice names for elements of ω1; so does a c.c.c. R of size ℵ1
(countable antichains). Under GCH, a forcing of size ν ≥ ℵ1 has ≤ ν⁺ of them. ∎

**Lemma 5.4 [PROVED].** Let V ⊨ GCH, η singular, λ = η⁺, χ(G) = λ in V, |R| = ν < η.
- (a) If ν < cf η, then χ(G) = λ in V[G_R].
- (b) In any case χ(G) ≥ η in V[G_R].

*Proof.* Let p ⊩ "ċ: λ → μ̌ is a proper colouring". For each y take a nice name τ_y (an antichain of size ≤ ν
with values in μ) with p ⊩ ċ(y) = τ_y. An edge {t, y} has τ_t ≠ τ_y, since otherwise p ⊩ ċ(t) = ċ(y). So
y ↦ τ_y is a proper colouring in V with at most 2^ν · μ^ν colours. If μ < η, this is < η (GCH, η a strong limit).
If μ = η and ν < cf η, it is η^ν = η < λ. Either way this contradicts χ^V(G) = λ. ∎

*Phase 2: superseded.* [TOWER] Lemma 1.1 colours y by (deciding condition, value) rather than by nice names. This
gives χ^V(G) ≤ |D|·χ^{V[G_R]}(G) for R with a dense subset D. So every forcing of dense size ≤ η, countable forcing
included, keeps χ(G) = λ. That answers the first half of G-Q3 (§11) and the "Open" question in the remarks below.

**Remarks (the answer to task 2).**
- *Highly closed forcing.* Everything (χ = λ, (S_ℵ1), columns) survives forcing that adds no subsets of λ
  (Lemma 5.1). A < λ-closed forcing that does add subsets of λ keeps χ(G) = λ ([D] Lemma 5.6). Whether it keeps
  (S_ℵ1) we do not know: the column bookkeeping of [U] Lemma 4.7 covers only the names present when P_Λ is forced.
  Hence A(η⁺) comes before P_Λ^η, at the price of (E5)(i).
- *Small forcing.* (S_ℵ1) survives countable forcing (Lemma 5.3), because [U]'s killer has ω1-columns. For
  |R| = ν ≥ ℵ1 one would need (Col_{ν⁺}), that is, Row beating ν⁺-valued replies, which is harder ([Elc26] §10).
  χ(G) = λ survives |R| < cf η (Lemma 5.4(a)). For cf η = ω and infinite R, only χ ≥ η is known: the names
  argument gives η^{|R|} = λ colours. **Open:** can countable forcing lower χ(G) from η⁺ to η for the [U] killer?
- *Row's win* survives λ-strategically closed forcing (Lemma 5.2). Under small forcing it is open, since Opponent
  gets new replies.
- *Consequence:* (SC1)–(SC3). The safe direction is always "small and < λ-closed forcing first, builder last".

## 6. ZFC, cardinals and GCH

**Lemma 6.1 [PROVED modulo [LIT-IT], [LIT-CF] and the profiles (E4), [U] Thm 8.1, [COF] Thm 2.1].** In each
design, the extension V* of L⁻ and every intermediate model (the extension by any initial segment, and by any
initial segment followed by an initial piece of the next stage) satisfy ZFC + GCH and have the cardinals and
cofinalities of L⁻.

*Proof.*
- *ZFC*: [LIT-CF]. Each design is a (two-step) class forcing whose tails beyond any cardinal κ are
  (κ+1)-strategically closed (§3.1, [I1]).
- *𝔻1, the product K^glob* ([COF] 5.3(c)'s argument, for the class product).
  - Suppose a successor γ gets cofinality κ′ < γ. Then κ′ is regular, so κ′ = ω or κ′ is a successor.
  - κ′ = ω is impossible: K^glob is ω2-strategically closed.
  - Otherwise split K^glob = K_{≤κ′} × K_{>κ′}. The factors of K_{>κ′} are C(σ) with σ ≥ κ′⁺, each σ-strategically
    closed, so K_{>κ′} is κ′⁺-strategically closed [I1]. It adds no κ′-sequences, and K_{≤κ′} is the same poset
    after it.
  - |K_{≤κ′}| ≤ κ′ (GCH: for κ′ = ρ⁺, ∏_{σ≤κ′} |C(σ)| ≤ ρ^ρ · κ′ = κ′), so K_{≤κ′} is κ′⁺-c.c. and preserves
    cofinalities ≥ κ′⁺. So cf γ ≥ κ′⁺, a contradiction.
  - Limit cardinals are limits of preserved cardinals. GCH is as in [COF] 5.3(c). The same holds over L⁻[G_{S_{ℵ1}}]
    for 𝔻1′, and for sub-products.
- *The stages.* Let T_σ be the forcing at σ = ν⁺ (S_σ, or C(σ) ∗ S_σ in 𝔻2). From §3.1:
  - (S1) |T_σ| ≤ σ⁺;
  - (S2) T_σ is (ν+1)-strategically closed, hence adds no ν-sequences and preserves cardinals ≤ σ;
  - (S3) T_σ preserves σ⁺: each of its pieces has size ≤ σ (C(σ), P^ν), adds no σ-sequences (Q(σ)), or is σ⁺-c.c.
    (A(σ) ∗ B(ν), A(σ) ∗ P_Λ^ν);
  - (S4) T_σ preserves GCH.

  By (S1)–(S3), a single stage preserves all cardinals and cofinalities.
- *The iteration.* Write R = R_{<σ} ∗ T_σ ∗ R_{>σ}.
  - Every later stage T_{σ′} (σ′ = ν′⁺ > σ, so ν′ ≥ σ) is (σ+1)-strategically closed; so is R_{>σ} [I1]. It adds
    no σ-sequences [I2].
  - |R_{<σ}| ≤ σ: at most |ν| stages, each of size ≤ σ, with full support, and σ^ν = σ.
  - *([ELC] (D4), phase 2.)* This bound, like (S1), concerns dense subsets. [ELC] flags that it needs names for the
    iterands, coded as in [Elc26] §7. [TOWER] Lemma 2.1 gives it from the dense form of (S1) alone:
    - (a) a two-step P ∗ Q̇ with dense sizes κ, μ has dense size ≤ μ, using a name for an enumeration of a dense
      subset of Q̇;
    - (b) at limits, the names "mix ḟ_k(ξ(a)) over a maximal antichain of D_k" give ≤ κ_k^{κ_k}·μ_k^{κ_k}
      candidates per coordinate.

    So the count goes through with |D_{R_{<τ}}| ≤ τ and dense size of T_τ ≤ τ⁺. The status is that of [TOWER]
    Lemma 2.1 (see its referee record).
- *Regularity of σ = ν⁺.*
  - ν a successor: R_{<σ} = R_{<ν} ∗ T_ν with |R_{<ν}| ≤ ν, so σ stays regular through R_{<ν}, and T_ν preserves it
    by (S1)–(S3).
  - ν singular: suppose cf(σ) = κ′ < σ after R_{<ν}. Then κ′ < ν, since ν stays singular. Pick a successor π with
    κ′ < π < ν. R_{(π,ν)} adds no π-sequences, so the cofinal κ′-sequence exists after R_{≤π}, a forcing of size
    ≤ π⁺ < σ. Contradiction.
  - T_σ preserves σ (S2), and R_{>σ} adds no σ-sequences.

  All regular cardinals of L⁻ are successors, so all cardinals and cofinalities are preserved.
- *GCH.*
  - σ regular: after R_{<σ}, which has size ≤ σ over a GCH model, there are ≤ (σ^σ)^σ = σ⁺ nice names for subsets
    of σ, so 2^σ = σ⁺. T_σ preserves GCH (S4), and R_{>σ} adds no subsets of σ.
  - η singular: η is still a strong limit, so 2^η = η^{cf η}. Every cf η-sequence appears after R_{≤π} for some
    successor π with cf η < π < η, a forcing of size < η; so 2^η = η⁺.
- *Intermediate models.* The same arguments apply to every initial segment, and to every initial piece of a stage
  (each piece has one of the profiles above). This gives GCH where Theorem G (step 3) and (E1) need it. ∎

## 7. The global theorem

**LH^glob_𝔻(η)** (for a design 𝔻 and a singular η): in W_η[P^η], Row has a winning strategy in 𝔊^{T,W}_η.

**Theorem G (global assembly) [PROVED modulo the hypotheses].** Let 𝔻 ∈ {𝔻1, 𝔻1′, 𝔻2} and let V* be the
extension of L⁻ by 𝔻. In 𝔻1′, K^glob is computed in L⁻[G_{S_ℵ1}] (§3.3, (D7)). All three designs satisfy (P-pos)
(§3.2). *Exact hypothesis list* (phase 2; everything else the proof uses is PROVED here or in [ELC]):
- (H-lit) [LIT-IT] ([I1], [I2], the two-step and iteration facts), [LIT-CF] (class forcing), [LIT-ℵ1] (Lemma 1.1,
  μ = ℵ1);
- (H-prof) the profiles of C(σ), P^ν and P_Λ^ν in §3.1, not re-proved here:
  - C(σ): [F] Def 6.0, Lemma 6.1; [COF] 5.3(a), 10.1(a);
  - P^ν: [F] Lemma 5.1; [COF] Lemma 5.4;
  - P_Λ^ν: [U] Lemmas 4.4–4.6; [COF] Thm 2.1.

  Those of Q(σ), A(σ) and B(ν) are [ELC] Prop 7.1;
- (H-U) [U] Thm 8.1 (cf η = ω) and [COF] Thm 2.1 (any cofinality): if Row wins 𝔊^{T,W}_η in a GCH model, P_Λ^η
  forced there adds a killer of η⁺;
- (H-loc) LH^glob_𝔻(η) for every singular cardinal η of L⁻ (every cofinality).

Cited as PROVED (and refereed) in [ELC]: (E1)–(E5) in the form of §4, i.e. Thms 3.4, 5.1, 6.4, Cors 6.5, 9.1,
Lemmas 6.1, 6.2 and Prop 7.1. Lemma 6.1's dense-size count uses [TOWER] Lemma 2.1, or [Elc26] §7's presentations
((D4)). No (E)-hypothesis remains.

Then V* ⊨ ZFC + GCH, V* has the cardinals and cofinalities of L⁻, every successor cardinal μ ≥ ℵ2 has a killer in
V*, and therefore **no cardinal is a witness for κ = ℵ1 in V***. In particular, #1175 fails at κ = ℵ1 in a
class-forcing extension of L⁻ (of L itself, if L has no inaccessible). By Con(ZFC) ⇒ Con(ZFC + V = L + no
inaccessible), this gives the consistency of ZFC + GCH + "#1175 fails at ℵ1", relative to ZFC.

*Proof.*
1. Lemma 6.1 gives ZFC, GCH and the cardinals.
2. *μ = σ = ν⁺, ν regular uncountable.* The width-ν preparation is forced at stage ν by Q(ν) ∗ A(ν) (E2).
   Between it and B(ν) come:
   - the rest of stage ν: B(ρ) if ν = ρ⁺ with ρ regular; P_Λ^ρ if ρ is singular; nothing if ν = ℵ1;
   - C(σ) (𝔻2 only), and Q(σ) ∗ A(σ);
   - in 𝔻1′ for ν = ℵ1: K^glob.

   Prep(ν) holds after stage ν: by (E3)(a) for ν = ρ⁺ with ρ regular, (E5)(i) for ρ singular (both positional, by
   (P-pos)), and (E3)(b) for ν = ℵ1. It survives:
   - C(σ), by (E5)(ii);
   - Q(σ) ∗ A(σ), by (E3)(c);
   - K^glob, by (E5)(iii).

   By (E1) ([ELC] Thm 5.1, which needs only GCH + Prep(ν) there), B(ν) adds a killer of σ.
3. *μ = η⁺, η singular.* By LH^glob(η), Row wins in W_η[P^η]. Q(η⁺) is < λ⁺-strategically closed and A(η⁺) is
   < λ-closed (λ = η⁺), so Q(η⁺) ∗ A(η⁺) is λ-strategically closed [I1]. By Lemma 5.2, Row wins in W_η⁺, which
   satisfies GCH (Lemma 6.1). By [U] Thm 8.1 (cf η = ω) or [COF] Thm 2.1 (any cofinality), P_Λ^η adds a killer of
   η⁺.
4. *Survival.* After the builder of the killer of σ (or of η⁺) the design forces only stages at larger successors,
   and C(σ′) for σ′ > σ. These are (σ+1)-strategically closed, resp. (η⁺+1)-strategically closed (§3.4). By
   Lemma 5.1 the killer survives to V*.
5. Lemma 1.1. ∎

*What the proof uses, and what it does not.* The assembly uses only the profiles, Lemmas 5.1, 5.2 and 6.1, and
the local theorems as black boxes. It does not use the capture principles, Theorem D or the label layer; all of
these are hidden in LH^glob. The only new global requirement was (E5); it is now [ELC] Cor 9.1.

*The same for 𝔻4* ([TOWER] Theorem 5.3). The hypotheses are (H-lit), (H-prof), (H-U), and LIT-ρ, LIT-LHR, [E, Lemma
8.2]. In place of (H-loc):
- at non-fixed points, only the reply layer LH^rep(η) in W_η[P^η], since the label layer there is [TOWER] Cor 5.2;
- at fixed points, LH^glob(η).

**Corollary G′ (below ℵ_{ω2}; set forcing over L) [PROVED modulo the same, for σ, η < ℵ_{ω2}].** Force over L
with 𝔻1′ truncated to the stages σ < ℵ_{ω2}: first S_{ℵ1} (§9.5), then the product ∏_{1≤i<ω2} Q_i of [COF]
Cor 6.7, which is the product of all C(σ), σ ∈ Γ ∩ ℵ_{ω2}. [COF]'s argument works over any GCH ground, in
particular over L[G_{S_{ℵ1}}]. Then force the stages S_σ with ℵ2 ≤ σ < ℵ_{ω2}.
Suppose LH^glob(η) holds for every singular η < ℵ_{ω2} (that is, η = ℵ_δ, δ < ω2 a limit; cofinality ω or ω1).
Then in the extension no cardinal ≤ ℵ_{ω2} is a witness for ℵ1, so the least witness for ℵ1, if there is one, is
≥ ℵ_{ω2+1}. (Same proof; there are no inaccessibles below ℵ_{ω2}, and the limit case of Lemma 1.1 at ℵ_{ω2} uses
the killers below it.)

**How the P_Λ forcings at all singular η < ℵ_{ω2} combine with [COF] Cor 6.7** (the coordinator's question).
- For the killers: stage η⁺ of 𝔻1′ is P^η ∗ Q(η⁺) ∗ A(η⁺) ∗ P_Λ^η for each such η. They do not interfere with each
  other: Theorem G, steps 3–4. Each P_Λ^η is followed only by (η⁺+1)-strategically closed forcing.
- For the local hypotheses: LH^glob(η) must hold in W_η, which is L[K] followed by all stages below η. That
  includes the P_Λ^{η′} for η′ < η and the [Elc26] stages. The P_Λ^{η′} have exactly the profile of [Elc26]'s
  builders (< σ-strategically closed, σ⁺-Knaster, size σ⁺); P^{η′} has size σ, like a small piece. So, relative to
  the capture principles at η, **the P_Λ forcings add no difficulty beyond the one the [Elc26] stages already
  cause** (§9). The label layer of [COF] Cor 6.7 in L[K] is exactly what has to be transported to W_η.

## 8. The local hypotheses, explicitly

LH^glob(η) has two layers ([R], [COF] §7.4):
- (N1) the label layer: Opponent cannot win with labels alone (for the H-realisation rows: χ(N_η) > η, Theorem D
  at η, with (W));
- (N2) the reply layer ((Q3*) at η).

What is known:
- (N1) in L[K]-type models (and after P^η, by the Transfer Lemma [F] 5.2):
  - η = ℵ_ω ([F]);
  - every η = ℵ_δ with δ < ω2, in the single model of [COF] Cor 6.7;
  - every non-fixed-point singular: [COF] §10 (Thms 10.4–10.5, PROVED, separate models), and [COF] §11
    (Thm 11.4, PROVED: one model, the segment iteration of C-adders);
  - fixed points open ([COF] §12).
- (N2): open everywhere.

A uniform local form that suffices, given a transport theorem:

**LH^unif(η).** For every W ⊨ ZFC + GCH with SCP_ω^η(C⃗) (the tower capture principle of [F] Lemma 9.2 /
[COF] §6.2 for the C-sequences C⃗ of the frame at η) and the single-level principles SCP^μ at the levels of the
frame, Row wins 𝔊^{T,W}_η in W[P^η].

[F] and [COF] prove ¬(K) and Theorem D from these principles in L[K]. That the proofs use them only as black boxes
(together with GCH, ⊑-coherence and [LIT-LHR], all of which persist) is plausible from their structure; it is **not
checked here** (SKETCH).

**Transport (T_𝔻(η)).** SCP_ω^η(C⃗) and the SCP^μ hold in W_η.

Then LH^unif(η) + T_𝔻(η) ⇒ LH^glob_𝔻(η). The rest of this file is about T_𝔻(η). Prop 9.3 gives the single-level
half for countable frames. The tower half is open (§9.4–§9.6).

*Phase 2.* For design 𝔻4 the tower half of T_𝔻4(η) is PROVED at every non-fixed-point singular η ([TOWER] Theorem
4.3, Lemma 5.1). "The local proofs use the capture principles only as black boxes" is checked for the label layer
([TOWER] Cor 4.4, following [COF] 13.4's list of what Theorem 10.5's proof uses of its ground; confirmed by
[TOWER]'s referee). So the label layer holds in W_η[P^η] of 𝔻4 ([TOWER] Cor 5.2). The single-level half for 𝔻4 is
not written ([TOWER] T-Q1). It is needed only if the reply layer uses it.

## 9. Capture through the design

**9.0 Frames.** A frame at η consists of:
- coordinates i ∈ I, with cardinals σ_i ∈ Γ ∩ η cofinal in η and C-sequences C⃗^{(i)} on σ_i;
- levels μ (regular uncountable, < η).
- *Dense frames:* [F] at ℵ_ω has σ_i = ℵ_{i+1} (i ≥ 1); [COF] at ℵ_δ has all i ∈ [1, δ).
- lmC-cofinal: [F] §2, with σ_i in place of ω_{i+1}. N^{LHR,i}_β = {α ∈ C^{(i)}_β : min C^{(i)}_α >
  sup(C^{(i)}_β ∩ α) ≥ min C^{(i)}_β} is Δ_0 in C⃗^{(i)}, hence absolute.
- *Two kinds of capture* (corrected after referee R1; [F] §2 has I_m = {i < ω : i > m}):
  - the **single-level principle** SCP_m⁺ ([F] Thm 6.4): models of size μ = ℵ_m, captured coordinates
    I_μ = {i : σ_i > μ⁺} (i > m). Coordinate m, on μ⁺ = ω_{m+1}, is fused, not captured.
  - the **tower** SCP_ω ([F] Lemma 9.2, [COF] §6.2): block n has models of size μ_n (ℵ_{n+1} in [F]) and
    captures on I_n = {i : σ_i > μ_n} (i > n). So μ_n⁺ = ω_{n+2} *is* captured in block n. The heights
    χ(i) = sup(M′^{(i)} ∩ σ_i) come from the larger models M′^{(i)} and have cofinality ω_i, not μ_n.

**SCP^μ_θ** (single level; [F]'s SCP_m⁺ with μ = ℵ_m, I_μ = {i : σ_i > μ⁺}). For every x ∈ H(θ) and
g ∈ ∏_{i∈I_μ} σ_i there are M′ ≺ H(θ) and ⟨t_ζ : 1 ≤ ζ < μ⟩ with, writing χ(i) = sup(M′ ∩ σ_i):
- (a) |M′| = μ, μ ⊆ M′, I, x, g ∈ M′, and M′ = ⋃_{ξ<μ} M_ξ is internally approachable of length μ (the M_ξ are
  ⊆-increasing and continuous, |M_ξ| ≤ μ, ⟨M_η : η ≤ ξ⟩ ∈ M′);
- (b) cf χ(i) = μ and min C^{(i)}_{χ(i)} > g(i) for i ∈ I_μ;
- (c) t_ζ ∈ M′ ∩ ∏_{I_μ} σ_i, ⟨t_ζ : ζ < λ⟩ ∈ M′ for λ < μ, and t_ζ(i) ∈ N^{LHR,i}_{χ(i)};
- (d) every lmC-cofinal A ∈ M′ on I_μ contains some t_ζ.

SCP^μ means SCP^μ_θ for all sufficiently large regular θ. We assume |I| ≤ μ; then I ⊆ M′. Note
σ_min(I_μ) := min{σ_i : i ∈ I_μ} > μ⁺. Lemmas 9.1 and 9.2 use only |I| ≤ μ and σ_min, so they hold verbatim for
any choice of captured set I_μ; only Prop 9.3 uses σ_min > μ⁺.

**Lemma 9.1 (P1) [PROVED].** Let |I| ≤ μ, and let R ∈ V be (μ+1)-strategically closed. If V ⊨ SCP^μ, then
V[G] ⊨ SCP^μ for every R-generic G.

*Proof.* R adds no sequences of length ≤ μ [I2]. So g, every vector in ∏_{I_μ} σ_i, and every function
f ∈ ∏_{I_μ} σ_i of V[G] are in V, and "lmC-cofinal" means the same in V and V[G] for sets of such vectors.

*Setup.* Fix a regular θ, an R-name ẋ, g, and r0 ∈ R. It suffices to find r* ≤ r0, and M′, ⟨t_ζ⟩ in V, such
that r* forces (a)–(d) for ẋ^G, g, with M′[G] := {τ^G : τ ∈ M′} and the same t_ζ. Fix θ_1 < θ with R ∈ H(θ_1),
large enough to contain every nice R-name for a subset of ∏_{I_μ} σ_i and every dense subset of R. Let Σ be a
winning strategy for II in G_{μ+1}(R), ◁ a well-order of H(θ_1), and ⟨b_γ : γ < μ⁺⟩ surjections b_γ: μ → γ. Apply
SCP^μ_θ in V to x* = (ẋ, r0, R, Σ, ◁, ⟨b_γ⟩, θ_1) and g, getting M′ = ⋃ M_ξ and ⟨t_ζ⟩.

*Bookkeeping.* Let e_ξ: μ → M_ξ ∩ H(θ_1) be the enumeration along ◁ composed with b_γ. It is definable from M_ξ and
x*. Let π: μ → μ × μ be Gödel pairing, with π(ζ) = (ξ, β) ⇒ ξ ≤ ζ. The task of stage ζ is a_ζ = e_ξ(β).

*The play.* r_0 = r0. At a successor stage ζ+1, I plays r_{ζ+1} ≤ r_ζ as follows (all choices ◁-least):
- if a_ζ is a dense subset of R: an element of a_ζ below r_ζ;
- if a_ζ is a nice name Ȧ for a subset of ∏_{I_μ} σ_i: first r′ ≤ r_ζ deciding "Ȧ is lmC-cofinal". If r′ forces
  "no", r_{ζ+1} = r′. Otherwise let A′ = {t : ∃r″ ≤ r′ (r″ ⊩ ť ∈ Ȧ)}.
  - *Claim: A′ is lmC-cofinal in V.* For f ∈ V, r′ forces some t ∈ Ȧ to beat f. Such a t is in V, so some r″ ≤ r′
    and some t ∈ V beating f satisfy r″ ⊩ ť ∈ Ȧ.

  A′ ∈ M′ once r′ ∈ M′. By (d) take the least ζ_0 ≥ 1 with t_{ζ_0} ∈ A′, and let r_{ζ+1} ≤ r′ force
  t_{ζ_0} ∈ Ȧ.
- otherwise r_{ζ+1} = r_ζ.

At limits ζ ≤ μ, II plays r_ζ = Σ(⟨r_ξ : ξ < ζ⟩); r* = r_μ exists because Σ wins G_{μ+1}(R).

*All r_ξ (ξ < μ) lie in M′* (the regularity trick of [F] 9.2). Fix ξ < μ. The ζ_0 used at stages < ξ are < μ,
and μ is regular, so they are bounded by some ζ* < μ. Run the same recursion with "the least ζ_0 < ζ* with
t_{ζ_0} ∈ A′"; up to ξ it agrees with the true one. It is definable in H(θ) from ⟨M_η : η ≤ ξ⟩ ∈ M′,
⟨t_ζ : ζ < ζ*⟩ ∈ M′ (by (c)) and x* ∈ M′, so ⟨r_η : η ≤ ξ⟩ ∈ M′ by elementarity. (The sets A′ and the limit
moves are then in M′ too, as the construction requires.)

*Verification.* Let G ∋ r*.
- *Genericity.* Every dense D ⊆ R in M′ is some task, so G ∩ D ∩ M′ ≠ ∅. Hence M′[G] ∩ V = M′ (a name in M′ for
  an element of V is decided by a condition in G ∩ M′, with a value in M′), and M′[G] ≺ H(θ)^{V[G]} (standard,
  R ∈ M′).
- *(a).* |M′[G]| = μ; μ ⊆ M′[G]; x = ẋ^G and g ∈ M′[G]; M_ξ[G] := {τ^G : τ ∈ M_ξ} is increasing and continuous
  with |M_ξ[G]| ≤ μ; ⟨M_η[G] : η ≤ ξ⟩ ∈ M′[G], since it is the value of a name defined from ⟨M_η : η ≤ ξ⟩ and
  the canonical name for G.
- *(b).* M′[G] ∩ σ_i = M′ ∩ σ_i, so χ(i) is unchanged. Its cofinality μ is preserved, since no sequences of
  length < μ are added. min C^{(i)}_{χ(i)} > g(i) is unchanged.
- *(c)* is unchanged (absoluteness of N^{LHR}).
- *(d).* Let A ∈ M′[G] be lmC-cofinal. A = Ȧ^G for a nice name Ȧ ∈ M′ (elementarity), which was the task of some
  stage ζ. Since r* ≤ r′ and A is lmC-cofinal, r′ forced "yes". So r* ≤ r_{ζ+1} ⊩ t_{ζ_0} ∈ Ȧ, and t_{ζ_0} ∈ A. ∎

**Lemma 9.2 (P2) [PROVED].** Let |I| ≤ μ, and let R ∈ V:
- be μ⁺-c.c.;
- have |R| < σ_min := min{σ_i : i ∈ I_μ};
- add no new sequences of length |I| (for countable I: no new ω-sequences);
- preserve the regularity of μ.

If V ⊨ SCP^μ, then V[G] ⊨ SCP^μ for every R-generic G.

*Proof.* Given ẋ and g (g ∈ V), apply SCP^μ_θ in V to x* = (ẋ, R).
- *Genericity.* A maximal antichain in M′ has size ≤ μ and μ ⊆ M′, so it is ⊆ M′. So G meets it inside M′, and
  M′[G] ∩ V = M′ and M′[G] ≺ H(θ)^{V[G]} for every G.
- (a)–(c) are then as in Lemma 9.1; cf χ(i) = μ survives because μ stays regular.
- *(d).* Let A = Ȧ^G ∈ M′[G] be lmC-cofinal, Ȧ ∈ M′. For r ∈ R let A_r = {t : r ⊩ ť ∈ Ȧ} ∈ V, and let Z = {r :
  A_r is not lmC-cofinal}.
  - By elementarity M′ contains a function w: Z → ∏_{I_μ} σ_i such that no t ∈ A_r beats w(r).
  - Let f* = sup_{r∈Z} w(r) pointwise. Since |Z| ≤ |R| < σ_i and σ_i is regular, f* ∈ ∏ σ_i, and f* ∈ M′
    (definable from w, Z).
  - A is lmC-cofinal in V[G], so by elementarity of M′[G] some t ∈ A ∩ M′[G] beats f*. Then t ∈ V, hence t ∈ M′.
  - The dense set of conditions deciding ť ∈ Ȧ is in M′, so some r ∈ G ∩ M′ forces ť ∈ Ȧ, and t ∈ A_r. If r ∈ Z,
    then t beats f* ≥ w(r), which is impossible. So A_r ∈ M′ is lmC-cofinal.
  - By (d) in V, t_ζ ∈ A_r for some ζ; since r ∈ G, t_ζ ∈ A. ∎

**Proposition 9.3 (one level through the design) [PROVED modulo the profiles].** Let 𝔻 = 𝔻1 or 𝔻1′, η singular,
I countable, and μ < η a level. If L⁻[K^glob] ⊨ SCP^μ, then W_η ⊨ SCP^μ. (For 𝔻1′ read L⁻[G_{S_{ℵ1}}][K^glob].)

*Proof.* Write μ = ρ⁺ and split the stages below η into four pieces:
- (i) R_{<μ} ∗ X, where X = P^ρ if ρ is singular and trivial otherwise: size ≤ μ < σ_min, μ⁺-c.c., adds no
  ω-sequences (every stage is (ω+1)-strategically closed), preserves cofinalities (Lemma 6.1). (P2).
- (ii) Q(μ): < μ⁺-strategically closed. (P1).
- (iii) A(μ) ∗ Build_ρ (B(ρ) or P_Λ^ρ): μ⁺-c.c., size μ⁺ < σ_min (as σ_min > μ⁺), adds no ω-sequences,
  cofinality-preserving. (P2).
- (iv) R_{(μ,η)}: every stage at ν′⁺ with ν′ ≥ μ is (ν′+1)-strategically closed, so the piece is
  (μ+1)-strategically closed [I1]. (P1).

Each lemma holds for every generic over the respective intermediate model, so they compose. ∎

*Use.* With [F]'s dense frame at ℵ_ω, SCP_m⁺ holds in L⁻[K^glob]: factor off the high part as in [COF] Cor 6.7,
and apply [COF] §5.4 over the GCH ground (I countable). So by Prop 9.3 it holds in W_{ℵ_ω} for every m. The
capture input of Theorem R_m, and hence of ¬(K) at ℵ_ω, survives the whole design. Whether [F]'s proof of ¬(K)
uses SCP_m⁺ only as a black box is plausible, not checked. The same holds at every η of cofinality ω whose frame is
countable.

**9.4 The dense-level obstruction, for the tower [observation: PROVED; consequence: transport of the tower open].**
- *Where it is.* In the tower of [F] 9.2 / [COF] 6.2, block n (models of size μ_n) captures on I_n ∋ the coordinate
  with σ = μ_n⁺ (§9.0). The stage at μ_n contains piece (iii), A(μ_n) ∗ Build, of size μ_n⁺ = σ_min(I_n). A
  block-wise version of (P2) would take the sup f* of witnesses over |R| = μ_n⁺ many conditions, and at the
  coordinate i_0 with σ_{i_0} = μ_n⁺ that sup can be μ_n⁺. So the argument of Lemma 9.2 fails there.
- *Why the piece cannot be avoided in 𝔻1.* A(μ_n) prepares width μ_n, which the killer of μ_n⁺ needs, and (SC3) puts
  it before the builder at η⁺. P_Λ^ρ at a successor of a singular has the same profile.
- *What is not claimed.*
  - This is not a counterexample. Take Fn(μ⁺, 2, μ), a forcing of the same profile, and Ȧ = {t : t(i_0) ∈ Ẋ}, with
    Ẋ the generic subset. Capture holds by direct density: given the C⃗-property of §9.5, {t : t(i_0) > γ} is
    lmC-cofinal, so by (d) in V the values t_ζ(i_0) are unbounded in χ(i_0). There are therefore ≥ μ of them, and
    a condition of size < μ cannot exclude them all.
  - Tower versions of (P1) and (P2) have not been written at all. The block clause refers to M′^{(n+1)} while the
    heights come from M′^{(i)}, and the fusion must run block by block, as in §9.6. So even away from the one bad
    coordinate, the transport of the tower is SKETCH.
  - A route around the bad coordinate is (G-Q1) in §11.
- *Consequence.* With the present tools the label layer (Theorem D) is not known in W_η of 𝔻1 at any η, ℵ_ω
  included, although it is PROVED in L[K] ([F]) and in L[K] of [COF] Cor 6.7.

**9.5 [COF]'s beyond-ω2 obstruction in this language.**

(C2) says that capture vectors must be ground objects. (P1) and (P2) need every forcing between the capture
model and W_η to add no new |I|-sequences.
- *cf η = ω with a countable frame:* harmless. No forcing in the designs adds ω-sequences.
- *cf η = ω1, or |δ| = ℵ1 ([COF]'s frames, |I| = ℵ1):* in 𝔻1 the stage S_{ℵ1} (A(ℵ1) is only countably closed)
  adds new ω1-sequences.
  - Moreover, (P2) does not just lack a proof there; ground capture fails outright for suitable Ȧ. Let X ∈ M′[G]
    be a new subset of I_μ. Assume each C⃗^{(i)} has, above every γ < σ_i, points β of cofinality ω and of
    cofinality ω1 with min C^{(i)}_β > γ (true for generic C⃗ by the raising arguments of [F] §5; not re-proved).
    Then A = {t : ∀i ∈ I_μ (cf t(i) = ω ⇔ i ∈ X)} ∈ M′[G] is lmC-cofinal. But X = {i : cf t(i) = ω} for every
    t ∈ A, so A contains no ground vector and no ground t_ζ. So any preservation proof must produce new capture
    points.
  - Hence 𝔻1′: S_{ℵ1} goes first. Every later forcing (K^glob, and the stages S_σ and C(σ) with σ ≥ ℵ2) is
    (ω1+1)-strategically closed (B(ℵ1) is only < ω2-strategically closed), so it adds no ω1-sequences.
    (E5)(iii) is the price.
- *|I| ≥ ℵ2* (η = ℵ_δ with |δ| ≥ ℵ2 and [COF]'s consecutive levels):
  - Inside the capture model L⁻[K^glob], the low factor C(ℵ2) (needed by the η < ℵ_{ω2}) adds new ℵ2-sequences.
    This is [COF]'s (C2) for the local theorem itself.
  - In the transport through R, S_{ℵ1} and S_{ℵ2} add new ℵ2-sequences (A(ℵ2) is only < ℵ2-closed).
  - S_{ℵ2} cannot be moved before K^glob: it contains B(ℵ1), the builder of the killer of ℵ2, which must follow
    C(ℵ2) ∈ K^glob (SC1). C(ℵ2) cannot leave the product without changing the local theorems at η < ℵ_{ω2}, and
    that change is design 𝔻2.
  - So **in 𝔻1 the method fails at every η = ℵ_δ with |δ| ≥ ℵ2 whose frame has size |δ|.**
- This is [COF] 7.2's obstruction ("low coordinates add new capture witnesses"). It holds for the global design
  as well as for the product alone.
- *Repairs.*
  - (a) Countable frames at every cf-ω η. This is possible with consecutive levels only if η = ℵ_{α+ω}: levels
    (α, α+ω). Not if δ is a limit of limits.
  - (b) A Theorem B with thin level sets, which is also what fixed points need ([COF] 7.3).
  - (c) "Small forcing first": design 𝔻2. For the C-adders alone this principle is now realised by [COF] §11
    (Definition 11.2, the segment iteration; Theorem 11.4, PROVED: one model with the label layer at every
    non-fixed-point singular). The global version must also place the [Elc26] stages whose cardinals lie inside
    a segment. If they come after the segment's product, they are small forcing for the η of that segment, and the
    tower transport of §9.4 returns. If they are interleaved, the segment's local theorem must be proved for an
    iteration (LC^{it}, §9.6).

**9.6 Design 𝔻2 and the capture tower [SKETCH].** In 𝔻2, let W_{(μ)} be the model just after stage μ (that is,
after C(μ) ∗ S_μ). The rest of the iteration below η, T_μ = C(μ⁺) ∗ S_{μ⁺} ∗ ⋯, is (μ+1)-strategically closed (§3.1,
[I1]).
- *Single level.* All small forcing, including the dangerous piece (iii) of 9.4, is in the ground W_{(μ)}. So
  SCP^μ in W_η reduces to **Theorem 6.4 of [F] for T_μ over W_{(μ)}**. The captured C-coordinates of T_μ alternate
  with stages of [Elc26]:
  - fuse the C(σ_i) with [F]'s explicit ladder rule;
  - fuse the other stages with their strategies;
  - the small coordinates (σ_i ≤ μ) are already in the ground, so no "answers" are needed.

  No (P2) step is needed. Capture vectors indexed by I, |I| ≤ μ, lie in W_{(μ)}, so (C2) disappears at every η, and
  so does (C4) (no size bound on the small part).
- *Tower.* Build block n of the tower (the level μ_n) in W_{(μ_n)}, as the Skolem hulls there of the earlier
  blocks' models evaluated by names, and fuse T_{μ_n} along block n from the condition left by block n−1.
  - For an ω-length tower (cf η = ω, [F]-type blocks), each coordinate of the iteration is touched by finitely
    many blocks (those with μ_n below it), so the final condition is a well-defined full-support condition and no
    ω-limit of passes is needed. **This fails for [COF]'s frames:** there a coordinate i ≥ ω is fused in every
    block n < i ([COF] 6.2), so limit passes, with lower bounds of passes, are needed.
  - Block n's starting condition and the earlier t_ζ lie in M′^{(n+1)} by (a) and (d) of [F] 9.2.
  - Monotonicity keeps what earlier blocks forced.
- *Pitfalls found on the way (and avoided by this order).*
  - One combined fusion across a c.c. piece fails: the capture step of (P1) needs an immediate extension below r′,
    and ladder choices cannot depend on a later generic.
  - A component-wise recursion fails at limit stages of the iteration.
- *Status.* SKETCH. The new local input is **LC^{it}(η): [F] Lemma 9.2 / [COF] §6.2 for the interleaved tail
  iterations T_{μ_n}**. It looks like a rewriting of [F] 6.4/9.2 with strategies for the non-C stages, but it has
  not been written out, and [F] Lemma 5.5(b) (Raise) and the staircase must be re-checked for an iteration.

**9.7 Sparse frames vs. Theorem B [HOPE].** The tower version of the (P2) argument needs μ_n⁺ not to be captured in
block n. But [F]/[COF] Theorem B
copies through injections π_i: ω_i → P_{<i} into earlier blocks. This needs |P_{<i}| ≥ ℵ_i, hence consecutive
levels ([COF] 7.3). Padding the blocks does not help: padded positions carry no information, so agreements there
are unbounded. A sparse frame would therefore need **Theorem-B levels (consecutive) distinct from LHR-capture
coordinates (sparse)**, i.e. a Theorem D that asks for G^{(i)}-adjacency only at sparse i. Not checked; we do not
know whether it is true.

## 10. What [COF]'s beyond-ω2 obstruction means for Theorem G

- **Theorem G is not affected.** It takes LH^glob(η) as a hypothesis at every singular η and never uses capture.
  Corollary G′ restricts it to η < ℵ_{ω2}, the range of [COF] Cor 6.7.
- **The obstruction lives in the transport T_𝔻(η)**, i.e. in getting LH^glob(η) from the local theory.
  - In 𝔻1/𝔻1′ it bites at every η = ℵ_δ with |δ| ≥ ℵ2, for frames of size |δ| (§9.5).
  - Independently, the tower SCP_ω (the input of the label layer) is not known to survive the [Elc26] stage at each
    block level (§9.4), at every η, ℵ_ω included.
  - The single-level capture (the input of ¬(K)) does survive, for countable frames (Prop 9.3).
  - So with the present local theorems **no singular η has T_𝔻(η) proved.** This holds even below ℵ_{ω2}, where the
    label layer itself is PROVED in L[K].
- **"Small forcing first" is the common repair** (𝔻2, §9.6). For the C-adders alone, [COF] §11's segment
  iteration realises it and PROVES the label layer at all non-fixed points in one model. The global form needs the
  [Elc26] stages inside each segment to be placed so that they lie in the ground of the capture, i.e. LC^{it}.
  What remains at η ≥ ℵ_{ω2} in 𝔻2 is otherwise purely local: fixed points need a redesigned Theorem B ([COF] §12),
  and non-fixed points are handled by [COF] §§10–11 in product form.
- **The full list for a refutation of #1175 at ℵ1**, beyond Theorem G:
  - (i) LC^{it}(η) at every singular η (§9.6), or a tower transport through the [Elc26] stages (§9.4, G-Q1);
  - (ii) ¬(K) and Theorem D from the capture principles as black boxes (§8);
  - (iii) a fixed-point Theorem B ([COF] §12);
  - (iv) the reply layer (N2) at every η;
  - (v) (E5);
  - (vi) the outline-level [Elc26] black boxes (E1)–(E4).

  *Phase 2:*
  - (v) and (vi) are PROVED in [ELC].
  - (i) is PROVED for design 𝔻4 at every non-fixed point ([TOWER] Thm 4.3, Cor 5.2).
  - (ii) is done for the label layer: [TOWER] Cor 4.4, following [COF] 13.4's substitution pattern.
  - So for 𝔻4 the list is (iii) fixed points and (iv) the reply layer, plus [LIT-*].

  The cof agent works on (iii), and p1175reply/opp/direct on (iv).

## 11. Open items raised here

- (G-Q1) A tower version of (P1)/(P2), refined at the bad coordinate for < μ-closed, μ⁺-c.c. forcings with
  conditions of size < μ. It would close the dense-level gap of the tower in 𝔻1 and give T_𝔻1(η) for
  η < ℵ_{ω2} from [COF] Cor 6.7. **A concrete route (HOPE):**
  - Suppose R ∩ M′ ⋖ R for the capture models M′. Then G ∩ M′ is V-generic for R ∩ M′.
  - D = {r′ : ∃ζ, r′ ⊩ t_ζ ∈ Ȧ} ∩ M′ is dense below r0 in R ∩ M′, by ground capture applied to
    A^r = {t : ∃r′ ≤ r (r′ ⊩ ť ∈ Ȧ)} ∈ M′ for r ∈ M′.
  - So capture holds with no bound on |R| at all.

  R ∩ M′ ⋖ R is plausible for the Fn-like pieces A(μ), B(ρ), P_Λ^ρ via r ↦ r↾M′, if M′ is < μ-closed. In turn,
  < μ-closed capture models look attainable in [F] Lemma 9.2: add [M_ν]^{<μ} ⊆ M_{ν+1} (GCH), and note that the
  small part of K is (μ-c.c.) × C(μ), with C(μ) adding no < μ-sequences. Neither step is checked; for the
  two-step pieces the projection must be checked for iterations.
- (G-Q2) LC^{it}: [F] Lemma 9.2 for interleaved iterations (§9.6). **Phase 2: PROVED for level iterations**
  ([TOWER] Theorem 4.3), hence for 𝔻4. For 𝔻2 itself it stays open: its Q(σ) lie inside the low parts and are not
  c.c.
- (G-Q3) Does countable forcing preserve χ = η⁺ for the killer of [U] (Lemma 5.4)? **Phase 2: yes**, and so does
  any forcing of dense size ≤ η ([TOWER] Lemma 1.1). Does < λ-closed forcing preserve (S_ℵ1) for it (§5)? Still
  open, and no longer needed: (E5)(i) is PROVED.
- (G-Q4) (E5) in full. **Phase 2: PROVED**, [ELC] Cor 9.1.
- (G-Q5) A Theorem D with sparse LHR coordinates over consecutive Theorem-B levels (§9.7).

## 12. Referee record

**R1 (1 Jan 2027, about 13:25 CET; blind referee, Claude Opus 5.5, read-only, no web; read [U], [F], [COF], [D],
REVIEW-ELC directly).**

*Verdict.* No error in Lemma 1.1, Lemmas 5.1–5.4, Lemma 6.1, Theorem G, Lemmas 9.1–9.2 or Prop 9.3; all fixes
local. Corollary G′ needed the Γ correction. §9.4 was misattributed: as first written, it did not hold for the
single-level principle, and it has not been established for the tower.

Item by item:
- Lemma 1.1: HOLDS. Lemma 5.2: HOLDS. Lemma 5.4: HOLDS.
- Lemma 5.1: HOLDS WITH FIX (class clause). Lemma 5.3: HOLDS WITH FIX (wording).
- Lemma 6.1: HOLDS WITH FIX (K^glob split off by one; GCH at regular σ; (S2) needed; GCH in intermediate models).
- Theorem G: HOLDS as an assembly (GCH in intermediate models to be stated).
- Corollary G′: HOLDS WITH FIX (Γ must include successors of singulars; S_{ℵ1} first).
- Lemma 9.1 (P1): HOLDS; regularity trick, genericity and (a)–(d) checked; cosmetic fix in the dense-set move.
- Lemma 9.2 (P2): HOLDS, each hypothesis used once.
- Prop 9.3: HOLDS ("countably closed" should be "adds no ω-sequences").
- §9.4: observation HOLDS (the Fn example given the C⃗-property); premise WRONG. [F] has I_m = {i > m}, so SCP_m⁺
  captures only above μ⁺, and μ⁺ is captured only in the tower blocks.
- §9.5 failure claim: HOLDS modulo the C⃗-property and cofinality preservation. "ω2-strategically closed" should be
  "(ω1+1)-strategically closed".
- Table §3.1: agrees with the sources ([Elc26]'s builder: c.c., not Knaster, only c.c. used). (SC1)–(SC3): correctly
  derived; (SC1) is sufficient, not necessary.
- SKETCH items: §9.6 "finitely many blocks" is false for [COF]'s frames. §8/§10 cited [COF] 7.1/7.2 as SKETCH, but
  [COF] §§10–11 are now PROVED.

*Fixes, all applied in this version:*
1. Γ = all successors ≥ ℵ2 (§3.1, §3.3; W_η is now the model just before P^η).
2. §9.0 rewritten: single-level vs. tower capture, with the correct I_m. Prop 9.3 drops the sparse hypothesis and
   covers [F]'s SCP_m⁺ with dense frames. §9.4, §0, §8 and §10 are recast for the tower.
3. Lemma 6.1 rewritten (the K^glob split via a putative cofinality κ′, GCH via |R_{<σ}| ≤ σ and (S4), (S2) cited,
   intermediate models).
4. Lemma 5.1 class clause; Lemma 5.3 wording.
5. Prop 9.3(iii) "adds no ω-sequences"; §9.5 "(ω1+1)-strategically closed".
6. §9.6: "finitely many blocks" restricted to ω-towers; limit passes are needed for [COF]'s frames.
7. [COF] §§10–11 status updated (§8, §9.5 repair (c), §10).

## 13. Phase 2 record ([ELC] §8 applied; [TOWER])

How each of [ELC]'s seven remarks is handled:
- (D1) (E3) at B(ρ) is positional. This is now the requirement (P-pos) in §3.2. It is stated as part of the designs,
  and checked for 𝔻1, 𝔻1′ and 𝔻2. 𝔻4 keeps "builder directly after A(ν)" and replaces "nothing between Q(ν) and
  A(ν)" by [TOWER] Lemmas 3.1–3.2.
- (D2) The preparation is Prep(ν) = (M)_ν + functional ♦_ν (§4). H_ν is internal to stage ν.
- (D3) (E1) needs only GCH + Prep(ν) where B(ν) is forced (§4).
- (D4) Lemma 6.1's bound |R_{<σ}| ≤ σ concerns dense subsets. It follows from the dense form of (S1) by [TOWER]
  Lemma 2.1, so no [Elc26] §7 presentations are needed (§6).
- (D5) Strategic closure with arbitrary moves: [ELC] Lemma 2.4(a), §4 (§4 here).
- (D6) The local copy of [Elc26] lacks §§6–8, 11; [ELC] re-proves what is used from them (§4).
- (D7) In 𝔻1′, K^glob is computed in L⁻[G_{S_ℵ1}] (§3.3, §4 (E5)(iii), Theorem G).

Theorem G's hypothesis list is restated exactly in §7: (H-lit), (H-prof), (H-U), (H-loc). No (E)-hypothesis
remains.

[TOWER] adds:
- Lemma 1.1, superseding Lemma 5.4;
- design 𝔻4;
- Theorem 4.3, the capture tower after a level iteration;
- Cor 5.2, the label layer in W_η[P^η] of 𝔻4 at non-fixed points;
- Theorem 5.3 (G4).

Its referee record is [TOWER] §8.
