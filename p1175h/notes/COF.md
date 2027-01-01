# COF.md: the cofinality-θ machinery for #1175 at κ = ℵ1 (first case: η = ℵ_{ω1})

Written 1 Jan 2027. Labels: **PROVED** (complete argument here, or here plus a named refereed proof that is reused
verbatim and whose every cofinality-dependent step is re-checked here), **SKETCH**, **HOPE**. Referee record: §9.

Sources. [D] = p1175d/repo/README.md, [E] = p1175e/repo/README.md, [F] = p1175f/repo/README.md (the ¬(K) and
Theorem D paper at ℵ_ω), [U] = p1175U/U.md (Theorem 8.1, the reduction at cf ω), [R] = p1175reply/REPLY.md,
[Elc26] = the local copy p1175sing/ext/elc. LIT-ρ and LIT-LHR are as in [F, §3]; LIT-ρ is stated there for a
□_κ-sequence with κ an arbitrary infinite cardinal, and it is used here with κ = ℵ_δ.

Notation. θ = cf η always denotes the cofinality of the singular cardinal under study. The large regular cardinal
of [F] (for H(θ)) is renamed **Θ** here. Everything else is as in [F, §2] and [U, §1].

## 0. Summary

| item | status |
|---|---|
| §1: (K), (K′), χ(N_η) < η equivalence; label layer ⇔ χ(N_η) ≤ η (under □_η + GCH); strongly compact blocks; all at cf θ | **PROVED** (cofinality-free versions of [D, Thm 8.6], [E, Lemma 8.1–Cor 8.3, Prop 8.4]) |
| §1.3: what breaks at cf θ > ω | a list; the game itself does not change |
| §2: Theorem 8.1 of [U] at every singular η (θ phases instead of ω) | **PROVED** (modulo [U], with every cf-dependent step re-done) |
| §3: reply layer at cf θ: Engelking–Karłowicz holds for patterns of size < θ and fails at size θ; [R, Cor 3.4] at cf θ | **PROVED** |
| §4: the Magidor route of [E, §4]: without collapses, (K) holds at κ in V^{P_κ}, so the game route is dead there | **PROVED modulo one cited standard fact** (gap measurables survive) |
| §5: Theorem B at ℵ_δ (ω ≤ δ < ω2 limit; main case δ = ω1) | **PROVED** modulo LIT-ρ |
| §5: the product Q^J over J ⊆ [1, ω2): cardinals, cofinalities, GCH | **PROVED** |
| §5: Raise with |δ| coordinates; SCP_m⁺ (PROVED) and Theorem R_m for successor m < δ | **PROVED** modulo LIT-ρ, LIT-LHR |
| **Theorem 5.8: Con(GCH + ¬(K) at ℵ_{ω1})**, indeed at every ℵ_δ, δ < ω2 limit | **PROVED** modulo LIT-ρ, LIT-LHR |
| §6: SCP_δ (PROVED), staircase of length δ (new limit rule), diagonal ladder of type ℵ_δ | **PROVED** modulo LIT-ρ |
| **Theorem 6.6 (Theorem D at ℵ_δ): χ(N_{ℵ_{ω1}}) = ℵ_{ω1+1}** in L[K^{ω1}] | **PROVED** modulo LIT-ρ, LIT-LHR |
| Corollary 6.7: one GCH model L[K^{ω2}] with χ(N_η) = η⁺ and ¬(K) for **every** singular η < ℵ_{ω2} (cofinalities ω and ω1) | **PROVED** modulo LIT-ρ, LIT-LHR |
| Corollary 6.8: Row wins the label layer of 𝔊^{T,W}_{ℵ_δ} with the H-realisation rows, and (W) holds | **PROVED** modulo the same and [E, Lemma 8.2] |
| §10: **Theorem D and ¬(K) at every non-fixed point ℵ_δ** (|δ| < ℵ_δ), any cofinality, via a base j_0 | **PROVED** modulo LIT-ρ, LIT-LHR |
| §11: one product model for all singular η < ℵ_{ω_{n+1}} (Cor 11.1); **one model for all non-fixed-point singulars** below any bound (segment iteration, Thm 11.4): full support when no inaccessible is reached (R2), Easton support in general (Lemma 11.5) | **PROVED** modulo LIT-ρ, LIT-LHR (11.5: see R3 in §9) |
| §12: fixed points η = ℵ_η: three obstructions; Lemmas 12.2–12.4 (new predecessors cohere; closure bound, also with bounded fibres; pigeonhole against salting); **Theorem 12.10: Theorem B (windowed rows, agreement < η) at every fixed point that is not a limit of fixed points** (e.g. the least one; all have cf ω), under a hypothesis (A′) on H; a possible repair of (F2) (name-witnesses) | 12.2–12.4, 12.8–12.10 PROVED (12.9 after R4's repair); H with (A′) and χ(H) > η: done in §13 |
| §13: **Theorem D, ¬(K) and the label layer at every fixed point that is not a limit of fixed points** (e.g. the least one), and (Cor 13.5) **one model for every singular that is not a limit of fixed points**; capture on η-sized index sets via layered name-witnesses over §11's segments | **PROVED** modulo LIT-ρ, LIT-LHR (referee R5: see §9) |
| §13.6–13.15: limits of fixed points. **Window designs** (13.6); windowed Theorem B from any design (13.7); designs exist **iff cf η = ω and η is not a limit of weakly inaccessibles** (13.8: closure-point and Fodor obstructions, and a construction), so **Theorem B at every such fixed point** (13.9); forcing side: Raise with permuted positions (13.11), long layer decision (13.12), small parts at fixed-point coordinates (13.13), the model with singleton segments (13.14–13.15) | 13.7–13.9 PROVED modulo LIT-ρ (R6); 13.11 PROVED modulo LIT-ρ (R7); 13.12 PROVED; 13.13 PROVED, with the singleton-segment model by Lemma 13.15 (R8, R9); see the §13.16–13.17 row |
| §13.16–13.17: **Theorem D, ¬(K) and the label layer at every fixed point of countable cofinality that is not a limit of weakly inaccessibles** (e.g. the least limit of fixed points); SCP with name-valued tops at fixed-point coordinates (13.16); Cor 13.18 (one model): SKETCH | **PROVED** modulo LIT-ρ, LIT-LHR (R10); 13.18 SKETCH |
| §14: **fixed points of uncountable cofinality**: Remark 14.0 (Fodor: windows alone fail); hybrid designs with full blocks on a club (14.1–14.3); **Theorem 14.4: Theorem D, ¬(K) and the label layer at every singular fixed point of uncountable cofinality that is not a limit of weakly inaccessibles**; Lemma 14.5 (λ-strategic closure keeps χ > κ for graphs on λ vertices); **one model (Cor 13.18): 14.6 (full support), 14.8 (Easton, in L), 14.9 (V_κ^{L[K]}, κ the least inaccessible: every singular cardinal)** | PROVED modulo LIT-ρ, LIT-LHR (14.7–14.9 also modulo 11.5's Easton facts); referee R11 (§9): no error |
| §15: **the 𝔖^{0,T} layer (υ ≡ 0) at singular fixed points of uncountable cofinality** on the hybrid rows: free data in hybrid rows with level-exact arm windows (15.1; the full blocks add ≤ θ·ℵ_m = ℵ_m); F.4 there (15.2); late θ* (15.3; also at ℵ_δ and cf-ω fixed points); models (15.4): 14.4, the one models 14.6/14.8, and **every singular of V_κ^{L[K]}** and of 𝔻4 (with [FR], [FR2]); (SL^T) and TOWER 14.5 (15.5); what the full blocks change (15.6: nothing in the chain or the chromatic choice) | PROVED modulo FREE F.4's inputs, FREE2 D.1, D.2, D.4 (15.4(c′): FREE2 X.1's proof) and §14's list; referee R12 (§9): no failing step, fixes applied |
| §7: first analysis of general θ (superseded by §§10–12) | SKETCH / HOPE |

**Bottom line.** At cofinality ω1 the whole cofinality-ω chain now exists: Con(GCH + ¬(K)), Theorem D (the label
layer), (W), and the conditional Theorem 8.1. So ℵ_{ω1+1} is in exactly the same position as ℵ_{ω+1}: a killer
follows from a Row win of the reply layer (Q3*) at ℵ_{ω1}, nothing else. Moreover one model serves all singular
η < ℵ_{ω2} at once on the label side. Nothing about #1175 is settled: the reply layer is open at every cofinality.
**Added in phase 2 (§§10–12).** The same holds at every non-fixed point ℵ_δ (any cofinality; §10), and one model
(L extended by the segment iteration, Easton supports at inaccessible stages) has ¬(K), Theorem D and the label layer
at every non-fixed-point singular below any bound (§11). At fixed points η = ℵ_η, rows with agreement < η exist
when η is not a limit of fixed points (Theorem 12.10).
**Added in phase 3 (§13).** At every fixed point η that is not a limit of fixed points, (K) fails and Theorem D and
the label layer hold in a GCH extension of L (Theorem 13.4); one model does this for every singular that is not a
limit of fixed points (Corollary 13.5). The capture principle at η uses witnesses on index sets of size η, made
layered R_m-names over §11's segments. At limits of fixed points, §13.6–13.9 determine where windowed rows exist: exactly at the fixed points of
countable cofinality that are not limits of weakly inaccessibles. At the other fixed points no window design exists
(a closure-point obstruction and a Fodor obstruction). §13.11–13.17 then extend Theorem D, ¬(K) and the label layer
to **every fixed point of countable cofinality that is not a limit of weakly inaccessibles**. Still open: fixed
points of uncountable cofinality and limits of inaccessibles (a different row design is needed), and the
one-model version (13.18, SKETCH).
**Added in phase 4 (§14).** At fixed points of uncountable cofinality the rows use *hybrid designs*: the windows of
13.8(c) inside the intervals of a club of fixed points, and full [F]-blocks pred_b(v) at its limit points (Fodor
forces blocks of this kind, Remark 14.0). So Theorem D, ¬(K) and the label layer hold at **every singular cardinal
that is not a limit of weakly inaccessibles** (Theorem 14.4 with §§10, 13). One model does this for all of them
(Corollaries 14.6, 14.8); in particular V_κ^{L[K]}, κ the least inaccessible of L, is a GCH model in which **every
singular cardinal** has ¬(K), χ(N_η) = η⁺ and the label layer (14.9). Left on the label side: singular limits of
inaccessibles (13.8(b) holds for hybrid designs too). The reply layer is still open at every singular.
**Added in phase 5 (§15).** The 𝔖^{0,T} layer (υ ≡ 0; GUESS 8.6 / FREE F.4) also holds at singular fixed points of uncountable cofinality, on the hybrid rows with FREE2 D.1's colourings. With the late free value of GUESS 8.17B it holds too. The full blocks change neither the stabilisation chain nor the chromatic choice; they cost ≤ θ·ℵ_m = ℵ_m in the arms' windows (Lemma 15.1, Theorem 15.2, Corollary 15.3). (SL^T) is not needed; on the arms it holds anyway (Remark 15.5). With FREE and FREE2: Opponent has no winning strategy in 𝔖^{0,T}_η at every singular η of V_κ^{L[K]} and of 𝔻4 over L⁻ (15.4(d)); with R^ν in every X-slot of 𝔻4, Row's fixed moves win it at every singular (15.4(c′)). Referee R12: no failing step. The reply layer is still open everywhere.

## 1. Definitions at cofinality θ

### 1.1 Small-agreement graphs and (K)

A(μ, ν), N_η = ⋃_{ν<η} A(η, ν) = EH(η, ω) and the facts [D, Lemma 8.5(a), (b), (d), (e)] do not depend on
cofinality. Let η be a singular strong limit, θ = cf η.

- **(K) at η:** sup_{ν<η} χ(A(η, ν)) < η. **(K′) at η:** there is κ < η such that for cofinally many ν < η some
  μ ∈ (ν, η] has χ(A(μ, ν)) ≤ κ.

**Theorem 1.1 (= [D, Thm 8.6] at cofinality θ). PROVED.** (K′) ⇔ (K) ⇔ χ(N_η) < η. If they hold, Opponent wins
𝔊_η (and 𝔊^T_η, 𝔊^{T,W}_η) with labels alone, whatever the replies.

*Proof.* (K′) ⇒ (K) with the same κ: by [D, 8.5(b)] χ(A(η, ν)) ≤ χ(A(μ, ν)) ≤ κ for the given cofinal set of ν, and
by monotonicity in ν for all ν. (K) ⇒ χ(N_η) < η: let κ = sup_ν χ(A(η, ν)) < η. Split η into pieces P_ξ (ξ < θ) of
size η, pick ν_ξ increasing and cofinal in η, and proper colourings d_ξ: A(P_ξ, ν_ξ) → κ (A(P_ξ, ν_ξ) ≅ A(η, ν_ξ)).
Colour f by ⟨d_ξ(f↾P_ξ)⟩_{ξ<θ}. If f ≠ g get the same colour, then for every ξ, f↾P_ξ and g↾P_ξ are equal or agree
on ≥ ν_ξ points; so |agree(f, g)| ≥ sup_ξ ν_ξ = η and f, g are not adjacent in N_η. This uses κ^θ ≤ 2^{κ+θ} < η
colours (strong limit). χ(N_η) < η ⇒ (K′): A(η, ν) ⊆ N_η. The label strategy is [D, Thm 8.6, Step 3] verbatim (label
k_a = 1 + c(z_a↾D_1), c a proper colouring of N_η into < η colours; equal labels give |J_ba| = η); it uses no
cofinality. ∎

**Lemma 1.2 (= [D, Lemma 8.5(c)] at cofinality θ). PROVED.** Every subgraph of A(η, ν) (ν < η) on < η vertices is
countably chromatic; every subgraph on η vertices has χ ≤ θ.

*Proof.* The first part is [D, 8.5(c)] (fewer than η agreement sets of size < ν miss a coordinate). For the second,
write the vertex set as ⋃_{ξ<θ} X_ξ with |X_ξ| < η and colour f by (least ξ with f ∈ X_ξ, its colour in X_ξ). ∎

(At cf ω the second bound is ℵ0, which [D] uses as F8; at cf θ it is θ. It is used nowhere below.)

### 1.2 The game at cofinality θ

The games 𝔊_η ([D, §7.4]), 𝔊^T_η and 𝔊^{T,W}_η ([U, Def 1.1]) are defined for any singular η by the same words:
λ = η⁺ steps, D_a = a × η, rows z_a: D_a → ω, labels k_a < η, replies u_a: D_a → ω1, windows J_ba, matches with
|J_ba| < η, and (for 𝔊^{T,W}) targets T_a ⊆ a and commitments 𝒲_a ⊆ [D_a]^{<η} with |𝒲_a| ≤ η. **No clause
mentions cf η.** The "θ blocks of coordinates" enter only in proofs: in the phases of the trial (§2) and in the
block structure of the rows (§5, Theorem B_δ).

**Corollary 1.3 (= [E, Lemma 8.1, Lemma 8.2, Cor 8.3] at cofinality θ). PROVED** (modulo the ρ-characterisation of
□_η, exactly as [E, Lemma 8.2]). For every singular η: □_η ⇒ CI_η; under CI_η, rows z_a(c, ξ) = ⟨f_a(ψ_a(c)), f_a(ξ)⟩
realise N_η-edges as small windows; under CI_η + GCH, Opponent wins 𝔊_η with labels alone iff χ(N_η) ≤ η.

*Proof.* The three proofs in [E, §8] use only |ψ_b⁻¹[A]| ≤ |A|, LIT-ρ (a)–(c) for ρ: [η⁺]² → η (valid for □_η at
every infinite cardinal), the count (|A| + |Δ|)·|A| < η, and, for Cor 8.3(b), Theorem 1.1. None uses cf η. ∎

**Proposition 1.4 (= [E, Prop 8.4] at cofinality θ). PROVED.** If some κ ≤ η is ω1-strongly compact, then
χ(A(η, ν)) = ℵ0 for infinite ν < η, χ(N_η) ≤ 2^θ < η, and Opponent wins 𝔊_η with labels alone.

*Proof.* [E, Prop 8.4] uses only the < η part of Lemma 1.2 (F8 for subgraphs on fewer than κ ≤ η vertices) and then
Theorem 1.1 with κ′ = ℵ0, which now gives χ(N_η) ≤ ℵ0^θ = 2^θ < η. ∎

### 1.3 What changes at cofinality θ > ω (the list the rest of the file works through)

| place | at cf ω | at cf θ > ω | where handled |
|---|---|---|---|
| [U] graph order: tops | cf ω, ladder type η | cf θ (uncountable), ladder type η | §2 |
| [U] the false sentence of [Elc26] §1 | false | **true** (a countable set of first occurrences is bounded in a ladder of cofinality θ > ω); not needed anyway | §2 |
| [U] Lemma 6.1, phases | ω phases of length μ_n⁺ | θ phases, with limit phases | §2 (the only real change) |
| [D, Thm 8.6] Step 2 | κ^{ℵ0} colours | κ^θ colours | Theorem 1.1 |
| [D, 8.5(c)] (F8) on η vertices | ℵ0 | ≤ θ | Lemma 1.2 |
| [R, Lemma 3.2] Engelking–Karłowicz | fails for countable patterns | **holds** below θ, fails at θ | §3 |
| [Elc26] §10 (replies in η) | Opponent wins | Opponent wins (the proof uses δ = cf ν pieces) | cited |
| [F, Thm B] rows | ω blocks, block j copies block j−1 | δ blocks (i < δ); a **limit block** has no predecessor and copies through an injection of ω_i into all earlier blocks | §5.1 |
| [F, §6] product Q | ω factors | |δ| factors; ℵ_{j+1} for limit j needs the split argument | §5.2 |
| [F, Lemma 5.5] Raise | ω shifted blocks, ladder of type ω | one shifted block per coordinate, ladder of type δ, limit tops | §5.3 |
| [F, Thm 6.4] SCP_m⁺ | every m ≥ 1 | only m non-limit (|Q_{<m}| = ℵ_{m+1} at limit m); enough for ¬(K) | §5.4 |
| capture witnesses t ∈ ∏_{i∈I_n} ω_{i+1} lie in the ground | ω-sequences; Q is ω2-strategically closed | |δ|-sequences; fine while |δ| ≤ ℵ1; **fails for θ ≥ ω2** as written | §5, §7 |
| [F, Lemma 9.4] staircase | ω steps, no limits | δ steps; limit steps need extra ladder points y_λ | §6.3 |
| [F, Lemma 9.5] diagonal ladder | type ℵ_ω | type ℵ_δ, blocks B_n, n < δ | §6.4 |
| heights at the diagonal top | cf χ(i) = ω_i | cf χ(i) = cf ω_i, which is cf i ∈ {ω, ω1} at limit i (harmless, never used) | §6.2 |

## 2. Theorem 8.1 of [U] at every singular η

**Theorem 2.1 (Theorem 8.1 of [U] at cofinality θ). PROVED** (modulo [U], refereed there; every step of [U] that
depends on cofinality is re-done below). Let V ⊨ ZFC + GCH, η a singular cardinal of any cofinality θ, λ = η⁺,
Λ = λ⁺. If Row has a winning strategy in 𝔊^{T,W}_η in V, then the forcing P_Λ of [U, §4] (built with the graph order
Q_η of Definition 2.2 below) is < λ-strategically closed and Λ-Knaster, and in V[F]: cardinals, cofinalities and GCH
are those of V; there is a triangle-free graph G on η⁺ with χ(G) = η⁺; every subgraph of G with χ ≤ ℵ1, and every
subgraph on ≤ η vertices, is countably chromatic. So G has no subgraph of chromatic number exactly ℵ1, and η⁺ is
not a witness for κ = ℵ1 in V[F].

**Definition 2.2 (the graph order Q_η at cofinality θ).** As [U, Def 2.1], except that a *top* is a point y with
cf y = θ, a label p(y) and a ladder L_y ⊆ y, strictly increasing and cofinal, of order type η, with p(y) < min L_y.
Records (limit y with x_y of limit order type < η), marks (limits of uncountable cofinality), blanks (points that are
not limits of uncountable cofinality), tests, (L1), (L2) and (L3′) ("every mark carries a club with no record and no
top") are word for word [U]. So every limit of uncountable cofinality is a record, a mark or a top.

**The check, step by step.** I re-read [U, §§2–8] with θ in place of ω. The only uses of cofinality are:
- *[U, Def 2.1] "tops have cf ω"*: replaced above. (L3′) is still needed: a mark y with cf y > θ has clubs
  containing points of cofinality θ, which could be tops.
- *[U, Fact 2.2(c)] (appending)*: the new top b + η has cf(b + η) = cf η = θ, as Definition 2.2 requires; points of
  (ℓ_q, b] of cofinality θ are marks, not tops, so the club (ℓ_q, y) still has no record and no top. The rest of
  2.2 uses only (L1), (L2).
- *[U, Thm U1(a)]*: the case "β a blank or a mark" uses (L3′) when cf β > ω, and an arbitrary ω-sequence when
  cf β = ω; a limit of uncountable cofinality that is not a mark is a record or a top, and that case is treated
  separately there with no cofinality assumption. (b)–(d), Lemma 3.1: no cofinality is used.
- *[U, Lemma 4.4] (fusion)*: the new point ℓ* is a blank (cf δ = ω) or a mark (cf δ > ω), also when cf δ = θ; it is
  never a top. *[U, Lemmas 4.2, 4.3, 4.5–4.8]*: they use GCH in the forms (G1)–(G4) of [U, §1], which hold at every
  singular η under GCH (λ^η = (η⁺)^η = η⁺·2^η = λ, 2^ν < η and ω1^ν = ν⁺ for ℵ1 ≤ ν < η).
- *[U, §5] (the classification)*: Lemma 5.2 counts η·Σ_{W∈𝒲_a} ω1^{|W|} ≤ η requests (η strong limit); Lemmas
  5.3–5.4 use no cofinality.
- *[U, Lemma 6.1] (the trial)*: the phases. This is the only real change; it is written out next.
- *[U, Claims 6.3–6.8, realising the answers, Theorem 7.1, Theorem 8.1]*: no cofinality is used (Claim 6.5 splits
  an ordinal m < η as δ + k, which is cofinality-free; the fusions have length < λ).

**Lemma 2.3 (phases at cofinality θ). PROVED.** Lemma 6.1 of [U] holds at every singular η under GCH, with the
following phase structure in place of [U]'s.
- Fix regular cardinals μ_ν (ν < θ) with θ ≤ μ_0, ℵ1 ≤ μ_0, μ_{ν+1} ≥ μ_ν⁺, μ_ν > sup_{ν′<ν} μ_{ν′}⁺ for limit ν, and
  sup_ν μ_ν = η. Put π_0 = 0, π_{ν+1} = μ_ν⁺, π_ν = sup_{ν′<ν} π_{ν′} for limit ν. Then π_ν ≤ μ_ν, so the phase
  Φ_ν = [π_ν, μ_ν⁺) has order type μ_ν⁺; the phases tile [0, η); every phase end μ_ν⁺ is a limit ordinal, so
  i ∈ Φ_ν ⇒ i + 1 ∈ Φ_ν.
- Enumerate B = {b ∈ T_a : |J_ba| < η} as (b_γ : γ < |B|) and put b_γ into B_ν for the least ν with γ < μ_ν and
  |T_{b_γ}| ≤ μ_ν (it exists: γ < η, |T_b| ≤ |J_ba| < η). Enumerate S_{<a} as (ξ_γ : γ < |S_{<a}|) and let
  E_ν = {ξ_γ : γ < μ_ν}. Put V_ν = ⋃_{ν′≤ν} (E_{ν′} ∪ ⋃_{b∈B_{ν′}} T_b). Then the V_ν increase,
  ⋃_ν V_ν = S_{<a}, and |V_ν| ≤ |ν + 1|·μ_ν = μ_ν (θ ≤ μ_0).
- Π_ν = {(σ, b) : σ: V_ν → ω1, b ∈ B_ν, σ(ξ) = u_b(j(ξ)) for ξ ∈ T_b}; |Π_ν| ≤ ω1^{μ_ν}·μ_ν = μ_ν⁺ (GCH).
  Fix π̂_ν: Φ_ν → Π_ν ∪ {void} covering Π_ν. Histories at i: H_i = the maps V_{n(i)} → ω1, n(i) the phase of i.

*Proof.* The construction and all claims of [U, Lemma 6.1] go through verbatim with n replaced by ν. The points
that involve the phase structure are:
- *(T1) at limit steps.* For limit i ≤ η and σ ∈ H_i, the sequence (r^{i′}_{σ↾V_{n(i′)}} : i′ < i) is descending,
  because n(i′) ≤ n(i) and V_{n(i′)} ⊆ V_{n(i)} (the V_ν increase; continuity at limit ν is not needed). This covers
  the limit phase boundaries i = π_ν, ν limit, which do not occur at cf ω.
- *Successor steps* stay inside one phase (phase ends are limits), so H_{i+1} = H_i there, as [U] uses.
- *No match.* For b ∈ B_ν, T_b ⊆ V_ν by definition of V_ν; if u_b↾J_ba = u_a↾J_ba and k_b = k_a, then
  (v↾V_ν, b) ∈ Π_ν is selected at some i ∈ Φ_ν, and [U]'s contradiction p** ⊩ h(t_i) = h(y) applies.
- *Counting:* |Π_ν| ≤ μ_ν⁺ = |Φ_ν| uses (G3) at μ_ν ≥ ℵ1.
Everything else (the selected and unused steps, Claims 6.3–6.8, the legality of the records X_i and of the top
y = β_η, whose cofinality is now θ, and the realising recursion) refers only to single steps, to records of
limit type < η, and to the dependency invariant (T2), none of which involves cofinality. ∎

*Proof of Theorem 2.1.* As [U, Thm 7.1 and Thm 8.1], with Definition 2.2 and Lemma 2.3. ∎

So **the right cf-θ game is the same game 𝔊^{T,W}_η**, and the reduction "Row wins ⇒ killer of η⁺" holds at every
singular η under GCH. This upgrades [U, Remark 8.2] (a SKETCH there).

## 3. The reply layer at cofinality θ

**Lemma 3.1 (Engelking–Karłowicz below θ). PROVED.** Let η be a strong limit, θ = cf η > ω, |X| ≤ 2^η and
|Y| < η. There are η functions g_i: X → Y such that every partial p: X ⇀ Y with |dom p| < θ is extended by some g_i.

*Proof.* Fix an injection c: X → 2^η. For p with |dom p| < θ, the first-difference points of c(x), c(x′)
(x ≠ x′ ∈ dom p) are fewer than θ, so they are bounded by some δ < η (cf η = θ). Then x ↦ c(x)↾δ is injective on
dom p, and p is extended by g_{δ,h}(x) = h(c(x)↾δ) for a suitable h: 2^δ → Y. There are Σ_{δ<η} |Y|^{2^{|δ|}} = η
such functions, as η is a strong limit. ∎

**Lemma 3.2 (it fails at θ; [R, Lemma 3.2] at cofinality θ). PROVED.** Let η be a strong limit, θ = cf η. If
|X| ≥ η and g_i: X → 2 (i < η), there
are distinct x_ν, y_ν (ν < θ) such that no g_i extends {x_ν ↦ 0, y_ν ↦ 1 : ν < θ}.

*Proof.* Write η = ⋃_{ν<θ} I_ν, increasing, |I_ν| < η. Pick x_ν ≠ y_ν outside the < θ earlier points with
g_i(x_ν) = g_i(y_ν) for all i ∈ I_ν (x ↦ ⟨g_i(x)⟩_{i∈I_ν} has ≤ 2^{|I_ν|} < η values on ≥ η points). If g_i extends
the pattern, take ν with i ∈ I_ν: 0 = g_i(x_ν) = g_i(y_ν) = 1. ∎

**Corollary 3.3 ([R, Cor 3.4] at cofinality θ). PROVED.** Let fixed rows and targets beat every label-only Opponent,
and let d_a ⊆ D_a contain every targeted dangerous window. Then there are replies u_a: D_a → {0, 1} such that no
c: λ → η satisfies "c(a) = c(b) ⇒ u_a↾(d_a ∩ d_b) = u_b↾(d_a ∩ d_b)".

*Proof.* [R]'s proof, with pairs (X, σ), X ∈ [D_1]^θ, σ: X → 2 (there are η^θ = λ of them under GCH), R_X of size λ
by [R, Lemma 3.3] (which holds for every X ∈ [D_1]^{<η}, cofinality-free), and Lemma 3.2 in place of [R, Lemma 3.2]. ∎

*Meaning.* At cf θ > ω the code step of [Elc26] §2 works for windows of size < θ (Lemma 3.1) and dies at windows of
size θ (Corollary 3.3). Label-layer winners have windows containing every set of size < η ([R, Lemma 3.3]), so the
code route is closed at every cofinality; at cf ω1 it fails "one cardinal later" (ℵ1-sized patterns instead of
countable ones). The reply layer at cofinality ω1 is as open as at ℵ_ω, and [R]'s reformulation (Lemma 3.1 there,
coordinate graphs) holds verbatim.

## 4. The Magidor route of [E, §4]

**Proposition 4.1. PROVED modulo the cited fact (GM) below.** Let U⃗ be coherent with o(κ) ≥ ω1 + 1 (or the truncation
o(κ) := ω1 of [E, §4.2]), and let P_κ be Magidor forcing to cofinality ω1 without collapses. In V^{P_κ}, (K) holds at
κ, χ(N_κ) ≤ 2^{ℵ1} < κ, and Opponent wins 𝔊_κ (hence 𝔊^{T,W}_κ) with labels alone.

- **(GM) (cited, standard; Gitik's Handbook chapter, Magidor forcing, factorisation and Prikry property; not re-read
  here).** If α < κ is measurable in V and lies in a gap (κ_ξ, κ_{ξ+1}) of the generic club, then α is measurable in
  V^{P_κ}. (Below a condition with stem points κ_ξ < κ_{ξ+1}, P_κ factors as a forcing of size ≤ 2^{κ_ξ} < α, a
  trivial middle part (o(κ_{ξ+1}) = 0), and an upper part with the Prikry property whose direct-extension order is
  more than α-closed; so no subset of α is added by the upper part, and Lévy–Solovay handles the lower part.)

*Proof.* Let ν < κ. The set Lim of limits of V-measurables is club in κ (o(κ) ≥ 2 makes the measurables
unbounded), so it lies in every normal measure on κ. By density G contains a condition p with a stem point ≥ ν and
top set ⊆ Lim (a direct extension). The least club point above the last stem point of p lies in the top set, hence
in Lim; so some V-measurable α lies strictly between the last stem point and that club point, in a gap, with α > ν.
By (GM) α is measurable in V^{P_κ}. So for every ν < κ there is a measurable μ ∈ (ν, κ), and χ(A(μ, ν)) = ℵ0 by [D, 8.5(e)]; (K′) holds with
κ′ = ℵ0, and Theorem 1.1 gives χ(N_κ) ≤ ℵ0^{ℵ1} < κ and the labels-only win. ∎

*Reading.* [E, Thm 4.2] needs (BASE) (C1 after the small Magidor forcings P_α), and [E, Prop 4.6] shows (BASE)
already contains killers at α⁺ in V^{P_α}; by Proposition 4.1 (applied at α) these live in models where (K) holds at
α, so they cannot come from the game/matrix mechanism. So at cofinality ω1, exactly as at cofinality ω ([D, Cor
8.7.1] for Prikry), **the large-cardinal route and the game route live in disjoint classes of models**: the first
needs measurables that keep (K) true, the second needs (K) false. The game route is uniform in the cofinality (§§2,
5, 6); the Magidor route is cofinality-specific (Prikry for ω, Magidor for ω1, Radin beyond, [E, (Q16)]). With
interleaved collapses ([E, §4.5], κ = ℵ_{ω1}) the gap measurables are collapsed, and whether (K) holds at ℵ_{ω1}
there is open (HOPE either way).

## 5. The model at ℵ_δ: rows, the product, and ¬(K)

**Setting.** V ⊨ ZFC + GCH (for instance V = L), with a fixed well-order of H(Θ)^V; all "least" choices of [F]
are made with it, in place of <_L. δ is a limit ordinal with ω ≤ δ < ω2 (the main case is **δ = ω1**; δ = ω is
[F]), η = ℵ_δ, θ = cf δ ∈ {ω, ω1}. Three arithmetic facts are used:
- (δ1) |δ| ≤ ℵ1;
- (δ2) every limit j ≤ ω2 with j < ω2 has cf j ∈ {ω, ω1};
- (δ3) for 1 ≤ i < ω2, i + 1 < ω_i (for i = 1: 2 < ω1; for i ≥ 2: i + 1 < ω2 ≤ ω_i).

For 1 ≤ i < δ: ξ <_i β iff ξ < β and ρ(ξ, β) < ω_i; pred_i, ht_i, L^i_ζ, H_i as in [F, §2];
h_v = ⟨ht_i(v) : 1 ≤ i < δ⟩; **lev(u, v)** is the least i ≥ 1 with ρ(u, v) < ω_i (it exists because ρ < ℵ_δ =
sup_{i<δ} ω_i, and it is 1 or a successor ordinal, since ω_i = sup_{k<i} ω_k at limit i); I_m = {i : m < i < δ}.

### 5.1 Theorem B at ℵ_δ

**Lemma 5.1 ([F, Lemma 4.1] at ℵ_δ). PROVED modulo LIT-ρ.** For a □_{ℵ_δ}-sequence and 1 ≤ i < δ: (i) <_i is a tree
order, |pred_i(β)| ≤ ℵ_i, ht_i(β) < ω_{i+1}, and <_i ⊆ <_{i′} for i ≤ i′; (ii) u <_i v ⇒ pred_i(u) = pred_i(v) ∩ u;
(iii) e^i_v (e^i_v(ξ) = ρ̄(ξ, v) on pred_i(v), e^i_v(v) = 0) injects pred_i(v) ∪ {v} into ω_i.

*Proof.* [F]'s proof. At a limit i, pred_i(β) = ⋃_{ν<ω_i} {ξ : ρ(ξ, β) ≤ ν} is still a union of ℵ_i sets of size
< ℵ_i. (iii) uses only that ω_i (i ≥ 1) is closed under ordinal exponentiation and multiplication. ∎

**Hypothesis (A_δ)** on a graph H on ℵ_{δ+1}: for every 1 ≤ i < δ and ζ < ω_{i+1}, H_i↾L^i_ζ is countably chromatic.

**Theorem 5.2 (Theorem B at ℵ_δ). PROVED modulo LIT-ρ.** Assume □_{ℵ_δ} and let H on ℵ_{δ+1} satisfy (A_δ). There is
Φ: ℵ_{δ+1} → ω^{ℵ_δ} such that every edge {u, v} has Φ(u) ≠ Φ(v) and |agree(Φ(u), Φ(v))| ≤ ℵ_{lev(u,v)}. So
Φ: H → N_{ℵ_δ}, and if every edge has ρ < ω_{i₀}, then Φ: H → A(ℵ_δ, ω_{i₀+1}).

*Proof.* Partition ℵ_δ = P_0 ⊔ ⊔_{1≤i<δ} P_i with |P_0| = ℵ1 and |P_i| = ℵ_{i+1}, and identify P_i with ω_{i+1}
(P_0 with ω1). Put P_{<i} = ⊔_{k<i} P_k; then |P_{<i}| = ℵ_i for 1 ≤ i < δ (i = 1: ℵ1; i = k + 1: ℵ_{k+1}; i limit:
sup_{k<i} ℵ_{k+1}, using (δ1) only to see that the sum is a supremum). Fix injections π_i: ω_i → P_{<i}. Let
Φ(v)↾P_0 ≡ 0, and define R_i(v) = Φ(v)↾P_i: ω_{i+1} → ω by recursion on i:
- R_i(v)(ζ) = 2·d^i_ζ(v) if ht_i(v) < ζ < ω_{i+1}, where d^i_ζ is a fixed proper ω-colouring of H_i↾L^i_ζ (A_δ);
- R_i(v)(ζ) = 2·Φ(v)(π_i(e^i_v(ξ^{v,i}_ζ))) + 1 if ζ ≤ ht_i(v), where ξ^{v,i}_ζ is the ζ-th element of
  pred_i(v) ∪ {v}. This is defined: π_i(e^i_v(·)) ∈ P_{<i}, where Φ(v) is already defined.

(This is [F]'s construction with one change: at a successor i = k + 1, [F] copies from block k directly; here every
block, in particular a **limit block**, which has no predecessor, copies through π_i from all earlier blocks.)

Fix an edge u < v, l = lev(u, v), A_i = agree(R_i(u), R_i(v)) ⊆ P_i and A_{<i} = ⋃_{k<i} A_k.
- i < l: |A_i| ≤ |P_i| ≤ ℵ_{i+1} ≤ ℵ_l (for i = 0: ℵ1 ≤ ℵ_l).
- i ≥ l: ρ(u, v) < ω_l ≤ ω_i, so u <_i v; s_u = ht_i(u) < s_v = ht_i(v) and ξ^{u,i}_ζ = ξ^{v,i}_ζ for ζ ≤ s_u
  (Lemma 5.1(ii)). Coordinates ζ > s_v: u, v ∈ L^i_ζ and {u, v} ∈ H_i, so d^i_ζ separates them. s_u < ζ ≤ s_v: even
  against odd. ζ = s_u: one point. ζ < s_u with ξ = ξ^{u,i}_ζ and ρ̄(ξ, u) ≤ ρ̄(u, v): ξ ∈ Inc = {ξ < u : ρ̄(ξ, u) ≤
  ρ̄(u, v)}, and |Inc| < ℵ_l by LIT-ρ (a) for ρ̄, since ρ̄(u, v) = e^l_v(u) < ω_l. ζ < s_u with ρ̄(ξ, u) > ρ̄(u, v):
  e^i_u(ξ) = ρ̄(ξ, u) = ρ̄(ξ, v) = e^i_v(ξ) by (2.5), so R_i(u)(ζ) = R_i(v)(ζ) iff π_i(e^i_u(ξ)) ∈ A_{<i}; the map
  ζ ↦ π_i(e^i_u(ξ^{u,i}_ζ)) is injective, so there are at most |A_{<i}| such ζ. Hence |A_i| ≤ ℵ_l + |A_{<i}|.
- By induction on i ≤ δ, |A_{<i}| ≤ ℵ_l: successors by the two bullets; at limits |A_{<i}| ≤ |i|·ℵ_l = ℵ_l by (δ1).
  So |agree(Φ(u), Φ(v))| = |A_{<δ}| ≤ ℵ_l.
- Φ(u) ≠ Φ(v): at block l, any ζ ∈ (s_v, ω_{l+1}) with s_v = ht_l(v). ∎

### 5.2 The product Q^J

For J ⊆ [1, ω2), let **Q^J** = ∏_{i∈J} Q_i (full support, defined in V), Q_i as in [F, Def 6.0] (⊑-coherent
C-sequences on ω_{i+1} with limit tops, end-extension). Q^J_{<j} = ∏_{i∈J∩j} Q_i and Q^J_{≥j} = ∏_{i∈J∖j} Q_i, so
Q^J ≅ Q^J_{<j} × Q^J_{≥j}. **Q^δ** = Q^{[1,δ)}; K is Q^J-generic over V; C⃗^{(i)}, G^{(i)} = G(C⃗^{(i)}) and N^{LHR,i}
as in [F, §6].

**Lemma 5.3 ([F, Lemmas 6.1–6.3] for Q^J). PROVED.**
- (a) Q_i is ω_{i+1}-strategically closed and |Q_i| = ℵ_{i+1}; Q^J_{≥j} is ω_{j+1}-strategically closed (j ≥ 1), and
  Q^J is ω2-strategically closed. So Q^J adds no new sequences of ordinals of length ≤ ω1.
- (b) |Q^J_{<j}| ≤ ℵ_j if j = 1 or j is a successor; |Q^J_{<j}| ≤ ℵ_{j+1} if j ≤ ω2 is a limit.
- (c) V[K] has the same cardinals and cofinalities as V and satisfies GCH; V's □_{ℵ_j}-sequences stay □-sequences.
- (d) For i ∈ J and β < ω_{i+1}, G^{(i)}↾β is countably chromatic in V[K] (LIT-LHR; so this item is PROVED modulo
  LIT-LHR).

*Proof.* (a) is [F, 6.1] per coordinate; full-support products of λ-strategically closed forcings are
λ-strategically closed (play coordinatewise). (b) GCH: ∏_{i∈J∩j} ℵ_{i+1} ≤ ℵ_j^{|j|}, and |j| ≤ ℵ1 < ℵ_j = cf ℵ_j
for successor j ≥ 2; for limit j, ℵ_j^{|j|} ≤ ℵ_j^{ℵ2} = ℵ_{j+1} since cf ℵ_j ≤ ℵ2.
(c) *Regular cardinals ≤ ℵ_{ω2+1} stay regular*, by induction. Let γ = ℵ_{j+1}^V (j ≤ ω2) and suppose the smaller
V-cardinals are cardinals of V[K]. If cf^{V[K]} γ = κ′ < γ, then κ′ is regular in V[K], so κ′ = ω, κ′ = ω1, or
κ′ = ℵ_{l+1} with 2 ≤ l + 1 ≤ j (there are no weak inaccessibles ≤ ℵ_{ω2}, and the V[K]-cardinals ≤ ℵ_j are the
V-cardinals by induction). κ′ ≤ ω1 is impossible by (a). If κ′ = ℵ_{l+1}, split Q^J = Q^J_{<l+1} × Q^J_{≥l+1}. The
second factor adds no sequences of length ≤ ω_{l+1}, so cf γ ≥ ω_{l+2} in V[K_{≥l+1}], and Q^J_{<l+1} is the same
poset there. By (b) it has size ≤ ℵ_{l+1}, so it is ℵ_{l+2}-c.c. and preserves cofinalities ≥ ℵ_{l+2}; so
cf^{V[K]} γ ≥ ℵ_{l+2} > κ′, a contradiction. (This argument covers the successors of the singular ℵ_j, j limit, for
which [F, 6.2] used König; König is not needed. In particular γ is not collapsed.) Limit cardinals are limits of
preserved cardinals. |Q^J| ≤ ℵ_{ω2}^{ℵ2} = ℵ_{ω2+1}, so Q^J is ℵ_{ω2+2}-c.c. and preserves everything above. So all
cardinals and cofinalities are preserved.
*GCH.* 2^{ℵ0} = ℵ1 by (a). For successor j (and j = 1): split at j; Q^J_{≥j} adds no subsets of ω_j, and over
V[K_{≥j}] the factor Q^J_{<j} has size ≤ ℵ_j, so there are ≤ (ℵ_j^{ℵ_j})^{ℵ_j} = ℵ_{j+1} nice names for subsets
of ω_j. For limit j < ω2: ℵ_j is a strong limit in V[K] by induction, so 2^{ℵ_j} = ℵ_j^{cf j}, cf j ≤ ω1 by (δ2),
and by (a) [ℵ_j]^{cf j} is the set of V, of size ℵ_{j+1}. For j = ω2: in V[K_{≥2}] no ω2-sequences are added, so
ℵ_{ω2}^{ℵ2} = ℵ_{ω2+1} there; Q^J_{<2} (⊆ Q_1, size ℵ2) adds at most (ℵ_{ω2+1})^{ℵ2} = ℵ_{ω2+1} nice names for
ω2-sequences. Above ℵ_{ω2}: nice names with the ℵ_{ω2+2}-c.c. The □-sequences: clubs, coherence and order types are
absolute, and cardinals are preserved.
(d) [F, Lemma 6.3]: C⃗^{(i)} is ⊑-coherent, so LIT-LHR applies with κ = ω_{i+1} (regular also for limit i). ∎

### 5.3 The □-forcing, blocks and Raise

In V[K], **P** is [F, Def 5.0] with ℵ_δ for ℵ_ω: ⊑-coherent ⟨C_α : α ≤ γ_p⟩, γ_p < ℵ_{δ+1}, otp(C_α) ≤ ℵ_δ.

**Lemma 5.4 ([F, Lemmas 5.1, 5.1′, 5.2, 5.3, 5.5(a), 5.6] at ℵ_δ). PROVED modulo LIT-ρ (5.1–5.3 need no LIT-ρ).**
P is (ℵ_δ + 1)-strategically closed, adds a □_{ℵ_δ}-sequence, has size ℵ_{δ+1} under GCH, and preserves cardinals;
Transfer: a forcing that adds no sequences of length ≤ ℵ_δ leaves A(ℵ_δ, ν) and N_{ℵ_δ} unchanged, and proper
colourings stay proper; shifted blocks (for 1 ≤ n < δ, from a ⊑-coherent C-sequence up to some δ′ < ω_{n+1} with
order types ≤ ω_n, which exists in ZFC also for limit n); attach; continuous limits for 0 ≤ m < δ, with conclusions
for every i with m + 1 ≤ i < δ.

*Proof.* The proofs in [F, §5] never use the index set of the trees: they use LIT-ρ (b), (c), order-type
computations below ω_{m+1} and ℵ_δ, and the regularity of ω_{m+1}. ∎

**Lemma 5.5 (Raise at ℵ_δ; replaces [F, Lemma 5.5(b)]). PROVED modulo LIT-ρ.** Let p ∈ P, y ≤ γ_p and
f ∈ ∏_{1≤i<δ} ω_{i+1}. Some q ≤ p has ρ(y, γ_q) = 0 and ht_i(γ_q) > f(i) for every 1 ≤ i < δ; q is obtained
canonically from p, y, f and a well-order of the C-sequences used.

*Proof.* Attach (Lemma 5.4): q_0 ≤ p with top w_0 and ρ(y, w_0) = 0. Build conditions q_ν with tops w_ν (ν ≤ δ):
- w_1 = w_0 + 1 with C_{w_1} = {w_0}.
- For 1 ≤ ν < δ: extend q_ν by a shifted block (Lemma 5.4) built from a ⊑-coherent C-sequence up to
  δ_ν = f(ν) + 1 < ω_{ν+1} with order types ≤ ω_ν; its top is w_{ν+1} = w_ν + δ_ν. Then ρ(w_ν, w_{ν+1}) < ω_ν and
  ht_ν(w_{ν+1}) ≥ δ_ν > f(ν) ([F, 5.3(b), (c), (e)]: for levels i ≥ ν, pred_i(w_ν + ξ) = pred_i(w_ν) ∪ [w_ν, w_ν + ξ)).
- For limit λ ≤ δ: w_λ = sup_{ν<λ} w_ν and C_{w_λ} = {w_ν : ν < λ}; q_λ is the union plus this ladder.

*q_λ is a condition.* Every limit below w_λ has its ladder in some q_ν. C_{w_λ} is club in w_λ: its accumulation
points are the w_{λ′} (λ′ < λ limit), which belong to it, and C_{w_{λ′}} = {w_ν : ν < λ′} = C_{w_λ} ∩ w_{λ′}. Its
order type is λ ≤ δ < ω2 ≤ ℵ_δ. A shifted block above a limit top w_λ does not accumulate at w_λ (its ladders are
w_λ + E_ξ, whose accumulation points are w_λ + ε with ε ∈ acc(E_ξ), ε > 0), so no coherence is owed there.

*ρ at the limit tops.* Let λ ≤ δ be a limit and ν < λ, ν = μ + k (μ = 0 or a limit, k < ω). In the walk from w_λ to
w_ν: tp(C_{w_λ} ∩ w_ν) = ν; min(C_{w_λ} ∖ w_ν) = w_ν contributes 0; the largest accumulation point of
C_{w_λ} ∩ (w_ν + 1) is w_μ (or there is none if μ = 0), and the tail is {w_{μ+l} : l < k}. So
ρ(w_ν, w_λ) = max({ν} ∪ {ρ(w_{μ+l}, w_ν) : l < k}), and by LIT-ρ (b) each ρ(w_{μ+l}, w_ν) is at most
max_{l≤l′<k} ρ(w_{μ+l′}, w_{μ+l′+1}), which is 0 (if μ + l′ = 0) or < ω_{μ+l′} ≤ ω_{ν−1} (ν = μ + k with k ≥ 1). Hence,
for 1 ≤ i < δ and ν = i + 1: ρ(w_{i+1}, w_δ) < ω_i, using i + 1 < ω_i (δ3) for the term ν. So w_{i+1} <_i w_δ, and by
Lemma 5.1(ii) ht_i(w_δ) > ht_i(w_{i+1}) > f(i).

Let q = q_δ and γ_q = w_δ. Finally ρ(w_0, w_δ) = 0 (w_0 = min C_{w_δ}, and C_{w_δ} ∩ w_0 = ∅), so
ρ(y, w_δ) ≤ max(ρ(y, w_0), ρ(w_0, w_δ)) = 0 by LIT-ρ (b). ∎

### 5.4 Capturing, Theorem R_m, and ¬(K) at ℵ_δ

SCP_m⁺ is [F, §2]'s definition with I_m = {i : m < i < δ} and the G^{(i)} of Q^δ.

**Theorem 5.6 ([F, Thm 6.4] at ℵ_δ). PROVED.** In V[K], K generic for Q^δ, SCP_m⁺ holds for every successor ordinal
m < δ.

*Proof.* [F]'s proof verbatim (V for L, the fixed well-order of V for <_L), with Q = Q^δ = Q^δ_{<m} × Q^δ_{≥m}. The
points that depend on the index set are:
- *Q_{<m} ⊆ M.* |Q^δ_{<m}| ≤ ℵ_m by Lemma 5.3(b), because m is a successor; with ω_m ⊆ M this gives Q^δ_{<m} ⊆ M.
  (At a limit m, |Q^δ_{<m}| = ℵ_{m+1} and this step fails; that is why limit m are excluded. Successor m are cofinal
  in δ, which is all Theorem 5.8 needs.)
- *Capture witnesses lie in V.* In step 4 the witnesses t, and the functions g, f of the tasks, are functions on I_m,
  a set of size ≤ ℵ1 by (δ1); by Lemma 5.3(a) every such function in V[K] lies in V, so the set of conditions
  deciding case 1 or case 2 is dense, and it lies in M.
- *Fusion over |I_m| coordinates.* Each stage extends every coordinate of I_m ∪ {m} at once (full support); the limit
  rule of [F] is applied coordinatewise at limit stages < ω_m and at the end; interleaving and the N-point computation
  are per coordinate.
- *Index set inside M.* δ ∈ M_0, |δ| ≤ ℵ1 ≤ ℵ_m and ω_m ⊆ M_0, so δ ⊆ M_0; hence every i ∈ I_m, and every task (1, f)
  below, lies in M (referee R1's fix).
- *Tops.* χ(i) = sup(M ∩ ω_{i+1}) for every i ∈ I_m, via the task (1, f) with f the function with value β at i and 0
  elsewhere; cf χ(i) = ω_m.
Nothing else in [F, 6.4] refers to the index set. ∎

**Theorem 5.7 ([F, Lemma 7.1, Thm 7.2] at ℵ_δ). PROVED modulo LIT-ρ and LIT-LHR.** Let G be P-generic over V[K] and m < δ
a successor ordinal. In V[K][G] let H^{(m)} have u < v adjacent iff lev(u, v) = m + 1 and {h_u(i), h_v(i)} ∈ G^{(i)}
for every i ∈ I_m. Then H^{(m)} satisfies (A_δ), every edge has ρ < ω_{m+1}, and χ(H^{(m)}) > ℵ_m.

*Proof.* [F]'s proofs, with Lemma 5.4 (attach, continuous limits), Lemma 5.5 (Raise, used to show that the sets A of
restrictions h_v↾I_m are large-min-C cofinal), Lemma 5.3(d) (for (A_δ)) and Theorem 5.6. The index-dependent points:
in Lemma 7.1 the pointwise suprema g_λ (λ < ω_{m+1}) are < ω_{i+1} for every i ∈ I_m because ω_{i+1} > ω_{m+1} is
regular (also at limit i); the heights h_α(i) = χ(i) hold for every i ∈ I_m by Lemma 5.4 (continuous limits,
i ≥ m + 1); the captured edges have tp(C_α ∩ x_ν) ≥ ω_m + 1 and tails < ω_{m+1}, so lev(x_ν, α) = m + 1. For (A_δ):
H^{(m)}_i = ∅ for i ≤ m, and for i ∈ I_m, v ↦ h_v(i) maps H^{(m)}↾L^i_ζ into G^{(i)}↾ζ. ∎

**Theorem 5.8 (Con ¬(K) at ℵ_δ; main case ℵ_{ω1}). PROVED modulo LIT-ρ and LIT-LHR.** Let V ⊨ ZFC + GCH, δ a limit with
ω ≤ δ < ω2, and K Q^δ-generic over V. Then V[K] has the cardinals and cofinalities of V, satisfies GCH, and
- χ(A(ℵ_δ, ω_{m+2})) > ℵ_m for every successor m < δ;
- hence sup_{ν<ℵ_δ} χ(A(ℵ_δ, ν)) = ℵ_δ: **(K) fails at ℵ_δ**, and χ(N_{ℵ_δ}) ≥ ℵ_δ.

In particular **Con(ZFC) ⇒ Con(ZFC + GCH + ¬(K) at ℵ_{ω1})** (take V = L, δ = ω1).

*Proof.* Lemma 5.3(c) for the model. Fix m. In V[K][G], ⋃G is a □_{ℵ_δ}-sequence (Lemma 5.4), H^{(m)} satisfies (A_δ)
and its edges have ρ < ω_{m+1} (Theorem 5.7), so Theorem 5.2 with i₀ = m + 1 gives Φ: H^{(m)} → A(ℵ_δ, ω_{m+2}). An
ℵ_m-colouring of A(ℵ_δ, ω_{m+2}) in V[K] would remain proper in V[K][G] (Transfer: P adds no sequences of length
≤ ℵ_δ) and pull back along Φ, against Theorem 5.7. Each χ(A(ℵ_δ, ν)) ≤ 2^ν < ℵ_δ ([D, 8.5(a)], GCH), it is monotone
in ν, and the successor m are cofinal in δ. ∎

*Independence.* By Proposition 1.4, (K) holds at every singular strong limit of cofinality ω1 above an ω1-strongly
compact cardinal (GCH, relative to a supercompact), e.g. at κ^{+ω1}; Theorem 5.8 is about ℵ_{ω1} and L-like grounds.
Whether (K) at ℵ_{ω1} itself is consistent with GCH (for instance in the Eskew–Hayut model, whose stated graph
computation χ(EH(ω_m, ω)) = ℵ1 covers only finite m) is not checked here (HOPE: yes).

## 6. Theorem D at ℵ_δ: χ(N_{ℵ_δ}) = ℵ_{δ+1}

Setting of §5. **Conventions** ([F, §9] with δ for ω). B_0 = [0, ω1) and B_n = [ω_n, ω_{n+1}) for 1 ≤ n < δ. For
ζ < ℵ_δ the set {n < δ : ω_n ≤ ζ} is closed (n ↦ ω_n is continuous) and bounded in δ, so it has a maximum bl(ζ), and
ζ ∈ B_{bl(ζ)}; thus ℵ_δ = ⊔_{n<δ} B_n, and ζ < ω_i iff bl(ζ) < i. ω_0 := ω; the *level-n colours* are the ordinals
< ω_n. Q^δ_{≤n} = Q^δ_{<n+1} and Q^δ_{>n} = Q^δ_{≥n+1}; by Lemma 5.3(b), |Q^δ_{≤n}| ≤ ℵ_{n+1} for every n < δ,
**limit n included** (n + 1 is a successor). M^{(j)} = ⋃_{ν<ω_j} M_ν for 1 ≤ j < δ, and similarly M′^{(j)}.

**Definition 6.0.** In V[K][G], **H^{(δ)}** is the graph on ℵ_{δ+1} in which u < v are adjacent iff
{h_u(i), h_v(i)} ∈ G^{(i)} for every i with lev(u, v) ≤ i < δ.

**Lemma 6.1 ([F, Lemma 9.1]). PROVED modulo LIT-ρ and LIT-LHR.** H^{(δ)} satisfies (A_δ); so Theorem 5.2 gives
Φ: H^{(δ)} → N_{ℵ_δ} in V[K][G].

*Proof.* An edge of H^{(δ)}_i has ρ < ω_i, so lev ≤ i and {h_u(i), h_v(i)} ∈ G^{(i)}; v ↦ h_v(i) maps H^{(δ)}_i↾L^i_ζ
into G^{(i)}↾ζ, which is countably chromatic in V[K] (Lemma 5.3(d)). ∎

### 6.2 Diagonal capture SCP_δ

**Lemma 6.2 (SCP_δ; [F, Lemma 9.2] at ℵ_δ). PROVED** (from Lemma 5.3; LIT-LHR not used). In V[K], for every
x ∈ H(Θ) and g ∈ ∏_{1≤i<δ} ω_{i+1} there are sets M′_ν (ν < ℵ_δ) and vectors t_ζ ∈ ∏_{i∈I_{bl(ζ)}} ω_{i+1}
(1 ≤ ζ < ℵ_δ) such that, with χ(i) = sup(M′^{(i)} ∩ ω_{i+1}):
- (a) M′^{(j)} ≺ H(Θ) for every 1 ≤ j < δ; x, g ∈ M′_0; the M′_ν are ⊆-increasing; ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1}; for
  ν ∈ B_n, |M′_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M′_ν;
- (b) for every 1 ≤ i < δ: cf χ(i) = cf ω_i and min C^{(i)}_{χ(i)} > g(i);
- (c) t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for every ζ ≥ 1 and every i ∈ I_{bl(ζ)};
- (d) ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′^{(n+1)} for every n < δ and λ < ω_{n+1};
- (e) for every n < δ, every A ∈ M′^{(n+1)}, A ⊆ ∏_{i∈I_n} ω_{i+1}, that is large-min-C cofinal on I_n contains t_ζ
  for some ζ ∈ B_n ∖ {0}.

*Proof.* [F, Lemma 9.2]'s proof, run over V with the fixed well-order, with n ranging over δ. The points that depend
on the index set:
- *Models.* M_0 is the hull of ω1 ∪ {q, ẋ, g, Q^δ, ⟨Ċ^{(i)} : i < δ⟩}, so δ ⊆ M_0 by (δ1). M_{ω_n}, for **every**
  1 ≤ n < δ (limit n included), is the hull of ⋃_{ν<ω_n} M_ν ∪ ω_{n+1} ∪ {⟨M_η : η < ω_n⟩}; other limits are unions.
  So |M_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M_ν for ν ∈ B_n. For limit j, M^{(j)} = ⋃_{n<j} M^{(n+1)} ≺ H(Θ)^V, as the
  union of a chain of elementary submodels.
- *χ(i).* For ν < ω_i, |M_ν| ≤ ℵ_i, so σ_ν = sup(M_ν ∩ ω_{i+1}) < ω_{i+1}, σ_ν ∈ M_{ν+1}, and χ(i) = sup_{ν<ω_i} σ_ν
  has cofinality cf ω_i (= ω_i for successor i, cf i ∈ {ω, ω1} for limit i; [F] states ω_i since all its i are
  successors. Only min C_{χ(i)} > g(i) is used later).
- *Small part.* Q^δ_{≤n} ⊆ M_ν for ν ∈ B_n, by |Q^δ_{≤n}| ≤ ℵ_{n+1} and ω_{n+1} ⊆ M_ν.
- *Bookkeeping.* Stage ζ = ω_n + ζ′ ∈ B_n (ζ′ < ω_{n+1}; ζ′ = ζ for n = 0), π_n Gödel pairing on ω_{n+1}; every element
  of M^{(n+1)} is the task of a stage of B_n ∖ {0}; unchanged.
- *Fusion.* Coordinate i (1 ≤ i < δ) is extended at the stages ζ < ω_i, that is in the blocks B_n with n < i, and is
  finished at stage ω_i with the limit rule; for limit i the stage ω_i is a limit of blocks, and the rule is the same.
  At a stage of B_n the fused coordinates are exactly I_n. At every limit stage the explicit limit rule is applied
  coordinatewise; no strategic closure is used ([F]'s remark (2)).
- *Capture witnesses lie in V.* They are functions on I_n, |I_n| ≤ ℵ1; Lemma 5.3(a).
- *End.* q* = ⟨r*(i) : 1 ≤ i < δ⟩ ∈ Q^δ (full support), q* ≤ q.
- *Verification.* (M^{(n+1)}, Q^δ)-genericity for every n < δ, as in [F]. For limit j, M′^{(j)} = ⋃_{n<j} M′^{(n+1)},
  so M′^{(j)} ≺ H(Θ)^{V[K]} and M′^{(j)} ∩ H(Θ)^V = M^{(j)}; hence sup(M′^{(i)} ∩ ω_{i+1}) = χ(i) for every i, limit i
  included. (c), (d), (e) are per coordinate or per block and are proved as in [F]. ∎

### 6.3 The staircase of length δ

Level-n colour sets U_n(q, y, g) (g ∈ ∏_{i∈I_n} ω_{i+1}), the order ≤_n and *stable* triples are [F, §9.3] with
n < δ; P, ċ: ℵ_{δ+1} → ℵ_δ and p ⊩ "ċ is a function" are fixed.

**Lemma 6.3 ([F, Lemma 9.3], level-n stability). PROVED modulo LIT-ρ.** For every n < δ, below every triple (q, y, g)
with q ≤ p there is a stable triple (q*, y*, g*) ≤_n (q, y, g) with y* = γ_{q*} > γ_q.

*Proof.* [F]'s proof: chains of length ω_{n+1} along <_{n+1}, continuous limits (Lemma 5.4 with m = n, D = ∅, also for
n = 0 and for limit n), pointwise suprema g_λ < ω_{i+1} for i ∈ I_n (ω_{i+1} > ω_{n+1} regular), and an injection of
ω_{n+1} into ω_n (into ω if n = 0). ∎

**Lemma 6.4 (the staircase; replaces [F, Lemma 9.4]). PROVED modulo LIT-ρ.** There are triples (q*_n, y*_n, g*_n)
(n < δ), for each limit λ < δ a condition r_λ with top y_λ, and a condition r_δ with top α_0, such that:
- (q*_0, y*_0, g*_0) ≤_0 (p, γ_p, 0̄) is stable for level 0;
- (q*_{n+1}, y*_{n+1}, g*_{n+1}) ≤_{n+1} (q*_n, y*_n, g*_n↾I_{n+1}) is stable for level n + 1;
- for limit λ < δ: r_λ ≤ q*_n for all n < λ, y_λ = sup_{n<λ} y*_n = γ_{r_λ}, and (q*_λ, y*_λ, g*_λ) ≤_λ (r_λ, y_λ, 0̄) is
  stable for level λ;
- r_δ ≤ q*_n for every n < δ, with top α_0 = sup_{n<δ} y*_n;
- **y*_n <_{n+1} α_0 for every n < δ.**

*Proof.* Recursion on n ≤ δ, using Lemma 6.3 at successor and limit steps (it gives y*_n = γ_{q*_n} strictly above
the top of the condition it starts from). At a limit λ ≤ δ (with y_δ := α_0, r_δ the last one) put
  r_λ = ⋃_{n<λ} q*_n ∪ {(y_λ, C_λ)}, where C_λ = {y*_n : n < λ} ∪ {y_{λ′} : λ′ < λ limit}.
This is the new limit rule: at cf ω ([F]) the staircase is an ω-sequence and C_ω = {y*_n : n < ω}. Here the limit
tops y_{λ′} are not of the form y*_n (Lemma 6.3 puts y*_{λ′} strictly above y_{λ′}), so they must be added.
- *r_λ is a condition.* The order is y*_n < y_{λ′} for n < λ′ and y_{λ′} < y*_{λ′}. The accumulation points of C_λ
  are the y_{λ′} (λ′ < λ limit), which belong to C_λ, so C_λ is club in y_λ; and
  C_{λ′} = {y*_n : n < λ′} ∪ {y_{λ″} : λ″ < λ′} = C_λ ∩ y_{λ′}, so it coheres. otp(C_λ) ≤ λ·2 < ω2 ≤ ℵ_δ. Every limit
  below y_λ has its ladder in some q*_n (the y_{λ′} in r_{λ′} ⊆ q*_{λ′}).
- *The ρ-bound: ρ(y*_n, y_λ) < ω_{n+1} for n < λ.* Write n = μ + k (μ = 0 or a limit, k < ω). In the walk from y_λ to
  y*_n: tp(C_λ ∩ y*_n) ≤ n·2, which is 0 for n = 0, finite for finite n, and < ω2 ≤ ω_{n+1} otherwise;
  min(C_λ ∖ y*_n) = y*_n contributes 0; the largest accumulation point of C_λ ∩ (y*_n + 1) is y_μ (none if μ = 0),
  and the tail is {y_μ, y*_μ, …, y*_{μ+k−1}} (or {y*_0, …, y*_{k−1}}). For the tail terms:
  - ρ(y*_j, y*_{j+1}) < ω_{j+2}, since (q*_{j+1}, y*_{j+1}, ·) ≤_{j+1} (q*_j, y*_j, ·) gives y*_j <_{j+2} y*_{j+1};
  - ρ(y_μ, y*_μ) < ω_{μ+1}, since (q*_μ, y*_μ, ·) ≤_μ (r_μ, y_μ, ·) gives y_μ <_{μ+1} y*_μ;
  - so by LIT-ρ (b), ρ(y*_{μ+l}, y*_n) ≤ max_{l≤l′<k} ρ(y*_{μ+l′}, y*_{μ+l′+1}) < ω_{n+1} and
    ρ(y_μ, y*_n) ≤ max(ρ(y_μ, y*_μ), ρ(y*_μ, y*_n)) < ω_{n+1}.
  Hence ρ(y*_n, y_λ) < ω_{n+1}. With λ = δ this is the last claim. (The same computation shows y_μ <_{μ+1} y_λ.)
- The descending conditions: q*_{n+1} ≤ q*_n, q*_λ ≤ r_λ ≤ q*_n (n < λ). ∎

Put U*_n = U_n(q*_n, y*_n, g*_n) ⊆ ω_n and ĝ(i) = sup_{n<i} g*_n(i) for 1 ≤ i < δ; ĝ(i) < ω_{i+1} because |i| ≤ ℵ1
and ω_{i+1} ≥ ω2 is regular.

### 6.4 The diagonal ladder and the theorem

**Lemma 6.5 ([F, Lemma 9.5] at ℵ_δ). PROVED modulo LIT-ρ.** Let ⟨p_ν : ν < ℵ_δ⟩ be descending in P with strictly
increasing tops w_ν, with (i) ρ(w_ν, w_{ν+1}) < ω_{bl(ν)+1} for every ν and (ii) w_λ = sup_{ν<λ} w_ν and
p_λ = ⋃_{ν<λ} p_ν ∪ {(w_λ, {w_ν : ν < λ})} for limit λ < ℵ_δ. Let α = sup_ν w_ν, C_α = {w_ν : ν < ℵ_δ} (order type
ℵ_δ, allowed in a □_{ℵ_δ}-sequence) and r = ⋃_ν p_ν ∪ {(α, C_α)}. Then (a) each p_λ and r is a condition; (b) for
every limit λ ≤ ℵ_δ, ν < λ and i with ν < ω_i: ρ(w_ν, w_λ) < ω_i, and ρ(w_0, w_ν) < ω_{bl(ν)+1}; (c)
ht_i(α) = sup_{ν<ω_i} ht_i(w_ν) for every 1 ≤ i < δ; (d) if w_ν < u < w_{ν+1} and ν ∈ B_n, then lev(u, α) ≥ n + 1.

*Proof.* [F]'s proof; it uses only bl monotone, "ν < ω_i iff bl(ν) < i", and "ν ≥ ω_n for ν ∈ B_n". In (d),
ρ(u, α) ≥ tp(C_α ∩ u) = ν + 1, and ν ≥ ω_n for ν ∈ B_n (n ≥ 1), so the least l with ρ(u, α) < ω_l is > n, also
for limit n (for n = 0 the claim is lev ≥ 1). ∎

**Theorem 6.6 (Theorem D at ℵ_δ; main case ℵ_{ω1}). PROVED modulo LIT-ρ and LIT-LHR.** In V[K][G], no condition of P
forces ċ: ℵ_{δ+1} → ℵ_δ to be a proper colouring of H^{(δ)}; so χ(H^{(δ)}) > ℵ_δ. Consequently, in V[K]:
  **χ(N_{ℵ_δ}) = ℵ_{δ+1}.**
In particular, in L[K] with K generic for Q^{ω1} = ∏_{1≤i<ω1} Q_i: χ(N_{ℵ_{ω1}}) = ℵ_{ω1+1}.

*Proof.* [F, Theorem 9.6]'s proof, with Lemma 6.4 for the staircase (now of length δ, with top α_0), ĝ as above,
Lemma 6.2 applied to x = (P, ċ, p, ⟨(q*_n, y*_n, g*_n, U*_n) : n < δ⟩, r_δ, ◁) and g = ĝ, tasks
X = {(0, n, k) : n < δ, k < ω_n} ∪ {(1, f) : f ∈ ∏_{1≤i<δ} ω_{i+1}}, the fusion ⟨p_ν : ν < ℵ_δ⟩ with
p_ν ∈ M′^{(bl(ν)+1)}, Raise (Lemma 5.5) in the colour tasks, and Lemma 6.5 for the top α. The index-dependent points:
- (0, n, k) ∈ M′^{(n+1)} for n < δ and k < ω_n, because δ ⊆ M′_0 and ω_{n+1} ⊆ M′^{(n+1)}.
- At a stage ν ∈ B_n, y*_n <_{n+1} w_ν: ρ(y*_n, w_ν) ≤ max(ρ(y*_n, α_0), ρ(α_0, w_0), ρ(w_0, w_ν)) < ω_{n+1} by
  Lemma 6.4, the attach at p_0, and Lemma 6.5(b).
- p_λ ∈ M′^{(bl(λ)+1)} at limits λ: fewer than ω_{bl(λ)+1} stages, each using one t_ζ with ζ < ω_{bl(λ)+1}, and
  ω_{bl(λ)+1} is regular (bl(λ) + 1 is a successor).
- Heights: h_α(i) = χ(i) for every 1 ≤ i < δ, by Lemma 6.5(c) and the tasks (1, f); limit i included.
- α lies in every stable class: for n < δ, r ≤ q*_n, y*_n <_{n+1} α (as above, with ρ(w_0, α) = 0), and
  min C^{(i)}_{h_α(i)} > ĝ(i) ≥ g*_n(i) for i ∈ I_n (Lemma 6.2(b)).
- Edges: a point x_ν captured at ν ∈ B_n has lev(x_ν, α) ≥ n + 1 (Lemma 6.5(d)), so every i with lev ≤ i < δ lies in
  I_n, where h_{x_ν}(i) = t_ζ(i) ∈ N^{LHR,i}_{χ(i)} (Lemma 6.2(c)). So {x_ν, α} ∈ H^{(δ)}.
- The colour k of α has a least n with k < ω_n; n < δ (k < ℵ_δ); k ∈ U*_n by stability, and the task (0, n, k) was
  handled in block n, which gives the monochromatic edge.
Then: Lemma 6.1 and this give χ(N_{ℵ_δ}) > ℵ_δ in V[K][G]; P adds no sequences of length ≤ ℵ_δ, so N_{ℵ_δ} and its
proper colourings are those of V[K] (Transfer), and χ(N_{ℵ_δ}) > ℵ_δ in V[K]; ≤ 2^{ℵ_δ} = ℵ_{δ+1} by GCH. ∎

**Corollary 6.7 (one model for all singular η < ℵ_{ω2}). PROVED modulo LIT-ρ and LIT-LHR.** Let K be generic over L
for Q^{[1,ω2)} = ∏_{1≤i<ω2} Q_i. Then L[K] has the cardinals and cofinalities of L, satisfies GCH and □_η for every
η, and for **every singular η < ℵ_{ω2}** (that is, η = ℵ_δ with δ < ω2 a limit; cofinality ω or ω1):
- (K) fails at η, and χ(N_η) = η⁺;
- Row wins the label layer of 𝔊_η: Opponent does not win with labels alone ([E, Cor 8.3(a)] via Corollary 1.3).

*Proof.* Lemma 5.3(c) with J = [1, ω2). Fix δ. Q^{[1,ω2)} ≅ Q^{[δ,ω2)} × Q^δ. V_δ := L[K_{[δ,ω2)}] satisfies GCH and
has L's cardinals (Lemma 5.3(c), J = [δ, ω2)). Q^{[δ,ω2)} is ω_{δ+1}-strategically closed (Lemma 5.3(a)), so it adds
no sequences of length ≤ ℵ_δ; the conditions of Q^δ are δ-sequences of conditions of the Q_i (i < δ), which are
sequences of length < ℵ_δ of sets of ordinals < ℵ_δ, so Q^δ computed in V_δ is Q^δ of L; and K_{<δ} is Q^δ-generic
over V_δ (product lemma). Apply Theorems 5.8 and 6.6 over V_δ. L's □_η-sequences remain (Lemma 5.3(c)), so CI_η holds
(Corollary 1.3), and the label-layer statement follows from χ(N_η) > η. ∎

(In particular this single model has Theorem D at ℵ_ω and at ℵ_{ω1} simultaneously; [F]'s model L[K_{<ω}] is the
factor for δ = ω.)

**Corollary 6.8 (targets and (W) at ℵ_δ). PROVED modulo LIT-ρ, LIT-LHR and [E, Lemma 8.2].** In V[K][G] (V ⊨ GCH, K
generic for Q^δ, G for P), let H = H^{(δ)}, Φ its rows (Theorem 5.2), ψ_a the injections of [E, Lemma 8.2] for the
generic □_{ℵ_δ}, and let Row play the H-realisation rows z_a(c, ξ) = ⟨Φ_a(ψ_a(c)), Φ_a(ξ)⟩ with targets
T_a = {b < a : {b, a} ∈ H}. Then:
- (a) ([R, Remark 1.1] at ℵ_δ) every Opponent whose replies are constant within each row loses: some targeted
  dangerous pair is a match;
- (b) ([U, Prop 9.1] at ℵ_δ) there are 𝒲_b ⊆ [D_b]^{<ℵ_δ}, |𝒲_b| ≤ ℵ_δ, depending only on b, such that every H-edge
  b < a has J_ba ⊆ W for some W ∈ 𝒲_b. So these rows never make a faulty move in 𝔊^{T,W}_{ℵ_δ}.

*Proof.* (a) [R]'s proof: χ(H) > ℵ_δ (Theorem 6.6) applied to a ↦ (k_a, r_a) ∈ ℵ_δ × ω1 gives an H-edge b < a with
equal labels and equal constant replies; its window is ⊆ (ψ_b⁻¹[A] ∪ Δ) × A with A = agree(Φ_a, Φ_b), |A| < ℵ_δ
(Theorem 5.2), |Δ| < ℵ_δ ([E, Lemma 8.2], cofinality-free, Corollary 1.3), so it is small.
(b) [U]'s covering, with the blocks of Theorem 5.2: fix b and r̄ < ℵ_δ (a possible value of ρ̄(b, a)), l = l(r̄) the
least i ≥ 1 with r̄ < ω_i. W_i = P_i for i < l; for i ≥ l, W_i = {ht_i(b)} ∪ {ζ < ht_i(b) : ρ̄(ξ^{b,i}_ζ, b) ≤ r̄} ∪
{ζ < ht_i(b) : π_i(e^i_b(ξ^{b,i}_ζ)) ∈ W_{<i}}, W_{<i} = ⋃_{k<i} W_k. By induction |W_{<i}| ≤ ℵ_l (the middle set has
size ≤ |r̄| + ℵ0 < ℵ_l by LIT-ρ (a), π_i ∘ e^i_b is injective, limits by (δ1)). The proof of Theorem 5.2 (u = b, v = a)
shows agree(Φ_a, Φ_b) ∩ P_i ⊆ W_i when ρ̄(b, a) = r̄ (an agreement ζ ≤ ht_i(b) is ht_i(b), or lies in Inc, or is
coherent with its image in A ∩ W_{<i}); note l(ρ̄(b, a)) = lev(b, a) as in [U]. So W(b, r̄) = W_{<δ} has size ≤ ℵ_l <
ℵ_δ. The first coordinate is [U]'s: J_ba ⊆ (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄) with r = ρ(b, a) and
Δ′(b, r) = {c < b : ρ(c, b) ≤ r}. Take 𝒲_b = {W*(b, r, r̄) : r, r̄ < ℵ_δ}. ∎

**Status at cofinality ω1.** By Theorem 2.1, in V[K][G] (δ = ω1; a GCH model with the cardinals of L), if the
H-realisation rows with (W) also win the reply layer (the ℵ_{ω1}-form of (Q3*)), a further cardinal- and
GCH-preserving forcing adds a killer of ℵ_{ω1+1}. This is exactly the position of ℵ_{ω+1} after [U] and [F].

## 7. General cofinality θ (Task 3)

What is cofinality-free (§§1–2): Theorem 1.1, Corollary 1.3, Theorem 2.1 (U.md's Theorem 8.1 at every singular
strong limit η, with θ = cf η phases), Lemma 3.1. What §§5–6 used about δ: (δ1) |δ| ≤ ℵ1, through four channels:
- (C1) Theorem 5.2: |A_{<i}| ≤ |i|·ℵ_l at limit blocks needs |i| ≤ ℵ_l for every level l that occurs on an edge;
- (C2) capture witnesses (functions on I_m) lie in the ground because Q is ω2-strategically closed and |I_m| ≤ ℵ1;
- (C3) Raise and the staircase: tp terms ν ≤ δ·2 must be < ω_{n+1} at the levels n used (δ3);
- (C4) Lemma 5.3(b): |Q_{<j}| ≤ ℵ_j^{|δ|} = ℵ_j at successor j needs |δ| < ℵ_j.

**7.1 Non-fixed points. SKETCH (now PROVED: §10).** Let δ be a limit with |δ| < ℵ_δ (that is, δ < ω_δ; every δ below the first
fixed point of the ℵ-function, and e.g. δ = ω2, ω3 + ω1), any cofinality θ = cf δ < ℵ_δ, and fix i_0 with
|δ| ≤ ℵ_{i_0} < ℵ_δ. Use only the coordinates i ∈ (i_0, δ):
- force with Q^{(i_0,δ)}, which is ω_{i_0+2}-strategically closed, so functions on sets of size ≤ ℵ_{i_0+1} are in
  the ground (C2), and |Q^{(i_0,δ)}_{<j}| ≤ ℵ_j for successor j > i_0 + 1 (C4);
- in Theorem 5.2 merge P_0 ⊔ ⋯ ⊔ P_{i_0} into one block P_0 of size ℵ_{i_0+1} and require **every H-edge to have
  lev > i_0**; then the l of (C1) satisfies ℵ_l ≥ ℵ_{i_0+1} > |δ|;
- ¬(K): H^{(m)} for successor m > i_0 (its edges have lev = m + 1), as in §5.4;
- Theorem D: H^{(δ)} restricted to edges of lev > i_0, with the LHR conditions at i ∈ (i_0, δ); the staircase starts
  at level n_0 = i_0 + 1 and its first triple handles all colours < ω_{n_0} (Lemma 6.3 with ℵ_{n_0} colours gives edges
  of lev ≥ n_0 + 1); SCP_δ with the first block B_0 = [0, ω_{n_0+1}); Raise uses stages ν ∈ (i_0, δ) and i + 1 < ω_i
  holds for i > i_0 (C3).
The expected result: **for every non-fixed-point singular η = ℵ_δ there is a GCH, cardinal-preserving extension of
L in which (K) fails at η and χ(N_η) = η⁺** (Theorem D at η). We checked the four channels, not every line; in
particular Lemma 6.2's bookkeeping with a first block of size ℵ_{n_0+1} has not been written out.

**7.2 One model for many cofinalities. PROVED for δ < ω2 (Corollary 6.7); beyond: now PROVED for non-fixed points
(§11, by iterating segments instead of taking one product).** For δ ≥ ω2 the models of 7.1
omit the coordinates ≤ i_0(δ), which the δ < ω2 cases need. In ∏_{1≤i<Λ} Q_i the low factor Q^{[1,i_0]} is not
small relative to cf η (it has size ℵ_{i_0+1} ≥ cf δ), and it adds new functions on index sets of size ℵ_{i_0}; so
neither (C2) over the full product nor "small forcing preserves χ(N_η) > η" is available (the usual antichain
argument needs η^{|Q|} = η, false when |Q| ≥ cf η). Two candidate repairs: (i) Easton's lemma (Q^{[1,i_0]} is
ℵ_{i_0+2}-c.c., Q^{(i_0,Λ)} is ω_{i_0+2}-strategically closed, so the latter stays ω_{i_0+2}-distributive over the
former), which puts the witnesses in L[K_{[1,i_0]}] but not the fusion sequences in L; (ii) an Easton-support class
product with the LHR coordinate for level i placed at ω_{i+1} only for i in a thin set. Neither is checked.

**7.3 Fixed points η = ℵ_η. HOPE (new rows needed; see §12).** The blocks of Theorem 5.2 are indexed by η itself, and the
copy maps π_i make the agreement of an edge the closure of ≤ |Inc| + 1 seeds per block under η blocks; nothing
bounds it below η. Any scheme that copies ρ̄-values below η_ν into earlier blocks injectively needs |P_{<ν}| ≥ η_ν,
which forces consecutive cardinals η_{ν+1} = η_ν⁺ and cannot be cofinal in a fixed point. So Theorem B itself must
be redesigned at fixed points (e.g. rows indexed by a θ-sequence of cardinals with a different, non-injective
coding). Similarly (K) at fixed points is open in every model we know of except the large-cardinal ones of
Proposition 1.4 and §4.

**7.4 What a full cofinality-θ refutation at κ = ℵ1 needs** (for a fixed singular η with cf η = θ; a refutation
of #1175 at ℵ1 needs all η in one model):
- (N1) the label layer: χ(N_η) > η (Theorem D at η): PROVED for η = ℵ_δ, δ < ω2; SKETCH for non-fixed points; HOPE
  at fixed points;
- (N2) the reply layer of 𝔊^{T,W}_η (the η-form of (Q3*)): open at every η, cofinality ω included; by Corollary
  6.8 the H-realisation rows with (W) are available at ℵ_δ, δ < ω2;
- (N3) U.md's Theorem 8.1 at η: Theorem 2.1 (cofinality-free, θ phases);
- (N4) killers at every regular μ and at every singular of the relevant kind in the same model, and the
  killers' forcings must not destroy (N1)–(N3) at other η. For δ < ω2, Corollary 6.7 gives (N1) and CI_η for all
  singular η < ℵ_{ω2} at once; the iteration of the U.md forcings over all η is not addressed.

## 8. Open questions raised here

- (Q-C1) Is (K) at ℵ_{ω1} consistent with GCH (e.g. in the Eskew–Hayut model extended to ω1 levels)?
- (Q-C2) The reply layer at ℵ_{ω1}: does the ℵ_{ω1}-form of (Q3*) follow from the cofinality-ω form? Theorem 2.1
  makes the reduction cofinality-free; the reply-layer arguments of p1175reply use countable-cofinality devices
  only through [R, Lemma 3.4]-type EK coding, which at cofinality ω1 has the same range (Lemma 3.1) but fails for
  θ-sized patterns (Lemma 3.2). We did not check which of REPLY.md's lemmas use patterns of size cf η.
- (Q-C3) §7.2: one model with Theorem D at every non-fixed-point singular. **Answered** by Theorem 11.4 (with
  Lemma 11.5 for Easton supports). Left: the class-length version, and whether the killers' forcings of (N4) can be
  interleaved with the segments.
- (Q-C4) §7.3: rows at fixed points. Theorem B done at fixed points that are not limits of fixed points (Theorem
  12.10, windowed rows); the H with χ(H) > η and (A′) there: **answered** by §13 (Theorem 13.4). Limits of fixed
  points: window designs exist iff cf η = ω and η is not a limit of weakly inaccessibles (13.8), and at all such η
  Theorem D and ¬(K) hold (Theorem 13.17). Fixed points of uncountable cofinality: **answered** by §14 (hybrid
  designs with full blocks on a club, Theorem 14.4), and one model for all singulars that are not limits of weakly
  inaccessibles: **answered** (Corollaries 14.6–14.9). **Open:** limits of weakly inaccessibles (13.8(b), which also
  holds for hybrid designs). Earlier reduction (§12.6): an ω-valued coherent-copy Theorem B needing each point in
  < η blocks together with copy targets of size ℵ_{k+1} at every successor of a limit k; or a design using other
  information (the □-first or generic-rows routes of 12.4). Also: (F2) via name-witnesses (12.5), to be written out.
- (Q-C6) Is χ(N_η) > η consistent at the least fixed point η = ℵ_η (cofinality ω) at all, e.g. from a different
  colouring source than ρ-trees? **Answered: yes** (Theorem 13.4, from ρ-trees with windowed rows).
- (Q-C5) Is there a ZFC proof that χ(N_η) ≤ η for some η of cofinality ω1 (which would make the label layer lost
  there)? Proposition 1.4 bounds χ(N_η) ≤ 2^θ only above strongly compacts.
  **Partly answered (phase 4): no, unless η is a limit of weakly inaccessibles.** Let η be given by a definition that
  makes it, provably, a singular cardinal that is not a limit of weakly inaccessibles, for example ℵ_{ω1} or the
  ω1-st fixed point. Then by Corollary 14.8, χ(N_η) = η⁺ holds in L[K], so ZFC + GCH does not prove χ(N_η) ≤ η (if
  ZFC is consistent). Left open: limits of inaccessibles, and whether large cardinals below η that are weaker than an
  ω1-strongly compact force χ(N_η) ≤ η.

## 9. Referee record

**R1 (1 Jan 2027, blind agent referee, Claude Opus 5.5, read-only, no web; read [F], [U], [D], [E], [R] directly).**
Verdict: no ERROR; every PROVED label stands with its stated "modulo" (LIT-ρ, LIT-LHR, (GM), [E, Lemma 8.2]); nothing
downgraded. Checked item by item: Theorem 1.1, Lemma 1.2, Cor 1.3, Prop 1.4, Theorem 2.1/Lemma 2.3 (every use of
cf ω in [U] is on §2's list; limit phase starts fine), Lemmas 3.1–3.2, Cor 3.3, Prop 4.1 (density argument OK
modulo (GM)), Lemma 5.1, Theorem 5.2 (limit blocks, edge case l = λ + 1), Lemma 5.3 (split argument, GCH at cf ω1
and at ℵ_{ω2}), Lemmas 5.4–5.5 (walk tail as in [F, §2]), Theorems 5.6–5.8, Lemmas 6.1–6.5 (staircase limit rule,
ρ-bound), Theorem 6.6 (at λ = ω_n, n limit, ⟨t_ζ : ζ < ω_n⟩ ∈ M′^{(n+1)} by 6.2(d)), Cor 6.7 (factoring and product
lemma), Cor 6.8. Three fixes, all applied:
- Lemma 3.2 needs "η strong limit" (it uses 2^{|I_ν|} < η): added.
- Theorem 5.6: the tasks (1, f) need I_m ⊆ M; added "δ ⊆ M_0 since |δ| ≤ ℵ1 ≤ ℵ_m ⊆ M_0".
- §1.3 table: "cf ω_i is ω at limit i" was false for cf i = ω1; corrected (nothing depended on it).
Remark of R1: (δ1) is not needed for |P_{<i}| = ℵ_i in Theorem 5.2, only for the agreement induction.
Not refereed: §7 (SKETCH/HOPE) and §8.

**R2 (1 Jan 2027, 13:15–13:30 CET; blind agent referee, Claude Opus 5.5, read-only, no web; checked §§10–12 against
§§5–6 and [F] §§2–7, §9 directly).** Verdict: no ERROR.
- Stand: Lemma 10.1, Theorem 10.2, Lemma 10.3, Theorem 10.4, Theorem 10.5 / proof 10.6, Corollary 11.1, Lemmas 12.2,
  12.3. (β1)–(β5) correct; every use of (δ1)–(δ3) in §§5–6 is covered ((β2), (β4) are not needed).
- GAP 6a (10.6): (M^{(j_0)}, Q^J)-genericity at coordinate j_0 was not covered by "for n ∈ J". Fixed in 10.6 (B_pre's
  tasks (0, D, 1); nothing downstream uses coordinate j_0).
- GAP 6b (10.5): "Corollary 6.8 holds with Theorem 10.2's rows" was asserted without proof. Fixed: the paragraph
  after Theorem 10.5 (l(r̄) = max(j_0, ·), W_0 = P_0, (β1) at limits).
- Label bookkeeping: the label-layer parts of 10.5, 11.1, 11.4 rest on Corollary 1.3 / [E, Lemma 8.2]; their
  "modulo" now says so.
- GAP (Lemma 11.3, Theorem 11.4): at a limit k with φ_k regular (inaccessible, k = φ_k) the proof does not exclude
  cf(φ_k⁺) = φ_k and does not compute 2^{φ_k}; also "|k| < φ_k" was false when k = φ_k (conclusion unaffected) and
  preservation of cf φ_k was not argued. Fixed: 11.3 and 11.4 are now stated under (Sing) (automatic below the least
  inaccessible), the limit step is corrected, and Lemma 11.5 (Easton supports) removes (Sing); 11.5 is refereed in R3.
- (F3) pointed at the wrong part of 10.1 (it is 10.1(c), cf(i⁺) = i, not 10.1(b)): corrected. §11 now cross-refers.
- §12.3: the impossibility phrasing under a SKETCH heading is reworded as a heuristic.
**R3 (1 Jan 2027, 13:43–13:54 CET; blind agent referee, Claude Opus 5.5, read-only, no web).** Items: Definition 11.2
and (Sing), Lemma 11.3 (limit step), Lemma 11.5, Theorem 11.4 (new statement, "Which lemma"), the R2 fixes 6a/6b,
the bounded-fibre variant of Lemma 12.3, Lemma 12.4 and the Reading after it. Verdict: no ERROR; every PROVED label
stands. Applied: the factor ℵ_{j_{k′+1}} in 11.3(ii); in 11.5 the factorisation R^E ≅ R^E_{k′} * tail is named as a
standard fact and tied to (ii), and "(i) for k′ < k" added; Theorem 11.4 now reads δ < j_{k*} (the old bound left out
the last segment for successor k*); one clause l(ρ̄(b, a)) = lev*(b, a) in 6.8-with-a-base; the bounded-fibre gloss
reworded; **Lemma 12.4(c)** added (R3's Erdős–Rado argument: some pair agrees in η blocks once μ ≥ (2^θ)⁺); the
Reading de-overclaimed (the pair in (b) depends on λ, with R3's counterexample to a one-pair reading at θ = ω,
μ = ℵ1; code pairs are fixed by ρ, not by H; "must" → "should (heuristically)"; "precise form" hedged).
Not refereed by R3: §12.7 (written after R3 started; see R4).
**R4 (1 Jan 2027, 13:55–14:00 CET; blind agent referee, Claude Opus 5.5, read-only, no web; §12.7 against [F]
§§2–4).** Verdict: **ERROR in the proof of Lemma 12.9** (the demand count: with t(k) defined by |k| ≤ ℵ_{j+1}, ℵ_{j+2}
limits could demand ℵ_{j+1} slots each in P_j; counterexample with s_{n+1} ≥ ω_{s_n+2}); the statement is true after
a one-symbol repair (t(k) least j ≥ st(k) with |k| ≤ ℵ_j), now applied. Lemma 12.8 and Theorem 12.10 are correct
given the repaired 12.9 (recursion, block classification, the three ranges of ζ, injectivity of f, P_pre as target,
the case l ≤ s_0 all checked). Also applied: β_0 = sup(F ∩ η) + 1; the ρ̄ bound of 12.8 stated for every v, and
[F, 4.1(iii)] noted to hold for ordinal (limit) levels; in "What this does and does not give" the strong-limit
hypothesis and the conditional "if such an H exists" added, point (i) labelled SKETCH, the reduction to §6 labelled
HOPE.

**R5 (1 Jan 2027, 14:12–14:25 CET; blind agent referee, Claude Opus 5.5, read-only, no web; §13.0–13.5).** It checked 13.0–13.5 against §§1, 5, 6, 10,
11, 12.7 and [F, Thm 6.4, Lemma 9.2, Thm 9.6]. Verdict: **no ERROR; every PROVED label stands with its modulo**;
three minor GAPs, fixed: (1) in (W1), tops are re-grounded after every extension that is not outright-ground (step 1,
case 1, partners) and before steps 3 and 5 (g_ζ must be ground); (2) in (W6), top(r*(i)) ≤ χ(i) and cf χ(i) = cf ω_i
use the tail of stages after i enters the models; (3) in 13.4, Theorem 6.6's heights step (the (1, f) tasks) uses
(W6)'s argument. Checked OK in detail: J = 12.7's B; (Sing) only at φ_ω = η; the size count in 13.1(d) (also when n is
the last point of its segment); the Hessenberg-sum bound in 13.2 (also with st(b) = s_0 a fixed point); the ω-step
layer decision (s_ω restricted to the first m+1 segments is literally s_{m−m(n)+1} there); mixing over one
R_{m(i)}-condition; the partner argument in (e); genericity for the iteration (normal forms are only equivalent to
elements of D, which is harmless); the staircase top ladder has type ≤ η; Corollary 13.5 (inverse limit at φ_{k+ω},
tail ω_{η+2}-strategically closed).

**R6 (1 Jan 2027, 14:31–14:38 CET; blind agent referee, Claude Opus 5.5, read-only, no web; §13.6–13.10).**
Verdict: **no ERROR** in 13.7, 13.8(a)–(c) (with the Claim), 13.9; all PROVED labels stand. Two trivial GAPs, fixed:
LIT-ρ (a) for h′_v(x) < ω_{x+1} at fixed-point blocks; the demand count is 0 for j ≥ y_n or an empty interval. Two
labelling points in 13.10, fixed: the staircase bullet is now labelled SKETCH and the list of what is left is
complete; the "small part at x is ℵ_{x+1}" line in "The model" was a product computation and is wrong for the
iteration (R_{m(x)} has antichains of size x⁺, so nice names give ℵ_{x+2}). It is now flagged, and that bullet's
open point is written out, with a route via layered names (SKETCH). (The referee found this independently; the
author had reached the same point in parallel.) Also checked: levels are never limits, so (D2) at successors is all
12.10 needs; the ρ̄-bound at a singular fixed point x needs no regularity; the "iff" and the examples of 13.9.

**R7 (1 Jan 2027, 14:36–14:42 CET; blind agent referee, Claude Opus 5.5, read-only, no web; Lemma 13.11 and its
positions).** Verdict: **no ERROR, no real GAP**. Points applied: (1) "canonically" is replaced by taking the
◁-least q, which lies in the models because pos does not occur in the statement; (2) δ′ is a limit, so
pos(i) + 2 < δ′, and δ′ = η for J = (s_0, η); (3) the citation for |{x : st(x) = a}| ≤ |a| + ℵ0 names the counting
step of 13.8(c). Checked OK: raising blocks start at successor tops; ρ inside a block is < ω_x also at a singular
fixed point x (finite maxima of order types < ω_x); ht_i(w_{pos(i)+2}) ≥ δ_i whatever blocks come earlier, because
they never appear in the tail; ρ(y, w_{δ′}) = 0; injectivity and the bounds for pos. The referee notes that the
(1, f) tasks at a fixed-point level x still need x ∈ M_ν for some ν < x, which is the (W6) hull remark of 13.10
(SKETCH).

**R8 (1 Jan 2027, 14:41–14:48 CET; blind agent referee, Claude Opus 5.5, read-only, no web; Lemmas 13.12–13.13).**
Verdict: **Lemma 13.12 PROVED** after two fixes; **Lemma 13.13's proof is correct but its label was wrong (ERROR in
the label, not in the mathematics).**
- 13.12 fixes: (1) the hypothesis now states that the segments are consecutive intervals with j_k ≥ k, and cites
  11.3(iii)'s ZFC proof (valid for singleton segments) instead of 13.10; (2) the normal form is taken before the
  end-block, so every step holds outright.
- 13.13 fixes: the label is now "modulo (i), (iii) for the singleton-segment model", since 11.3(ii) read literally is
  false at a limit of the singleton variant; (ii) is restated as (ii′) in the Consequence paragraph, whose induction
  was misattributed and is now a simultaneous induction of (i), (ii′), (iii); surjections replace bijections for
  γ < x; the §0 table and the 13.10 bullet now carry the same "modulo".
- Checked OK: density of deciding conditions via a play of length ℵ_{j_k}+1; the end-block is legal in Q_i (no
  order-type bound in [F, Def 6.0]); the canonical limit rule is [F, Lemma 6.1(b)]'s strategy; γ_λ(i) < ω_{i+1}; the
  counts D_k ≤ x⁺ and |𝒩| ≤ x⁺; the density argument; D_x ⊆ M_ν.

**R9 (1 Jan 2027, 14:50–14:58 CET; blind agent referee, Claude Opus 5.5, read-only, no web; Definition 13.14,
Lemma 13.15).** Verdict: **no ERROR**; one minor GAP, fixed. In the limit bound d_k ≤ φ_k⁺, the coordinate name sets
at a limit k′ have size φ_{k′}⁺⁺, not d_{k′+1}. This is still < φ_k, so the conclusion stands. Wording fixed: the
index shift of the segments; "dense subset of size ≤ x⁺"; (Sing) also at the last stage φ_θ = η (cf ω). Stale
text fixed: the Consequence for 13.10 after 13.13 no longer calls the model SKETCH; its false remark that (i)
depends on 13.13 is removed (13.13 is needed only for d_{k+1} = x⁺); and 13.10's list is split into proved items and
what was left. Checked OK: S_k = {φ_k} at limits and j_{k+1} = φ_k + 1; (iii) in ZFC via [F, 6.1(b)]'s strategy;
|Q_x| = x⁺ and the x⁺⁺-c.c.; Lemma 10.1 over V^{R_k} after a limit, and the nice-name count
ℵ_{j_{k+1}}^{ℵ_{j_k}} = ℵ_{j_{k+1}}, which needs 13.13's d_k = x⁺; 11.3's limit step needs (ii) only in the form (ii′).

**R10 (1 Jan 2027, 14:52–15:04 CET; blind agent referee, Claude Opus 5.5, read-only, no web; §13.16–13.18).**
Verdict: **no mathematical ERROR; both labels stand** after three small fixes, all applied: (N3) uses
max(top, g(x)) + ω, so that it is an extension on every branch; (N4) states step 5 at x; and in 13.17 a wrong
clause calling ĝ(x) a name is removed (ĝ is the staircase function in V[K], an ordinal < x⁺). So Lemma 13.16 is
PROVED (from 13.12, 13.13, 13.15), and Theorem 13.17 is PROVED modulo LIT-ρ, LIT-LHR. Checked OK:
- the small parts (N0), including n just above a fixed point;
- re-grounding at non-fixed i (N1);
- the name-valued limit rule (N2);
- that names suffice for (e), since [F, §2]'s "large-min-C cofinal" quantifies over the model, so R5's "g_ζ must be
  ground" was over-cautious;
- the mixing and the partner argument (N4);
- the hull (N5), also when st(x) is itself a fixed point;
- χ(x) via genericity (N6), and (N7);
- every implicit use of groundness (𝔇, its least element, normal forms, (W7), (c)–(e), ĝ, the stable classes,
  Lemma 6.3's suprema);
- that i + 1 < ω_i occurs only in Raise, and "δ ⊆ M_0" only in the (1, f) and colour tasks.
Corollary 13.18 (SKETCH) does not overclaim; its slips (L[K_{<k+1}], the length, 11.4's factor argument) are fixed.

**R11 (1 Jan 2027, 15:33–15:47 CET; blind agent referee, Claude Opus 5.5, read-only, no web; §14).**
Verdict: **no item of §14 is wrong; every PROVED label stands** with its stated "modulo". The gaps were wording and
bookkeeping, and all eight fixes are applied:
1. 14.3′, 14.4, the bold summary after it and the §0 row now say **singular** fixed point. A regular η has no hybrid
   design, since s_0 ≥ cf η is impossible.
2. 14.10 no longer overclaims: 14.8 covers all of them below any bound, and 14.9 is the V_κ form. The obstruction
   bullet names window and hybrid designs, or any design with nonempty copy domains and ≤ μ-fold overlap.
3. 14.2 writes out why ℵ_{s_0+1} + ℵ_l is absorbed into the bound.
4. In 14.3, Z = {c_ν : ν a nonzero limit}.
5. The hybrid 13.8(a) remark iterates max(α_n, U(α_n)) + 2.
6. 14.7 states the simultaneous induction, and the singular-limit count uses nice names N_{k₁} (R9's point).
7. In 14.4 item 4, the canonical rule is applied where ω_i ≥ λ.
8. This record is added.

Also added by the author: in Lemma 14.5, the hypothesis that P↾p is λ-strategically closed for every p. This holds
for all forcings here.

Checked OK:
- 14.0: Fodor.
- 14.2:
  - full blocks: the positions ζ = s_u and s_u ≤ ζ < s_v, (2.5), and Inc ≤ |Inc| per block;
  - edges with l ≤ s_0;
  - A_0 misses nothing;
  - f is injective across windowed and full blocks.
- 14.3:
  - all four demand types on every P_j, including j = s_0 and j ∈ Z;
  - ω_z = [0, ω_{s_0+1}) ⊔ ⊔ [ω_j, ω_{j+1});
  - the localisation of the Claim to I_ν;
  - U(l) ≤ y_ν.
- 14.4:
  - (Sing) up to k_η, and 11.3's limit step at η of cofinality θ (θ-sequences already in V, since θ < ℵ_{j_0});
  - (A′) at full blocks;
  - (N5) with Z ⊆ M_0, and the three position types of 13.11;
  - the fusion of length η needs no limit at η;
  - the staircase ladder has order type ≤ 2·η = η, and the diagonal ladder of type η has cf θ, as in §6.
- 14.5: the colouring is assembled in V from a play of length λ, so no final lower bound is needed.
- 14.6:
  - the non-fixed case (k is not a limit);
  - the restart after {φ_k} is exactly 13.0's, 13.16's or 14.4's R;
  - the ω_{η+1}-closed remainder and 14.5.
- 14.7: the e_k bounds, including the successor after a limit (x⁺⁺) and inaccessible direct limits.
- 14.8: choosing φ_k ≥ sup(W ∩ η) leaves no direct limits over V′.
- 14.9: absoluteness to V_κ^{L[K]}.

**R12 (1 Jan 2027, about 16:05–16:16 CET; blind agent referee, Claude Opus, read-only, no web, nothing run; COF §15,
and FREE2 D.1, D.2 as inputs).** Verdict: **no failing step**. Three items needed small fixes; all fixes and nits
were applied at about 16:17.

| item | verdict | fix applied |
|---|---|---|
| 15.1(a) | HOLDS | none |
| 15.1(b) | HOLDS (nit) | R12 checked every step: Mis(l) ⊆ I_ν; the gap chain; N_ν(m); D_x; D.2(c); Inc-only at full blocks; \|Z\|·ℵ_m = ℵ_m; block m via S_{xα}; closure. Nit applied: the full blocks "add to A_0" only in (β). |
| 15.2 | HOLDS WITH FIX | F.2 bullet: "J definable from η" replaced by "J = dom g ∈ M′_0" (s_0 is a free choice; FREE2 §E fix 3). Nits applied: attach and the walk bound are ρ-facts ([FR] §5.1), not 14.4 item 6; heights in case (iii) come from TOWER 12.3's (N5); the design sits in M_0 inside the SCP's proof. |
| 15.3, its Remark | HOLDS | none |
| 15.4(a)–(c) | HOLDS | none |
| 15.4(d) | HOLDS (nit) | stale "referee pending" replaced: FREE2 §D was refereed by F2 |
| 15.5 | HOLDS WITH FIX (bullet 3) | added: TOWER 14.2's covering W(u, r̄), hence K(l) and (W), contains P_l wholesale for every row system, so K(l) ≥ ℵ_{l+1} stands; D.1 changes the actual agreement only. Added also what neither text decides. |
| 15.6 | HOLDS WITH FIX | staircase row: limit levels of every cofinality < η, in both columns (e.g. s_0 + ω_1); verdict "none" stands |
| FREE2 D.1, D.2 | HOLD | (D.1 nit: g_b(ζ) is defined in 15.1) |

*R12 on TOWER 14.5 versus COF 15.5.* Both are right, about different objects. TOWER 14.5(1)–(2) hold for the rows of
TOWER 14.0 (d^b_ζ on H′_b only; an admissible colouring can be chosen to make a level-l edge agree at all ℵ_{l+1}
upper positions of P_l), and for the row-independent covering K(l) of every row system. 15.5 holds for the (A″)-rows
with E-data on level-(m+1) edges (m ∈ J*) with |S_{xα}| ≤ ℵ_m, i.e. the arms and the T^{π*}-targets. TOWER's SKETCH
for cf η > ω and the "modulo (A″) for hybrid designs" of TOWER Remark 14.6 are discharged by 15.1.

*R12 follow-up (about 16:18–16:21), on 15.4(c′), added after the first pass:* HOLDS WITH FIX (wording).
- s_0 := cf x is a legal base.
- X.1 (a), (b) and the audit in (c) are cofinality-free. In particular, TOWER 12.3's bullet on cf > ω coordinates
  uses only x^{cf x} = x⁺, ℵ_{x+2}-c.c. and cf χ(x) = cf x, none of which R^x changes.
- Σ^X plays have length ≤ x + 1. (d)–(f) and the 𝔻4 conclusion follow.
- Fix applied: X.1(f), and with it X.2, are restated for the extended placement. R12 also confirmed that the five
  first-pass fixes are correctly applied.

## 10. Every non-fixed point ℵ_δ (upgrades §7.1)

**Setting.** V ⊨ ZFC + GCH with a fixed well-order of H(Θ)^V. δ is a limit ordinal with |δ| < ℵ_δ (δ is not a
fixed point of the ℵ-function), η = ℵ_δ, θ = cf δ. A **base** for δ is an ordinal j_0 < δ that is 1 or a successor,
with |δ| ≤ ℵ_{j_0}. Bases exist: take j* < δ with |δ| ≤ ℵ_{j*} (possible as |δ| < ℵ_δ = sup_{j<δ} ℵ_j) and
j_0 = j* + 1 < δ. For δ < ω2, j_0 = 1 is a base, and then everything below is §§5–6 (with one harmless change in
§6's block 0, noted in 10.6). Fix a base and put **J = [j_0, δ)**. The arithmetic used, in place of (δ1)–(δ3):
- (β1) |δ| ≤ ℵ_{j_0};
- (β2) every limit j ≤ δ has cf j ≤ |δ| ≤ ℵ_{j_0};
- (β3) i + 1 < ω_i for every i ∈ J (i = j_0 = j′ + 1: |j_0 + 1| = |j′| ≤ ℵ_{j′} < ℵ_{j_0}; i > j_0: |i + 1| ≤ |δ| ≤
  ℵ_{j_0} < ℵ_i; i = j_0 = 1: 2 < ω1);
- (β4) there is no fixed point ι = ℵ_ι (in particular no weakly inaccessible) with j_0 < ι ≤ δ, since such ι would give
  |δ| ≥ ι = ℵ_ι > ℵ_{j_0};
- (β5) |j| < ℵ_j for every successor ordinal j (j = j′ + 1: |j| = |j′| ≤ ℵ_{j′} < ℵ_j).

Only the levels i ∈ J are used: trees <_i, heights ht_i, h_v = ⟨ht_i(v) : i ∈ J⟩, LHR coordinates i ∈ J,
I_m = (m, δ) for m ∈ J. **lev*(u, v) = max(j_0, lev(u, v))**. The level-n colours (n ∈ J) are the ordinals < ω_n.

**Lemma 10.1 (the product Q^J; replaces Lemma 5.3). PROVED.** Let j_0 ≥ 1 and J ⊆ [j_0, Λ) with Λ an ordinal,
|Λ| ≤ ℵ_{j_0+1}. Let K be Q^J-generic over V (full support). Then:
- (a) Q^J is ω_{j_0+1}-strategically closed; Q^J_{≥j} is ω_{j+1}-strategically closed (j ≥ j_0). So Q^J adds no
  sequences of ordinals of length ≤ ℵ_{j_0}.
- (b) |Q^J_{<j}| ≤ ℵ_j for every successor ordinal j (by (β5) and GCH, ∏_{i∈J∩j} ℵ_{i+1} ≤ ℵ_j^{|j|} = ℵ_j).
- (c) V[K] has the cardinals and cofinalities of V, satisfies GCH, and V's □-sequences remain □-sequences.
- (d) For i ∈ J and β < ω_{i+1}, G^{(i)}↾β is countably chromatic in V[K] (modulo LIT-LHR).

*Proof.* (a), (d): as in Lemma 5.3. (c) *Regularity.* Let γ be a regular cardinal of V, ℵ_{j_0+1} < γ ≤ ℵ_{Λ+1}, and
suppose the smaller V-cardinals are cardinals of V[K] and cf^{V[K]} γ = κ′ < γ. κ′ is regular in V[K], hence in V.
κ′ ≤ ℵ_{j_0} is impossible by (a). κ′ cannot be a regular limit cardinal > ℵ_{j_0}: it would be a fixed point
ι = κ′ = ℵ_ι ≤ ℵ_Λ, so ι ≤ Λ, ι ≤ |Λ| ≤ ℵ_{j_0+1}, hence ι ≤ j_0 + 1; with ι > ℵ_{j_0} ≥ j_0 this gives
ι = j_0 + 1, a successor ordinal and not a cardinal. So κ′ = ℵ_{l+1} with l + 1 > j_0, and the split at l + 1 of Lemma
5.3(c) applies verbatim, with (b) for the successor l + 1. Cardinals ≤ ℵ_{j_0+1} are preserved by (a). |Q^J| ≤
ℵ_Λ^{|Λ|} ≤ ℵ_{Λ+1} (|Λ| < ℵ_Λ unless Λ ≤ j_0 + 1, a trivial case), so Q^J is ℵ_{Λ+2}-c.c. *GCH.* 2^{ℵ_j} for j ≤ j_0: by (a). Successor j > j_0: the split at j
and nice names, as in Lemma 5.3. Limit j ∈ (j_0, Λ]: ℵ_j is not inaccessible (as for κ′), so it is a singular strong
limit in V[K] and 2^{ℵ_j} = ℵ_j^{cf j}, with cf j ≤ |Λ| ≤ ℵ_{j_0+1}. If cf j ≤ ℵ_{j_0}, by (a) these sequences are
those of V, and there are ℵ_{j+1} of them. If cf j = ℵ_{j_0+1}, split Q^J = Q^J_{<j_0+1} × Q^J_{≥j_0+1}: the second
factor adds no sequences of length ℵ_{j_0+1}, and the first has size ≤ ℵ_{j_0+1} by (b), so it adds at most
(ℵ_{j+1})^{ℵ_{j_0+1}} = ℵ_{j+1} nice names for such sequences (the case ℵ_{ω2} of Lemma 5.3). Above ℵ_{Λ+1}: nice
names. ∎

**Theorem 10.2 (Theorem B with a base; replaces Theorem 5.2). PROVED modulo LIT-ρ.** Assume □_{ℵ_δ} and let H on
ℵ_{δ+1} satisfy (A_J): H_i↾L^i_ζ is countably chromatic for every i ∈ J and ζ < ω_{i+1}. Then there is
Φ: ℵ_{δ+1} → ω^{ℵ_δ} with Φ(u) ≠ Φ(v) and |agree(Φ(u), Φ(v))| ≤ ℵ_{lev*(u,v)} for every edge {u, v}.

*Proof.* Theorem 5.2's proof with: ℵ_δ = P_0 ⊔ ⊔_{i∈J} P_i, |P_0| = ℵ_{j_0}, |P_i| = ℵ_{i+1}; then |P_{<i}| = ℵ_i for
i ∈ J (i = j_0: |P_0|); injections π_i: ω_i → P_{<i}; Φ(v)↾P_0 ≡ 0 and R_i(v) (i ∈ J) defined as there. For an edge
u < v let l = lev*(u, v) and A_i, A_{<i} as there.
- Blocks below l: A_{<l} ⊆ P_{<l}, of size ℵ_l.
- i ∈ J, i ≥ l: ρ(u, v) < ω_{lev(u,v)} ≤ ω_i, so u <_i v; ρ̄(u, v) = e^l_v(u) < ω_l since u ∈ pred_l(v) (Lemma 5.1(iii)),
  so |Inc| < ℵ_l; {u, v} ∈ H_i, so d^i_ζ separates them above ht_i(v). Hence |A_i| ≤ ℵ_l + |A_{<i}|.
- At limit i: |A_{<i}| ≤ |i|·ℵ_l = ℵ_l, because |i| ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_l (β1).
- Φ(u) ≠ Φ(v) at block l. ∎

**Lemma 10.3 (Raise with a base; replaces Lemma 5.5). PROVED modulo LIT-ρ.** Let p ∈ P (the □_{ℵ_δ}-forcing of §5.3),
y ≤ γ_p, f ∈ ∏_{i∈J} ω_{i+1}. Some q ≤ p has ρ(y, γ_q) = 0 and ht_i(γ_q) > f(i) for every i ∈ J, canonically.

*Proof.* Lemma 5.5's construction with stages ν < δ: for ν ∈ J the shifted block with δ_ν = f(ν) + 1 and order types
≤ ω_ν; for ν < j_0 the trivial step w_{ν+1} = w_ν + 1, C_{w_{ν+1}} = {w_ν} (so ρ(w_ν, w_{ν+1}) = 0); limits as
there. For i ∈ J, the computation of Lemma 5.5 gives ρ(w_{i+1}, w_δ) = max({i + 1} ∪ tail terms), each tail term being
0 or < ω_{μ+l′} ≤ ω_i, and i + 1 < ω_i by (β3). So w_{i+1} <_i w_δ and ht_i(w_δ) > ht_i(w_{i+1}) ≥ δ_i > f(i). ∎

**Theorem 10.4 (¬(K) at every non-fixed point). PROVED modulo LIT-ρ and LIT-LHR.** Let K be Q^J-generic over V,
J = [j_0, δ). In V[K] (cardinals, cofinalities and GCH of V): χ(A(ℵ_δ, ω_{m+2})) > ℵ_m for every successor m ∈ J, so
(K) fails at ℵ_δ and χ(N_{ℵ_δ}) ≥ ℵ_δ.

*Proof.* Theorems 5.6–5.8 with Lemma 10.1 for Lemma 5.3, Theorem 10.2 for Theorem 5.2, Lemma 10.3 for Lemma 5.5. The
index-dependent points of Theorem 5.6 (SCP_m⁺, m ∈ J successor):
- *δ ⊆ M_0:* δ ∈ M_0, |δ| ≤ ℵ_{j_0} ≤ ℵ_m and ω_m ⊆ M_0.
- *Q^J_{<m} ⊆ M:* |Q^J_{<m}| ≤ ℵ_m by Lemma 10.1(b) (m successor), and ω_m ⊆ M.
- *Capture witnesses in the ground:* they are functions on I_m, |I_m| ≤ |δ| ≤ ℵ_{j_0}; Lemma 10.1(a).
- Fusion, tops, cf χ(i) = ω_m: as in Theorem 5.6.
Theorem 5.7: H^{(m)} (lev = m + 1 and LHR at every i ∈ I_m) satisfies (A_J) (H^{(m)}_i = ∅ for i ≤ m), its edges have
lev* = lev = m + 1, and the pointwise suprema g_λ (λ < ω_{m+1}) are < ω_{i+1} for i ∈ I_m. Theorem 10.2 maps
H^{(m)} into A(ℵ_δ, ω_{m+2}), and Transfer (Lemma 5.4) finishes as in Theorem 5.8; the successor m ∈ J are cofinal
in δ. ∎

**Theorem 10.5 (Theorem D at every non-fixed point). PROVED modulo LIT-ρ and LIT-LHR; the label-layer and 6.8 parts
also modulo Corollary 1.3 / [E, Lemma 8.2].** In V[K] as in Theorem 10.4, **χ(N_{ℵ_δ}) = ℵ_{δ+1}**, and (with
□_{ℵ_δ} in V) Row wins the label layer of 𝔊_{ℵ_δ}; Corollary 6.8 holds with Theorem 10.2's rows.

*Corollary 6.8 with a base (R2 fix 6b).* (a) is unchanged (it uses only χ(H) > ℵ_δ and the agreement bound < ℵ_δ).
(b): for r̄ < ℵ_δ let l(r̄) = max(j_0, least i ≥ 1 with r̄ < ω_i); put W_0 = P_0 and W_i = P_i for i ∈ J, i < l; for
i ∈ J, i ≥ l, W_i as in 6.8(b). Then |W_{<i}| ≤ ℵ_l by induction (|P_0| = ℵ_{j_0} ≤ ℵ_l; at limits |i| ≤ ℵ_{j_0} ≤ ℵ_l
by (β1)), and the proof of Theorem 10.2 gives agree(Φ_a, Φ_b) ∩ P_i ⊆ W_i when ρ̄(b, a) = r̄ (P_0 ⊆ W_0 trivially); here
l(ρ̄(b, a)) = lev*(b, a), since ρ ≤ ρ̄ and ρ̄(b, a) < ω_{lev(b,a)} (Lemma 5.1(iii)) (R3).
The rest of 6.8(b) is unchanged.

**10.6 The proof of Theorem 10.5: §6 with a base.** H^{(J,δ)}: u < v adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for
every i ∈ J with i ≥ lev*(u, v). It satisfies (A_J) (Lemma 6.1's proof; an edge of H_i, i ∈ J, has lev* ≤ i), so
Theorem 10.2 maps it into N_{ℵ_δ}. The rest is §6 with these substitutions.
- *Blocks (Lemma 6.2).* B_pre = [0, ω_{j_0}) and B_n = [ω_n, ω_{n+1}) for n ∈ J; bl(ζ) ∈ {pre} ∪ J, and we write
  bl(ζ) + 1 := j_0 for ζ ∈ B_pre, so that ζ < ω_i iff bl(ζ) + 1 ≤ i, for i ∈ J. M_0 is the hull of
  ω_{j_0} ∪ {q, ẋ, g, Q^J, ⟨Ċ^{(i)} : i ∈ J⟩} (so δ ⊆ M_0 by (β1)); models of B_pre have size ℵ_{j_0}; M_{ω_n}
  (n ∈ J) is the hull with ω_{n+1}, and models of B_n have size ℵ_{n+1}. At stages of B_pre the small part is trivial
  and all coordinates i ∈ J are fused; at stages of B_n the small part is Q^J_{≤n} (size ≤ ℵ_{n+1}, Lemma 10.1(b),
  so Q^J_{≤n} ⊆ M_ν) and the fused coordinates are I_n. Coordinate i ∈ J is fused at the stages < ω_i and finished at
  ω_i (for i = j_0: at the end of B_pre). Capture witnesses are functions on I_n, of size ≤ ℵ_{j_0}: in the ground.
  Tasks of B_pre come from M^{(j_0)}; (e) is needed, and proved, only for n ∈ J. (R2 fix 6a) At i = j_0, 6.2(a),(b)
  need (M^{(j_0)}, Q^J)-genericity of q*: B_pre's tasks (0, D, 1), D ∈ M^{(j_0)} dense, are met with the small part
  trivial, so q* ≤ r′ ∈ D ∩ M^{(j_0)}. Nothing downstream uses coordinate j_0 of the LHR structure, since every captured
  edge has lev* ≥ j_0 + 1.
- *Levels (Lemmas 6.3, 6.4).* Levels n ∈ J. The staircase starts at level j_0, whose colours are all k < ω_{j_0};
  Lemma 6.3 at n = j_0 ≥ 1 is [F, Lemma 7.1] (chains of length ω_{j_0+1} along <_{j_0+1}, an injection of ω_{j_0+1}
  into ω_{j_0}). In Lemma 6.4, write n ∈ J as μ + k with μ = j_0 or a limit > j_0; the tail computation is unchanged,
  with y*_{j_0} = min C_λ; tp(C_λ ∩ y*_n) ≤ otp([j_0, n))·2 < ω_{n+1} since |n| ≤ ℵ_{j_0} < ℵ_{n+1}.
  ĝ(i) = sup_{n∈J∩i} g*_n(i) < ω_{i+1}.
- *Diagonal ladder (Lemma 6.5).* (i) becomes ρ(w_ν, w_{ν+1}) < ω_{bl(ν)+1}, with bl(ν) + 1 = j_0 on B_pre; the stages
  of B_pre only raise or attach (ρ = 0). (d): for ν ∈ B_n, n ∈ J, ν ≥ ω_n gives lev(u, α) ≥ n + 1.
- *Theorem 6.6.* Tasks X = {(0, n, k) : n ∈ J, k < ω_n} ∪ {(1, f) : f ∈ ∏_{i∈J} ω_{i+1}}; p_0 ∈ M′^{(j_0)}; the colour k
  of α is assigned to the least n ∈ J with k < ω_n (n = j_0 if k < ω_{j_0}); the captured x_ν (ν ∈ B_n) has
  lev*(x_ν, α) ≥ n + 1, so every LHR coordinate required of the edge {x_ν, α} lies in I_n.
- *Transfer and GCH:* Lemma 5.4 and Lemma 10.1(c).
(With j_0 = 1 this differs from §6 only in that §6's block B_0 = [0, ω1) also served the level-0 colours k < ω; here
they are level-1 colours, handled in B_1.) ∎

*Remark.* The proof uses δ only through (β1)–(β5) and "δ is a limit". At a fixed point no base exists: (β1) fails for
every j_0 < δ.

## 11. One model for all non-fixed-point singulars (upgrades §7.2)

**Corollary 11.1 (one product model below ℵ_{ω_{j_0+1}}). PROVED modulo LIT-ρ and LIT-LHR (label layer: also
Corollary 1.3 / [E, Lemma 8.2]).** Let j_0 be 1 or a
successor ordinal, and K Q^{[j_0, ω_{j_0+1})}-generic over L. In L[K], for every limit δ with j_0 < δ < ω_{j_0+1}:
(K) fails at ℵ_δ, χ(N_{ℵ_δ}) = ℵ_{δ+1}, and Row wins the label layer of 𝔊_{ℵ_δ}. For finite j_0 = n ≥ 1 this is
**every singular η < ℵ_{ω_{n+1}}**, of every cofinality ≤ ω_n (j_0 = 1 is Corollary 6.7).

*Proof.* j_0 is a base for each such δ (|δ| ≤ ℵ_{j_0}). Factor Q^{[j_0,ω_{j_0+1})} ≅ Q^{[δ,ω_{j_0+1})} × Q^{[j_0,δ)}.
V_δ = L[K_{[δ,ω_{j_0+1})}] satisfies GCH with L's cardinals (Lemma 10.1, Λ = ω_{j_0+1}), the upper factor is
ω_{δ+1}-strategically closed, so Q^{[j_0,δ)} is the same poset in V_δ, and K_{[j_0,δ)} is generic over V_δ. Apply
Theorems 10.4–10.5 over V_δ. L's □-sequences survive (Lemma 10.1(c)). ∎

Corollary 11.1 cannot reach ℵ_ω and ℵ_{ω_{ω+2}} at once: a base j_0 > ω omits ℵ_ω, and j_0 < ω gives only δ < ω_ω.
A single full-support product with all coordinates has the problem of §7.2: for large δ, the low coordinates add new
functions on index sets of size |δ|. The repair is to force the low coordinates **first** and compute the higher
coordinates in the extension, so that the low generics lie in the ground of every later capture.

**Definition 11.2 (the segment iteration).** Thresholds: j_0 = 1; j_{k+1} = ω_{j_k} + 1; for limit k,
φ_k = sup_{k′<k} j_{k′} and j_k = φ_k + 1. Segments S_k = [j_k, j_{k+1}) = [j_k, ω_{j_k}]. For an ordinal k*, let
R_{k*} be the full-support iteration ⟨R_k, Ṡ_k : k < k*⟩ with Ṡ_k = (∏_{i∈S_k} Q_i)^{V^{R_k}}, the full-support
product of the C-sequence adders on the ω_{i+1} (i ∈ S_k) **as computed in V^{R_k}**.

Facts: j_k is 1 or a successor; φ_k is a fixed point (φ_k = sup_{k′<k} (ω_{j_{k′}} + 1) = ω_{φ_k}, by continuity of
the ℵ-function); |j_{k+1}| = ℵ_{j_k}.

Note: cf φ_k = cf k for limit k, and k ≤ φ_k; so **if φ_k is regular then k = φ_k is (weakly, hence under GCH
strongly) inaccessible**. Every inaccessible below sup_k j_k is some φ_k (segments contain no fixed points).
Hypothesis **(Sing)**: φ_k is singular for every limit k ≤ k*. It holds whenever k* < the least inaccessible (then
every φ_k, k ≤ k*, is below it), and for every k* if V has no inaccessibles.

**Lemma 11.3 (preservation). PROVED under (Sing)** (R2: without (Sing) the limit step at an inaccessible φ_k is not
covered; see Lemma 11.5 for Easton supports). Let V ⊨ GCH. For every k ≤ k*:
- (i) V^{R_k} has the cardinals and cofinalities of V and satisfies GCH;
- (ii) R_k has a dense subset of size ≤ ℵ_{j_k} (j_{k*} defined by the same rule);
- (iii) in V^{R_k}, the remainder R_{k*}/R_k is ω_{j_k+1}-strategically closed; so it adds no sequences of ordinals of
  length ≤ ℵ_{j_k}.

*Proof.* (iii): in V^{R_{k′}}, Ṡ_{k′} is ω_{j_{k′}+1}-strategically closed (Lemma 10.1(a)), and j_{k′} ≥ j_k for
k′ ≥ k; a full-support iteration of λ-strategically closed forcings is λ-strategically closed (II plays the
strategies coordinatewise, using names; [F, §2] states the product case, and the iteration case is the standard
one). Induction on k for (i), (ii).
- *Successor.* V^{R_{k+1}} = V^{R_k}[K_k] with K_k generic for the product over S_k computed in V^{R_k}, which
  satisfies GCH by (i). Lemma 10.1 applies there with j_0 := j_k and Λ := j_{k+1}, since |j_{k+1}| = ℵ_{j_k}: so (i)
  holds at k + 1, and |Ṡ_k| ≤ ∏_{i∈S_k} ℵ_{i+1} ≤ ℵ_{ω_{j_k}+1}^{ℵ_{j_k}} = ℵ_{j_{k+1}} (GCH; ℵ_{j_{k+1}} = ℵ_{ω_{j_k}+1} is regular
  and > ℵ_{j_k}). R_k is ℵ_{j_k+1}-c.c. (size ℵ_{j_k}), so there are ≤ (ℵ_{j_{k+1}})^{ℵ_{j_k}} = ℵ_{j_{k+1}} nice names for
  elements of Ṡ_k; this gives (ii) at k + 1.
- *Limit k (φ_k singular by (Sing)).* (ii): full support gives ≤ ∏_{k′<k} ℵ_{j_{k′+1}} ≤ φ_k^{|k|} ≤ φ_k^{φ_k} =
  φ_k⁺ = ℵ_{j_k} (|k| ≤ φ_k; GCH in V; R2 corrected the earlier "|k| < φ_k", false when k = φ_k). (i): a V-cardinal
  μ < φ_k satisfies μ ≤ ℵ_{j_{k′}} for some k′ < k; in V^{R_{k′}} it is a cardinal with its V-cofinality (induction),
  and by (iii) for k′ the remainder does not change this. φ_k is a limit of preserved cardinals. *cf φ_k* (R2): let
  μ = cf^V φ_k < φ_k; μ stays regular by the above and a V-cofinal μ-sequence survives, so cf φ_k = cf μ = μ in
  V^{R_k}. *φ_k⁺*: a regular cardinal of V^{R_k}; if cf^{V^{R_k}}(φ_k⁺) = κ′ < φ_k⁺ then κ′ ≤ φ_k, and κ′ ≠ φ_k as
  φ_k is singular there, so κ′ < φ_k; choose k′ with κ′ ≤ ℵ_{j_{k′}}: φ_k⁺ is regular in V^{R_{k′}} and the
  remainder adds no κ′-sequences, a contradiction. Above φ_k⁺, R_k is φ_k⁺⁺-c.c. by (ii). GCH: 2^μ for μ < φ_k is
  computed in V^{R_{k′}} (no new subsets of μ afterwards); φ_k is a strong limit, so 2^{φ_k} = φ_k^{cf φ_k}, and all
  cf φ_k-sequences lie in V^{R_{k′}} for k′ with ℵ_{j_{k′}} ≥ cf φ_k, where their number is φ_k⁺; above φ_k, nice
  names. ∎

**Lemma 11.5 (Easton supports: no (Sing) needed). PROVED modulo the standard facts on Easton-support
iterations (strategic closure; factorisation R^E ≅ R^E_{k′} * tail) (refereed: R3, §9).** Let R^E_{k*} be the iteration of Definition 11.2 with the same iterands and
**Easton support**: supp(p) ∩ k is bounded in k for every limit k ≤ k* with φ_k inaccessible (direct limits there,
inverse limits at all other limits). Then (i)–(iii) of Lemma 11.3 hold for R^E without (Sing).

*Proof.* (iii): the tail from k′ is an Easton-support iteration of iterands forced to be λ-strategically closed,
λ = ω_{j_{k′}+1}, and every direct-limit stage k > k′ has k = φ_k ≥ j_{k′+2} > λ, with k regular in V^{R^E_{k′}}
(|R^E_{k′}| < k by (ii); this is also what makes the factorisation R^E ≅ R^E_{k′} * (Easton tail computed in
V^{R^E_{k′}}) available, R3). II plays the iterands' strategies coordinatewise (names); at a limit step ν < λ of the
play the union of < λ supports is bounded below each direct-limit stage k (a union of < λ < k = cf k bounded sets),
so the coordinatewise lower bound is a condition. This is the standard argument (the closed case is in Cummings'
Handbook chapter, §7; strategic closure is the same proof). (i), (ii) by induction: successors and limits k with φ_k
singular are as in Lemma 11.3 (its limit argument uses only (i), (ii), (iii) for k′ < k and cf φ_k < φ_k; the
bound in (ii) only improves with smaller supports). *Limit k with φ_k inaccessible, κ := k = φ_k.* Every condition
has support bounded in κ, so R^E_κ = ⋃_{k′<κ} R^E_{k′} has a dense subset of size ≤ Σ_{k′<κ} ℵ_{j_{k′}} = κ ≤ κ⁺ =
ℵ_{j_κ}: (ii). Cardinals and cofinalities < κ, and GCH below κ: as in Lemma 11.3, via the tails. *κ stays regular:* a
cofinal μ-sequence, μ < κ, would lie in V^{R^E_{k′}} for ℵ_{j_{k′}} ≥ μ (by (iii)), where κ is regular since
|R^E_{k′}| < κ. Above κ: |R^E_κ| = κ gives the κ⁺-c.c.; so cardinals and cofinalities ≥ κ⁺ are preserved, and
2^κ ≤ (κ^κ)^κ = κ⁺ by counting nice names; above κ, nice names. ∎

**Theorem 11.4 (one model, all non-fixed points). PROVED modulo LIT-ρ and LIT-LHR (label layer: also Corollary 1.3 /
[E, Lemma 8.2]).** Let V = L (or any GCH ground with □_η for all singular η), k* an ordinal, and K generic for
R_{k*} under (Sing), or for R^E_{k*} (Lemma 11.5) with no restriction on k*. In V[K] (cardinals, cofinalities and GCH of V),
for **every limit δ < j_{k*} that is not a fixed point of the ℵ-function**, of any cofinality (R3: the earlier
"δ < sup_{k<k*} j_k" left out the last segment when k* is a successor; same proof):
(K) fails at ℵ_δ, χ(N_{ℵ_δ}) = ℵ_{δ+1}, and Row wins the label layer of 𝔊_{ℵ_δ} (with CI_{ℵ_δ} from □_{ℵ_δ}).

*Proof.* *Coverage.* Let k be least with δ < j_{k+1}. If k = 0, δ ≥ 1 = j_0. If k = k′ + 1, δ ≥ j_{k′+1} = j_k. If k
is a limit, δ ≥ j_{k′+1} for all k′ < k, so δ ≥ φ_k; δ ≠ φ_k (a fixed point), so δ ≥ φ_k + 1 = j_k. As δ is a limit
and j_k is not, j_k < δ < j_{k+1} = ω_{j_k} + 1. So δ ≤ ω_{j_k}, |δ| ≤ ℵ_{j_k}, and j_k is a base for δ inside S_k.
*The segment.* Let V_k = V^{R_k} (GCH, Lemma 11.3). In V_k, factor the product over S_k as
Q^{[δ, j_{k+1})} × Q^{[j_k, δ)} (both computed in V_k); V′ = V_k[K^{[δ,j_{k+1})}] satisfies GCH (Lemma 10.1), the
upper factor is ω_{δ+1}-strategically closed, so Q^{[j_k,δ)} is the same poset in V′, and K^{[j_k,δ)} is generic over
V′. Theorems 10.4 and 10.5 over V′ give, in V_{k+1} = V′[K^{[j_k,δ)}]: χ(A(ℵ_δ, ω_{m+2})) > ℵ_m for cofinally many
m < δ, and χ(N_{ℵ_δ}) > ℵ_δ.
*The rest.* By Lemma 11.3(iii) the remainder adds no sequences of length ≤ ℵ_{j_{k+1}}, and ℵ_{δ+1} ≤ ℵ_{j_{k+1}}
(δ < j_{k+1}). The graphs A(ℵ_δ, ν) and N_{ℵ_δ} have vertex sets of size 2^{ℵ_δ} = ℵ_{δ+1} consisting of functions on
ℵ_δ, and a colouring with ≤ ℵ_δ colours is a function on ℵ_{δ+1}; so the remainder adds no vertex and no colouring,
and the lower bounds survive to V[K]. The upper bound χ(N_{ℵ_δ}) ≤ ℵ_{δ+1} is GCH. □_{ℵ_δ} survives by Lemma 11.3(i),
so CI_{ℵ_δ} holds (Corollary 1.3) and the label-layer statement follows. ∎

*Which lemma.* The proof uses only (i)–(iii) of Lemma 11.3, resp. Lemma 11.5 for R^E, and Lemma 10.1 inside a
segment; segments contain no inaccessible coordinates, since they contain no fixed points. So the supports only
matter at the limit stages φ_k, and (F3) of §12 is not an obstruction for non-fixed points.

*Remarks.* (1) The design principle is the one p1175glob/STATUS.md (checkpoint 1) arrived at independently for the
builder: small forcing first. Here it is applied to the label layer: each segment's capture runs over a ground that
already contains every lower segment, and every higher segment is too closed to matter at ℵ_{δ+1}.
(2) Fixed points are exactly what is lost: at φ_k the segments change, and no segment contains a base for φ_k.
(3) A class-length version (k* = Ord) needs the usual class-forcing bookkeeping and is not written out.

## 12. Fixed points η = ℵ_η (upgrades §7.3)

At a fixed point no base exists, and (β1) fails on three sides:
- **(F1) rows:** Theorem 10.2's agreement induction gives |A_{<i}| ≤ |i|·ℵ_l, and at a fixed point |i| reaches η;
- **(F2) capture:** SCP_m⁺ and SCP_δ need capture witnesses on I_m, a set of size η, and no product or iteration of
  the Q_i of §10–§11 is η⁺-distributive over the ground of the capture (Q_{j}, j ≥ j_0, adds new subsets of ω_{j+1});
- **(F3) the product:** above the first inaccessible, with full support at an inaccessible coordinate i (or at an
  inaccessible limit stage of §11's iteration) the regularity argument of Lemma 10.1(c) / 11.3(i) cannot rule out
  cf(i⁺) = i, and 2^i is not computed (R2 corrected the pointer: 10.1(b) concerns successor j only and still holds at
  j = i + 1). For the iteration of §11 this is repaired by Easton supports (Lemma 11.5); inside a product it arises
  only when an inaccessible is itself a coordinate, which happens only for δ above an inaccessible fixed point.
  (Below the first inaccessible this does not arise.)

This section is about (F1), the question put to us: what must Theorem B become.

**12.1 Where the [F]-scheme loses control (SKETCH; a diagnosis, not a counterexample).** In Theorem 5.2 a point
ξ ∈ pred_l(u) occupies one coordinate in **every** block i ≥ lev(ξ, u). For an edge u < v of level l, the points of
Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)} (|Inc| < ℵ_l) agree at their block-i coordinate iff
Φ(u)(π_i(ρ̄(ξ, u))) = Φ(v)(π_i(ρ̄(ξ, v))), a comparison of two different coordinates about which the construction
says nothing. So the proof bounds block i's agreement only by |Inc| + |A_{<i}| + 1, and the sum over the blocks
i ≥ l is |{blocks}|·ℵ_l. At a fixed point there are η blocks.

**12.2 Removing the duplication, and what it costs.** Put N_i(v) = {ξ < v : lev(ξ, v) = i} for i ∈ Succ (i = 1 or
a successor), the *new predecessors* at level i. Note N_i(v) = ∅ would be the value at a limit i, since
{ξ : ρ(ξ, v) < ω_i} = ⋃_{k<i} pred_k(v) there.

**Lemma 12.2 (coherence of new predecessors). PROVED modulo LIT-ρ.** If u < v, l = lev(u, v) and i ∈ Succ with
i > l, then ρ(ξ, u) = ρ(ξ, v) for every ξ ∈ N_i(u), and N_i(u) = N_i(v) ∩ u.

*Proof.* Let ξ < u. If lev(ξ, u) = i > l, then ρ(ξ, u) ≥ ω_{i−1} ≥ ω_l > ρ(u, v) (i − 1 ≥ l as i is a successor or
1 and i > l). LIT-ρ (b) gives ρ(ξ, v) ≤ max(ρ(ξ, u), ρ(u, v)) = ρ(ξ, u), and (c) gives
ρ(ξ, u) ≤ max(ρ(ξ, v), ρ(u, v)); since ρ(ξ, u) > ρ(u, v), ρ(ξ, u) ≤ ρ(ξ, v). So they are equal, and lev(ξ, v) = i.
Symmetrically, lev(ξ, v) = i > l gives ρ(ξ, v) = ρ(ξ, u). Finally u ∉ N_i(v), since lev(u, v) = l ≠ i. ∎

**Lemma 12.3 (closure bound). PROVED.** Let A ⊆ η, A_0 ⊆ A, and f: A ∖ A_0 → A injective with f(c) in a strictly
earlier block than c (blocks well-ordered). Then |A| ≤ ℵ0·|A_0|.

*Proof.* For c ∈ A, the sequence c, f(c), f²(c), … lies in A and its blocks strictly decrease as long as it stays
outside A_0; so it reaches A_0 after finitely many steps. So A ⊆ ⋃_{n<ω} (f^n)^{−1}[A_0], and each (f^n)^{−1}[A_0] has
size ≤ |A_0| since f^n is injective. ∎

*Variant (bounded fibres). PROVED.* If instead |f^{−1}{t}| ≤ μ for every t (μ infinite), then |A| ≤ μ·|A_0|: the
same proof, with |(f^n)^{−1}[A_0]| ≤ μ^n·|A_0| ≤ μ·|A_0|. So coherent copying is harmless as long as no target is
used by more than μ < η copy positions (with the single global π of 12.2 this is the number of blocks containing a
point; with block-wise π_i it is governed by how the ranges of the π_i overlap, R3); what matters then is the set A_0
of uncontrolled agreements (see 12.6).

**Consequence (SKETCH).** Rows built from the N_i(v) alone (block i: positions of N_i(v), a marker at the height
carrying the d-colour of level ζ + 1, d-colours above) have every ξ in exactly one block. With one global injection π
of the ρ̄-values into earlier blocks, the copy map c ↦ π(ρ̄(ξ_c, u)) is injective across all blocks ((2.4) and
Lemma 12.2), so Lemma 12.3 bounds the agreement of an edge by ℵ0·(ℵ_{l+1} + |Inc|), **independently of the number of
blocks**. But the scheme breaks at the first limit: block k + 1 (k a limit) has up to ℵ_{k+1} new predecessors, whose
ρ̄-values range over ω_{k+1} as v varies, while the earlier blocks have only ℵ_k coordinates (N_k = ∅). Re-inserting
full blocks pred_k(v) at limit k restores the copy target and restores the duplication (a point appears in every limit
block above its level: η of them below a fixed point). Inserting an ordinal threshold ω_k + 1 does not help either:
the coherent codes ρ̄(ξ, v) of the points with ρ(ξ, v) = ω_k range over ω_{k+1} as v varies.

**12.3 Club-indexed trees (the suggestion in the question). SKETCH; a heuristic, not an impossibility result: they
fail for the coherent-copy scheme of Theorem 5.2.** Let
⟨κ_ν : ν < θ⟩ be a club of cardinals in η and use only the trees ρ < κ_ν. Block ν has coordinates for heights up to
κ_ν⁺ and its copy coordinates must receive κ_ν coherent codes injectively in earlier blocks, of total size
sup_{ν′<ν} κ_{ν′}⁺. Injectivity forces κ_{ν+1} ≤ κ_ν⁺, so the κ_ν are consecutive and κ_ν = κ_0^{+ν}, which is
< η at a fixed point. A non-injective copy c: κ_{ν+1} → P_{≤ν} has a fibre of size κ_{ν+1} (κ_{ν+1} regular), and
the bound of Theorem 5.2 (or Lemma 12.3) is lost. Heuristically (not proved), a scheme in which a block of size μ⁺
copies coherent codes injectively into earlier blocks seems to have to pass through every cardinal below η, hence
to have η blocks at a fixed point; §12.1–12.2 indicate that η blocks are harmless without duplication, and that the
[F]-style blocks duplicate at limits. (This
matches p1175glob's finding, checkpoint 2, that Theorem B needs consecutive levels, so sparse frames are in doubt.)

**12.4 What Theorem B must become at a fixed point (HOPE).** Any replacement must provide:
- (R1) an agreement bound < η that does not grow with the number of levels: for instance, no duplication (§12.2)
  together with copy targets at successors of limits that are not full predecessor blocks;
- (R2) separation above the heights at every level that carries coordinates, hence a graph with countably chromatic
  initial segments at each such level, hence LHR coordinates at η levels;
- (R3) given (R2), a capture principle for witnesses on index sets of size η, which (F2) rules out for the Q-then-P
  design. Two directions that avoid (F2): force the □-sequence first, so that height vectors of vertices are ground
  objects and only the C-sequences are generic (the colouring then becomes a Q-name, and the argument of Theorems
  5.7/6.6 must be redone as a Q-genericity argument); or add the homomorphism Φ itself generically (rows by initial
  segments), so that no ρ-tree bookkeeping is needed.
Neither is attempted here. So at a fixed point both (K) and the label layer remain open in every model we know of,
except the large-cardinal models of Proposition 1.4 and §4, where (K) holds.

**12.5 A possible repair of (F2): iterate the Q_i one coordinate at a time (SKETCH).** Let R^δ be the full-support
(above inaccessibles: Easton-support, as in Lemma 11.5) iteration of the Q_i (i ∈ [1, δ)), with Q_i computed in the
extension by R^δ↾i. Then the conditions at coordinate i are R^δ↾i-names, and the fusions of [F, 6.4, 9.2] can be
run with **name-witnesses**: at a capture stage, instead of a ground t, use a name τ with τ(i) an R^δ↾i-name for
each i ∈ I_n. Such τ exist below any condition: decide ṫ(i) modulo R^δ↾i by a sub-fusion of length |I_n| in which
step i extends only the coordinates ≥ i (these form an ω_{i+1}-strategically closed forcing over V^{R^δ↾i}, and the
steps at a given coordinate are fewer than ω_{i+1}). At coordinate i the fusion then builds, as an R^δ↾i-name, the
ladder C_{χ(i)} from the values τ_ζ(i); the N-point inequalities and the interleaving are forced exactly as in [F];
χ(i) = sup(M ∩ ω_{i+1}) is still a ground ordinal because the final condition is (M, R^δ)-generic, so
τ_ζ(i)^K ∈ M[K] ∩ Ord = M ∩ Ord. The small part R^δ↾(n+1) ⊆ M_ν and the capture argument (answers dense in the
small part) are unchanged. Nothing in this uses |I_n| ≤ ℵ_{j_0}, so it would remove (F2) at every δ (above an inaccessible only with the Easton
support, not checked); preservation of
cardinals and GCH for R^δ is the split argument of Lemma 10.1 applied to R^δ↾(l+1) * (rest). Not written out: the
sub-fusion inside a stage, the names for the limit tops, and the (M, R^δ)-genericity of the final condition. It does
nothing for (F1).

**12.6 Why the Inc points are the real obstruction (Lemma PROVED; reading SKETCH).** By the variant of Lemma 12.3,
copying a *coherent* point in many blocks costs nothing once the copy targets have bounded fibres (e.g. pairwise
disjoint ranges of the π_i). The cost is in A_0: a point ξ ∈ Inc(u, v) (non-coherent, ρ̄(ξ, u) ≠ ρ̄(ξ, v), both
< ω_l) sits at a coherent position of every block i ≥ lev(ξ, u), and its two entries there are computed from two
different codes. One might try to make these entries differ in almost all blocks, by adding to the entry at (i, ξ)
a "salt" e_i(ρ̄(ξ, ·)) ∈ ω. This cannot work uniformly:

**Lemma 12.4 (pigeonhole). PROVED.** Let μ be a regular uncountable cardinal, B a set with |B| = η > μ, and
e_b: μ → ω for b ∈ B. For p ∈ [μ]² let a_p = |{b ∈ B : e_b is constant on p}|. Then (a) if μ < cf η, some a_p = η;
(b) for every cardinal λ < η some a_p ≥ λ; (c) (R3) if μ ≥ (2^θ)⁺, θ = cf η, some a_p = η.

*Proof.* Each e_b has a fibre of size μ (μ regular uncountable), so it is constant on μ pairs, and
Σ_{p∈[μ]²} a_p = |{(p, b) : e_b constant on p}| ≥ |B| = η. (a) fewer than cf η cardinals < η have sum < η. (b) if all
a_p < λ, the sum is ≤ μ·λ < η. (c) (R3's argument) Let ⟨η_α : α < θ⟩ be cofinal in η and suppose every a_p < η;
colour p by the least α with a_p < η_α. Erdős–Rado, (2^θ)⁺ → (θ⁺)²_θ, gives H ⊆ μ of size θ⁺ homogeneous of colour
α_0. Each e_b↾H is constant on some pair (θ⁺ > ℵ0), so η ≤ Σ_{p∈[H]²} a_p ≤ θ⁺·η_{α_0} < η, a contradiction. ∎

*Reading (SKETCH).* With μ = ℵ_l, l a successor level, and B the blocks ≥ l, any salt that depends only on the code
and the block leaves some pair of codes (r, r′) < ω_l agreeing in η blocks when ℵ_l ≥ (2^θ)⁺ (by (c); under GCH at
θ = ω this is every l ≥ 2), and for each λ < η some pair agreeing in ≥ λ blocks in general (by (b); the pair depends
on λ, and R3 gives an example, for θ = ω and μ = ℵ1, where every pair agrees only on a set of blocks of size < η).
If such a pair occurs as (ρ̄(ξ, u), ρ̄(ξ, v)) for an Inc point of a level-l edge, the salt fails. The code pairs are
fixed by ρ, not by H, and whether they occur is not known (not known to be excluded). So for ω-valued rows, a coherent-copy Theorem B at a fixed point should (heuristically) keep **each point in
fewer than η blocks** (no duplication, as in the N-design of 12.2), or must use information about u and v other than
their codes at positions below both heights. Combined with 12.2 (no duplication leaves no copy target at k + 1 for
limit k; the Consequence of 12.2 is a SKETCH) this suggests the form of (F1): **copy capacity at successors of
limits versus no duplication**.
*Windowed blocks* (block k at a limit holds only the ξ with ω_{s(k)} ≤ ρ(ξ, v) < ω_k, for some s(k) < k) have the
capacity and limit the duplication to {k : s(k) ≤ lev(ξ, v) − 1 < k}, which can be made of size < η with a club of
window starts. But their positions are coherent only for edges of level ≤ s(k): for s(k) < l ≤ k the windows of u
and v differ below ω_l, so the block is not controlled for that edge. When cf η = ω and no fixed point lies in a tail
of η, the misaligned blocks of an edge all lie in one interval of the window starts, hence are fewer than η, and the
design works: 12.7.

**12.7 Theorem B at a fixed point that is not a limit of fixed points: windowed rows. PROVED modulo LIT-ρ.**
Let F be the class of fixed points ι = ℵ_ι. In this subsection η ∈ F and sup(F ∩ η) < η. Then η is the least fixed point above β_0 = sup(F ∩ η) + 1, and cf η = ω (η = sup_n β_n, β_{n+1} = ω_{β_n}; R4
fixed β_0, which must exceed sup(F ∩ η)). Examples: the least fixed point, and the
(α+1)-st fixed point for every α. Fix limit ordinals s_0 < s_1 < ⋯ cofinal in η, with s_0 ≥ sup(F ∩ η). So (s_0, η)
contains no fixed point, and since the s_n have order type ω, every limit k ∈ (s_0, η) lies in exactly one interval
(s_n, s_{n+1}].

*Blocks and windows.* The blocks are P_pre, of size ℵ_{s_0+1}, and P_b for b ∈ B = {c + 1 : s_0 ≤ c < η} ∪
{k limit : s_0 < k < η}, with |P_b| = ℵ_{b+1}, identified with ω_{b+1}. They are well-ordered: P_pre first, then the
P_b in the order of b, and η = P_pre ⊔ ⊔_{b∈B} P_b (sizes add up to η). The **window start** of b is st(c + 1) = c and
st(k) = s_n for k ∈ (s_n, s_{n+1}]. Put
X_b(v) = {ξ < v : ω_{st(b)} ≤ ρ(ξ, v) < ω_b},  h′_v(b) = otp X_b(v) < ω_{b+1}.
So X_{c+1}(v) = N_{c+1}(v) of 12.2. An edge {u, v} (u < v) of level l is **aligned at b** if l ≤ st(b).

**Lemma 12.8 (window coherence). PROVED modulo LIT-ρ.** If u < v, l = lev(u, v) ≤ st(b), then X_b(u) = X_b(v) ∩ u,
u ∉ X_b(v), and ρ̄(ξ, u) = ρ̄(ξ, v) for every ξ ∈ X_b(u). Moreover, for every v (no hypothesis), ω_{st(b)} ≤ ρ̄(ξ, v) < ω_b for
ξ ∈ X_b(v). ([F, Lemma 4.1(iii)] is stated for finite i at ℵ_ω; its proof, LIT-ρ (a) at κ = η and closure of ω_i
under ordinal exponentiation, works for every ordinal i ≥ 1, limits included; R4.)

*Proof.* ρ(u, v) < ω_l ≤ ω_{st(b)}. Let ξ < u. If ρ(ξ, u) ≥ ω_{st(b)}, then ρ(ξ, u) > ρ(u, v), and (b), (c) give
ρ(ξ, v) = ρ(ξ, u) (as in Lemma 12.2). If ρ(ξ, v) ≥ ω_{st(b)}, then ρ(ξ, v) > ρ(u, v); (c) gives ρ(ξ, u) ≤ ρ(ξ, v) and
(b) gives ρ(ξ, v) ≤ ρ(ξ, u). So membership in the window is the same for u and v, and X_b(u) = X_b(v) ∩ u; u ∉ X_b(v)
as ρ(u, v) < ω_{st(b)}. For ξ ∈ X_b(u): ρ̄(ξ, u) ≥ 2^{ρ(ξ,u)} ≥ ρ(ξ, u) ≥ ω_l > ρ̄(u, v) (ρ̄(u, v) < ω_l, [F, Lemma
4.1(iii)]), so (2.5) gives ρ̄(ξ, u) = ρ̄(ξ, v). The bounds on ρ̄ are 2^ρ ≥ ρ and [F, Lemma 4.1(iii)]. ∎

**Lemma 12.9 (disjoint copy targets). PROVED.** There are injections π_b: [ω_{st(b)}, ω_b) → P_pre ∪ ⋃_{b′∈B, b′<b} P_{b′}
(b ∈ B) with pairwise disjoint ranges.

*Proof.* Write P_{s_0} := P_pre (a slot block of size ℵ_{s_0+1}); so P_j is defined, of size ℵ_{j+1}, for every
j ∈ {s_0} ∪ B, in particular for every j with s_0 ≤ j < η. For a limit k ∈ B let t(k) be the least j ≥ st(k) with
|k| ≤ ℵ_j; t(k) < k because k is not a fixed point (|k| < ℵ_k, so |k| ≤ ℵ_j for some j < k). (R4 corrected this:
the first version used |k| ≤ ℵ_{j+1}, which allows ℵ_{j+2} demands on P_j.) The demands on P_j
(s_0 ≤ j < η) are: from b = j + 1, the codes [ω_j, ω_{j+1}); from each limit k ∈ B with t(k) ≤ j < k, the codes
[ω_j, ω_{j+1}) if j > t(k), and [ω_{st(k)}, ω_{t(k)+1}) if j = t(k). Each demand has size ≤ ℵ_{j+1}, and a limit k with
t(k) ≤ j has |k| ≤ ℵ_{t(k)} ≤ ℵ_j, so k < ω_{j+1}: there are at most ℵ_{j+1} demands. Split P_j into ℵ_{j+1} disjoint pieces of
size ℵ_{j+1} and give each demand its own piece. Every code of [ω_{st(b)}, ω_b) is covered exactly once (for b = c + 1
by P_c; for limit k by P_{t(k)} and the P_j, t(k) < j < k), and always in a block P_j with j < b. ∎

**Hypothesis (A′)** on a graph H on η⁺: for every b ∈ B and ζ < ω_{b+1}, the graph H′_b↾{v : h′_v(b) ≤ ζ} is
countably chromatic, where H′_b is the set of edges of H aligned at b.

**Theorem 12.10 (windowed Theorem B). PROVED modulo LIT-ρ.** Let η be as above, □_η hold, ρ be its walk function, and
H on η⁺ satisfy (A′). Then there is Φ: η⁺ → ω^η such that every edge {u, v} of level l has Φ(u) ≠ Φ(v) and
|agree(Φ(u), Φ(v))| ≤ ℵ_{s_{n+1}+1} if l ∈ (s_n, s_{n+1}], and ≤ ℵ_{s_0+1} if l ≤ s_0. In particular Φ: H → N_η, so
χ(N_η) ≥ χ(H).

*Proof.* Φ(v)↾P_pre ≡ 0. For b ∈ B, by recursion along the blocks, with R_b(v) = Φ(v)↾P_b and d^b_ζ a proper
colouring of H′_b↾{v : h′_v(b) ≤ ζ} (A′):
- R_b(v)(ζ) = 2·Φ(v)(π_b(ρ̄(ξ, v))) + 1 if ζ < h′_v(b), where ξ is the ζ-th element of X_b(v) (defined: Lemma
  12.8 puts the code in [ω_{st(b)}, ω_b), and π_b maps it to an earlier block);
- R_b(v)(ζ) = 2·d^b_ζ(v) if h′_v(b) ≤ ζ < ω_{b+1}.
Fix an edge u < v of level l; say l ∈ (s_n, s_{n+1}] (the case l ≤ s_0 is the same with n = −1 and no misaligned b).
Let A = agree(Φ(u), Φ(v)).
- *Misaligned blocks* b ≥ l with st(b) < l: b = l (when l − 1 ≥ s_0) and the limits k ∈ [l, s_{n+1}] (for a limit k,
  st(k) = s_m < l ≤ k ≤ s_{m+1} forces m = n). At most |s_{n+1}| + 1 blocks, each of size ≤ ℵ_{s_{n+1}+1}.
- *Blocks below l,* with P_pre: total size ≤ ℵ_l (l is a successor, so |l| < ℵ_l).
- Let A_0 be the part of A in these blocks: |A_0| ≤ ℵ_{s_{n+1}+1}.
- *Aligned blocks* b (st(b) ≥ l; all other b ≥ l). Put s_u = h′_u(b), s_v = h′_v(b); by Lemma 12.8, s_u ≤ s_v and
  the ζ-th elements of X_b(u) and X_b(v) coincide for ζ < s_u. For ζ ≥ s_v, both values are d-colours, and
  {u, v} ∈ H′_b with both heights ≤ ζ, so they differ. For s_u ≤ ζ < s_v, one value is even and the other odd. For
  ζ < s_u, with ξ the common ζ-th element, ρ̄(ξ, u) = ρ̄(ξ, v) =: r, so the values agree iff π_b(r) ∈ A.
- Define f on A ∖ A_0 (all in aligned blocks, at positions ζ < s_u) by f(b, ζ) = π_b(ρ̄(ξ, u)). Then f(b, ζ) ∈ A, it
  lies in a strictly earlier block, and f is injective: within a block because ζ ↦ ξ is injective, ρ̄(·, u) is
  injective ((2.4)) and π_b is injective; across blocks because the π_b have disjoint ranges (Lemma 12.9).
Lemma 12.3 gives |A| ≤ ℵ0·|A_0| ≤ ℵ_{s_{n+1}+1} < η. Hence also Φ(u) ≠ Φ(v). ∎

*What this does and does not give.* It answers the Theorem-B half of (F1) at these η: duplication is cut to
< η blocks by windows, the copy capacity at successors of limits is the limit block k itself (size ℵ_{k+1}), and
alignment fails only in the < η blocks of one interval. The bound ℵ_{s_{n+1}+1} is < η but not ≤ ℵ_l. If an H
with (A′) and χ(H) ≥ η exists, and η is a strong limit (e.g. GCH; Theorem 1.1 and (K) assume it), this is enough:
Φ maps H into N_η, χ(N_η) ≥ η gives ¬(K) by Theorem 1.1, and χ(H) > η gives Theorem D; no level-exact bound is
needed (R4). The proof used
(i) that the s_n have order type ω, which is automatic here (SKETCH, not proved: at a limit of fixed points of
uncountable cofinality the limit points s_λ would need their own window starts, and a regressive choice of them is
constant on a stationary set, so the misaligned blocks of an edge would no longer be bounded), and (ii) no fixed
points in (s_0, η) (for t(k)). Still open at these η: an H with χ(H) > η satisfying (A′). HOPE (the reduction is not
proved): this is §6 with the windowed heights h′_v(b) in place of ht_i(v): the graphs H′_b need LHR coordinates at the ω_{b+1}, b ∈ B (η of them),
the raise lemma must raise the h′_v(b), and capture needs witnesses on index sets of size η ((F2); §12.5 is the
candidate repair). None of this is attempted here.

## 13. Theorem D and ¬(K) at fixed points that are not limits of fixed points

**13.0 Setting.** V ⊨ ZFC + GCH with a fixed well-order of H(Θ)^V, and □_μ for every singular μ (e.g. V = L). F is the
class of fixed points of the ℵ-function. η ∈ F with s_0 := sup(F ∩ η) < η (s_0 = 0 if η is the least fixed point).
Thresholds j_0 = s_0 + 1, j_{m+1} = ω_{j_m} + 1 (m < ω); segments S_m = [j_m, ω_{j_m}]; put s_{m+1} = ω_{j_m}, so
S_m = (s_m, s_{m+1}] with s_m = j_m − 1. Then sup_m j_m is the least fixed point above s_0, namely η; J := [j_0, η) =
⊔_m S_m; m(i) is the m with i ∈ S_m. **R** = ⟨R_m, Ṡ_m : m < ω⟩ is Definition 11.2 started at j_0 (full support;
Ṡ_m = (∏_{i∈S_m} Q_i)^{V^{R_m}}); K is R-generic, K_{<m} its R_m-part. These s_m are window starts as in 12.7 (limit
ordinals, or s_0 = 0, which 12.7 allows: nothing there uses s_0 > 0), so **12.7 applies with these s_m**. The
notation of §10 is used with δ := η and base j_0: levels and coordinates i ∈ J, lev* = max(j_0, lev), I_n = {i ∈ J :
i > n}, blocks of stages B_pre = [0, ω_{j_0}) and B_n = [ω_n, ω_{n+1}) (n ∈ J). (β1) fails; (β3) and (β5) hold for
all i ∈ J, since J contains no fixed point. In V[K][G], with G generic for the □_η-forcing P of §5.3 at η, **H** is
§10's graph H^{(J,η)}: u < v adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every i ∈ J with i ≥ lev*(u, v).

**Lemma 13.1 (the model). PROVED** (modulo LIT-LHR for (c)).
- (a) V[K] has the cardinals and cofinalities of V and satisfies GCH; V's □-sequences remain □-sequences.
- (b) (*Layering.*) In V[K_{<m}], the remainder R/R_m is ω_{j_m+1}-strategically closed. Hence for every I ⊆ J and
  every function t: I → Ord in V[K], t↾(I ∩ S_m) ∈ V[K_{<m}] for every m.
- (c) For i ∈ J and β < ω_{i+1}, G^{(i)}↾β is countably chromatic in V[K].
- (d) (*Small parts.*) For n ∈ J let R_{≤n} = R_{m(n)} * ∏_{i∈S_{m(n)}, i≤n} Q_i and let Ṙ_{>n} consist of the
  coordinates i > n. Then R ≅ R_{≤n} * Ṙ_{>n}, and R_{≤n} has a dense subset D_n of size ≤ ℵ_{n+1}, definable from n.

*Proof.* (a), (b): Lemma 11.3 with the thresholds started at j_0 (its proof uses only that j_0 is 1 or a successor)
and k* = ω; the limit stage is φ_ω = η, singular, so (Sing) holds. Layering: |I ∩ S_m| ≤ |S_m| = ℵ_{j_m}, and an
ω_{j_m+1}-strategically closed forcing adds no sequences of ordinals of length ≤ ℵ_{j_m}. (c): C⃗^{(i)} is
⊑-coherent in V[K] (coherence is checked inside conditions), so LIT-LHR applies in V[K] with κ = ω_{i+1}, regular
by (a). (d): in V[K_{<m(n)}] the segment product splits as ∏_{i≤n} × ∏_{i>n}, and a product is a two-step iteration
whose second factor is computed in the ground; later segments are computed in V[K_{<m(n)+1}]. R_{m(n)} has a dense
subset of size ≤ ℵ_{j_{m(n)}} (Lemma 11.3(ii)); ∏_{i∈S_{m(n)}, i≤n} Q_i has size ≤ ℵ_{n+1} in V[K_{<m(n)}] (Lemma
10.1(b) with base j_{m(n)} at the successor n + 1); so there are ≤ ℵ_{n+1}^{ℵ_{j_{m(n)}}} = ℵ_{n+1} nice names (GCH,
ℵ_{n+1} regular > ℵ_{j_{m(n)}}). ∎

**Lemma 13.2 (H satisfies (A′)). PROVED modulo LIT-ρ, LIT-LHR.** In V[K][G], H satisfies hypothesis (A′) of 12.7.
Hence (Theorem 12.10) there is Φ: H → N_η.

*Proof.* Let b ∈ J and let {u, v} be an edge aligned at b: lev(u, v) ≤ st(b) < b. Since b ≥ j_0, b ≥ lev*(u, v),
so {h_u(b), h_v(b)} ∈ G^{(b)}. For every w, pred_b(w) = pred_{st(b)}(w) ⊔ X_b(w) (the ξ with ρ(ξ, w) < ω_{st(b)}, and
the window), so ht_b(w) ≤ ht_{st(b)}(w) ⊕ h′_w(b) (natural sum; the order type of a union is at most the natural sum
of the order types), and ht_{st(b)}(w) < ω_{st(b)+1} ≤ ω_b (|pred_{st(b)}(w)| ≤ ℵ_{st(b)}, Lemma 5.1(i); for
st(b) = 0 the set {ξ : ρ(ξ, w) < ω} is countable by LIT-ρ (a)). So if h′_w(b) ≤ ζ then ht_b(w) < g_b(ζ) :=
ω_b ⊕ (ζ + 1) < ω_{b+1}. Hence w ↦ h_w(b) maps H′_b↾{w : h′_w(b) ≤ ζ} homomorphically into G^{(b)}↾g_b(ζ), which is
countably chromatic in V[K] (13.1(c)); the colouring stays proper in V[K][G]. ∎

**Lemma 13.3 (SCP at η with layered witnesses). PROVED.** In V[K], for every x ∈ H(Θ) and every g ∈ ∏_{i∈J} ω_{i+1}
there are sets M′_ν (ν < η) and vectors t_ζ (1 ≤ ζ < η), t_ζ ∈ ∏_{i∈I_{bl(ζ)}} ω_{i+1} (∏_{i∈J} for ζ ∈ B_pre), such
that, with χ(i) = sup(M′^{(i)} ∩ ω_{i+1}), (a)–(e) of Lemma 6.2 hold with δ replaced by η, the index set J, n ranging
over J, and for ν ∈ B_pre: |M′_ν| = ℵ_{j_0}, ω_{j_0} ⊆ M′_ν.

*Proof.* [F, Lemma 9.2], as adapted in Lemma 6.2 and 10.6, with the following changes. Work in V; q ∈ R, and ẋ, ġ are
R-names; we find q* ≤ q, ⟨M_ν⟩ and names ⟨ṫ_ζ⟩ in V such that q* forces (a)–(e) with M′_ν = M_ν[K̇].
- *(W1) Conditions.* A condition of R is a function r on J with r(i) an R_{m(i)}-name for an element of Q_i as
  computed in V[K_{<m(i)}]; r′ ≤ r iff r′↾R_m ⊩ r′(m) ≤ r(m) for all m. *Normal form:* if s ≤ t there is s′
  equivalent to s with ⊩_{R_{m(i)}} s′(i) ≤ t(i) for every i (put s′(i) = s(i) if s′↾R_{m(i)} lies in the generic and
  t(i) otherwise, by recursion on m). All extensions of the fused part below are made in normal form, i.e. forced
  outright. *Ground tops:* if r(i) is an R_{m(i)}-name for a Q_i-condition, its top has < ℵ_{i+1} possible values
  (Lemma 11.3(ii): a dense subset of R_{m(i)} of size ≤ ℵ_{j_{m(i)}} < ℵ_{i+1}; distinct possible values are
forced by distinct elements of it), so they are bounded by some γ < ω_{i+1},
  and r(i) can be end-extended outright ([F, Def 6.0, *Extensions*]) to a name with the ground top γ + ω. All tops
  top_ζ(i) of the fusion are ground ordinals: after every extension that is not already of this form (step 1 of [F],
  case 1 of step 4, the partner of an answer) the fused part is re-grounded in this way before the next step, in
  particular before step 3 (g_ζ, built from the tops, must be a ground function: it is the f of (e)) and before the
  ground default ladders of step 5 (R5); the points t_ζ(i) are R_{m(i)}-names, with
  ⊩ top_ζ(i) < ṫ_ζ(i) < top_{ζ+1}(i) outright (interleaving).
- *(W2) Models.* M_0 is the hull of ω_{j_0} ∪ {q, ẋ, ġ, R, ⟨Ċ^{(i)} : i ∈ J⟩}; M_{ω_n} (n ∈ J) is the hull of
  ⋃_{ν<ω_n} M_ν ∪ ω_{n+1} ∪ {⟨M_η′ : η′ < ω_n⟩}; otherwise as [F]. J ⊄ M_0, and this is not needed (W6). g: by
  13.1(b), first extend q (by the ω-step decision of (W5)) to decide a layered name for g, and let ĝ(i) < ω_{i+1} be
  the ground bound of its possible values at i; stage 0 makes every top ≥ ĝ(i), so min C_{χ(i)} = t_0(i) > g(i).
- *(W3) Small parts.* At the stages of B_n (n ∈ J) the small part is D_n (13.1(d)), and D_n ⊆ M_ν for ν ∈ B_n
  (D_n ∈ M_ν, |D_n| ≤ ℵ_{n+1}, ω_{n+1} ⊆ M_ν); the fused coordinates are I_n; R ≅ R_{≤n} * Ṙ_{>n} replaces
  Q = Q_{≤n} × Q_{>n}. On B_pre the small part is trivial and all of J is fused (tasks (0, D, 1); R2 fix 6a).
- *(W4) Fusion and limits.* As in [F, 9.2] with names: at a limit λ, r_λ(i) is the name for the union of the r_ζ(i)
  with the ground top η_λ(i) = sup_{ζ<λ} top_ζ(i) and the ladder {ṫ_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit} (an
  R_{m(i)}-name); by interleaving this is forced to be club in η_λ(i) and coherent, exactly as in [F]. Coordinate i is
  finished at ω_i, with top χ(i). Choices are least in the fixed well-order, so everything below λ is definable from
  ⟨M_η′ : η′ ≤ λ⟩ and parameters in M_0.
- *(W5) Capture (step 4).* Task (2, Ȧ, n, p), p ∈ D_n, current fused part r. Let 𝔇 be the set of (p′, r′) ≤ (p, r)
  (r′ in normal form) forcing either (case 1) "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_n",
  or (case 2) "τ ∈ Ȧ, τ ≥ g_ζ and min Ċ^{(i)}_{τ(i)} > g_ζ(i) for all i ∈ I_n" for a specific **layered name** τ:
  τ(i) an R_{m(i)}-name for each i ∈ I_n. *𝔇 is dense below (p, r).* Given (p_0, r_0) ≤ (p, r) with no extension
  forcing case 1, some (p_1, r_1) ≤ (p_0, r_0) forces case 2 for an R-name ṫ. Decide its layers for
  m = m(n), m(n) + 1, …: given the current condition s_k (k = m − m(n)), in V[K_{<m}] the remainder of s_k has, by
  13.1(b), an extension deciding ṫ↾(I_n ∩ S_m) as an element of V[K_{<m}]; so there are R_m-names for such an
  extension and for the decided value σ_m, and s_{k+1} = s_k↾R_m ⌢ (that extension). Segment m is changed only at
  steps ≤ m − m(n), so the coordinatewise limit s_ω exists, lies below every s_k, and forces ṫ↾(I_n ∩ S_m) = σ_m for
  all m; with τ = ⋃_m σ_m it lies in 𝔇 (after normal form). 𝔇 ∈ M_{ζ+1}, so the least element (p′, r′) of 𝔇 below
  (p, r), with its τ, lies in M_{ζ+1}; p′ is the **answer**. In case 2, for i ∈ I_n let β_i < ω_{i+1} be the ground
  bound of the possible values of τ(i) (as in (W1)), extend r′ outright to r″ with ground tops γ_i > β_i, g_ζ(i), and note
  that φ_i: "min C^{r″(i)}_{τ(i)} > g_ζ(i) ∧ τ(i) ≥ g_ζ(i)" is a statement about R_{m(i)}-names forced by (p′, r″),
  hence by (p′, r″)↾R_{m(i)} (if some s ≤ (p′, r″)↾R_{m(i)} forced ¬φ_i, then s ⌢ (p′, r″)↾[m(i), ω) would too).
  **Mixing:** define the R_{m(i)}-names ṫ_ζ(i) := τ(i) and r‴(i) := r″(i) if (p′, r″)↾R_{m(i)} lies in K_{<m(i)},
  and otherwise ṫ_ζ(i) := γ_i + ω and r‴(i) := r″(i) plus the default ladders C_{γ_i+k+1} = {γ_i + k},
  C_{γ_i+ω} = {γ_i + 2 + k : k < ω}; in both cases extend to the same ground top γ_i + ω·2. (For i ∈ S_{m(n)},
  (p′, r″)↾R_{m(n)} = p′↾R_{m(n)}.) Then r‴ ≤ r″ outright, (p′, r‴) forces ṫ_ζ = τ, and **(†) holds outright**:
  ⊩ top_ζ(i) < g_ζ(i) ≤ ṫ_ζ(i) and min C^{(i)}_{ṫ_ζ(i)} > g_ζ(i) (by φ_i in the first case, by γ_i + 2 > g_ζ(i) in the
  second). In case 1, or without a capture task, step 5 of [F] (ground default points).
- *(W6) Tops and tasks without J ⊆ M_0.* For i ∈ J, i ∈ ω_i = ⋃_{n<i} ω_{n+1}, so i ∈ M_ν for some ν < ω_i. For
  β ∈ M^{(i)} ∩ ω_{i+1} pick ν′ < ω_i with β, i ∈ M_{ν′}; the task (1, f), f = β at i and 0 elsewhere, lies in
  M_{ν′+1} and is handled at a stage ζ < ω_i of a block B_{n′} with n′ < i (or B_pre), where i ∈ I_{n′}. So
  top(r*(i)) = χ(i) as in [F]. Conversely, top(r*(i)) ≤ χ(i) and cf χ(i) = cf ω_i use top_ζ(i) ∈ M_{ζ+1}, which
  needs i ∈ M_ζ; this holds for all ζ ≥ ν_i, some ν_i < ω_i, and the tail of stages [ν_i, ω_i) suffices (R5). Every
  element of M^{(n+1)} is still the task of a stage of B_n (bookkeeping of [F]).
- *(W7) Verification.* (M^{(n+1)}, R)-genericity for n ∈ J (and (M^{(j_0)}, R) via B_pre) as in [F]: for
  (p″, r″) ≤ q*, p″ ∈ D_n is a task (0, D, p″), its answer (p′, r′) ∈ D ∩ M^{(n+1)} has p′ ≤ p″, and p′ forces
  r″ ≤ q*↾I_n ≤ r_{ζ+1}↾I_n ≤ r′ (outright inequalities), so (p′, r″) extends both. Hence M′^{(j)} ≺ H(Θ)^{V[K]} and
  M′^{(j)} ∩ H(Θ)^V = M^{(j)}, so χ_{M′} = χ. (a), (b), (d) as in [F] ((d): the names ⟨ṫ_ζ : ζ < λ⟩ lie in
  M^{(n+1)}, so their values lie in M′^{(n+1)}). (c) from (†) and interleaving, as in [F]: everything is forced
  outright, and r* ∈ K gives the ladder of χ(i). (e): E = the answers to (2, Ȧ, n, p), p ∈ D_n, is dense in D_n and
  lies in V; K_{≤n} (13.1(d)) meets E at the answer p′ of some stage ζ; the partner of p′ is ≥ q*↾I_n outright, so
  (p′, partner) ∈ K; case 1 contradicts large-min-C cofinality; so case 2 occurred, and the mixed names evaluate to
  τ, so t_ζ ∈ A. ∎

**Theorem 13.4 (Theorem D and ¬(K) at η). PROVED modulo LIT-ρ, LIT-LHR; the label layer also modulo Corollary 1.3 /
[E, Lemma 8.2].** In V[K] (13.0): **χ(N_η) = η⁺**, (K) fails at η, and Row wins the label layer of 𝔊_η.

*Proof.* The proof of Theorem 10.5 (10.6, i.e. §6 with a base) with δ := η and base j_0, and these replacements:
- Lemma 10.1 → Lemma 13.1 (cardinals, GCH, □, (d) of 10.1 → 13.1(c), small parts → 13.1(d));
- Lemma 6.2 (SCP) → Lemma 13.3;
- Theorem 10.2 (rows) → Lemma 13.2 and Theorem 12.10: Φ: H → N_η with agreement < η.
The other uses of (β1) in 10.6 are not needed at η: the staircase bound tp(C_λ ∩ y*_n) ≤ otp([j_0, n))·2 < ω_{n+1}
and ĝ(i) = sup_{n∈J∩i} g*_n(i) < ω_{i+1} need only |n| < ℵ_{n+1} and |i| < ℵ_{i+1}; the top ladder of the staircase
and the diagonal ladder have order type ≤ η, allowed in a □_η-sequence; the colour tasks (0, n, k) lie in M′^{(n+1)}
because n, k < ω_{n+1} ⊆ M′^{(n+1)} (this replaces "δ ⊆ M′_0"); the heights step of Theorem 6.6 (h_α(i) = χ(i):
h_{w_ν}(i) ∈ M′^{(i)} and the (1, f) tasks with f = β at i) needs i ∈ M′_ν for some ν < ω_i, which is (W6)'s argument
verbatim (R5); Raise (Lemma 10.3) uses i + 1 < ω_i, true for
i ∈ J. Theorem 6.6's conclusion: no condition of P forces a proper colouring ċ: η⁺ → η of H, so χ(H) > η in
V[K][G]; with Φ, χ(N_η) > η there; P adds no sequences of length ≤ η (Lemma 5.4), so χ(N_η) > η in V[K], and
χ(N_η) ≤ 2^η = η⁺ by GCH. η is a singular strong limit (GCH), so Theorem 1.1 gives ¬(K). □_η holds in V[K] (13.1(a)),
so CI_η holds and the label layer follows (Corollary 1.3). ∎

**Corollary 13.5 (one model for every singular that is not a limit of fixed points). PROVED modulo LIT-ρ, LIT-LHR
(label layer: also Corollary 1.3 / [E, 8.2]).** Let V = L (or 13.0's ground), k* an ordinal and K generic for the
segment iteration R^E_{k*} of §11 (Lemma 11.5). In V[K], for **every singular cardinal η < j_{k*} that is not a limit
of fixed points of the ℵ-function**: GCH, (K) fails at η, χ(N_η) = η⁺, and Row wins the label layer of 𝔊_η.

*Proof.* Non-fixed points: Theorem 11.4. A fixed point η < j_{k*} that is not a limit of fixed points is η = φ_{k+ω}
for k = 0 or a limit ordinal with k + ω ≤ k* (the fixed points below j_{k*} are the φ_λ, λ ≤ k* limit, and φ_λ is a
limit of fixed points iff λ is a limit of limit ordinals). Then sup(F ∩ η) = φ_k (0 if k = 0), and the segments
S_{k+m} (m < ω) of §11 are exactly those of 13.0 for η. Let V′ = V[K_{<k}]: it satisfies GCH and has □_μ for singular
μ (Lemma 11.5(i); □ is preserved), so Theorem 13.4 applies over V′ to K_{[k,k+ω)}. The rest of the iteration is, over
V[K_{<k+ω}], ω_{j_{k+ω}+1}-strategically closed with j_{k+ω} = η + 1 (Lemma 11.5(iii)), so it adds no sequences of
length ≤ η⁺: N_η, its colourings with ≤ η colours, and □_η are unchanged. ∎

*What is left at fixed points.* Only the limits of fixed points. There 12.7's windows no longer apply as they stand
(the window starts have order type ω and the copy targets of Lemma 12.9 need a fixed-point-free tail). 13.6–13.10
find where windows can be repaired and where they provably cannot.

### 13.6–13.10 Limits of fixed points: window designs (question (2))

Theorem 12.10 used three features of 12.7: window starts st(b) < b, copy injections with disjoint ranges (Lemma
12.9), and a bound on the misaligned blocks of an edge. We isolate them and determine exactly the fixed points at
which they can be had. F is the class of fixed points of the ℵ-function. "Weakly inaccessible" means a regular
uncountable limit cardinal (= inaccessible under GCH); every weakly inaccessible κ is in F, and F ∩ κ is club in κ.

**Definition 13.6 (window design).** Let η ∈ F and s_0 < η. A *window design for η with base s_0* consists of:
- blocks P_pre (|P_pre| = ℵ_{s_0+1}) and P_b (b ∈ B := (s_0, η), |P_b| = ℵ_{b+1}), partitioning η and well-ordered as
  in 12.7;
- window starts st(b) with s_0 ≤ st(b) < b;
- injections π_b: [ω_{st(b)}, ω_b) → P_pre ∪ ⋃_{b′∈B, b′<b} P_{b′}.

These must satisfy:
- (D1) *(copy)* the ranges of the π_b are pairwise disjoint;
- (D2) *(alignment)* U(l) := sup{b ∈ B : st(b) < l} < η for every successor ordinal l ∈ (s_0, η).

Windows X_b(v), heights h′_v(b), "aligned at b" and (A′) are defined from st exactly as in 12.7. 12.7 is a window
design: (D1) is Lemma 12.9, and U(l) ≤ s_{n+1} for l ∈ (s_n, s_{n+1}] (see the proof of Theorem 12.10).

**Theorem 13.7 (windowed Theorem B from any design). PROVED modulo LIT-ρ.** Let η ∈ F and let □_η hold, with walk
function ρ. Fix a window design for η, and let H on η⁺ satisfy (A′) for it. Then there is Φ: η⁺ → ω^η such that every
edge {u, v} of level l has Φ(u) ≠ Φ(v) and:
- |agree(Φ(u), Φ(v))| ≤ ℵ_{U(l)+1} if l > s_0;
- |agree(Φ(u), Φ(v))| ≤ ℵ_{s_0+1} if l ≤ s_0.

So Φ maps H into N_η.

*Proof.* The proof of Theorem 12.10, word for word, with three points:
1. Lemma 12.8 holds for every b ∈ B. Its proof uses only l ≤ st(b) < b and [F, Lemma 4.1(iii)] at the ordinal b,
   which is valid for every ordinal b ≥ 1, as noted there. At a fixed-point block b = x, LIT-ρ (a) also gives
   |X_x(v)| ≤ ℵ_x, so h′_v(x) < ω_{x+1} (R6).
2. The injectivity of f across blocks is (D1).
3. For an edge of level l > s_0, the misaligned blocks (b ≥ l, st(b) < l) lie in (s_0, U(l)] by the definition of U.
   Together with P_pre and the blocks below l, they have size ≤ ℵ_{U(l)+1} < η, since η is a limit cardinal. For
   l ≤ s_0, every b has st(b) ≥ s_0 ≥ l, so no block is misaligned.

Then Lemma 12.3 gives |A| ≤ ℵ0·|A_0|. ∎

**Lemma 13.8 (when window designs exist). PROVED.** Let η ∈ F.
- (a) If cf η > ω, there is no window design for η (with any base).
- (b) If κ is weakly inaccessible and s_0 < κ < η, there is no window design for η with base s_0. This holds even if
  (D1) is weakened to "every point lies in at most μ of the ranges of the π_b", for a cardinal μ < κ. (That is the
  form used by the bounded-fibre variant of Lemma 12.3.)
- (c) If cf η = ω and (s_0, η) contains no weakly inaccessible, there is a window design for η with base s_0.

Hence a window design for η exists iff cf η = ω and η is not a limit of weakly inaccessibles. For (⇐), take s_0 at or
above the supremum of the weakly inaccessibles below η. In (b)'s weak form, a design still exists only if η is not a
limit of weakly inaccessibles: take κ ∈ (max(s_0, μ), η).

*Proof of (a).* U is non-decreasing, and U(l) ≥ l, since the block l has st(l) < l. Pick a successor α_0 > s_0 and
let α_{n+1} = U(α_n) + 2; by (D2) these are successors < η. Since cf η > ω, α_ω = sup_n α_n < η. α_ω is a limit
ordinal in B, so st(α_ω) < α_ω, and l := st(α_ω) + 1 is a successor in (s_0, α_ω). So l ≤ α_n for some n. Since
α_ω ≥ l and st(α_ω) < l, we get U(l) ≥ α_ω. But U(l) ≤ U(α_n) < α_{n+1} < α_ω, a contradiction.

*Proof of (b).* For each limit ordinal b ∈ (s_0, κ), the window [ω_{st(b)}, ω_b) is nonempty. Let g(b) < b be the
index of the block containing π_b(ω_{st(b)}), counting P_pre as index s_0 < b. Then g is regressive on the stationary
set of limit ordinals in (s_0, κ), so by Fodor it is constant, = j*, on a stationary set S. The map
b ↦ π_b(ω_{st(b)}) sends S into P_{j*} with fibres of size ≤ μ (≤ 1 under (D1)). So κ = |S| ≤ μ·ℵ_{j*+1} < κ,
because μ < κ and ℵ_{j*+1} < ℵ_κ = κ.

*Proof of (c).* **Claim.** Let a < y with y ∈ F and no weakly inaccessible in (a, y]. Then there is
st: F ∩ (a, y] → [a, y) with st(x) < x such that, for every j ∈ [a, y),
N(j) := |{x ∈ F ∩ (a, y] : st(x) ≤ j < x}| ≤ |j| + ℵ0.

The proof is by induction on y.

*Case 1: F ∩ (a, y) is bounded in y.* If this set is empty, put st(y) = a; then N(j) = 1. Otherwise
y⁻ := sup(F ∩ (a, y)) lies in F (F is closed) and in (a, y), so it is the maximum. Apply the induction hypothesis to
(a, y⁻] and put st(y) = y⁻. For j < y⁻, y is not counted; for j ∈ [y⁻, y), only y is counted.

*Case 2: y is a limit of F ∩ (a, y).* Then y is a limit cardinal. It is singular, since otherwise it would be a weakly
inaccessible in (a, y]. Let μ = cf y < y. Since F ∩ y is club in y, there is a strictly increasing, continuous,
cofinal c: μ → F ∩ (max(a, μ), y).
- Apply the induction hypothesis to (a, c(0)] and to each (c(β), c(β+1)] with β < μ.
- Put st(c(λ)) = c(0) for limit λ < μ, and st(y) = a.

These sets partition F ∩ (a, y], because c is continuous and cofinal. Now count N(j).
- If j ∈ [a, c(0)), only points of (a, c(0)] and y can be counted, since every other point has st ≥ c(0) > j. So
  N(j) ≤ (|j| + ℵ0) + 1.
- If j ∈ [c(β), c(β+1)), the points of (a, c(0)] and of (c(β′), c(β′+1)] with β′ < β are ≤ j, and the points with
  β′ > β have st ≥ c(β′) > j. So only the points of (c(β), c(β+1)], the c(λ) with λ > β, and y are counted. Hence
  N(j) ≤ (|j| + ℵ0) + μ + 1 ≤ |j| + ℵ0, since μ < c(0) ≤ j.

These intervals cover [a, y). ∎(Claim)

*The design.* Fix e_0 = s_0 < e_1 < e_2 < ⋯ cofinal in η (possible as cf η = ω).

*Fixed-point blocks.* For each n with F ∩ (e_n, e_{n+1}] ≠ ∅, this set has a maximum y_n (closedness). The Claim for
(e_n, y_n] gives st on F ∩ (e_n, e_{n+1}] with st(x) ∈ [e_n, x).

*Other blocks.* For b ∈ B ∖ F:
- Let x⁻(b) = max(F ∩ (s_0, b)) if this set is nonempty (it is closed and bounded below b ∉ F), and x⁻(b) = s_0
  otherwise.
- Let σ_0 = x⁻(b) and σ_{m+1} = ω_{σ_m + 1}. As in 13.0, sup_m σ_m is the least fixed point above x⁻(b). It is > b,
  and (x⁻(b), sup_m σ_m) contains no fixed point.
- Put st(c + 1) = c. For a limit k ∈ (σ_m, σ_{m+1}], put st(k) = σ_m (12.7's window starts inside the gap).

*Copy (D1).* For a non-fixed limit k, let t(k) be the least j ≥ st(k) with |k| ≤ ℵ_j; t(k) < k as in Lemma 12.9. For
x ∈ F put t(x) = st(x). Set P_{s_0} := P_pre. The demands on P_j (s_0 ≤ j < η) are:
- those of Lemma 12.9, from b = j + 1 and from the non-fixed limits k with t(k) ≤ j < k. There are ≤ ℵ_{j+1} of the
  latter, since k < ω_{j+1}.
- those from the x ∈ F with st(x) ≤ j < x: the codes [ω_j, ω_{j+1}) if j > st(x), and [ω_{st(x)}, ω_{st(x)+1}) if
  j = st(x).

For j ∈ [e_n, e_{n+1}), all these x lie in (e_n, y_n]: points of earlier intervals are ≤ e_n ≤ j, and points of later
intervals have st ≥ e_{n+1} > j. So by the Claim there are ≤ |j| + ℵ0 of them. (If j ≥ y_n, or if
F ∩ (e_n, e_{n+1}] = ∅, there are none; R6.) Thus P_j receives ≤ ℵ_{j+1} demands,
each of size ≤ ℵ_{j+1}; split P_j as in Lemma 12.9. Each code of
[ω_{st(x)}, ω_x) = ⋃_{st(x)≤j<x} ([ω_j, ω_{j+1}) ∩ [ω_{st(x)}, ω_x))
is covered once, in a block P_j with j < x. Non-fixed blocks are handled as in Lemma 12.9.

*Alignment (D2).* Let l ∈ (s_0, η) be a successor. Then l ∈ (e_n, e_{n+1}] for some n, and, in the gap of l (l ∉ F),
l ∈ (σ_{m′}, σ_{m′+1}] for the sequence σ of x⁻(l). Let b ≥ l with st(b) < l.
- If b ∈ F, then e_{n(b)} ≤ st(b) < l, so b ≤ e_{n+1}.
- If b = c + 1, then b = l.
- If b is a non-fixed limit, then x⁻(b) ≤ st(b) < l, so x⁻(b) ≤ x⁻(l). Also, if x⁻(l) ≠ s_0, then
  x⁻(l) ∈ F ∩ (s_0, b), so x⁻(l) ≤ x⁻(b). Hence x⁻(b) = x⁻(l). Now st(b) = σ_m < l gives m ≤ m′, and
  b ≤ σ_{m+1} ≤ σ_{m′+1}.

Hence U(l) ≤ max(e_{n+1}, σ_{m′+1}) < η. ∎

**Corollary 13.9 (Theorem B at limits of fixed points). PROVED modulo LIT-ρ.** Let η ∈ F with cf η = ω, let η not be
a limit of weakly inaccessibles, and assume □_η. With the design of 13.8(c), every H on η⁺ satisfying (A′) maps into
N_η with agreement < η. This covers every fixed point of countable cofinality below the least weakly inaccessible, for
example:
- the ω-th fixed point (the least limit of fixed points);
- the ω-th limit of fixed points;
- the least η that is the η-th fixed point.

By 13.8(a) and (b), no window design reaches a fixed point of uncountable cofinality (e.g. the ω_1-st fixed point), or
a limit of weakly inaccessibles (e.g. the least one, which has cofinality ω). There a different row design is needed.
(Phase 4: at uncountable cofinality it is the hybrid design of §14, with full blocks on a club; Theorem 14.4.)

**13.10 The forcing side at limits of fixed points (SKETCH / HOPE when written; now superseded by 13.11–13.17, which
prove it).** Take a design from 13.8(c), put J := B = (s_0, η)
(it now contains fixed points) and H := H^{(J,η)} as in 13.0.
- *(A′): SKETCH, nearly PROVED.* Lemma 13.2's proof uses only st(b) < b and LIT-LHR at ω_{b+1}. It applies verbatim at
  fixed-point blocks b = x (ht_{st(x)}(w) < ω_{st(x)+1} ≤ ω_x), once the model has the Q_x-generic C-sequences.
- *The model.* Add a singleton segment {φ} at each fixed point φ ∈ J (Q_φ on ω_{φ+1}), followed by §11's segments
  [φ + 1, ω_{φ+1}], …. The segments then have order type > ω. (Sing) holds at every limit stage below η, since there
  is no weakly inaccessible in (s_0, η). Lemma 11.3's preservation argument should go through for cardinals and
  GCH. SKETCH. (An earlier line here computed the small part at x as a product, of size ℵ_{x+1}. That is wrong: the
  small part is an iteration; see the open point below. R6.)
- *Layered capture.* The ω-step layer decision of (W5) becomes a fusion along segments of order type > ω. At a limit
  step the segments already decided are literally fixed (as in R5's check), but the undecided tail has moved at every
  earlier step. The lower bound comes from the canonical limit rule (union, sup of the tops, ladder of the previous
  tops), with strictly increasing tops at every step: **Lemma 13.12 below (PROVED)**. It replaces the first idea
  of playing the strategy of the tail.
- *Fixed-point coordinates in the models.* (W6) needs every x ∈ F ∩ J in some M_ν with ν < x, and x need not be
  definable there when x is a limit of fixed points. The design supplies this. By the Claim, {x ∈ F : st(x) ≤ n < x}
  has size ≤ |n| + ℵ0, so it can be put into the hull M_{ω_n} (into M_0 for n = s_0). Then x ∈ M_{ω_{st(x)}}, and
  ω_{st(x)} < x. SKETCH.
- *Raise at fixed-point levels: solved by Lemma 13.11 below (PROVED).* Lemma 10.3 needs i + 1 < ω_i ((β3)), which
  fails at i = x ∈ F: there the raising block for level x sits at ladder position x + 1 > ω_x. Lemma 13.11 moves each
  raising block to a position pos(i) + 1 with pos(i) + 2 < ω_i.
- *Staircase, ladder and tasks (SKETCH).* Levels are 1 or successors. Colours k < η are handled at the least successor n with
  k < ω_n, and the arithmetic of 13.4 (|n| < ℵ_{n+1}) holds. Fixed-point coordinates enter only as I_n-coordinates.

- *The small part at a fixed-point coordinate (now Lemma 13.13, PROVED, with the singleton-segment model supplied by
  Lemma 13.15; the analysis is kept).* At the stages of B_x (x ∈ F ∩ J) the small part
  is R_{≤x} = R_k * Q̇_x, where R_k is the iteration below x, with an inverse limit at x since cf x < x. R_k has size
  x⁺ but antichains of size x^{cf x} = x⁺. So counting nice names gives only ℵ_{x+2} names for conditions of Q̇_x,
  while the models of B_x have size ℵ_{x+1}. (At non-fixed coordinates this does not arise: after φ_k, the first
  coordinate is φ_k + 1, and (ℵ_{φ_k+2})^{φ_k⁺} = ℵ_{φ_k+2}.) *Route (SKETCH).* Use layered names: a condition of Q_x
  is coded by a subset A of x, and A ∩ ℵ_{j_{k′}} ∈ V[K_{<k′+1}] by layering. So every condition is equivalent to one
  given by a sequence of R_{k′+1}-names for subsets of ℵ_{j_{k′}} (k′ < k). There are
  ∏_{k′<k} ℵ_{j_{k′+1}+1} = x^{cf x} = x⁺ such sequences, so R_{≤x} has a dense subset of size ℵ_{x+1}. This needs
  the layer-decision fusion along k segments, with the canonical limit rule at limit steps (Lemma 13.12).
  (Cardinals and GCH do not need this count: R_k and Q̇_x are both x⁺⁺-c.c., so R_k * Q̇_x is x⁺⁺-c.c.)
  *A second effect of the same antichains (SKETCH).* An R_k-name for an ordinal < ω_{x+1} can have possible values
  cofinal in ω_{x+1}. So (W1)'s ground tops, and the ground bounds ĝ(x) and β_x of (W2) and (W5), are not available
  at a fixed-point coordinate x, and deciding them one by one would disturb lower coordinates. The fusion must
  therefore run with name-valued tops at such x. That means the limit rule with name tops, a default in the mixing
  placed above the name top, g_ζ a name in M_{ζ+1} (which is enough for (e)), and top(r*(x)) = χ(x) obtained via
  M′ ∩ V = M. Not checked.
So at these η, Theorem D and ¬(K) reduce to the following. The items already proved for 13.10 are:
- Lemma 13.11 with its positions;
- Lemma 13.12 (long layer decision);
- Lemma 13.13 (small parts at fixed-point coordinates);
- Definition 13.14 and Lemma 13.15 (the model with singleton segments; R9).

What was left after those items (SKETCH when written; 13.16–13.17 address all of it):
- name-valued tops at fixed-point coordinates (route at the end of 13.13);
- (A′) at fixed-point blocks;
- the (W6) hull remark;
- the staircase, ladder and tasks bullet;
- rerunning 13.1–13.4 with the design of 13.8(c) and Lemma 13.11 for Raise.

**Lemma 13.11 (Raise with permuted positions). PROVED modulo LIT-ρ.** Let η ∈ F, J ⊆ [1, η), P the □_η-forcing of
§5.3, p ∈ P, y ≤ γ_p and f ∈ ∏_{i∈J} ω_{i+1}. Let pos: J → η be injective, with each pos(i) equal to 0 or a limit
ordinal and pos(i) + 2 < ω_i. Then some q ≤ p has ρ(y, γ_q) = 0 and ht_i(γ_q) > f(i) for every i ∈ J. In fusion arguments take the ◁-least such q
(◁ the fixed well-order). Then q lies in every elementary submodel containing p, y, f, J and ◁, since pos does not
occur in the statement. This replaces "canonically" in Lemmas 5.5 and 10.3 (R7).

*Proof.* Lemma 5.5's construction, re-indexed.
- Attach (Lemma 5.4): q_0 ≤ p with top w_0 and ρ(y, w_0) = 0.
- Let δ′ be the least limit ordinal ≥ sup_{i∈J}(pos(i) + 2). Then δ′ ≤ η, because η is a limit ordinal and
  pos(i) + 2 < ω_i ≤ η. Also pos(i) + 2 < δ′ for every i (δ′ is a limit), so w_{pos(i)+2} ∈ C_{w_{δ′}}. For
  J = (s_0, η), pos is unbounded in η, so δ′ = η (R7).
- Build q_ν with tops w_ν for ν ≤ δ′. If ν = pos(i) + 1 for some i ∈ J (that i is unique, as pos is injective),
  extend q_ν by a shifted block up to δ_i = f(i) + 1 < ω_{i+1} with order types ≤ ω_i (Lemma 5.4, [F, 5.3]). Its top
  is w_{ν+1} = w_ν + δ_i, with ρ(w_ν, w_{ν+1}) < ω_i and ht_i(w_{ν+1}) ≥ δ_i > f(i).
- At every other successor step, w_{ν+1} = w_ν + 1 and C_{w_{ν+1}} = {w_ν}, so ρ(w_ν, w_{ν+1}) = 0. In particular the
  step at ν = pos(i) is trivial: pos(i) is 0 or a limit, hence not of the form pos(i′) + 1.
- At limits λ ≤ δ′, w_λ = sup_{ν<λ} w_ν and C_{w_λ} = {w_ν : ν < λ}.

*q_λ is a condition:* as in Lemma 5.5. The order type of C_{w_λ} is λ ≤ δ′ ≤ η, which is allowed in P.

*ρ:* Lemma 5.5's computation at the limit top w_{δ′} gives, for ν = μ + k (μ = 0 or a limit, k < ω),
ρ(w_ν, w_{δ′}) = max({ν} ∪ {ρ(w_{μ+l}, w_ν) : l < k}), where each ρ(w_{μ+l}, w_ν) is at most
max_{l≤l′<k} ρ(w_{μ+l′}, w_{μ+l′+1}) (LIT-ρ (b)). Take ν = pos(i) + 2, so μ = pos(i) and k = 2. The two steps are
ρ(w_μ, w_{μ+1}) = 0 (trivial step) and ρ(w_{μ+1}, w_{μ+2}) < ω_i (raising block). So
ρ(w_{pos(i)+2}, w_{δ′}) ≤ max(pos(i) + 2, ρ(w_{μ+1}, w_{μ+2})) < ω_i.

Hence w_{pos(i)+2} <_i w_{δ′}, and by Lemma 5.1(ii), ht_i(w_{δ′}) > ht_i(w_{pos(i)+2}) ≥ δ_i > f(i). Finally
ρ(y, w_{δ′}) = 0 as in Lemma 5.5 (w_0 = min C_{w_{δ′}}). Put q = q_{δ′}. ∎

*Positions exist* for J = (s_0, η) with the design of 13.8(c). Let Γ be Gödel pairing (Γ[κ × κ] = κ for infinite
cardinals κ).
- For non-fixed i ∈ J, put pos(i) = ω·Γ(0, i). This is < ω_i, and pos(i) + 2 < ω_i, because ω_i is an uncountable
  cardinal > i.
- For x ∈ F ∩ J, put pos(x) = ω·Γ(1, ι(x)), where ι(x) = Γ(st(x), e_{st(x)}(x)) and e_a injects {x : st(x) = a} into
  |a| + ℵ0. Such e_a exists by the counting step of the (D1) paragraph in 13.8(c): every x with st(x) = a lies in
  the one interval (e_n, y_n] with e_n ≤ a < e_{n+1}, and the Claim there gives |{x : st(x) ≤ a < x}| ≤ |a| + ℵ0 (R7). Then ι is injective, and
  ι(x) < x since st(x) < x and x is an uncountable cardinal. So pos(x) + 2 < x = ω_x.

pos is injective because Γ and α ↦ ω·α are. So Raise holds at every level of J, fixed points included.

**Lemma 13.12 (long layer decision). PROVED.** Let R = ⟨R_k, Ṡ_k : k < θ⟩ be a full-support iteration in which each
Ṡ_k is the full-support product, computed in V^{R_k}, of C-sequence adders Q_i (i ∈ S_k), and in V^{R_k} the remainder
R/R_k is ω_{j_k+1}-strategically closed, where j_k = min S_k. The S_k are consecutive intervals with j_k ≥ k, and
φ_λ := sup_{k<λ} j_k (R8). These hypotheses hold for Definition 11.2 and for its variant with singleton segments
{φ_k} at limits k: the closure is Lemma 11.3(iii), whose proof is pure ZFC (no (Sing), no GCH), and which works
verbatim for singleton segments because Q_x is ω_{x+1}-strategically closed (R8). For k < θ, let ȧ_k be an R-name with ⊩ "ȧ_k is a
set of ordinals of size ≤ ℵ_{j_k}". Then for every p ∈ R there are p′ ≤ p and R_k-names σ_k with p′ ⊩ ȧ_k = σ_k for
every k < θ.

*Proof.* Build p_k (k ≤ θ) decreasing, with p_0 = p.
- *Step k.* In V[K_{<k}], the remainder is ω_{j_k+1}-strategically closed, so its conditions deciding ȧ_k are dense.
  (Play the strategy for ℵ_{j_k} moves, with player I deciding one more element of an enumeration of ȧ_k at each
  move.) So there are R_k-names for an extension e of p_k↾[k, θ) and for the decided value σ_k. Next, extend e outright
  at every coordinate i of the segments ≥ k. First put e into normal form (as in 13.3 (W1)), so that it extends
  p_k↾[k, θ) outright. Then add one end-block outright, so that the new top is strictly larger: add
  C_{γ+n+1} = {γ + n} and C_{γ+ω} = {γ + n : n ≥ 1}, where γ is the old top. Put p_{k+1} = p_k↾R_k ⌢ e′, where e′ is
  the result. Every step then holds outright (R8: taking the normal form after the end-block would make the strict
  increase hold only on a branch). Step k changes only the segments ≥ k.
- *Limit λ ≤ θ.* A segment m < λ is changed only at steps ≤ m, so on it p_λ := p_{m+1}. A coordinate i in a segment
  ≥ λ has been changed at every step < λ; put p_λ(i) := the R_{m(i)}-name for the union of the p_k(i) (k < λ), with
  the top γ_λ(i) = sup_{k<λ} γ_k(i) and C_{γ_λ(i)} = {γ_k(i) : k < λ} (this is the canonical rule).

*p_λ is a condition below every p_k (k < λ).* Show p_λ↾R_m ≤ p_k↾R_m by induction on m.
- For segments m < λ, p_λ↾R_{m+1} = p_{m+1}↾R_{m+1}, and p_{m+1} ≤ p_k for k ≤ m + 1. For k > m + 1, p_k and p_{m+1}
  agree on R_{m+1}.
- For a coordinate i in a segment ≥ λ, p_λ↾R_{m(i)} forces that ⟨p_k(i) : k < λ⟩ is decreasing with strictly
  increasing tops.
- C_{γ_λ(i)} is club in γ_λ(i). Its accumulation points are the γ_{λ′}(i) for limit λ′ < λ, which lie in it
  (γ_{λ′} = sup_{k<λ′} γ_k by the rule at λ′).
- C_{γ_λ(i)} is coherent: C_{γ_λ(i)} ∩ γ_{λ′}(i) = {γ_k(i) : k < λ′} = C_{γ_{λ′}(i)}. The later steps end-extend, so
  they do not change C_{γ_{λ′}(i)}.
- γ_λ(i) < ω_{i+1}, since λ ≤ θ and cf λ ≤ |λ| ≤ ℵ_i (i ≥ j_{m(i)} ≥ φ_λ ≥ λ when the segment of i is ≥ λ; for
  λ = θ only segments < θ exist).
- No other coherence is owed: the end-blocks have no accumulation points.

Finally p′ := p_θ (or p_{θ′+1} if θ = θ′ + 1) lies below every p_{k+1}, and p_{k+1} forces ȧ_k = σ_k. ∎

(For θ = ω this is the layer decision of 13.3 (W5). There no limit step below θ occurs, and the strict increase of
the tops is not needed.)

**Lemma 13.13 (the small part at a fixed-point coordinate). PROVED** (GCH in V; modulo (i) and (iii) of Lemma 11.3
for the iteration with singleton segments. (iii) holds by 11.3's ZFC proof; (i), including the preservation of x⁺
in V^{R_k}, needs x singular. R8 corrected an earlier "modulo (i)–(iii)": (ii), read literally, is false at a limit k
of the singleton variant, where R_k has antichains of size x⁺ but ℵ_{j_k} = x.) Let x = φ_k be a fixed point at which the iteration has the singleton segment
{x} (j_k = x), and suppose R_{k′} has a dense subset of size < x for every k′ < k. Then R_k * Q̇_x has a dense subset
of size x⁺ = ℵ_{x+1}, definable from x and the fixed well-order.

*Proof.* R_k has a dense subset D_k of size ≤ ∏_{k′<k} (< x) ≤ x^{|k|} = x⁺ (full support; GCH; |k| ≤ x). In V, fix
for each γ < x⁺ a surjection b_γ: x → γ + 1 (R8). A condition q of Q_x with top γ is determined by γ and
A_q = {(ξ, ξ′) ∈ x × x : b_γ(ξ) ∈ C^q_{b_γ(ξ′)}}. Since sup_{k′<k} ℵ_{j_{k′}} = x, A_q is the union of the layers
A_q ∩ (ℵ_{j_{k′}} × ℵ_{j_{k′}}), k′ < k, each of size ≤ ℵ_{j_{k′}}. Let 𝒩 be the set of R_k-names ν(γ, σ⃗) for "the
condition coded by γ and ⋃_{k′<k} σ_{k′}, if this is a condition of Q_x; otherwise 1". Here γ < x⁺, and σ⃗ = ⟨σ_{k′} :
k′ < k⟩ with σ_{k′} a nice R_{k′}-name, over a fixed dense subset of size < x, for a subset of
ℵ_{j_{k′}} × ℵ_{j_{k′}}. There are < x such σ_{k′} (GCH; x is a strong limit), so |𝒩| ≤ x⁺ · x^{|k|} = x⁺.
*Density.* Let (p, q̇) ∈ R_k * Q̇_x.
- Extend p to p_0 deciding top(q̇) = γ.
- Lemma 13.12 for R_k with ȧ_{k′} := A_{q̇} ∩ ℵ_{j_{k′}}² gives p′ ≤ p_0 and R_{k′}-names σ_{k′}, which may be taken
  nice, with p′ ⊩ ȧ_{k′} = σ_{k′} for all k′.
- Then p′ ⊩ q̇ = ν(γ, σ⃗). For d ∈ D_k with d ≤ p′, (d, ν(γ, σ⃗)) ≤ (p, q̇).

So {(d, ν) : d ∈ D_k, ν ∈ 𝒩} is dense, of size x⁺. ∎

*Consequence for 13.10.* With the singleton-segment model of Definition 13.14 and Lemma 13.15, the small part at a
fixed-point coordinate has a dense subset D_x of size ℵ_{x+1}, with D_x ⊆ M_ν for ν ∈ B_x (x ∈ ω_{x+1} ⊆ M_{ω_x}, and
D_x is definable from x). This settles the first of the two open points at fixed-point coordinates. The hypothesis
"R_{k′} has a dense subset of size < x" comes from a simultaneous induction on k′ of (i), (iii) and the corrected
(ii′) (R8):
- (ii′): R_{k′} has a dense subset of size ≤ ℵ_{j_{k′}} at k′ = 0 and at successors k′ = k″ + 1 with k″ a successor
  or 0; of size ≤ φ_{k′}⁺ at limits k′ (the full-support count in the first line of 13.13's proof); and of size
  ≤ φ_{k″}⁺ at k′ = k″ + 1 with k″ a limit (this lemma at φ_{k″}). At k″ + 2 the nice-name count of 11.3 then gives
  ℵ_{j_{k″+2}}, using the bound φ_{k″}⁺ of the previous stage.
- All these bounds are < x for k′ < k.
- (i) and the limit bounds of (ii′) do not use this lemma. It is needed only for d_{k+1} = x⁺ (instead of x⁺⁺) at
  k + 1 after a limit k, hence for the small parts and for the nice-name count at the next segment. So the induction
  is not circular (R9 corrected an earlier remark here).

*Remaining there (SKETCH): name-valued tops* (the second effect in 13.10). A first idea was to decide the fixed-point
tops in thin layers: decide top(r′(x)) as an R_{m″}-name for a segment m″ < m(x) with |R_{m″}| < x. **It does not work
as stated.** Deciding top(r′(x)) by extending the segments ≥ m″ also extends coordinate x itself, and the fixed-point
coordinates between m″ and x, whose tops may already have been decided. So no order of decisions is stable. The SCP
has to be run with name-valued tops at fixed-point coordinates. For each place where 13.3 used a ground top or a
ground bound, one must check that a name in the current model M_{ζ+1} is enough: the limit rule, the mixing defaults,
g_ζ in (e), and top(r*(x)) = χ(x). Not done.

**Definition 13.14 (the segment iteration with singleton segments).** As Definition 11.2, started at j_0 (1 or a
successor), except at limit k: φ_k = sup_{k′<k} j_{k′} and **j_k := φ_k** (instead of φ_k + 1). Then
S_k = [j_k, ω_{j_k}] = {φ_k} (as ω_{φ_k} = φ_k), Ṡ_k = Q_{φ_k} computed in V^{R_k}, and j_{k+1} = φ_k + 1. So every
fixed point φ_k is a coordinate, and the other segments are those of Definition 11.2 as intervals (their indices
shift by one after each limit: old S_{λ+n} is new S_{λ+n+1}; R9). The segments are consecutive, and j_k ≥ k. Full
support.

**Lemma 13.15 (preservation with singleton segments). PROVED under (Sing)** (φ_k singular for every limit k ≤ k*;
V ⊨ GCH). For every k ≤ k*:
- (i) V^{R_k} has the cardinals and cofinalities of V and satisfies GCH;
- (ii′) R_k has a dense subset of size ≤ d_k, where d_k = ℵ_{j_k} if k is 0 or a successor, and d_k = φ_k⁺ if k is a
  limit (note ℵ_{j_{k+1}} = φ_k⁺ for limit k);
- (iii) in V^{R_k}, the remainder R_{k*}/R_k is ω_{j_k+1}-strategically closed.
In particular Lemmas 13.12 and 13.13 apply to this iteration, and 13.13's hypothesis "R_{k′} has a dense subset of
size < φ_k for k′ < k" holds.

*Proof.* (iii) is Lemma 11.3(iii)'s ZFC proof: every iterand is forced to be ω_{j_{k′}+1}-strategically closed,
including Q_{φ_k}, which is ω_{φ_k+1}-strategically closed. (i) and (ii′) are proved by simultaneous induction on k,
together with Lemma 13.13.
- *k = 0:* trivial.
- *k + 1, with k = 0 or a successor:* Lemma 11.3's successor step, verbatim. Lemma 10.1 over V^{R_k} with
  j_0 := j_k and Λ := j_{k+1}, and nice names over a dense subset of R_k of size ℵ_{j_k}, give (i) and
  d_{k+1} = ℵ_{j_{k+1}}.
- *k + 1, with k a limit:* Ṡ_k = Q_x, x = φ_k, computed in V^{R_k}, where GCH holds by (i).
  - In V^{R_k}, Q_x is ω_{x+1}-strategically closed. So it adds no sequences of length ≤ x, and it preserves cardinals
    ≤ x⁺ and 2^μ for μ ≤ x.
  - Its conditions are coded by pairs (γ, A) with γ < x⁺ and A ⊆ x. So |Q_x| = x⁺ there, and Q_x is x⁺⁺-c.c.
  - R_k has a dense subset of size ≤ x⁺ by (ii′), so it is x⁺⁺-c.c. Hence R_{k+1} is x⁺⁺-c.c., and the cardinals and cofinalities
    ≥ x⁺⁺ are preserved. 2^{x⁺} = x⁺⁺ by counting nice names; above that, nice names as well.
  - (ii′) at k + 1 is Lemma 13.13 (d_{k+1} = x⁺ = ℵ_{j_{k+1}}). Its hypotheses are (i) and (iii) at k, and
    d_{k′} < x for k′ < k, which hold by induction.
- *Limit k (φ_k singular):* Lemma 11.3's limit step.
  - (ii′): a condition can be taken to be a sequence of nice names p(k′) (k′ < k), chosen from sets of size < φ_k:
    at most d_{k′+1} for non-limit k′, and at most φ_{k′}⁺⁺ at a limit k′ (nice names over a dense subset of size
    φ_{k′}⁺; 13.13's 𝒩 cannot be used coordinate by coordinate). φ_k is a limit cardinal, so all these are < φ_k,
    and d_k ≤ φ_k^{|k|} ≤ φ_k⁺ (GCH, |k| ≤ φ_k) (R9).
  - (i) is 11.3's argument verbatim: cardinals < φ_k via the tails (iii); cf φ_k; regularity of φ_k⁺; the φ_k⁺⁺-c.c.
    from (ii′); 2^{φ_k} = φ_k^{cf φ_k} computed in an intermediate model; nice names above. ∎

*Consequence.* With Lemma 13.15, the first two items of 13.10's list (the model; the small part at fixed-point
coordinates) are PROVED for the iteration of Definition 13.14, under (Sing) at every limit stage ≤ θ. This holds
under exactly 13.8(c)'s hypothesis. The limit stages below θ have φ_k ∈ (s_0, η), and a regular fixed point would
be weakly inaccessible. The last stage has φ_θ = η, which is singular as cf η = ω (R9). The small parts at non-fixed n ∈ J are as
in 13.1(d): R_{m(n)} has a dense subset of size d_{m(n)} = ℵ_{j_{m(n)}} < ℵ_{n+1}, since m(n) is not a limit (a
non-fixed n does not lie in a singleton segment).

*Name-valued tops (one of the remaining steps, with (A′) at fixed-point blocks and the rerun of 13.1–13.4; SKETCH,
outline checked by the author only; written out as Lemma 13.16).* At a fixed-point coordinate x,
the SCP of 13.3 is run with the tops top_ζ(x) as R_{m(x)}-names. Each place where 13.3 used a ground top or bound then
reads as follows.
- (W4): the limit rule is stated for names.
- Interleaving top_ζ(x) < ṫ_ζ(x) < top_{ζ+1}(x) is forced outright.
- (W5): the default point is ṫ_ζ(x) := top(r″(x)) + ω, above the name top, where r″(x) is r′(x) extended outright to
  the name top max(top(r′(x)), τ(x)) + ω.
- Step 3: g_ζ is an R-name in M_{ζ+1}. This suffices for (e), whose hypothesis "large-min-C cofinal" quantifies over
  all g in V[K].
- top(r*(x)) = χ(x): ≥ by the (1, f) tasks, and ≤ because every top_ζ(x) is a name in M^{(x)}, whose value lies in
  M′^{(x)} ∩ ω_{x+1} = M^{(x)} ∩ ω_{x+1} (genericity).

Together with the (W6) hull remark, the staircase, the ladder and Theorem 6.6 at fixed-point levels (13.10's list),
this would give **Theorem D and ¬(K) at every fixed point of countable cofinality that is not a limit of weakly
inaccessibles**. (Written out as Lemma 13.16 and Theorem 13.17, and refereed: R10.)

### 13.16–13.17 Theorem D at fixed points of countable cofinality below the least inaccessible

**13.16 Setting.** V ⊨ ZFC + GCH with □_μ for every singular μ (e.g. V = L). Let η ∈ F with cf η = ω, and s_0 < η such
that (s_0, η) contains no weakly inaccessible. Then every fixed point in (s_0, η] is singular, so (Sing) holds. Fix
the window design of 13.8(c). **R** is Definition 13.14 started at j_0 = s_0 + 1, with segments S_k (k < θ), where
φ_θ = η. The fixed points in J := (s_0, η) are exactly the φ_k (k < θ limit): the other segments contain none.
J = ⊔_k S_k = B. H := H^{(J,η)} as in 13.0, now with LHR coordinates at the fixed points as well.

**Lemma 13.16 (SCP at η with fixed-point coordinates). PROVED** (from 13.12, 13.13, 13.15; refereed: R10). The statement of Lemma 13.3
holds for this R, J and η. Proof: the proof of 13.3, with (N0)–(N7) below.
- (N0) *Model.* 13.1 holds with these replacements. (a), (b): Lemma 13.15 (b: |S_k| ≤ ℵ_{j_k}, singletons
  included). (c): LIT-LHR at every i ∈ J. (d): small parts R_{≤n} have dense subsets D_n of size ≤ ℵ_{n+1}. For
  non-fixed n, m(n) is not a limit, so 13.1(d)'s count applies with d_{m(n)} = ℵ_{j_{m(n)}}. For n = x ∈ F,
  R_{≤x} = R_k * Q̇_x, and 13.13 applies.
- (N1) *Tops.* At non-fixed i, ground tops as in (W1): an R_{m(i)}-name has ≤ d_{m(i)} = ℵ_{j_{m(i)}} < ℵ_{i+1}
  possible values. At x ∈ F ∩ J, the tops top_ζ(x) are R_{m(x)}-names. Every relation between them (interleaving,
  end-extension, the inequalities of (W7)) is forced outright, by 1 over R_{m(x)}. This is enough because 13.3 used
  groundness only through the bounds of (N2)–(N4).
- (N2) *Limit rule (W4) at x.* top_λ(x) is the name for sup_{ζ<λ} top_ζ(x), and the ladder is
  {ṫ_ζ(x) : ζ < λ} ∪ {top_{λ′}(x) : λ′ < λ limit}. Interleaving is forced outright, so in V[K_{<m(x)}] this is the
  ground case of [F], evaluated there: club and coherent.
- (N3) *g and g_ζ at x.* In (W2), g's layer at x is an R_{m(x)}-name (by the layer decision of (W5)). Stage 0 extends
  r_0(x) outright to the name top max(top(r_0(x)), g(x)) + ω, with t_0(x) defined from it, so
  min C_{χ(x)} = t_0(x) > g(x) is forced (R10: the max is needed for this to be an extension on every branch). ĝ(x) is not needed. In step 3,
  g_ζ(x) is an R_{m(x)}-name ≥ top_ζ(x) + 1 in M_{ζ+1}. That is enough for (e): "large-min-C cofinal" quantifies
  over all g ∈ ∏ ω_{i+1} in V[K], and in case 1 the contradiction is with the value of g_ζ.
- (N4) *Mixing (W5) at x.* The layer decision (13.12, over the segments ≥ m(n)) makes τ(x) an R_{m(x)}-name.
  - Let γ̇_x be the name for max(top(r′(x)), τ(x), g_ζ(x)) + ω, and extend r′(x) outright to r″(x) with top γ̇_x.
  - Mix over (p′, r″)↾R_{m(x)}. In the first branch, ṫ_ζ(x) := τ(x). Otherwise, ṫ_ζ(x) := γ̇_x + ω, with the default
    ladders placed above γ̇_x.
  - In both branches, extend to the name top γ̇_x + ω·2.
  - (†) at x is a statement about R_{m(x)}-names, forced by (p′, r″)↾R_{m(x)} in the first branch (as φ_i in (W5))
    and outright in the second.
  - Step 5 at x (case 1, or no capture task) uses the same name default, placed above top(r(x)) (R10).
- (N5) *Fixed-point coordinates in the models (W6).* Put the design (st) into M_0 as a parameter. Then
  S_n := {x ∈ F : st(x) ≤ n < x} ∈ M_{ω_n}. It has size ≤ |n| + ℵ0 ≤ ℵ_{n+1} (the Claim of 13.8(c), via its counting
  step), and ω_{n+1} ⊆ M_{ω_n}, so S_n ⊆ M_{ω_n}. Likewise {x : st(x) = s_0} ⊆ M_0, since ω_{j_0} ⊆ M_0. So every
  x ∈ F ∩ J lies in M_{ω_{st(x)}} (or M_0), and ω_{st(x)} < x = ω_x. Then (W6), with R5's tail-of-stages remark, applies at x
  verbatim: the (1, f) tasks for β ∈ M^{(x)} are met at stages < x.
- (N6) *χ at x (W7).*
  - top(r*(x)) ≥ χ(x) by (N5), with the (1, f) extensions made outright to name tops max(top, β) + ω.
  - top(r*(x)) ≤ χ(x): each top_ζ(x) (ζ < x) is a name in M_{ζ+1} ⊆ M^{(x)}, so its value lies in
    M′^{(x)} ∩ ω_{x+1} = M^{(x)} ∩ ω_{x+1}. This uses (M^{(n+1)}, R)-genericity for n < x, which is proved as in (W7).
  - cf χ(x) = cf x, since the tops strictly increase along the stages < x = ω_x.
- (N7) *Layer decision.* (W5)'s ω-step decision is replaced by Lemma 13.12 over the segments ≥ m(n). The segments now
  have order type > ω. The first step may extend the coordinates ≤ n of segment m(n), which is harmless (R5).

**Theorem 13.17 (Theorem D and ¬(K) at every fixed point of countable cofinality that is not a limit of weakly
inaccessibles). PROVED modulo LIT-ρ, LIT-LHR** (label layer: also Corollary 1.3 / [E, 8.2]; refereed: R10). In
V[K] (13.16): GCH, χ(N_η) = η⁺, (K) fails at η, and Row wins the label layer of 𝔊_η. This includes, below the least
weakly inaccessible, every fixed point of cofinality ω: for example the ω-th fixed point (the least limit of fixed
points), the ω-th limit of fixed points, and the least η that is the η-th fixed point.

*Proof.* Theorem 13.4's proof, with these replacements:
- Lemma 13.1 → (N0);
- Lemma 13.2 → Lemma 13.2 (its proof needs only st(b) < b and LIT-LHR at ω_{b+1}; R6 checked the fixed-point
  blocks);
- rows → Theorem 13.7 with the design of 13.8(c), which gives Φ: H → N_η with agreement < η;
- SCP → Lemma 13.16;
- Raise → Lemma 13.11 (◁-least q; the positions of its last paragraph).

The staircase (Lemma 6.4 with a base), the diagonal ladder (Lemma 6.5) and Theorem 6.6 use the level index only
through the following, and each holds at every level n ∈ J, fixed points included:
- Lemma 6.3 at level n: chains of length ω_{n+1} along <_{n+1}, pointwise suprema below the regular ω_{i+1}
  (i ∈ I_n), and a pigeonhole of ω_{n+1} into ω_n;
- tp(C_λ ∩ y*_n) ≤ otp([j_0, n))·2 < ω_{n+1};
- ĝ(i) < ω_{i+1} (|i| < ℵ_{i+1}). ĝ is the staircase function in V[K], so ĝ(x) = sup_{n∈J∩x} g*_n(x) < x⁺ is an
  ordinal, also at a fixed point x (R10 removed a wrong clause here that called it a name);
- Lemma 5.4's continuous limits with m = n, which need only order types below the regular ω_{n+1};
- "ν < ω_i iff bl(ν) < i" and ν ≥ ω_n on B_n (Lemma 6.5);
- ω_{bl(λ)+1} regular;
- the ladders of the staircase and the diagonal ladder have order type ≤ η;
- the colour tasks (0, n, k): a colour k < η has a least n with k < ω_n, and this n is never a limit, so no colour
  is assigned to a fixed-point level;
- the heights step h_α(i) = χ(i), by (N5), Lemma 13.11, Lemma 13.16(b) and Lemma 6.5(c).

The rest of the proof (Transfer, GCH, □_η, label layer) is as in 13.4. ∎

*Corollary 13.18 (one model). SKETCH when written; now PROVED as Corollaries 14.6 (full support, under (Sing)),
14.8 (Easton supports, every singular that is not a limit of weakly inaccessibles) and 14.9 (the L⁻ model).* Let K be generic over L for the iteration of Definition 13.14 from j_0 = 1,
with Easton supports at inaccessible limits as in Lemma 11.5. Then the conclusions of Theorem 11.4 and Theorem 13.17
should hold in L[K] at **every singular cardinal of countable cofinality that is not a limit of weakly inaccessibles**,
and at every non-fixed-point singular, below the length of the iteration. Proof idea: apply 13.17 over L[K_{<k+1}],
where φ_k ≥ the supremum of the inaccessibles below η, as in Corollary 13.5. Here 13.17's R starts at φ_k + 1, after
the singleton segment {φ_k}. This needs two things that are not checked: Lemma 13.15 with Easton supports, and a
rerun of 11.4's factor argument for the extra singleton coordinates (R10).

## 14. Fixed points of uncountable cofinality, and one model (phase 4)

The question put to us: at a fixed point η = ℵ_η with cf η = θ > ω there is no window design (13.8(a)). So either
the rows need a different design, or ¬(K) / Theorem D fail there for a ZFC or GCH reason. **Answer: a different
design.** Add *full blocks* at the limit points of a club of fixed points of order type θ. A full block is the
[F]-block pred_b(v) with no window start. Every point lies in at most θ of them, and a full block is controlled for
every edge of level ≤ b, except at fewer than ℵ_l positions. Inside the intervals of the club, the windows of
13.8(c) are kept. With this, Theorem D, ¬(K) and the label layer hold at every singular fixed point that is not a limit of
weakly inaccessibles (Theorem 14.4 with 13.4 and 13.17). One model does this at every singular cardinal that is not
a limit of weakly inaccessibles (Corollaries 14.6–14.9, which prove 13.18). There is no ZFC or GCH obstruction at
these η (14.10). (Referee R11, §9: no error; its fixes are applied.)

**Remark 14.0 (what the design must do at cf η > ω). PROVED.** Let η ∈ F with cf η = θ > ω, s_0 < η, and let
st(b) < b be given for every limit ordinal b ∈ (s_0, η). Then there are a successor l and θ limit ordinals b,
cofinal in η, with st(b) < l ≤ b.

*Proof.* F ∩ η is club in η, so there is a continuous, strictly increasing, cofinal c: θ → (s_0, η) with limit
values. For limit ν < θ, st(c_ν) < c_ν = sup_{ν′<ν} c_{ν′}, so g(ν) := min{ν′ : st(c_ν) < c_{ν′}} < ν. By Fodor, g
is constant, = ν_0, on a stationary S ⊆ θ. Put l = c_{ν_0} + 1. For ν ∈ S with ν > ν_0, st(c_ν) < c_{ν_0} < l ≤ c_ν. ∎

In Theorem 13.7's proof a block with st(b) < l ≤ b is uncontrolled for edges of level l: its agreement can be all of
|P_b| = ℵ_{b+1}. So by Remark 14.0, at cf η > ω no assignment of window starts works, even if (D2) is weakened to
"for each level, the misaligned blocks have total size < η" (θ blocks cofinal in η have total size η). Blocks at stationarily many points must be controlled for **every** level ≤ b.
The [F]-blocks pred_b(v) have this property (Lemma 5.1(ii)). They were replaced by windows in 12.7 only because of
duplication, and duplication does no harm on a set of θ < η blocks.

**Definition 14.1 (hybrid design).** Let η ∈ F and s_0 < η. A *hybrid design for η with base s_0* consists of:
- blocks P_pre (|P_pre| = ℵ_{s_0+1}) and P_b (b ∈ B := (s_0, η), |P_b| = ℵ_{b+1}), partitioning η and well-ordered as
  in 13.6;
- a set Z ⊆ B of **full** blocks;
- window starts s_0 ≤ st(b) < b for b ∈ B ∖ Z;
- injections π_b into P_pre ∪ ⋃_{b′∈B, b′<b} P_{b′}. The domain of π_b is [ω_{st(b)}, ω_b) for b ∉ Z, and ω_b for
  b ∈ Z.

These must satisfy:
- (D1) the ranges of the π_b (b ∈ B) are pairwise disjoint;
- (D2) U(l) := sup{b ∈ B ∖ Z : st(b) < l} < η for every successor l ∈ (s_0, η);
- (D3) |Z| < η.

For b ∉ Z, X_b(v) and h′_v(b) are as in 12.7, and an edge of level l is *aligned at b* if l ≤ st(b). For b ∈ Z, put
X_b(v) := pred_b(v) = {ξ < v : ρ(ξ, v) < ω_b} and h′_v(b) := ht_b(v) = otp pred_b(v). Then h′_v(b) < ω_{b+1} by
Lemma 5.1(i) (at a fixed point b, by LIT-ρ (a) as in 13.7, point 1). An edge of level l is *aligned at b ∈ Z* if
l ≤ b. H′_b is the set of edges aligned at b. **(A′)** reads as in 12.7, for every b ∈ B: H′_b↾{w : h′_w(b) ≤ ζ} is
countably chromatic for ζ < ω_{b+1}. A window design (13.6) is a hybrid design with Z = ∅.

**Theorem 14.2 (Theorem B from a hybrid design). PROVED modulo LIT-ρ.** Let η ∈ F, let □_η hold with walk function
ρ, fix a hybrid design for η, and let H on η⁺ satisfy (A′) for it. Then there is Φ: η⁺ → ω^η such that every edge
{u, v} of level l has Φ(u) ≠ Φ(v) and
|agree(Φ(u), Φ(v))| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l),
where U′(l) = U(l) if l > s_0 and U′(l) = s_0 if l ≤ s_0. So Φ maps H into N_η.

*Proof.* Φ(v)↾P_pre ≡ 0. For b ∈ B, by recursion along the blocks, with R_b(v) = Φ(v)↾P_b (P_b identified with
ω_{b+1}) and d^b_ζ a proper ω-colouring of H′_b↾{w : h′_w(b) ≤ ζ} (A′):
- R_b(v)(ζ) = 2·Φ(v)(π_b(ρ̄(ξ, v))) + 1 if ζ < h′_v(b), where ξ is the ζ-th element of X_b(v);
- R_b(v)(ζ) = 2·d^b_ζ(v) if h′_v(b) ≤ ζ < ω_{b+1}.

This is defined. For b ∉ Z, ρ̄(ξ, v) ∈ [ω_{st(b)}, ω_b) by Lemma 12.8. For b ∈ Z, ρ̄(ξ, v) < ω_b for ξ ∈ pred_b(v), by
[F, Lemma 4.1(iii)] at the ordinal b (valid for every b ≥ 1, as noted in Lemma 12.8). In both cases π_b sends the
code to an earlier block, where Φ(v) is already defined.

Fix an edge u < v of level l. Let A = agree(Φ(u), Φ(v)) and Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}. Since
ρ̄(u, v) < ω_l ([F, 4.1(iii)]), LIT-ρ (a) for ρ̄ gives |Inc| < ℵ_l.

*The uncontrolled part.* Let A_0 be the part of A lying in one of the following:
- P_pre and the blocks b < l. Their total size is ≤ ℵ_{s_0+1} + ℵ_l (l is 1 or a successor, so |l| < ℵ_l).
- The *misaligned* windowed blocks: b ∉ Z with b ≥ l and st(b) < l. If l > s_0, they lie in [l, U(l)]. If l ≤ s_0,
  there are none (st(b) ≥ s_0). Total size ≤ ℵ_{U(l)+1}.
- For each b ∈ Z with b ≥ l, the positions ζ < h′_u(b) whose ζ-th element of pred_b(u) lies in Inc. There are at most
  |Inc| per block, so at most |Z|·ℵ_l in all.

So |A_0| ≤ ℵ_{U′(l)+1} + |Z|·ℵ_l. (The term ℵ_{s_0+1} + ℵ_l is absorbed. If l ≤ s_0, U′(l) = s_0. If l > s_0
and l ∉ Z, then st(l) < l gives U(l) ≥ l. If l ∈ Z, then |Z|·ℵ_l ≥ ℵ_l. R11.)

*Aligned windowed blocks* (b ∉ Z, st(b) ≥ l): exactly as in the proof of Theorem 12.10 (Lemma 12.8). At positions
ζ ≥ h′_v(b) both values are d-colours and differ. At positions h′_u(b) ≤ ζ < h′_v(b) one value is even and the other
odd. At positions ζ < h′_u(b) the ζ-th elements coincide, with the same code r, and the values agree iff π_b(r) ∈ A.

*Full blocks b ∈ Z with b ≥ l.* Since ρ(u, v) < ω_l ≤ ω_b, u <_b v. By Lemma 5.1(ii), pred_b(u) = pred_b(v) ∩ u, and
u ∈ pred_b(v). So s_u := ht_b(u) < s_v := ht_b(v). For ζ < s_u the ζ-th elements of pred_b(u) and pred_b(v)
coincide, and the s_u-th element of pred_b(v) is u. Now go through the positions.
- ζ ≥ s_v: both values are d-colours; {u, v} ∈ H′_b (l ≤ b) and both heights are ≤ ζ, so they differ.
- s_u ≤ ζ < s_v: even against odd.
- ζ < s_u, with ξ the common ζ-th element and ξ ∉ Inc: ρ̄(ξ, u) > ρ̄(u, v), so ρ̄(ξ, u) = ρ̄(ξ, v) =: r by (2.5), and
  the values agree iff π_b(r) ∈ A.
- ζ < s_u with ξ ∈ Inc: in A_0.

*The copy map.* On A ∖ A_0 put f(b, ζ) = π_b(ρ̄(ξ, u)), with ξ the ζ-th element of X_b(u). By the two cases above,
f(b, ζ) ∈ A, and it lies in a strictly earlier block. f is injective: within a block because ζ ↦ ξ is injective,
ρ̄(·, u) is injective ((2.4)) and π_b is injective; across blocks by (D1).

Lemma 12.3 gives |A| ≤ ℵ0·|A_0|. This is < η because η is a limit cardinal and U′(l), |Z|, l < η (D2, D3). So Φ(u) and
Φ(v) differ on η coordinates; in particular Φ(u) ≠ Φ(v). ∎

**Lemma 14.3 (hybrid designs exist). PROVED.** Let η ∈ F and let s_0 < η satisfy s_0 ≥ cf η, with no weakly
inaccessible in (s_0, η). Then there is a hybrid design for η with base s_0 and |Z| ≤ cf η. If cf η = ω, Z = ∅ (the
window design of 13.8(c)).

*Proof.* The case cf η = ω is 13.8(c). Let θ = cf η > ω.

*The club.* F ∩ η is club in η. It is closed by continuity of the ℵ-function. It is unbounded: for α < η the
sequence α_0 = α, α_{n+1} = ℵ_{α_n} stays below η (η = ℵ_η is a limit cardinal), its supremum is < η (cf η > ω), and
that supremum is a fixed point. Fix c: θ → F ∩ (s_0, η) strictly increasing, continuous and cofinal. Put
Z := {c_ν : ν < θ a nonzero limit}, so |Z| ≤ θ (c_0 ∈ I_{−1} is windowed; R11).

*Intervals.* Put I_{−1} := (s_0, c_0] and I_ν := (c_ν, c_{ν+1}] for ν < θ. Write I_ν = (a_ν, y_ν], so a_{−1} = s_0,
y_{−1} = c_0, a_ν = c_ν and y_ν = c_{ν+1}. Then y_ν ∈ F and a_ν ∈ {s_0} ∪ F. By continuity and cofinality of c,
B = I_{−1} ⊔ ⊔_{ν<θ} I_ν ⊔ Z, and the half-open intervals [a_ν, y_ν) (ν ≥ −1) partition [s_0, η).

*Window starts* (all b ∈ B ∖ Z). Fix ν ≥ −1.
- Fixed points in I_ν: the Claim of 13.8(c), for (a_ν, y_ν] (y_ν ∈ F, and there is no weakly inaccessible in
  (a_ν, y_ν]), gives st on F ∩ I_ν with a_ν ≤ st(x) < x and N_ν(j) := |{x ∈ F ∩ I_ν : st(x) ≤ j < x}| ≤ |j| + ℵ0
  for j ∈ [a_ν, y_ν).
- Other blocks b ∈ I_ν: exactly as in 13.8(c). x⁻(b) := max(F ∩ (s_0, b)) if this set is nonempty, and s_0
  otherwise. For ν ≥ 0, a_ν ∈ F ∩ (s_0, b), so x⁻(b) ≥ a_ν. Let σ_0 = x⁻(b) and σ_{m+1} = ω_{σ_m+1}. Then sup_m σ_m is
  the least fixed point above x⁻(b), so it is ≤ y_ν. Put st(e + 1) = e, and st(k) = σ_m for a limit k ∈ (σ_m, σ_{m+1}].

So a_ν ≤ st(b) < b for every b ∈ I_ν.

*(D1).* For a non-fixed limit k let t(k) be the least j ≥ st(k) with |k| ≤ ℵ_j; then t(k) < k (Lemma 12.9). For a
windowed fixed point x put t(x) = st(x). Write P_{s_0} := P_pre. The demands on P_j (s_0 ≤ j < η) are:
- (i) from b = j + 1: the codes [ω_j, ω_{j+1});
- (ii) from the non-fixed limits k with t(k) ≤ j < k, as in Lemma 12.9: at most ℵ_{j+1} of them (k < ω_{j+1});
- (iii) from the windowed fixed points x with st(x) ≤ j < x: the codes [ω_j, ω_{j+1}) if j > st(x), and
  [ω_{st(x)}, ω_{st(x)+1}) if j = st(x). Let ν be such that j ∈ [a_ν, y_ν). A fixed point x ∈ I_{ν′} with ν′ < ν has
  x ≤ y_{ν′} ≤ a_ν ≤ j. One with ν′ > ν has st(x) ≥ a_{ν′} ≥ y_ν > j. So only x ∈ I_ν count, and there are
  ≤ |j| + ℵ0 of them;
- (iv) from the full blocks z ∈ Z with j < z: the codes [ω_j, ω_{j+1}) if j > s_0, and [0, ω_{s_0+1}) if j = s_0.
  There are ≤ θ of them.

Since θ ≤ s_0 ≤ j, there are ≤ ℵ_{j+1} demands, each of size ≤ ℵ_{j+1}. Split P_j into ℵ_{j+1} disjoint pieces of size
ℵ_{j+1} and give each demand its own piece. For z ∈ Z, ω_z = [0, ω_{s_0+1}) ⊔ ⊔_{s_0<j<z} [ω_j, ω_{j+1}), because z is
a limit and the ℵ-function is continuous. So every code of z is covered once, in a block P_j with j < z. The windowed
blocks are covered as in 13.8(c).

*(D2).* Let l ∈ (s_0, η) be a successor. Then l ∉ Z, so l ∈ I_ν for one ν ≥ −1. Let b ∈ B ∖ Z with st(b) < l.
Then b ∈ I_{ν′} for some ν′. If ν′ > ν, then st(b) ≥ a_{ν′} ≥ y_ν ≥ l, which is impossible. So ν′ ≤ ν and
b ≤ y_ν. Hence **U(l) ≤ y_ν < η**.

*(D3).* |Z| ≤ θ < η. ∎

**Corollary 14.3′ (Theorem B at every singular fixed point that is not a limit of weakly inaccessibles). PROVED
modulo LIT-ρ.** If η ∈ F is singular and not a limit of weakly inaccessibles and □_η holds (a regular η has no hybrid
design, since s_0 ≥ cf η is impossible; R11), then with the design of 14.3 every H on η⁺
satisfying (A′) maps into N_η with agreement < η. For l ∈ I_ν the bound is ℵ_{c_{ν+1}+1}.

Two remarks on the limits of this kind of design.
- *13.8(a) in the hybrid setting. PROVED.* Every limit ordinal b ∈ B that is a closure point of U (U(l) < b for all
  successors l ∈ (s_0, b)) lies in Z. Otherwise l := st(b) + 1 ∈ (s_0, b) gives U(l) ≥ b. At cf η > ω the closure
  points of U form a club in η (iterate α_{n+1} = max(α_n, U(α_n)) + 2 as in 13.8(a); the max is needed because Definition 14.1 allows successors
  in Z, where U(l) ≥ l can fail; R11), so Z contains all limit ordinals of a club; in particular
  |Z| ≥ θ. 14.3 puts into Z exactly the limit points of one club.
- *13.8(b) in the hybrid setting. PROVED.* Lemma 13.8(b) holds for hybrid designs, with the same proof, using π_b(0)
  in place of π_b(ω_{st(b)}) for b ∈ Z: full blocks also need copy targets. So a limit of weakly inaccessibles has
  no hybrid design either, not even with fibres ≤ μ < κ.

**14.4 Setting.** V ⊨ ZFC + GCH with □_μ for every singular μ and a fixed well-order of H(Θ)^V (e.g. V = L). Let
η ∈ F with θ := cf η > ω, and s_0 ∈ [θ, η) such that (s_0, η) contains no weakly inaccessible. Fix the design of 14.3,
with its club c and Z. **R** is Definition 13.14 started at j_0 = s_0 + 1, with segments S_k (k < k_η) and
φ_{k_η} = η. J := (s_0, η) = B, and H := H^{(J,η)} as in 13.0 and 13.16 (this graph does not depend on the design).

**Theorem 14.4 (Theorem D and ¬(K) at fixed points of uncountable cofinality). PROVED modulo LIT-ρ, LIT-LHR**
(label layer: also Corollary 1.3 / [E, 8.2]). In V[K]: GCH, χ(N_η) = η⁺, (K) fails at η, and Row wins the label
layer of 𝔊_η. This holds at every singular fixed point of uncountable cofinality that is not a limit of weakly
inaccessibles, for example the ω_1-st fixed point and the ω_1-st limit of fixed points.

*Proof.* This is Theorem 13.17's proof, with 13.8(c)'s design replaced by 14.3's. Below, every ingredient of
13.16–13.17 is listed, together with what it uses of the design or of cf η.
1. *The model ((N0)).* Lemma 13.15 needs (Sing) at the limit stages k ≤ k_η. For k < k_η, φ_k ∈ (s_0, η) is a
   singular fixed point, since there is no weakly inaccessible in (s_0, η). φ_{k_η} = η is singular. 13.15's limit step
   is Lemma 11.3's, which has no cofinality restriction. At k = k_η: 2^η = η^{cf η}, and the θ-sequences lie in
   V^{R_{k′}} for any k′ with ℵ_{j_{k′}} ≥ θ, where there are η⁺ of them. The small parts (13.1(d), 13.13) and
   LIT-LHR do not involve cf η or the design.
2. *(A′).* For windowed blocks, Lemma 13.2's proof applies verbatim (it uses only st(b) < b). Let z ∈ Z and let
   {u, v} be an edge aligned at z, i.e. lev(u, v) ≤ z. Since z ≥ j_0, lev*(u, v) ≤ z, so {ht_z(u), ht_z(v)} ∈ G^{(z)}.
   So w ↦ ht_z(w) = h′_w(z) maps H′_z↾{w : h′_w(z) ≤ ζ} homomorphically into G^{(z)}↾(ζ + 1). That graph is
   countably chromatic by LIT-LHR at ω_{z+1} (z ∈ J is a coordinate, a singleton segment), and the colouring stays
   proper in V[K][G].
3. *Rows.* Theorem 14.2 with the design of 14.3 gives Φ: H → N_η with agreement < η.
4. *SCP (Lemma 13.16).* Only (N5) uses the design. Replace it by the following. Put the design into M_0. For n ∈ J,
   S_n := {x ∈ F ∖ Z : st(x) ≤ n < x} has size ≤ |n| + ℵ0 by item (iii) of 14.3's (D1) count. S_n ∈ M_{ω_n} and
   ω_{n+1} ⊆ M_{ω_n}, so S_n ⊆ M_{ω_n}. Likewise {x ∈ F ∖ Z : st(x) = s_0} ⊆ M_0. Also Z ∈ M_0 and
   |Z| ≤ θ ≤ s_0 < ℵ_{j_0}, with ω_{j_0} ⊆ M_0, so Z ⊆ M_0. So every x ∈ F ∩ J lies in M_ν for some ν < x
   (ν = ω_{st(x)}, or ν = 0), and (N5)'s conclusion holds. The other items (N0)–(N4), (N6), (N7) mention neither the
   design nor cf η:
   - the fusion has length η, and each coordinate i is finished at stage ω_i < η;
   - at a limit stage λ of the fusion, of any cofinality, the canonical rule is applied only at the coordinates with
     ω_i ≥ λ (at λ = ω_i it finishes coordinate i), and their tops stay below the regular ω_{i+1};
   - Lemma 13.12 is stated for any length, here k_η.
5. *Raise (Lemma 13.11).* Positions: pos(i) = ω·Γ(0, i) for non-fixed i; pos(x) = ω·Γ(1, ι(x)) for x ∈ F ∖ Z, with
   ι as in 13.11 (e_a injects {x ∈ F ∖ Z : st(x) = a} into |a| + ℵ0, by item (iii) of the count); and
   pos(c_ν) = ω·Γ(2, ν) for c_ν ∈ Z. Then pos(c_ν) + 2 < θ < c_ν = ω_{c_ν}, and pos is injective.
6. *Staircase, diagonal ladder, Theorem 6.6.* The list in 13.17's proof holds at every n ∈ J. It mentions cf η only
   through "the ladders of the staircase and the diagonal ladder have order type ≤ η", which a □_η-sequence allows.
   Then the top of the diagonal ladder has cofinality θ. This is the situation of §6 at ℵ_{ω_1} (cofinality ω_1) and
   of Theorem 10.5 at non-fixed points of every cofinality.
7. Transfer, GCH, □_η, ¬(K) (Theorem 1.1: η is a singular strong limit) and the label layer (Corollary 1.3): as in
   Theorem 13.4. ∎

Together with Theorem 13.4 (fixed points that are not limits of fixed points) and Theorem 13.17 (cofinality ω):
**Theorem D, ¬(K) and the label layer hold, in a GCH extension of L, at every singular fixed point of the ℵ-function that
is not a limit of weakly inaccessibles.** With §10 (non-fixed points), the same holds at **every singular cardinal that
is not a limit of weakly inaccessibles.**

**Lemma 14.5 (strategic closure keeps chromatic numbers). PROVED.** Let λ be an infinite cardinal and P a
λ-strategically closed forcing (the convention of [F]: II has a winning strategy in the game of length λ, playing at
even stages), such that P↾p is λ-strategically closed for every p. (This holds for every forcing used here: the
strategies of [F, Lemma 6.1] (end-extend, canonical limits) can be started at any condition, and products and
iterations are played coordinatewise with names.) Let G ∈ V be a graph on a set X with |X| ≤ λ, and κ a cardinal. If some condition forces χ(Ǧ) ≤ κ,
then χ(G) ≤ κ in V.

*Proof.* Let p ⊩ "ċ: X → κ is a proper colouring of Ǧ". Enumerate X as {x_α : α < λ} (repetitions allowed), and let
β ↦ α(β) be a bijection from the odd ordinals below λ onto λ. In V, play the game in P↾p: II follows the strategy,
and at each odd stage β, player I plays an extension of the previous condition that decides ċ(x_{α(β)}), say as
c(x_{α(β)}). Since II wins, the play lasts λ moves, and c ∈ V is defined on all of X. Let x, y ∈ X be adjacent, with
values decided at stages β < β′. Then p_{β′} ≤ p_β forces ċ(x) = c(x) and ċ(y) = c(y), and p_{β′} ≤ p forces that ċ
is proper. So c(x) ≠ c(y). ∎

*Use.* A λ-strategically closed forcing with λ = η⁺ adds no function η → ω, so N_η (on ω^η, of size η⁺ under GCH) is
the same graph after it. By Lemma 14.5, χ(N_η) > η survives it.
This replaces 13.5's "no sequences of length ≤ η⁺" (ω_{η+2}-strategic closure) by ω_{η+1}-strategic closure, which is what
the singleton segment {η} of Definition 13.14 leaves.

**Corollary 14.6 (one model, full support; = 13.18 under (Sing)). PROVED modulo LIT-ρ, LIT-LHR** (label layer: also
Corollary 1.3 / [E, 8.2]). Let V be as in 14.4 (e.g. V = L), and let k* be an ordinal such that φ_k is singular for
every limit k ≤ k* (e.g. k* below the least inaccessible, or any k* if there is none). Let K be generic for the
iteration R_{k*} of Definition 13.14 started at j_0 = 1 (full support). In V[K] (cardinals, cofinalities and GCH of V),
every singular cardinal η < j_{k*} satisfies: (K) fails at η, χ(N_η) = η⁺, and Row wins the label layer of 𝔊_η.

*Proof.* Lemma 13.15 holds for R_{k*} (its (Sing) is the hypothesis). Under (Sing) there is no weakly inaccessible
below j_{k*}: it would be a fixed point, hence some φ_λ (λ ≤ k* a limit; the segments that are not singletons contain
no fixed point). So no η < j_{k*} is a limit of weakly inaccessibles.

*Non-fixed η = ℵ_δ.* Let k be least with δ < j_{k+1}. Then k is not a limit: if it were, j_{k+1} = φ_k + 1, and
minimality gives δ ≥ φ_k, so δ = φ_k, a fixed point. So S_k = [j_k, ω_{j_k}] is an ordinary segment with
j_k < δ < j_{k+1}. Theorem 11.4's proof then applies verbatim, with Lemma 13.15 (i) and (iii) in place of Lemma 11.3
(11.4 uses only (i) and (iii), and Lemma 10.1 inside S_k).

*Fixed η.* η = φ_{k′} for a limit k′ < k* (for k′ = k*, j_{k*} = φ_{k*}). Choose k and s_0:
- (A) If η is not a limit of fixed points, then k′ = k + ω with k = 0 or a limit. Put s_0 = φ_k, or s_0 = 0 if k = 0.
- (B) If η is a limit of fixed points, choose a limit k < k′ with φ_k ≥ cf η; put s_0 = φ_k.

Let V′ = V if k = 0, and V′ = V[K_{<k+1}] otherwise. V′ satisfies GCH and has □_μ for singular μ (13.15(i); □
survives because cardinals are preserved). Factor the full-support iteration: K_{[k+1,k′)} is generic over V′ for the
full-support iteration of the same iterands, computed in V′ (for k = 0 take K_{<k′}). After the singleton {φ_k},
j_{k+1} = φ_k + 1, so this is Definition 13.14 started at j_0 = s_0 + 1, with last limit stage at η.
- In case (A) there is no limit stage below the ω-th, so it is Definition 11.2 started at j_0 = s_0 + 1 with ω
  segments: the R of 13.0, with s_0 = sup(F ∩ η). Theorem 13.4 over V′.
- In case (B) with cf η = ω, it is 13.16's R: Theorem 13.17 over V′.
- In case (B) with cf η > ω, it is 14.4's R (s_0 ≥ cf η): Theorem 14.4 over V′.

So χ(N_η) > η in V[K_{<k′}]. The rest, R_{k*}/R_{k′}, is ω_{j_{k′}+1}-strategically closed in V[K_{<k′}] (13.15(iii)),
and j_{k′} = φ_{k′} = η. So by Lemma 14.5, χ(N_η) > η in V[K]. Then χ(N_η) ≤ 2^η = η⁺ (GCH), Theorem 1.1 gives
¬(K), and □_η (preserved) gives CI_η and the label layer (Corollary 1.3). ∎

**Lemma 14.7 (Definition 13.14 with Easton supports). PROVED modulo the standard facts on Easton-support iterations
cited in Lemma 11.5** (strategic closure; factorisation R^E ≅ R^E_{k′} * tail). Let R^E_{k*} be the iteration of
Definition 13.14 started at j_0 = 1, with direct limits at the limit stages k for which φ_k is inaccessible, and
inverse limits at all other limit stages. Let V ⊨ GCH. Then for every k ≤ k*:
- (i) V^{R^E_k} has the cardinals and cofinalities of V and satisfies GCH;
- (ii″) R^E_k has a dense subset of size ≤ e_k ≤ ℵ_{j_k+1}, with e_k := ℵ_{j_k} if k = 0 or k = k₀ + 1 with k₀ not a
  limit, e_k := φ_{k₀}⁺⁺ = ℵ_{j_k+1} if k = k₀ + 1 with k₀ a limit, e_k := φ_k⁺ if k is a limit with φ_k singular, and
  e_k := φ_k if φ_k is inaccessible;
- (iii) in V^{R^E_k}, the remainder R^E_{k*}/R^E_k is ω_{j_k+1}-strategically closed.

In particular e_{k₁} < φ_k whenever k₁ < k and k is a limit.

*Proof.* (i), (ii″) and (iii) are proved by simultaneous induction on k; (iii) at k uses (ii″) at k through
"e_k < k₂" (R11). (iii) is Lemma 11.5's proof. Every iterand at a stage ≥ k is forced to be ω_{j_k+1}-strategically closed:
the segment products by Lemma 10.1(a), and the singletons Q_{φ_k} by [F, Lemma 6.1], since Q_i is
ω_{i+1}-strategically closed. Every direct-limit stage k₂ > k has k₂ = φ_{k₂} inaccessible and regular in V^{R^E_k},
because e_k < k₂. So at a limit step of the play, the union of fewer than ω_{j_k+1} supports is bounded below k₂.
(i) and (ii″) are proved by induction on k.
- *k + 1, k not a limit.* This is Lemma 11.3's successor step over V^{R^E_k} (GCH by (i)). Lemma 10.1 with
  j_0 := j_k gives (i). The product over S_k has size ≤ ℵ_{j_{k+1}}, and R^E_k is e_k⁺-c.c. with
  e_k ≤ ℵ_{j_k+1} < ℵ_{j_{k+1}}, which is regular. So there are ≤ ℵ_{j_{k+1}}^{e_k} = ℵ_{j_{k+1}} nice names.
- *k + 1, k a limit, x = φ_k.* In V^{R^E_k} (GCH), Q_x is ω_{x+1}-strategically closed and has size x⁺ (conditions
  are coded by pairs (γ, A) with γ < x⁺ and A ⊆ x). So it preserves the cardinals ≤ x⁺ and the values 2^μ (μ ≤ x).
  It is x⁺⁺-c.c., so it preserves the cardinals and cofinalities ≥ x⁺⁺. 2^{x⁺} = x⁺⁺ by counting nice names, and above
  that, nice names again. So (i) holds at k + 1. R^E_k is e_k⁺-c.c. with e_k ≤ x⁺, so there are
  ≤ (x⁺)^{x⁺} = x⁺⁺ nice names for conditions of Q_x: e_{k+1} ≤ x⁺⁺.
  (13.13's sharper bound x⁺ is not needed here. It is needed only for the small parts of a capture, and the captures
  in 14.9 run over V′, where 13.15 applies.)
- *Limit k, φ_k singular (inverse limit).* This is Lemma 11.3's limit step. (ii″): a condition can be taken to be a sequence of nice
  names p(k₁) ∈ N_{k₁} (k₁ < k), N_{k₁} the nice names for conditions of Ṡ_{k₁}, with |N_{k₁}| ≤ e_{k₁+1} < φ_k (R9's
  point, R11). So ≤ ∏_{k₁<k} |N_{k₁}| ≤ φ_k^{|k|} ≤ φ_k⁺ (GCH, |k| ≤ φ_k; supports bounded below earlier direct-limit stages only make the count smaller). (i): 11.3's
  argument, which uses (i) and (iii) below k and e_{k₁} < φ_k.
- *Limit k, φ_k = k inaccessible (direct limit).* This is Lemma 11.5's inaccessible step: e_k ≤ φ_k, φ_k stays
  regular, and the cardinals, cofinalities and GCH are preserved. ∎

**Corollary 14.8 (one model in L). PROVED modulo LIT-ρ, LIT-LHR and the Easton facts of 11.5** (label layer: also
Corollary 1.3 / [E, 8.2]). Let V = L (or V as in 14.4), k* any ordinal, and K generic for R^E_{k*}. In V[K]
(cardinals, cofinalities and GCH of V), every singular cardinal η < j_{k*} that is **not a limit of weakly
inaccessibles** satisfies: (K) fails at η, χ(N_η) = η⁺, and Row wins the label layer of 𝔊_η.

*Proof.* As Corollary 14.6, with Lemma 14.7 in place of Lemma 13.15 for the whole iteration.
- *Non-fixed η:* Theorem 11.4's argument uses only (i) and (iii).
- *Fixed η = φ_{k′}:* choose k as in 14.6, and in addition with φ_k ≥ sup(W ∩ η), where W is the set of weakly
  inaccessibles. This is possible: in case (A), φ_k = sup(F ∩ η) ≥ sup(W ∩ η) since W ⊆ F; in case (B), the φ_λ are
  cofinal in η and sup(W ∩ η) < η.
- By the factorisation R^E ≅ R^E_{k+1} * tail (11.5), K_{[k+1,k′)} is generic over V′ = V[K_{<k+1}] for the tail
  restricted to [k + 1, k′). That tail has no direct-limit stage: for limit k₂ ∈ (k, k′], φ_{k₂} ∈ (s_0, η] is
  singular. So it is the full-support iteration of 14.6 over V′, where Lemma 13.15 holds (V′ ⊨ GCH by 14.7(i)).
- The remainder after k′ is ω_{η+1}-strategically closed by 14.7(iii), and Lemma 14.5 finishes as in 14.6. ∎

**Corollary 14.9 (the model for L⁻). PROVED modulo the same.** Let κ be the least inaccessible of L, and K generic
over L for R^E_κ. This is Definition 13.14 from j_0 = 1 of length κ: full support below κ and a direct limit at κ.
Then κ is inaccessible in L[K], and V_κ^{L[K]} is a model of ZFC + GCH in which **every singular cardinal η
satisfies ¬(K), χ(N_η) = η⁺, and Row wins the label layer of 𝔊_η.**

*Proof.* Corollary 14.8 with k* = κ (j_κ = φ_κ = κ, and no weakly inaccessible lies below κ) gives the conclusions
in L[K] for every singular η < κ. κ stays inaccessible (14.7(i)). All objects involved (N_η, its colourings with ≤ η
colours, □_η, the game 𝔊_η and its strategies) have rank < κ. So the statements are absolute between L[K] and
V_κ^{L[K]}, and the singular cardinals of V_κ^{L[K]} are those of L[K] below κ. ∎

So **Corollary 13.18 is PROVED**, in three forms:
- 14.6: full support, under (Sing);
- 14.8: Easton supports, in L, at every singular that is not a limit of weakly inaccessibles;
- 14.9: the L⁻ form, every singular cardinal of V_κ^{L[K]}.

The two slips R10 listed are dealt with as follows:
- Lemma 13.15 with Easton supports is Lemma 14.7. Only (i), (iii) and the crude bound (ii″) are needed below the base
  of a capture.
- The rerun of 11.4's factor argument is the non-fixed case of 14.6: singleton segments are never the segment of a
  non-fixed δ.

**14.10 Obstructions (the other half of the question).** There is no ZFC or GCH obstruction at singular fixed points
of uncountable cofinality that are not limits of weakly inaccessibles. Theorem 14.4, and Corollary 14.8 for all of
them below any bound, give GCH models with ¬(K), Theorem D and the label layer there. (14.9: every singular cardinal
of V_κ^{L[K]}.) What is obstructed is narrower.
- *Window-only designs* at cf η > ω (13.8(a), Remark 14.0). Full blocks remove this obstruction.
- *Every window or hybrid design* at a limit of weakly inaccessibles. More generally, any design that gives each limit
  block in (s_0, κ) a nonempty copy domain mapped into earlier blocks with ≤ μ-fold overlap (μ < κ)
  (13.8(b), which holds for hybrid designs as well, see the remark after 14.3′). This remains the one open case of
  the label side, for example the least limit of inaccessibles (of cofinality ω). Whether ¬(K) and Theorem D can hold at a singular limit of
  inaccessibles is open. HOPE neither way. It is outside L⁻.

## 15. The 𝔖^{0,T} layer at fixed points of uncountable cofinality (phase 5)

*Written 1 Jan 2027 from 15:50 CET (times from `date`). Task (coordinator): run GUESS Theorem 8.6 / FREE Theorem F.4
(the 𝔖^{0,T} layer, υ ≡ 0) on the hybrid rows of §14 at singular fixed points of uncountable cofinality. The free
coordinate π_m comes from R^η, and the late θ* from GUESS Cor 8.17B. Say what the full blocks change in the chain of
length ω_{m+1} and in the chromatic choice. Reused, not repeated:*
- *[FR] = p1175free/FREE.md (F.0–F.4, §§5.1–5.6, F.6, F.8);*
- *[FR2] = p1175free/FREE2.md §D (D.1–D.5, the cofinality-ω case);*
- *[G8] = p1175guess/GUESS.md (8.6–8.8, 8.9, 8.17, 8.17A, 8.17B);*
- *[TOWER] = p1175glob/TOWER.md (§12, §14).*

**Answer.**
- F.4 holds at these η (Theorem 15.2), also with the late free value (Corollary 15.3). It holds in 14.4's model, in
  the one models of 14.6, 14.8 and 14.9, and in 𝔻4 (Corollary 15.4). With [FR] and [FR2], Opponent has no winning
  strategy in 𝔖^{0,T}_η at **every singular η** of V_κ^{L[K]} (14.9) and of 𝔻4 over L⁻ (15.4(d)). With R^ν in the
  X-slot of every singular ν of 𝔻4, Row's fixed moves win 𝔖^{0,T}_η in W_η[X_{η⁺}] and W_η⁺ at every singular η
  (15.4(c′), extending [FR2] X.1–X.2).
- Referee R12 (§9): no failing step; its fixes are applied.
- **The full blocks change nothing in the chain of length ω_{m+1} or in the chromatic choice.** Both are statements
  about P × R, the graph H = H^{(J,η)}, the C⃗^{(i)} and the SCP, and H does not depend on the design (14.4 Setting).
- The design enters only through the arms' windows. There the full blocks add one term, at most |Z|·ℵ_m ≤ θ·ℵ_m. This
  is ℵ_m because every free level m ∈ J* is above s_0 ≥ θ (Lemma 15.1). Remark 15.6 goes through every step.
- *(SL^T)* ([TOWER] Remark 14.5, relayed by the coordinator at about 15:58):
  - The argument uses level-exact windows only on the arms of the star, never (SL^T) for all targeted pairs.
  - On the arms, level-exact windows hold for the (A″)-rows of [FR2] D.1.
  - [TOWER] 14.5(2)'s uncontrolled block P_l arises for rows whose d^b_ζ colour only the aligned edges H′_b.
  - With targets restricted to the free edges of the J*-levels, even (SL^T) holds (Remark 15.5).

**15.0 Setting.**
- η ∈ F is singular, θ = cf η > ω, and s_0 ∈ [θ, η) with no weakly inaccessible in (s_0, η). λ = η⁺.
- J = B = (s_0, η), j_0 = s_0 + 1, lev* = max(j_0, lev), and H = H^{(J,η)} as in 14.4.
- J* := {n + 1 : n ∈ J}. Every m ∈ J* is a successor ordinal ≥ s_0 + 2. Hence:
  - m ∉ Z and m ∉ F;
  - st(m) = m − 1 in 14.3;
  - θ ≤ s_0 < ℵ_m.

  J* is cofinal in η. n_0(κ) is the least n ∈ J with κ < ω_n; it is j_0 or a successor ([FR] F.0).
- The design is 14.3's:
  - the club c: θ → F ∩ (s_0, η), and Z = {c_ν : ν < θ a nonzero limit};
  - the intervals I_ν = (a_ν, y_ν] (ν ≥ −1), st, and the π_b.

  Mis(l) := {b ∈ B ∖ Z : b ≥ l, st(b) < l}, as in [FR2] D.0.
- The ground W is one of the following.
  - (i) 14.4's V[K], with V as in the 14.4 Setting.
  - (ii) W = V[K_{<k′}] in 14.6 or 14.8 at η = φ_{k′} (their case (B) with cf η > ω). This is (i) over V′.
  - (iii) 𝔻4's W_η over L⁻, as in [TOWER] Cor 12.7: W_η = V[G], with G generic for the level iteration on J.
- In each case W ⊨ GCH, and W is a good ground for J in the sense of [FR] F.0. As in [FR2] D.0, the base condition
  |δ| ≤ ℵ_{j_0} is dropped.
  - (G1) is LIT-LHR in W.
  - (G2) is the SCP, with (a)–(e) of 6.2 for every n ∈ J and name-valued tops at fixed-point coordinates. In (i) and
    (ii) this is 14.4 item 4 (13.16, with (N5) for the hybrid design). In (iii) it is [TOWER] Theorem 12.3 with this s_0.
- P = P^η is computed in W. R = R^η has coordinates m ∈ J*. c^{(m)}_ζ and E^m are as in [FR] F.0.

**Lemma 15.1 (free data in hybrid rows; [FR2] D.3 for 14.3's design). PROVED modulo LIT-ρ, LIT-LHR, [E, Lemma 8.2]
and [FR2] Lemma D.2.** In W[G_P × G_R], let Φ^π be Theorem 14.2's rows for 14.3's design, with these colourings:
- for windowed b ∈ B ∖ Z: d^b_ζ is a proper ω-colouring of H″_b↾{w : h′_w(b) ≤ ζ}, where
  H″_b := {{u, v} ∈ H : lev*(u, v) ≤ b} ([FR2] D.1);
- for z ∈ Z: d^z_ζ is as in 14.2. Here H″_z = H′_z, since z > j_0 is a limit, so lev* ≤ z iff lev ≤ z;
- at each m ∈ J*: R_m(v)(ζ) := 2·⟨d^m_ζ(v), E^m_v(ζ)⟩ for h′_v(m) ≤ ζ < ω_{m+1}.

Then:
- (a) every H-edge {u, v} of level l has Φ^π(u) ≠ Φ^π(v) and |agree| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η.
- (b) Let m ∈ J*, l = m + 1, and let x < α be an H-edge of level l. Put
  S_{xα} := {ζ < ω_{m+1} : ζ ≥ max(h′_x(m), h′_α(m)), R_m(x)(ζ) = R_m(α)(ζ)}, and suppose |S_{xα}| ≤ ℵ_m.
  - This holds, for example, when {π_m(x), π_m(α)} ∈ G^{(m)}, because then S_{xα} ⊆ max(π_m(x), π_m(α)) + 1.
  - Then |agree(Φ^π(x), Φ^π(α))| ≤ ℵ_m and |J_{xα}| ≤ ℵ_m.

*Proof.*
- *The colourings exist.* For windowed b, [FR2] D.1's proof uses only st(b) < b.
  - pred_b(w) = pred_{st(b)}(w) ⊔ X_b(w). So h′_w(b) ≤ ζ gives ht_b(w) ≤ ht_{st(b)}(w) ⊕ h′_w(b) < ω_{st(b)+1} ⊕ (ζ + 1)
    =: g_b(ζ) < ω_{b+1}. (⊕ is the natural sum; ht_{st(b)}(w) < ω_{st(b)+1} by Lemma 5.1(i), or LIT-ρ (a) at fixed
    points.)
  - An H-edge {u, v} with lev*(u, v) ≤ b has {ht_b(u), ht_b(v)} ∈ G^{(b)}, by the definition of H. So w ↦ ht_b(w) is a
    homomorphism of H″_b↾{h′ ≤ ζ} into G^{(b)}↾g_b(ζ). That graph is countably chromatic by LIT-LHR in W.
  - For z ∈ Z this is 14.4 item 2.
  - All these colourings lie in W[G_P].
- *(a)* This is Theorem 14.2's proof verbatim. H″_b ⊇ H′_b. The E-data only replace a d-value by a pair with the same
  first coordinate. So every position where 14.2's proof finds different values still has different values, and the
  copy clauses are unchanged.
- *(b)* Write κ = ℵ_m and A = agree(Φ^π(x), Φ^π(α)). Since ρ(x, α), ρ̄(x, α) < ω_l, LIT-ρ (a) gives that
  D_x := {ξ < x : ρ(ξ, x) ≤ ρ(x, α)} and Inc := {ξ < x : ρ̄(ξ, x) ≤ ρ̄(x, α)} have size ≤ κ.
  - *(α) |Mis(l)| ≤ κ.* l ∉ Z, so l ∈ I_ν for exactly one ν ≥ −1. Let b ∈ Mis(l), with b ∈ I_{ν′}.
    - ν′ > ν is impossible: then st(b) ≥ a_{ν′} ≥ y_ν ≥ l.
    - ν′ < ν is impossible: then b ≤ y_{ν′} ≤ a_ν < l.

    So Mis(l) ⊆ I_ν. There 14.3's design is 13.8(c)'s on (a_ν, y_ν], and [FR2] D.3's count for its design (ii)
    applies:
    - b = l itself (st(l) = m);
    - non-fixed limits k ≥ l with st(k) = σ_i < l. F ∩ [l, k) = ∅, since otherwise x⁻(k) ≥ l and st(k) ≥ l. So k and l
      lie in the same gap chain, with l, k ∈ (σ_i, σ_{i+1}], and there are ≤ |σ_{i+1}| = ℵ_{σ_i+1} of them. σ_i is
      s_0 or a limit ordinal with σ_i ≤ m, and m ≥ s_0 + 2 is a successor, so σ_i + 1 ≤ m;
    - windowed fixed points x′ ∈ F ∩ I_ν with st(x′) ≤ m < x′: at most N_ν(m) ≤ |m| + ℵ0 (the Claim; m ∈ [a_ν, y_ν)).
  - *(β) The uncontrolled part.* Let A_0 be the part of A lying in one of the following.
    - P_pre and the P_b with b < m (full blocks included): total size ≤ ℵ_{s_0+1} + |m|·ℵ_m = κ, since m ≥ s_0 + 2.
    - P_m: A ∩ P_m ⊆ max(h′_x(m), h′_α(m)) ∪ S_{xα}. Between the two heights parity separates, and above both,
      agreement is the definition of S_{xα}. Size ≤ κ, since h′ < ω_{m+1}.
    - For each b ∈ Mis(l), the *exceptional positions*: the ζ < min(h′_x(b), h′_α(b)) at which the ζ-th elements of
      X_b(x) and X_b(α) differ, or coincide in some ξ ∈ Inc. LIT-ρ (b), (c) give X_b(x) Δ (X_b(α) ∩ x) ⊆ D_x, so by
      [FR2] D.2(c) and |Inc| ≤ κ there are ≤ κ of them per block.
    - For each z ∈ Z with z ≥ l, the positions ζ < ht_z(x) whose ζ-th element of pred_z(x) lies in Inc: ≤ κ per
      block.

    So |A_0| ≤ κ + κ + κ·κ + |Z|·κ = κ, because |Z| ≤ θ < ℵ_m. **This is the only place where the full blocks, or θ,
    add to A_0** (in (γ) they are handled as in 14.2).
  - *(γ) Outside A_0, every position of a block b ≥ l is either separated or a copy position.*
    - *Windowed b ≥ l, aligned or in Mis(l).* This is [FR2] D.3's bullet "Every block b ≥ l, aligned or misaligned,
      outside A_0", verbatim:
      - above both heights, d^b_ζ separates, since lev*(x, α) = l ≤ b (D.1);
      - between the heights, parity separates;
      - at the remaining positions the common element ξ is not in Inc, so ρ̄(ξ, x) = ρ̄(ξ, α) =: r by (2.5), and the
        values agree iff π_b(r) ∈ A.

      For aligned b there are no exceptional positions (12.10's case).
    - *z ∈ Z with z ≥ l.* This is 14.2's full-block bullet, verbatim. x <_z α, so pred_z(x) = pred_z(α) ∩ x
      (Lemma 5.1(ii)). So the ζ-th elements coincide for every ζ < ht_z(x), and Inc is the only source of exceptions.
      D.2 is not needed here.
    - All blocks b < l, i.e. b ≤ m, lie in A_0 by (β).
  - *(δ) Closure.* On A ∖ A_0 put f(b, ζ) := π_b(r). It lies in A and in a strictly earlier block. It is injective:
    within a block by (2.4) and the injectivity of π_b and of ζ ↦ ξ; across blocks by (D1). Lemma 12.3 gives
    |A| ≤ ℵ0·|A_0| ≤ κ.
  - *(ε) Window.* J_{xα} ⊆ (Δ′(x, ρ(x, α)) ∪ ψ_x⁻¹[A]) × A, with |Δ′(x, ρ(x, α))| ≤ |ρ(x, α)| + ℵ0 ≤ κ. This is
    [E, Lemma 8.2] for □_η, as in [FR2] D.3 and [TOWER] Cor 14.3(b). ψ_x is injective, so |J_{xα}| ≤ κ. ∎

**Theorem 15.2 (F.4 at singular fixed points of uncountable cofinality). PROVED modulo:**
- [FR] Theorem F.4's list of inputs;
- the proof of Theorem 14.4, with its modulo list (LIT-ρ, LIT-LHR, 13.11, 13.12, 13.16, 14.2, 14.3);
- in case (iii), [TOWER] Theorem 12.3, Lemma 10.1 and Lemma 2.4;
- [FR2] D.1, D.2 and D.4's proof;
- Lemma 15.1.

Let W be as in 15.0. In W[G_P × G_R], let Φ^π be Lemma 15.1's rows, z_a their H-realisation rows, and T_a the
H-neighbours of a. Then:
- (a) For every labelling c: λ → η there is α < λ with the following property. Let κ = c(α). For every m ∈ J* with
  m ≥ n_0(κ), there are ℵ_{m+1} H-neighbours x < α such that:
  - lev(x, α) = m + 1 and c(x) = κ;
  - π_m(x) = β_m, for one value β_m with {β_m, π_m(α)} ∈ G^{(m)};
  - |J_{xα}| ≤ ℵ_m.
- (b) Row wins 𝔖^{0,T}_η ([FR] Def 1.1) with the fixed moves (z_a, T_a).
- (c) Opponent has no winning strategy in 𝔖^{0,T}_η in W[G_P], nor in W.

*Proof.* This is [FR2] D.4's proof for case (ii) of D.0, with the replacements that Theorem 14.4 makes in
Theorem 13.17 (its items 1–7), and with Lemma 15.1 in place of [FR2] D.3. D.4's bullets, one by one:
- *Good ground.* 15.0.
- *Lemma F.2 at m ∈ J*.* This is D.4's amended proof: A is definable from c, k, n, m and J, and J = dom g ∈ M′_0.
  (J is not definable from η alone, since s_0 is a free choice; R12, as [FR2] §E fix 3.) It uses (a)–(e) only at
  block n = m − 1 ∈ J.
  - n may be a non-fixed point, a windowed fixed point, or a full block c_ν ∈ Z. In the last two cases
    B_n = [n, n⁺).
  - 14.4 item 4 gives (a)–(e) at every n ∈ J; in (iii), [TOWER] 12.3 does.
  - The captured coordinate m is always non-fixed.
- *F.3.* Cofinality-free: λ = η⁺, and R^η is < λ-closed and of size λ.
- *[FR] §§5.1–5.2: the chain of length ω_{m+1}, and the staircase.*
  - Lemma 8.8 is used at every level n ∈ J. For n ∈ J* it is applied to the family ⟨V^n(β)⟩_β. At every other
    level (limit levels, windowed fixed points and full-block levels z ∈ Z alike) it is applied to U_n alone.
  - Its inputs are:
    - 5.4's continuous limits below the regular ω_{n+1};
    - attach with ρ = 0;
    - a closing ladder of order type ω_{n+1} < η;
    - the walk bound of [FR] §5.1 (C).

    14.4 item 6 (= 13.17's list) states the limits and the ladder at every n ∈ J. Attach with ρ = 0 and the walk
    bound are facts about ρ of the generic □_η, valid at every level ([FR] §5.1; R12).
  - The staircase has length otp J = η. Its limit levels have every regular cofinality < η (e.g. s_0 + ω_1, or the
    c_ν with cf ν > ω); this is already so at cofinality-ω fixed points. They are handled by 6.4's limit rule, with
    ladders of order type ≤ η (14.4 item 6; R12).
  - R-parts along the staircase are unions of ≤ η conditions.
- *[FR] §5.3: chromatic choice and tasks.*
  - θ*_m (m ∈ J*) is chosen by F.3(a) and F.2, independently for each m.
  - x contains ⟨V^m, θ*_m : m ∈ J*⟩, ⟨C⃗^{(i)} : i ∈ J⟩ and X. In (i) and (ii) the design is put into M_0 inside the
    SCP's own proof, where (N5) uses it (14.4 item 4: Z ⊆ M_0); putting it into x as well is harmless (R12).
  - Tasks (2, m, k, β, ι) ∈ M′^{(m+1)}, with Remark 5.2's ι-route.
- *[FR] §5.4: the fusion.*
  - Raise is 13.11 with 14.4 item 5's positions, including pos(c_ν) = ω·Γ(2, ν) for the full blocks. In (iii) it is
    [TOWER] Cor 12.7 item 5.
  - Raise gives ρ(w, z′) = 0 and h_{z′}(i) > f(i) for all i ∈ J. That is all the capture stage uses.
  - At limit stages, of any cofinality < η, the R-parts are unions of fewer than λ conditions.
  - The diagonal ladder has order type η, and its top α has cf α = θ (14.4 item 6).
  - The top's R-part is s ∪ {(α, θ*)}, where s is a union of η conditions and α ∉ dom s.
- *[FR] §5.5: verification.*
  - Heights h_α(i) = χ(i) come from (N5): 14.4 item 4 in (i) and (ii), [TOWER] 12.3's (N5) in (iii) (R12).
  - Stable classes and edges are as in 14.4 (= 13.17).
  - The star at m ∈ J*: lev(x_ν, α) = m + 1 by 6.5(b), (d).
  - Windows: Lemma 15.1(b), since {β_m, θ*_m} ∈ G^{(m)}.
- *(b) and (c)* follow from (a) as in F.4. ∎

**Corollary 15.3 (late free value). PROVED modulo Theorem 15.2's list, [G8] Lemma 8.17, and [G8] Lemma 8.17A,
case (i).** In Theorem 15.2's proof, make [G8] 8.17B's three changes, in [FR]'s format:
- (1) X contains the tasks (2, m, k, β, ι) for every m ∈ J*, β < ω_{m+1}, k ∈ V^m(β) and ι < ω_{m+1}, not only those
  with β ∈ N(θ*_m).
- (2) θ* is removed from x and from the set-up. F.2 and F.3(a) are not used.
- (3) After the fusion, fix clubs D_m ⊆ ω_{m+1} (m ∈ J*) with ⟨D_m⟩ ∈ W.
  - They may depend on ⟨p_ν⟩, α and s, but not on anything decided only by extensions of the top.
  - Choose θ*_m ∈ D_m with V^m(θ*_m) ⊆ ⋃{V^m(β) : β ∈ N(θ*_m) ∩ θ*_m ∩ D_m}. This is Lemma 8.17 with μ = ℵ_m, using
    χ^W(G^{(m)}↾D_m) > ℵ_m from Lemma 8.17A (i).
  - Give the top the R-part s ∪ {(α, ⟨θ*_m⟩_{m∈J*})}.

Then Theorem 15.2 (a)–(c) hold, and in (a) also β_m ∈ D_m and β_m < θ*_m ∈ D_m.

*Proof.*
- *8.17A at every m ∈ J*, in W.* [G8]'s proof of case (i) uses:
  - (a)–(c) and (e) of the SCP at block n = m − 1 ∈ J;
  - |M′_ν| ≤ ℵ_m for ν < ω_m;
  - D ∈ M′_0;
  - the definability of A from c, k, n and g, with I_n = {i ∈ dom g : i > n}.

  By 15.0 these hold at every n ∈ J, fixed-point and full-block blocks included (as in the F.2 bullet of 15.2's proof).
- *Tasks.* By (1) and (2), X is definable from ⟨V^m⟩ and 10.6's data, without θ*, so X ∈ M′_0.
  - Each new task lies in M′^{(m+1)}, since its entries are < ω_{m+1}.
  - The bookkeeping makes each of them the task of a stage of B_m.
  - Remark 5.2 is unchanged: its count does not depend on which β occur.
- *A stage with task (2, m, k, β, ι).* [FR] §5.4's clause applies verbatim, for any β with k ∈ V^m(β). The largeness
  of A used only the stability of V^m(β) at t*_m, and §5.2 gives that for every β < ω_{m+1}.
- *(3) and the top.* (3) comes after the last stage, and the choice is made in W. Nothing before (3) mentions θ*.
  α ∉ dom s as before, so the top is a condition.
- *The star.*
  - Let r′ ≤ r decide ċ(α) = κ, and let m ∈ J* with m ≥ n_0(κ). Then (r′, α) witnesses κ ∈ V^m(θ*_m) ([FR] §5.5).
  - By the choice of θ*_m there is β_m ∈ N(θ*_m) ∩ θ*_m ∩ D_m with κ ∈ V^m(β_m). Take the ◁-least.
  - The tasks (2, m, κ, β_m, ι) are in X by (1). They ran at ℵ_{m+1} stages of B_m (Remark 5.2). Each gave an x_ν
    with r′ ⊩ ċ(x_ν) = κ ∧ π_m(x_ν) = β_m.
  - lev and the windows are as in 15.2. ∎

*Remark.* This proof uses nothing about the design or about cf η beyond what 15.2 uses. So the same three changes,
made in [FR]'s F.4 (non-fixed ℵ_δ) or in [FR2]'s D.4 (fixed points of cofinality ω), give 8.17B there, with 8.17A (i)
from (G2). That is the step [G8] 8.17's remarks leave as "[SKETCH] … change (1) must be made to [FREE]'s task set X
itself … Not written". PROVED by the same proof.

**Corollary 15.4 (the models). PROVED modulo Theorem 15.2's list.** (b) is also modulo Lemma 13.15(iii) / 14.7(iii).
(c) is also modulo [TOWER] Cor 5.2's strategic closure of C(η⁺) ∗ A(η⁺).
- (a) *14.4's model.* Opponent has no winning strategy in 𝔖^{0,T}_η in V[K] or in V[K][G_P] (15.2(c)). The same
  holds with 15.3's rows.
- (b) *The one models.* Let V[K] be 14.6's model (under (Sing)) or 14.8's (Easton supports, V = L), or take
  V_κ^{L[K]} of 14.9. Let η < j_{k*} be a singular fixed point of uncountable cofinality that is not a limit of weakly
  inaccessibles. Then Opponent has no winning strategy in 𝔖^{0,T}_η.

  *Proof.* Let η = φ_{k′}, with k and s_0 as in 14.6 case (B) (and 14.8). Put W := V[K_{<k′}] (case (ii) of 15.0) and
  T := R_{k*}/R_{k′} (resp. R^E), so V[K] = W[G_T].
  - T is λ-strategically closed in W, below every condition (13.15(iii), 14.7(iii), and the remark in 14.5).
  - T's first iterand is Q_η on ω_{η+1} = λ, so T may add subsets of λ. [FR2] D.5(a)'s transfer (the tail adds no
    sequences of length ≤ η⁺) and [FR] F.6's (no new subsets of λ) are therefore not available. Use [FR] F.8(b)'s
    product route instead:
    - Let G_{PR} be P × R-generic over W[G_T]. P and R are the same posets whether computed in W or in W[G_T]: their
      conditions lie in H(λ), and T adds no sequences of length < λ. By the product lemma, G_T is T-generic over
      W[G_{PR}].
    - T is λ-strategically closed in W[G_{PR}]. P × R is (η + 1)-strategically closed, so it adds no sequences of
      length < λ over W. Hence every partial play of length < λ lies in W, where II's strategy answers it.
    - By 15.2(b) the fixed moves win in W[G_{PR}]. By [FR] F.3(d) they win in W[G_{PR}][G_T] = W[G_T][G_{PR}].
    - P × R is (η + 1)-strategically closed in W[G_T], since its partial plays of length ≤ η lie in W. So
      W[G_T] ⊆ W[G_T][G_{PR}] have the same H(λ), and [FR] F.3(c) shows that Opponent has no winning strategy in
      W[G_T] = V[K].
  - For 14.9: positions and strategies of 𝔖^{0,T}_η have rank < κ, so the statement is absolute to V_κ^{L[K]}. ∎
- (c) *𝔻4 over L⁻.* At every fixed point η with cf η > ω, Opponent has no winning strategy in 𝔖^{0,T}_η in W_η, in
  W_η[P^η], or in W_η⁺.
  - For W_η and W_η[P^η] this is 15.2(c) in case (iii).
  - For W_η⁺ it is [FR] F.8(b)'s proof verbatim. That proof uses only that S = C(η⁺) ∗ A(η⁺) is λ-strategically
    closed in W_η[P^η], together with F.3(c) and (d).
  - No placement of R^η is used for this.
  - *With the real placement* (c′). PROVED modulo [FR2] Proposition X.1's proof (p1175free, §F).
    - Extend [FR2] Setting X.0 to the fixed points x of uncountable cofinality: X_{x⁺} := P^x × R^x, with
      R^x = R^x_{J*_x} and J*_x the J* of 15.0 for x, taking s_0 := cf x. This is definable in L⁻ from x, and L⁻ has
      no weakly inaccessibles. (X.0 itself keeps X_{x⁺} = P^x at these x.)
    - X.1 (a), (b): the profile (< λ-closed, (x + 1)-strategically closed, size λ) uses no cofinality.
    - X.1 (c): X.1's audit of the uses of X-slots in [TOWER] §§4, 9, 10 and 12 already covers fixed-point
      coordinates of uncountable cofinality. They enter through [TOWER] 12.3's bullet on such coordinates (the
      antichain of size x^{cf x} = x⁺; ℵ_{x+2}-c.c.), whose numbers R^x does not change, and through name tops, which
      do not look inside X_x.
    - X.1 (d): unchanged.
    - X.1 (e): in the modified W_x, [TOWER] 12.3 and Lemmas 2.4, 10.1 hold by (c) and (f). So 15.2(b) in case (iii)
      gives the fixed-row win in W_x[X_{x⁺}], and [FR] F.3(d) through C(x⁺) ∗ A(x⁺) carries it to W_x⁺.

    - X.1(f), and with it X.2 at the non-fixed and cofinality-ω points, hold for this extended placement, by the
      extended (c) (R12).

    With [FR2] Cor X.2: **in 𝔻4 over L⁻ with R^ν in the X-slot of every singular ν, Row's fixed moves win 𝔖^{0,T}_η
    in W_η[X_{η⁺}] and in W_η⁺, at every singular η.**
- (d) *Every singular.*
  - *𝔻4.* With [FR] F.7 (non-fixed points) and [FR2] D.5(b) (fixed points of cofinality ω): in 𝔻4 over L⁻,
    **Opponent has no winning strategy in 𝔖^{0,T}_η in W_η⁺, at every singular η.**
  - *The one models of 14.6 and 14.8.* At every singular η < j_{k*} that is not a limit of weakly inaccessibles,
    Opponent has no winning strategy in 𝔖^{0,T}_η. So by 14.9 this holds **at every singular cardinal of
    V_κ^{L[K]}**. The cases:
    - non-fixed η: [FR] F.6's argument, with 13.15 or 14.7 in place of 11.3 or 11.5, as in 14.6's non-fixed case.
      There the tail after S_k adds no sequences of length ≤ ℵ_{j_{k+1}}, and λ ≤ ℵ_{j_{k+1}};
    - fixed η of cofinality ω: [FR2] D.4 (i) or (ii) over 14.6's V′ (its cases (A) and (B)), followed by (b)'s
      product route;
    - cofinality > ω: (b).

  (d) is PROVED modulo the cited results. [FR2] §D was refereed by Referee F2 ([FR2] §E; R12's nit).

**Remark 15.5 ((SL^T) and [TOWER] Remark 14.5). PROVED** (the checks below).
- *Where level-exactness is used.* 15.2 uses level-exact windows only on the arms: edges of level m + 1, m ∈ J*, with
  G^{(m)}-adjacent free values. [FR] Def 1.1's win condition asks nothing of the other targeted pairs. So [G8] 8.9(b)'s
  (SL^T) is not used.
- *[TOWER] 14.5(1): P_pre at levels l ≤ s_0.* This is genuine for these rows, but irrelevant here. The arms have level
  ≥ s_0 + 3, and |P_pre| = ℵ_{s_0+1} ≤ ℵ_m is counted in A_0.
- *[TOWER] 14.5(2): "P_l uncontrolled".* This is a property of [TOWER] 14.0's Φ, whose d^b_ζ colour only H′_b.
  - For an edge of level l, block l is misaligned (st(l) = l − 1). So those colourings need not separate the edge
    above its heights, and that range has ℵ_{l+1} positions.
  - With [FR2] D.1's colourings of H″_b, the upper range of every block b ≥ l separates.
  - D.2 then reduces the copy range of a misaligned block to ≤ ℵ_{l−1} exceptional positions plus copy positions
    (Lemma 15.1 (β), (γ)).
  - So on the arms the actual agreement is ≤ ℵ_m. [TOWER] 14.5(2) leaves this question "not decided here"; it is
    decided for these rows on the free edges of the J*-levels.
  - What D.1 changes is the actual agreement, not the covering. [TOWER] 14.2's covering W(u, r̄), and hence K(l) and
    the commitments, contain P_l wholesale for every row system, Φ^π included. So K(l) ≥ ℵ_{l+1} still holds; this
    does not matter, since (SL^T) concerns |J_ba|, not the committed sets (R12; [TOWER] 14.5 as amended at 16:01).
  - Not decided by either text: level-(m + 1) edges with |S_{xα}| = ℵ_{m+1} (e.g. π_m(x) = π_m(α)), and the levels
    ≤ s_0 + 2 (R12).
- *(SL^T) does hold for these rows with restricted targets.* Let
  T^{π*}_a := {x < a : {x, a} ∈ H, lev(x, a) = m + 1 for some m ∈ J*, {π_m(x), π_m(a)} ∈ G^{(m)}}.
  - Every T^{π*}-targeted pair has lev ≥ 2 and |J| ≤ ℵ_{lev−1}, by 15.1(b).
  - 15.2(a)'s arms are T^{π*}-targeted, so 15.2(b) also holds with the targets T^{π*}.
- *Commitments.* [TOWER] Prop 14.2 and Cor 14.3(a) hold verbatim for Φ^π.
  - Their covering W(u, r̄) puts misaligned blocks in wholesale.
  - It uses the d's only on aligned edges, and H′_b ⊆ H″_b.
  - At m ∈ J* the values 2·⟨d, E⟩ differ whenever the d-values do.

  So (W) and "no faulty move" are unaffected. This is the same check as [G8] 8.9(a) for Φ^π.
- The same points apply to [FR2] D.3–D.4 at fixed points of cofinality ω, whose rows already use D.1's colourings.

**Remark 15.6 (what the full blocks change, step by step; the table of [FR] §5.6 for this case).**

| step | cofinality-ω fixed points ([FR2] D.4) | here (cf η = θ > ω) | change caused by the full blocks |
|---|---|---|---|
| rows, (A″) | windowed (13.7, 13.8(c)), D.1 colourings | hybrid (14.2, 14.3); D.1 at windowed blocks, 14.4 item 2 at full ones | none: H″_z = H′_z |
| arm windows | D.3: \|A_0\| ≤ ℵ_m, via \|Mis(l)\| ≤ ℵ_m | 15.1: Mis(l) ⊆ I_ν, same count, plus ≤ \|Z\|·\|Inc\| | **one new term ≤ θ·ℵ_m = ℵ_m** (m > s_0 ≥ θ); D.2 is not needed at full blocks (pred_z(x) = pred_z(α) ∩ x) |
| free levels J* | successors in J | the same; never in Z, never fixed points | none |
| χ(G^{(m)}) > ℵ_m (F.2), Club-χ (8.17A) | block m − 1 of the SCP | the same; m − 1 may be a full block c_ν, with B_{c_ν} = [c_ν, c_ν⁺) | none: 14.4 item 4 gives (a)–(e) at every n ∈ J |
| chain of length ω_{m+1} (Lemma 8.8) | 5.4 limits, attach, closing ladder of type ω_{m+1} | the same | **none**: only P × R, H and the C⃗ are involved, and H does not depend on the design |
| staircase | length η; limit levels of every cofinality < η | the same (R12) | none (14.4 item 6) |
| chromatic choice | θ*_m per m ∈ J*, early (F.3(a)) or late in D_m (15.3) | the same | **none** |
| SCP, (N5) | design in M_0 | design and Z ⊆ M_0 (\|Z\| ≤ θ < ℵ_{j_0}) | already in 14.4 item 4 |
| Raise positions | 13.11 | pos(c_ν) = ω·Γ(2, ν) | already in 14.4 item 5 |
| diagonal ladder, top | cf α = ω | cf α = θ; the R-part is a union of η conditions | none |
| one model | D.5(a): the tail adds no η⁺-sequences | the tail is only λ-strategically closed (Q_η) | not the full blocks but the singleton segment {η}: product route (15.4(b)) |

- If "the chain of length ω_{m+1}" is read as the ℵ_{m+1} capture stages of B_m along which the arms x_ν are chosen,
  the answer is the same.
  - For z ∈ Z with z ≥ m + 1, each arm has x_ν <_z α. So the pred_z(x_ν) are initial segments of pred_z(α), and the
    full blocks see the arms as an increasing chain inside pred_z(α).
  - This is why a full block costs only Inc (≤ ℵ_m positions) per arm.
- Full blocks below the star level (z < m) are counted wholesale in A_0, as every block below m is.

*Not covered:*
- singular limits of weakly inaccessibles (no hybrid design, 14.10);
- the reply layer and υ ≠ 0;
- the real X-slot placement of R^η at fixed points (p1175free).
