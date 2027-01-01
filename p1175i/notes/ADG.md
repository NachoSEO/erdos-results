# ADG.md: the ω1-valued reversed (AD^G_m), from the Opponent's side

Written 1 Jan 2027, from 16:10 CET. Text only: no code run, no web used. Role: ADVERSARY. I take the Opponent's side in
the reply layer against the π-rows ([G] = GUESS.md §§8.6–8.21).

Labels:
- **PROVED**: complete argument here, self-checked. The blind referee's verdict is in §9.
- **SKETCH**: an argument whose steps are not all written.
- **HOPE**: a conjecture.

Sources:
- [G] §§8.6, 8.9, 8.14, 8.17, 8.19, 8.21.
- [O] = OPP.md §2.1 (Theorem M); [O2] = OPP2 O4–O8; [O3] = OPP3 P1–P3, Q6; [O4] = OPP4.
- [Q] = QAD.md; [UP] = p1175N/UPWARD.md (Lemma R^ρ, Corollary R^ρ_=); [R] = REPLY §3C; [T] = TOWER §2; [U] Def 1.1.
- [LIT] = p1175lit/LIT.md; [F12] = p1175ideas/IDEAS-FABLE12.md.

Conventions:
- GCH (hence CH) holds throughout. η = ℵ_ω and λ = η⁺. V* is L[K][G_P × G_R] or W_η[P^η × R^η] (design 𝔻4).
- agree(f, g) = {x : f(x) = g(x)}. For β, θ < ω_{m+1}, agree_≤(f, g) = agree(f, g) ∩ (min(β, θ) + 1), where f and g
  are the values at β and θ.
- EH_{ω1}(ω_m) is the graph on ω1^{ω_m} with f ~ g iff agree(f, g) is bounded in ω_m. It is Todorcevic's EH(ω1^{ω_m})
  ([LIT] §0). For regular ω_m, "bounded" is the same as "of size < ℵ_m".
- A_{ω1}(ω_{m+1}, ω_m) is the graph on ω1^{ω_{m+1}} with f ~ g iff |agree(f, g)| < ℵ_m.
- The ω-valued versions are EH(ω_m, ω) = A(ω_m, ω_m) and A(ω_{m+1}, ω_m).
- A graph Z on ω_{m+1} is a **𝒞_κ-graph** if χ(Z↾ζ) ≤ κ for every ζ < ω_{m+1}. 𝒞-graph means 𝒞_{ℵ0}.
- (Club-χ_m)(Z) means χ(Z↾D) > ℵ_m for every club D ⊆ ω_{m+1}.
- Z_m is the free-value graph of the π-rows: G^{(m)} in L[K] ([G] §8.6), and G^{(m)} or a graph of Row's choice in W_η
  ([T] §2, [F12] I1). It is a 𝒞-graph, via the colourings c^{(m)}_ζ that Lemma 8.1's E needs. It has (Club-χ_m)
  ([G] 8.17A).

## 0. Summary

1. **The statement (§1).**
   - The Opponent needs (RAD_m)(Z_m): Z_m → EH_{ω1}(ω_m), for all m ≥ N, for some N.
   - Four forms are equivalent (PROVED): the homomorphism; an ω_m-chain of ℵ1-chromatic edge sets; the
     A_{ω1}(ω_{m+1}, ω_m) form; and the agree_≤ form that windows use. The step (i) ⟹ (iii) uses □_{ω_m} and the
     𝒞_{ℵ1} property (sufficient hypotheses), by [UP] Corollary R^ρ_= verbatim; (iv) ⟹ (iii) uses 𝒞_{ℵ1} only.
   - A weaker form, (RAD⁻_m), lets labels absorb an ℵ_m-colourable part. It is what a π-reading code on
     P_m ∪ P_{m+1} needs against all traces of size ℵ_m.
2. **What it costs and where it lives (§2).**
   - Row's ω-valued (AD^G_m) implies it, and so does (Q-AD_m). So the two forms are nested, not opposed.
   - It implies ω1-fullness, χ(EH_{ω1}(ω_m)) = ℵ_{m+1}. This is weaker than fullness, and [LIT] found no source for
     it. The shift map gives nothing further ([LIT] §3).
   - It is free at m = 1 (ZFC). At m = 2 it follows from an ω_2-Kurepa family (cited, Jensen, in L; preservation
     to L[K], W_η unchecked). It holds in V* iff it holds in the ground, so R cannot add it.
3. **What it buys (§3, PROVED).**
   - The Opponent uses pinning and the code φ_m(π_m(v)) on P_m ∪ P_{m+1}, for all m at once. This blocks every
     same-label level-(m+1) Z_m-pair whose window meets P_m ∪ P_{m+1} in ℵ_m points.
   - Those are exactly OPP4 E6's large untagged regions, and more besides (tagged parts count too).
   - So at levels where (RAD) holds, Row's star (8.17B) survives only with arms whose trace on P_m ∪ P_{m+1} has
     size < ℵ_m. There, cleaning is forced on Row, not just useful.
4. **What it cannot do (§4, PROVED).**
   - **Floor lemma.** No ω1-code at all separates every edge of a graph with χ > ℵ_m on traces of size ℵ_{m−1}.
   - No code on ≤ ℵ_{m−1} coordinates (the low blocks) separates a graph with χ > ℵ_m.
   - At every single coordinate ζ, a graph with χ > ℵ_m of Row-cleaned edges has ζ in its agreement set. The same
     holds for every set of ≤ ℵ_{m−1} coordinates (4.3′).
   - These rule out only codes that separate *uniformly* on all small traces. So (RAD) is not known to give a
     winning strategy. What is left is the small-trace residue. There the Opponent needs a code, chosen after the
     rows, that separates the traces that actually occur. That is the failure of [F12]'s (A_Z), i.e. [G]'s (TA_m),
     which is open. No Row win against the assignment A^φ is shown either.
5. **Proving or refuting (RAD) (§5).**
   - I cannot do either. The capture machinery constrains φ only through bounded patterns: the ω1-analogues of [Q]
     Lemma 3 and Corollaries 3.1–3.3 make φ thin but do not refute it (SKETCH).
   - Natural chains fail for m ≥ 2.
   - Its failure follows from ω1-non-fullness. I know no argument that the capture principles exclude that.
6. **Modifications of the rows (§6, PROVED).**
   - ω1-valued free coordinates cannot be simulated in ω-valued rows: every simulation is no better than an
     ω-valued datum.
   - Several free coordinates, and free data placed in the commitments 𝒲_a, are all read by the Opponent.
   - The remaining escape that I see is Row's choice of the free graph.
   - But a graph cleaned by free values satisfies (RAD) automatically: escape and free-value cleaning exclude each
     other.
7. **The FABLE12 R1 conditional (§7).**
   - Non-fullness forces large agreement only on the blocks that the labels fold. With (RAD), that kills the least
     star level, but Row's stars may sit one level above the fold, where 4.2 applies.
   - Infinite full-block folds (the referee's case) fail too. At Row's 8.9(c) tops, any forced agreement has size
     ≤ ℵ_{max(1,n_0)}, because the top's own least star has windows of that size. So full-block folds stop at block
     max(1, n_0) (7.1(b′)). Folds onto sub-blocks reduce to the open small-trace case.
   - The universal π of [F12] I3 needs (RAD) for its image graph, which costs ω1-fullness.
   - So "non-fullness at cofinitely many m ⇒ Opponent wins" is not established. As a criterion it is misaimed:
     non-fullness kills Row's *free-value* cleaning, and it is not known to kill the vertex route.
   - §7 gives a corrected criterion (HOPE).
8. **Verdict (§8).** No reversal is established, and none is in sight.
   - (RAD) is open in V*. As far as I can see (SKETCH, 5.2), the capture machinery is one cardinal short of
     deciding it, as with (Q-AD).
   - Even if granted, it wins only where Row cannot clean.
   - The duel is decided by trace size, not by (RAD).
9. **Phase 2 (§§10–11): (Acc_m), the incoherent zone.** Items 1–8 predate [F13]. [F13] I1 makes §7's
   non-fullness criterion vacuous in 𝔻4.
   - Literal (Acc_m) ([F13] I5) holds at every m, for every row family of Theorem-B type (11.3, PROVED): fold
     position 0 of every block. Literal (Clean_m) fails, so [F13] I6's conditional is vacuous as stated.
   - The echo route to "(Acc_m) ⇒ Opponent wins" fails (11.2, 11.3′, PROVED modulo Theorem 8.6). Row tags the copy
     part of P_{m+1} with E^m, the echo then separates nothing, and Row still wins 𝔖^{0,T} = 𝔖^{echo,T}.
   - The incoherent zone is generic (11.4, PROVED): each node of the top's branch is coherent for ≤ ℵ_m arms.
   - Label-fixed forced points are absorbed (11.5, PROVED). Forced points can also move with the pair through the
     copy clause (11.5′, the referee's counterexample).
   - The residue is cross-read agreement at moving points in blocks ≥ m+2, in Δ′ and in the old layers (11.6).
     Specialising tags would reduce block ≥ m+2 to a question about the ρ-trees, (Spec⁻_m) (11.8).
10. **Phase 3 (§§12–13): the ρ-trees.**
   - ZFC: T_{m+1} has no chain of type ω_{m+2}, for every □-sequence (12.3). So 11.8′ is empty.
   - (Spec⁻_m) is FALSE in L[K][G_P(×G_R)] and in W_η[P^η × R^η]. Every q: λ → ω_{m+1} has a fibre with ℵ_{m+1}
     points on one branch (12.4, Lemma 7.6's stabilisation). So 11.8's route is closed.
   - [F15] (In2) HOLDS: the □_{ω_m}-guided limit lemma (13.1) and □_{ℵ_m} in 𝔻4 (13.2). By 12.3, [F15]'s
     ω_{m+1}-system has no lower bound at all (13.3).
11. **Phase 4 (§14): referee of REPLY §3F.** 3F.1, 3F.2 ((In3) at limit stages), the limit-stage fix and 3F.3
   ((In1)) HOLD. The capture uses no lower bound of L1's system, and no long <_m-chain arises. My own (In1)
   cross-check agrees, and also gives (In1⁺): values up to P(ω_m), via 13.1.

## 1. The statement

**Definition 1.1.** Let Z be a graph on ω_{m+1}.
- **(RAD_m)(Z)**: there is φ: ω_{m+1} → ω1^{ω_m} such that agree(φ(β), φ(θ)) is bounded in ω_m for every Z-edge
  {β, θ}. That is, Z → EH_{ω1}(ω_m).
- **(RAD⁻_m)(Z)**: there are φ: ω_{m+1} → ω1^{ω_{m+1}} and d: ω_{m+1} → ω_m such that |agree_≤(φ(β), φ(θ))| < ℵ_m for
  every Z-edge with d(β) = d(θ).

**Where the Opponent needs it.** Take [G] 8.19H "Sharpness (restricted)", 8.19J(c) and 8.21.3: the Opponent's π-reading
code must separate the arms of Row's level-(m+1) star from its top on the arms' traces. The traces lie in P_m and in
P_{m+1} below min(β, θ*). An arm x and the top α have {π_m(x), π_m(α)} = {β, θ*} ∈ Z_m. Against all traces of size ℵ_m
this is exactly:
- (RAD_m)(Z_m) in the agree_≤ form (1.2(iv)), in V*;
- or (RAD⁻_m)(Z_m), if the Opponent folds d(π_m(v)) into his labels. This is legal at star level m + 1, since d is
  ω_m-valued and n_0(d) ≤ m.

It is needed for all m ≥ N, for some N. The Opponent can pad labels into [ω_{N−1}, ω_N), so that n_0 = N, and then
every star has level ≥ N + 1 ([G] 8.9(c), [O4] E2(ii)). So the failure of (RAD) at finitely many m costs him nothing.

**Proposition 1.2 (equivalent forms) [PROVED].** Let Z be a graph on ω_{m+1}, m ≥ 1. Consider:
- (i) (RAD_m)(Z);
- (ii) E(Z) = ⋃_{ξ<ω_m} E_ξ with E_ξ increasing and χ(ω_{m+1}, E_ξ) ≤ ℵ1 for every ξ;
- (iii) Z → A_{ω1}(ω_{m+1}, ω_m);
- (iv) there is φ: ω_{m+1} → ω1^{ω_{m+1}} with |agree_≤(φβ, φθ)| < ℵ_m on every Z-edge.

Then in ZFC: (i) ⟺ (ii), (iii) ⟹ (iv), and (iii) ⟹ (i); and (iv) ⟹ (i) for the edges with both ends ≥ ω_m. If Z
is a 𝒞_{ℵ1}-graph, then (iv) ⟹ (iii). If moreover □_{ω_m} holds, then (i) ⟹ (iii), so all four are equivalent.
(𝒞 holds for Z_m. □_{ω_m} holds in L[K]; in W_η it is assumed here, not checked.)

*Proof.*
- (i) ⟹ (ii). Put E_ξ = {edges with agree(φβ, φθ) ⊆ ξ}. This is increasing, and its union is E(Z). For an edge
  in E_ξ, ξ ∉ agree, so v ↦ φ(v)(ξ) ∈ ω1 properly colours E_ξ.
- (ii) ⟹ (i). Let c_ξ be a proper ℵ1-colouring of E_ξ and put φ(v)(ξ) = c_ξ(v). An edge in E_{ξ_0} lies in E_ξ
  for all ξ ≥ ξ_0, so agree ⊆ ξ_0.
- (iii) ⟹ (iv). agree_≤ ⊆ agree.
- (iv) ⟹ (iii) (for 𝒞_{ℵ1}-graphs). This is [G] 8.21A's device. Let c_ζ be a proper ℵ1-colouring of Z↾ζ and fix a
  bijection ⟨·,·⟩: 3 × ω1 → ω1. Put
  - φ′(v)(ζ) = ⟨0, φ(v)(ζ)⟩ for ζ ≤ v;
  - φ′(v)(ζ) = ⟨1, c_ζ(v)⟩ for ζ > v.

  Let β < θ be an edge. At ζ ≤ β, φ′ agrees iff φ does. At β < ζ ≤ θ, the tags are 1 and 0. At ζ > θ, c_ζ is
  proper on the edge. So agree(φ′β, φ′θ) = agree_≤(φβ, φθ), which has size < ℵ_m.
- (iii) ⟹ (i). Restrict to ω_m: agree(φβ↾ω_m, φθ↾ω_m) ⊆ agree(φβ, φθ) has size < ℵ_m, so it is bounded in the
  regular ω_m.
- (iv) ⟹ (i) for edges with both ends ≥ ω_m. Then agree(φβ↾ω_m, φθ↾ω_m) ⊆ agree_≤(φβ, φθ). Conclude as before.
- (i) ⟹ (iii) (under the hypotheses). This is [UP] Corollary R^ρ_= with ω1-valued rows, verbatim. Let κ = ω_m and
  let ρ̄: [κ⁺]² → κ be Todorcevic's modified ρ for a □_κ-sequence ([UP] Lemma R^ρ). Then e_v = ρ̄(·, v) is
  injective. For ξ < β, if ρ̄(ξ, β) > ρ̄(β, δ) then e_β(ξ) = e_δ(ξ). And |Inc| ≤ |ρ̄(β, δ)| + ℵ0 < κ, where
  Inc = {ξ < β : ρ̄(ξ, β) ≤ ρ̄(β, δ)}.
  - Put z_v(α) = ⟨0, c_α(v)⟩ for α > v, ⟨1, 0⟩ for α = v, and ⟨2, φ(v)(e_v(α))⟩ for α < v.
  - For an edge β < δ, no coordinate α ≥ β agrees:
    - for α > δ, c_α is proper;
    - at α = δ, the tags are 0 and 1;
    - for β < α < δ, they are 0 and 2;
    - at α = β, they are 1 and 2.
  - For α < β with α ∉ Inc, z agrees at α iff e_β(α) ∈ agree(φβ, φδ), a set of size < κ, and e_β is injective.
  - So |agree(z_β, z_δ)| ≤ |Inc| + |agree(φβ, φδ)| < ℵ_m.

  Nothing in [UP]'s argument uses that the values are < ω. ∎

**Proposition 1.3 (the relaxed form) [PROVED].**
- (a) (RAD_m)(Z) ⟹ (RAD⁻_m)(Z), for 𝒞_{ℵ1}-graphs under □ (take d constant and use 1.2(iv)).
- (b) If (RAD⁻_m)(Z) holds and χ(Z) > ℵ_m, then χ(EH_{ω1}(ω_m)) = ℵ_{m+1}.

*Proof of (b).*
- Let Z′ = {edges with d(β) = d(θ)}. Its edges with both ends ≥ ω_m have agree(φβ↾ω_m, φθ↾ω_m) ⊆ agree_≤, a set
  of size < ℵ_m. So β ↦ φ(β)↾ω_m is a homomorphism Z′↾[ω_m, ω_{m+1}) → EH_{ω1}(ω_m).
- Let γ be a proper colouring of EH_{ω1}(ω_m). Put c(v) = ⟨0, v⟩ for v < ω_m, and c(v) = ⟨1, d(v), γ(φ(v)↾ω_m)⟩
  otherwise. This is proper on Z:
  - an edge with an end below ω_m gets distinct values or distinct tags;
  - an edge with both ends ≥ ω_m and d(β) ≠ d(θ) gets distinct d-values;
  - an edge with both ends ≥ ω_m and d(β) = d(θ) lies in Z′, so γ separates it.

  It uses ℵ_m · χ(EH_{ω1}(ω_m)) colours. So if χ(EH_{ω1}(ω_m)) ≤ ℵ_m, then χ(Z) ≤ ℵ_m.
- So χ(EH_{ω1}(ω_m)) ≥ ℵ_{m+1}. The upper bound is |ω1^{ω_m}| = ℵ_{m+1} (GCH). ∎

## 2. Cost, relations, small m, absoluteness

**Proposition 2.1 [PROVED].**
- (a) *Nesting.* ω ⊆ ω1, so:
  - Row's ω-valued (AD^G_m), Z → EH(ω_m, ω), implies (RAD_m)(Z);
  - (Q-AD_m) implies (RAD_m)(G^{(m)}) ([Q] Theorem 1);
  - any free-value cleaning F of [G] 8.21A implies (RAD_m)(G′_F) on its cleaned graph G′_F. Indeed,
    |agree_≤| < ℵ_m on G′_F, and G′_F ⊆ G^{(m)} is a 𝒞-graph. So apply 1.2 (iv) ⟹ (iii) ⟹ (i) with F read as
    ω1-valued. ([F12] O1 says the same.) (Referee fix: (iv) ⟹ (i) directly covers only edges with both ends
    ≥ ω_m.)
- (b) *Cost.* (RAD_m)(Z) or (RAD⁻_m)(Z) with χ(Z) > ℵ_m implies ω1-fullness, χ(EH_{ω1}(ω_m)) = ℵ_{m+1}. For (RAD⁻)
  this is 1.3(b). For (RAD) the homomorphism gives it directly: χ(Z) ≤ χ(EH_{ω1}(ω_m)), with no □ needed.
  - ω-fullness χ(EH(ω_m, ω)) = ℵ_{m+1} implies ω1-fullness, because EH(ω_m, ω) is an induced subgraph.
  - The converse is not known. The shift map gives only χ(EH(ω_m, ω)) ≥ ℵ_m ([LIT] §3, via [To11] Prop 8.14 and
    Thm 2.4). This is already known in L, so it gives nothing.
  - [LIT] records no result on ω1-fullness for m ≥ 2.
- (c) *Small m.*
  - m = 1: (RAD_1)(Z) holds in ZFC for **every** graph Z on ω_2. [G] 8.19J(b) gives ℵ2 functions ω1 → ω1 with
    pairwise countable agreement, a clique of EH_{ω1}(ω1).
  - m = 2: it holds for every Z on ω_3 wherever there are ℵ3 functions ω2 → ω1 with pairwise agreement of size
    ≤ ℵ1. Such a family comes from an ω_2-Kurepa tree with levels of size ≤ ℵ1 (the branches, with the nodes of each
    level coded in ω1). [G] after 8.19J cites Jensen for this in L; preservation to L[K], W_η is not checked. This
    item is cited, not proved here.
  - For m ≥ 3, cliques of EH_{ω1}(ω_m) have size ≤ ℵ1 ([G] 8.19J(a), the [EH66] argument). So the graph must be used.
- (d) *No local obstruction.*
  - Every subgraph of EH_{ω1}(ω_m) on < ℵ_m vertices is ℵ1-chromatic: at the supremum ξ* < ω_m of the agreement
    bounds, v ↦ v(ξ*) is proper. This is the ω1-form of [EH66]/[To11] Thm 8.1, i.e. [O2] O7(b).
  - Every subgraph of the 𝒞-graph Z_m on ≤ ℵ_m vertices lies in an initial segment, so it is countably chromatic.
  - For m ≥ 2, 𝒞_{ℵ1}-graphs on ω_{m+1} have no cliques of size ℵ2: such a clique is bounded, so it lies in an
    ℵ1-chromatic initial segment. So 8.19J(a) does not bear on Z_m. (Referee fix: false at m = 1, where K_{ω2} is a
    𝒞_{ℵ1}-graph on ω2; irrelevant there by (c).)
- (e) *Absoluteness.* (RAD_m)(Z) and ω1-fullness hold in V* iff they hold in L[K], respectively in W_η.
  - φ, Z and the colourings of EH_{ω1}(ω_m) are coded by subsets of ω_{m+1}, i.e. by sequences of length < λ.
  - P × R, and W_η's P^η × R^η, add no such sets ([G] 8.21B(e)).
  - So the Opponent cannot obtain (RAD) from R, and Row cannot destroy it with R. ∎

## 3. What (RAD) buys the Opponent

Fix fixed rows in block format z_a(c, ξ) = ⟨Φ(a)(ψ_a c), Φ(a)(ξ)⟩ with free values π_m: λ → ω_{m+1} (m ≥ 1).
Then J_ba = J¹_ba × A_ba with A_ba = agree(Φ(b), Φ(a)) ⊆ η ([O3] Q6). Identify P_j with ω_j.

**The Opponent's assignment A^φ.**
- *Pinning* ([R] 3C.8(b)). Fold Φ(v)(ψ_v 0) ∈ ω into the label. Then every same-label pair b < a with b ≥ 1 has
  0 ∈ J¹_ba, so J_ba ⊇ {0} × A_ba.
- *Codes.* For each m ≥ 1 fix φ_m: ω_{m+1} → ω1^{ω_{m+1}} in the A_{ω1}(ω_{m+1}, ω_m) form for Z_m (1.2(iii)). For
  m ≤ 2 this form follows from the clique codes of 2.1(c) by 1.2 (i) ⟹ (iii). For ζ ∈ P_j (j ≥ 1) put
  - υ_v(0, ζ) = ⟨φ_{j−1}(π_{j−1}(v))(ζ), φ_j(π_j(v))(ζ)⟩,

  with φ_0 := 0 and an arbitrary value elsewhere. Pairing ω1 × ω1 → ω1 is fine.

**Proposition 3.1 (the bite) [PROVED].** Assume (RAD_m)(Z_m) in the form 1.2(iii) for every m ≥ 1. Let (x, α) be
a same-label targeted pair under A^φ with x ≥ 1 and {π_m(x), π_m(α)} ∈ Z_m for some m. Suppose
|A_xα ∩ (P_m ∪ P_{m+1})| ≥ ℵ_m. Then u_x↾J_xα ≠ u_α↾J_xα, so (x, α) is not a match. This holds for all m at once.

*Proof.* By pinning, J_xα ⊇ {0} × (A_xα ∩ (P_m ∪ P_{m+1})). A match needs φ_m(β)(ζ) = φ_m(θ)(ζ) for every
ζ ∈ A_xα ∩ P_m and every ζ ∈ A_xα ∩ P_{m+1}, read as ordinals. Here β = π_m(x) and θ = π_m(α). Both sets of ζ then
lie in agree(φ_m β, φ_m θ), which has size < ℵ_m. The map A_xα ∩ (P_m ∪ P_{m+1}) → agree(φ_m β, φ_m θ), ζ ↦ ζ, is
at most 2-to-1. So |A_xα ∩ (P_m ∪ P_{m+1})| < ℵ_m, a contradiction. Theorem M's second reply component only adds
separations. ∎

**Corollary 3.2 (what Row must do against A^φ) [PROVED from 3.1 and [O] Theorem M].**
- (a) Let R^φ be the set of same-label targeted dangerous pairs that 3.1 does not block. If some η-labelling
  extending the pinning fold is sparse on R^φ, then the Opponent wins 𝔊^{T,W}_η against these rows. (This is
  Theorem M with first reply υ.)
- (b) In particular, Row's star certificate (8.17B / 8.9(c)) at level m + 1 is useless for arms whose windows meet
  P_m ∪ P_{m+1} in ℵ_m points. This includes:
  - every arm with |Reg^{m+1}(x, α)| = ℵ_m, which is [O4] E6's region;
  - every arm with |Reg^m(x, α)| = ℵ_m;
  - every arm with ℵ_m points of *tagged* agreement in these blocks.
- (c) So, if Row's win is to come from level-(m+1) stars at levels where (RAD_m) holds, Row **must** clean: she
  needs stars whose arms have |A ∩ (P_m ∪ P_{m+1})| < ℵ_m. This is [G] (Tr_m) in its climbing form ([F12] O2), now a
  necessity rather than a convenience.
- (d) The same holds for any block-format (realisation) row family, not only §8.6's, whose certified level-(m+1)
  pairs are Z_m-pairs of a free coordinate. ([O3] Q6 and pinning are used.)

*Proof.* (a) is Theorem M applied to υ of A^φ. For (b)–(d), apply 3.1. ∎

**Remark 3.3 (which row family it defeats) [PROVED as stated, with the referee's scope fix].** (RAD) at all large
m defeats the **uncleaned π-rows**, provided the residue is sparse. Here:
- *uncleaned* means that, for every top α, all but ≤ ℵ_m of the same-label certified level-(m+1) neighbours have
  ℵ_m-size traces on P_m ∪ P_{m+1};
- *the residue* means the remaining dangerous pairs, which some labelling must make sparse (Theorem M). These
  include the ≤ ℵ_m unblocked level-(m+1) pairs per top whose windows are ≤ ℵ_{m−1}, the lower levels, the levels
  m < N, and the non-Z pairs.

[O4] E6 shows that traces *can* have size ℵ_m for the §8.6 rows; it does not show that they *must*. So whether the
§8.6 rows with §8.6's E are "uncleaned" in this sense is open. On rows cleaned by free values, 3.1 has no bite (§4,
§6). That is all that is shown there; no Row win against A^φ is claimed.

## 4. What (RAD), or any ω1-code, cannot do

**Lemma 4.1 (floor) [PROVED; GCH].** Let m ≥ 2, let Z be a graph on ω_{m+1} with χ(Z) > ℵ_m, and let
φ: ω_{m+1} → ω1^{ω_{m+1}} be arbitrary. Then the edges {β, θ} with both ends ≥ ω_{m−1} and
|agree(φβ, φθ) ∩ ω_{m−1}| = ℵ_{m−1} span a graph with χ > ℵ_m. So no ω1-code separates all edges of a graph with
χ > ℵ_m on all traces of size ℵ_{m−1}. This holds even for traces inside the fixed set ω_{m−1} ⊆ P_{m+1}.

*Proof.*
- Otherwise colour that graph with ℵ_m colours.
- Colour the other edges with both ends ≥ ω_{m−1} by v ↦ φ(v)↾ω_{m−1}. Their agreement on ω_{m−1} has size
  < ℵ_{m−1}, so it is bounded in ω_{m−1}, so the restrictions differ. This uses ℵ1^{ℵ_{m−1}} = ℵ_m colours.
- The ℵ_{m−1} vertices below ω_{m−1} get their own colours.
- The product colouring then gives χ(Z) ≤ ℵ_m. ∎

**Lemma 4.2 (low blocks carry no separation) [PROVED; GCH].** Let Y be a set with |Y| ≤ ℵ_{m−1}, m ≥ 2, and
g: ω_{m+1} → ω1^Y. If χ(Z) > ℵ_m, then the Z-edges with g(β) = g(θ) span a graph with χ > ℵ_m. This is [G] 8.19G's
count, stated without V. It applies to π_m, to any ℵ_{m+1}-valued datum (the universal π of [F12] I3), and to every
block P_j with j ≤ m − 1.

*Proof.* g takes ≤ ℵ1^{ℵ_{m−1}} = ℵ_m values and properly colours the other edges. ∎

**Lemma 4.3 (every coordinate is in the agreement of a large graph) [PROVED].** Let Z be a 𝒞-graph with χ(Z) > ℵ_m,
and let e: ω_{m+1} → ω^{ω_{m+1}} be Row's ω-valued cleaning datum ([G] 8.21A). For ζ < ω_{m+1} put
Z^ζ = {edges with both ends > ζ and ζ ∈ agree(eβ, eθ)}. Then χ(Z^ζ) > ℵ_m for every ζ.

Consequently, for every ω1-code g, a graph with χ > ℵ_m of edges in Z^ζ has g(β)(ζ) = g(θ)(ζ). So every coordinate
leaves a graph with χ > ℵ_m unseparated *at that coordinate*. The Opponent can win on cleaned rows only through the
interplay of coordinates (as in [F12] O3's shift), never coordinate by coordinate.

*Proof.*
- Z↾(ζ, ω_{m+1}) has χ > ℵ_m, because Z↾(ζ + 1) is countably chromatic.
- Its edges outside Z^ζ have e(β)(ζ) ≠ e(θ)(ζ), so they are ω-coloured by e(·)(ζ).
- So χ(Z^ζ) > ℵ_m. For the second sentence: g(·)(ζ) has ℵ1 colours, so some colour class carries a subgraph of Z^ζ
  with χ > ℵ_m (ℵ1 · ℵ_m = ℵ_m). ∎

**Lemma 4.3′ (sets, not points) [PROVED; GCH].** Same hypotheses as 4.3, m ≥ 2. For every K ⊆ ω_{m+1} with
|K| ≤ ℵ_{m−1}, the edges with both ends > sup K and K ⊆ agree(eβ, eθ) span a graph with χ > ℵ_m.

*Proof.*
- Z↾(sup K, ω_{m+1}) has χ > ℵ_m, as in 4.3.
- Its edges with K ⊄ agree are properly coloured by v ↦ e(v)↾K. There are ℵ0^{|K|} ≤ ℵ_m such colours.
- Conclude as in 4.3. ∎

*Reading.* This is the ω-valued twin of 4.1.
- Row's E-agreement sets cannot all be small: for every fixed K of size ℵ_{m−1}, a graph with χ > ℵ_m of edges
  has E-agreement ⊇ K.
- Row's windows are E-agreement ∩ d-agreement ∩ (above the heights) ([G] 8.21.1). So only the d-data and the
  heights can make traces smaller than ℵ_{m−1}. This is why a late choice of heights beats any fold of e(v)↾Y over
  an ℵ_m-family of Y's ([G] 8.21C, D).
- So both sides' data have agreement of size ℵ_{m−1} somewhere. The Opponent's codes bite at ℵ_m, and Row's
  free-value cleaning stops below ℵ_m. The duel sits at traces of size exactly ℵ_{m−1}, inside windows whose
  position the heights decide.

**What is left for the Opponent on cleaned rows.** Let Row's traces be small (< ℵ_m) but unconfined. [G] 8.21D says
that traces climb and cannot be confined. Then the Opponent needs the failure of
- **(A_Z)** ([F12] I2), or equivalently [G] (TA_m): for every g: ω_{m+1} → ω1^{ω_{m+1}} in V*, the edges with
  g(β) = g(θ) on agree_≤(eβ, eθ) still have (Club-χ_m).

This is a *relative* reversed (AD^G): E(Z) = Z_0 ∪ ⋃_ζ E_ζ, with Z_0 not (Club-χ), E_ζ ⊆ Z^ζ and χ(E_ζ) ≤ ℵ1. (RAD)
is the special case in which the E_ζ are not required to lie in Z^ζ, and that special case is useless once traces are
small (4.1). [HOPE, no proof either way] Lemma 4.3 shows that the E_ζ must be chosen jointly. [F12] O3's shift is the
only mechanism I know that uses several coordinates; Row's (Stat-agree) answers it.

## 5. Trying to prove (RAD_m)(G^{(m)}), m ≥ 3, in L[K] or W_η; trying to refute it

**5.1 The natural chains fail [PROVED for the claims as stated].**
- *Position rank.* Let E_ξ be the edges {β, δ} with β at position < ξ in the ladder C_δ (type ≤ ω_m). Every vertex
  has ≤ |ξ| earlier E_ξ-neighbours. The greedy colouring gives χ(E_ξ) ≤ |ξ|⁺, which is ≤ ℵ1 only for ξ < ω1.
  - At m = 1 this proves (RAD_1)(Z) in ZFC for every graph on ω_2 whose earlier neighbourhoods have type ≤ ω1.
  - For m ≥ 2 the pieces with ξ ≥ ω1 are only ℵ_m-chromatic.
  - An increasing ω_m-chain of sets of countable earlier degree has union of countable earlier degree, so no greedy
    chain works at m ≥ 2.
- *ρ-chain.* E_ξ = {ρ̄(β, δ) < ξ}. The same bound |ξ|⁺ holds, by (2.3)(a) of [UP].
- *Kurepa-branch codes* [HEURISTIC; referee relabel]. Send β to a branch b_β of an ω_m-tree with levels of size ℵ_{m−1}, and colour each level
  by c_ξ: T_ξ → ω1. A sufficient condition is that the level graphs {(b_β(ξ), b_θ(ξ)) : {β, θ} ∈ Z, split below ξ} to be ℵ1-chromatic.
  These are graphs on ℵ_{m−1} vertices with no reason to be. This is (RAD) one cardinal down, for graphs that need
  not be 𝒞-graphs.

**5.2 The capture machinery does not decide it [SKETCH: the transfer of [Q] §3 is verbatim but not rewritten].**
Let φ: G^{(m)} → EH_{ω1}(ω_m) in L[K], m ≥ 2.
- S-systems with ω1 members, 𝒫^S_η = {g : g =* η on S} for η < ω1, are covering. cf(ω_m) > ω1, so some fibre of
  f↾S is unbounded.
- [Q] Lemma 3's proof needs the index set to lie inside M′ (κ ≤ ω_m). So the analogue of Corollary 3.1 holds: for
  every unbounded S, some class {v : φ(v) =* η on S} is null.
- The analogue of Corollary 3.3 holds: there are Σ_{β<ω_m} ℵ1^{|β|} = ℵ_m bounded patterns, so the top sees every
  bounded pattern.
- The analogue of Corollary 3.2 holds: adding φ generically together with C⃗ kills SCP.

These are thinness constraints. As for (Q-AD), the capture controls the ℵ_m bounded patterns and nothing unbounded,
so it neither proves nor refutes (RAD). This is "one cardinal short" ([O2], [Q] 3.3).

**5.3 Refuting it.**
- (RAD_m)(Z_m) fails if χ(EH_{ω1}(ω_m)) ≤ ℵ_m (1.3(b)).
- All known non-fullness results for EH come from large cardinals: [To11] 8.9–8.13 (Foreman), [EsHa24] (huge). In
  L only lower bounds are known ([To11] 8.19).
- I know no argument that SCP, □ or GCH exclude ω1-non-fullness, and none that they imply it. [HOPE, 50/50] ω1-fullness
  is as open as fullness.

So in V* I can neither prove nor refute (RAD_m)(Z_m) for m ≥ 3. Its failure is consistent with the capture principles
iff ω1-non-fullness (or a Z-specific failure) is, and that is not known.

## 6. Modifications of the rows

**Proposition 6.1 [PROVED].**
- (a) *ω1-valued free coordinates.* Rows are ω-valued ([U] Def 1.1: z_a: D_a → ω).
  - Suppose Row carries an ω1-valued datum E(v)(ζ) on disjoint nonempty coordinate sets X_ζ, by
    R(v)↾X_ζ = r_ζ(E(v)(ζ)) with any r_ζ: ω1 → ω^{X_ζ}.
  - Fix x_ζ ∈ X_ζ and put F′(v)(ζ) = r_ζ(E(v)(ζ))(x_ζ) ∈ ω. Then ζ ↦ x_ζ injects agree(F′β, F′θ) into
    agree(Rβ, Rθ).
  - So any small-agreement property of the simulated datum is already one of the ω-valued F′. An ω1-valued
    simulation on disjoint blocks never cleans better than an ω-valued datum. (Only block simulations are covered.)
  - Had rows been ω1-valued, Row's cleaning would need exactly (RAD) on the cleaned graph. The two sides would then
    need the same principle. The ω/ω1 asymmetry between rows and replies is what separates them.
- (b) *Several free coordinates.* Let π = ⟨π^i⟩_{i∈I}, I countable, with certification needing Z^i-adjacency in at
  least one i.
  - The Opponent pairs the codes coordinatewise (ω1^ω = ω1 under CH).
  - The agreement of the pair-codes is ⋂_i agree_i, which is contained in agree_{i_0} for an adjacent coordinate i_0.
  - So 3.1 holds with (RAD)(Z^i) for each i. If certification factors through a non-injective q(π), code q(π)
    instead ([F12] I3).
- (c) *Free data in the commitments.* The Opponent plays (k_a, u_a) after seeing (z_a, T_a, 𝒲_a). So any datum that
  Row writes into 𝒲_a is a function of a's move, and a π-reading rule can read it. 3.1 applies verbatim, with Z the
  graph of pairs whose windows are certified through that datum. The only data the Opponent cannot read when he
  replies at b are Row's later moves, i.e. the top's data. Row already uses this through the late choices of [G] 8.17B
  and 8.21.4.
- (d) *Row's choice of the free graph.* Row may choose Z_m among 𝒞-graphs with (Club-χ_m) ([F12] I1).
  - If ω1-fullness fails at ω_m, then (RAD_m) fails for every such Z_m.
  - But if Row cleans Reg^{m+1} by a free-value F on a subgraph G′_F with (Club-χ_m), then (RAD_m)(G′_F) holds
    (2.1(a)). So the graph that Row's stars actually use always satisfies the Opponent's principle.
  - Escape from (RAD) and free-value cleaning exclude each other. The vertex route ([G] 8.21F, (Rich_m)) is the
    only cleaning I know that does not supply (RAD); that it is the only one is not proved.
  - Conversely, on a graph that escapes (RAD), Row's stars must still avoid trace-specific codes. For instance, an
    injective code on a fixed Y of size ℵ_m blocks every arm whose trace contains Y ([G] 8.19G sharpness). It does not
    block all traces of size ℵ_m ([G] 8.19H "Sharpness (restricted)"; referee fix). ∎

So none of the three modifications escapes by hiding. What can escape is the choice of the graph, but it cannot be
combined with free-value cleaning.

## 7. The conditional "non-fullness at cofinitely many m ⇒ Opponent wins" ([F12] I5/R1)

**Proposition 7.1 [PROVED; (c) is an observation].**
- (a) *The fold.* Suppose χ(EH(ω_j, ω)) ≤ ℵ_j via γ_j: EH(ω_j, ω) → ω_j. Fold γ_j(Φ(v)↾P_j) into the label; the
  label stays < ω_j, so n_0 ≤ j is possible. Then every same-label pair has |A ∩ P_j| = ℵ_j. Indeed, equal
  γ_j-values mean non-adjacency in EH(ω_j, ω), i.e. unbounded agreement.
- (b) *For a labelling that folds a fixed finite set F of blocks, it reaches only the levels ≤ max F* [PROVED
  after the referee's repair].
  - Row takes the star level m + 1 for any m ≥ max(1, n_0(κ)) ([G] 8.9(c), [O4] E2(ii)). She takes m ≥ max F + 1.
  - (Referee: the first version said "a label < ω_{n_0} folds only P_j with j ≤ n_0". That is false label by label.
    A top whose γ_j-value is finite has n_0 ≤ 1, yet its same-label arms agree on ℵ_j points of P_j. The repair is to
    take m above the fixed set F.)
  - If m = max F, the fold covers P_m. Then 3.1 with (RAD_m) blocks *every* same-label level-(m+1) Z_m-pair at that
    level. So non-fullness plus (RAD) kills that level. (This matches [G] 8.21H, where Row also moves up.)
  - At m ≥ max F + 1 every folded block is a P_j with j ≤ m − 1, of size ≤ ℵ_{m−1}. By 4.2, no code that factors
    through π_m (or the universal π) on those blocks separates a graph with χ > ℵ_m of Z_m-edges.
  - Whether Row's chromatic choice can then actually draw its arms from the unseparated part is [G] 8.19H's gap. It
    is not claimed here.
- (b′) *Infinite folds (the referee's open case) do not help either* [PROVED modulo [G] Lemma 8.9(c); in 𝔻4 use
  [FREE] F.4]. Let k be any η-labelling of the π-rows. Let J(κ) ⊆ ω be any set of blocks such that every pair x < α
  with k_x = k_α = κ has |A_xα ∩ P_j| = ℵ_j for all j ∈ J(κ).
  - For example, fold J_v = {j : γ_j(Φ(v)↾P_j) < ω} together with the sequence ⟨γ_j(Φ(v)↾P_j) : j ∈ J_v⟩. Both are
    reals, so the label is < ω_2 under CH.
  - Let α be the top given by 8.9(c) for k (with pinning folded in), κ = k_α, and m_0 = max(1, n_0(κ)).
  - *Claim.* J(κ) ⊆ [0, m_0].
  - *Proof.* 8.9(c) gives a star at level m_0 + 1: arms x with k_x = κ and |J_xα| ≤ ℵ_{m_0}. By pinning,
    J_xα ⊇ {0} × A_xα. So for j ∈ J(κ), ℵ_j = |A_xα ∩ P_j| ≤ ℵ_{m_0}, i.e. j ≤ m_0. ∎
  - So at Row's tops, every *full-block* fold, finite or infinite, stops at block m_0. Row takes the star level
    m + 1 with m ≥ m_0 + 1 at the same α (8.9(c) gives stars there too). The folded blocks lie in ⋃_{j≤m_0} P_j, a
    fixed set of size ℵ_{m_0} ≤ ℵ_{m−1}, so 4.2 applies as in (b). The caveats are the same: codes that factor
    through π_m, and 8.19H's gap.
  - *Scope (referee fix).* What the star bounds is the **size** of any forced agreement (≤ ℵ_{m_0}), not its location.
    A fold that forces ℵ_{m_0} agreement on a sub-block Q ⊆ P_j with j > m_0 is consistent with the star. Such a fold
    stays below 3.1's threshold ℵ_m for m ≥ m_0 + 1. But if Q is not inside a fixed set of size ≤ ℵ_{m−1}, 4.2 does
    not apply, and the case falls into the open small-trace case (4.1, (A_Z)).
- (c) *The universal π.* Under non-fullness at m + 1, p_m(v) = γ_{m+1}(Φ(v)↾P_{m+1}) properly colours the certified
  level-(m+1) graph with ℵ_{m+1} colours ([F12] I3).
  - To code it, the Opponent needs (RAD_m) or (RAD⁻_m) for the image graph Z′_m = p_m[certified]. If the certified
    graph has χ > ℵ_m, so does Z′_m.
  - By 1.3(b) that costs ω1-fullness at ω_m, in a model where ω-fullness fails there. That profile
    (χ(EH(ω_m, ω)) = ℵ_m exactly, χ(EH_{ω1}(ω_m)) = ℵ_{m+1}) is not known to be consistent.
- (d) *What non-fullness does kill.*
  - Row's free-value cleaning, since (AD*_m) ⟹ fullness ([G] 8.21B(d)).
  - All-edge cleaning of Reg^m ([G] 8.21G).
  - Not the vertex route (Rich_m) ([G] 8.21F: "not known to pay fullness").

**Reading.** R1's conditional is not established, and its mechanism (the fold) does not reach Row's star. A
corrected reversal criterion is:

**(Rev) [HOPE].** For all large m:
- (i) (RAD⁻_m) holds for every graph that is the π- or p_m-image of a certified level-(m+1) graph;
- (ii) every fixed-row family in block format has, after some labelling, ≤ ℵ_m same-label certified level-(m+1)
  neighbours per top with trace < ℵ_m on P_m ∪ P_{m+1}.

(Rev) ⟹ the Opponent wins, by 3.2(a), provided the lower-level residue is sparse. Part (ii) is exactly the negation
of what the vertex route (Rich_m) aims at. Non-fullness supplies neither (i) nor (ii). It only removes Row's cheapest
way of violating (ii).

## 8. Verdict

- **(1) The principle.** The Opponent's ω1-valued reversed (AD^G_m) is (RAD_m)(Z_m): Z_m → EH_{ω1}(ω_m), for all
  m ≥ N. Prop 1.2 gives its four forms. What a π-reading code on P_m ∪ P_{m+1} needs against all traces of size ℵ_m
  is (RAD⁻_m) (1.3).
- **(2) Status.**
  - It is free at m = 1 (ZFC). At m = 2 it follows from an ω_2-Kurepa family (cited only).
  - For m ≥ 3 it is open in V*. It costs ω1-fullness, and it lives in the ground (2.1(e)).
  - As far as I can see, the capture machinery gives only thinness (5.2, SKETCH). The natural chains fail (5.1).
  - Its failure follows from ω1-non-fullness, whose consistency with the capture principles is unknown.
  - It follows from Row's own ω-valued principles. So if Row ever gets (Q-AD_m) or free-value cleaning, the Opponent
    gets (RAD) on the same graph for free, but it is then useless.
- **(3) What it defeats.**
  - Every star certificate whose arms meet P_m ∪ P_{m+1} in ℵ_m window points (3.1, 3.2). This includes all of
    [O4] E6's large regions.
  - With Theorem M, it defeats the uncleaned π-rows, provided the residue is sparse (3.3). The modifications of §6
    do not escape it by hiding.
  - 3.1 has no bite on small-trace (cleaned) stars. 4.1–4.3 show that no code separates *uniformly* on all small
    traces. Whether a code chosen after the rows separates the traces that actually occur is (A_Z)/(TA_m), which is
    open.
- **(4) Reversal?**
  - A full Opponent win against every fixed-row family would need him to beat small, climbing, unconfined traces,
    i.e. the failure of (A_Z)/(TA_m) for Row's best cleaned data. Nothing in the capture machinery points that way.
    Lemma 4.3 shows that the Opponent cannot do it coordinatewise.
  - Conversely, the capture machinery (SKETCH, 5.2) does not stop (RAD) either. So it does not by itself *prevent*
    a reversal.
  - The easy Opponent routes fail. Clique codes (8.19J(a)) and low-block codes (4.2) fail for ZFC + GCH reasons.
    Folds do not reach 3.1's threshold above m_0 = max(1, n_0), finite (7.1(b)) or infinite (7.1(b′), by Row's own
    8.9(c)). The remaining codes fall under 4.2 for full-block folds, modulo 8.19H's gap. Sub-block folds fall into the
    open small-trace case.
  - My estimate [HOPE-level, not a claim]:
    - about 20% that the Opponent wins the reply layer against every fixed-row family in these models;
    - about 35% that Row's cleaning (the vertex route) wins at cofinally many levels;
    - the rest undecided by these methods.
  - The decisive open items are (Rich_m) and (A_Z). (RAD) and fullness are secondary.

## 9. Referee

One blind referee (Claude Opus 5.5, read-only, no web, no code), about 16:51–17:01 CET. It checked the cited
statements in [UP], [G], [O], [O3], [U] and [Q].

**Verdicts.**
- *HOLDS.* 1.2, 1.3, 3.1, 4.1, 4.2, 4.3, 4.3′, 7.1(a), 7.1(c).
- *HOLDS WITH FIXES.*
  - 2.1(a): (iv) ⟹ (i) directly covers only edges with both ends ≥ ω_m; go through (iii).
  - 2.1(b): a direct argument for (RAD), with no □.
  - 2.1(d): the clique bullet is **false at m = 1** (K_{ω2}); it holds for m ≥ 2.
  - 3.2(c), (d): scope.
  - 3.3: the residue includes the small-window unblocked pairs; "does not defeat cleaned rows" is unproved.
  - 6.1(a): block simulations only.
  - 6.1(d): fixed-Y injective codes block only traces ⊇ Y; "only the vertex route" is unproved.
  - 7.1(b): **the n_0 fold bound as first written is false** (finite γ_j-values give n_0 ≤ 1). Repaired by taking
    m above a fixed finite fold set. The infinite-fold case the referee left open is now 7.1(b′).
- *Follow-up (same referee, about 17:06).* 7.1(b′): **HOLDS WITH FIXES.** The claim and its conclusion hold. Fixes:
  - the general phrasing holds only for full-block folds; the star bounds the size of forced agreement, not its
    location;
  - the label must also code J_v;
  - §0 item 7 and §8(4) need the same restriction.

  All are applied.
- *Mislabelled.* §5.1's Kurepa bullet was heuristic; it is relabelled.
- *Overclaims in §0/§8.*
  - "No ω1-code can [beat small traces]" and "(RAD) is not a winning strategy": only uniform codes are excluded.
  - m = 2 "free": cited only.
  - "undecided" should read "open".
  - Several "only"/"exact need" claims.
  - "Defeats the uncleaned π-rows" needs "provided the residue is sparse".
  - The easy-route failures are ZFC + GCH facts, not capture.
  - □ in W_η is assumed.

**Applied.** All fixes above are applied in the text (marked "referee fix" where local). No item's mathematical
core failed. The two false auxiliary sentences (2.1(d) at m = 1, and 7.1(b)'s first bound) are corrected.

---

# Phase 2 (1 Jan 2027, from 17:06 CET)

Sources added: [F13] = p1175ideas/IDEAS-FABLE13.md (I1–I6); [RF13] = p1175ideas/review/REFEREE-FABLE13.md;
[S] = p1175N2/SINGULAR.md §4 (Theorem B rows, LIT-ρ as quoted there); [R] = REPLY.md (Lemma 3.1, Proposition W,
3C.8(b), 3D.3, 3D.5); [E] = ../../p1175e/README.md (the realisation-row bound J ⊆ (ψ⁻¹[A] ∪ Δ) × A).

## 10. The first Phase-2 brief, dropped by the redirect of about 17:20

The coordinator dropped items (1) (A_Z)/(TA_m) and (2) (Rich_m). [RF13] found that [F13] I1 holds: fullness holds
in 𝔻4 at every ℵ_m, by (M)_θ. It found that I3(b) holds from I3(a): the set-valued (TA_m)/(A_Z) holds in
full-pattern form, with no confinement. So §7's non-fullness criterion is vacuous in 𝔻4, and (A_Z) is settled on
Row's side modulo I3(a). I record one fact found before the redirect.

**Lemma 10.1 (no one-endpoint confinement) [PROVED; ZFC].** Let m ≥ 1, let Z be a graph, let e_v: ω_m → S (v ∈ Z)
with |S| ≤ ℵ_m, and let Y_v ⊆ ω_m with |Y_v| < ℵ_m. Let Z^Y be the set of edges {β, θ} with
agree(e_β, e_θ) ⊆ Y_β ∪ Y_θ. Then χ(Z^Y) ≤ ℵ_m.

*Proof.* Put γ_v = sup Y_v + 1. This is < ω_m, since ω_m is regular, and Y_v ⊆ γ_v. Colour v by (γ_v, e_v(γ_v)),
which gives ≤ ℵ_m colours. Let {β, θ} ∈ Z^Y have the same colour, and put γ = γ_β = γ_θ. Then e_β(γ) = e_θ(γ), so
γ ∈ agree(e_β, e_θ) ⊆ Y_β ∪ Y_θ ⊆ γ, a contradiction. ∎

*Use.* This is an analogue of [G] 8.21D, with vertex-dependent Y_v. Let a family of traces be guessed per vertex, for example by ◇ at the
top's stage, or by any map v ↦ Y_v. The edges whose agreement it confines then form an ℵ_m-colourable graph.
- So a chromatic choice (Lemma 8.7, 8.17 or (M)) that needs χ > ℵ_m can never be run on confined edges.
- A ◇-guess of the trace family at the top's stage is such a vertex-indexed guess. It can still be right at
  particular tops, since an ℵ_m-colourable graph may have vertices of large degree. But it cannot be combined with
  a chromatic choice on the confined edges.
- Confinement has to come from the pair itself, as in [F13] I3(b), which matches on the actual J_βθ*.

## 11. The incoherent zone and (Acc_m) ([F13] I5)

### 11.0 Results

- **11.2 (tagging neutralises the echo on block m+1) [PROVED].** Row may *tag* the copy part of every block P_{m+1}
  with E^m. The tagged rows keep Lemma 8.1, Theorem 8.6, 8.9(c) and all window and commitment bounds, because
  windows only shrink; targets stay the H-neighbours. On every pair they satisfy A ∩ P_{m+1} ⊆ agree(E^m_x, E^m_α),
  for every m at once. So the echo of [F13] I5, and every E-reading reply on P_{m+1}, separates no pair.
  - This neutralises only E-reading replies. With [G] 8.6's E (0 below π), tagging does nothing on
    ζ ≤ min(β, θ*) against other replies.
  - With [F13] I4's E and {β, θ*} ∈ H_m, every agreement point of block m+1 is a pull-back point of J_βθ* under the
    absolute transport. The use of this in I4's pattern argument is SKETCH, like I4.
- **11.3 (literal (Acc_m) always holds; literal (Clean_m) fails) [PROVED; ZFC + CH and LIT-ρ; every row family of
  Theorem-B type, tagged or not].** Take the labelling that folds the actual row value at position 0 of every
  block, at a cost of ℵ1 values, and gives vertex 0 a private label. Then every same-label level-(m+1) pair has an accidental point, and at every top all but ≤ ℵ_m + 1
  arms have one in block m+2 (zone (ii)). So no labelling-independent dividing line can be written in the literal
  terms of [F13] I5 and I6.
- **11.3′ (the echo route to "(Acc_m) ⇒ Opponent wins" fails) [PROVED modulo Theorem 8.6 in L[K][G_P × G_R] and in
  W_η[P^η × R^η] ([G] 8.15(e))].** Consider the tagged π-rows and any labelling extending the fold of 11.3.
  - Literal (Acc_m) holds at every m.
  - The echo residue is still not sparse.
  - So Theorem M does not apply.
- **11.4 (the incoherent zone is generic) [PROVED from LIT-ρ].** A node ξ of the top's T_{m+1}-branch is coherent
  for at most |ρ̄(ξ, α)| + ℵ0 ≤ ℵ_m of the arms above it.
- **11.5 (label-fixed forced points are absorbed) [PROVED; the first version's "Meaning" was false, referee].**
  Agreement that the labelling forces at positions fixed by the label class, of size ≤ ℵ_{n−2}, is absorbed: Row
  refines its labels by the Opponent's first reply there, without raising n_0.
  - Folds can also force agreement at positions that move with the pair, through the copy clause (11.5′). These
    are not absorbed and belong to the residue.
- **11.6 (what is left) [statement; HOPE].** After 11.2–11.5, the residue is cross-read agreement (natural, or forced
  through the copy clause) at points that move with the pair. It sits in blocks ≥ m+2, in Δ′ and in [R]'s old
  layers.
  - Theorem M counts arms by window size, not by level.
  - Heuristically, the Opponent's first reply has to read the read coordinates.

  I state the criteria (Acc*) and (Clean*_m). (Acc*) is Theorem M's hypothesis and has content only through a
  restriction of υ. I do not decide them.
- **11.8 (a conditional reduction of zone (ii)) [the inclusion PROVED; its use SKETCH; the hypothesis open].**
  This needs (Spec⁻_m): an ω_{m+1}-valued map on λ with fibres ≤ ℵ_{m−1} on every pred_{m+1}(v).
  - Under it, specialising tags put all zone-(ii) agreement of a star into ≤ ℵ_{m−1} · |agree(E^m_β, E^m_θ*)|
    nodes of the top's branch.
  - With [F13] I4's E, these nodes lie over pull-back points of J_βθ*. With [G] 8.6's E, the agreement is
    ⊇ [0, min(β, θ*)], and the bound is weak.
  - (Spec⁻_m) implies that T_{m+1} has no chain of type ω_{m+2}.
  - *Phase 3 (§12):* (Spec⁻_m) is false in L[K][G_P(×G_R)] and in W_η[P^η × R^η] (12.4; V* not covered). The chain condition holds in ZFC
    (12.3). So this route is closed.

### 11.1 Setting

- *Rows.* Take the Theorem B rows Φ of [S] §4, modified as in [G] Lemma 8.1: E-data are added on the upper part of
  P_{m+1} for m ∈ I. They have free values π_m ([G] 8.6, or [F13] I4), and the realisation rows are
  z_a(c, ξ) = ⟨Φ(a)(ψ_a c), Φ(a)(ξ)⟩. Then J_ba = J¹_ba × A_ba with A_ba = agree(Φ(b), Φ(a)) ([O3] Q6).
- *Read coordinates.* For a vertex v, j ≥ 2 and ζ ≤ h_v(j−1) := ht_{j−1}(v):
  - ξ^v_ζ is the ζ-th element of pred_{j−1}(v) ∪ {v};
  - y^j_v(ζ) := e^{j−1}_v(ξ^v_ζ) = ρ̄(ξ^v_ζ, v) < ω_{j−1} is the *read coordinate*.

  The copy clause is R_j(v)(ζ) = 2·R_{j−1}(v)(y^j_v(ζ)) + 1.
- *The pair.* Fix an H-edge x < α with lev(x, α) = m + 1 ≥ 2 and put r := ρ̄(x, α). Since ρ < ω_i iff ρ̄ < ω_i
  (i ≥ 1), r ∈ [ω_m, ω_{m+1}). Also x <_{m+1} α, so pred_{m+1}(x) = pred_{m+1}(α) ∩ x ([S] Claim 4.0(ii)).
- *The zone* ([F13] I4, last paragraph; [R] 3D.5):
  - (i) the copy part of P_{m+1}: positions ζ ≤ min(h_x(m), h_α(m)). Here x and α are <_m-incomparable. A common
    node ξ has ρ̄(ξ, x) < ω_m ≤ r, so it lies in Inc. The other positions read different nodes.
  - (ii) blocks P_j with j ≥ m + 2: positions ζ < h_x(j−1) whose common node ξ = ξ^x_ζ = ξ^α_ζ lies in
    Inc(x, α) = {ξ < x : ρ̄(ξ, x) ≤ r}.
  - (iii) first coordinates c ∈ Δ′ = {c < x : ρ(c, x) ≤ ρ(x, α)}.
  - (iv) [R]'s incoherent old layers (R-data). These are not treated here.
- An agreement point of J_xα in the zone is *accidental* ([F13] I4′, I5).
- *Literal (Acc_m)* ([F13] I5): for the Opponent's labelling, every top has ≤ ℵ_m same-label targeted level-(m+1)
  arms with no accidental point.
- *Literal (Clean_m)* ([F13] I6): for every labelling, the stars have ℵ_{m+1} arms with no accidental point. This is
  the Row-side negation at a single m.
- *The echo* ([F13] I5; ADG 3.1): υ_v(0, ζ) = E^m_v(ζ) for ζ ∈ P_{m+1} and m ∈ I, and 0 elsewhere. E^m_v depends only
  on π_m(v). With pinning, a same-label pair is unseparated by υ on block m+1 iff
  A ∩ P_{m+1} ⊆ agree(E^m_x, E^m_α).

### 11.2 Tagging neutralises the echo on block m+1

**Definition.** Φ^t is defined as Φ (with E, as in Lemma 8.1), except that for m ∈ I and ζ ≤ h_v(m):

  R^t_{m+1}(v)(ζ) = 2·⟨R^t_m(v)(y^{m+1}_v(ζ)), E^m_v(ζ)⟩ + 1.

All copy clauses copy the tagged blocks. E^m_v is defined on all of ω_{m+1}, for [G] 8.6's E and for 8.21A's E^F.
The tagged realisation rows keep an **untagged first component**:

  z^t_a(c, ξ) = ⟨Φ(a)(ψ_a c), Φ^t(a)(ξ)⟩.

**Lemma 11.2 [PROVED].**
- (a) For each j there is p_j: ω → ω with R_j(v)(ζ) = p_j(R^t_j(v)(ζ)) for all v and ζ. Hence
  A^t_uv := agree(Φ^t u, Φ^t v) ⊆ A_uv for all u, v, and J^t_uv = J¹_uv × A^t_uv ⊆ J_uv.
- (b) Lemma 8.1(a), (b) hold for Φ^t. Every window and commitment bound proved for the π-rows holds for the tagged
  rows: 8.9(c), [U] Proposition 9.1 / (W), and [G] 8.19A. Theorem 8.6 holds verbatim, and so do Corollaries 8.2 and
  8.17B. So Row wins 𝔖^{0,T} with the tagged rows wherever it wins with the π-rows, with targets the H-neighbours. New
  dangerous pairs can appear only off H, which is harmless for targets ⊆ T^H.
- (c) For every pair u < v and every m ∈ I: A^t_uv ∩ P_{m+1} ⊆ agree(E^m_u, E^m_v).
- (d) So on the tagged rows, the echo, and every first reply of the form υ_v(0, ζ) = g_m(ζ, E^m_v(ζ)) on P_{m+1}
  (m ∈ I) that is vertex-independent off {0} × ⊔_{m∈I} P_{m+1}, leaves every pair unseparated. So R^{echo} = R^0.

*Proof.*
- (a) Induction on j.
  - Base: p_0 = p_1 = id, since R_0 = R_1 = 0 in both families.
  - Heights, read coordinates and upper parts are the same in Φ and Φ^t.
  - Define p_j(2n) = 2n. Define p_j(2⟨a, t⟩ + 1) = 2·p_{j−1}(a) + 1 if j = m + 1 with m ∈ I, and
    p_j(2a + 1) = 2·p_{j−1}(a) + 1 otherwise. This is well defined because ⟨·,·⟩ is a bijection ω × ω → ω.
  - By induction, R_{j−1}(v)(y) = p_{j−1}(R^t_{j−1}(v)(y)). So p_j carries the tagged copy value to the untagged
    one, and the even values are unchanged.
  - Agreement of Φ^t at a coordinate of P_j therefore implies agreement of Φ there.
  - The first components are the same. So J^t = {(c, ξ) : c ∈ J¹, ξ ∈ A^t} ⊆ J.
- (b) Each of these statements is an upper bound on A or on J, or is about labels, heights, π and
  S_xα = {ζ > max heights : d- and E-agreement}. S_xα is computed on the upper parts, which are unchanged.
  - The first components are unchanged, so the pinning fold Φ(v)(ψ_v 0) is unchanged.
  - Lemma 8.1(a)'s Φ(u) ≠ Φ(v) transfers by (a).
  - Targets are the H-neighbours. Every H-edge is dangerous for both row families, since its window is ≤ ℵ_lev < η.
  - A commitment W ⊇ J_xα also contains J^t_xα. So no move becomes faulty.
- (c) Let ζ ∈ P_{m+1} with Φ^t(u)(ζ) = Φ^t(v)(ζ). Both values are then even or both odd.
  - Even: both are upper values 2⟨d^{m+1}_ζ(·), E^m_·(ζ)⟩, so the E-components agree.
  - Odd: both are tagged copy values, so the tags E^m_u(ζ) and E^m_v(ζ) agree.
- (d) A point (0, ζ) ∈ J^t with ζ ∈ P_{m+1} has ζ ∈ A^t, so E^m_u(ζ) = E^m_v(ζ) by (c). If the pair is unpinned
  (first components differ at c = 0), no point with c = 0 lies in J^t. Off these points the reply does not depend
  on the vertex. ∎

*Meaning.*
- The echo bites only where the rows carry agreement that is not E-agreement. Row can remove all such agreement
  from block m+1 at no cost.
- For [F13] I4's E, with F(β) = z^{(m)}_β ∘ b on the transport club, agree(E^m_β, E^m_θ*) is b⁻¹[J_βθ*], up to at
  most the point ζ = β. So every point of A^t ∩ P_{m+1}, below the heights included, is an absolute pull-back point
  of J_βθ*. It is the same point for the arm and for the top. [F13] I4's pattern argument (I3(b) with (M^{≤2}))
  therefore covers all of A ∩ P_{m+1}, not only the coherent part.
- For the tagged rows, the block-(m+1) part of [R] (R1.3) and of [F13] I4′'s residue falls under the pull-back
  part. This is as SKETCH as I4 itself. [R] (R1.2) concerns old layers and parity cones and is not touched.
- ADG Proposition 3.1 is consistent with this. It bites only when |A ∩ (P_m ∪ P_{m+1})| ≥ ℵ_m. With [F13] I4's E,
  tagged level-(m+1) H_m-edges have |A ∩ P_{m+1}| < ℵ_m.

### 11.3 Literal (Acc_m) always holds

**Lemma 11.3 [PROVED; ZFC + CH, and LIT-ρ for (c)].** Let Φ be any row family of Theorem-B type, tagged or not,
with realisation rows z. Let k be any labelling. Put k′(0) = a private value, and for v ≥ 1

  k′(v) = ⟨k(v), the first component of z_v at c = 0, ⟨Φ(v)(0_{P_j})⟩_{j≥2}⟩.

Here Φ(v)(0_{P_j}) is the *actual* row value at position 0 of P_j, that is, R^t_j(v)(0) for tagged rows. Folding
the untagged values would not do, because p_j is not injective. This has ≤ |ran k| · ℵ1 values (CH). Let b < a, b ≥ 1, have k′(b) = k′(a).
- (a) For every j ≥ 2, (0, 0_{P_j}) ∈ J_ba. Here 0_{P_j} is position 0 of block P_j.
- (b) If lev(b, a) = m + 1, the point (0, 0_{P_{m+1}}) lies in zone (i) as defined positionally in 11.1. So literal
  (Acc_m) holds for k′ at every m ≥ 1, and no same-label level-(m+1) arm is clean. Under [F13]'s node-based wording
  ("Inc in blocks ≥ m+1"), (b) can fail at <_m-roots x, where position 0 of P_{m+1} is x's self-read. (c) gives
  literal (Acc_m) in either reading.
- (c) Let α be a top and let X_α be the set of its same-label level-(m+1) arms x. Then (0, 0_{P_{m+2}}) is a zone-(ii)
  accidental point of (x, α) for all but ≤ ℵ_m + 1 of the x ∈ X_α. So literal (Clean_m) fails at every m, even for
  tagged rows, and even if zone (i) is excluded.

*Proof.*
- (a) Equal first components at c = 0 give 0 ∈ J¹_ba (pinning, [R] 3C.8(b)). Equal values R_j(·)(0) give
  0_{P_j} ∈ A_ba.
- (b) 0 ≤ h_v(m) for every v, so position 0 of P_{m+1} is a copy position for both x and α.
- (c) Let x ∈ X_α with pred_{m+1}(x) ≠ ∅.
  - Then ξ_0 := min pred_{m+1}(x) = min pred_{m+1}(α), and position 0 of P_{m+2} reads the common node ξ_0.
  - By Lemma 11.4, ξ_0 ∉ Inc(x, α) for at most ℵ_m such x.
  - At most one x ∈ X_α has pred_{m+1}(x) = ∅: such an x is the T_{m+1}-root below α, namely min pred_{m+1}(α).
  - By (a), position 0 of P_{m+2} is in A. ∎

**Corollary 11.3′ [PROVED modulo Theorem 8.6 and [G] 8.15(e)].** In L[K][G_P × G_R], and in W_η[P^η × R^η] of
𝔻4 at η = ℵ_ω, let Row play the tagged π-rows with targets the H-neighbours. Let k″ be any labelling that refines
k′ of 11.3.
- (i) Literal (Acc_m) holds for k″ at every m ≥ 1.
- (ii) The echo leaves every same-label targeted pair unseparated (11.2(d)).
- (iii) By Theorem 8.6, that is (UC^E) for every labelling, which holds verbatim for Φ^t by 11.2(b): some top has
  ℵ_{m+1} same-label targeted arms with windows ≤ ℵ_m. So k″ is not sparse on R^{echo} in [O]'s sense, and
  Theorem M does not apply.

So "(Acc_m) at all large m ⇒ the Opponent wins" cannot be proved through the echo. In the literal reading the
implication is worse than unproved.
- Literal (Acc_m) is available for every labelling refinement.
- Read as a schema over all row families of Theorem-B type, the implication is therefore equivalent to "the
  Opponent wins 𝔊^{T,W}_η against every such fixed row family".
- For [F13]'s intended scope (I4's rows), it is equivalent to the Opponent beating those rows.
- Either way it is no dividing line. Against the tagged π-rows, the echo does not even give Theorem M, because
  𝔖^{echo,T} = 𝔖^{0,T} there and Row wins the latter. [F13] I5's other half, "failure at infinitely many m ⇒ Row wins",
has a hypothesis that never holds (11.3(b), (c), under the only coherent reading, in which the Opponent chooses
the labelling; k′ works at all m at once). The conditional of [F13] I6 is vacuous as stated: (Clean_m) concerns
I3(b)'s stars per task, and 11.3(c) applies to them.

### 11.4 The incoherent zone is generic from the top

**Lemma 11.4 [PROVED from LIT-ρ: (2.5) and injectivity of ρ̄(·, α)].** Let ξ < α. The set of x ∈ (ξ, α) that are
coherent at ξ, that is, with ρ̄(ξ, x) > ρ̄(x, α), is contained in {x < α : ρ̄(x, α) < ρ̄(ξ, α)}. Hence it has size
≤ |ρ̄(ξ, α)| + ℵ0. If ξ <_{m+1} α, this is ≤ ℵ_m.

*Proof.* If ρ̄(ξ, x) > ρ̄(x, α), then (2.5) gives ρ̄(ξ, x) = ρ̄(ξ, α), so ρ̄(x, α) < ρ̄(ξ, α). The map x ↦ ρ̄(x, α) is
injective on α, so fewer than |c|⁺ values of x have ρ̄(x, α) < c. If ξ <_{m+1} α, then ρ̄(ξ, α) < ω_{m+1}. ∎

*Consequences.*
- For every N ⊆ pred_{m+1}(α) with |N| ≤ ℵ_m, all but ≤ ℵ_m arms x are incoherent at every node of N ∩ x.
- For every level-(m+1) arm x, pred_m(x) ⊆ Inc(x, α), because ρ̄(ξ, x) < ω_m ≤ r there.
- So "designated arms with no accidental agreement on the incoherent zone" ([F13] I4′ end) cannot be obtained by
  choosing arms that are coherent at prescribed nodes. It must come from the *rows* disagreeing at cross reads.
- The Opponent's folds force agreement at fixed positions (11.3). Literal cleanliness is therefore impossible, and
  only harmless accidental points can be tolerated. 11.5 says which points are harmless.

### 11.5 Forced points are absorbed

**Lemma 11.5 [PROVED].** Let k be a labelling with values < ω_n (n ≥ 2). For each label value κ, let X_κ ⊆ {0} × η
be a set of positions with |X_κ| ≤ ℵ_{n−2}. Typically X_κ is the set at which κ folds the row values, so that
k(b) = k(a) = κ forces X_κ ⊆ J_ba. A fold of z↾X that realises all patterns costs ω^{|X|} values, so it fits below
ω_n only if |X| ≤ ℵ_{n−2}. Let υ be any first reply, and put k^υ(v) = ⟨k(v), υ_v↾X_{k(v)}⟩.
- Then k^υ < ω_n (after coding), since ω1^{ℵ_{n−2}} = ℵ_{n−1} (GCH).
- Every k^υ-same-label pair with label κ has υ_b↾X_κ = υ_a↾X_κ, so it is unseparated by υ at every point of X_κ.
- A star for k^υ is a star for k.
- 8.9(c) / (UC^E) applied to k^υ gives stars at every level m ≥ max(1, n).

*Proof.* X_κ ⊆ D_1 ⊆ D_v for v ≥ 1, and vertex 0 keeps a private label. The value count is GCH (CH when n = 2).
Same k^υ-label implies same k-label. n_0(k^υ(α)) ≤ n. ∎

*Meaning* (rewritten after the referee; the first version was false).
- Agreement forced by the labelling at label-fixed positions of size ≤ ℵ_{n−2}, such as the points of 11.3, is
  absorbed. Row refines its labels by the first reply there without raising the level of its stars above n.
- **11.5′ (forced points can move) [PROVED; the referee's counterexample].**
  - Let the labelling fold R_{m+1}(v)↾Y for a fixed Y ⊆ P_{m+1} with |Y| ≤ ℵ_{n−2}.
  - Take a same-label level-(m+1) pair and a block-(m+2) position ζ whose common node ξ ∈ Inc(x, α) has
    ρ̄(ξ, x), ρ̄(ξ, α) ∈ Y and the folded values at these two coordinates equal.
  - Then the copy clause puts ζ into A, with different reads. That is a live-accidental point (11.6, (ii*)) at a
    position that depends on the pair, and k^υ does not absorb it.
  - The number of such ζ is ≤ |Y|, by injectivity of e^{m+1}_x. So their size is bounded, but their positions are
    not fixed.
- Cheap agreement also comes from structural constants: P_0 and P_1 are ≡ 0, and [G] 8.6's E is 0 below π.
- Forced points that move with the pair, and fixed sets of size ℵ_{m−1} or ℵ_m at level m + 1, are not absorbed.
  On the pull-back part the latter are the business of [F13] I3(b). Everything else belongs to 11.6's residue.

### 11.6 What is left, stated correctly [HOPE]

Use the tagged rows. For a level-(m+1) H-edge (x, α), call p ∈ J^t_xα **live-accidental** if one of the following
holds:
- (ii*) p = (c, ζ) with ζ ∈ P_j, j ≥ m + 2, in zone (ii), and the reads differ: ρ̄(ξ, x) ≠ ρ̄(ξ, α);
- (iii*) c ∈ Δ′ with ψ_x(c) ≠ ψ_α(c);
- (iv*) p is in an incoherent old layer of [R].

**(Acc*) (Theorem M's hypothesis).** There are a labelling k < η and a first reply υ with two properties:
- for every top a and every n, at most ℵ_n same-label targeted pairs (b, a) with |J_ba| ≤ ℵ_n are unseparated by υ;
- no same-label targeted pair unseparated by υ has an empty window.

With υ unrestricted this is only a restatement: by [R] Lemma 3.1 and Theorem M it is equivalent to the Opponent
beating the fixed rows. Its content lies in a restriction of υ, for example to υ^G below.

The natural candidate is υ^G_v(0, ζ) = G(j, y^j_v(ζ)) on copy positions ζ ∈ P_j, with G: ω × η → ω1.
- It separates no coherent read.
- It separates a live-accidental point (ii*) iff G separates the two read coordinates.
- Two corrections to [F13] I5 are needed.
  - The count is by window size over all levels together, not "≤ ℵ_m per level m+1". A level-(m′+1) pair with a
    window ≤ ℵ_n counts at n, for every m′ ≥ n.
  - Folds make windows large (≥ |X|) for all same-label pairs. This handles only small n.

**(Clean*_m) (a form sufficient for Row, given [F13] I3–I4).** For every labelling and first reply υ, some top has ℵ_{m+1} same-label targeted
level-(m+1) arms with two properties:
- every live-accidental point of (x, α) is either unseparated by υ or lies in a label-fixed set X with
  |X| ≤ ℵ_{m−2} (absorbed, 11.5);
- the replies match on the pull-back part ([F13] I3(b), I4).

With 11.2–11.5 and [F13] I3–I4 this is the honest form of [F13] I6's conditional [SKETCH].

*Remarks.*
- For tagged rows, the cross reads in block m+2 compare R^t_{m+1}(x)(y_x) with R^t_{m+1}(α)(y_α), where y_x ≠ y_α
  are both ≤ r < ω_{m+1}. Their tags are E^m_β(y_x) and E^m_θ*(y_α): two matrix rows read at *different*
  coordinates. This is exactly [F13] I6's "shifted (Diff)" question. [HEURISTIC] It has a counting difficulty.
  - The shifts are σ_x = ρ̄(·, α) ∘ ρ̄(·, x)⁻¹ on Inc(x, α). A star has one per arm, ℵ_{m+1} in all; I have not
    shown that they are pairwise distinct.
  - They are defined from ρ, which [F13] I6 places after A(θ) ("the ψ-maps are defined at η, after A(θ)").
  - A (Diff)-type genericity controls ≤ θ = ℵ_m fixed shifts. So I6 may need a new idea, not just a shifted (Diff).
- With [G] 8.6's E (E_β(ζ) = 0 for ζ ≤ β), the tags of cross reads below β and θ* are both 0, and tagging does not
  help in zone (ii).
- I could neither refute (Acc*) nor prove it for υ^G. In the Lemma 3.1 form of [R], the Opponent needs a choice
  e ↦ j(e) of live-accidental points such that each E_j is ℵ1-chromatic. The obvious proper colouring of E_j, by the
  read coordinate, uses ℵ_{m+1} colours. A countable-to-one transversal is blocked at a top whose arms' live points
  all lie in one set of size ℵ_m. Nothing I found shows that such tops must exist, or that they can be avoided.

### 11.7 Verdict on (Acc_m)

- **Literal (Acc_m): decided.** It is true at every m ≥ 1, in ZFC, for every row family of Theorem-B type, in L[K]
  and in W_η[P^η × R^η]. It suffices to fold position 0 of every block (11.3). In particular, literal (Clean_m) is
  false at every m (11.3(c), 11.4). As a dividing line it is degenerate.
- **The implication (Acc_m) ⇒ Opponent wins, via the echo: refuted** for the tagged π-rows (11.2, 11.3′), modulo
  Theorem 8.6 as refereed ([G] 8.12, 8.15).
- **What survives is narrower than [F13] says.** It is cross-read agreement (natural, or forced through the copy
  clause) at moving points in blocks ≥ m+2, in Δ′ and in the old layers:
  - the echo and all E-reading replies on block m+1 are neutralised by tagging (11.2);
  - forced points at label-fixed positions are absorbed (11.5), but forced points can also move with the pair (11.5′);
  - the count must be by window size (11.6).
- (Acc*) and (Clean*_m) are open. Estimates (HOPE level): the Opponent wins through (Acc*) 20%; Row obtains
  (Clean*_m) at infinitely many m 30%; the rest is undecided by these means.
- §7's (Rev)(ii) is superseded by (Acc*), which counts by window size and not by level.

### 11.8 A conditional removal of zone (ii): specialising tags

This was written after 11.0–11.7 had gone to the referee, and is covered by the second referee pass (§11.9).

**(Spec⁻_m).** There is q_m: λ → ω_{m+1} such that for every vertex v and every d < ω_{m+1},
|{ξ ∈ pred_{m+1}(v) : q_m(ξ) = d}| ≤ ℵ_{m−1}. This holds, with fibres ≤ 1, if the tree T_{m+1} = (λ, <_{m+1}) is
special, that is, a union of ℵ_{m+1} antichains.

**Definition (q-tags).** Let q_{m′}: λ → ω_{m′+1} (m′ ∈ I) be maps in the model where Theorem 8.6 and 11.2(b) are
used. Modify Φ^t in every block P_j. Every copy position ζ ≤ h_v(j−1), with node ξ = ξ^v_ζ, gets the uniform format
2·⟨a, code(τ^j_v(ξ))⟩ + 1, also when τ = ∅. Here a is 11.2's copy datum (for j = m + 1 this includes 11.2's
E^m-tag, nested in a fixed way), and

  τ^j_v(ξ) := ⟨(m′, E^{m′}_v(q_{m′}(ξ))) : m′ ∈ I, m′ + 1 < j, ξ ∈ pred_{m′+1}(v)⟩.

The tuple is finite (m′ ≤ j − 2), so it is coded in ω. All copy clauses copy the q-tagged blocks, and the first
components are unchanged. As in 11.2(a), a map p′_j strips the extra components. So 11.2(a)–(d) carry over:
agreement and windows only shrink.

**Lemma 11.8 [PROVED, given the q_{m′}; no injectivity is used for (a)].** Let (x, α) be an H-edge with
lev(x, α) = m + 1 and m ∈ I, for the q-tagged rows. Put β = π_m(x) and θ* = π_m(α).
- (a) If ζ ∈ A_xα ∩ P_j is a zone-(ii) position with node ξ, then q_m(ξ) ∈ agree(E^m_β, E^m_θ*).
- (b) Assume (Spec⁻_m). Let N*(α, β) be the set of ξ ∈ pred_{m+1}(α) with q_m(ξ) ∈ agree(E^m_β, E^m_θ*). Then
  |N*(α, β)| ≤ ℵ_{m−1} · |agree(E^m_β, E^m_θ*)|. The zone-(ii) agreement nodes of every level-(m+1)
  H-neighbour x < α with π_m(x) = β lie in N*(α, β).

*Proof.*
- (a) Zone (ii) has j ≥ m + 2, so m + 1 < j. The node ξ lies in Inc(x, α) ⊆ pred_{m+1}(x), because
  ρ̄(ξ, x) ≤ r < ω_{m+1}. Also pred_{m+1}(x) = pred_{m+1}(α) ∩ x, so ξ ∈ pred_{m+1}(α).
  - So both τ^j_x(ξ) and τ^j_α(ξ) have an entry with index m.
  - Agreement at ζ gives equal values. Both are copy values, since both are odd, so the tuples are equal.
  - The entries carry their indices, so the entries with index m are equal: E^m_x(q_m ξ) = E^m_α(q_m ξ).
  - E^m_v depends only on π_m(v).
- (b) Fibres of q_m on pred_{m+1}(α) have size ≤ ℵ_{m−1}. Combine this with (a) and with
  pred_{m+1}(x) ⊆ pred_{m+1}(α). ∎

*Meaning* [SKETCH, as [F13] I4 itself].
- For [F13] I4's E, agree(E^m_β, E^m_θ*) is b⁻¹[J_βθ*], up to one point. So under (Spec⁻_m), all zone-(ii)
  agreement of a whole star sits at nodes of the top's branch whose q_m-values are pull-back points of J_βθ*.
- The map ξ ↦ b(q_m(ξ)) is absolute, so it is the same for the arm and for the top.
- Its fibres are small if b is injective (unchecked). Then the pattern p_v(d) := (the replies at the ≤ ℵ_{m−1}
  nodes of pred_{m+1}(v) over d, in all blocks) is θ-valued for each first coordinate. Across c ∈ J¹ this needs
  I4's square form (M^{≤2}).
- *Gap (referee P2-2).* fibre_x(d) = fibre_α(d) ∩ x is only an initial segment of the top's fibre, so I3(b)'s
  equality matching does not apply as written. Two repairs may work:
  - a prefix version of I3(b);
  - a tail-of-arms argument: |N*| ≤ ℵ_m, so N* ∩ sup(arms) lies below all late arms.
- The exceptional point ζ = β leaves ≤ ℵ_{m−1} nodes, depending on (α, β), that are not pull-back points.
- Subject to these points, [F13] I3(b) / I4 would match the replies on zones (i) and (ii) together. Zones (iii)
  and (iv) would be left.
- This covers 11.5′'s moving forced points too: they are zone-(ii) agreement points, so they lie in N*(α, β).
- Zone (iii) is not handled. Δ′ ⊇ pred_m(x), and a tag on the first component at c cannot carry the index m of
  the pair, because c lies in pred_{m′+1}(x) for all large m′. A tag of depth N (entries m′ ≤ ℓ(c, a) + N) leaves
  the residue Δ′ ∩ pred_{m−N}(x), which is small but moves with the arm.
- So, minus zones (iii) and (iv), the incoherent-zone question reduces, modulo I3(a), (M^{≤2}) and the pattern
  SKETCH with the gap above, to (Spec⁻_m) for infinitely many m. This is a sufficient condition, not an
  equivalent one, and it is a statement about the ρ-trees alone.

**Remark 11.8′ (a necessary condition) [PROVED].** (Spec⁻_m) implies that T_{m+1} has no chain of order type
ω_{m+2}.

*Proof.* Let C be such a chain. For c ∈ C, C ∩ c ⊆ pred_{m+1}(c), so every fibre of q_m meets C ∩ c in ≤ ℵ_{m−1}
points. Since ω_{m+2} is regular and > ℵ_{m−1}, every fibre meets C in ≤ ℵ_{m−1} points. So
|C| ≤ ℵ_{m+1} · ℵ_{m−1} < ℵ_{m+2}, a contradiction. ∎

I do not know whether the ρ-trees T_{m+1}, of L[K]'s □_{ℵ_ω} or of 𝔻4's, have chains of order type ω_{m+2}, or
whether they are special [open]. *Answered in §12:* they have no such chains, in ZFC (12.3), and (Spec⁻_m) fails
for the generic □ (12.4). Row might instead force q_m together with π_m in R^η. An online specialisation
needs room at nodes whose branch has already used many values; this is unchecked.

### 11.9 Referee record (Phase 2)

**Referee P2-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 17:44–17:56 CET). It was given the PROVED
items of §§10–11.7 and all the sources.
- 10.1: HOLDS. Nit: "an analogue of 8.21D", not "8.21D in general form". Applied.
- 11.2 (a)–(c): HOLD.
  - Fixes applied: the base case p_0 = p_1 = id; "targets ⊆ H-neighbours" in (b).
  - The referee noted that the untagged first component is a legal move, and that tagging it would also work.
- 11.2 (d): HOLDS WITH FIX. The reply must be vertex-independent off {0} × ⊔P_{m+1}, and the unpinned case needs
  a line. Applied.
- 11.3: HOLDS WITH FIXES, all applied:
  - the fold must use the actual (tagged) values;
  - vertex 0 gets a private label;
  - ZFC + CH, with LIT-ρ in (c);
  - (b) is positional; at <_m-roots it can fail under the node-based wording, while (c) works in either reading.
- 11.3′: HOLDS, modulo 8.6/8.15(e). The "equivalent to" sentence now says it is a schema over row families; "never
  holds" is correct under the coherent reading.
- 11.4: HOLDS.
- 11.5: the lemma HOLDS (vertex-0 fix applied). Its "Meaning" FAILED: the copy clause lets folds force agreement at
  positions that move with the pair. The referee's counterexample is now 11.5′, and 11.0, 11.6 and 11.7 are
  weakened accordingly.
- Overclaims, all corrected:
  - 11.2's title and "zone (i) removed", now "neutralises E-reading replies";
  - (R1.2), now "not touched";
  - "needs a first reply that reads the read coordinates", now marked heuristic;
  - (Acc*) is a restatement of Theorem M's hypothesis unless υ is restricted, and it now has the empty-window
    clause;
  - "I6 needs", now "may need";
  - "Equivalently", now "In particular".
- No PROVED core failed.

**Referee P2-2** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 17:57–18:02 CET). It was given §11.8, §11.1,
§11.2 and 11.5′, and the sources.
- q-tags keep 11.2(a)–(d): HOLDS WITH FIXES, all applied: the uniform format 2⟨a, code(τ)⟩ + 1; copy clauses copy
  the q-tagged blocks; q_{m′} lies in the relevant model.
- Lemma 11.8(a): HOLDS. The index sets are equal because of the agreement; the proof uses only ξ ∈ pred_{m+1}(x).
- Lemma 11.8(b): HOLDS. "Arm" now reads "level-(m+1) H-neighbour".
- Remark 11.8′: HOLDS.
- The coverage of 11.5′ holds as an inclusion; that these points are absorbed is only SKETCH.
- Overclaims, all corrected:
  - 11.0's "fibres on every branch", now "on every pred_{m+1}(v)";
  - the 8.6-E caveat;
  - "becomes (Spec⁻_m)", now "reduces, modulo …, sufficient only";
  - the prefix gap in the pattern argument (fibre_x(d) is an initial segment of fibre_α(d));
  - θ-valued only per first coordinate;
  - the exceptional point ζ = β;
  - the injectivity of b is unchecked.

# Phase 3 (1 Jan 2027, from about 18:05 CET)

The brief had three parts.
- (1) Decide (Spec⁻_m) in L[K] and in W_η[P^η × R^η] of 𝔻4. Say exactly which chains Remark 11.8′ means, compare
  them with the classical □-trees and with Corollary 8.4, and say whether a □-argument rules them out.
- (2) If (Spec⁻_m) holds, close 11.8's two gaps.
- (3) Fold in [F14] J5/J8 only if they change (Acc*).

Δ′ (zone (iii)) and the old layers (zone (iv)) are not treated here; they go to p1175reply and a Fable round.

Sources added:
- [H] = ../../p1175h/README.md: Lemma 7.6 (parametrised stabilisation), Corollary 8.4 (= [G] Corollary 8.11,
  non-specialness) and Theorem 8.3 ((Q-lev⁺)).
- [F] = ../../p1175f/README.md: Definition 5.0 and Lemmas 5.5–5.6.
- [F14] = p1175ideas/IDEAS-FABLE14.md: J5, J7 and J8. Unrefereed.

## 12. (Spec⁻_m) and the ρ-trees T_{m+1}

### 12.0 Results

- **12.3 (no long chains) [PROVED; ZFC].** For every ⊑-coherent C-sequence, and so for every □_{ℵ_ω}-sequence in
  every model, T_{m+1} has no chain of order type ω_{m+2}.
  - The argument uses the coherence of the □_{ℵ_ω}-sequence itself at a point of cofinality ω_{m+2}. No
    □_{ω_{m+1}} is involved.
  - So the necessary condition of 11.8′ always holds and gives no information.
- **12.4 (¬(Spec⁻_m), strong form) [PROVED modulo [H] Lemma 7.6, [F] 5.5(a) and 5.6, and LIT-ρ (b)].** The models
  are L[K][G_P], L[K][G_P × G_R] and W_η[P^η × R^η] (η = ℵ_ω). Let m ≥ 1. Then every q: λ → ω_{m+1} has a fibre
  that meets some pred_{m+1}(z) in ℵ_{m+1} points.
  - So (Spec⁻_m) fails, and so does every version with fibres < ℵ_{m+1}.
  - Corollary 8.4 is the case "fibres ≤ 1".
  - In L[K][G_P], (Spec⁻_m) also fails directly by Theorem 8.3 (12.4′). In general, (Spec⁻_m) refutes (Q-lev⁺)
    at level m.
- **12.5 (consequences for 11.8).**
  - 11.8(b) is vacuous in both models, and item (2) of the brief is moot.
  - One variant is unrefuted: a top-local form that Row's fusion would have to secure [HOPE, about 10%].
  - The ω_{m+2}-valued "height tag" that escapes 12.4 is already present: it is 11.2's tag one level up. It
    helps only through π_{m+1}-agreement, which the targets T^M do not control.
- **12.6 ([F14] J5/J8).** (Acc*) is unchanged.
  - J5 adds a concrete reply component υ^ψ to the natural candidate for (Acc*). It acts only on zone (iii).
  - J8 (a) is a statement about first coordinates and about positions named in advance. In zone (ii), 11.3(c) and
    11.5′ give agreement that folds force.

### 12.1 Which trees and which chains

- *Data.*
  - λ = ℵ_{ω+1}, and C⃗ = ⟨C_α : α < λ⟩ is the □_{ℵ_ω}-sequence from which the rows are read.
  - In L[K][G_P] and in W_η[P^η × R^η], C⃗ is P-generic: a ⊑-coherent C-sequence with otp(C_α) ≤ ℵ_ω ([F] Definition 5.0).
    That is, C_{α+1} = {α}, C_δ is club in δ for limit δ, and C_δ′ = C_δ ∩ δ′ for δ′ ∈ acc(C_δ).
  - ρ is Todorcevic's walk function, given by the walk formula of [R] 3C.2.
- *Tree order.* For i ≥ 1, ξ <_i v iff ξ < v and ρ(ξ, v) < ω_i. So pred_i(v) = {ξ < v : ρ(ξ, v) < ω_i}.
  - By LIT-ρ (b) and (c), <_i is a tree order, and pred_i(v) is a chain.
  - By LIT-ρ (a), |pred_i(v)| ≤ ℵ_i. So ht_i(v) = otp(pred_i(v)) < ω_{i+1}, and T_i = (λ, <_i) has height ≤ ω_{i+1}.
  - The ordinals < ω_i form a trunk ([S] Lemma 5.3).
  - In the generic, the height of T_{m+1} is exactly ω_{m+2}, by the raise lemma [F] 5.5(b).
- *The index set.* (Spec⁻_m) and 11.8′ concern T_{m+1} on all of λ, the whole vertex set. There is no restriction
  to stages of a fusion, and no other index set.
- *Chains.* A chain is a set B ⊆ λ with ρ(b, b′) < ω_{m+1} for all b < b′ in B. On a chain, <_{m+1} agrees with the
  ordinal order. Every chain below a node lies in pred_{m+1} of that node, so chains have order type ≤ ω_{m+2}.
  11.8′ is about chains of order type exactly ω_{m+2}, that is, cofinal branches.
- *The classical trees* (recalled from memory and not checked; no web).
  - Todorcevic's □-tree is T(ρ) = {ρ(·, β)↾α : α ≤ β < λ}, ordered by end-extension. It has height λ and levels
    of size ≤ ℵ_ω, and under □_{ℵ_ω} it is a special λ-Aronszajn tree.
  - T_{m+1} is a different object. It has height ω_{m+2} < ℵ_ω and λ nodes, so some level has size λ (λ is
    regular).
  - T_{m+1} = ⋃_{ν<ω_{m+1}} T^ν, where T^ν is given by ρ ≤ ν and has height ≤ (|ν| + ℵ0)⁺ ≤ ω_{m+1}.
  - T_{m+1} is special with ℵ_{m+2} colours, trivially: v ↦ ht_{m+1}(v) is injective on chains.
  - With ℵ_{m+1} colours it is not special in the generic (Corollary 8.4).
- *Summary.* In the generic, T_{m+1} is a wide tree of height ω_{m+2} with the following properties:
  - it has no cofinal branch (12.3, ZFC);
  - it is not ℵ_{m+1}-special (Corollary 8.4);
  - it is not even "< ℵ_{m+1}-to-one on branches" (12.4).

### 12.2 Walking through a limit

**Lemma 12.2 [PROVED from the walk formula and [R] 3C.2(b); referee P3-1: HOLDS].** Let C⃗ be any ⊑-coherent C-sequence with walk
function ρ, and let δ < β with δ a limit ordinal. There is ε < δ such that ρ(α, β) ≥ ρ(α, δ) for every α ∈ (ε, δ).

*Proof.*
- *Monotonicity along walks.* For α < β, the walk formula gives ρ(α, β) ≥ ρ(α, min(C_β ∖ α)). Here min(C_β ∖ α)
  exists because C_β is cofinal in β. Let β = β′_0 > β′_1 > … > β′_k = α be the walk from β to α, with
  β′_{i+1} = min(C_{β′_i} ∖ α). Then ρ(α, β) ≥ ρ(α, β′) for every β′ on it.
- *The walk to δ.* If β = δ, take ε = 0. Otherwise let β = β_0 > β_1 > … > β_n = δ (n ≥ 1) be the walk from β to δ,
  with β_{i+1} = min(C_{β_i} ∖ δ). It is finite, because C_{β_i} ⊆ β_i.
  - Let i < n. Then β_i > δ and C_{β_i} is closed in β_i.
  - If C_{β_i} ∩ δ is unbounded in δ, then δ ∈ acc(C_{β_i}) ⊆ C_{β_i}, so β_{i+1} = δ and i = n − 1.
  - Let I = {i < n : C_{β_i} ∩ δ is bounded in δ}. Then I ⊇ {0, …, n − 2}.
  - Put ε = max({sup(C_{β_i} ∩ δ) : i ∈ I} ∪ {0}). This is a finite maximum of ordinals < δ.
- Fix α ∈ (ε, δ). For i ∈ I, C_{β_i} ∩ [α, δ) = ∅. So, if the walk from β to α is at β_i, its next step is
  min(C_{β_i} ∖ α) = min(C_{β_i} ∖ δ) = β_{i+1}. By induction, the walk from β to α passes through β_0, …, β_{n−1},
  and also through β_n = δ if n − 1 ∈ I.
  - *n − 1 ∈ I.* Then δ is on the walk, so ρ(α, β) ≥ ρ(α, δ).
  - *n − 1 ∉ I.* Then δ ∈ acc(C_{β_{n−1}}), so by coherence δ ∈ C_{β_{n−1}} and C_{β_{n−1}} ∩ δ = C_δ, that is,
    δ ⊴ β_{n−1}. By [R] 3C.2(b), whose proof uses only the walk formula, ρ(α, β_{n−1}) = ρ(α, δ). Since β_{n−1} is
    on the walk, ρ(α, β) ≥ ρ(α, δ). ∎

This is the standard fact that walks to points just below a limit δ pass through δ or through a point that
coheres with δ.

### 12.3 No chains of type ω_{m+2}

**Theorem 12.3 [PROVED; ZFC; referee P3-1: HOLDS].** Let C⃗ = ⟨C_α : α < θ⟩ be any ⊑-coherent C-sequence with walk function ρ, and let
μ be an infinite regular cardinal. There is no B ⊆ θ with sup B < θ, of order type μ⁺, such that ρ(b, b′) < μ for
all b < b′ in B.

In particular, with μ = ω_{m+1} and θ = λ: T_{m+1} has no chain of order type ω_{m+2}. Here sup B < λ is
automatic, because λ is regular and > ℵ_{m+2}. This holds for every □_{ℵ_ω}-sequence, in L[K], L[K][G_P] and 𝔻4
alike.

*Proof.* Suppose B = {b_ξ : ξ < μ⁺}, listed increasingly, is such a set.
- *Notation.* Put γ = sup B < θ, and γ_ζ = sup_{ξ<ζ} b_ξ for limit ζ < μ⁺.
  - Then cf(γ) = μ⁺ and cf(γ_ζ) = cf(ζ).
  - Also γ_ζ ≤ b_ζ < γ.
  - ζ ↦ γ_ζ is strictly increasing, continuous and cofinal in γ.
- *(1) If cf(ζ) = μ, then otp(C_{γ_ζ}) = μ.*
  - Apply Lemma 12.2 with δ = γ_ζ and β = b_ζ (trivial if b_ζ = γ_ζ). It gives ε < γ_ζ.
  - For every ξ < ζ with b_ξ > ε (all large ξ): tp(C_{γ_ζ} ∩ b_ξ) ≤ ρ(b_ξ, γ_ζ) ≤ ρ(b_ξ, b_ζ) < μ. The first
    inequality is a term of the walk formula.
  - The b_ξ are cofinal in γ_ζ, so otp(C_{γ_ζ}) = sup_ξ tp(C_{γ_ζ} ∩ b_ξ) ≤ μ.
  - C_{γ_ζ} is club in γ_ζ, which has cofinality μ. So otp(C_{γ_ζ}) has cofinality μ, and it is ≥ μ.
- *(2) Two such points on one ladder.*
  - acc(C_γ) is club in γ, since cf(γ) > ω. So Z = {ζ < μ⁺ limit : γ_ζ ∈ acc(C_γ)} is club in μ⁺.
  - S = {ζ < μ⁺ : cf(ζ) = μ} is stationary in μ⁺. Pick ζ_1 < ζ_2 in Z ∩ S, and put δ_i = γ_{ζ_i}.
  - By coherence, C_{δ_i} = C_γ ∩ δ_i. By (1), both have order type μ.
  - But δ_1 ∈ C_γ ∩ δ_2. So otp(C_γ ∩ δ_2) ≥ otp(C_γ ∩ δ_1) + 1 = μ + 1. This is a contradiction. ∎

*Remarks.*
- The hypothesis sup B < θ is needed. On θ = ω_1 with all ladders of type ω, ρ < ω on all of ω_1. But no coherent
  C_{ω_1} extends that sequence: this is (2) for μ = ω.
- I expect 12.3 to be folklore. It is the usual observation that one □-ladder cannot pass through two points whose
  ladders have the same order type. I did not check the literature.
- *Answer to the brief's question.* A □-argument does rule out ω_{m+2}-chains. It is a □_{ℵ_ω}-argument: it uses
  only ⊑-coherence at one point γ of cofinality ω_{m+2}. It holds in ZFC, for the generic □ and for any
  fine-structural □ alike. So Remark 11.8′'s necessary condition is always met, and (Spec⁻_m) has to be decided by
  other means (12.4).

### 12.4 (Spec⁻_m) fails in both models

**Proposition 12.4 [PROVED modulo [H] Lemma 7.6 (refereed GS-R4, F-R1), [F] 5.5(a) and 5.6 (refereed), LIT-ρ (b),
and the < λ-closure of R ([H] 7.5(b)); referee P3-1: HOLDS].** Let V be a GCH ground in which [F] 5.1–5.6 hold, for example L[K] or W_η. Let W = V[G_P] or V[G_P × G_R],
where P = P^{ℵ_ω} and R = R^{ℵ_ω}. This includes L[K][G_P], L[K][G_P × G_R] and 𝔻4's W_η[P^η × R^η] at η = ℵ_ω.
V* and W_η⁺ are not covered: the later forcings (for example P_Λ^η) may add new maps q: λ → ω_{m+1} (referee P3-1).

Let m ≥ 1, with Lemma 7.6 applied at level m, as in Theorem 8.3 and Corollary 8.4. Then for every q: λ → ω_{m+1}
in W there are z < λ and d < ω_{m+1} with

  |{v ∈ pred_{m+1}(z) : q(v) = d}| = ℵ_{m+1}.

*Proof.* Let p ⊩ q̇: λ → ω_{m+1}. Conditions are those of P (or of P × R), and γ_r is the top of r.
- *Pairs and the value set.*
  - Use pairs t = (r, y) with y ≤ γ_r, ordered by (r′, y′) ≤ (r, y) iff r′ ≤ r and y ≤_{m+1} y′. These are the
    triples of Lemma 7.6 without thresholds, as in Corollary 8.4.
  - Put U(t) = {d : some r′ ≤ r and v with y <_{m+1} v ≤ γ_{r′} have r′ ⊩ q̇(v) = d}. U is monotone.
  - The ℵ_{m+1} single-bit maps F_d(t) = {0} if d ∈ U(t), and ∅ otherwise, are monotone with values in P(ω_m).
    Lemma 7.6 gives t* = (q*, y*) ≤ (p, γ_p) with y* = γ_{q*} that is stable for every F_d. So U(t′) = U(t*) for all
    t′ ≤ t*.
  - U(t*) ≠ ∅. Attach at y* ([F] 5.5(a)) to get a top v with ρ(y*, v) = 0, and decide q̇(v). Fix d ∈ U(t*).
- *The chain.* We build (r_ξ, y_ξ) ≤ t* with y_ξ = γ_{r_ξ} for ξ ≤ ω_{m+1}, and nodes v_ξ for ξ < ω_{m+1}.
  - Start with r_0 = q* and y_0 = y*.
  - *Successor.* Stability gives d ∈ U(r_ξ, y_ξ). So there are r′ ≤ r_ξ and v_ξ with y_ξ <_{m+1} v_ξ ≤ γ_{r′} and
    r′ ⊩ q̇(v_ξ) = d.
    - Attach at v_ξ ([F] 5.5(a)): r_{ξ+1} ≤ r′ with top y_{ξ+1} > γ_{r′} and ρ(v_ξ, y_{ξ+1}) = 0.
    - By LIT-ρ (b), ρ(y_ξ, y_{ξ+1}) ≤ max(ρ(y_ξ, v_ξ), ρ(v_ξ, y_{ξ+1})) < ω_{m+1}.
    - Also y* ≤_{m+1} y_ξ <_{m+1} y_{ξ+1}, so (r_{ξ+1}, y_{ξ+1}) ≤ t*.
  - *Limits λ′ < ω_{m+1}.* Proceed as in Lemma 7.6 (B). Take the union of the P-parts, with top
    y_{λ′} = sup_{ξ<λ′} y_ξ and ladder C_{y_{λ′}} = {y_ξ : ξ < λ′}, and the union of the R-parts.
    - This is [F] 5.6 with D = ∅. Its hypotheses are (i) the successor bound and (ii) that earlier limit ladders
      are the sets of earlier tops.
    - It gives y_ξ <_{m+1} y_{λ′} for all ξ < λ′, so the pair is ≤ t*.
  - *The top at ω_{m+1}.* Proceed as in Lemma 7.6 (C). Put z = sup_ξ y_ξ, with ladder E = {y_ξ : ξ < ω_{m+1}}, and
    let r_z be the union. 7.6 (C)'s ρ-bound gives y_ξ <_{m+1} z for every ξ.
- *Count.* For ξ < ω_{m+1}:
  - ρ(v_ξ, z) ≤ max(ρ(v_ξ, y_{ξ+1}), ρ(y_{ξ+1}, z)) < ω_{m+1}, so v_ξ ∈ pred_{m+1}(z);
  - r_z ≤ r′ ⊩ q̇(v_ξ) = d;
  - the v_ξ are distinct, since y_ξ < v_ξ < y_{ξ+1}.

  So r_z forces that the d-fibre of q̇ meets pred_{m+1}(z) in ℵ_{m+1} points. Since p was arbitrary, this holds in
  W. ∎

- The R-parts enter only through unions of ≤ ℵ_{m+1} conditions, which R allows, as in Lemma 7.6.
- To refute (Spec⁻_m) alone, a chain of length ω_m suffices; its top is then an [F] 5.6 limit. The stable t* still
  comes from Lemma 7.6, whose proof uses its own step (C) (referee P3-1).

**Remark 12.4′ (the direct route in L[K], and what (Spec⁻_m) contradicts) [PROVED; referee P3-1: HOLDS].** Let c: λ → ω_{m+1}. If some
α has ℵ_m level-(m+1) H-neighbours x < α with c(x) = c(α), then the fibre of c meets pred_{m+1}(α) in ≥ ℵ_m points,
because lev(x, α) = m + 1 gives x <_{m+1} α ([H] proof of Theorem 8.3).
- So Theorem 8.3 ((Q-lev⁺), in L[K][G_P] and L[K][G_P × G_R]) with c = q_m refutes (Spec⁻_m) directly.
- Equivalently (the contrapositive), in any model, (Spec⁻_m) refutes (Q-lev⁺) at level m.
- In W_η[P^η × R^η], Theorem 8.3 is not proved ([H] §8.4's scope note). There, Proposition 12.4 is the route.

*In L[K] itself*, the project's rows are read from the generic C⃗ of L[K][G_P] (GUESS Remark 2.4, [H] §8.2). A
non-generic □_{ℵ_ω}-sequence of L[K], such as L's fine-structural one, is not covered by 12.4. For it, (Spec⁻_m)
is open. But the capture theorems Row uses (8.9(c), F.4, 8.17B) rest, as far as I can see, on the stabilisation of Lemma 7.6 (not rechecked here), that is,
on the generic. Proposition 12.4 is the same stabilisation applied to q. A Row route that needs (Spec⁻_m) would
have to redo the capture machinery for a non-generic □.

### 12.5 Consequences for 11.8, and item (2)

- Lemma 11.8(a) is unconditional and stands. 11.8(b) assumes (Spec⁻_m), which is false in L[K][G_P(×G_R)] and in
  W_η[P^η × R^η]. The reduction "zone (ii) reduces to (Spec⁻_m)" is therefore a reduction to a false statement.
- Item (2) of the brief is conditional on (Spec⁻_m), so it was not attempted: neither the pattern step nor the
  prefix gap. The prefix gap (fibre_x(d) = fibre_α(d) ∩ x) was specific to 11.8's use of q-fibres.
- The q-tagged rows are still legitimate rows (11.2(a)–(d) carry over); they just do not give the bound.
- *Why not a larger range.* 11.8(a) needs q_m(ξ) ∈ dom E^m = ω_{m+1}.
  - The escape from 12.4 is a map with values in ω_{m+2}, such as the height ht_{m+1}, which is injective on chains.
  - But the copy position ζ in block m+2 is the height of its node ξ^v_ζ in T_{m+1}. So the "height tag"
    E^{m+1}_v(ht_{m+1} ξ) is 11.2's tag one level up, and it is already present when m + 1 ∈ I.
  - It gives A ∩ P_{m+2} ⊆ agree(E^{m+1}_x, E^{m+1}_α). That set depends on π_{m+1}(x) and π_{m+1}(α), about which
    the level-(m+1) targets T^M say nothing.
  - A useful version would need level-(m+1) arms whose π_{m+1}-values are also H_{m+1}-adjacent to the top's
    (two-level adjacency), and with one common π_{m+1}-value per star. [HOPE; not examined.]
- *The surviving variant.* (Spec^{fus}_m): for every labelling, Row's fusion can be run so that its top α and
  every arm's β = π_m(x) satisfy |N*(α, β)| ≤ ℵ_m, with N* as in 11.8(b). [HOPE, about 10%.]
  - 12.4 does not refute this. It is a density argument in which the refuter builds the chain, while in the game
    Row builds the tops.
  - Against it: stability (12.4's first step) makes every value of U* recur above every node in every extension.
    So Row would have to choose its witnesses so as to avoid recurring q-values, in place of 8.24H's
    least-witness rules.
  - Also, D_{βθ*} = agree(E^m_β, E^m_θ*) depends on θ*, which is fixed last. The fibres of q_m on pred_{m+1}(α)
    can all have size ℵ_{m+1}, and then any non-empty D gives |N*| = ℵ_{m+1}.
- *No direct Opponent use.* q_m is Row's object. To exploit a fat fibre, an Opponent would fold q_m into the
  labels. That raises n_0 above m, and Row moves to higher levels. A label < η can fold q_{m′} only for boundedly
  many m′.

### 12.6 [F14] J5 and J8, and (Acc*)

(Acc*) (11.6) quantifies over all first replies υ, so no new reply changes it as a statement. Only its natural
candidate changes.
- *J5.* Take υ^ψ_v(c, ξ) = G(ψ_v(c)) when ψ_v(c) ∈ P_0 ∪ P_1, with G: P_0 ∪ P_1 → ω_1 injective. This is possible
  because |P_0 ∪ P_1| = ℵ_1.
  - υ^ψ separates every pair that has a J5 point, that is, a (c, ξ) ∈ J with ψ_x(c) ≠ ψ_α(c) and both values in
    P_0 ∪ P_1. This holds for any rows, since Row cannot tag ℵ_1 coordinates injectively with ω values.
  - So the natural candidate for (Acc*) becomes υ^G ⊕ υ^ψ. It acts on zone (iii) only. Whether J5 points occur on
    most arms is p1175reply's computation on Δ′, and is not done here.
  - Against the 8.24A rows, such points refute Clean for that arm outright. Against (Acc*) they count only if they
    occur on all but ≤ ℵ_n arms with windows ≤ ℵ_n.
- *J8 (a)* says that no fold forces an accidental point in the zone. As argued there, it concerns first
  coordinates, and positions that a label would have to name in advance.
  - In zone (ii), folds do force agreement at Inc-positions: at a fixed position in 11.3(c), and at moving
    positions in 11.5′ (the fold of R_{m+1}↾Y turns a cross-row comparison into one inside a single ω-valued g on
    Y).
  - Whether these are (C1)-failures in 8.24D's chain sense depends on whether the two chains differ. I did not
    check this.
  - Neither point changes (Acc*).
- *J7.* 12.3 is ZFC. 12.4 holds in W_η[P^η × R^η] as well as in L[K][G_P], and it does not use REPLY 3D.2. The same holds for
  11.3, 11.4 and 11.5: ZFC or LIT-ρ facts, valid in W_η.

### 12.7 Verdict (Phase 3)

- *Which chains.* T_{m+1} = (λ, <_{m+1}) on the whole vertex set, with ξ <_{m+1} v iff ρ(ξ, v) < ω_{m+1}. Its
  chains have order type ≤ ω_{m+2}.
- *Long chains.* By 12.3 (ZFC, a □_{ℵ_ω}-coherence argument) there are none of type ω_{m+2}, for every
  □-sequence. So 11.8′ carries no information.
- *(Spec⁻_m).* It is FALSE in L[K][G_P], in L[K][G_P × G_R] and in W_η[P^η × R^η], in the strongest form: one fibre
  has ℵ_{m+1} points on one branch (12.4). It follows from the same stabilisation that gives Row its captures. For
  a non-generic □ it is open, and irrelevant to the current Row machinery.
- *11.8.* The route is closed as stated, and item (2) is moot. What is left is a top-local form [HOPE, about 10%],
  or a two-level-adjacency height tag [HOPE, not examined].
- *Estimates* (HOPE level, updated from 11.7):
  - Row obtains (Clean*_m) at infinitely many m: 25% (was 30%; one route closed).
  - The Opponent wins through (Acc*): 20% (unchanged; J5 adds a cheap reply on zone (iii), whose occurrence is
    open).

## 13. [F15] (In2): the □_{ℵ_m}-guided limit lemma (added to Phase 3 at about 18:25)

Source: [F15] = IDEAS-FABLE15.md, L1's inputs. (In2) is an input to the route "(Cap^{joint}_{<m}) ⇒ Row
wins". Only (In2) is treated here: the limit lemma and □_{ℵ_m} in 𝔻4. (In1), (In3) and Proposition L1 itself are
not. Notation: ⊑_m is the triple order refined by <_m, (q′, y′, g′) ⊑_m (q, y, g) iff q′ ≤ q, g′ ≥ g and
y ≤_m y′ (REPLY 3E.5″). Conditions are those of P = P^{ℵ_ω}, or of P × R, and γ_q is the top.

### 13.1 The limit lemma

**Lemma 13.1 ((Sq-F1_m)) [PROVED from the walk formula, LIT-ρ (b), [F] Definition 5.0, [S] Claim 4.0(ii) and the
< λ-closure of R; referee P3-1: HOLDS WITH FIXES, applied].** Let
m ≥ 1. Let D⃗ = ⟨D_θ : θ < ω_{m+1} limit⟩ be a □_{ω_m}-sequence: D_θ club in θ, otp(D_θ) ≤ ω_m, and
D_ζ = D_θ ∩ ζ for ζ ∈ acc(D_θ). Replace each D_θ by D_θ ∪ {0}; this keeps all three properties.

Let θ < ω_{m+1} be a limit, and let ⟨(q_ξ, b_ξ, g_ξ) : ξ < θ⟩ be triples with the following properties:
- (a) q_ξ′ ≤ q_ξ and g_ξ′ ≥ g_ξ for ξ < ξ′, and b_ξ = γ_{q_ξ} is strictly increasing;
- (b) ρ(b_ξ, b_ξ′) < ω_m for all ξ < ξ′ < θ, that is, the nodes form a <_m-chain;
- (c) at every limit ζ < θ: b_ζ = sup_{ξ<ζ} b_ξ, the P-part of q_ζ is ⋃_{ξ<ζ} q^P_ξ ∪ {(b_ζ, E_ζ)} with
  E_ζ = {b_ξ : ξ ∈ D_ζ}, and the R-part is the union.

Put b_θ = sup_{ξ<θ} b_ξ, E_θ = {b_ξ : ξ ∈ D_θ} and q_θ = ⋃_ξ q_ξ ∪ {(b_θ, E_θ)} (R-parts united), and
g_θ = sup_ξ g_ξ. Then:
- (i) q_θ is a condition, and q_θ ≤ q_ξ for every ξ < θ;
- (ii) ρ(b_ξ, b_θ) < ω_m for every ξ < θ, and ρ(b_0, b_θ) = 0;
- (iii) for every i ≥ m, pred_i(b_θ) = ⋃_{ξ<θ} (pred_i(b_ξ) ∪ {b_ξ}). In particular |pred_m(b_θ)| ≤ ℵ_m;
- (iv) (q_θ, b_θ, g_θ) ⊑_m (q_ξ, b_ξ, g_ξ) for every ξ < θ, provided g has coordinates only at i ≥ m, as in
  ∏_{i∈I_{m−1}} ω_{i+1}. Also (q_θ, b_θ, g_θ) ⊑_m t for every triple t with q_{ξ+1} ≤ q_t and
  y_t ≤_m b_{ξ+1} and g_t ≤ g_{ξ+1}, that is, (q_{ξ+1}, b_{ξ+1}, g_{ξ+1}) ⊑_m t. This covers [F15]'s t_ξ if the
  attach step keeps g.

So (a)–(c) hold again at θ + 1, with any successor step that keeps (b), and the recursion runs through every
θ < ω_{m+1}.

*Proof.*
- (i) *Condition.*
  - The P-parts end-extend one another, so their union is a ⊑-coherent C-sequence on [0, b_θ). Its domain
    is b_θ, since b_ξ = γ_{q_ξ} is cofinal in b_θ.
  - E_θ is cofinal in b_θ. It is closed in b_θ: ξ ↦ b_ξ is strictly increasing and continuous at limits, by (c).
    So the limit points of E_θ below b_θ are the b_ζ with ζ ∈ acc(D_θ), and these lie in E_θ because D_θ is
    closed.
  - Coherence: for ζ ∈ acc(D_θ), C_{b_ζ} = E_ζ = {b_ξ : ξ ∈ D_ζ} = {b_ξ : ξ ∈ D_θ ∩ ζ} = E_θ ∩ b_ζ, by (c) and
    D_ζ = D_θ ∩ ζ.
  - otp(E_θ) = otp(D_θ) ≤ ω_m ≤ ℵ_ω, and b_θ < λ.
  - The R-part is a union of < ℵ_{m+1} conditions, which R allows (R is < λ-closed, [H] 7.5(b)).
- (ii) *ρ-bound.*
  - *Case ξ ∈ D_θ.* Read the walk formula at (b_ξ, b_θ).
    - tp(E_θ ∩ b_ξ) = otp(D_θ ∩ ξ). This is < ω_m, because D_θ ∩ ξ is a proper initial segment of D_θ and
      otp(D_θ) ≤ ω_m.
    - min(E_θ ∖ b_ξ) = b_ξ, which contributes ρ(b_ξ, b_ξ) = 0.
    - The remaining terms are ρ(b_ξ′, b_ξ) for the finitely many b_ξ′ ∈ E_θ ∩ [η, b_ξ), where η is the last
      accumulation point of E_θ ∩ (b_ξ + 1), or 0. They are < ω_m by (b).
    - So ρ(b_ξ, b_θ) < ω_m. For ξ = 0, all three terms vanish, so ρ(b_0, b_θ) = 0.

    (The computation is that of [H] Lemma 7.6 (C), with D_θ in place of the index set. [F15] writes
    "ρ(b_ξ, b_θ) = otp(D_θ ∩ ξ)". That omits the finite tail terms; the bound is unaffected.)
  - *Case ξ ∉ D_θ.* ξ_1 = min(D_θ ∖ ξ) exists and ξ < ξ_1 < θ. By LIT-ρ (b),
    ρ(b_ξ, b_θ) ≤ max(ρ(b_ξ, b_ξ_1), ρ(b_ξ_1, b_θ)) < ω_m, by (b) and the first case.
- (iii) By (ii), b_ξ <_i b_θ for i ≥ m, so pred_i(b_ξ) = pred_i(b_θ) ∩ b_ξ ([S] Claim 4.0(ii)). Every element of
  pred_i(b_θ) is below some b_ξ. |θ| ≤ ℵ_m, and each |pred_m(b_ξ)| ≤ ℵ_m.
- (iv) q_θ ≤ q_ξ by (i), and b_ξ ≤_m b_θ by (ii). g_θ(i) = sup_ξ g_ξ(i) < ω_{i+1}, because θ < ω_{m+1} ≤ ω_{i+1}
  and ω_{i+1} is regular for i ≥ m. For t as stated, y_t ≤_m b_{ξ+1} <_m b_θ, and LIT-ρ (b) applies. ∎

- *The successor step in [F15].* s_{ξ+1} is an attach above t_ξ, and t_ξ ⊑_m s_ξ has ρ(b_ξ, y_{t_ξ}) = 0. So
  ρ(b_ξ, b_{ξ+1}) ≤ max(ρ(b_ξ, y_{t_ξ}), ρ(y_{t_ξ}, b_{ξ+1})) = 0, and (b) persists by LIT-ρ (b).
- The internal nodes of (In1)'s chains lie strictly between b_ξ and b_{ξ+1}. They are not of the form b_ζ, so they
  are never accumulation points of an E_θ.
- *Where [F] 5.6 stops.* [F] 5.6 at level m − 1 gives <_m-lower bounds only for lengths < ω_m, with all-earlier-tops
  ladders of type = the length. Lemma 13.1 reaches every length < ω_{m+1}, because the □_{ω_m}-ladders keep
  tp(E_θ ∩ b_ξ) < ω_m.

### 13.2 □_{ℵ_m} in 𝔻4

**Lemma 13.2 [PROVED modulo Jensen's theorem (V = L ⇒ □_κ for every uncountable κ) and [H] Lemma 3.4; referee P3-1:
HOLDS].** For
every m ≥ 1, □_{ℵ_m} holds in W_η, in W_η[P^η × R^η] (η = ℵ_ω), in W_η⁺, in V* and in every intermediate model of
𝔻4 over L⁻. It also holds in L[K] and its extensions L[K][G_P(×G_R)].

*Proof.*
- L⁻ = L_{κ0} ⊨ ZFC + V = L (κ0 is inaccessible in L, or L⁻ = L). So Jensen's theorem gives a □_{ω_m}-sequence
  D⃗ ∈ L⁻.
- By [H] Lemma 3.4, every intermediate model M of 𝔻4 has the cardinals of L⁻, so ω^M_m = ω^{L⁻}_m and
  ω^M_{m+1} = ω^{L⁻}_{m+1}.
- The clauses "D_θ is closed and unbounded in θ", "otp(D_θ) ≤ ω_m" and "D_ζ = D_θ ∩ ζ for ζ ∈ acc(D_θ)" are
  absolute between transitive models containing D⃗. The index set, the limit ordinals below ω_{m+1}, is the same in M. So D⃗ is a
  □_{ω_m}-sequence in M.
- This is [F]'s (H□) argument ("L's □_{ω_n}-sequences remain □_{ω_n}-sequences, since clubs, order types and
  the cardinals ω_n, ω_{n+1} are preserved"). For L[K] it is [F] Lemmas 6.1–6.2 ((H□) is preserved), followed by
  the same persistence under G_P × G_R, which preserves cardinals ([F] 5.1(c), [H] 7.5(b)). ∎

### 13.3 What 12.3 adds to L1

- *The system cannot be bounded.* [F15]'s system has the node set B = {b_θ : θ < ω_{m+1}} of the s_θ (q_{t_θ} ≤ q_{s_θ}),
  of order type
  ω_{m+1}, with ρ < ω_m on all pairs.
  - By Theorem 12.3 with μ = ω_m, no condition is below every t_θ. A lower bound r would have γ_r ≥ sup B and
    C_{sup B} ∈ r, and 12.3 applies to r's C-sequence.
  - So no generic filter contains the whole system either.
  - [F15]'s "the system has no lower bound and needs none" is therefore not a choice: any use of ω_{m+1} of the
    t_θ under one condition is impossible. L1 uses only t_{θ*}, so this is consistent with L1 as written.
  - The same fact explains |pred_m(z)| ≤ ℵ_m (REPLY 3E.5″, 3E.8G) at the level of chains.
- *The tail terms.* The correction in 13.1 (ii) changes no bound in [F15].
- *Not checked here:* (In1), (In3) (the Raise in ⊑_m, which [F15] ranks as the first risk), (M1), (M2), and
  Proposition L1 itself.
- *Verdict on (In2).* It HOLDS: Lemma 13.1 is PROVED, and □_{ℵ_m} holds in W_η and W_η[P^η × R^η] (13.2, modulo
  Jensen and Lemma 3.4). Its one inaccuracy, the tail terms of the ρ-formula, is harmless.

### 13.4 Referee record (Phase 3)

**Referee P3-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 18:28–18:36 CET). It was given §§12–13
and the sources.
- Lemma 12.2: HOLDS. Theorem 12.3: HOLDS; the use of sup B < θ and the ω_1 example are correct.
- Proposition 12.4: HOLDS, in W_η[P^η × R^η] as well. Fixes, applied:
  - the "ω_m-chain needs only 5.6" remark, since t* still comes from Lemma 7.6;
  - R's closure added to the modulo list;
  - "in 𝔻4" replaced by "in W_η[P^η × R^η]", because V* is not covered.
- Remark 12.4′: HOLDS. "Conversely" now reads "the contrapositive".
- Lemma 13.1: HOLDS WITH FIXES, applied: the g-clause in (iv), and R's closure. It confirms that [F15]'s
  "ρ = otp(D_θ ∩ ξ)" is wrong and only the bound holds.
- Lemma 13.2: HOLDS. "Δ_0" now reads "absolute".
- Non-PROVED parts: the hedges are adequate. Nits applied:
  - the height of T^ν;
  - some level of T_{m+1} has size λ;
  - B in 13.3 is the node set of the s_θ.
- Not verifiable by the referee: the claim in 12.4 that Row's capture theorems rest on Lemma 7.6. It is now marked
  "not rechecked".
- No PROVED core failed.

# Phase 4 (1 Jan 2027, from about 18:38 CET)

## 14. REPLY §3F refereed; (In1) cross-check

The coordinator's brief changed at about 18:40. p1175reply has proved (In1) (REPLY Corollary 3F.3) and (In3) at limit
stages (Proposition 3F.2, referee G). So §14 records my own derivation of (In1) only as a cross-check (14.1). Its main
part is an independent adversarial referee report on REPLY §3F (14.2). The question to check is whether the capture
uses any lower bound that 12.3 or 13.3 forbids.

Sources used:
- REPLY §3F, lines 2851–3000;
- GUESS 8.8;
- [COF] = ../../p1175h/notes/COF.md, Lemma 6.5 (the diagonal ladder);
- [FR] = ../../p1175h/notes/FREE.md §§5.3–5.5;
- my §§12–13.

Not re-read:
- [COF] 10.3 (Raise) beyond its quoted statement;
- SCP_δ;
- [F] 9.6's bookkeeping text.

### 14.1 Cross-check of (In1) (written before the change of brief; agrees with REPLY 3F.3)

- **(In1) = GUESS 8.8 at level m − 1 [PROVED; independent of REPLY 3F.3, same argument; referee P4-1: HOLDS WITH FIXES,
  applied].** It takes m ≥ 2; m = 1 would need 8.8's m = 0 remark ([F] 9.3), as REPLY 3F.3 says. The maps take
  values in P(ω_{m−1}), which step (A)'s count uses.
  - On nodes, ⊑_m is ≤_{m−1}, because both read y ≤_m y′.
  - ⊑_m carries g on I_m, and ≤_{m−1} carries it on I_{m−1} = I_m ∪ {m}.
  - *Padding.* Lift with g(m) := 0, and drop g(m) afterwards.
    - F′(u) := F(u⁻) is ≤_{m−1}-monotone.
    - If u is ≤_{m−1}-stable for F′, then u⁻ is ⊑_m-stable for F. Given s′ ⊑_m u⁻, re-attach g_u(m) to get
      u′ ≤_{m−1} u with u′⁻ = s′.
  - *Start at a top.* If y_t < γ_{q_t}, attach first (ρ = 0).
  - *The count at level m − 1 is exact.*
    - Step (A) ends with ℵ_m distinct elements of ω_{m−1}, which is impossible.
    - Step (B) has length ω_m, one step per map.
    - Step (C) uses a ladder of type ω_m with ρ(y_ξ, z) = max(ξ, tail) < ω_m.
    - The thresholds satisfy sup < ω_{i+1} for i ≥ m.
  - Lemma 13.1 is not needed.
  - All new nodes lie in (γ_{q_t}, y*], so [F15]'s internal nodes are strictly between b_θ and b_{θ+1}.
  - [F15]'s per-step count is ℵ_m:
    - J ∈ [D_θ]^{<ℵ_m} gives ℵ_m^{<ℵ_m} = ℵ_m choices;
    - p̄: Ω(J) → ω_m, with Ω(J) = J^{<ω} of size < ℵ_m, gives ℵ_m^{<ℵ_m} = ℵ_m choices (GCH, ℵ_m regular);
    - f < ω_m.
- **(In1⁺), values in P(ω_m) [PROVED from GUESS 8.8's proof, 13.1 and 13.2; referee P4-1: HOLDS; m ≥ 2].** In
  W_η[P^η × R^η], ≤ ℵ_m ⊑_m-monotone maps with values in P(ω_m) can be stabilised together, with the same
  conclusion. Only step (A) changes.
  - *(A⁺).* If no s ⊑_m t is stable for F, build a strict-decrease chain s_ν for ν < ω_{m+1}.
    - Start at a top: s_0 is an attach from t.
    - At a successor, some s′ ⊑_m s_ν with node y′ has F strictly smaller. Attach at y′, so ρ(y′, b_{ν+1}) = 0,
      and ρ(b_ν, b_{ν+1}) ≤ max(ρ(b_ν, y′), 0) < ω_m.
    - At limits θ < ω_{m+1}, take Lemma 13.1's lower bound with the □_{ω_m}-ladder {y_ξ : ξ ∈ D_θ}. Its hypotheses
      (a)–(c) hold by construction, and its (iv) gives s_θ ⊑_m s_ν. 13.1 is used at every limit, including θ < ω_m:
      F1_{m−1}'s all-earlier-tops ladders there would break (c) later.
    - This gives ℵ_{m+1} distinct elements of ω_m, which is impossible.
    - No lower bound at ω_{m+1} is needed.
  - *(B)–(E)* are unchanged at length ω_m.
  - *Meaning:* as far as stabilisation goes, [F15] could allow labels < ω_m. [F15]'s other reasons for labels
    < ω_{m−1} (3D.2's pred_i labels, the star level n_0 + 1) are not examined here.
- **Capacity [PROVED for 8.8-type chains, whose nodes are strictly increasing tops; referee P4-1: HOLDS WITH FIXES,
  applied].** To stabilise ℵ_{m+1} maps in ⊑_m, GUESS 8.8's step (C) needs one triple below a ⊑_m-chain of length
  ω_{m+1} with ℵ_{m+1} distinct nodes.
  - Its node would have ℵ_{m+1} <_m-predecessors. LIT-ρ (a) (|pred_m(z)| ≤ ℵ_m) already excludes that, and 12.3
    (μ = ω_m) excludes even the chain.
  - Taking ℵ_m maps per step does not help, since ω_{m+1} steps would still be needed.
  - A ⊑_m-chain whose node is eventually constant is not excluded, but 8.8's steps do not produce one.
  - So ℵ_m maps is the exact capacity of the method in ⊑_m, with values up to P(ω_m).
  - This is REPLY 3E.8G's |pred_m(z)| ≤ ℵ_m remark, as a statement about chains.
  - It does not refute the stability statement for ℵ_{m+1} maps.

### 14.2 Referee report on REPLY §3F

*Adversarial reading, with the walk formula recomputed at each step.*

**Lemma 3F.1 (staircase interface): HOLDS.**
- *(a)* Under (St), [LABEL] 4.2's formula gives ρ(y*_m, α_0) = max(m, tail). The tail terms are ≤ the consecutive
  values, which are 0, by LIT-ρ (b). So the value is < ω.
- *(b)* I checked the limit rule in [COF] 6.5 (ii): p_λ's ladder is {w_ν : ν < λ}, the set of all earlier tops. So
  min C_{w_λ} = w_0, and the walk formula gives ρ(w_0, w_λ) = 0.
  - ρ(α_0, w_0) = 0 is the attach at p_0.
  - Then ρ(y*_m, w_λ) ≤ max(ρ(y*_m, α_0), 0, 0) < ω, by LIT-ρ (b) along y*_m < α_0 < w_0 < w_λ.
- *(c)* Same argument, with C_α = {w_ν : ν < ℵ_ω} ([FR] 5.4, Top).
- *(d)* Its two inputs are exactly what §13 and 8.8 (E) supply.
  - ρ(b_0, b_θ) = 0 is the last clause of Lemma 13.1 (ii), which needs 0 ∈ D_θ.
  - ρ(b_θ, y_{t_θ}) = 0 is 8.8 (E) at level m − 1, with the start at a top (14.1).
  - Successor θ* is covered by LIT-ρ (b), as 3F.1 (d) says.

**Proposition 3F.2 ((In3) at limit stages): HOLDS, modulo its listed inputs.** I could not recheck [COF] 10.3 or
SCP_δ (e) beyond their quoted statements.
- *(1)* Correct, by 3F.1 (b).
- *(2)* (q, z′, g′) ⊑_m t*.
  - q ≤ p_ν ≤ r_δ ≤ q_{t*}, because the staircase continues from an attach below t_{θ*}. The discarded t_θ with
    θ > θ* play no role.
  - ρ(y*, z′) ≤ max(ρ(y*, w_ν), ρ(w_ν, z′)) < ω_m.
  - g′ ≥ g*.
- *(3)* Correct.
  - The witness v has z′ <_m v, so w_ν <_m v.
  - h_v(i) > h_{z′}(i) > h(i) holds on I_m, because <_m ⊆ <_i for i > m and [F] 4.1 (ii).
  - min C^{(i)}_{h_v(i)} > g′(i) ≥ h(i). So A^{<m} is large-min-C cofinal.
- *(4)* The membership fix is needed and sufficient.
  - θ* is fixed at the set-up in version (E), so it can go into x.
  - The patterns can be indexed by ordinals < ω_m through a ◁-least enumeration definable in M′^{(m+1)}.
  - Either route works.
- *(5) and (6)* Correct.
  - The witnesses of A^{<m} satisfy w_ν <_m x_ν by definition.
  - ρ(w_ν, w_{ν+1}) ≤ max(ρ(w_ν, x_ν), 0) < ω_m, which is [COF] 6.5 (i).
- *(7)* Correct.
  - y* <_m α by 3F.1 (c).
  - π_m(α) = θ* is forced by the top's R-part ([FR] 5.4 (4)).
  - ĝ dominates g*.
  - So ((κ, f*), p*) ∈ 𝒜(θ*) by membership alone.
- *(8)* Correct.
  - ρ(x_ν, α) ≥ tp(C_α ∩ x_ν) = ν + 1, and ν ≥ ω_m for ν ∈ B_m ([COF] 6.5 (d)).
  - ρ(w_{ν+1}, α) = max(ν + 1, ρ(w_ν, w_{ν+1})) < ω_{m+1}. I recomputed this from the walk formula: the last
    accumulation point of C_α at or below w_{ν+1} is w_ν, and the tail is {w_ν}.

**"Where the capture leaves ⊑_m": HOLDS.** For ν = μ + k, ρ(w_0, w_ν) is at most the maximum of the k consecutive
values, by LIT-ρ (b) from ρ(w_0, w_μ) = 0. Colour tasks and 8.25B's own tasks give only the bound < ω_{m+1} for
their steps. So the failure at successor stages is possible and not forced, as stated.

**The fix (all tasks at limit stages; null tasks at successors): HOLDS, modulo [F] 9.6's bookkeeping text (not
re-read).**
- [FR] 5.4's stage clauses are per stage. [COF] 6.5's hypotheses are (i) at every ν, which null attaches satisfy
  with ρ = 0, and (ii) at limits, which is unchanged.
- The recurrence of Remark 5.2 needs only one task per stage and ℵ_{m+1} distinct stages. Limit stages of B_m have
  order type ω_{m+1}, so this holds.
- The property "the task lies in M′_ξ with ξ ≤ its stage" survives, because ω_m + ω·ξ′ ≥ ξ′.
- One check for p1175reply: the (1, f) function tasks also move to limit stages. 6.5 (c) (heights) needs only that
  they are cofinal in each B_i, which they stay.

**Corollary 3F.3 ((In1)): HOLDS.** It agrees with my independent derivation (14.1), including the lifting
g(m) := 0 and the re-attachment of g(m) for stability.
- The R-factor R^{η,τ} needs only < λ-closure.
- Lemma 13.1 is not used, and is not needed.

**The Consequence paragraph: not refereed.** It rests on [F15] L1's Proposition, (M1)–(M2) for the fold-augmented
𝒜, 3E.11D and (IK^κ), which are outside this brief.

**The lower-bound question.**
- *No lower bound of [F15]'s system is used anywhere in §3F.*
  - The capture uses one triple t* = t_{θ*}. This exists because 13.1 supplies lower bounds at every limit
    θ < ω_{m+1}, and none at ω_{m+1} is needed.
  - It also uses Raise-extensions of the fusion's own conditions.
  - The fusion's limits are [COF] 6.5 (ii), not triple lower bounds.
- *No long <_m-chain arises.* For limits μ < ν, w_μ ⊴ w_ν, so ρ(w_μ, w_ν) = otp(C_{w_μ}) = μ by REPLY 3C.2 (d).
  - So the stage nodes w_μ with μ ≥ ω_m are pairwise <_m-incomparable.
  - The ℵ_{m+1} limit stage nodes and arms lie in the <_m-cone above y*. That is a cone, not a chain.
  - No node acquires more than ℵ_m <_m-predecessors. The arms are not in pred_m(α), since ρ(x_ν, α) ≥ ω_m.
- So 12.3 and 13.3 impose nothing on §3F, and 12.4 (non-specialness) is irrelevant to it.
- The one place where an ω_{m+1}-long <_m-chain exists is [F15]'s system itself. It is never bounded, and by 13.3
  it cannot be.

**Verdict.** 3F.1 HOLDS, 3F.2 HOLDS (modulo its list), the successor remark HOLDS, the fix HOLDS, and 3F.3 HOLDS.
No step needs a lower bound that §§12–13 exclude.

### 14.3 Referee record (Phase 4)

**Referee P4-1** (blind; Claude Opus 5.5; read-only, no web; 1 Jan 2027, about 18:44–18:47 CET). It checked the
three PROVED bullets of 14.1.
- (In1) = 8.8 at level m − 1: HOLDS WITH FIXES, applied. The fixes are the m-range (m ≥ 2) and an explicit value
  range P(ω_{m−1}).
- (In1⁺): HOLDS. The presentational fixes are applied: the start at a top, the successor bound ρ < ω_m (not 0), and
  13.1 used at every limit.
- Capacity: HOLDS WITH FIXES, applied. The claim is now restricted to 8.8-type chains with distinct nodes.
  |pred_m(z)| ≤ ℵ_m already suffices, and 12.3 is stronger than needed.
- No PROVED core failed.

The report on REPLY §3F (14.2) is itself a referee verdict. It was not re-refereed.
