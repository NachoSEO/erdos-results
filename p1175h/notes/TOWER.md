# TOWER.md: the capture tower with the C-adders interleaved with the [Elc26] stages

Phase 2 of p1175glob. Started 1 Jan 2027, 13:33 CET; phase-2 version 14:46 CET (referee R1, §8); phase 3 (§§9–10) added from 15:05 CET, referee R2 in §11.
Labels as in GLOBAL.md: **PROVED** (complete argument, self-checked, blind-refereed in §8), **SKETCH**, **HOPE**.

Sources:
- [G] = GLOBAL.md (this folder);
- [ELC] = p1175elc/ELC.md, which re-proves (E1)–(E4) and [G]'s (E5) (Cor 9.1), refereed there;
- [F], [U], [COF] and [Elc26] as in [G]; [COF] is read in its current version (§§10–13).

By the coordinator's instruction (E5) is not redone here: it is [ELC] Cor 9.1. What is new here is the capture lemma
(§4), and what a design needs around it (§§1–3, 5).

## 0. Summary

| item | status |
|---|---|
| Lemma 1.1 (T1): if R has a dense subset of size ≤ κ, then χ^V(X) ≤ κ·χ^{V[G]}(X). So forcing of dense size ≤ η keeps χ = η⁺ (supersedes [G] Lemma 5.4; answers the first half of [G] G-Q3) | PROVED |
| Lemma 2.1: dense sizes of two-step and full-support iterations from dense sizes of the iterands (no presentations needed; closes [ELC] (D4) for [G] Lemma 6.1) | PROVED |
| §2: design 𝔻4. First all graph orders Q(σ), then the **levels** F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν) (σ = ν⁺) in increasing order. Scheduling, cardinals, GCH (Lemma 2.4) | definition; checks PROVED modulo [LIT-CF], [I1], [I2] |
| Lemma 3.1: [ELC] Thm 3.4, Thm 6.4 and Cor 6.5/9.1 use the graph H_ν only through χ(H_ν) = ν⁺ and the ω-colourability of its small parts. So they hold over any GCH model with such a graph | PROVED (a re-reading of [ELC]) |
| Lemma 3.2: in 𝔻4 the graph H_σ keeps both properties up to A(σ) (by T1) | PROVED modulo [ELC] Lemma 2.5 |
| Cor 3.3: in 𝔻4, Prep(ν) holds where B(ν) is forced, and B(ν) adds a killer of ν⁺ | PROVED modulo [ELC] |
| Lemma 4.1: profile of a level iteration, in particular **the low part 𝕃_n is ℵ_{n+2}-c.c.** | PROVED |
| **Theorem 4.3 (LC): the capture tower SCP_δ (with a base) after a level iteration**, i.e. with the C-adders alternating with [Elc26]-type pieces | **PROVED** |
| Cor 4.4: Theorem D (χ(N_η) = η⁺) and Row's label layer ([COF] Cor 6.8) after a level iteration and P^η | PROVED modulo LIT-ρ, LIT-LHR, [E, Lemma 8.2] |
| **Cor 5.2: in 𝔻4 the label layer holds in W_η[P^η], the model where Row has to win, at every singular η that is not a fixed point** | **PROVED** modulo the same |
| Theorem 5.3 (G4): the global theorem for 𝔻4. The open local input is LH^free(η) at non-fixed points (Row wins 𝔊^{T,W}_η in W_η[P^η × R^η], e.g. with the π-rows; 15:40 restatement after the audit, p1175audit item 3), and LH^glob at fixed points | PROVED modulo the listed hypotheses |
| Cor 5.4: a set forcing over L (𝔻4 below the least fixed point φ_0) with GCH, the label layer at every singular η < φ_0, and killers at all successors of regulars < φ_0. With the reply layer, no witness for ℵ1 is ≤ φ_0 | PROVED modulo the same (R1 second pass, §8: holds after 3 fixes, applied) |
| §6: the coordinator's other order (all C-adders and all P^η first, then the [Elc26] stages) gives back [G] §9.4's open transport; T1 does not reach it | observation PROVED |
| **Phase 3.** Theorem 9.1: SCP_m⁺ (single level, m = j_0 or successor) after a level iteration; Cor 9.2: Theorem R_m and level-exact ¬(K) in 𝔻4; Lemma 9.3: [GUESS]'s λ-closed R^η in the X-slot costs 𝔻4 nothing. §9.0: [GUESS] 8.6 and [OPP3] use only SCP_ω (= Theorem 4.3) | PROVED modulo [LIT-IT] (9.2 also LIT-ρ, LIT-LHR); refereed R2 (§11), fixes applied |
| Lemma 10.2: layered ground tops at segment starts (the phase-2 "obstruction" dissolves: j_m is a successor, ℙ_{j_m} is ℵ_{j_m+1}-c.c.); Theorem 10.3: SCP at fixed points not limits of fixed points; Cor 10.4–10.5: label layer there in 𝔻4, set model below φ_ω | PROVED modulo [LIT-IT] and [COF] 12.10, 13.2; refereed R2, fixes applied |
| Lemma 10.6: at a fixed-point coordinate ℙ_x has an antichain of size x⁺ (so [COF] 13.14's singleton layers and name tops); Theorem 10.7 and Cor 10.8: SCP and the label layer at **every fixed point of countable cofinality** in 𝔻4 over L⁻ (antichains replace [COF] 13.13); Cor 10.9: set model below φ_{ω1}, no witness ≤ φ_{ω1} relative to the reply layer | PROVED modulo [LIT-IT] and [COF] 13.2, 13.7, 13.8(c), 13.11–13.12, 13.16 (N1)–(N6); refereed R2, fixes applied |
| **Phase 4 (§12).** Lemma 12.1: [COF] 13.8(c)'s window starts st (N(j) ≤ |j| + ℵ0) exist at every cofinality; Cor 12.2: Raise positions; Thm 12.3: SCP at every fixed point below the least weakly inaccessible, any cofinality, in 𝔻4; Thm 12.4: χ(H^{(J′,η)}) > η for all J′ ⊆ J; Cor 12.5: plug-in interface; **Cor 12.7: with [COF] §14's hybrid rows, the label layer at fixed points of uncountable cofinality in 𝔻4; Cor 12.8: the label layer at every singular in 𝔻4** | PROVED modulo [LIT-IT], LIT-ρ, LIT-LHR and [COF] 6.3–6.6, 13.11–13.12, 13.16 as cited (12.7–12.8 also [COF] 14.1–14.4, refereed R11); refereed R3 (§13), fixes applied |
| **Phase 5 (§14).** Lemma 14.1: lev = l(ρ̄); Prop 14.2: agreement covering W(u, r̄) for the windowed and hybrid rows at fixed points (depends only on u, r̄ and the design); Cor 14.3: commitments (W), no faulty move in 𝔊^{T,W}_η, windows < η, constant-reply Opponents lose; Cor 14.4: the same in 𝔻4 at every fixed point; Remark 14.5: windows not level-exact, (SL^T) not delivered at fixed points | PROVED modulo LIT-ρ, [E, Lemma 8.2] and the proof of [COF] 14.2; **refereed R4 (§15): all hold, 2 small fixes applied, Remark 14.5 corrected** |

All items above up to Theorem 5.3, and §6, were checked by the blind referee R1 (§8): no FAILS, and every fix has
been applied.

**Bottom line.**
- The missing capture lemma is proved, for a re-ordered design.
- [G] §9.4's dense-level obstruction came from a piece of size μ⁺ at the block level μ (A(μ) ∗ Build), sitting where
  [F]'s "answers" must fit inside models of size μ.
  - In a level iteration that piece comes before every C-adder above it.
  - At block n the whole low part, the bad piece included, is ℵ_{n+2}-c.c.
  - So [F]'s single answer per stage is replaced by a **maximal antichain of answers**, mixed into one name for the
    high part.
  - The antichain has size ℵ_{n+1}, lies inside the block-n models, and its witnesses have a bounded supremum at
    every captured coordinate, ω_{n+2} included.
- The graph orders Q(σ) are not c.c., so they have to leave the levels. 𝔻4 forces them all first.
  - This breaks [ELC]'s positional condition (D1), "nothing between Q(ν) and A(ν)".
  - Lemmas 3.1–3.2 repair it: [ELC]'s argument needs only χ(H_ν) = ν⁺ and small parts ω-colourable at A(ν), and
    what 𝔻4 puts in between is either too closed to matter or has dense size ≤ ν (T1).
  - The builder still comes directly after A(ν), as (D1) requires.
- In 𝔻4 the label layer at every non-fixed-point singular η holds in W_η[P^η]. What is still open for a refutation
  of #1175 at ℵ1:
  - the reply layer (N2) in W_η[P^η];
  - fixed points;
  - [LIT-*].

## 1. Chromatic number and forcing of small size

**Lemma 1.1 (T1) [PROVED].** Let X ∈ V be a graph, R a forcing with a dense subset D of size ≤ κ (κ infinite), and
p ∈ R with p ⊩ "ċ is a proper colouring of X̌ with μ̌ colours". Then X has a proper colouring in V with ≤ κ·μ colours.
Hence χ^V(X) ≤ κ·χ^{V[G]}(X) for every R-generic G.

*Proof.* For each vertex y choose r_y ∈ D with r_y ≤ p, and α_y < μ, with r_y ⊩ ċ(y) = α_y. Put d(y) = (r_y, α_y).
Suppose {t, y} is an edge with d(t) = d(y) = (r, α). Then r ⊩ ċ(t) = α = ċ(y), while r ≤ p forces ċ(t) ≠ ċ(y); this
is impossible. So d is a proper colouring with values in D × μ. For the second claim, let p ∈ G force
χ(X) = χ^{V[G]}(X). ∎

**Consequences.**
- (a) Let η be singular, χ^V(X) = η⁺, and let R have a dense subset of size ≤ η. Then χ(X) = η⁺ in V[G].
  - If χ^{V[G]}(X) ≤ η, then χ^V(X) ≤ η. And R is η⁺-c.c., so η⁺ is preserved.
  - This supersedes [G] Lemma 5.4. It answers the first half of [G] G-Q3: countable forcing, and indeed any forcing
    of dense size ≤ η, keeps χ = η⁺ for [U]'s killer. (S_ℵ1) is a different matter ([G] Lemma 5.3).
- (b) *Iterations.* If each iterand of a finite iteration is forced to have a dense subset of size ≤ κ, apply T1
  once per iterand. For infinite iterations, bound the dense size of the whole iteration by Lemma 2.1 and apply T1
  once (as in Lemma 3.2).
- (c) *Limits.* T1 says nothing once the dense size exceeds the colour bound. An example is the full-support
  iteration of all [Elc26] stages below a singular η, of dense size η⁺ (§6).

## 2. Design 𝔻4

**Lemma 2.1 (dense sizes) [PROVED].**
- (a) Let D ⊆ P be dense with |D| ≤ κ. Let μ ≥ κ be a cardinal and ⊩_P "Q̇ has a dense subset of size ≤ μ̌". Then
  P ∗ Q̇ has a dense subset of size ≤ μ.
- (b) Let ⟨P_k, Q̇_k : k < i⟩ be a full-support iteration. Suppose that for each k < i, P_k has a dense subset D_k of
  size ≤ κ_k, P_k is κ_k⁺-c.c., and ⊩_{P_k} "Q̇_k has a dense subset of size ≤ μ_k". Then P_i has a dense subset of
  size ≤ ∏_{k<i} κ_k^{κ_k}·μ_k^{κ_k}.

*Proof.*
- (a) Let ḟ be a P-name with ⊩ "ḟ: μ → Q̇ has dense range". Given (p, q̇), p forces that some ξ has ḟ(ξ) ≤ q̇, so
  some p′ ≤ p in D and some ξ < μ satisfy p′ ⊩ ḟ(ξ̌) ≤ q̇. Then (p′, ḟ(ξ̌)) ≤ (p, q̇). So
  {(p, ḟ(ξ̌)) : p ∈ D, ξ < μ} is dense, and it has size ≤ κ·μ.
- (b) Let ḟ_k be as in (a) for Q̇_k. Let N_k be the set of P_k-names of the form "ḟ_k(ξ(a)) for the a ∈ 𝒜 in the
  generic", where 𝒜 ⊆ D_k is a maximal antichain and ξ: 𝒜 → μ_k. Then |N_k| ≤ κ_k^{κ_k}·μ_k^{κ_k}.
  - Every condition r is equivalent to one with ⊩_{P_k} r(k) ∈ Q̇_k for all k (normal form: r(k) if r↾k is in the
    generic, 1 otherwise; [COF] 13.3 (W1)).
  - For such r and each k, the p ∈ D_k that decide some ξ with p ⊩ ḟ_k(ξ) ≤ r(k) are dense in P_k. Let 𝒜_k be a
    maximal antichain of them and r′(k) ∈ N_k the corresponding name.
  - Then ⊩ r′(k) ≤ r(k) outright, so r′ ≤ r. The r′ with r′(k) ∈ N_k for all k form a dense set of the stated
    size. ∎

**2.2 Notation.** Over L⁻ ([G] §2: no inaccessibles, GCH). For a successor cardinal σ = ν⁺:
- X_σ = P^ν × R^ν if ν is a singular non-fixed point, X_σ = P^ν if ν is a fixed point, trivial otherwise.
  - P^ν is the □_ν-forcing ([G] §3.1, [COF] §5.3).
  - R^ν is the free coordinate of [GUESS] 8.10 / [FREE] §1. Its conditions are the s with dom s ⊆ ν⁺,
    |dom s| ≤ ν and s(v) = ⟨π_m(v) : m ∈ J*⟩, π_m(v) < ω_{m+1}. It is computed in W_ν, with J* from ν's base.
  - P^ν × R^ν is (ν+1)-strategically closed, of size ν⁺, and R^ν is < ν⁺-closed (Lemma 9.3).
  - This placement is [GUESS] 8.15(d) = [FREE] Prop F.8(c) = Lemma 9.3, adopted 15:17 after the audit
    (p1175audit items 3–4). So fixed rows give a genuine Row w.s. in W_ν[X_{ν⁺}]; that w.s. reaches W_ν⁺ by [G]
    Lemma 5.2, and [COF] 2.1 builds the killer at every cofinality. At fixed points there are no π-rows yet
    (MAP O6), so R^ν is omitted there; putting it in would be harmless by the same profile.
  - *R^ν at fixed points (design rule, 15:40).* If the 𝔖^{0,T} layer at a fixed point ν (O6; p1175free is doing
    it at cf ω) uses a free coordinate R^ν = R^ν_{J*} for some J* ⊆ J, put X_{ν⁺} := P^ν × R^ν there too.
    - Lemma 9.3's proof uses only the profile: R^ν is < ν⁺-closed, of size (ν⁺)^ν = ν⁺ under GCH. So it applies verbatim.
    - The label-layer results at ν (Cor 10.4, 10.8, 12.7, all stated in W_ν[P^ν]) pass to W_ν[P^ν × R^ν] and to
      W_ν⁺ by Cor 5.2's addendum.
    - Theorem 5.3's hypothesis at such ν then reads "Row has a w.s. in W_ν[X_{ν⁺}]", as at non-fixed points.
- C(σ) = [F]'s Q_i on σ (Def 6.0) if σ ≥ ℵ2, trivial for σ = ℵ1;
- A(σ) = [ELC] Def 3.1 (matrix × ♦) on the graph H_σ added by Q(σ);
- Build(ν) = B(ν) ([ELC] §4) if ν is regular uncountable, P_Λ^ν ([U] Def 4.1, [COF] Thm 2.1) if ν is singular,
  trivial if ν = ℵ0.

The **level** at σ is F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν), each factor computed in the current model. P_Λ^ν is
defined over any GCH model ([U] Def 4.1). Only its effect depends on whether Row wins there.

**Definition 2.3 (𝔻4).**
- First 𝒬: the full-support class iteration over L⁻ of the Q(σ), σ ≥ ℵ1 successor, in increasing order, each Q(σ)
  ([ELC] §2) computed in the current model.
- Then 𝕃ev: the full-support class iteration over L⁻[𝒬] of the levels F_σ, σ ≥ ℵ1 successor, in increasing order.
- For a singular η, **W_η** is the model just before X_{η⁺} (= P^η × R^η, or P^η at a fixed point). That is, it is
  L⁻[𝒬] followed by the levels σ < η. **W_η⁺** is the model just before P_Λ^η, i.e.
  W_η[X_{η⁺}][C(η⁺)][A(η⁺)].

*Scheduling [PROVED from the profiles].* The profiles are [ELC] Prop 7.1 for Q, A and B, and [G] §3.1 for C, P^ν
and P_Λ^ν.
- B(ν) is σ-strategically closed and σ⁺-Knaster ([ELC] (D4)).
- P_Λ^ν is σ-strategically closed (with arbitrary moves) by the uniform fusion strategy: [U] Lemma 4.4 in the form
  of [ELC] §4 and Cor 9.1(i). It is σ⁺-Knaster by [U] Lemma 4.5. Below, only its (ν+1)-strategic closure is used,
  which [G]'s "< σ-strategically closed" already gives. The one exception is "(Label layer first)", which uses the
  uniform strategy.
- F_σ is (ν+1)-strategically closed, and the levels after it are (σ+1)-strategically closed.
- (SC1) After Build(ν), the builder of the killer of σ, come only:
  - C(σ⁺), A(σ⁺) and Build(σ), which are σ⁺-strategically closed (X_{σ⁺} is trivial, σ being regular);
  - higher levels, which are (σ⁺+1)-strategically closed.

  None of them adds a subset of σ. Likewise after P_Λ^η (builder of η⁺) nothing adds a subset of η⁺. No Q(τ) comes
  after any builder.
- (SC2) A(σ) precedes Build(ν) in F_σ, and B(σ) in F_{σ⁺}.
- (D1 of [ELC], builder half) **Build(ρ) comes directly after A(ν) in F_ν** (ν = ρ⁺), over the same model.
- (SC3) Every piece that adds subsets of some τ < η is in a level < η⁺ or in 𝒬, so it precedes P_Λ^η.
- (Label layer first) X_{η⁺} (P^η, with R^η) precedes C(η⁺) ∗ A(η⁺) ∗ P_Λ^η, which is η⁺-strategically closed.
  R^η adds subsets of η⁺ only, and it precedes P_Λ^η ((SC3)).

**Lemma 2.4 (ZFC, cardinals, GCH) [PROVED modulo [LIT-CF], [I1], [I2] and the profiles].** L⁻^{𝔻4} and every
intermediate model satisfy ZFC + GCH and have the cardinals and cofinalities of L⁻.

*Proof.* [G] Lemma 6.1's argument for the iteration ("the stages", "the iteration", "regularity", "GCH"), run twice:
- first with T_σ := Q(σ). Its profile: dense size σ⁺; σ⁺-strategically closed, so no σ-sequences are added and σ⁺ is
  preserved; GCH is preserved;
- then over L⁻[𝒬] with T_σ := F_σ. Its profile: dense size σ⁺ by Lemma 2.1(a); (ν+1)-strategically closed; X_σ,
  C(σ) of size ≤ σ and A(σ) ∗ Build(ν) σ⁺-c.c.; GCH is preserved.

Two ingredients replace [G]'s counting:
- *The bound |R_{<σ}| ≤ σ*, as a dense size, comes from Lemma 2.1:
  - for σ = ν⁺ with ν a successor, R_{<σ} = R_{<ν} ∗ T_ν, which gives ν·σ = σ;
  - for σ = λ⁺ with λ a limit cardinal, the product in 2.1(b) has ≤ λ factors, each < λ (the factor for τ < λ is
    ≤ τ^τ·(τ⁺)^τ = τ⁺), so it is ≤ λ^λ = λ⁺ = σ under GCH.

  So [ELC] (D4)'s worry about presentations does not arise.
- *ZFC*: [LIT-CF], for each of the two class forcings. The second one is over L⁻[𝒬], a model of the form L_{κ_0}[A];
  every tail beyond κ is (κ+1)-strategically closed. ∎

## 3. The [Elc26] stages in 𝔻4

Prep(ν) is as in [ELC] §1 and (D2): the A(ν)-rows with (M)_ν, and a functional ♦_ν-sequence.

**Lemma 3.1 (what [ELC] needs of H) [PROVED: a re-reading of [ELC] §§3, 6, 9].** Let W ⊨ ZFC + GCH, ν regular
uncountable, and H ∈ W a graph on ν⁺ such that:
- (H1) χ(H) = ν⁺;
- (H2) H[Y] has a proper ω-colouring for every Y ⊆ ν⁺ with |Y| < ν.

Then, with A(ν) built on H over W:
- (i) A(ν) forces Prep(ν) ([ELC] Thm 3.4);
- (ii) if Ḃ is ν-small of column type ([ELC] Def 6.3) over W, then A(ν) ∗ Ḃ forces Prep(ν) ([ELC] Thm 6.4);
- (iii) B(ρ) (ν = ρ⁺, ρ regular) and P_Λ^ρ (ν = ρ⁺, ρ singular), defined in W^{A(ν)}, are ν-small of column type
  ([ELC] Cor 6.5(a), 9.1(i)).

*Proof.* [ELC] states these over V_1 = V[K] with K Q(ν)-generic. Its proofs use K only through H, and H only at
these points:
- Lemma 3.2(ii) colours H[U] for U ⊆ A_p, so |U| < ν, by Lemma 2.5(b). That is (H2).
- Theorem 3.4 step 3 and Theorem 6.4 step 2 find a monochromatic edge by Lemma 2.5(c). That is (H1).

Everything else uses only GCH in V_1:
- Lemma 3.3;
- the Engelking–Karłowicz codes (Lemma 1.1);
- the ♦ argument;
- in Cor 6.5(a) and 9.1(i), the counts |Q(ρ)| = ν and ν tables, and [U] Lemmas 4.3–4.5 at width ρ.

I checked each of these steps in [ELC] §§3, 6 and 9 for another use of K or H and found none. ∎

**Lemma 3.2 (H_σ up to A(σ)) [PROVED modulo [ELC] Lemma 2.5, [LIT-CF], [I1], [I2], Lemma 2.4].** In 𝔻4 let σ be a successor cardinal and W^A_σ the
model over which A(σ) is forced. Then H_σ satisfies (H1) and (H2) in W^A_σ, with ν := σ.

*Proof.* Let M be the model just before Q(σ). In M[Q(σ)] ([ELC] Lemma 2.5):
- χ(H_σ) = σ⁺;
- every H_σ[Y] with |Y| < σ⁺ has an ω-colouring.

From M[Q(σ)] to W^A_σ come three things:
1. *The rest of 𝒬.* Every Q(τ) with τ > σ is (σ⁺+1)-strategically closed, and so are the set initial segments of
   the tail [I1]. So no subset of σ⁺ and no function σ⁺ → σ is added [I2], [LIT-CF].
2. *The levels τ < σ.* Their iteration has a dense subset of size ≤ σ (Lemma 2.4's bound).
3. *X_σ ∗ C(σ).* Dense size ≤ σ.

- (H1): by T1 and Cons. (b), a proper colouring of H_σ with ≤ σ colours in W^A_σ would give one in
  M[Q(σ)][rest of 𝒬]. By 1, that one would already be in M[Q(σ)], which is impossible.
- (H2): σ⁺ stays regular (Lemma 2.4), so any Y of size < σ⁺ in W^A_σ lies below some α < σ⁺. H_σ↾α has an
  ω-colouring in M[Q(σ)], and it stays proper. ∎

**Corollary 3.3 (the regular-successor killers in 𝔻4) [PROVED modulo [ELC] Lemma 2.5, Thms 3.4, 5.1, 6.4, Cor 6.5,
9.1, Lemmas 6.1–6.2; [LIT-CF], [I1], [I2], Lemma 2.4].** Let ν be regular uncountable and σ = ν⁺. In 𝔻4, Prep(ν) holds in the model where B(ν) is
forced, and B(ν) adds a killer of σ that survives to L⁻^{𝔻4}.

*Proof.*
- *After F_ν, Prep(ν) holds.*
  - ν = ℵ1: F_{ℵ1} = A(ℵ1), and Lemma 3.1(i) applies with Lemma 3.2.
  - ν = ρ⁺: F_ν = X_ν ∗ C(ν) ∗ A(ν) ∗ Build(ρ), with Build(ρ) directly after A(ν). Lemma 3.1(ii), (iii) apply with
    Lemma 3.2.
- *Between F_ν and B(ν).* Only X_σ (trivial, as ν is regular), C(σ) and A(σ) come in between. C(σ) is
  σ-strategically closed, and A(σ) is < σ-closed, hence σ-strategically closed. So Prep(ν) survives by [ELC] Lemmas
  6.1 and 6.2.
- *The killer.* [ELC] Thm 5.1 gives it. It survives by (SC1) and [G] Lemma 5.1. ∎

So in 𝔻4 the [Elc26] half of [G]'s hypotheses is [ELC] plus T1. [G]'s (E5) is not needed: there is no K^glob,
C(σ) is covered in the proof above, and P_Λ^ρ is Lemma 3.1(iii).

## 4. Level iterations and the capture tower

**Setting 4.0.**
- V ⊨ ZFC + GCH, with a fixed well-order ◁ of H(Θ)^V.
- δ is a limit ordinal that is not a fixed point, and η = ℵ_δ.
- j_0 is a base ([COF] §10: 1 or a successor ordinal, j_0 < δ, |δ| ≤ ℵ_{j_0}), and J = [j_0, δ).

A **level iteration** for (δ, j_0) over V is a full-support iteration ℙ = ⟨ℙ_i, Ḟ_i : i ∈ J⟩ (ℙ_i is the part
below i; ℙ_{j_0} is trivial; ℙ = ℙ_δ) such that, in V^{ℙ_i}, F_i = X_i ∗ C_i ∗ E_i where:
- (LI1) X_i is (ω_i+1)-strategically closed with a dense subset of size ≤ ℵ_{i+1};
- (LI2) C_i is [F]'s Q_i on ω_{i+1} (Def 6.0), computed in V^{ℙ_i∗X_i};
- (LI3) E_i is (ω_i+1)-strategically closed and ℵ_{i+2}-c.c., with a dense subset of size ≤ ℵ_{i+2}.

*In 𝔻4.* For every non-fixed-point limit δ and base j_0, let V be the model of 𝔻4 after the levels σ ≤ ℵ_{j_0}.
The levels ω_{i+1} (i ∈ J) form a level iteration over V, with:
- X_i = X_{ω_{i+1}};
- C_i = C(ω_{i+1});
- E_i = A(ω_{i+1}) ∗ Build(ω_i).

The profiles are in 2.3. E_i is ℵ_{i+2}-c.c. because A is ℵ_{i+2}-Knaster and Build is ℵ_{i+2}-c.c. in its model.
Its dense size is ≤ ℵ_{i+2} by Lemma 2.1(a). Since the levels are consecutive, W_η = V[G] for the ℙ-generic G.

*Blocks* ([COF] 10.6).
- B_pre = [0, ω_{j_0}) and B_n = [ω_n, ω_{n+1}) (n ∈ J).
- bl(ζ) ∈ {pre} ∪ J; I_n = {i ∈ J : i > n}; I_pre = J. So ζ < ω_i iff i ∈ I_{bl(ζ)}.
- The **low part** of n ∈ J is 𝕃_n := ℙ_{n+1} (the levels j_0, …, n). The **high part** ℍ̇_n is the 𝕃_n-name for
  the remainder, so ℙ ≅ 𝕃_n ∗ ℍ̇_n. 𝕃_pre is trivial.
- A condition r is identified with (r↾𝕃_n, r^{>n}).

**Lemma 4.1 (profile) [PROVED modulo [LIT-IT] ([I1], [I2])].**
- (a) In V^{ℙ_i} the remainder ℙ/ℙ_i is (ω_i+1)-strategically closed, and ℙ is (ω_{j_0}+1)-strategically closed. So
  ℙ adds no sequences of ordinals of length ≤ ℵ_{j_0}. In particular every function from a subset of J into the
  ordinals in V^ℙ lies in V.
- (b) ℙ_i has a dense subset of size ≤ ℵ_{i+1} (i ∈ J), and ℙ has one of size ≤ ℵ_{δ+1}. In V^{ℙ_i}, F_i is
  ℵ_{i+2}-c.c. with a dense subset of size ≤ ℵ_{i+2}.
- (c) **For n ∈ J, 𝕃_n is ℵ_{n+2}-c.c.**, so its antichains have size ≤ ℵ_{n+1}.
- (d) V^ℙ and every intermediate model have the cardinals and cofinalities of V and satisfy GCH.

*Proof.* Simultaneous induction on i ∈ J; the counts use GCH in the intermediate models.
- (a): every iterand from i on is (ω_i+1)-strategically closed (LI1–LI3; C_i is even ω_{i+1}-strategically closed,
  [F] Lemma 6.1(b)). Then [I1], [I2].
- (b), F_i:
  - X_i ∗ C_i has dense size ≤ ℵ_{i+1}, because |C_i| = ℵ_{i+1} under GCH ([F] 6.1(c)), by Lemma 2.1(a);
  - so F_i has dense size ≤ ℵ_{i+2} by Lemma 2.1(a);
  - F_i is ℵ_{i+2}-c.c., since X_i ∗ C_i is and E_i is forced to be (two-step iterations of κ-c.c. forcings are
    κ-c.c., κ regular).
- (b), ℙ_i:
  - *Successor:* ℙ_{k+1} = ℙ_k ∗ F_k, with dense size ≤ ℵ_{k+1}·ℵ_{k+2} by Lemma 2.1(a).
  - *Limit i:* Lemma 2.1(b) with κ_k = ℵ_{k+1} and μ_k = ℵ_{k+2} < ℵ_i gives ≤ ∏_{k<i} ℵ_{k+2} ≤ ℵ_i^{|i|} ≤
    2^{ℵ_i} = ℵ_{i+1}. ℙ_k is ℵ_{k+2}-c.c. by the induction.
  - *ℙ = ℙ_δ:* the same count.
- (c): ℙ_n is ℵ_{n+2}-c.c. by (b), and F_n is forced to be ℵ_{n+2}-c.c.
- (d): [G] Lemma 6.1's argument with these ingredients:
  - (a) for the cardinals ≤ ℵ_{j_0}⁺;
  - ℵ_{l+1} with l = l′ + 1 > j_0: by (b), ℙ_{l′} has dense size ≤ ℵ_l and F_{l′} is ℵ_{l+1}-c.c., so ℙ_l is
    ℵ_{l+1}-c.c.; by (a), the remainder adds no ℵ_l-sequences;
  - ℵ_{l+1} with l a limit: a cofinal κ′-sequence with κ′ < ℵ_l would already appear after ℙ_{l′+1} for some
    l′ < l with ℵ_{l′} ≥ κ′, by (a), and that forcing has dense size < ℵ_{l+1};
  - the ℵ_{δ+2}-c.c. above;
  - GCH by nice names. ∎

**Lemma 4.2 (handling conditions) [PROVED modulo [LIT-IT] for (i)–(iii)].**
- (i) *Factoring.* ℙ ≅ 𝕃_n ∗ ℍ̇_n, and ℍ̇_n is forced to be a level iteration (with coordinates I_n) over V^{𝕃_n}.
- (ii) *Mixing.* Let 𝒜 ⊆ 𝕃_n be an antichain, and ṡ_a (a ∈ 𝒜), ṡ_def 𝕃_n-names forced (by a, resp. by 1) to lie in
  ℍ̇_n. Then there is an 𝕃_n-name ṡ* with a ⊩ ṡ* = ṡ_a (a ∈ 𝒜), and ṡ* = ṡ_def when the generic misses 𝒜.
- (iii) *Coordinatewise lower bounds.* Let ⟨r_ζ : ζ < λ⟩ be descending in ℙ, λ a limit. **Hypothesis:** for each
  i ∈ J, either (1) or (2) holds, in V^{ℙ_i} below r_λ↾i (defined by induction on i):
  - (1) the r_ζ(i) are eventually constant; put r_λ(i) := that value;
  - (2) λ ≤ ω_i, and:
    - the X- and E-components of ⟨r_ζ(i) : ζ < λ⟩ form a partial play of G_{ω_i+1}(X_i), resp. G_{ω_i+1}(E_i), in
      which the move at every limit λ′ < λ was given by a fixed winning strategy Σ^X_i, resp. Σ^E_i;
    - the C-components have a lower bound c_λ(i) given by an explicit rule.

    Put r_λ(i) := (Σ^X_i(…), c_λ(i), Σ^E_i(…)).

  Then r_λ ∈ ℙ and r_λ ≤ r_ζ for all ζ. This is the proof of [I1], with the C-coordinate given by a rule instead
  of a strategy.
- (iv) *Ground tops.* For r ∈ ℙ and i ∈ J, top_r(i) is the ℙ_i ∗ X_i-name for the top of the C-component of r(i).
  r has *ground tops T on I ⊆ J* (T: I → Ord in V) if r↾(ℙ_i ∗ X_i) ⊩ top_r(i) = T(i) for i ∈ I.
  **Every r has an extension with ground tops on any I ⊆ J.**
- (v) *Raising.* If r has ground tops T on I and T′ ≥ T with T′(i) < ω_{i+1} limit, then r↑T′ is r with each
  C-component on I end-extended by intervals to the top T′(i) ([F] Def 6.0, *Extensions*: C_α = (T(i), α) for
  limit α ∈ (T(i), T′(i)], C_{α+1} = {α}). It is a condition ≤ r with ground tops T′. The other components are
  forced into their posets already by weaker conditions.

*Proof of (iv).* Let r_0 = r, and let r_{m+1} ≤ r_m decide ⟨top_{r_m}(i) : i ∈ I⟩ = T_m ∈ V. This is possible
because it is a ≤ ℵ_{j_0}-sequence, by Lemma 4.1(a). If r_{m+1} forces a statement about ℙ_i∗X_i-names, so does
r_{m+1}↾(ℙ_i∗X_i). The T_m are non-decreasing.

Apply (iii) at λ = ω:
- X, E: Σ's first limit move;
- C, at i ∈ I: if T_m(i) is eventually constant, the C-components are eventually equal, and the union is the bound;
  otherwise the union plus the top T(i) = sup_m T_m(i) with the ladder {T_m(i) : m < ω}, which has order type ω,
  so no coherence is owed ([F] Lemma 6.1(a));
- C, at i ∉ I: [F] Lemma 6.1(a) likewise.

r_ω forces top_{r_m}(i) = T_m(i) for all m, so it has ground tops T on I. ∎

**Theorem 4.3 (LC: the capture tower after a level iteration) [PROVED modulo [LIT-IT]].** Let ℙ be a level iteration for (δ, j_0)
over V (Setting 4.0), G ℙ-generic, and C⃗^{(i)} (i ∈ J) the generic C-sequences of the C_i. Then SCP_δ with base
j_0 holds in V[G]. That is, for every x ∈ H(Θ)^{V[G]} and g ∈ ∏_{i∈J} ω_{i+1} there are M′_ν (ν < ℵ_δ) and
t_ζ ∈ ∏_{i∈I_{bl(ζ)}} ω_{i+1} (1 ≤ ζ < ℵ_δ) such that, with M′^{(j)} = ⋃_{ν<ω_j} M′_ν and
χ(i) = sup(M′^{(i)} ∩ ω_{i+1}):
- (a) M′^{(j)} ≺ H(Θ)^{V[G]} for j ∈ J ∪ {j_0}; x, g ∈ M′_0; the M′_ν are ⊆-increasing; ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1};
  |M′_ν| = ℵ_{j_0} and ω_{j_0} ⊆ M′_ν on B_pre; |M′_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M′_ν on B_n;
- (b) cf χ(i) = cf ω_i and min C^{(i)}_{χ(i)} > g(i) (i ∈ J);
- (c) t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for ζ ≥ 1 and i ∈ I_{bl(ζ)};
- (d) ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′^{(n+1)} for n ∈ J and λ < ω_{n+1};
- (e) for n ∈ J, every A ∈ M′^{(n+1)} with A ⊆ ∏_{i∈I_n} ω_{i+1} that is large-min-C cofinal on I_n ([F] §2)
  contains t_ζ for some ζ ∈ B_n.

This is [COF] Lemma 6.2 with the base conventions of [COF] 10.6 (the statement [COF] 13.3 also uses), i.e. the
capture input of [COF] Theorem 10.5.

*Proof.* The skeleton is [F] Lemma 9.2 with [COF] 10.6's blocks and [COF] 13.3's names.
- The one change: [F] answers a task with one condition p′ of the small part, and needs the small part inside the
  models. Here a task is answered with a **maximal antichain 𝒜 ⊆ 𝕃_b of answers, mixed into one high-part name**.
  This uses only Lemma 4.1(c).
- By Lemma 4.1(a), g ∈ V, and capture witnesses are ground objects.
- Fix q ∈ ℙ and a name ẋ. We find, in V, q* ≤ q, models M_ν and ℙ-names ṫ_ζ such that q* forces (a)–(e) for ẋ and
  g, with M′_ν = M_ν[Ġ] and t_ζ = ṫ_ζ^G. By density this suffices.
- Fix names Σ^X_i, Σ^E_i for winning strategies (i ∈ J). All choices are ◁-least.

*Models* ([COF] 10.6).
- M_0 = Sk(ω_{j_0} ∪ {q, ẋ, g, ℙ, ⟨Ċ^{(i)} : i ∈ J⟩, ⟨Σ^X_i, Σ^E_i : i ∈ J⟩}) ≺ H(Θ)^V;
- M_{ν+1} = Sk(M_ν ∪ {⟨M_η : η ≤ ν⟩});
- M_{ω_n} = Sk(⋃_{ν<ω_n} M_ν ∪ ω_{n+1} ∪ {⟨M_η : η < ω_n⟩}) for n ∈ J; unions at the other limits.

Properties:
- δ ⊆ M_0, since |δ| ≤ ℵ_{j_0};
- |M_ν| = ℵ_{j_0} on B_pre, and |M_ν| = ℵ_{n+1} with ω_{n+1} ⊆ M_ν on B_n;
- M^{(j)} ≺ H(Θ)^V for j ∈ J ∪ {j_0};
- χ(i) := sup(M^{(i)} ∩ ω_{i+1}) < ω_{i+1} has cofinality cf ω_i ([COF] 6.2, "χ(i)").

*Bookkeeping* ([F] 9.2). Every element of M^{(n+1)} is the task a_ζ of some stage ζ ∈ B_n (n ∈ J). Every element
of M^{(j_0)} is the task of some stage of B_pre ∖ {0}. ⟨a_η : η ≤ ζ⟩ is definable from ⟨M_η : η ≤ ζ⟩. The tasks are:
- (0, D), D ⊆ ℙ dense;
- (1, f), f ∈ ∏_{i∈J} ω_{i+1};
- (2, Ȧ, n), n ∈ J, Ȧ a ℙ-name for a subset of ∏_{i∈I_n} ω_{i+1}.

At a stage of block b, a task (2, Ȧ, n) with n ≠ b is ignored.

*Invariants* for the descending r_ζ (ζ < ℵ_δ):
- (I1) for ζ ∈ B_n (n ∈ J), r_ζ↾𝕃_n = r*_n := r_{ω_n}↾𝕃_n. The low part is frozen during its block;
- (I2) r_ζ has ground tops top_ζ on I_{bl(ζ)};
- (I3) r_ζ, top_ζ and ṫ_ζ lie in M_{ζ+1}. The construction up to ζ is definable from ⟨M_η : η ≤ ζ⟩ and parameters in
  M_0.

*Stage 0.* Take r ≤ q with ground tops T_0 on J (4.2(iv)). Put γ_i = max(T_0(i), g(i)) + ω and raise to the tops
γ_i (4.2(v)). Then add t_0(i) = γ_i + ω with C_{γ_i+k+1} = {γ_i + k} and C_{t_0(i)} = {γ_i + k : k < ω}, and raise
to top_1(i) = t_0(i) + ω. Let r_0 be the first of these conditions (r ≤ q with ground tops T_0); the last one is
r_1. ṫ_0 := t_0.

*Stage ζ ≥ 1, ζ ∈ B_b* (b ∈ {pre} ∪ J). Let r = r_ζ = (r*_b, r^{>b}), with ground tops top_ζ on I_b. For b = pre,
𝕃 is trivial and "a maximal antichain of 𝕃_b below r*_b" means {∅}. For an antichain 𝒜 and ground tops T_a (a ∈ 𝒜),
write sup_𝒜 T for the function i ↦ sup_{a∈𝒜} T_a(i) + ω on I_b.

- **Fact.** If b ∈ J and 𝒜 ⊆ 𝕃_b is an antichain, then sup_𝒜 T(i) < ω_{i+1} for every i ∈ I_b.
  - |𝒜| ≤ ℵ_{b+1} by Lemma 4.1(c).
  - i ≥ b + 1, so ω_{i+1} ≥ ω_{b+2} is regular.

  *This is the point where [G] §9.4's obstruction disappears.* The block-level piece E_b, of size ℵ_{b+2}, lies
  inside 𝕃_b, and only its antichains are ever summed.

1. *(Genericity.)* Suppose a_ζ = (0, D).
   - Call a ∈ 𝕃_b, a ≤ r*_b, *good* if there are an 𝕃_b-name ṡ_a, a ground T_a on I_b and d_a ∈ D with:
     - a ⊩ ṡ_a ≤ r^{>b};
     - (a, ṡ_a) ≤ d_a;
     - (a, ṡ_a) has ground tops T_a on I_b.
   - The good a are dense below r*_b: extend (a_0, r^{>b}) into D and then to ground tops (4.2(iv)), and take
     a := the 𝕃_b-part, ṡ_a := the rest.
   - Let 𝒜 be a maximal antichain of good conditions, with its ṡ_a, T_a, d_a, and T := sup_𝒜 T.
   - Let ṡ* mix the ṡ_a↑T (4.2(ii), (v); default r^{>b}↑T), and set r := (r*_b, ṡ*). It is ≤ r_ζ and has ground
     tops T.
2. *(Height.)* If a_ζ = (1, f), raise r to ground tops > f(i) on I_b.
3. g_ζ(i) := top_r(i) + 1 for i ∈ I_b (ground).
4. *(Capture.)* Suppose a_ζ = (2, Ȧ, b) with b ∈ J.
   - Call a ≤ r*_b *good* if there are ṡ_a with a ⊩ ṡ_a ≤ r^{>b} and (a, ṡ_a) having ground tops T_a on I_b, such
     that one of the following holds:
     - (case 1) (a, ṡ_a) ⊩ "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_b";
     - (case 2) for some t_a ∈ V with T_a(i) > t_a(i) on I_b, (a, ṡ_a) ⊩ "ť_a ∈ Ȧ, ť_a ≥ g_ζ and
       min Ċ^{(i)}_{t_a(i)} > g_ζ(i) for all i ∈ I_b".
   - *Density below r*_b.* Let a_0 ≤ r*_b.
     - If some extension of (a_0, r^{>b}) forces the case-1 statement, extend it to ground tops.
     - Otherwise (a_0, r^{>b}) forces that a witness exists. Some extension decides one, say t; it is a function on
       I_b, so t ∈ V by Lemma 4.1(a). Extend to ground tops, then raise above t.
   - Let 𝒜 be a maximal antichain of good conditions, T := sup_𝒜 T, ṡ* the mixture of the ṡ_a↑T, and
     r := (r*_b, ṡ*).
   - In case 2 the C-component of ṡ_a(i) has its top above t_a(i). So it contains the ladder C_{t_a(i)}, and
     (a, ṡ_a) forces min C_{t_a(i)} > g_ζ(i).
5. *(Default.)* Let γ(i) := top_r(i), which is ground.
   - Under the case-1 members of 𝒜, and everywhere if step 4 did not act, add t^d(i) = γ(i) + ω with
     C_{γ(i)+k+1} = {γ(i) + k} and C_{t^d(i)} = {γ(i) + 2 + k : k < ω} ([F] 9.2 step 5). So
     min C_{t^d(i)} = γ(i) + 2 > g_ζ(i).
   - ṫ_ζ is the 𝕃_b-name equal to t_a under each case-2 member a of 𝒜, and to t^d otherwise.
6. Raise every branch to the common ground tops top_{ζ+1}(i) := γ(i) + ω·2 on I_b. This is r_{ζ+1}.

In every case, for i ∈ I_b:
- (†) top_ζ(i) < g_ζ(i) ≤ ṫ_ζ(i) < top_{ζ+1}(i) is forced outright. min C^{(i)}_{ṫ_ζ(i)} > g_ζ(i) is forced by
  r_{ζ+1}↾(ℙ_i ∗ X_i), which is all the limit rule and (c) need;
- (I1) holds at ζ + 1, since only r^{>b} was changed;
- (I3): 𝒜 ∈ M_{ζ+1} and |𝒜| ≤ ℵ_{b+1}, and for b ∈ J, ω_{b+1} ⊆ M_{ζ+1}. So 𝒜 ⊆ M_{ζ+1}, and the ṡ_a, d_a and
  t_a (a ∈ 𝒜) lie in M_{ζ+1}.

*Limit λ < ℵ_δ* (earlier limits treated the same way). Use 4.2(iii), for i ∈ J:
- If λ ≤ ω_i, the X- and E-components get Σ^X_i's and Σ^E_i's moves. The C-component is the union plus the top
  η_λ(i) = sup_{ζ<λ} top_ζ(i) = sup_{ζ<λ} ṫ_ζ(i) (by (†)), with the ladder
  C_{η_λ(i)} = {ṫ_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit}.
  - This is a ℙ_i ∗ X_i-name, since 𝕃_b ⊆ ℙ_i for i > b.
  - It is forced to be club in η_λ(i), its accumulation points are the η_{λ′}(i), and it coheres as in [F] 9.2
    ("Limit λ"): ṫ_ζ(i) < η_{λ′}(i) iff ζ < λ′, by (†).
- If ω_i < λ, the component keeps the value it was frozen at, at stage ω_i.

Coordinate i is changed only at stages ≤ ω_i, so every play has length ≤ ω_i + 1, as 4.2(iii) needs. r_λ has ground
tops η_λ on I_{bl(λ)}. At λ = ω_n, coordinate n is finished and (I1) starts for block n.

*End.* q* is the sequence of the frozen values; coordinate i is frozen from ω_i on. q* ∈ ℙ by 4.2(iii), and
q* ≤ r_ζ ≤ q for all ζ.

*Tops.* The top of the C-component of q*(i) is η_{ω_i}(i) = χ(i):
- ≤: each top_ζ(i) (ζ < ω_i) lies in M_{ζ+1} ⊆ M^{(i)};
- ≥: given β ∈ M^{(i)} ∩ ω_{i+1}, the task (1, β at i) lies in some M_ν with ν < ω_i, so it is handled at a stage
  < ω_i of a block b with i ∈ I_b ([F] 9.2, "The tops"; [COF] 13.3 (W6)).

Also min C_{χ(i)} = t_0(i) > g(i).

*Verification.* Let G ∋ q*.
- *(M^{(n+1)}, ℙ)-genericity* (n ∈ J; for M^{(j_0)} the same with 𝕃 trivial, where q* ≤ d). Let D ∈ M^{(n+1)} be
  dense and s ≤ q*.
  - D is the task of a stage ζ ∈ B_n, with antichain 𝒜.
  - s↾𝕃_n ≤ r*_n is compatible with some a ∈ 𝒜; let a′ ≤ s↾𝕃_n, a.
  - a′ forces s^{>n} ≤ q*^{>n} ≤ r_{ζ+1}^{>n} ≤ ṡ_a↑T ≤ ṡ_a. So (a′, s^{>n}) extends s and (a, ṡ_a) ≤ d_a.
  - d_a ∈ D ∩ M^{(n+1)}, so D ∩ M^{(n+1)} is predense below q*.

  Hence M′^{(n+1)} := M^{(n+1)}[G] ≺ H(Θ)^{V[G]} and M′^{(n+1)} ∩ V = M^{(n+1)}. For limit j,
  M′^{(j)} = ⋃_{n<j} M′^{(n+1)}. So sup(M′^{(i)} ∩ ω_{i+1}) = χ(i).
- *(a)* as in [F] 9.2. *(b)* from "Tops"; cofinalities are preserved (4.1(d)).
- *(c)* By the ladder rule, the elements of C_{χ(i)} below t_ζ(i) are the t_{ζ′}(i) (ζ′ < ζ) and the η_{λ′}(i)
  (λ′ ≤ ζ), all ≤ top_ζ(i). So by (†), for ζ ≥ 1:
  t_0(i) = min C_{χ(i)} ≤ sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top_ζ(i) < g_ζ(i) < min C_{t_ζ(i)}.
  This is t_ζ(i) ∈ N^{LHR,i}_{χ(i)} ([G] §9.0).
- *(d)* ⟨ṫ_ζ : ζ < λ⟩ ∈ M_{λ+1} ⊆ M^{(n+1)} for λ < ω_{n+1}. Its value lies in M′^{(n+1)}.
- *(e)* Let A = Ȧ^G, with Ȧ ∈ M^{(n+1)}, be large-min-C cofinal on I_n.
  - (2, Ȧ, n) is the task of a stage ζ ∈ B_n. Its 𝒜 is maximal below r*_n = q*↾𝕃_n ∈ G↾𝕃_n, so some a ∈ 𝒜 lies in
    G↾𝕃_n.
  - Under a, q*^{>n} ≤ ṡ_a, so (a, ṡ_a) ∈ G.
  - Case 1 would contradict cofinality at f = g_ζ. So a is a case-2 member, and t_ζ = ṫ_ζ^G = t_a ∈ A. ∎

*Remarks.*
- (1) [COF] 13.3 runs the same skeleton for the segment iteration of C-adders. There the small part has dense size
  ℵ_{n+1} and fits into the models, so "answers" suffice. Here it does not (E_n has size ℵ_{n+2}), and the
  antichains replace them. Both use ground tops and mixed names.
- (2) The bad coordinate of [G] §9.4 is i = n + 1 (ω_{n+2} = ℵ_{n+2}), and the bad piece is E_n. E_n lies in 𝕃_n,
  before C_{n+1}.
- (3) [G] §9.6's pitfall ("ladder choices cannot depend on a later generic") does not arise. The ladders at i ∈ I_n
  are names over 𝕃_n, which comes earlier.
- (4) Nothing here uses that E_i comes from [Elc26]. Any (ω_i+1)-strategically closed, ℵ_{i+2}-c.c. piece of dense
  size ℵ_{i+2} after each C_i is allowed. So is any (ω_i+1)-strategically closed X_i of dense size ℵ_{i+1} before
  it.
- (5) **No captures in B_pre** (p1175audit item 7). Clause (e) is claimed only for n ∈ J. The stages of B_pre
  build M^{(j_0)} and the tops χ(i), but they produce no capture witnesses. So this base SCP gives no level-0
  (block-0) captures, unlike [LABEL] Lemma 3.1.
  - This is harmless for [GUESS] 8.6 / [FREE] F.4, which use m ≥ 1 or m ∈ J* ([GUESS] 8.15, [FREE] F.7).
  - For this reason [GUESS] 8.13 at m = 0 is not available in W_η.
  - If the reply layer ever needs level 0, add the captures at B_pre by [COF] 10.6's B_pre treatment. The small
    part there is trivial and witnesses are ground by 4.1(a), so [F] Lemma 9.2's step applies. Not written.

**Corollary 4.4 (Theorem D and the label layer over a level iteration) [PROVED modulo LIT-ρ, LIT-LHR, [E, Lemma
8.2]].** In the setting of Theorem 4.3, let P^η be the □_η-forcing computed in V[G]. In V[G][P^η]:
- χ(N_η) = η⁺;
- [COF] Corollary 6.8 holds, with targets and (W) as in [COF] 10.5;
- Row wins the label layer of 𝔊_η.

*Proof.* [COF] Theorem 10.5 (proof 10.6), over V[G] in place of V[K]. [COF] 13.4 records what that proof uses of
its ground: Lemma 10.1 and Lemma 6.2 (SCP). It runs the proof over another ground by supplying these:
- cardinals and GCH: Lemma 4.1(d);
- □: generic, from P^η ([F] Lemmas 5.1–5.2, [COF] Lemma 5.4, as used in 10.6). L's □_η also survives, since the
  cardinals are preserved;
- G^{(i)}↾β countably chromatic: LIT-LHR in V[G], since C⃗^{(i)} is ⊑-coherent and ω_{i+1} is regular ([COF]
  13.1(c));
- the small parts: used only inside SCP;
- SCP_δ with base j_0: Theorem 4.3.

Transfer: P^η adds no sequences of length ≤ η ([COF] Lemma 5.4; [F] Lemmas 5.1–5.2), and χ(N_η) ≤ η⁺ by GCH. ∎

## 5. The global theorem with 𝔻4

**Lemma 5.1.** Let η = ℵ_δ be singular and not a fixed point. Then W_η = V[G] for a level iteration for (δ, j_0) over
the model V of 𝔻4 after the levels ≤ ℵ_{j_0}, for any base j_0 (e.g. j_0 = β + 1 where |δ| = ℵ_β; β < δ because
ℵ_δ > δ).

*Proof.* The levels strictly between ℵ_{j_0} and η are exactly the ω_{i+1}, i ∈ [j_0, δ). No Q(τ) lies among them.
The profiles (LI1)–(LI3) hold by 2.3 and §4. ∎

**Corollary 5.2 (T(η) in 𝔻4) [PROVED modulo LIT-ρ, LIT-LHR, [E, Lemma 8.2] and the profiles].** At every singular η
that is not a fixed point:
- W_η[P^η] ⊨ χ(N_η) = η⁺;
- [COF] Corollary 6.8 holds there (the label layer, with (W));
- both survive to W_η⁺, and so does every winning strategy of Row (C(η⁺) ∗ A(η⁺) is η⁺-strategically closed).

*Proof.* The first two items are Lemma 5.1 and Corollary 4.4. For the survival (referee fix 4), [I2] is not enough,
because an η-colouring of N_η is an η⁺-sequence. Use the play argument of [ELC] Lemma 6.2 / [G] Lemma 5.2 instead:
- Suppose r_0 forces that ċ is a proper colouring of N_η (resp. of H) with ≤ η colours.
- Decide ċ(v_α) at move α + 1 of a play of G_{η⁺}. II plays at limits.
- This gives a colouring in W_η[P^η], which is proper by the usual argument (the decisions along one descending play
  are compatible), a contradiction.

So χ(N_η) = η⁺ and χ(H) > η survive. [COF] 6.8(a) is re-derived from χ(H) > η, and 6.8(b) and □_η are absolute.
Row's strategies survive by [G] Lemma 5.2. ∎

*With R^η in the X-slot (2.2).* W_η[P^η × R^η] = W_η[P^η][R^η], and R^η is < η⁺-closed in W_η[P^η]. So the same
play argument carries χ(N_η) = η⁺, χ(H) > η and [COF] 6.8 from W_η[P^η] to W_η[P^η × R^η], and then to W_η⁺.
([FREE] F.8(c) gets χ(N_η) = η⁺ there directly, from F.4(a) and Φ^π.)

**LH^free(η)** (restated 15:17 after the audit, p1175audit item 3; it replaces the earlier LH^rep(η)). In
W_η[P^η × R^η], Row has a winning strategy in 𝔊^{T,W}_η, for example the fixed π-rows Φ^π of [GUESS] 8.6 /
[FREE] F.4, with their targets and commitments.
- By [FREE] F.4 the π-rows already win 𝔖^{0,T}_η (υ ≡ 0) there.
- What is open is every first-reply rule υ. This is the reply layer (RL^π), MAP items O1–O2.
- The label layer holds there by Cor 5.2 and its R^η addendum.
- The earlier LH^rep(η) asked for [COF] 6.8's rows in W_η[P^η]. It implies LH^free(η), by [G] Lemma 5.2 through
  the < η⁺-closed R^η. But all work beyond the label layer is on Φ^π in W_η[P^η × R^η].
- Theorem 5.3's proof uses only "Row has a w.s. in W_η[X_{η⁺}]".

**Theorem 5.3 (G4) [PROVED modulo the listed hypotheses].** Let V* = (L⁻)^{𝔻4}, and assume:
- [LIT-IT], [LIT-CF], [LIT-ℵ1], LIT-ρ, LIT-LHR, [E, Lemma 8.2], [COF] Cor 1.3; [U] Thm 8.1 and [COF] Thm 2.1 (P_Λ^η adds a killer when Row wins);
- [ELC]: Lemma 2.5, Thms 3.4, 5.1, 6.4, Cors 6.5, 9.1, Lemmas 6.1–6.2, Prop 7.1 (all PROVED and refereed there);
- the profiles of C(σ), P^ν, P_Λ^ν ([G] §3.1);
- LH^free(η) at every singular η that is not a fixed point, and LH^glob(η) (Row has a w.s. in 𝔊^{T,W}_η in
  W_η[P^η]) at every fixed point.

Then V* ⊨ ZFC + GCH, V* has the cardinals of L⁻, every successor μ ≥ ℵ2 has a killer, and no cardinal is a witness
for ℵ1.

*Proof.*
1. Lemma 2.4 gives ZFC, GCH and the cardinals. X_{η⁺} = P^η × R^η has the X-profile (Lemma 9.3(a)).
2. μ = ν⁺ with ν regular uncountable: Cor 3.3.
3. μ = η⁺ with η singular:
   - Row has a w.s. in W_η[X_{η⁺}]: by LH^free at non-fixed points (Cor 5.2 and its addendum supply the label
     layer), and by LH^glob at fixed points.
   - This survives to W_η⁺, since C(η⁺) ∗ A(η⁺) is η⁺-strategically closed ([G] Lemma 5.2). W_η⁺ satisfies GCH.
   - P_Λ^η (TOWER 2.2: defined over any GCH model) adds a killer of η⁺: [U] Thm 8.1 at cf η = ω, [COF] Thm 2.1 at
     every cofinality.
   - The "no Opponent w.s." route (GUESS I1, cf ω only) is not used.
   - The killer survives by (SC1) and [G] Lemma 5.1.
4. [G] Lemma 1.1. ∎

Compared with [G] Theorem G:
- there are no (E)-hypotheses beyond [ELC];
- at non-fixed points, LH^glob has shrunk to its reply layer.

**Corollary 5.4 (set forcing over L, below the least fixed point) [PROVED modulo the hypotheses of Theorem 5.3
other than LH, and without [LIT-CF]; refereed, R1 second pass].** Let φ_0 be the least fixed point of the ℵ-function
(φ_0 = sup of ℵ_0, ℵ_{ℵ_0}, ℵ_{ℵ_{ℵ_0}}, …). Let 𝔻4↾φ_0 be 𝔻4 truncated to the σ < φ_0: first the Q(σ), then the
levels F_σ, for successor σ < φ_0. This is a set forcing.

W_η and W_η⁺ now denote the models of 𝔻4↾φ_0: W_η = L[𝒬↾φ_0][levels < η]. LH^free(η) is read in W_η[P^η × R^η] of
𝔻4↾φ_0. In L^{𝔻4↾φ_0}:
- (i) ZFC + GCH holds, and the cardinals and cofinalities are those of L;
- (ii) every successor ν⁺ < φ_0 of a regular uncountable ν has a killer;
- (iii) at every singular η < φ_0, χ(N_η) = η⁺; and [COF] Cor 6.8 holds in W_η[P^η] and in W_η⁺;
- (iv) if LH^free(η) holds for every singular η < φ_0, then every successor μ with ℵ2 ≤ μ < φ_0 has a killer, and no
  cardinal ≤ φ_0 is a witness for ℵ1.

*Proof.* Below φ_0 there is no fixed point, hence no inaccessible of L, so L⁻ can be replaced by L. Theorem 5.3's
proof goes through for σ, η < φ_0. The pieces above the one treated enter only through their closure, and
truncation keeps it:
- Cor 3.3 gives (ii). In Lemma 3.2, item 1 now concerns the Q(τ) with σ < τ < φ_0, which are still
  (σ⁺+1)-strategically closed. Killers survive the remaining levels by (SC1).
- Lemma 5.1 and Cor 5.2 give (iii) in W_η[P^η] and W_η⁺: every singular η < φ_0 is a non-fixed point, and the
  ground of the level iteration is a GCH set-generic extension of L.
  - χ(N_η) = η⁺ survives to the final model. It survives P_Λ^η, which is η⁺-strategically closed, by the
    play-decision argument of Cor 5.2. It survives the later levels, which are (η⁺+1)-strategically closed and add
    no η⁺-sequences, so no new η-colouring of N_η appears.
  - N_η's vertex set does not change, and χ(N_η) ≤ η⁺ by GCH.
- (iv) is [G] Lemma 1.1's case analysis:
  - finite and ℵ0 are trivial, and ℵ1 is [LIT-ℵ1];
  - the successors μ < φ_0 are covered by (ii), or by LH^free, P_Λ^η and (SC1);
  - μ = φ_0 and the other limits ≤ φ_0 are disjoint unions of killers of cofinal successors.

Cardinals and GCH are as in Lemma 2.4, with these additions:
- *Dense size.* Lemma 2.1(b) gives dense size ≤ ∏_{σ<φ_0} σ⁺ ≤ φ_0^{φ_0} = φ_0⁺ for 𝒬↾φ_0. The same holds for
  𝕃ev↾φ_0 over L[𝒬↾φ_0], using GCH at φ_0 there (from the first part). So cardinals > φ_0⁺ are preserved, and GCH
  above φ_0 holds by nice names.
- *Regularity of φ_0⁺.* Argue for 𝒬↾φ_0 over L, and then for 𝕃ev↾φ_0 over L[𝒬↾φ_0]. In each part, suppose
  cf φ_0⁺ = κ′ < φ_0⁺ in the extension by that part.
  - Then κ′ ≤ φ_0 is regular there. κ′ ≠ φ_0, since cf φ_0 = ω is preserved. So κ′ < φ_0. This also covers a
    collapse of φ_0⁺.
  - The cofinal sequence would already appear after the part's pieces at cardinals ≤ some successor π with
    κ′ < π < φ_0, since the rest of that part is (π+1)-strategically closed and adds no π-sequences.
  - Those pieces have dense size ≤ π⁺ < φ_0⁺, so they keep φ_0⁺ regular. This is a contradiction.
- *2^{φ_0}.* 2^{φ_0} = φ_0^ω is computed in L, since no ω-sequences are added.

No class forcing is involved, so [LIT-CF] is not needed. ∎

*Remark [SKETCH].* LH^free(η) in 𝔻4↾φ_0 and in 𝔻4 are equivalent. 𝒬's factors Q(σ) with σ ≥ φ_0 are (φ_0⁺+1)-strategically
closed, hence add no element of H(η⁺⁺) for η < φ_0. This persists through the levels below η by the nice-name
argument (their dense size is ≤ η⁺). Not needed for the corollary.

So, relative to the reply layer alone, this is a set-forcing model in which the least witness for ℵ1, if there is one,
is > φ_0. [G] Corollary G′ only reached ℵ_{ω2}, and it needed LH^glob there.

## 6. The order "all C-adders and all P^η first, then the [Elc26] stages"

This is the coordinator's alternative: 𝔻3 = (C-adders, e.g. [COF]'s segment iteration) ∗ (all P^η) ∗ (the stages
S_σ, increasing).
- *Reduction [PROVED; corrected by the referee].* Fix η, and let N be the model after the C-adders and the P^{η′},
  η′ < η.
  - The stages below η, R_{<η}, lie in H(η⁺) (hereditarily of size ≤ η).
  - P^{≥η} adds no elements of H(η⁺). Over N this follows from its (η+1)-strategic closure. Over N[R_{<σ}], σ < η,
    it follows by the nice-name argument (R_{<σ} has dense size ≤ σ). So R_{<η} is the same poset with or without
    that generic.
  - By the product lemma, the model at W_η⁺'s position is N[P^η][R_{<η}] (up to the highly closed forcings at and
    above η⁺). Here P^η is N's □-forcing, not the □-forcing of N[R_{<η}]: R_{<η} adds subsets of η, hence new
    C-sequences, and [F]'s fusion limits need not lie in P^η_N.
  - So in 𝔻3 the label layer at η is the **transport of χ(N_η) > η (and of χ(H) > η) from N[P^η] through R_{<η}**.
    This is the same kind of open problem as [G] §9.4.
- *What survives [PROVED].* By T1, χ(H) > η and χ(N_η) > η survive any forcing of dense size ≤ η. Cor 6.8(a) is then
  re-derived from χ(H) > η; it is not absolute, because new Opponent replies appear. 6.8(b) and □_η are absolute.
- *What does not [PROVED].* R_{<η} has no dense subset of size ≤ η.
  - Each factor A(σ), σ = κ⁺ < η, has a ground antichain of size σ. Take the 𝔻_σ-conditions of length κ + 1 with
    fixed w_j (j < κ), and w_κ ranging over the κ^κ = σ maps κ → κ. Incompatibility of end-extension sequences is
    absolute.
  - Choose one such condition at each coordinate by an f ∈ ∏_σ σ (full support). This gives
    ∏_{σ<η} σ = η^{cf η} = η⁺ (GCH) pairwise incompatible conditions.

  So T1 does not apply.
- *Heuristic, not a claim:* "enough closure above each captured index set" does not seem to help. The trouble is
  the block-level piece A(μ_n) ∗ Build of size μ_n⁺, not the closure of the pieces above the captured coordinates.
- So 𝔻3 is not pursued. 𝔻4 reaches the same goal the other way round: it moves the C-adders up, level by level,
  instead of moving the stages down.

## 7. Open items after phase 2

- (T-Q1) The reply layer, now posed as LH^free(η) in W_η[P^η × R^η] (§5) (N2: p1175reply, opp, direct).
  - Whatever is proved over "a GCH ground with SCP_δ for ⊑-coherent C-sequences" transfers, by Theorem 4.3.
  - If the reply layer needs the single-level SCP_m⁺ of [F] Thm 6.4 / [COF] 10.4 ((K) and Theorem R_m), the analogue
    of Theorem 4.3 for it is needed. It should be the same proof with [F] 6.4's skeleton: the small part 𝕃 at level
    m is ℵ_{m+1}-c.c., and its antichains have size ℵ_m. Not written; HOPE-level, plausible.
  - *For the reply layer's extra forcings* (p1175reply/REPLY.md, "generic colourings with promises", obstacle (a):
    "a new forcing Q adding subsets of ω_{n+1} … must preserve SCP_ω and χ(H) > η"). By Remark (4) after
    Theorem 4.3, any such Q that fits a slot of some level keeps SCP_δ and, by Cor 4.4, Theorem D. The slots are:
    - X_i: (ω_i+1)-strategically closed, dense size ≤ ℵ_{i+1};
    - E_i: (ω_i+1)-strategically closed, ℵ_{i+2}-c.c., dense size ≤ ℵ_{i+2}.

    For example, Add(ω_{n+1}, 1), computed in the current model, fits X_n and E_n as far as capture is concerned.
    - *Caveat.* This is about SCP_δ and Theorem D only. In 𝔻4 such a Q must also respect the rest of the design:
      - (SC1): no subsets of σ after the builder of σ;
      - (D1): nothing between A(ν) and Build(ρ);
      - the survival of Prep(ν) up to B(ν) ([ELC] Lemma 6.2 needs ν⁺-strategic closure).

      Add(ω_{n+1}, 1) after Build(ω_n) violates (SC1).
    - This does not address that agent's obstacle (b), which concerns their own fusion.
- (T-Q2) Fixed points. 𝔻4 is chosen with all Q(σ) first so that below a fixed point the levels still form one
  iteration with nothing in between. [COF] 13.3's layered witnesses combined with Theorem 4.3's antichains would be
  the route for fixed points that are not limits of fixed points. Not attempted (p1175cof works on fixed points).
- (T-Q3) [LIT-CF] for the two consecutive class forcings 𝒬 ∗ 𝕃ev. Both are progressively strategically closed, and
  they could be merged into one iteration.


*Phase-3 update (15:11 CET).*
- T-Q1: single-level capture done (Theorem 9.1, Cor 9.2). [GUESS] 8.6 and [OPP3] need only SCP_ω, which is
  Theorem 4.3 (§9.0); the free coordinate R^η fits the X-slot (Lemma 9.3).
- T-Q2: fixed points of countable cofinality done on the capture side (Lemma 10.2, Theorems 10.3, 10.7, Cors 10.4,
  10.8–10.9). Open at fixed points: uncountable cofinality (rows: no window design, [COF] 13.8(a)); Remark 10.10.
- T-Q3: unchanged.

*Phase-4 update (15:33 CET).* T-Q2 at uncountable cofinality: the capture side and Theorem D for H^{(J,η)} hold at
every fixed point below the least weakly inaccessible, at any cofinality (§12, refereed R3, no FAILS). What is open at these η is
only the rows: a map Φ on some H′ ⊇ H^{(J,η)} with agreement < η ([COF] phase 4).
## 8. Referee record

**R1 (1 Jan 2027, launched about 14:10 CET, report about 14:35 CET; blind referee, Claude Opus 5.5, read-only, no
web, nothing run).** It read TOWER.md and checked it directly against [G], [ELC], [F] (§2, Def 6.0, Lemma 6.1,
Lemma 9.2), [COF] (§§6.2, 10, 11, 13) and [U] §4.

*Verdict.* No item FAILS. Theorem 4.3 HOLDS as written, apart from wording. Nothing in §§1–5 needs downgrading. The
fixes were citations, labels, one hypothesis made explicit (4.2(iii)), one argument replaced (Cor 5.2) and one real
imprecision in §6 (Reduction).

Item by item:
- Lemma 1.1 (T1) and its Consequences: HOLDS.
- Lemma 2.1: HOLDS. The c.c. hypothesis in (b) is redundant. It closes [ELC] (D4).
- Scheduling: HOLDS WITH FIX (the citation for P_Λ^ν's closure). Lemma 2.4: HOLDS.
- Lemma 3.1: HOLDS. [ELC] §§3, 6, 9 checked line by line:
  - 2.5(b) is used only in Lemma 3.2(ii), with |U| < θ;
  - 2.5(c) is used only in Thm 3.4 step 3 and Thm 6.4 step 2;
  - 2.5(a) is never used.
- Lemma 3.2: HOLDS (label). Cor 3.3: HOLDS (label).
- Lemma 4.1: HOLDS. (c) confirmed: the low part is ℵ_{n+2}-c.c., with A ℵ_{n+2}-Knaster and B(ω_n), P_Λ^{ω_n}
  ℵ_{n+2}-Knaster.
- Lemma 4.2: (i), (ii), (iv), (v) HOLD; (iii) HOLDS WITH FIX ("λ ≤ ω_i" must be a hypothesis, not a consequence).
- **Theorem 4.3: HOLDS.** It checked:
  - density of the good conditions;
  - the Fact (|𝒜| ≤ ℵ_{b+1} < cf ω_{i+1} for i ≥ b + 1, including i = b + 1, where [G] §9.4 failed);
  - the mixing;
  - (I1)–(I3);
  - the ladder rule with name-valued points;
  - the lengths of the plays;
  - q* ∈ ℙ;
  - the tops;
  - genericity, which never needs 𝕃_n ⊆ M;
  - (e);
  - names vs. ground objects.

  Wording: define r_0; the min-C clause of (†) is forced by r_{ζ+1}↾(ℙ_i∗X_i).
- Cor 4.4: HOLDS WITH FIX (citation: the □-forcing and Transfer are [F] 5.1–5.2 / [COF] 5.4). The list of what
  [COF] 10.6 / 13.4 use of the ground is complete.
- Lemma 5.1: HOLDS. Cor 5.2: HOLDS WITH FIX ([I2] does not carry χ(N_η) = η⁺ across η⁺-strategically closed
  forcing; use the play-decision argument). Theorem 5.3: HOLDS (add [U] 8.1 / [COF] 2.1 and [COF] Cor 1.3 to the
  list).
- §6 Reduction: HOLDS WITH FIX. Include P^{<η} in the ground and use H(η⁺). After the product swap, P^η is N's
  □-forcing, not N[R_{<η}]'s, so the problem is a transport through R_{<η}; the conclusion stands. §6 What survives:
  HOLDS WITH FIX (6.8(a) is re-derived from χ(H) > η, not absolute). §6 What does not: HOLDS WITH FIX (add the
  antichain lower bound; "enough closure … does not help" is a heuristic, not PROVED).

*Fixes, all applied in this version:*
1. Lemma 4.2(iii): the alternatives (eventually constant) / (λ ≤ ω_i and Σ-plays) are now a hypothesis.
2. Scheduling: P_Λ^ν's σ-strategic closure is cited from [U] 4.4 in the form of [ELC] §4 / 9.1(i); only its
   (ν+1)-closure is needed elsewhere.
3. Cor 4.4: citations [F] 5.1–5.2, [COF] 5.4.
4. Cor 5.2: play-decision argument for χ(N_η) = η⁺ and χ(H) > η; 6.8(a) is re-derived.
5. §6 Reduction restated as a transport through R_{<η}, with N and H(η⁺).
6. §6 What survives: 6.8(a) via χ(H) > η.
7. §6 What does not: antichain of size η^{cf η} = η⁺ from the ♦-factors; the closure remark is marked heuristic.
8. Labels: Lemma 4.1 and Thm 4.3 "modulo [LIT-IT]"; Lemma 3.2 and Cor 3.3 add [LIT-CF], [I1], [I2], Lemma 2.4;
   Thm 5.3's list adds [U] 8.1, [COF] 2.1 and [COF] Cor 1.3.
9. Theorem 4.3: r_0 defined; the (†) clause is worded precisely.

The optional remarks were also applied: Remark (4) requires X_i to be (ω_i+1)-strategically closed, and Cons. 1.1(b)
covers infinite iterations via Lemma 2.1.

**R1, second pass (about 14:44 CET; same referee, same constraints).** It checked the applied fixes and the new
Corollary 5.4.
- All six re-checked fixes HOLD: 4.2(iii), Scheduling, Cor 4.4, Cor 5.2's play-decision proof, §6, and Theorem 4.3's
  stage 0 and (†).
- Cor 5.4: truncation HOLDS; φ_0⁺/GCH HOLDS WITH FIX; (iii) and (iv) HOLD WITH FIX. Nothing fails.

*Fixes, all applied:*
1. (iii): χ(N_η) = η⁺ survives P_Λ^η (play argument) and the later levels.
2. (iv): LH^rep(η) is read in W_η[P^η] of 𝔻4↾φ_0. The equivalence with 𝔻4's version is a remark, marked SKETCH. [Historical: now LH^free(η), §5.]
3. φ_0⁺: κ′ ≠ φ_0, since cf φ_0 = ω is preserved; 2^{φ_0} is computed in L.

Cosmetic changes: the Scheduling sentence on P_Λ^ν; both reasons for P^{≥η} adding nothing to H(η⁺) (§6); the
explicit ♦-antichain (§6); the truncation wording.

## 9. Phase 3, T-Q1: the single-level capture SCP_m⁺ after a level iteration

*Written 1 Jan 2027 from 15:05 CET. New sources: [GUESS] = p1175guess/GUESS.md §§8.6–8.10; [OPP3] = p1175opp/OPP3.md;
[REPLY] = p1175reply/REPLY.md; [NOTK] = p1175N2/NOTK.md §§7–8; [DIRECT] = p1175direct/DIRECT.md.*

**9.0 Who uses which capture principle (checked in the files, 14:50 CET).**
- [GUESS] Theorem 8.6 with the free coordinate π_m and the λ-closed R, written out in §8.8 ((U1)–(U3)):
  - (U2) applies **SCP_ω** ([LABEL] Lemma 3.1) in the ground over which P × R is forced;
  - the choice step uses Lemma 8.7 with χ(G^{(m)}) > ℵ_m in that ground ([O2] O8.4). This is [GUESS] 8.10's
    transport item (T^χ);
  - Lemma 8.8 (stabilisation) is a fusion in P × R itself and uses no capture principle.
- [OPP3] §F (F1–F5) and Q4 use LABEL 4.4 and [O2] O5/O5″, which again rest on **SCP_ω** only.
- In 𝔻4 the ground is W_η. There one has SCP_ω with base 1 (Theorem 4.3 with δ = ω, j_0 = 1; R2 wording fix): B_pre = [0, ω_1) plays LABEL's block 0
  (models of size ℵ1 containing ω_1), I_pre = [1, ω) is LABEL's I_0, there is no (d) or (e) on B_pre, and level-0 colours are handled in B_1, as in [COF] 10.6. So, unlike [LABEL] 3.1,
  Theorem 4.3 (e) claims captures only for n ∈ J. [GUESS] §8.15(a)–(b) checks that Theorems 8.6 and 8.13 (m ≥ 1) do not
  use block-0 captures. (Block-0 captures could be added: at B_pre the small part is trivial and the capture step
  is [F] 9.2's, with ground witnesses by 4.1(a). This is not needed and not written.) For other δ the base form of
  Theorem 4.3 is the one [COF] 10.6 uses.
- (T^χ) in 𝔻4 is being done by p1175free (STATUS, checkpoint 1): χ(G^{(m)}) > ℵ_m in W_η follows from the block
  m − 1 captures of Theorem 4.3. It is not redone here.
- **SCP_m⁺ (single level) is used only by**:
  - [F] Theorem 7.2 / [NOTK] Theorem R_m, i.e. χ(H^{(m)}) > ℵ_m. [REPLY]'s absorption remark (ii) uses R_{n−1}(b)
    to get χ(G^{(n)}) ≥ ℵ_n;
  - [COF] Theorem 10.4 (¬(K), level by level);
  - [DIRECT] Proposition 2.4, a negative result (the Theorem D graph is not a killer).

  So Theorem 9.1 is not on the critical path of [GUESS] 8.6 or [OPP3]. It completes the transfer of [F]'s
  single-level toolkit to 𝔻4.

**Theorem 9.1 (SCP_m⁺ after a level iteration) [PROVED modulo [LIT-IT]].** Work in Setting 4.0. Let m ∈ J be j_0 or
a successor ordinal, and I_m = {i ∈ J : i > m}. In V[G], for every x ∈ H(Θ)^{V[G]} and every g ∈ ∏_{i∈I_m} ω_{i+1},
there are M′ and ⟨t_ζ : 1 ≤ ζ < ω_m⟩ with [F] §2's clauses (a)–(d) of SCP_m⁺ (for this I_m and the C⃗^{(i)} of
the level iteration). Writing χ(i) = sup(M′ ∩ ω_{i+1}), the clauses are:
- (a) |M′| = ℵ_m, ω_m ⊆ M′, x, g ∈ M′, and M′ is internally approachable of length ω_m;
- (b) cf χ(i) = ω_m and min C^{(i)}_{χ(i)} > g(i) for i ∈ I_m;
- (c) t_ζ ∈ M′ ∩ ∏_{i∈I_m} ω_{i+1}; ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′ for λ < ω_m; t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for ζ ≥ 1 and
  i ∈ I_m;
- (d) every large-min-C cofinal A ∈ M′ contains some t_ζ, ζ ≥ 1.

*Proof.* [F] Theorem 6.4's skeleton, with Theorem 4.3's antichains in place of [F]'s answers.
- **Small part.** 𝕊 := ℙ_m, the levels i ∈ J with i < m.
  - If m = j_0, 𝕊 is trivial.
  - If m = k + 1, then k ∈ J, since j_0 is 1 or a successor and m > j_0. So 𝕊 = 𝕃_k, and 𝕊 is ℵ_{m+1}-c.c. by Lemma
    4.1(c). Its antichains have size ≤ ℵ_m.
  - ℙ ≅ 𝕊 ∗ ℍ̇, where ℍ̇ is the level iteration on [m, δ) (4.2(i)). Conditions are written (a, ṡ).
  - In [F], Q_{<m} has size ℵ_m and lies inside the models. Here 𝕊 has dense size ℵ_{m+1} (it contains E_k) and
    does not. Only its antichains do.
- **Fused coordinates: [m, δ).** Coordinate m is fused but not captured, like Q_m in [F] 6.4. The coordinates
  i ∈ I_m are fused and captured.
- **Fact 9.1.1.** Let 𝒜 ⊆ 𝕊 be an antichain and T_a (a ∈ 𝒜) ground functions on [m, δ). Then
  sup_{a∈𝒜} T_a(i) + ω < ω_{i+1} for every i ≥ m, because |𝒜| ≤ ℵ_m < cf ω_{i+1}.
- g ∈ V, and the capture witnesses are ground objects, by Lemma 4.1(a): they are functions on subsets of J.
- Fix q ∈ ℙ and a name ẋ. We find in V a condition q* ≤ q, a model M and names ṫ_ζ such that q* forces (a)–(d) for
  M′ = M[Ġ]. By density this suffices. All choices are ◁-least.

*Models.* As in [F] 6.4:
- M_0 = Sk(ω_m ∪ {q, ẋ, g, ℙ, ⟨Ċ^{(i)} : i ∈ J⟩, ⟨Σ^X_i, Σ^E_i : i ∈ J⟩});
- M_{ξ+1} = Sk(M_ξ ∪ {⟨M_η : η ≤ ξ⟩});
- unions at limits ξ < ω_m; M = ⋃_{ξ<ω_m} M_ξ.

Then |M_ξ| = ℵ_m and ω_m ⊆ M_0. Also δ ⊆ M_0, since δ ∈ M_0 and |δ| ≤ ℵ_{j_0} ≤ ℵ_m.

*Tasks.* [F] 6.4's bookkeeping (the bijections e_ξ and Gödel pairing). Every element of M is the task a_ζ of some
stage ζ ≥ 1, and ⟨a_ζ : ζ < λ⟩ is definable from ⟨M_η : η ≤ λ⟩. The kinds are:
- (0, D), with D ⊆ ℙ dense;
- (1, f), with f ∈ ∏_{i∈I_m} ω_{i+1};
- (2, Ȧ), with Ȧ a ℙ-name for a subset of ∏_{i∈I_m} ω_{i+1}.

[F]'s tasks carry a small-part condition p. Here no p is needed: one antichain handles all of 𝕊 at once.

*Invariants* for the descending r_ζ (ζ < ω_m):
- (J1) r_ζ↾𝕊 = a* := r_0↾𝕊. The small part is frozen after stage 0;
- (J2) r_ζ has ground tops top_ζ on [m, δ);
- (J3) r_ζ, top_ζ and ṫ_ζ lie in M_{ζ+1}, and the construction below ζ is definable from ⟨M_η : η ≤ ζ⟩ and
  parameters in M_0.

*Stage 0.*
- Let r_0 ≤ q have ground tops T_0 on [m, δ) (4.2(iv)), and put a* := r_0↾𝕊.
- On I_m, let γ_i = max(T_0(i), g(i)) + ω and raise to γ_i (4.2(v)).
- Add t_0(i) = γ_i + ω, with C_{γ_i+k+1} = {γ_i + k} and C_{t_0(i)} = {γ_i + k : k < ω}. Raise to
  top_1(i) = t_0(i) + ω on I_m, and to top_1(m) = T_0(m) + ω at m.
- This gives r_1. Put ṫ_0 := t_0.

*Stage ζ ≥ 1.* Let r = r_ζ = (a*, r^{≥m}). Run steps 1–6 of Theorem 4.3 with these replacements: 𝕃_b by 𝕊, r*_b by
a*, the ground tops on I_b by ground tops on [m, δ), and I_b by I_m in g_ζ, in the case distinction and in the
default points. Explicitly:
1. *(0, D).* Call a ≤ a* good if there are an 𝕊-name ṡ_a, a ground T_a on [m, δ) and d_a ∈ D such that:
   - a ⊩ ṡ_a ≤ r^{≥m};
   - (a, ṡ_a) ≤ d_a;
   - (a, ṡ_a) has ground tops T_a.

   The good a are dense below a*: extend (a_0, r^{≥m}) into D and then to ground tops (4.2(iv)), and take its
   𝕊-part. Take a maximal antichain 𝒜 of good conditions and T := sup_𝒜 T (Fact 9.1.1). Let ṡ* mix the ṡ_a↑T,
   with default r^{≥m}↑T, and put r := (a*, ṡ*).
2. *(1, f).* Raise to ground tops > f(i) on I_m.
3. g_ζ(i) := top_r(i) + 1 for i ∈ I_m. This is a ground function.
4. *(2, Ȧ).* The good conditions are those of Theorem 4.3 step 4, with I_m:
   - (case 1) (a, ṡ_a) ⊩ "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_m"; or
   - (case 2) for some t_a ∈ V with T_a(i) > t_a(i) on I_m, (a, ṡ_a) ⊩ "ť_a ∈ Ȧ, ť_a ≥ g_ζ and
     min Ċ^{(i)}_{t_a(i)} > g_ζ(i) for i ∈ I_m".

   Density is proved as there: t ∈ V by 4.1(a). Take 𝒜, T and ṡ* as in step 1, and r := (a*, ṡ*).
5. *(Default.)* Put γ(i) := top_r(i) for i ∈ I_m, and take the default points t^d(i) = γ(i) + ω with the ladders
   of Theorem 4.3 step 5. Let ṫ_ζ be the 𝕊-name equal to t_a under each case-2 member a of 𝒜, and to t^d otherwise.
6. Raise every branch to the common ground tops top_{ζ+1}(i) := γ(i) + ω·2 on I_m, and top_{ζ+1}(m) := top_r(m) + ω.
   Then at every coordinate i ≥ m let II answer on the X- and E-components by Σ^X_i and Σ^E_i. So these
   components form plays by the strategies, as 4.2(iii)(2) needs; this is implicit in Theorem 4.3 too. The
   result is r_{ζ+1}.

What this gives:
- (†) as in Theorem 4.3, for i ∈ I_m:
  - top_ζ(i) < g_ζ(i) ≤ ṫ_ζ(i) < top_{ζ+1}(i) is forced outright;
  - min C^{(i)}_{ṫ_ζ(i)} > g_ζ(i) is forced by r_{ζ+1}↾(ℙ_i ∗ X_i), since 𝕊 ⊆ ℙ_i.
- top_ζ(m) < top_{ζ+1}(m).
- (J1) holds, since only the high part changes.
- (J3): 𝒜 ∈ M_{ζ+1}, |𝒜| ≤ ℵ_m and ω_m ⊆ M_0, so 𝒜 ⊆ M_{ζ+1}. Hence ṡ_a, T_a, d_a and t_a (a ∈ 𝒜) lie in M_{ζ+1}.

*Limits λ < ω_m, and the end λ = ω_m.* Use Lemma 4.2(iii):
- Coordinates i < m are frozen, so option (1) applies.
- At every i ≥ m option (2) applies, since λ ≤ ω_m ≤ ω_i:
  - the X- and E-components get Σ^X_i's and Σ^E_i's limit moves;
  - the C-component at i ∈ I_m is the union with top η_λ(i) = sup_{ζ<λ} top_ζ(i) = sup_{ζ<λ} ṫ_ζ(i) and ladder
    {ṫ_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit}. This is Theorem 4.3's rule, a ℙ_i ∗ X_i-name;
  - the C-component at m is the union with top η_λ(m) = sup_{ζ<λ} top_ζ(m) and ladder {top_ζ(m) : ζ < λ}. The
    top_ζ(m) increase strictly, and top_{λ′}(m) = η_{λ′}(m) at limits λ′. So the accumulation points of this ladder
    are the η_{λ′}(m), where the same rule was used, and it coheres ([F] Lemma 6.1(b); [F] 6.4, "Limit stages").
- r_λ has ground tops η_λ. Put q* := r_{ω_m}. Its small part is a*, and q* ≤ r_ζ ≤ q for all ζ.

*Tops.* At i ∈ I_m, the top of the C-component of q*(i) is χ(i) := η_{ω_m}(i), and χ(i) = sup(M ∩ ω_{i+1}):
- ≤, because top_ζ(i) ∈ M_{ζ+1};
- ≥, by the tasks (1, f) with f = β at i and 0 elsewhere. Here i ∈ M, since δ ⊆ M_0.

Also cf χ(i) = ω_m, and min C_{χ(i)} = t_0(i) > g(i).

*Verification.* Let G ∋ q* and M′ = M[G].
- *(M, ℙ)-genericity.* This is Theorem 4.3's argument, with 𝕃_n replaced by 𝕊 and r*_n by a*:
  - let D ∈ M be dense and s ≤ q*. D is the task of some stage ζ, whose antichain 𝒜 is maximal below a*;
  - s↾𝕊 ≤ a*, so it is compatible with some a ∈ 𝒜. Let a′ ≤ s↾𝕊, a;
  - a′ ⊩ s^{≥m} ≤ q*^{≥m} ≤ ṡ_a. So (a′, s^{≥m}) extends both s and d_a, and d_a ∈ D ∩ M.

  Hence M′ ≺ H(Θ)^{V[G]} and M′ ∩ V = M, so χ_{M′} = χ on I_m.
- (a) as in [F] 6.4 (a): M′ = ⋃_ξ M_ξ[G], continuously, and ⟨M_η[G] : η ≤ ξ⟩ ∈ M′.
- (b) is from *Tops*; cofinalities are preserved by 4.1(d).
- (c) ṫ_ζ ∈ M_{ζ+1} and ⟨ṫ_ζ : 1 ≤ ζ < λ⟩ ∈ M_{λ+1}, so their values lie in M′. The N-points come from the ladder
  rule and (†), as in Theorem 4.3 (c).
- (d) Let A = Ȧ^G with Ȧ ∈ M.
  - (2, Ȧ) is the task of some stage ζ ≥ 1.
  - a* ∈ G↾𝕊, so some a ∈ 𝒜 lies in G↾𝕊, and then (a, ṡ_a) ∈ G.
  - Case 1 would contradict cofinality at f = g_ζ. So t_ζ = t_a ∈ A. ∎

*Limit m is excluded, as in [COF] 5.6.* At a limit m, ℙ_m is a full-support limit and need not be ℵ_{m+1}-c.c.: the
antichain of Lemma 10.6, built along a cofinal sequence of coordinates below m, has size ℵ_m^{cf m} = ℵ_{m+1}. The
successor m are cofinal in δ, and that is all [COF] 10.4 needs.

**Corollary 9.2 (Theorem R_m and ¬(K) in 𝔻4) [PROVED modulo LIT-ρ, LIT-LHR, [LIT-IT]].** Let η = ℵ_δ be singular, not
a fixed point, with a base j_0, and let P^η be the □_η-forcing over W_η. For every m ∈ J that is j_0 or a successor:
- (i) W_η ⊨ SCP_m⁺;
- (ii) in W_η[P^η], H^{(m)} has χ(H^{(m)}) > ℵ_m ([F] Thm 7.2; [COF] 5.7 with a base). Here u < v are adjacent in
  H^{(m)} iff lev = m + 1 and they are LHR-adjacent at every i ∈ I_m;
- (iii) W_η ⊨ χ(A(η, ω_{m+2})) > ℵ_m. So (K) fails at η in W_η, level by level ([COF] 10.4).

*Proof.* (i) is Lemma 5.1 and Theorem 9.1. For (ii)–(iii), run [COF] 10.4's proof over W_η, replacing its ground
inputs as follows:
- Lemma 10.1(a) → Lemma 4.1(a);
- 10.1(b), the small part, is used only inside Theorem 5.6 → Theorem 9.1;
- 10.1(c) → Lemma 4.1(d), with □_η from P^η;
- 10.1(d) → LIT-LHR in W_η (C⃗^{(i)} is ⊑-coherent and ω_{i+1} is regular; [COF] 13.1(c));
- Theorem 5.6 → Theorem 9.1.

Theorem 10.2, Lemma 10.3 and Transfer concern P^η over a GCH ground with the cardinals of V, and are unchanged. ∎

- ¬(K) at η also follows from Corollary 4.4 (χ(N_η) = η⁺) by [COF] Theorem 1.1, as in [COF] 13.4. (iii) is the
  level-exact form.
- *Uses.* (ii) is what [NOTK] Theorem R_{n−1}(b) gives in L[K][G], and what [REPLY]'s absorption remark (ii) uses,
  so that remark transfers to 𝔻4. For [GUESS]'s (T^χ), (ii) is one cardinal short: through v ↦ h_v(m+1) it gives
  χ(G^{(m+1)}) > ℵ_m, while (T^χ) needs χ(G^{(m)}) > ℵ_m.

**Lemma 9.3 (the free coordinate R^η in 𝔻4) [PROVED from the profiles and [GUESS] Lemma 8.8.0].** Let η be singular
and λ = η⁺, and let R^η be [GUESS] 8.10 / [FREE] §1's forcing computed in W_η: partial maps on ≤ η vertices of λ, with values
⟨π_m(v) : m ∈ J*⟩, π_m(v) < ω_{m+1}, a set of size ≤ η^{|δ|} ≤ λ (at ℵ_ω: ∏_{m≥1} ω_{m+1}). In 𝔻4, X_λ := P^η × R^η (2.2; adopted after the audit, 15:40). Then:
- (a) X_λ is (η+1)-strategically closed ([GUESS] 8.8.0(c)) and has dense size ≤ λ, since |R^η| = λ^η = λ by GCH
  (cf λ > η). So X_λ has the profile (LI1) of an X-slot at the coordinate i with ω_i = η, in every later level
  iteration whose J contains that coordinate.
- (b) Theorems 4.3, 9.1 and 10.3 and Corollary 4.4 at η are applied in W_η, which R^η does not touch. Their later
  instances hold by (a) and Remark (4) after Theorem 4.3.
- (c) R^η precedes C(λ) ∗ A(λ) ∗ P_Λ^η. (SC1)–(SC3), (D1) and Lemma 2.4 use only the profile in (a). Lemma 3.2's
  item 3 ("X_σ ∗ C(σ) has dense size ≤ σ", σ = λ) holds by (a). So Corollary 3.3 and Theorem 5.3 are unchanged, with
  with the hypothesis LH^free(η) ([GUESS]'s LH^{glob,R}(η)) posed in W_η[P^η × R^η], as in §5.
- (d) R^η need not commute with the levels. It is forced after W_η, after Q(η⁺) (in 𝒬) and before C(η⁺): this is [GUESS] 8.15(d). ([GUESS] 8.10(ii) puts R^η before Q(η⁺) ∗ A(η⁺), in 𝔻1/𝔻2; R2 citation fix.)

So the λ-closed R costs 𝔻4 nothing. p1175free's alternative, not forcing R at all (a side forcing with [GUESS]
Lemma 8.3), is also compatible.

*Proof.* (a)–(d) are read off the cited statements. For (c): (SC1) concerns pieces after builders, and R^η comes
before P_Λ^η. (SC3) concerns pieces adding subsets of τ < η, and R^η adds none (it adds no η-sequences). (D1)
concerns A(ν) and Build(ρ), and R^η sits in the X-slot before C(λ). ∎

## 10. Phase 3, T-Q2: fixed points in 𝔻4, the design-level part

*Division of labour.* [COF] does the rows and the graph at fixed points:
- §12 (Theorem 12.10, windowed rows) and 13.6–13.9 (window designs);
- Lemma 13.2 ((A′) for H^{(J,η)});
- 13.3–13.5 and 13.11–13.18 in its segment models R (products of C-adders in segments; singleton segments at fixed
  points, Definition 13.14).

None of that is redone here. This section does the capture side of [COF] 13.3 and 13.16 over 𝔻4's levels, i.e.
Theorem 4.3's antichains combined with [COF]'s layered names. It also does the one step where the two could clash:
ground tops at the coordinates where a segment begins.

**Setting 10.0.** As [COF] 13.0:
- η ∈ F, the class of fixed points, with s_0 := sup(F ∩ η) < η;
- j_0 = s_0 + 1, j_{m+1} = ω_{j_m} + 1, S_m = [j_m, ω_{j_m}], J = [j_0, η) = ⊔_m S_m, and m(i) is the m with
  i ∈ S_m;
- s_m := j_m − 1 for m ≥ 1. These are limit ordinals in J.

A **level iteration for (η, j_0)** over V ⊨ ZFC + GCH is defined as in Setting 4.0, with δ := η and (LI1)–(LI3).
- In 𝔻4, V is the model after the levels ω_{i+1}, i < j_0, and W_η = V[G]. The levels strictly between are exactly
  the ω_{i+1}, i ∈ J, as in Lemma 5.1.
- Blocks B_pre, B_n (n ∈ J), 𝕃_n, ℍ_n and I_n are as in §4, with δ := η.
- J contains no fixed point, so i < ω_i and i + 1 < ω_i for i ∈ J.

**Lemma 10.1 (profile at a fixed point) [PROVED modulo [LIT-IT]].**
- (a) Lemma 4.1(a) holds except for its last sentence. In its place there is **layering**. Let I ⊆ J, let ṫ be a
  ℙ-name for a function I → Ord, let m < ω and r ∈ ℙ. Then there are r′ ≤ r with r′↾ℙ_{j_m} = r↾ℙ_{j_m} and a
  ℙ_{j_m}-name σ with r′ ⊩ ṫ↾(I ∩ S_m) = σ. The same holds with (ℙ_{j_m}, I ∩ S_m) replaced by
  (𝕃_b, I ∩ S_{m(b)} ∩ (b, η)), for b ∈ J.
- (b)–(d) Lemma 4.1(b)–(d) hold verbatim; their proofs never used a base. At the top, ℙ has dense size
  ≤ ∏_{k<η} ℵ_{k+2} ≤ η^η = η⁺ (Lemma 2.1(b)). η⁺ stays regular by the limit case of 4.1(d), since η is singular.
- (e) **Segment starts.** For m ≥ 1, j_m = s_m + 1 is a successor with s_m ∈ J. So X_{j_m} is trivial, and
  ℙ_{j_m} ∗ X_{j_m} = ℙ_{j_m} = 𝕃_{s_m}, which is ℵ_{j_m+1}-c.c. by (c). ℙ_{j_0} is trivial.

*Proof.*
- (a) In V^{ℙ_{j_m}} the remainder ℙ/ℙ_{j_m} is (ω_{j_m}+1)-strategically closed, and |S_m| = ℵ_{j_m}. So some
  extension of the remainder of r decides ṫ↾(I ∩ S_m) [I2]. Take ℙ_{j_m}-names for that extension and for the
  decided value (fullness).
- For 𝕃_b: the remainder after 𝕃_b = ℙ_{b+1} is (ω_{b+1}+1)-strategically closed, and |S_{m(b)}| = ℵ_{j_{m(b)}} ≤ ℵ_b.
- (e) X_i is nontrivial only when ℵ_i is singular, i.e. when i is a limit (2.2). ∎

**Lemma 10.2 (layered ground tops: the segment-start step) [PROVED modulo [LIT-IT]].** Let b ∈ {pre} ∪ J, r ∈ ℙ, and
ṫ a ℙ-name for an element of ∏_{i∈I_b} ω_{i+1}. Then there are:
- r′ ≤ r with r′↾𝕃_b = r↾𝕃_b;
- ground ordinals T(i) < ω_{i+1} (i ∈ I_b);
- a **layered** name τ: τ(i) is an 𝕃_b-name for i ∈ I_b ∩ S_{m(b)}, and a ℙ_{j_{m(i)}}-name for the other i ∈ I_b;

such that r′ has ground tops T on I_b, r′ ⊩ ṫ = τ, and ⊩ τ(i) < T(i) for every i ∈ I_b. For b = pre, 𝕃 is trivial,
m(pre) := 0, and τ↾S_0 is ground.

*Proof.* Use layers L_k := I_b ∩ S_{m(b)+k} (k < ω), with bases 𝔹_0 := 𝕃_b and 𝔹_k := ℙ_{j_{m(b)+k}} for k ≥ 1.
Build r = r_0 ≥ r_1 ≥ … as follows.
- *Step k: decide.* Get r′_k ≤ r_k with r′_k↾𝔹_k = r_k↾𝔹_k in two moves.
  - By 10.1(a), r′_k forces ṫ↾L_k = τ↾L_k for 𝔹_k-names τ(i) (i ∈ L_k).
  - Then, in V^{𝔹_k}, apply 4.2(iv) to the remainder with I = L_k (R2 fix). This is an ω-fusion inside the
    remainder, which is (ω_j+1)-strategically closed with |L_k| ≤ ℵ_j. It makes the tops β̇_i (i ∈ L_k) of the
    C-components of r′_k(i) decided, i.e. 𝔹_k-names.

  So the pairs (β̇_i, τ(i)) (i ∈ L_k) are 𝔹_k-names, a sequence of ordinals of length ≤ |S_{m(b)+k}|.
- *Step k: bound.* The possible values of a 𝔹_k-name for an ordinal are fewer than the antichain bound of 𝔹_k:
  - 𝕃_b is ℵ_{b+2}-c.c. (4.1(c)), and every i ∈ L_0 has i > b, so ℵ_{i+1} ≥ ℵ_{b+2};
  - for k ≥ 1, 𝔹_k is ℵ_{j+1}-c.c. with j = j_{m(b)+k} (10.1(e)), and every i ∈ L_k has i ≥ j.

  So β̇_i and τ(i) have fewer than cf ω_{i+1} = ω_{i+1} possible values. Let T(i) < ω_{i+1} be a limit ordinal above
  all of them.
- *Step k: raise.* Let r_{k+1} be r′_k with the C-component at each i ∈ L_k end-extended by intervals from β̇_i up to
  T(i): C_α = (β̇_i, α) for limit α ∈ (β̇_i, T(i)], C_{α+1} = {α} ([F] Def 6.0, *Extensions*; [COF] 13.3 (W1)). This
  is a ℙ_i ∗ X_i-name, forced to be a condition below the old one, and its top T(i) is ground.
- *Limit.* Step k changes only coordinates in the remainder after 𝔹_k: those > b for k = 0, and those
  ≥ j_{m(b)+k} for k ≥ 1. So a coordinate of L_{k′} changes only at steps k ≤ k′, and the coordinates ≤ b never
  change. Every coordinate is eventually constant, so option (1) of Lemma 4.2(iii) gives r′ := r_ω ≤ r_k for all k.
  - r′↾𝕃_b = r↾𝕃_b;
  - r′ has ground tops T on I_b, fixed at step k on L_k;
  - r′ ⊩ ṫ = τ. ∎

*This is the step the phase-2 report flagged as an obstruction. It is not one.*
- The worry was about a segment start i = j_m. There ℙ_{j_m} has dense size ℵ_{j_m+1} = ℵ_{i+1}, because it
  contains E_{s_m}. So [COF] 13.3 (W1)'s count, which needs the small forcing to have dense size < ℵ_{i+1}, fails.
  And deciding the top outright at every segment would change the lower coordinates infinitely often, which
  breaks the ω-fusion of (W5).
- The count needs only antichains. ℙ_{j_m} is ℵ_{j_m+1}-c.c. (10.1(e)), and X_{j_m} is trivial because j_m is a
  successor.
- The coordinates inside S_m include limit coordinates, where X_i = P^{ℵ_i} and ℙ_i is not ℵ_{i+1}-c.c. They are
  first layered down to ℙ_{j_m} (10.1(a)) and then bounded by the same chain condition.
- Nothing is decided outright, and the ω-fusion survives.

**Theorem 10.3 (SCP at a fixed point after a level iteration) [PROVED modulo [LIT-IT]].** In Setting 10.0, V[G]
satisfies [COF] Lemma 13.3's conclusion. That is, Theorem 4.3 (a)–(e) hold with δ := η, the index set J and n ∈ J,
and on B_pre with |M′_ν| = ℵ_{j_0} and ω_{j_0} ⊆ M′_ν.

*Proof.* Theorem 4.3's proof, with [COF] 13.3's (W2) and (W6), its layered witnesses, and Lemma 10.2 for every use of
ground tops.
- *g.* At stage 0, apply Lemma 10.2 with b = pre to ġ. This gives a layered name for g with ground bounds ĝ(i) < ω_{i+1}.
  Stage 0 raises every top above ĝ(i) ([COF] (W2)), so min C_{χ(i)} = t_0(i) > g(i). This replaces "g ∈ V".
- *Ground tops.* Every use of Lemma 4.2(iv) in Theorem 4.3 (stage 0, steps 1 and 4) is replaced by Lemma 10.2, with
  ṫ trivial in step 1. In steps 1 and 4 the good a ∈ 𝕃_b may be extended freely, and Lemma 10.2 then acts on the
  high part only.
- *Witnesses.* In step 4, case 2 now reads: for a layered name τ_a with ⊩ τ_a(i) < T_a(i) on I_b,
  (a, ṡ_a) ⊩ "τ_a ∈ Ȧ, τ_a ≥ g_ζ and min Ċ^{(i)}_{τ_a(i)} > g_ζ(i) for i ∈ I_b".
  - *Density.* Suppose no extension of (a_0, r^{>b}) forces case 1. Then some extension forces "ṫ is a witness" for
    a name ṫ. Apply Lemma 10.2 to that extension and ṫ; it also raises the tops above the bounds of τ. This replaces
    "t ∈ V by 4.1(a)".
- *Mixing.* ṫ_ζ(i) := τ_a(i) under the case-2 members a ∈ 𝒜, and t^d(i) otherwise.
  - τ_a(i) is an 𝕃_b-name or a ℙ_{j_{m(i)}}-name. Either way it is a ℙ_i-name, since 𝕃_b ⊆ ℙ_i for i > b and
    j_{m(i)} ≤ i. The mixture over 𝒜 ⊆ 𝕃_b is a ℙ_i-name too.
  - So the ladders at coordinate i are ℙ_i ∗ X_i-names, as Lemma 4.2(iii) needs.
  - The Fact is unchanged, since the T_a are ground.
- *(†)* (corrected after R2). top_ζ(i) < g_ζ(i) and ṫ_ζ(i) < top_{ζ+1}(i) are forced outright, since the bounds are
  ground. On a case-2 branch a, the statements "g_ζ(i) ≤ τ_a(i)" and "min C_{τ_a(i)} > g_ζ(i)" are about
  ℙ_i ∗ X_i-names. They are forced by (a, ṡ_a)↾(ℙ_i ∗ X_i), not by a alone ([COF] 13.3 (W5), φ_i). So (†) holds in
  the form "forced by r_{ζ+1}↾(ℙ_i ∗ X_i)", which is all that Lemma 4.2(iii) and (c) use. Elsewhere the default
  ladders give (†) outright.
- *Strategies.* As in step 6 of Theorem 9.1, II answers by Σ^X_i, Σ^E_i at the end of every stage.
- *Models, tasks, tops.*
  - (W2): J ⊄ M_0.
  - (W6): every i ∈ J lies in M_ν for some ν < ω_i. For i > j_0 this holds because i < ω_{n+1} ⊆ M_ν for some
    n < i and ν ∈ B_n. For i = j_0 it holds because ω_{j_0} ⊆ M_0.
    The tail of stages [ν_i, ω_i) is enough for top_ζ(i) ∈ M^{(i)} and for the (1, f) tasks.
  - (I3) uses |𝒜| ≤ ℵ_{b+1} and ω_{b+1} ⊆ M_ν on B_b, as before.
  - The bookkeeping, the limits, the end, (M^{(n+1)}, ℙ)-genericity and (a)–(e) are as in Theorem 4.3. In (e),
    t_ζ = ṫ_ζ^G = τ_a^G ∈ A.

Theorem 4.3 used the base in only two places:
- "functions on subsets of J lie in V" (4.1(a)), replaced here by Lemma 10.2;
- "δ ⊆ M_0", replaced by (W6). ∎

**Corollary 10.4 (𝔻4 at fixed points that are not limits of fixed points) [PROVED modulo LIT-ρ, LIT-LHR, [E, Lemma
8.2], [LIT-IT], and [COF] 12.10 and 13.2 (PROVED there)].** Let η be such a fixed point, in 𝔻4. Then:
- W_η[P^η] ⊨ χ(N_η) = η⁺;
- Row wins the label layer of 𝔊_η there;
- W_η ⊨ ¬(K) at η;
- these survive to W_η⁺.

*Proof.* Run [COF] Theorem 13.4's proof over W_η = V[G] (Setting 10.0), with these replacements:
- Lemma 13.1(a) → 10.1(d);
- 13.1(b) → 10.1(a);
- 13.1(c) → LIT-LHR in W_η;
- 13.1(d), the small parts, is used only inside the SCP and is not needed;
- Lemma 13.3 → Theorem 10.3.

Lemma 13.2 and Theorem 12.10 are unchanged: they concern P^η over a GCH ground with □_η and countably chromatic
G^{(b)}↾β. □_η holds in W_η[P^η], and L⁻'s □_η survives to W_η as in Corollary 4.4 (R2). It is needed for 12.10, 13.2
and CI_η. Survival to W_η⁺ is as in Corollary 5.2. ∎

**Corollary 10.5 (set forcing over L below the least limit of fixed points) [PROVED modulo the hypotheses of Theorem
5.3 other than LH, without [LIT-CF], and modulo [COF] 12.10, 13.2].** Let φ_ω be the least limit of fixed points
(sup_k φ_k). Then Corollary 5.4 holds with φ_ω in place of φ_0, with these changes:
- in (iii), "every singular η < φ_ω" includes the fixed points φ_k;
- in (iv), LH^glob(η) at a fixed point η is read in W_η[P^η], with [COF] 13.4's rows: Φ from Theorem 12.10 on H^{(J,η)}, with its
  targets and windows.

So, relative to the reply layer, no cardinal ≤ φ_ω is a witness for ℵ1.

*Proof.* Corollary 5.4's proof, with two additions:
- At the non-fixed points, Corollary 5.2 applies as before.
- At φ_k, Corollary 10.4 applies. The ground of its level iteration is L[𝒬↾φ_ω][levels ω_{i+1}, i ≤ φ_{k−1}] (or
  i < 1 for k = 0), a GCH set-generic extension of L.

φ_ω has cofinality ω and lies below the least inaccessible of L, since every inaccessible is a regular limit of
fixed points. So the cardinal arithmetic at φ_ω is Corollary 5.4's argument at φ_0, verbatim. ∎

### 10.6–10.9 Limits of fixed points: how [COF] 13.14–13.16's singleton segments fit 𝔻4

**Lemma 10.6 (at a fixed-point coordinate the chain-condition bound fails) [PROVED].** Let x be a singular fixed point
(over L⁻ every fixed point is singular) and
let the coordinates below x be a full-support level iteration (as in 𝔻4). Then ℙ_x is not ℵ_{x+1}-c.c., and X_x = P^x
is nontrivial. So a top name at coordinate x can have ℵ_{x+1} possible values, and Lemma 10.2's bound is not
available at x. ([COF] 13.10 makes the same observation for its segment model: "R_k has antichains of size
x^{cf x} = x⁺".)

*Proof.*
- *Ground antichains in Q_i (i ≥ 1).*
  - Let τ = ω_i·2 and C_τ = {ω_i + ω²·ξ : ξ < ω_i}. This set is closed in τ and has order type ω_i. It coheres with
    C_β := C_τ ∩ β at its accumulation points β, whose own accumulation points are again accumulation points of C_τ.
  - Below ω_i use the interval condition: C_ω is any ω-sequence, and C_α = (ω, α) for limit α ∈ (ω, ω_i].
  - Each α = ω_i + ω·(2ξ + 1) (ξ < ω_i) has cofinality ω, is not a multiple of ω², and is an accumulation point of no
    C_β in the condition. So C_α can be any cofinal ω-sequence, independently for each such α (and C_{α+1} = {α}).
  - Every other limit α ∈ (ω_i, τ) ∖ acc(C_τ) also has cofinality ω (R2). Examples are ω_i + ω·(2ξ+2) and
    ω_i + ω²·(ξ+1). An α of uncountable cofinality would be a multiple ω_i + ω²·ξ with ξ limit, hence in
    acc(C_τ). Give each such α one fixed cofinal ω-sequence C_α. These have no accumulation points, so they impose
    no coherence.
  - This gives 2^{ℵ_i} = ℵ_{i+1} conditions with the same top τ. Distinct conditions with the same top are
    incompatible under end-extension, in every model.
- *The product.* Take successor coordinates i_n → x (n < cf x) and such antichains A_n ⊆ Q_{i_n}^V.
  - V-conditions stay pairwise incompatible conditions of C_{i_n} in V^{ℙ_{i_n}∗X_{i_n}}.
  - So the conditions of ℙ_x with C-component š(n) at i_n and trivial elsewhere (s ∈ ∏_n A_n) form an antichain of
    size ∏_n ℵ_{i_n+1} = x^{cf x} = x⁺ (GCH). ∎

This is why [COF] 13.14 puts each fixed point into its own singleton segment {φ_k}, and why the capture must run
with name-valued tops there ([COF] 13.16 (N1)–(N6)). In 𝔻4 the segments are not forcings. They are only the layers
of the layer decision, and 13.14's segment structure fits 𝔻4's consecutive levels as it stands:
- *Layers.* Take 13.14's segments S_k (k < θ): singleton {φ_k} at limit k, and S_{k+1} = [j_{k+1}, ω_{j_{k+1}}] with
  j_{k+1} = φ_k + 1 after a limit k, or ω_{j_k} + 1 after a non-limit k. In 𝔻4 the remainder after ℙ_{j_k} is
  (ω_{j_k}+1)-strategically closed (4.1(a)), and |S_k| ≤ ℵ_{j_k}. So layering (10.1(a)) holds for every S_k,
  singletons included.
- *Non-fixed segment starts.* Every non-singleton S_k starts at a successor j_k = s + 1 with s ∈ J, where s is a
  fixed point φ_{k−1} or a limit ω_{j_{k−1}}. So X_{j_k} is trivial, and ℙ_{j_k} = 𝕃_s is ℵ_{j_k+1}-c.c. by 4.1(c)
  (𝕃_s is ℵ_{s+2}-c.c. also at a fixed point s, since ℙ_s has dense size ≤ s^{|s|} = s⁺ and F_s is ℵ_{s+2}-c.c.).
  So Lemma 10.2's bound gives ground tops at every non-fixed coordinate, as before.
- *Fixed-point coordinates.* Only at the singleton layers {x} does the bound fail (Lemma 10.6), and there the tops
  stay names.

**Theorem 10.7 (SCP at every fixed point of countable cofinality, after a level iteration) [PROVED modulo [LIT-IT]
and the arguments of [COF] 13.12 and 13.16 (N1)–(N6), which are refereed there (R8, R10)].** Let η be a fixed point
with cf η = ω, and s_0 < η such that (s_0, η) contains no weakly inaccessible. (Over L⁻ the second condition is
automatic.) Let J = (s_0, η), which now contains the fixed points φ_k, and let ℙ be a full-support level iteration on
J over V ⊨ GCH, as in Setting 4.0 with δ := η. Then V[G] satisfies the conclusion of [COF] Lemma 13.16, i.e. of
Lemma 13.3 for this J and η.

*Proof.* Theorem 10.3's proof, with these changes.
- *(N7) Long layer decision.* Lemma 10.2's ω-fusion becomes [COF] Lemma 13.12's fusion along 13.14's segments, which
  have order type θ > ω. Step k extends the remainder after ℙ_{j_k} and adds one end-block at every changed
  C-component, so the tops increase strictly. At a limit step λ:
  - segments < λ are literally fixed (changed only at steps ≤ their index);
  - every coordinate i ≥ φ_λ has changed at all steps < λ. Its C-component gets 13.12's canonical rule (union, top
    sup, ladder of the earlier tops). Its X- and E-components get Σ^X_i's and Σ^E_i's limit moves (II also answers
    after every step). This is legitimate since λ ≤ φ_λ ≤ i ≤ ω_i (Lemma 4.2(iii)(2)).

  13.12 needs the remainder to decide a set of size ≤ ℵ_{j_k}. It states "ω_{j_k+1}-strategically closed", but its
  proof plays only ℵ_{j_k} moves, so the (ω_{j_k}+1)-strategic closure of 4.1(a) suffices. At a non-singleton layer
  the raise to ground tops is done at the layer's own step (Lemma 10.2's bound). Later steps do not touch it.
  *Play lengths (corrected after R2).* Treat each layer decision as a separate Σ-play at coordinate i.
  - Within one stage, coordinate i changes only at sub-steps k ≤ m(i). So that play has length
    ≤ m(i) + 1 ≤ i + 1 ≤ ω_i + 1, and II's limit moves inside it are legitimate.
  - Its final condition is a single move of I in the main play at i.
  - The main fusion changes coordinate i at stages < ω_i only, so the main play has length ≤ ω_i + 1, as Lemma
    4.2(iii)(2) needs.

  (An earlier count "c_i·ω_i + 1 = ω_i + 1" needed c_i < ω_i. R2 notes that this fails at a fixed point x with
  m(x) = x, where c_x ≥ x + 1. Below φ_{ω1}, m(x) < x always, so Corollaries 10.8–10.9 were not affected.) The ω-fusions
  of Lemma 10.2 inside Theorems 4.3 and 10.3 are handled the same way, as sub-plays of length ≤ ω + 1.
- *Tops at fixed-point coordinates: [COF] 13.16 (N1)–(N4), (N6) verbatim.* At x ∈ F ∩ J:
  - the tops top_ζ(x) are ℙ_x ∗ X_x-names in M_{ζ+1}. The relations between them are forced outright. The
    relations involving a case-2 witness τ_a(x) are forced by r_{ζ+1}↾(ℙ_x ∗ X_x), as in the corrected (†) of
    Theorem 10.3;
  - the limit rule is stated for names (N2);
  - g(x) and g_ζ(x) are names (N3), which is enough for (e);
  - the capture default is placed above the name top γ̇_x (N4);
  - top(r*(x)) = χ(x) via M′ ∩ V = M (N6).

  In steps 1 and 4 the common top T := sup_𝒜 T is formed only at the non-fixed coordinates (Fact 9.1.1 / 4.3). At x
  the 𝕃_b-mixture of the name tops T_a(x) is used instead.
- *Witnesses at x.* τ(x) is made a ℙ_x-name by the singleton layer {x}: extend the remainder after ℙ_x, which includes
  X_x. It is then a ℙ_x ∗ X_x-name, as a ladder point at x must be.
- *Small parts at fixed-point blocks.* For the stages of B_x = [x, x⁺), 𝕃_x = ℙ_{x+1} is ℵ_{x+2}-c.c. (as above), so
  its maximal antichains have size ≤ ℵ_{x+1} and lie in the models of B_x, which contain ω_{x+1}. **[COF] 13.13 (a
  dense subset of size ℵ_{x+1} for the small part) is not needed in 𝔻4.** The antichain method replaces it.
- *(N5) Fixed points in the models.* Put [COF] 13.8(c)'s design st into M_0. Then every x ∈ F ∩ J lies in
  M_{ω_{st(x)}} with ω_{st(x)} < x, and (W6) applies at x, as in [COF] 13.16 (N5). This is a statement about the
  models alone.

Nothing else in Theorem 10.3's proof refers to the layer structure. ∎

**Corollary 10.8 (𝔻4 at the fixed points of countable cofinality) [PROVED modulo LIT-ρ, LIT-LHR, [E, Lemma 8.2],
[LIT-IT], and [COF] 13.2, 13.7, 13.8(c), 13.11 (PROVED and refereed there)].** In 𝔻4 over L⁻, let η be a fixed point of
countable cofinality, and put s_0 := 0 (any s_0 < η with no weakly inaccessible in (s_0, η) would do; over L⁻ there
is none). Then the conclusion of Corollary 10.4 holds at η.

*Proof.* W_η = V[G] with V the model after the levels ω_{i+1}, i ≤ s_0, and G generic for the levels on J = (s_0, η).
Run [COF] Theorem 13.17's proof over W_η, with 13.16 → Theorem 10.7, (N0)'s model facts → 10.1(b)–(d) (their proofs
hold for this J: the cardinal arithmetic at each fixed-point coordinate x uses that x is singular, which holds over
L⁻), and LIT-LHR in W_η. Rows (13.7, 13.8(c)), (A′) (13.2) and Raise (13.11) concern P^η over the ground and are
unchanged. Survival to W_η⁺ as in Corollary 5.2. ∎

**Corollary 10.9 (set forcing over L below φ_{ω1}) [PROVED modulo the same, without [LIT-CF]].** Let φ_{ω1} be the
ω1-th fixed point, the least fixed point of uncountable cofinality. Then Corollary 5.4 holds with φ_{ω1} in place of
φ_0, with (iii) at every singular η < φ_{ω1} and (iv) read with [COF] 13.4's or 13.17's rows at fixed points. So,
relative to the reply layer, **no cardinal ≤ φ_{ω1} is a witness for ℵ1**.

*Proof.* Every fixed point below φ_{ω1} has countable cofinality, so Corollaries 5.2 and 10.8 cover every singular
η < φ_{ω1}. φ_{ω1} is below the least inaccessible of L. The cardinal arithmetic at φ_{ω1} is Corollary 5.4's
argument with two changes:
- cf φ_{ω1} = ω1 is preserved: no ω-sequences are added, and ω1 is the least uncountable regular.
- 2^{φ_{ω1}} = φ_{ω1}^{ω1}. The only pieces that add ω1-sequences are F_{ℵ1} = A(ℵ1), of dense size ℵ2. Every Q(σ)
  is σ⁺-strategically closed (so 𝒬 is ℵ2-strategically closed), and every later level is (ω1+1)-strategically closed
  (2.3, Scheduling; R2 wording fix). So nice names over a dense set of
  size ℵ2 give φ_{ω1}⁺ in the final model.

  In detail: the tail after A(ℵ1) adds no ω1-sequences over L[𝒬][A(ℵ1)], and 𝒬 adds none over L. So every
  ω1-sequence from φ_{ω1} has a nice A(ℵ1)-name over L[𝒬], and there are ((φ_{ω1}^{ω1})^L)^{ℵ2} = φ_{ω1}⁺ of them.

Regularity of φ_{ω1}⁺ is Corollary 5.4's argument verbatim: κ′ ≠ φ_{ω1} because cf φ_{ω1} = ω1 is preserved, so
κ′ < φ_{ω1}, and the pieces at cardinals ≤ some π ∈ (κ′, φ_{ω1}) have dense size ≤ π⁺ < φ_{ω1}⁺. ∎

**Remark 10.10 (what is left at fixed points).**
- *Uncountable cofinality* (φ_{ω1}, …; always limits of fixed points). By [COF] 13.8(a) there is no window design, so
  [COF]'s rows do not exist there. The capture side of Theorem 10.7 does not use cf η = ω except through the design
  in (N5). It should go through with a layer structure of type ≥ ω1 (13.12 allows any θ) [SKETCH]. So at these η the
  rows are the open point, not the design. **Now done in §12** (Lemma 12.1, Theorems 12.3–12.4): the SKETCH is replaced by PROVED items, refereed R3 (§13).
- Over L⁻ there are no inaccessibles, so [COF] 13.8(b) (limits of weakly inaccessibles) does not arise.

## 11. Referee record, phase 3 (R2)

Blind referee R2 (Claude Opus 5.5, read-only, no web, nothing run). It was launched 15:11 CET on §§9–10 and returned
about 15:26. **Verdict: no FAILS. Every PROVED label stands after the small fixes below, all applied.**

| item | verdict | fix applied |
|---|---|---|
| 9.0 usage audit | HOLDS WITH FIX (wording) | "SCP_ω with base 1: no (d)/(e) on B_pre; level-0 colours in B_1 as in [COF] 10.6" |
| Thm 9.1, "limit m excluded", Cor 9.2 | HOLDS | — |
| Lemma 9.3 | HOLDS | citation: the placement is [GUESS] 8.15(d), not 8.10(ii) |
| Lemma 10.1 | HOLDS | — |
| Lemma 10.2 | HOLDS WITH FIX | step k "decide": after 10.1(a), apply 4.2(iv) in V^{𝔹_k} to the remainder with I = L_k, so that the tops β̇_i are 𝔹_k-names |
| Thm 10.3 | HOLDS WITH FIX | (†) on case-2 branches is forced by r_{ζ+1}↾(ℙ_i ∗ X_i), not outright; (W6) at i = j_0 via ω_{j_0} ⊆ M_0 |
| Cor 10.4 | HOLDS | state □_η in W_η (survives as in Cor 4.4) |
| Cor 10.5 | HOLDS | — |
| Lemma 10.6 | HOLDS WITH FIX | the other limits α ∉ acc(C_τ) all have cf ω and get fixed ω-ladders; "x singular" |
| Thm 10.7 | HOLDS WITH FIX | play length: each layer decision is a separate Σ-play of length ≤ m(i) + 1 ≤ ω_i + 1, one I-move of the main play. The old count c_i·ω_i failed at a fixed point x with m(x) = x; below φ_{ω1} it was unaffected |
| Cor 10.8 | HOLDS | — |
| Cor 10.9 | HOLDS WITH FIX (wording) | later levels are (ω1+1)-strategically closed, not ℵ2-strategically closed |

Also recorded (15:16–15:18, p1175audit items 3, 4, 7):
- 2.2 / 2.3: X_{η⁺} = P^η × R^η at non-fixed η;
- LH^free(η) replaces LH^rep(η) in Theorem 5.3;
- the Cor 5.2 addendum;
- Remark 4.3(5) (no B_pre captures).

These are restatements. The proof of 5.3 is unchanged, apart from the survival step through R^η ([G] Lemma 5.2) and
[COF] 2.1 for every cofinality. They were not sent to R2.

## 12. Phase 4, O5 capture side: fixed points of uncountable cofinality

*Written 1 Jan 2027 from 15:30 CET (times from `date`). Task: TOWER 10.10 (SKETCH). Prove the capture at fixed points
η of uncountable cofinality in 𝔻4, or find the obstruction, so that a row design from [COF] phase 4 can plug in. The
row design is not attempted here.*

**12.0 Where cf η = ω entered.** Theorem 10.7 / Cor 10.8 follow [COF] 13.16–13.17. These fix the window design of
13.8(c), which exists only for cf η = ω (13.8(a)). Going through every use of that design:
- *(N5) fixed points in the models:* uses only st: F ∩ J → {s_0} ∪ J, st(x) < x, with |{x : st(x) ≤ n < x}| ≤ |n| + ℵ0.
- *Raise, Lemma 13.11's positions:* use only st and injections e_a of {x : st(x) = a} into |a| + ℵ0.
- *Rows, Theorem 13.7:* use the injections π_b, (D1) copy and (D2) alignment.
- *(A′), Lemma 13.2:* is defined from the windows X_b(v) of the design.

The first two are the capture side, and they need only st's counting property. The last two are the rows side. The
proof of 13.8(a) refutes (D2) alone, so it says nothing about st. Nothing else in Theorem 10.7 or in the χ(H)-part of
13.17 mentions cf η (checked in 12.3 and 12.4 below).

**Lemma 12.1 (window starts at any cofinality) [PROVED].** Let a < y, y ∈ F, and suppose (a, y] contains no weakly
inaccessible cardinal. Then there is st: F ∩ (a, y] → [a, y) with st(x) < x such that for every j ∈ [a, y)
N(j) := |{x ∈ F ∩ (a, y] : st(x) ≤ j < x}| ≤ |j| + ℵ0.
No assumption on cf y is made.

*Proof.* This is the Claim in [COF] 13.8(c), whose proof never uses cf y = ω. It is written out here so that this can
be checked. The induction is on y, for all a < y at once.
- *Case 1: F ∩ (a, y) is bounded in y.*
  - If it is empty, put st(y) = a. Then N(j) ≤ 1.
  - Otherwise y⁻ := sup(F ∩ (a, y)) lies in F (F is closed) and in (a, y). Apply the induction hypothesis to (a, y⁻]
    and put st(y) = y⁻.
  - For j ∈ [a, y⁻), y is not counted, and the count is the inductive one. For j ∈ [y⁻, y), only y is counted.
- *Case 2: F ∩ (a, y) is unbounded in y.*
  - Then y is a limit cardinal, and it is singular, since (a, y] contains no weakly inaccessible. Let μ = cf y < y.
    μ may be uncountable.
  - F ∩ (max(a, μ), y) is club in y. So there is a strictly increasing, continuous, cofinal c: μ → F ∩ (max(a, μ), y):
    take any cofinal μ-sequence in it, and close off at limits, using that F is closed.
  - Apply the induction hypothesis to (a, c(0)] and to each (c(β), c(β+1)] (β < μ). Put st(c(λ)) = c(0) for limit
    λ < μ, and st(y) = a.
  - Since c is continuous and cofinal, these pieces partition F ∩ (a, y]: (a, c(0)], the (c(β), c(β+1)], the c(λ)
    with λ limit, and y. Each st(x) lies in [a, x).
  - *Count, j ∈ [a, c(0)).* The points with st(x) ≤ j < x are in (a, c(0)] (inductive count ≤ |j| + ℵ0) or are y.
    Every other point has st ≥ c(0) > j.
  - *Count, j ∈ [c(β), c(β+1)).* The points counted are:
    - those of (c(β), c(β+1)], inductive count ≤ |j| + ℵ0;
    - the c(λ) with β < λ < μ limit, at most μ many;
    - y.

    Points of (c(β′), c(β′+1)] with β′ > β have st ≥ c(β′) > j. Points ≤ c(β) are ≤ j. Since μ < c(0) ≤ j,
    N(j) ≤ |j| + ℵ0 + μ + 1 = |j| + ℵ0.
  - The intervals [a, c(0)) and [c(β), c(β+1)) (β < μ) cover [a, y), since c is continuous and cofinal; a j = c(λ)
    with λ limit lies in [c(λ), c(λ+1)). ∎

Over L⁻ there is no weakly inaccessible. So for every η ∈ F and s_0 = 0, Lemma 12.1 gives st on F ∩ (0, η]. Restrict
it to F ∩ J, J = [1, η).

**Corollary 12.2 (positions at any cofinality) [PROVED].** Let η ∈ F, s_0 < η with no weakly inaccessible in
(s_0, η], J = (s_0, η), and st as in Lemma 12.1 (with a = s_0, y = η). Then [COF] 13.11's positions exist:
- pos(i) = ω·Γ(0, i) for non-fixed i ∈ J;
- pos(x) = ω·Γ(1, ι(x)) for x ∈ F ∩ J, with ι(x) = Γ(st(x), e_{st(x)}(x)), where e_a injects {x : st(x) = a} into
  |a| + ℵ0.

So Raise (13.11) holds at every level of J.

*Proof.* {x : st(x) = a} ⊆ {x : st(x) ≤ a < x}, which has size ≤ |a| + ℵ0 by 12.1. This gives e_a. The rest of 13.11's
last paragraph is verbatim:
- pos(i) + 2 < ω_i, since ω_i is an uncountable cardinal > i;
- ι(x) < x, since st(x) < x and x is an uncountable cardinal. So pos(x) + 2 < x = ω_x;
- pos is injective.

13.11 itself is stated for any η ∈ F. Its δ′ is the least limit ≥ sup(pos + 2), which is ≤ η, and it equals η here. ∎

**Theorem 12.3 (SCP at every fixed point below the least weakly inaccessible, after a level iteration) [PROVED modulo
[LIT-IT] and the arguments of [COF] 13.12 and 13.16 (N1)–(N6), refereed there (R8, R10); our adaptation in Theorem
10.7 was refereed by R2].** Let η ∈ F be of any cofinality, and s_0 < η with no weakly inaccessible in (s_0, η]. Over L⁻
take s_0 = 0. Let J = (s_0, η), and ℙ a full-support level iteration on J over V ⊨ GCH (Setting 4.0 with δ := η).
Then V[G] satisfies the conclusion of [COF] Lemma 13.16, i.e. of Lemma 13.3 for this J and η, with st from Lemma 12.1.

*Proof.* Theorem 10.7's proof, with Lemma 12.1's st in (N5) in place of 13.8(c)'s design, which is used nowhere
else in it (12.0). The points where the cofinality of η could matter:
- *Layers.* Use [COF] 13.14's segments S_k (k < θ, φ_θ = η), singleton {φ_k} at limit k. So cf θ = cf η, and θ > ω.
  - Lemma 13.12 (long layer decision) is stated for any θ. At a limit step λ < θ with cf λ > ω, the canonical rule
    gives the top sup_{k<λ} γ_k(i) < ω_{i+1} (cf λ ≤ |λ| ≤ ℵ_i, since i ≥ φ_λ ≥ λ) and the ladder {γ_k(i) : k < λ},
    of order type λ. Q_i has no bound on order types ([F] Def 6.0).
  - The X- and E-components get Σ's limit moves, with the play lengths of Theorem 10.7 (corrected after R2): each
    layer decision is a separate Σ-play at i of length ≤ m(i) + 1 ≤ ω_i + 1.
  - The fixed points in J are exactly the φ_k (k < θ limit), as in 13.16's setting. A segment [j, ω_j] with j non-fixed
    contains no fixed point x, since x = ω_x ≤ ω_j would give x ≤ j.
- *Coordinates x ∈ F ∩ J of uncountable cofinality* (present once η > φ_{ω1}). Theorem 10.7 already allows them:
  - Lemma 10.6's antichain has size x^{cf x} = x⁺ for any cofinality, so the tops at x are names ((N1)–(N4));
  - 𝕃_x is ℵ_{x+2}-c.c., since ℙ_x has dense size ≤ x^{|x|} = x⁺ by Lemma 2.1(b) and GCH;
  - cf χ(x) = cf x, since the tops strictly increase along the stages < x = ω_x ((N6)).
- *(N5).* S_n := {x ∈ F ∩ J : st(x) ≤ n < x} has size ≤ |n| + ℵ0 ≤ ℵ_{n+1} by Lemma 12.1. st ∈ M_0 as a parameter, so
  S_n ∈ M_{ω_n}. Since ω_{n+1} ⊆ M_{ω_n}, S_n ⊆ M_{ω_n}. And {x : st(x) = s_0} ⊆ M_0, since it has size
  ≤ |s_0| + ℵ0 ≤ ℵ_{j_0} and ω_{j_0} ⊆ M_0.
  - So every x ∈ F ∩ J lies in M_{ω_{st(x)}} (or M_0), with ω_{st(x)} < x = ω_x. (W6) then applies at x verbatim.
- *The main fusion* has stages ζ < η, in blocks B_pre and B_n = [ω_n, ω_{n+1}) (n ∈ J).
  - Limit stages λ < η of uncountable cofinality occur already for non-fixed δ of uncountable cofinality
    (Theorem 4.3 allows any δ; e.g. ℵ_{ω1}). They are handled by Lemma 4.2(iii), as there.
  - At the end, coordinate i changes only at stages < ω_i < η. So q* is the coordinatewise eventual value, by option
    (1) of Lemma 4.2(iii); no limit rule at η is needed.
  - M′ = ⋃_{ν<η} M′_ν is as in Theorem 4.3 for δ of uncountable cofinality.
- *Small parts, antichains, the Fact, mixing, genericity, (a)–(e)* are as in Theorems 10.3 and 10.7. None of them
  mentions cf η. ∎

**Theorem 12.4 (Theorem D for H at every fixed point below the least weakly inaccessible, in 𝔻4) [PROVED modulo
LIT-ρ, LIT-LHR, [LIT-IT], and [COF] 6.3–6.6, 13.11, 13.12, 13.16 as cited].** Let η ∈ F, of any cofinality, with no
weakly inaccessible in (s_0, η]; in 𝔻4 over L⁻ this is every η ∈ F. Let J = (s_0, η) and H = H^{(J,η)} in W_η[P^η],
with s_0 = 0 in 𝔻4:
- u < v are adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every i ∈ J with i ≥ lev*(u, v);
- h_v = ⟨ht_i(v) : i ∈ J⟩ comes from P^η's □_η-sequence;
- C⃗^{(i)} comes from the level at ω_{i+1}.

Then:
- (a) W_η[P^η] ⊨ χ(H) > η, and no condition of P^η forces a proper colouring ċ: η⁺ → η of H.
- (b) The same holds for every graph H′ on η⁺ in W_η[P^η] whose edge set contains that of H. In particular it holds
  for H^{(J′,η)} with any J′ ⊆ J, since fewer constraints give more edges.
- (c) (a) and (b) survive to W_η⁺, by Cor 5.2's play-decision argument: C(η⁺) ∗ A(η⁺) is η⁺-strategically closed.

*Proof.*
- (a) is [COF] 13.17's derivation of χ(H) > η, i.e. Theorem 6.6 with the replacements in 13.4 and 13.17, run over
  W_η. The replacements:
  - SCP → Theorem 12.3;
  - Raise → 13.11 with Corollary 12.2's positions;
  - the model facts → Lemma 10.1(b)–(d) for this J;
  - LIT-LHR in W_η;
  - □_η in W_η[P^η] (from L⁻, surviving as in Cor 4.4).

  This derivation does not use the rows (13.7) or (A′) (13.2); those enter only afterwards, to pass from H to N_η.
  It also does not use cf η: 13.17's proof lists every level-dependent point, and each holds at every level n ∈ J:
  - Lemma 6.3 at level n;
  - tp(C_λ ∩ y*_n) < ω_{n+1};
  - ĝ(i) < ω_{i+1};
  - Lemma 5.4 with m = n;
  - "ν < ω_i iff bl(ν) < i";
  - the staircase and diagonal ladders have order type ≤ η (allowed in P^η at any cofinality);
  - the colour tasks (0, n, k) with n the least index such that k < ω_n (never a limit);
  - the heights step via (N5), 13.11 and 6.5(c).

  The staircase has length η. Lemma 6.5's top α has cf α = cf η, and its ladder has order type η. Both are
  unchanged from the non-fixed case ℵ_{ω1} ([COF] Theorem 6.6, main case cf > ω).
- (b) A proper colouring of H′ is a proper colouring of H.
- (c) is Cor 5.2's argument verbatim. ∎

**Corollary 12.5 (the plug-in interface for O5) [PROVED from 12.4 and [COF] 1.1, 1.3, 13.4].** Let η ∈ F with
cf η > ω, in 𝔻4 over L⁻. Suppose a row design supplies, in W_η[P^η], a graph H′ ⊇ H^{(J,η)} on η⁺ (e.g. H^{(J′,η)},
J′ ⊆ J) and a map Φ: η⁺ → ω^η with Φ(u) ≠ Φ(v) and |agree(Φ(u), Φ(v))| < η for every edge {u, v} of H′. Then:
- (i) χ(N_η) = η⁺ in W_η[P^η], in W_η (P^η adds no η-sequences) and in W_η⁺;
- (ii) (K) fails at η in W_η ([COF] Theorem 1.1; η is a singular strong limit by GCH);
- (iii) Row wins the label layer of 𝔊_η in W_η[P^η], in the sense of [COF] Cor 1.3: by (i), CI_η (from □_η) and
  GCH. (R3 fix: no 6.8(b) hypothesis is needed for this. [COF] 6.8(b), i.e. targets and the commitments (W), matters
  only for 𝔊^{T,W}, the upper layers.)

So at fixed points of uncountable cofinality the label layer of 𝔻4 reduces exactly to the **rows**: a map Φ on some
H′ ⊇ H^{(J,η)} with agreement < η. The capture side asks nothing more of the design than Lemma 12.1's st, which exists
at every cofinality.

*Proof.* (i) χ(N_η) ≥ χ(H′) > η by 12.4(b), since Φ is a homomorphism into N_η. Also χ(N_η) ≤ 2^η = η⁺ by GCH.
Transfer to W_η and to W_η⁺ is as in 13.4 and Cor 5.2. (ii) and (iii) are as in [COF] 13.4. ∎

**Remark 12.6 (what a row design at cf η > ω may and may not assume).**
- *May assume:*
  - the SCP of Theorem 12.3 (captures at every level n ∈ J, fixed points included, with name tops at fixed-point
    coordinates);
  - χ(H^{(J′,η)}) > η for every J′ ⊆ J, e.g. J′ = a club C ⊆ F ∩ η of order type cf η, or J′ = the non-fixed
    coordinates;
  - □_η, LIT-LHR at every i ∈ J, and st with Lemma 12.1's counting.
- *Must supply:* a map Φ on some H′ ⊇ H^{(J,η)}, or for a subgraph of H a new Theorem D. If the design needs a graph
  with fewer edges than H^{(J,η)} (stronger adjacency, e.g. agreement demanded also below lev*), then 12.4 does not
  apply as stated. It would then have to be rerun for that graph, with the same SCP.
- *The obstruction of [COF] 13.8(a)* concerns (D2) (alignment U(l) < η), i.e. the agreement bound of 13.7. It does
  not touch the capture side.

**12.7 The rows arrived: [COF] §14 (hybrid designs), plugged into 𝔻4.** [COF] phase 4 (COF.md §14, 15:32 CET, referee
refereed R11 at 15:47 with no error) found rows at cf η = θ > ω:
- *hybrid designs* (Def 14.1): windows inside the intervals of a club c ⊆ F of type θ, and *full* [F]-blocks
  pred_b(v) at the limit points Z = {c_ν : ν < θ limit};
- Theorem 14.2 (rows from a hybrid design);
- Lemma 14.3 (existence, for s_0 ∈ [θ, η) with no weakly inaccessible in (s_0, η));
- Theorem 14.4 (Theorem D, ¬(K), label layer in its segment model).

Its capture item 4 is our Theorem 12.3, with its own st on F ∖ Z and Z ⊆ M_0. Either st works, since the models need
only every fixed point in some M_ν with ν < x.

**Corollary 12.7 (the label layer at fixed points of uncountable cofinality, in 𝔻4) [PROVED modulo LIT-ρ, LIT-LHR,
[E, Lemma 8.2], [LIT-IT], and [COF] Def 14.1, Thm 14.2, Lemma 14.3 and 14.4 item 2 (PROVED there, refereed R11: no error;
its 8 fixes do not change what is used here, see 12.9)].** In 𝔻4 over L⁻, let η ∈ F with θ = cf η > ω, and s_0 ∈ [θ, η). Put J = (s_0, η), and let W_η = V[G], where
V is the model after the levels ω_{i+1}, i ≤ s_0, and G is generic for the level iteration on J. Then:
- W_η[P^η] ⊨ χ(N_η) = η⁺, and Row wins the label layer of 𝔊_η there;
- W_η ⊨ ¬(K) at η;
- all of this survives to W_η⁺.

*Proof.* Run [COF] 14.4's proof over W_η, with these replacements:
- *Item 1 (model).* Lemma 10.1(b)–(d) and Lemma 2.4 (GCH and cardinals in 𝔻4) replace (N0) and 13.15.
- *Item 2 ((A′)).* Verbatim in W_η[P^η]. It uses:
  - for windowed blocks, only st(b) < b and LIT-LHR, as Lemma 13.2;
  - for full blocks z ∈ Z, that z ∈ J is a coordinate, whose C⃗^{(z)} is added by the level at ω_{z+1}, and that
    G^{(z)}↾(ζ + 1) is countably chromatic (LIT-LHR in W_η). P^η adds no ω-colourings to destroy and none are needed.
- *Item 3 (rows).* [COF] Theorem 14.2 with Lemma 14.3's design, in W_η[P^η], built from P^η's **generic** □_η (R3 fix):
  (A′) and the heights h_v refer to that sequence's ρ. The rows are a ZFC construction from it and the design. L⁻'s □_η (surviving to W_η, as in Cor 4.4) serves only for CI_η.
- *Item 4 (SCP).* Theorem 12.3 with this s_0. (R3: the base is moot for χ(H). Every constraint of H^{((s_0,η),η)} is one of H^{((0,η),η)}, so the former has more edges in the same W_η[P^η], and 12.4(b) at s_0 = 0 already gives χ > η.)
- *Item 5 (Raise).* 13.11 with Corollary 12.2's positions (or 14.4's).
- *Item 6.* Theorem 12.4 (staircase, diagonal ladder, Theorem 6.6). It gives χ(H^{(J,η)}) > η in W_η[P^η].
- *Item 7.* Corollary 12.5 with H′ = H and Φ from item 3. 14.3's agreement bound ℵ_{c_{ν+1}+1} (l ∈ I_ν) is < η,
  which gives χ(N_η) = η⁺ and ¬(K).
  - For the label layer: [COF] Corollary 1.3, with CI_η from □_η in W_η[P^η] (which needs χ(N_η) = η⁺ from above),
    as in [COF] 13.4 and 14.4 item 7.

Survival to W_η⁺: Cor 5.2's play argument, since C(η⁺) ∗ A(η⁺) is η⁺-strategically closed. ([COF] needs Lemma 14.5
because in its segment model the C-adder Q_η on ω_{η+1} (the singleton segment {η}) is only ω_{η+1}-strategically closed (R3 wording fix). In 𝔻4, C(η⁺) ∗ A(η⁺)
plays that role, and Cor 5.2 already handles it.) ∎

**Corollary 12.8 (the label layer at every singular, in 𝔻4 over L⁻) [PROVED modulo the same, and Cors 5.2, 10.4,
10.8].** In 𝔻4 over L⁻, at every singular η:
- W_η[X_{η⁺}] ⊨ χ(N_η) = η⁺, and the label layer holds there;
- ¬(K) holds at η in W_η.

This is Cor 5.2 at non-fixed points (through R^η by its addendum), Cor 10.4 and 10.8 at fixed points of cofinality
ω, and Cor 12.7 at fixed points of uncountable cofinality. The split is exhaustive over L⁻. Here "label layer"
is meant in [COF] Cor 1.3's sense (R3 wording fix). **So in 𝔻4 the whole label layer is done, and Theorem 5.3's open
hypotheses are now the upper layers of 𝔊^{T,W}:**
- the 𝔖^{0,T} layer and the reply layer at every singular;
- at non-fixed points the 𝔖^{0,T} layer is PROVED (GUESS 8.6, FREE F.4/F.7), and (W) is GUESS 8.9(a);
- at fixed points, the upper layers also need [COF] 6.8(b)-type targets and commitments (W) for the windowed rows
  (12.10 / 13.7) and for the hybrid rows (14.2). Neither is written; R3 notes that full-block covering via Inc is
  plausible. **Now written in §14** (Prop 14.2, Cor 14.3–14.4).

**Remark 12.9 ([COF] R11's fixes against Cor 12.7–12.8; added 15:52).** R11 (COF §9) found no error in COF §14. Its
eight fixes were checked against what Cor 12.7 uses:
1. *"Singular" fixed point* (a regular η has no hybrid design). Over L⁻ every fixed point is singular. No change.
2. *14.10 wording.* 14.10 is not used here.
3. *14.2: absorption of ℵ_{s_0+1} + ℵ_l.* The bound is unchanged. R11's case "l ∈ Z" does not occur for the design
   of [COF] 14.3 used in Cor 12.7, where Z consists of nonzero limits (R11 fix 4) and l is 1 or a successor. It can
   occur in a general hybrid design, and Prop 14.2 handles it with the same case split (R4).
4. *Z = {c_ν : ν a nonzero limit}.* Only (D3) |Z| ≤ θ is used. Prop 14.2 holds for every Z.
5. *The hybrid 13.8(a) remark.* Not used.
6. *14.7 (Easton supports).* Not used; 𝔻4 has its own model facts (Lemma 2.4, 10.1).
7. *14.4 item 4: the canonical rule where ω_i ≥ λ.* This matches Theorem 12.3, where coordinate i changes only at
   stages < ω_i.
8. The record itself.

The author's addition to Lemma 14.5 (P↾p λ-strategically closed) is not used, since 𝔻4 uses Cor 5.2's play
argument. So Cor 12.7–12.8 stand as written, now modulo a refereed COF §14.

## 13. Referee record, phase 4 (R3)

Blind referee R3 (Claude Opus 5.5, read-only, no web, nothing run). It was launched 15:33 CET on 12.0–12.6, and its
scope was extended by message at 15:35 to Cor 12.7–12.8. Its report arrived about 15:42. **Verdict: no item FAILS.
The central claim holds.** At cf η > ω the capture and χ(H) > η use the design only through st, and the referee found
no hidden use of cf η = ω. The only other place cf η = ω enters is (N0)'s (Sing) at η, which 𝔻4 replaces by 10.1 and
2.4.

| item | verdict | fix applied |
|---|---|---|
| 12.0 | HOLDS | st maps into {s_0} ∪ J |
| Lemma 12.1 | HOLDS | — (every step checked; Case 2 at y = η is the new point) |
| Cor 12.2 | HOLDS | — |
| Thm 12.3 | HOLDS | — (layer limits of cf > ω, fixed-point coordinates of cf > ω and fusion limits of cf ω1 all occur already at cf ω; the end is coordinatewise constant) |
| Thm 12.4 | HOLDS | — (no use of (D1), (D2), (A′) or cf η in the χ(H) part) |
| Cor 12.5 | HOLDS WITH FIX (wording) | (iii): the label layer in Cor 1.3's sense needs only χ(N_η) > η and CI_η; the 6.8(b) hypothesis was removed |
| Remark 12.6 | no false statement | — |
| Cor 12.7 | HOLDS WITH FIX | item 3: Φ from P^η's generic □_η, with L⁻'s □_η only for CI_η; item 7: the unsupported clause "6.8's targets read from the same rows" deleted (already replaced before the report); base remark added; parenthetical on [COF]'s Q_η corrected |
| Cor 12.8 | HOLDS WITH FIX (wording) | "label layer" in Cor 1.3's sense; the upper layers at fixed points also need 6.8(b)-type targets and (W) for the windowed and hybrid rows, which are not written |

## 14. Phase 5: targets and commitments (W) for the rows at fixed points

*Written 1 Jan 2027 from 15:44 CET (times from `date`). Task: the [COF] 6.8-type targets and commitments (W) for the
windowed rows (fixed points of cofinality ω: [COF] 12.10 and 13.7) and for the hybrid rows ([COF] 14.2, cofinality
> ω). With these, the rows at fixed points never make a faulty move in 𝔊^{T,W}_η. The model is [U] Prop 9.1 and
[GUESS] Lemma 8.9(a). Numbering from here on is stable: later material is added, not renumbered.*

**14.0 Setting.**
- M ⊨ ZFC + GCH. η ∈ F is a fixed point of any cofinality, λ = η⁺, and □_η holds in M with walk functions ρ and ρ̄
  ([F] §2, LIT-ρ).
- 𝔇 is a hybrid design for η with base s_0 ([COF] Def 14.1): blocks P_pre and P_b (b ∈ B = (s_0, η)), full blocks
  Z, window starts st(b) for b ∈ B ∖ Z, and copy maps π_b, satisfying (D1)–(D3).
  - A window design ([COF] 13.6, which includes 12.7 and 13.8(c)) is the case Z = ∅.
  - X_b(v) and h′_v(b) are as in [COF] 14.1: windows for b ∉ Z, and pred_b(v) with ht_b(v) for b ∈ Z.
  - ξ^{v,b}_ζ is the ζ-th element of X_b(v).
  - U′(l) := U(l) if l > s_0, and U′(l) := s_0 if l ≤ s_0.
- H is a graph on λ satisfying (A′) for 𝔇.
- Φ: λ → ω^η is the map of [COF] Theorem 14.2 (= 13.7 = 12.10 when Z = ∅), built from ρ, ρ̄, 𝔇 and fixed proper
  colourings d^b_ζ of the graphs H′_b↾{w : h′_w(b) ≤ ζ}.
- ψ_a: a → η (a < λ) are the injections of [E, Lemma 8.2] for □_η. This lemma is cofinality-free ([COF] Cor 1.3):
  for b < a, Δ_{ba} := {c < b : ψ_a(c) ≠ ψ_b(c)} ⊆ Δ′(b, ρ(b, a)), where Δ′(b, r) := {c < b : ρ(c, b) ≤ r}. Also
  |Δ′(b, r)| ≤ |r| + ℵ0 by LIT-ρ (a).
- The **H-realisation rows** are z_a(c, ξ) = ⟨Φ(a)(ψ_a(c)), Φ(a)(ξ)⟩ for (c, ξ) ∈ D_a = a × η (a ≥ 1), and z_0 = ∅.
  The H-targets are T^H_a = {b < a : {b, a} ∈ H}.
- For r̄ < η, l(r̄) is the least i ≥ 1 with r̄ < ω_i. Inc(u, r̄) := {ξ < u : ρ̄(ξ, u) ≤ r̄}, which has size
  ≤ |r̄| + ℵ0 by LIT-ρ (a) for ρ̄.

**Lemma 14.1 (the level is read off ρ̄) [PROVED].** For u < v < λ, lev(u, v) = l(ρ̄(u, v)).

*Proof.* lev(u, v) is the least i ≥ 1 with ρ(u, v) < ω_i ([COF] §5). ρ ≤ ρ̄ (ρ̄(ξ, u) ≥ 2^{ρ(ξ,u)} ≥ ρ(ξ, u), as in
[COF] 12.8), so ρ̄(u, v) < ω_i implies ρ(u, v) < ω_i, and l(ρ̄(u, v)) ≥ lev(u, v). Conversely
ρ̄(u, v) < ω_{lev(u,v)} by [F] Lemma 4.1(iii) (valid at every ordinal level, [COF] 12.8), so
l(ρ̄(u, v)) ≤ lev(u, v). ∎

**Proposition 14.2 (agreement covering for the rows at fixed points) [PROVED modulo LIT-ρ and the case analysis of
the proof of [COF] Theorem 14.2].** For every u < λ and r̄ < η there is a set W(u, r̄) ⊆ η with the following
properties.
- It is defined from u, r̄, ρ, ρ̄ and 𝔇 alone, with no reference to Φ's values or to any v.
- |W(u, r̄)| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η, where l = l(r̄).
- agree(Φ(u), Φ(v)) ⊆ W(u, r̄) for every H-edge u < v with ρ̄(u, v) = r̄.

*Definition of W(u, r̄).* Let l = l(r̄) and I = Inc(u, r̄). Define W_b ⊆ P_b by recursion along the well-order of the
blocks. Write W_{<b} for the union of W_pre and the W_{b′} with b′ earlier than b.
- W_pre := P_pre. W_b := P_b for b < l.
- *Misaligned windowed blocks* (b ∉ Z, b ≥ l, st(b) < l): W_b := P_b.
- *Aligned windowed blocks* (b ∉ Z, st(b) ≥ l):
  W_b := {ζ < h′_u(b) : π_b(ρ̄(ξ^{u,b}_ζ, u)) ∈ W_{<b}}.
- *Full blocks* z ∈ Z with z ≥ l:
  W_z := {ζ < h′_u(z) : ξ^{u,z}_ζ ∈ I} ∪ {ζ < h′_u(z) : ξ^{u,z}_ζ ∉ I and π_z(ρ̄(ξ^{u,z}_ζ, u)) ∈ W_{<z}}.

Put W(u, r̄) := W_pre ∪ ⋃_{b∈B} W_b. The recursion makes sense because the codes lie in the domains of the π's, which
map into strictly earlier blocks:
- for b ∉ Z, ρ̄(ξ, u) ∈ [ω_{st(b)}, ω_b) for ξ ∈ X_b(u) ([COF] 12.8, last clause, for every vertex);
- for z ∈ Z, ρ̄(ξ, u) < ω_z for ξ ∈ pred_z(u) ([F] 4.1(iii) at the ordinal z).

Every ingredient depends only on u, r̄, ρ, ρ̄ and 𝔇: the blocks, st, Z, π, X_b(u), h′_u(b), I, and l.

*Covering.* Let u < v be an H-edge with ρ̄(u, v) = r̄, and put A := agree(Φ(u), Φ(v)). By Lemma 14.1 the edge has
level l. We show A ∩ P_b ⊆ W_b by induction along the blocks. This is the case analysis of [COF] 14.2's proof
(= 12.10's when Z = ∅), with "∈ A" replaced by "∈ W" on the copy targets.
- P_pre, blocks b < l, misaligned windowed blocks: W_b = P_b.
- *Aligned windowed b.* Put s_u = h′_u(b) and s_v = h′_v(b). By [COF] 12.8 (l ≤ st(b)), X_b(u) = X_b(v) ∩ u and
  u ∉ X_b(v). So s_u ≤ s_v, and ξ^{u,b}_ζ = ξ^{v,b}_ζ for ζ < s_u.
  - ζ ≥ s_v: both values are d-colours 2·d^b_ζ(·), and {u, v} ∈ H′_b with both heights ≤ ζ, so they differ.
  - s_u ≤ ζ < s_v: one value is even and the other odd.
  - ζ < s_u: with ξ = ξ^{u,b}_ζ, ρ̄(ξ, u) = ρ̄(ξ, v) =: r ([COF] 12.8). So the values are 2·Φ(u)(π_b(r)) + 1 and
    2·Φ(v)(π_b(r)) + 1. If ζ ∈ A, then π_b(r) ∈ A. π_b(r) lies in a strictly earlier block, so π_b(r) ∈ W_{<b} by the
    induction hypothesis, and ζ ∈ W_b.
- *Full z ∈ Z with z ≥ l.* ρ(u, v) < ω_l ≤ ω_z, so u <_z v. Then pred_z(u) = pred_z(v) ∩ u and u ∈ pred_z(v)
  ([COF] Lemma 5.1(ii)), so s_u := ht_z(u) < s_v := ht_z(v), and the ζ-th elements agree for ζ < s_u.
  - ζ ≥ s_v: d-colours, which differ since {u, v} ∈ H′_z (l ≤ z).
  - s_u ≤ ζ < s_v: parity.
  - ζ < s_u, ξ ∈ I: ζ ∈ W_z by the first clause.
  - ζ < s_u, ξ ∉ I: ρ̄(ξ, u) > r̄ = ρ̄(u, v), so ρ̄(ξ, u) = ρ̄(ξ, v) =: r by (2.5). The values agree iff
    π_z(r) ∈ A. By induction π_z(r) ∈ W_{<z}, so ζ ∈ W_z by the second clause.

*Size.* Let W_0 ⊆ W := W(u, r̄) be the union of:
- W_pre, the blocks b < l, and the misaligned windowed blocks;
- the first clauses {ζ : ξ^{u,z}_ζ ∈ I} of the full blocks z ≥ l.

Then |W_0| ≤ ℵ_{s_0+1} + ℵ_l + ℵ_{U′(l)+1} + |Z|·(|r̄| + ℵ0):
- the blocks b < l have total size ≤ |l|·ℵ_l = ℵ_l, since l is 1 or a successor;
- the misaligned windowed blocks lie in [l, U(l)] when l > s_0 (by the definition of U), and there are none when
  l ≤ s_0 (st ≥ s_0);
- each first clause has size ≤ |I|.

Also ℵ_{s_0+1} + ℵ_l ≤ ℵ_{U′(l)+1} + |Z|·ℵ_l. This is [COF] 14.2's case split (R11); R4 corrected an earlier
version that assumed Z consists of limits, which Def 14.1 does not require.
- l ≤ s_0: U′(l) = s_0 ≥ l.
- l > s_0 and l ∉ Z: block l is windowed with st(l) < l, so U(l) ≥ l > s_0.
- l ∈ Z (only possible when l > s_0, since Z ⊆ B): ℵ_{s_0+1} ≤ ℵ_l ≤ |Z|·ℵ_l.

And |r̄| + ℵ0 < ℵ_l. So |W_0| ≤ ℵ_{U′(l)+1} + |Z|·ℵ_l, and this bound is ≥ ℵ_l.

On W ∖ W_0 define f(b, ζ) := π_b(ρ̄(ξ^{u,b}_ζ, u)). It is in W_{<b} ⊆ W by the definition of W_b, in a strictly
earlier block. f is injective:
- within a block, because ζ ↦ ξ^{u,b}_ζ, ρ̄(·, u) ((2.4)) and π_b are injective;
- across blocks, by (D1).

[COF] Lemma 12.3 gives |W| ≤ ℵ0·|W_0|. This is < η, since η is a limit cardinal and U′(l), |Z|, l < η ((D2), (D3)). ∎

**Corollary 14.3 (targets and (W) for the rows at fixed points) [PROVED modulo LIT-ρ, [E, Lemma 8.2] ([COF] Cor 1.3),
and the proof of [COF] Theorem 14.2].** In the setting of 14.0, for b < λ and r, r̄ < η put
W*(b, r, r̄) := (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄) ⊆ D_b, and 𝒲_b := {W*(b, r, r̄) : r, r̄ < η}.
- **(a) Commitments; no faulty move.** 𝒲_b ⊆ [D_b]^{<η} and |𝒲_b| ≤ η. It is defined from b, ρ, ρ̄, 𝔇 and ψ_b, and
  not from any row value. Every H-edge b < a has J_ba ⊆ W*(b, ρ(b, a), ρ̄(b, a)).
  - So for any targets T_a ⊆ T^H_a, Row's moves (z_a, T_a, 𝒲_a) are never faulty in 𝔊^{T,W}_η ([U] Def 1.1),
    whatever Opponent does.
  - The same holds in every variant with [U]'s faultiness rule. [GUESS] 8.9(a) states that [O3]'s 𝔖^{υ,T,W} and
    𝔖^{υ,T,W}_{CT} are such variants; that was not re-checked here (R4).
- **(b) Windows.** Every H-edge b < a of level l has |J_ba| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η. So every targeted pair is
  dangerous.
- **(c) Targets** ([R] Remark 1.1; [COF] 6.8(a)). If χ(H) > η, every Opponent whose replies are constant within each
  row loses against (z_a, T^H_a, 𝒲_a).

*Proof.*
- (a) Let b < a be an H-edge, r = ρ(b, a), r̄ = ρ̄(b, a) and A = agree(Φ(a), Φ(b)). If (c, ξ) ∈ J_ba, then
  Φ(a)(ξ) = Φ(b)(ξ), so ξ ∈ A ⊆ W(b, r̄) by Proposition 14.2. If moreover c ∉ Δ_{ba}, then ψ_a(c) = ψ_b(c) and
  Φ(a)(ψ_a(c)) = Φ(b)(ψ_b(c)), so ψ_b(c) ∈ A ⊆ W(b, r̄). Since Δ_{ba} ⊆ Δ′(b, r), J_ba ⊆ W*(b, r, r̄).
  - Size: |Δ′(b, r)| ≤ |r| + ℵ0 < η, |ψ_b⁻¹[W(b, r̄)]| ≤ |W(b, r̄)| (ψ_b is injective), and |W(b, r̄)| < η. So
    |W*| < η.
  - There are η choices of (r, r̄).
  - So 𝒲_b is a legal commitment at step b. [U] Def 1.1 asks only for 𝒲_b ⊆ [D_b]^{<η} with |𝒲_b| ≤ η, and the
    rows are fixed in advance anyway (wording per R4).
- (b) J_ba ⊆ (Δ′(b, r) ∪ ψ_b⁻¹[A]) × A. Put K = ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l). Then |A| ≤ K by Proposition 14.2,
  |Δ′(b, r)| ≤ |r| + ℵ0 < ℵ_l ≤ K (by the absorption in 14.2's size step), and |J_ba| ≤ (ℵ_l + K)·K = K.
- (c) [R] Remark 1.1's argument. The rows are fixed, so a play against an Opponent strategy that never produces a
  match runs all λ steps.
  - Its labels and constant replies give a colouring a ↦ (k_a, r_a) ∈ η × ω1 with η colours, where r_a is the constant value of u_a.
  - χ(H) > η gives an H-edge b < a with the same colour.
  - Then b ∈ T^H_a and |J_ba| < η by (b), so (b, a) is targeted dangerous. It is a match, since the constant
    replies agree on J_ba.
  - No move is faulty by (a), so Row wins at the first match. ∎

**Corollary 14.4 (in 𝔻4: the rows at every fixed point) [PROVED modulo the same, and Cors 10.4, 10.8, 12.7 as
cited].** In 𝔻4 over L⁻, let η be a fixed point, and work in W_η[P^η] with P^η's generic □_η. Take the design:
- of [COF] 12.7 if η is not a limit of fixed points;
- of 13.8(c) if η is a limit of fixed points with cf η = ω;
- of 14.3 if cf η > ω (base s_0 ∈ [cf η, η)).

Take H = H^{(J,η)}, which satisfies (A′) for the design (Cor 10.4, 10.8 and 12.7, item 2), and its rows Φ. Then:
- (a)–(c) of Corollary 14.3 hold in W_η[P^η], with χ(H) > η by Cor 10.4, 10.8 and Theorem 12.4 / Cor 12.7.
- (a) and (b) hold in every outer model N ⊇ W_η[P^η] with the same λ, for the same rows, targets and families.
  They are statements about the sets J_ba and W*, which are computed in W_η[P^η] and do not change. A bound
  |X| < η witnessed in W_η[P^η] persists to N.
- (c) holds in every such N in which χ(H) > η (wording per R4). Two cases:
  - In W_η⁺, by Cor 5.2's play argument.
  - In W_η[P^η × R^η], if [FREE]'s work puts R^η into X_{η⁺} (2.2). R^η is < λ-closed in W_η. P^η is
    (η+1)-strategically closed (Cor 5.2 addendum), so it adds no new η-sequences, and R^η stays < λ-closed in
    W_η[P^η]. Then the play argument applies.

*Proof.* Corollary 14.3 applied in W_η[P^η]:
- GCH holds by Lemma 2.4 and □_η by P^η;
- the design is a ZFC construction in W_η[P^η] (no weakly inaccessible below η in L⁻);
- (A′) and χ(H) > η are as cited;
- [E, Lemma 8.2] is a ZFC consequence of □_η ([COF] Cor 1.3).

The persistence claims are as stated. ∎

**Remark 14.5 (level-exactness; rewritten after R4).** [GUESS] 8.9(b) gives level-exact windows for the π-rows at
non-fixed points: |J_ba| ≤ ℵ_{lev(b,a)} on H-edges and ≤ ℵ_{lev−1} on H^π-edges. At fixed points, Corollary 14.3(b)
gives only K(l) = ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η. The gap is as follows.
1. *Levels l ≤ s_0: not level-exact, genuinely.* Φ(v)↾P_pre ≡ 0 ([COF] 12.10's proof; the same in 13.7 and 14.2).
   So every edge agrees on all of P_pre, and |J_ba| ≥ ℵ_{s_0+1} > ℵ_l. No restriction of the targets to H-edges of
   such a level avoids this.
2. *Levels l > s_0: the covering is not level-exact.* If l ∉ Z, the misaligned block P_l (size ℵ_{l+1}, st(l) < l)
   is uncontrolled for every edge of level l, so K(l) ≥ ℵ_{l+1}.
   - All misaligned blocks of an edge lie in [l, U(l)], the stretch of l's own interval. So restricting the targets
     to edges whose level and blocks lie in one interval removes none of them.
   - Whether the actual agreement of these rows is ≤ ℵ_l on a large class of edges is **not decided here**.
3. *Full blocks do not cause the gap.* They contribute ≤ |Z|·|Inc| ≤ |Z|·ℵ_l to W_0, and Lemma 12.3 adds only a
   factor ℵ0. In 14.3, |Z| ≤ θ ≤ s_0, so for l > s_0 this term is ℵ_l. In 12.7 and 13.8(c), Z = ∅.
4. *Where U(l) lies.*
   - 12.7: U(l) ≤ s_{n+1} for l ∈ (s_n, s_{n+1}] ([COF] 12.10's bound ℵ_{s_{n+1}+1}).
   - 13.8(c): [COF] proves only U(l) ≤ max(e_{n+1}, σ_{m′+1}). This can exceed e_{n+1} (R4's example: σ_0 = x ∈ F,
     σ_1 = ω_{x+1}, e_{n+1} = σ_1 + 5, l = σ_1 + 1, and the limit σ_2 has st(σ_2) = σ_1 < l). It is ≤ e_{n+1} if the
     e_n are chosen in F.
   - 14.3: U(l) ≤ c_{ν+1} for l ∈ I_ν ([COF] 14.3′).
   The correct bound uses U′(l), not U(l), since U(l) = sup ∅ when l ≤ s_0.

So [O2]'s (SL^T) (level-exact windows on the targeted pairs) is not delivered at fixed points by *the rows of 14.0*.

**Scope of the gap (amended 16:01, after the COF agent's reply; checked against [FREE2] §D).** Items 1–2 concern the
rows of 14.0 as written. These are [COF] 12.10 / 13.7 / 14.2 verbatim, whose d^b_ζ colour only the aligned edges
H′_b. The gap does **not** affect the *actual windows* on the arms used by the free-coordinate arguments, which use other rows.
- *Item 1 is harmless for the targets T^π.* T^π ([GUESS] 8.9) consists of H^π-edges of levels m + 1 with m ∈ J*, the
  successors in J above j_0 = s_0 + 1. So m ≥ s_0 + 2, and P_pre has size ℵ_{s_0+1} ≤ ℵ_m. ([FREE2] D.4 targets all
  H-neighbours, but its arms (D.4(a)) are H^π-edges, so D.4's win survives the restriction to T^π; R5.)
- *Item 2 disappears for the actual windows of the (A″)-rows on H^π-edges* (not for the covering: R5). [FREE2] D.1
  takes d^b_ζ proper on H″_b↾{h′ ≤ ζ}, where H″_b = {lev* ≤ b} ⊇ H′_b, and D.3 adds the E-data at the blocks m ∈ J*.
  With these rows, the upper range of every misaligned block b separates every edge with lev* ≤ b, in particular
  every edge of level l ∈ [j_0, b]. D.2(c) leaves ≤ ℵ_m exceptional copy positions per misaligned block, and
  |Mis(l)| ≤ ℵ_m. So [FREE2] D.3(b) gives |J_{xα}| ≤ ℵ_m for every H-edge of level m + 1 (m ∈ J*) with
  |S_{xα}| ≤ ℵ_m, in particular for every H^π-edge. Hence (SL^T) holds for the targets T^π.
  - The covering W(u, r̄) and the commitments 𝒲_b stay non-level-exact. They are unchanged (14.6) and still have
    W_l = P_l, so K(l) ≥ ℵ_{l+1}. This does not matter: (SL^T) concerns |J_ba|, not the committed sets.
  - *cf η = ω:* PROVED in [FREE2] D.1–D.3 (referee F2, which checked |Mis(m+1)| ≤ ℵ_m for both designs).
  - *cf η > ω (hybrid rows): SKETCH here.* Checked against [COF] 14.3 with l = m + 1 ∈ I_ν:
    - Mis(l) ⊆ (B ∖ Z) ∩ I_ν, by 14.3's (D2) argument: a windowed b ∈ I_{ν′} with ν′ > ν has
      st(b) ≥ a_{ν′} ≥ y_ν ≥ l, and one with ν′ < ν has b ≤ y_{ν′} ≤ a_ν < l.
    - Inside I_ν the windows are 13.8(c)'s. So Mis(l) consists of: l itself; the non-fixed limits of the gap
      (σ_i, σ_{i+1}] containing l, at most ℵ_{σ_i+1} ≤ ℵ_m of them (σ_i + 1 ≤ m, since σ_i is s_0 or a limit and m ≥ s_0 + 2
      is a successor); and the x ∈ F ∩ I_ν with st(x) ≤ m < x, at most N_ν(m) ≤ |m| + ℵ0 of them. Altogether ≤ ℵ_m.
    - The full blocks z ≥ l are coherent (l ≤ z, so x <_z α). They cost ≤ |Z|·ℵ_m = ℵ_m, since |Z| ≤ θ ≤ s_0 < m.
      (The full blocks z < l are among the blocks b < m of D.3's count.)
    - This is now written as [COF] §15 (Setting 15.0, Lemma 15.1, labelled PROVED there), including (A″) for the
      hybrid design. It is not yet refereed; a referee of COF 15.1 would turn this bullet into PROVED (R5).
- *Who the gap still affects.* (SL^T) fails, or is not known, only for:
  - (i) the rows of 14.0 with H′_b-colourings, at any level with a misaligned block;
  - (ii) any row system at levels l ≤ s_0 (P_pre; Φ↾P_pre ≡ 0 in every system here);
  - (iii) H-edges outside H^π at J*-levels (|S_{xα}| can be ℵ_{m+1}), and the levels not of the form m + 1 with
    m ∈ J*;
  - (iv) at cf η > ω, pending a referee of [COF] 15.1: the T^π-targets of the (A″)-rows themselves (R5).

  T^π targets none of (ii)–(iii), and the free-coordinate arguments do not use the rows of (i).

Covering, no faulty moves, and "every targeted pair is dangerous" do not need level-exactness.

**Remark 14.6 (§14 holds for the (A″)-rows) [PROVED for cf η = ω; for cf η > ω modulo (A″) for hybrid designs].**
Prop 14.2 and Cor 14.3 hold verbatim for [FREE2] D.3's rows: the d^b_ζ of D.1 on H″_b, and the E-data at the blocks
m ∈ J*. Cor 14.4 holds after re-applying 14.3 in W_η[P^η × R^η] (see *Where*; R5).
- *Covering.* 14.2's proof uses the d-colours only at positions ζ ≥ h′_v(b) of aligned windowed blocks (edge in
  H′_b) and of full blocks z ≥ l.
  - H′_b ⊆ H″_b for every b ∈ B, in any Def 14.1 design. For windowed b, an aligned edge has lev ≤ st(b) < b, and
    j_0 ≤ b. For full z, the two sets are equal, since j_0 ≤ z.
  - So a proper colouring of H″_b↾{h′ ≤ ζ} is proper on H′_b↾{h′ ≤ ζ}.
  - At a block m ∈ J* (a successor, so not in Z), the upper-range values 2·⟨d^m_ζ(·), E^m_·(ζ)⟩ are equal only if
    the d-colours are equal, because the pairing on ω is injective. So they separate at least as well.
  - Parity and the copy ranges are unchanged.
- *W(u, r̄) is unchanged.* It is defined without row values, so the commitments 𝒲_b of 14.3 serve both row systems.
- *Where.* The rows now live in W_η[P^η × R^η] (the E-data use π from G_R; [FREE2] §E fix 5), and the commitments in
  W_η[P^η]. Corollary 14.3 applied in W_η[P^η × R^η] gives 14.4's (a) and (b) there. (c) holds where χ(H) > η (14.4,
  the (c) bullet; its R^η case is conditional on design rule 2.2).
- *Existence.* At cf η = ω, the d^b of D.1 exist by (A″) ([FREE2] D.1, including case (iii), 𝔻4). At cf η > ω they
  exist by (A″) for the hybrid design: [COF] 15.1, labelled PROVED there and not yet refereed.

## 15. Referee record, phase 5 (R4, R5)

**R4 (1 Jan 2027, 15:48–15:55 CET; blind agent referee, Claude Opus 5.5, read-only, no web, nothing run; §14).**
Verdict: **every PROVED item of §14 holds; two need small fixes. Remark 14.5 contained false statements.** All fixes
were applied at 15:56.

| item | verdict | fix applied |
|---|---|---|
| Lemma 14.1 | HOLDS | none |
| Prop 14.2 | HOLDS WITH FIX | The size step assumed Z consists of limits; [COF] Def 14.1 does not require this. It now uses [COF] 14.2's R11 case split (l ∈ Z: ℵ_{s_0+1} ≤ ℵ_l ≤ \|Z\|·ℵ_l). The bound is unchanged. R4 confirmed: dependence only on (u, r̄); the covering induction, clause by clause as in [COF] 14.2 / 12.10 (no extra height position is needed, since these rows carry no marker); and f defined on all of W ∖ W_0, injective into strictly earlier blocks. |
| Cor 14.3(a) | HOLDS | "announce before later rows" reworded; the [O3] variants are now stated as conditional on [GUESS] 8.9(a) |
| Cor 14.3(b) | HOLDS | K ≥ ℵ_l made explicit |
| Cor 14.3(c) | HOLDS | none |
| Cor 14.4 | HOLDS WITH WORDING FIX | persistence split: (a) and (b) hold in every outer N with the same λ; (c) holds where χ(H) > η. R^η stays < λ-closed in W_η[P^η], since P^η is (η+1)-strategically closed |
| Remark 14.5 | had false statements | Rewritten. (1) Full blocks contribute only \|Z\|·ℵ_l, which is ℵ_l in 14.3 for l > s_0. (2) For 13.8(c), [COF] proves only U(l) ≤ max(e_{n+1}, σ_{m′+1}); R4 gives a counterexample to "≤ e_{n+1}". (3) P_pre makes level-exactness genuinely fail at levels ≤ s_0; U′ replaces U. (4) The remedy "restrict the targets to one interval" is dropped, since it removes nothing. (SL^T) at fixed points is recorded as not delivered and open. |

Remark 12.9 item 3 is corrected to match: the case "l ∈ Z" is vacuous only for the design of [COF] 14.3.

**R5 (1 Jan 2027, 16:02–16:07 CET; blind agent referee, Claude Opus 5.5, read-only, no web, nothing run; 14.5's
"Scope of the gap" and Remark 14.6).** Verdict: **no mathematical step fails. Remark 14.6 holds at cf ω** (it
checked H′_b ⊆ H″_b in any Def 14.1 design, and that the E-data create no agreement where 14.2 relies on
separation). The cf > ω counts hold and match [COF] 15.1. Fixes, all applied at 16:08:
1. *Overclaim:* the list of rows the gap affects left out cf η > ω. Item (iv) was added: the T^π-targets there stay
   pending a referee of [COF] 15.1.
2. "Item 2 disappears" is restricted to the actual windows on H^π-edges. The covering and commitments stay
   non-level-exact (W_l = P_l).
3. D.4 targets all H-neighbours; T^π is [GUESS] 8.9's restriction, and D.4's arms are H^π-edges.
4. "Cor 14.4 verbatim" is replaced by "re-apply 14.3 in W_η[P^η × R^η]". The bullet reference now points to 14.4's (c).
5. Smaller points: σ_i + 1 ≤ m is justified; Mis(l) ⊆ B ∖ Z; the redundant bullet on z < l is dropped; the
   "Not written" note is replaced by the pointer to [COF] §15.
