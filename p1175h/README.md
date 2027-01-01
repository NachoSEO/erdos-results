# Erdős #1175: a global assembly over L — the consistent refutation at ℵ1 reduced to a reply layer; the label layer at every singular

**Author:** Nacho Mascort (with Claude, Anthropic).

**Claim: partial. This does NOT settle #1175.** No cardinal is shown to be, or not to be, a witness for κ = ℵ1, in
ZFC or in any model. We build one class forcing 𝔻4 over L⁻ (Gödel's L cut at its least inaccessible, so Con(ZFC)
suffices) and prove, modulo cited literature **and our working notes (shipped in [`notes/`](notes/), §2.6)**, three
things about the extension: every successor of a regular uncountable cardinal has a killer; the *label layer* holds at
every singular cardinal; and at every singular cardinal η, Opponent has no winning strategy in the targeted sparse
label game 𝔖^{0,T}_η (and in the variant 𝔻4^R, with the free coordinate R^ν in every X-slot, fixed rows win it
outright). The main theorem is conditional: **if Row has a winning strategy in the row game 𝔊^{T,W}_η in
W_η[X_{η⁺}] at every singular η** (hypothesis (RL), §9.1), **or if Opponent has no winning strategy in 𝔊^{T,W}_η in
W_η⁺ at every singular η** (the weaker hypothesis LH^0, Remark 9.2′), then in this model no cardinal is a witness for
ℵ1. Neither hypothesis is known to hold in any model. We state an obstruction to the one route we have for them
(the π-coding barrier, §8.4, proved in [F]'s model L[K] at ℵ_ω).

This note follows our submissions uepndq (shift graphs; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110)) and its follow-ups
[[D]](https://github.com/NachoSEO/erdos-results/tree/main/p1175d) (EPAD zkbsha),
[[E]](https://github.com/NachoSEO/erdos-results/tree/main/p1175e) (EPAD 92uv72),
[[F]](https://github.com/NachoSEO/erdos-results/tree/main/p1175f) (EPAD dzzqeq) and
[[G5]](https://github.com/NachoSEO/erdos-results/tree/main/p1175g) (EPAD rk3s8y, the fifth follow-up: the game
reduction for a killer of η⁺). Their results are cited by number, for example [G5, Theorem 8.1]. §4 re-proves, at a
regular width, §§1–7 of elcontemplador's research draft [Elc26] (github.com/elcontemplador/erdos-1175-chromatic-gaps,
commit 79693fd), in the form our design uses.

Every result is labelled **PROVED**, **PROVED modulo X** (X a cited result, named where it is used), **SKETCH** or
**HOPE**. SKETCH and HOPE items appear only as pointers and in the open questions (§10). "Refereed once/twice" means
checked by one or two blind AI referees (Claude agents), named as in §12. **No human has checked any of this.** The
README was written from our working notes, which are shipped in [`notes/`](notes/) (snapshot of 1 Jan 2027, 16:33
CET; [`notes/README.md`](notes/README.md)). Each item gives its working-note label in brackets, for example
[T 4.3] = TOWER 4.3 (legend in §2.6, source map in §14). The README gives full proofs of some items and outlines of
others (list in §2.6); an item whose proof, or part of whose proof, is only in the notes is labelled "PROVED modulo
[X n.m]" with the note's section.

## 1. Summary

### 1.1 The problem

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement, tagged `research open`:

```lean
theorem erdos_1175 :
    ∀ (κ : Cardinal), ℵ₀ < κ →
      ∃ (μ : Cardinal),
        ∀ (V : Type*) (G : SimpleGraph V), G.chromaticCardinal = μ →
          ∃ (H : G.Subgraph), H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ
```

In words (Erdős–Hajnal, [Bu99, item 7.92]): for every uncountable κ, is there μ such that every graph of chromatic
number μ has a triangle-free subgraph of chromatic number κ? Such μ is a *witness* for κ. A *killer* of μ is a graph
of chromatic number μ with no triangle-free subgraph of chromatic number exactly ℵ1. μ is a witness for ℵ1 iff it has
no killer [D, §3]. The killers we construct (Theorems 4.9, 7.11, 9.2) are triangle-free graphs of chromatic number μ
with no subgraph at all of chromatic number exactly ℵ1; these are in particular killers. By Lemma 9.0 below, a model
in which every successor μ ≥ ℵ2 has a killer has no witness for ℵ1, i.e. it refutes the statement at κ = ℵ1. This
note assembles such a model, except at one layer.

### 1.2 The main theorem

Let **L⁻** = L_{κ0}, κ0 the least inaccessible of L (L⁻ = L if there is none). Let **𝔻4** be the class forcing of
Definition 3.3: first all of [Elc26]'s graph orders Q(σ), then, for each successor σ = ν⁺ in increasing order, the
*level* F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν). Write V* = (L⁻)^{𝔻4}, and for singular η let W_η be the model just before
X_{η⁺}, and W_η⁺ the model just before the builder of η⁺.

**Theorem A (global assembly). Parts (i)–(iv): PROVED modulo the literature list (L) of §2.5 and the working-note
results named in each item (shipped in `notes/`; labels in §1.4); every ingredient refereed (§12). Part (v): PROVED
modulo the same and the hypothesis (RL) (or LH^0).**
- (i) V* ⊨ ZFC + GCH, with the cardinals and cofinalities of L⁻ (Lemma 3.4; the standard steps are outlined there and
  written out in [GL 6.1]).
- (ii) **Killers at successors of regulars.** For every regular uncountable ν, ν⁺ has a killer in V*
  (Corollary 4.12; this re-proves [Elc26]'s stages as they sit in 𝔻4). At ν = ρ⁺ with ρ singular of uncountable
  cofinality (for example the killer of ℵ_{ω1+2}) this uses the builder P_Λ^ρ at uncountable cofinality, [COF 2.1–2.3]
  (§3.3), through Corollary 4.11.1(b).
- (iii) **The label layer at every singular.** For every singular η: χ(N_η) = η⁺ in W_η[X_{η⁺}] and in W_η⁺, Row
  wins the label layer of the row game there, and (K) fails at η in W_η (Theorem 6.9). This covers non-fixed points
  (§6.1; modulo [COF 10.5–10.6] and its inputs), fixed points of countable cofinality (§6.2; modulo [T 10.x] and
  [COF 12–13]) and fixed points of uncountable cofinality (§6.3; modulo [T 12.x] and [COF 13–14]).
- (iv) **The first upper layer at every singular.** For every singular η, Opponent has no winning strategy in
  𝔖^{0,T}_η in W_η, in W_η[P^η] and in W_η⁺ (Corollaries 7.9, 7.16, 7.20). At every non-fixed point η, Row's fixed
  π-rows win 𝔖^{0,T}_η outright in W_η[X_{η⁺}] = W_η[P^η × R^η] and in W_η⁺ (Theorem 7.8, Proposition 7.10). In the
  variant 𝔻4^R of the design, with R^ν also in the X-slot of every fixed point ν, fixed rows win outright in
  W_η[X_{η⁺}] and in W_η⁺ at every singular η (Proposition 7.21). These rest on [COF] §§5–6, 10, 13–15 and [FR2]
  §§D, F as cited in §7. By Theorem 7.14, in these models 𝔖^{0,T}_η is the right game at every singular.
- (v) **Conditional refutation.** Assume **(RL)**: at every singular η, Row has a winning strategy in the full row
  game 𝔊^{T,W}_η in W_η[X_{η⁺}] (this is LH^free(η) at non-fixed points and LH^glob(η) at fixed points, §9.1). Then
  every successor μ ≥ ℵ2 has a killer in V*, and **no cardinal is a witness for ℵ1 in V*** (Theorem 9.2). The same
  follows from the weaker **LH^0(η)** at every singular η: Opponent has no winning strategy in 𝔊^{T,W}_η in W_η⁺
  (Remark 9.2′, via Theorem 7.11, which is modulo [G5, §§4–7] and [COF 2.1, 2.3]).

**Corollary B (set forcing over L; Corollaries 9.3–9.4). PROVED modulo (L) without [LIT-CF] and the working-note
results cited for Theorem A(ii)–(iii); the last clause also modulo (RL) below the bound.** The truncations of 𝔻4 below
φ_0, φ_ω and φ_{ω1} (the least fixed point of the ℵ-function, the least limit of fixed points, the least fixed point of
uncountable cofinality) are set forcings over L. Each extension satisfies GCH, has killers at every ν⁺ below the bound
with ν regular uncountable, and has the label layer at every singular below the bound; and if Row has a winning
strategy in 𝔊^{T,W}_η in W_η[X_{η⁺}] at every singular η below the bound, then no cardinal ≤ φ_0 (resp. ≤ φ_ω,
≤ φ_{ω1}) is a witness for ℵ1 there.

**What is open** (§10): the reply layer (O1 at ℵ_ω, O2 at the other non-fixed points, O6 at fixed points);
level-exact windows (SL^T) on all H-targets for the rows at fixed points (O6); and the π-coding barrier
(Proposition 8.6(b), proved in [F]'s model L[K] at ℵ_ω; see §8.4 for its scope in 𝔻4), which blocks the one
certification mechanism we have for the π-rows with targets fixed in advance. If (RL) were proved, Theorem A(v) with
DotCSV's positive consistency result (submission rrzjvv: from large cardinals, a model in which every λ ≥ ℵ2 is a
witness for ℵ1; checked by the site in its one-stage form) would make the statement at κ = ℵ1 independent of ZFC,
relative to those large cardinals. We state this only as a conditional.

### 1.3 What is new compared with [G5]

- [G5] reduced a killer of η⁺ (cf η = ω) to a Row strategy in 𝔊^{T,W}_η over one GCH ground. Here the reduction is
  placed into one global design, at every singular of every cofinality, together with the regular-successor killers.
- **The capture tower in a level iteration (Theorem 5.3).** [F]'s capture principle, proved in [F] for a product of
  C-adders, holds when the C-adders alternate with the [Elc26] stages. The new point: a task is answered by a maximal
  antichain of the low part, mixed into one name, instead of one condition.
- **Dense sizes and T1 (Lemmas 3.1–3.2)** repair [Elc26]'s positional condition after the graph orders are moved to
  the front.
- **The label layer at fixed points of uncountable cofinality (§6.3)**, where window designs cannot exist: hybrid
  designs with full blocks on a club.
- **The free coordinate at every non-fixed-point singular (§7)**: a new coordinate π_m whose value at the top is
  chosen after a parametrised stabilisation, by a chromatic choice; with χ(G^{(m)}) > ℵ_m derived from the capture
  tower itself (Lemma 7.4). It extends to fixed points of countable cofinality (Theorem 7.15) through level-exact
  windows in the windowed rows, and to fixed points of uncountable cofinality through the hybrid rows (Theorem 7.18),
  so the 𝔖^{0,T} layer holds at every singular of 𝔻4 (Corollary 7.20); with R^ν in every X-slot, fixed rows win it
  outright (Proposition 7.21).
- **Theorem M at every singular (Theorem 7.14)**: [G5]'s reduction of the row game to sparse label games holds at
  every singular with no weakly inaccessible below it, through a transversal lemma and cardinal designs; and I1
  ("Opponent has no winning strategy" suffices for the killer) holds at every cofinality (Theorem 7.11).
- **The reply layer, stated exactly (§8)**: for fixed rows it is (RL^π); (Q-lev⁺) raises the capacity of a block by
  one cardinal (in L[K] at ℵ_ω); the π-coding barrier, proved there, shows why that does not close the count for the
  π-rows (§8.4 for its scope in 𝔻4).

### 1.4 Status of the items

| item | statement | label | referees |
|---|---|---|---|
| Lemmas 2.7–2.8 | survival of killers and of Row's winning strategies | PROVED (reproduced from [GL 5.1–5.2]) | GL-R1; REFEREE-2 |
| Lemma 3.1 (T1) | dense size ≤ κ: χ^V(X) ≤ κ·χ^{V[G]}(X) (folklore) | PROVED | T-R1 |
| Lemma 3.2 | dense sizes of two-step and full-support iterations | PROVED | T-R1 |
| Def 3.3, Lemma 3.4 | 𝔻4; scheduling; ZFC, cardinals, GCH | PROVED modulo [LIT-CF], [LIT-IT], the profiles ([GL §3.1], [COF 2.1]); standard steps outlined, in full in [GL 6.1] | T-R1 |
| §4 (Lemma 4.1 – Cor 4.12) | [Elc26]'s stages at regular width; killers of ν⁺ in 𝔻4 | PROVED (4.12 modulo [LIT-IT], [LIT-CF]); Cor 4.11.1(b) at cf ρ > ω, hence 4.12 at ν = ρ⁺ with ρ singular of cf ρ > ω, modulo [COF 2.1–2.3] | E-R1; T-R1 |
| Lemma 5.1 | profile of a level iteration; the low part 𝕃_n is ℵ_{n+2}-c.c. | PROVED modulo [LIT-IT] | T-R1 |
| **Theorem 5.3** | the capture tower SCP_δ after a level iteration | PROVED modulo [LIT-IT] | T-R1 |
| Cor 5.4 | Theorem D and the label layer after a level iteration | PROVED modulo LIT-ρ, LIT-LHR, [E 8.2] and [COF 10.5–10.6, 6.4–6.8, 5.4, 1.3] | T-R1 |
| Cor 6.2 | label layer at non-fixed singulars in 𝔻4 | PROVED modulo Cor 5.4's list | T-R1 |
| Thm 6.4, Cors 6.5–6.6 | SCP and label layer at fixed points of cf ω in 𝔻4 (name tops at fixed-point coordinates) | PROVED modulo the same, [COF 12.10, 13.2–13.16] and [T 10.1–10.3, 10.6–10.8] (outlined here) | T-R2; C-R2–R10 |
| Thm 6.7, Lemma 6.8 | hybrid designs at cf > ω and their rows | PROVED modulo LIT-ρ, [F 4.1(iii)], [COF 12.3, 12.8, 12.10, 13.8(c)] | C-R11 |
| Thm 6.8′ | label layer at fixed points of cf > ω | PROVED modulo the same, [COF 13.11–13.12, 13.16, 14.4] and [T 12.1–12.7] (outlined here) | T-R3; C-R11 |
| **Theorem 6.9** | the label layer at every singular in 𝔻4 over L⁻ | PROVED modulo the lists of 6.2, 6.5, 6.8′ | T-R3, C-R11 |
| Lemma 7.2 | free data with a base | PROVED modulo LIT-ρ, [E 8.2] and [COF 10.2] (the rows it modifies) | F-R1 |
| Lemma 7.4 | χ(G^{(m)}) > ℵ_m from the capture tower | PROVED | F-R1 |
| Lemma 7.6 | parametrised stabilisation | PROVED modulo LIT-ρ, [F 5.1–5.6] (at ℵ_δ: [COF 5.4]) | GS-R4; F-R1 |
| **Theorem 7.8** | free-coordinate capture: Row wins 𝔖^{0,T}_η with fixed π-rows | PROVED modulo its listed inputs, among them [COF 5.1, 5.4, 10.3, 6.3–6.6, 10.6] | F-R1; GS-R3, R4 |
| Cor 7.9, Prop 7.10 | no Opponent w.s. in 𝔖^{0,T}_η in W_η, W_η[P^η], W_η⁺ of 𝔻4; fixed rows win in W_η[X_{η⁺}] and W_η⁺ | PROVED modulo the same; 7.10(c) also [T 9.3] | F-R1; T-R2 |
| Thm 7.11 (I1) | "Opponent has no w.s. in 𝔊^{T,W}_η" suffices for the killer, any cofinality | PROVED modulo [G5 §§4–7], [COF 2.1, 2.3] | GS-R1; F-R2 |
| Lemma 7.12, Cor 7.13 | late free value on a club; (Club-χ) | PROVED (7.13 modulo 7.8's inputs; at ℵ_δ and in 𝔻4 modulo [COF 15.3, Remark]) | GS-R6; C-R12 |
| Lemmas 7.14A–B, Thm 7.14 | cardinal designs; transversals; Theorem M at every singular without weak inaccessibles below | PROVED | F-R2 |
| Thm 7.15, Cor 7.16 | Theorem 7.8 at fixed points of cf ω; no Opponent w.s. there | PROVED modulo 7.8's inputs, [COF 13.x], [T 10.1], [FR2 D.1–D.4] (outlined here) | F-R2 |
| Lemma 7.17, Thm 7.18, Cor 7.19 | free data in hybrid rows; Theorem 7.8 at fixed points of cf > ω; late free value there | PROVED modulo [COF 15.1–15.3] and their lists (outlined here) | C-R12 |
| Cor 7.20 | no Opponent w.s. in 𝔖^{0,T}_η at **every** singular of 𝔻4 | PROVED modulo [COF 15.4(c), (d)], [FR2 D.5] | C-R12; F-R2 |
| Prop 7.21, Prop 7.22 | R^ν in every X-slot: fixed rows win 𝔖^{0,T}_η at every singular; no use of (SL^T) | PROVED modulo [FR2 X.1–X.2, G.1], [COF 15.4(c′), 15.5] | F-R3; C-R12 |
| Lemma 8.0, Props 8.1–8.2 | transversal Opponent; no gap for I1; the reply layer for fixed rows is (RL^π) | PROVED (8.2(b) modulo [G5, Prop 8.3]) | O-R1, O-R5; GS-R4 |
| Thm 8.3, Cor 8.4 | (Q-lev⁺): χ(H_{m+1}) = ℵ_{m+2}; non-specialness | PROVED modulo LIT-ρ, SCP_ω, LIT-LHR, [F 5.1–5.6, 9.6] | GS-R4, R5 |
| Lemma 8.5 | exact layers of an arm's window; regressive chain | PROVED modulo LIT-ρ | O-R5 |
| Prop 8.6 | what (Q-lev⁺) gives; **the π-coding barrier** (in L[K]); χ(H^π_{m+1}) = ℵ_{m+1} | PROVED except HEURISTIC bullets | GS-R5 |
| Lemma 8.7, Prop 8.8, Cor 8.9, Remark 8.10 | targets and commitments (W) for the rows at every fixed point (8.10: free-coordinate rows) | PROVED modulo LIT-ρ, [E 8.2], Thm 6.7 (8.10 at cf > ω: [COF 15.1, 15.5]) | T-R4; T-R5; C-R12 |
| Lemma 9.0 | killers at all successors ≥ ℵ2 ⇒ no witness for ℵ1 | PROVED modulo [LIT-ℵ1] | GL-R1 |
| **Theorem 9.2**, Remark 9.2′ | Theorem A(v); the weaker hypothesis LH^0 suffices | PROVED modulo (L), the notes cited for Theorem A and (RL) (resp. LH^0) | T-R1; F-R2 |
| Cors 9.3–9.4 | set models below φ_0, φ_ω and φ_{ω1} | PROVED modulo (L) without [LIT-CF] and the notes cited for Theorem A(ii)–(iii); the last clause also modulo (RL) below the bound | T-R1 (two passes), T-R2 |

### 1.5 What this does not do

- It does not prove the reply layer anywhere. So it does not produce a model without a witness for ℵ1, and it does
  not decide #1175 at κ = ℵ1 in ZFC or in any model.
- At fixed points of the ℵ-function it proves the label layer and the 𝔖^{0,T} layer, and targets and window
  commitments for the windowed and hybrid rows (Corollary 8.9). The reply layer at fixed points, and level-exact
  windows (SL^T) on all H-targets of those rows (O6), are not proved here.
- The π-coding barrier (Proposition 8.6(b)) is proved in [F]'s model L[K] at ℵ_ω, as an obstruction to one mechanism
  with targets fixed in advance (its scope in 𝔻4: §8.4). It does not show that Row loses, and it does not reach
  targets chosen per top or after Opponent's strategy.
- Much of the load-bearing work is in our working notes, which are shipped ([`notes/`](notes/)) but are working
  notes, not a paper; the README gives outlines only of the items listed in §2.6.
- Nothing here is formalised. No human has checked it.

## 2. Definitions and notation

### 2.1 Witnesses, killers, the graphs N_η and (K)

- For a cardinal μ, a *killer* of μ is, as in [D, §3], a graph G with χ(G) = μ such that no triangle-free subgraph
  of G has chromatic number exactly ℵ1; μ is a witness for ℵ1 iff μ has no killer. The killers built here
  ([Elc26]'s B(θ), Theorem 4.9; P_Λ^η, Theorems 7.11 and 9.2) are triangle-free with no subgraph at all of chromatic
  number exactly ℵ1 (every subgraph with χ ≤ ℵ1 is countably chromatic), so they are killers in this sense.
- For singular η, **N_η** is the graph on ω^η in which f ≠ g are adjacent iff |{ζ < η : f(ζ) = g(ζ)}| < η.
  agree(f, g) is that set. **(K)** at η is the statement sup_{ν<η} χ(A(η, ν)) < η of [D], equivalently
  χ(N_η) < η [F, §1]. **Theorem D** at η is χ(N_η) = η⁺.
- **CI_η** is [E, Lemma 8.2]'s property, which follows from □_η: there are injections ψ_b: b → η (b < η⁺), for
  example ψ_b(c) = ⟨ρ(c, b), otp{c′ < c : ρ(c′, b) = ρ(c, b)}⟩, such that for b < a, ψ_b and ψ_a agree on b outside
  a set Δ′(b, ρ(b, a)) with |Δ′(b, r)| ≤ |r| + ℵ0. This is the cofinality-free form of [COF, Cor 1.3].

### 2.2 The row game and its layers

We use [G5, Definition 2.1]: 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η. At step a < λ = η⁺ Row plays a row z_a: D_a → ω
(D_a = a × η), targets T_a ⊆ a and window commitments 𝒲_a ⊆ [D_a]^{<η} with |𝒲_a| ≤ η; Opponent plays a label
k_a < η and a reply u_a: D_a → ω1. The window is J_ba = {j ∈ D_b : z_b(j) = z_a(j)}; (b, a) is *dangerous* if
|J_ba| < η, a *match* if moreover k_b = k_a and u_b↾J_ba = u_a↾J_ba. A move is *faulty* if some targeted dangerous
(b, a) has J_ba ⊄ W for every W ∈ 𝒲_b. In 𝔊^{T,W}_η the play stops at the first faulty move (Opponent wins) or the
first targeted match after non-faulty moves (Row wins).

- A *first-reply rule* υ assigns to each history a map υ_a: D_a → ω1. **𝔖^{υ,T}_η** ([G5, Def 2.3], targeted form,
  any singular η) has no replies: Row plays (z_a, T_a), Opponent plays k_a, and Row wins at a when the labelling is
  not *sparse* at a on the targeted pairs that υ leaves unseparated. **𝔖^{0,T}_η** is υ ≡ 0, where every pair with
  |J_ba| < η counts. Explicitly (Definition 7.1): Row wins at step a if some b ∈ T_a with k_b = k_a has J_ba = ∅, or
  for some infinite cardinal μ < η, |{b ∈ T_a : k_b = k_a, |J_ba| ≤ μ}| > μ.
- **𝔖^{υ,T,W}_η** ([OP] §0, games): Row plays (z_a, T_a, 𝒲_a) as in 𝔊^{T,W}_η, Opponent plays labels k_a only; a faulty
  Row move ends the play and Opponent wins; otherwise Row wins at the first step a at which the labelling is not sparse
  at a on the targeted pairs that υ leaves unseparated. 𝔖^{υ,T}_η is the same game without 𝒲 and without faults.
- **Layers.** The *label layer*: Opponent cannot win 𝔊_η with labels alone. Under CI_η and GCH this is equivalent to
  χ(N_η) > η [E, Cor 8.3]; we use it in the sense of [COF, Cor 1.3]. The **𝔖^{0,T} layer**: Opponent has no winning
  strategy in 𝔖^{0,T}_η. The **reply layer** (in a model W): for every first-reply rule υ, Opponent has no winning
  strategy in 𝔖^{υ,T,W}_η. By Proposition 8.1 (which pairs 𝔊^{T,W}_η with 𝔖^{υ,T,W}_η) this is equivalent to
  "Opponent has no winning strategy in 𝔊^{T,W}_η"; in W = W_η⁺ it is LH^0(η) of §9.1. The main hypothesis (RL) of §9.1
  is stronger: Row *has* a winning strategy in 𝔊^{T,W}_η in W_η[X_{η⁺}].

### 2.3 □, walks, C-sequences and the LHR graphs

- P^η is the forcing adding a □_η-sequence by initial segments ([F, §5], [COF, §5.3]); it is (η+1)-strategically
  closed of size η⁺. ρ and ρ̄ are Todorcevic's walk functions [To87] for the generic sequence; LIT-ρ is the list of
  their properties in [F, §3] ((a) small fibres, (b) the ultrametric inequality, (c) its converse form). For i with
  ω_i < η, **<_i** is the tree order u <_i v iff ρ(u, v) < ω_i, ht_i(v) = otp pred_i(v) with
  pred_i(v) = {ξ < v : ρ(ξ, v) < ω_i}, and lev(u, v) is the least i with ρ(u, v) < ω_i.
- C(σ) = [F]'s Q_i on σ = ω_{i+1} ([F, Def 6.0]): it adds a ⊑-coherent C-sequence C⃗^{(i)} with C_{α+1} = {α}, by
  initial segments; it is ω_{i+1}-strategically closed, of size ℵ_{i+1} ([F, Lemma 6.1]).
- The **LHR graph** G^{(i)} = G(C⃗^{(i)}) on ω_{i+1} [LHR17]: α < β adjacent iff α ∈ N^{LHR}_β, where, as in
  [F, §2], N^{LHR}_β = {t ∈ C_β : min C_t > sup(C_β ∩ t) ≥ min C_β} (the form in which it is used in §5; corrected 1 Jan 2027, see §12). **LIT-LHR**: for a ⊑-coherent C⃗ on a regular cardinal, every G(C⃗)↾β is countably
  chromatic [LHR17]. A set A ⊆ ∏_{i∈I} ω_{i+1} is *large-min-C cofinal on I* if for every f there is t ∈ A with
  t ≥ f and min C^{(i)}_{t(i)} > f(i) for all i ∈ I ([F, §2]).
- **H^{(J,η)}** ([COF] 10.6): for a set J of coordinates, u < v < η⁺ are adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for
  every i ∈ J with i ≥ lev*(u, v), where h_v(i) = ht_i(v) and lev* = max(j_0, lev).

### 2.4 Fixed points, bases, blocks

- F is the class of fixed points η = ℵ_η. φ_0 < φ_1 < … enumerates F; φ_ω is the least limit of fixed points, φ_{ω1}
  the least fixed point of uncountable cofinality. Over L⁻ every fixed point is singular.
- For a non-fixed-point limit δ (η = ℵ_δ > δ), a **base** is j_0 < δ, 1 or a successor, with |δ| ≤ ℵ_{j_0}. Then
  J = [j_0, δ), I_n = (n, δ), and the blocks of a fusion of length ℵ_δ are B_pre = [0, ω_{j_0}) and
  B_n = [ω_n, ω_{n+1}) (n ∈ J). **J*** = {n + 1 : n ∈ J} are the successors in (j_0, δ).

### 2.5 Literature and standard facts used as black boxes: the list (L)

- [LIT-IT] ([I1], [I2]): full-support iterations and products of γ-strategically closed forcings are γ-strategically
  closed; a (δ+1)-strategically closed forcing adds no δ-sequences.
- [LIT-CF]: class forcing (S. Friedman, *Fine Structure and Class Forcing*, 2000): progressively strategically
  closed full-support class iterations preserve ZFC, and every set of the extension is added by a set-sized initial
  segment. Conditions are sets: full support at set limits, and the class iteration is the direct limit (union) of its
  set initial segments. We use this twice: over L⁻ (for 𝒬), and over L⁻[𝒬], that is, over a ground ⟨L⁻[G], G⟩ with a
  class predicate G (for 𝕃ev), where the pretame class-forcing theory for such grounds is needed. We did not pin down
  the theorem numbers in [Friedman 2000] (no library access in this work); an expert check is advised (§11).
- [LIT-ℵ1]: there is a graph of chromatic number ℵ1 all of whose triangle-free subgraphs are countably chromatic
  (ZFC; credited in [D] to Land and Beltran).
- LIT-ρ [To87] and LIT-LHR [LHR17], as in [F, §3]; [E, Lemma 8.2] (CI_η from □_η), used as [COF, Cor 1.3].
- [G5, Theorem 8.1] (cf ω) and, from our notes, [COF 2.1] (any cofinality; builder outlined in §3.3): if Row has a
  winning strategy in 𝔊^{T,W}_η over a GCH model, the builder P_Λ^η adds a killer of η⁺.
- [F, Lemmas 5.1–5.6] (the □-forcing: attach, raise, continuous limits), [F, Theorem 4.2 and Lemma 9.2]
  (Theorem B and the capture skeleton), [F, Theorem 9.6] (the fusion bookkeeping).
- Not in (L): our working notes. Their results are cited by number ([COF 10.5], [T 10.7], …), are refereed there
  (§12), and are shipped in [`notes/`](notes/) (§2.6).

### 2.6 Working-note labels

[T] = TOWER (the global design 𝔻4 and the capture tower), [ELC] = the [Elc26] re-proof, [COF] = cofinality and
fixed points, [GS] = GUESS (the free coordinate at ℵ_ω and the reply-layer analysis; cut at the end of its §8.20),
[FR] = FREE (the free coordinate at every non-fixed point), [FR2] = FREE2 (Theorem M, I1, the free coordinate at
every singular, R^x in the X-slot), [OP] = OPP3 (the Opponent side; with OPP and OPP2), [GL] = GLOBAL (the first
global designs 𝔻1, 𝔻2, superseded by [T]'s 𝔻4; the survival lemmas and the standard iteration argument), [U] = U.md
(the inputs of [G5]'s reduction), MAP.md (the dependency map).

**They are shipped** in [`notes/`](notes/), as a snapshot taken at 16:33 CET on 1 Jan 2027; see
[`notes/README.md`](notes/README.md). They are working notes by Claude agents, with their internal referee records;
their labels are as of the snapshot, and where a note and this README differ, this README supersedes.

**What this README proves in full, and what it outlines.** Full proofs (relative to the black boxes in each label):
Lemmas 2.7–2.8, 3.1–3.2; §4 (Theorem 4.9 as a re-run of [G5, §§5–7] with its two changes written out); Lemmas
5.1–5.2, Theorem 5.3; Lemma 6.1, Theorem 6.7, Lemma 6.8; Lemmas 7.2–7.6, Corollary 7.7, Theorem 7.8, Corollary 7.9,
Proposition 7.10, Lemmas 7.12, 7.14A–B, Theorem 7.14; Lemma 8.0, Propositions 8.1, 8.2, 8.6, Theorem 8.3, Corollary
8.4, Lemma 8.5, Lemma 8.7, Proposition 8.8, Corollary 8.9; Lemma 9.0, and Theorem 9.2 and Corollaries 9.3–9.4 as
assemblies. **Outlines only**, with full proofs in the notes at the cited sections: Lemma 3.4's standard steps
([GL 6.1]); the builder at uncountable cofinality ([COF 2.1–2.3]); Corollary 5.4 ([COF 10.5–10.6]); Theorem 6.4 and
Corollary 6.5 ([T 10.1–10.8]); Theorem 6.8′ ([T 12.1–12.7]); Theorem 7.11 (the trial strategy is written out; the
builder's lemmas are [G5, §§4–7] and [COF 2.1, 2.3]); Corollary 7.13 ([GS 8.17B], [COF 15.3]); Theorem 7.15 ([FR2 D.1–D.4]);
§7.6 ([COF 15.1–15.6], [FR2 §§F–G]); Remark 8.10 ([T 14.6]). The results of [COF] on rows, staircases and
fixed-point captures are used as black boxes and named in each label.

### 2.7 Survival

These two lemmas are [GL 5.1–5.2] (refereed there, GL-R1; REFEREE-2 re-derived 2.8), reproduced here.

**Lemma 2.7 (killers survive) [GL 5.1]. PROVED.** Let G ∈ V be a graph on λ, and let R add no new subsets of λ; for
example R is (λ+1)-strategically closed, or a class forcing all of whose set initial segments beyond some point are.
If G is a killer of λ in V (or triangle-free with χ(G) = λ and no subgraph of chromatic number exactly ℵ1), the same
holds in V[G_R].

*Proof.* V and V[G_R] have the same subsets of λ, hence the same subgraphs of G, the same cardinals ≤ λ, and the same
maps from subsets of λ to cardinals ≤ λ. So every subgraph of G has the same chromatic number in both models, and
triangle-freeness is absolute. For class R, a new subset of λ would be added by a set initial segment [LIT-CF]. ∎

**Lemma 2.8 (Row's winning strategies survive) [GL 5.2]. PROVED.** Let η be singular, λ = η⁺, S a winning strategy
for Row in 𝔊^{T,W}_η in V, and R λ-strategically closed. Then S is still a winning strategy in V[G_R]. (The same
proof works for 𝔖^{0,T}_η; Lemma 7.5(d) is its case of fixed Row moves.)

*Proof.* R adds no sequences of length < λ, so Opponent's moves and all partial plays of length < λ are in V, and S
is defined on them. *No faulty move:* faultiness at a depends only on the partial play up to a, which is in V; a
partial play by S with a fault before any match would, continued in V, give a play lost by S in V. *Row wins:*
suppose r_0 ⊩ "ṗ is a full play following S that Row does not win". In V build ⟨r_a : a < λ⟩ descending below r_0,
with r_{a+1} deciding ṗ↾(a+1) (a set in V) and II's strategy at limits. The decided values form a play p* ∈ V
following S. S wins it in V, so Row wins p* at some a < λ, a property of p*↾(a+1); and r_{a+1} forces
ṗ↾(a+1) = p*↾(a+1), against the choice of r_0. ∎

## 3. The design 𝔻4

Games and closure: in G_γ(R) players I and II build a descending sequence of length γ, II playing at limits; R is
*γ-strategically closed* if II has a winning strategy, *< γ-closed* if every descending sequence of length < γ has a
lower bound. A *dense size* ≤ κ means a dense subset of size ≤ κ.

**Lemma 3.1 (T1) [T 1.1]. PROVED (folklore; included for completeness); refereed once (T-R1: HOLDS).** Let X ∈ V be a graph, R a forcing with a dense set
D of size ≤ κ (κ infinite), and p ∈ R with p ⊩ "ċ is a proper colouring of X̌ with μ̌ colours". Then X has a proper
colouring in V with ≤ κ·μ colours. So χ^V(X) ≤ κ·χ^{V[G]}(X).

*Proof.* For each vertex y choose r_y ∈ D below p and α_y < μ with r_y ⊩ ċ(y) = α_y, and put d(y) = (r_y, α_y). If
{t, y} is an edge with d(t) = d(y) = (r, α), then r forces ċ(t) = α = ċ(y), while r ≤ p forces ċ(t) ≠ ċ(y). So d is
proper, with values in D × μ. For the second claim take p ∈ G forcing χ(X) = χ^{V[G]}(X). ∎

*Consequence.* If η is singular, χ^V(X) = η⁺ and R has dense size ≤ η, then χ(X) = η⁺ in V[G] (R is η⁺-c.c., so η⁺
is preserved). For infinite iterations, bound the dense size of the whole iteration by Lemma 3.2 and apply T1 once.

**Lemma 3.2 (dense sizes) [T 2.1]. PROVED; refereed once (T-R1: HOLDS; the c.c. hypothesis in (b) is redundant).**
- (a) If P has a dense D with |D| ≤ κ, μ ≥ κ, and ⊩_P "Q̇ has dense size ≤ μ̌", then P ∗ Q̇ has dense size ≤ μ.
- (b) Let ⟨P_k, Q̇_k : k < i⟩ be a full-support iteration with dense D_k ⊆ P_k of size ≤ κ_k and
  ⊩_{P_k} "Q̇_k has dense size ≤ μ_k". Then P_i has dense size ≤ ∏_{k<i} κ_k^{κ_k}·μ_k^{κ_k}.

*Proof.* (a) Let ⊩ "ḟ: μ → Q̇ has dense range". Given (p, q̇), some p′ ≤ p in D and ξ < μ have p′ ⊩ ḟ(ξ̌) ≤ q̇, so
(p′, ḟ(ξ̌)) ≤ (p, q̇); these pairs number ≤ κ·μ. (b) Let ḟ_k be as in (a) for Q̇_k, and N_k the set of P_k-names
"ḟ_k(ξ(a)) for the a ∈ 𝒜 in the generic", for 𝒜 ⊆ D_k a maximal antichain and ξ: 𝒜 → μ_k; |N_k| ≤
κ_k^{κ_k}·μ_k^{κ_k}. Put a condition r in normal form (⊩_{P_k} r(k) ∈ Q̇_k for all k). For each k the p ∈ D_k that
decide some ξ with p ⊩ ḟ_k(ξ) ≤ r(k) are dense in P_k; a maximal antichain 𝒜_k of them defines r′(k) ∈ N_k with
⊩ r′(k) ≤ r(k). So r′ ≤ r, and the r′ with all r′(k) ∈ N_k are dense. ∎

**3.3 The design.** Work over L⁻ (no inaccessibles; GCH; every regular uncountable cardinal is a successor). For a
successor σ = ν⁺:
- X_σ = P^ν × R^ν if ν is a singular non-fixed point; X_σ = P^ν if ν is a fixed point; trivial otherwise. P^ν is the
  □_ν-forcing (§2.3). **R^ν** is the free coordinate (§7): conditions are functions s with dom s ⊆ ν⁺, |dom s| ≤ ν,
  s(v) = ⟨π_m(v) : m ∈ J*⟩ with π_m(v) < ω_{m+1}, ordered by extension, computed in W_ν with J* from ν's base.
  P^ν × R^ν is (ν+1)-strategically closed of size ν⁺, and R^ν is < ν⁺-closed (Lemma 7.5(b)). **The variant 𝔻4^R**
  puts X_σ = P^ν × R^ν also at every fixed point ν, with J* as in §§7.5–7.6; it has the same profile and is treated
  in Proposition 7.21 ([FR2 X.0–X.1], [COF 15.4(c′)]). Nothing else below uses it.
- C(σ) = [F]'s C-adder on σ if σ ≥ ℵ2, trivial at σ = ℵ1;
- A(σ) = [Elc26]'s matrix × ♦ forcing on the graph H_σ added by Q(σ) (Definition 4.5);
- Build(ν) = B(ν) (Theorem 4.9) if ν is regular uncountable; P_Λ^ν ([G5, Def 2.5] at cf ω, [COF 2.1] at any
  cofinality) if ν is singular; trivial if ν = ℵ0. P_Λ^ν is defined over any GCH model; only its effect depends on
  whether Row wins there.
- *The builder at uncountable cofinality* [COF 2.1–2.3] (outline; the full check of [G5]'s steps is in [COF] §2).
  Let θ = cf ν. P_Λ^ν is [G5, Def 2.5] built over the graph order Q_ν of [COF 2.2]: as [G5, Def 2.4], except that a
  *top* y has cf y = θ, a label p(y) and a cofinal ladder L_y ⊆ y of order type ν with p(y) < min L_y; records have
  limit order type < ν; marks, blanks, tests, (L1), (L2) and (L3′) are as in Definition 4.2. Fusion points are blanks
  or marks, never tops. The only real change in [G5]'s proofs is the trial lemma [G5, Lemma 6.1], whose phases become
  Φ_ξ = [π_ξ, μ_ξ⁺) (ξ < θ) for regular μ_ξ ≥ θ, ℵ1, increasing and cofinal in ν ([COF 2.3]). Over a GCH model
  P_Λ^ν is ν⁺-strategically closed (with arbitrary moves) and ν⁺⁺-Knaster, and if Row has a winning strategy in
  𝔊^{T,W}_ν it adds a killer of ν⁺ ([COF 2.1]).

The **level** at σ is F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν), each factor computed in the current model.

**Definition 3.3 (𝔻4) [T 2.3].**
- First **𝒬**: the full-support class iteration over L⁻ of the graph orders Q(σ) (Definition 4.2), σ ≥ ℵ1 successor,
  in increasing order.
- Then **𝕃ev**: the full-support class iteration over L⁻[𝒬] of the levels F_σ, σ ≥ ℵ1 successor, in increasing
  order.
- For singular η, **W_η** is the model just before X_{η⁺}, that is, L⁻[𝒬] followed by the levels F_σ, σ < η; and
  **W_η⁺** = W_η[X_{η⁺}][C(η⁺)][A(η⁺)], the model just before P_Λ^η.

*Scheduling [T 2.3]. PROVED from the profiles; refereed once (T-R1: HOLDS WITH FIX, a citation).* The profiles are
Proposition 4.11.2 for Q, A, B and [GL §3.1] for C, P^ν, P_Λ^ν ([F, Lemma 6.1], [F, Lemma 5.1], [G5, Lemma 4.3] /
[COF 2.1]).
- B(ν) is σ-strategically closed and σ⁺-Knaster. P_Λ^ν is σ-strategically closed with arbitrary moves (the uniform
  fusion, [G5, Lemma 4.3] in the arbitrary-move form of Lemma 4.3(a) and Corollary 4.11.1) and σ⁺-Knaster.
- F_σ is (ν+1)-strategically closed, and the levels after it are (σ+1)-strategically closed.
- **(SC1)** After Build(ν), the builder of the killer of σ, come only C(σ⁺), A(σ⁺), Build(σ) (σ⁺-strategically
  closed; X_{σ⁺} is trivial since σ is regular) and higher levels ((σ⁺+1)-strategically closed). None adds a subset of
  σ. After P_Λ^η nothing adds a subset of η⁺. No Q(τ) comes after any builder.
- **(SC2)** A(σ) precedes Build(ν) in F_σ, and B(σ) in F_{σ⁺}.
- **(D1, builder half)** Build(ρ) comes directly after A(ν) in F_ν (ν = ρ⁺), over the same model.
- **(SC3)** Every piece adding subsets of some τ < η lies in a level below η⁺ or in 𝒬, hence precedes P_Λ^η.
- **(Label layer first)** X_{η⁺} precedes C(η⁺) ∗ A(η⁺) ∗ P_Λ^η, which is η⁺-strategically closed. R^η adds subsets
  of η⁺ only and precedes P_Λ^η.

**Lemma 3.4 (ZFC, cardinals, GCH) [T 2.4]. PROVED modulo [LIT-CF], [LIT-IT] and the profiles; the standard steps are
outlined here and written out in [GL 6.1]; refereed once (T-R1: HOLDS).** (L⁻)^{𝔻4} and every intermediate model
satisfy ZFC + GCH and have the cardinals and cofinalities of L⁻.

*Proof outline.* Run the standard argument for a full-support iteration of closed pieces ([GL 6.1]: the stages,
regularity, GCH by nice names) twice:
- for 𝒬 with T_σ = Q(σ): dense size σ⁺, σ⁺-strategically closed (so no σ-sequences are added and σ⁺ is preserved),
  GCH preserved (Lemma 4.3);
- over L⁻[𝒬] with T_σ = F_σ: dense size σ⁺ by Lemma 3.2(a); (ν+1)-strategically closed; X_σ, C(σ) of size ≤ σ and
  A(σ) ∗ Build(ν) σ⁺-c.c.; GCH preserved.

*Regularity of σ = ν⁺* ([GL 6.1]): for ν a successor, R_{<ν} has dense size ≤ ν (below), hence is σ-c.c., T_ν and
T_σ preserve σ by their profiles, and the later pieces add no σ-sequences; for ν singular, a cofinal κ′-sequence in σ with κ′ < ν would be added by the pieces at cardinals ≤ some
successor π ∈ (κ′, ν), since the rest adds no π-sequences, and those pieces have dense size ≤ π⁺ < σ. *GCH at
singular η:* η stays a strong limit and every cf η-sequence is added by an initial segment of dense size < η.

Two ingredients replace counting the iteration itself. *The bound on the initial segment R_{<σ}* is a dense-size
bound from Lemma 3.2: for σ = ν⁺ with ν a successor, R_{<σ} = R_{<ν} ∗ T_ν has dense size ≤ ν·σ = σ; for σ = λ⁺ with
λ a limit cardinal, 3.2(b) has ≤ λ factors each of size < λ (the factor at τ < λ is ≤ τ^τ·(τ⁺)^τ = τ⁺), so the bound
is λ^λ = λ⁺ = σ under GCH. So no coding of presentations is needed (this closes [ELC]'s concern (D4)). *ZFC* is
[LIT-CF] for each of the two class forcings (for 𝕃ev over the ground ⟨L⁻[G_𝒬], G_𝒬⟩, §2.5); every tail beyond κ is
(κ+1)-strategically closed. ∎

## 4. [Elc26]'s stages re-proved

This section re-proves, at a regular uncountable width θ, the parts of [Elc26] §§1–7 that the design uses. [G5]
§§3–7 did the same at a singular width of cofinality ω; where a step is verbatim from there we say so. *Which text of
[Elc26] was read:* the copy of commit 79693fd pinned in our pipeline (its §§0–5, 9, 10), and, for §§6–8 and 11,
which that copy lacks, a checkout of the same commit made in the [ELC] session ([ELC] header); our notes [ELC] and
the referee E-R1 read these and E-R1 re-derived every PROVED item (§12). An earlier file-by-file check of the pinned
copy against that commit (equal git blob hashes, [U] and [ELC] headers) could not be repeated by a later referee ([G5,
§13]), so the identity should be treated as unconfirmed (§12).

**Setting.** θ regular uncountable, λ = θ⁺, Λ = λ⁺, ground ZFC + GCH (so θ^{<θ} = θ, 2^θ = λ^θ = λ, λ^λ = Λ).
E* = {4, 6, 8, …}; D_a = a × θ. **Prep(θ)** is: rows z_a: D_a → E* (a < λ) satisfying (M)_θ, and a functional
♦_θ-sequence.
- **(M)_θ.** For every assignment a ↦ (k_a < θ, u_a: D_a → θ) there are b < a with k_b = k_a, |J_ba| < θ and
  u_a↾J_ba = u_b↾J_ba (a *match*), J_ba = {j ∈ D_b : z_b(j) = z_a(j)}.
- **Functional ♦_θ.** (w_i : i < θ) with w_i: i → i such that {i : w_i = w↾i} is stationary for every w: θ → θ.

**Lemma 4.1 (Engelking–Karłowicz covering) [ELC 1.1]. PROVED; refereed once (E-R1).** Let |X| ≤ 2^θ and
1 ≤ |Y| ≤ θ. There are Φ_c: X → Y (c < θ) such that every partial s: X ⇀ Y with |dom s| < θ is extended by some Φ_c.

*Proof.* Fix injections x ↦ b_x ∈ ^θ2. For s as given, the points of first difference Δ(x, x′) (x ≠ x′ in dom s)
are fewer than θ, hence bounded by some β_s < θ, and x ↦ b_x↾β_s is injective on dom s; let t_s(b_x↾β_s) = s(x).
The pairs (β, t) with β < θ and t: ^β2 ⇀ Y of size < θ number ≤ θ·θ^{<θ} = θ; list them as (β_c, t_c). Put
Φ_c(x) = t_c(b_x↾β_c) where defined and a fixed y_0 elsewhere. ∎ The least such c is the *EK-index* of s; partial
functions with the same EK-index agree on their common domain.

**Definition 4.2 (the graph order Q(θ)) [ELC 2.1].** A condition q has a length ℓ_q < λ, 0 or a successor. Each
y < ℓ_q has one type: *top* (cf y = θ, with a label p(y) and a ladder L_y ⊆ y cofinal of order type θ, p(y) < min L_y);
*record* (y a limit, with x_y ⊆ y cofinal of limit order type < θ); *mark* (a limit of uncountable cofinality);
*blank* (otherwise). The *tests* are the L_y and x_y. q is legal if (L1) a top t lying in a test U with U ∩ t ≠ ∅
has p(t) > sup(U ∩ t); (L2) every limit point β of a test U with 0 < β < sup U is a record with x_β = U ∩ β;
(L3′) every mark carries a club below it with no record and no top. q′ ≤ q iff q′ end-extends q. G_q has edges
{t, y}, y a top, t ∈ L_y. This is [Elc26]'s poset with its (L3) weakened to (L3′), and the re-proof below is for this
(L3′) variant; at regular θ, (L3) implies (L3′) (shrink the club to order
type cf y and take its limit points, which have cofinality < θ, hence are not tops).

The local facts of [G5, §3] hold verbatim at width θ [ELC 2.2–2.3]: tests are independent and G_q is triangle-free;
tests are unique; a new top can be appended with L_{y′} ∩ ℓ_q = ∅; proper colourings of intervals with finite image
on every test (LF1), extension of good tables with one prescribed value (LF2), persistence of goodness (LF3′). The
only cofinality-dependent step is LF1 at a limit β of uncountable cofinality, which is then a mark, and its
(L3′)-club supplies limit points that are neither records nor tops.

**Lemma 4.3 (profile of Q(θ)) [ELC 2.4]. PROVED; refereed once (E-R1: HOLDS WITH FIX, an off-by-one in a
parenthesis).**
- (a) *Fusion.* Let (q_i)_{i<δ}, δ < λ a limit, be descending with non-decreasing lengths, with q_i the fusion of the
  earlier ones at limits. The fusion is the eventual value if the lengths are eventually constant, and otherwise
  ⋃ q_i plus the point ℓ* = sup ℓ_{q_i}, a blank if cf δ = ω and a mark if cf δ > ω. It is a legal lower bound.
  Hence Q(θ) is λ-strategically closed and adds no θ-sequences.
- (b) |Q(θ)| = λ. (c) Over a GCH model Q(θ) preserves cardinals, cofinalities and GCH.

*Proof.* (a) ℓ* < λ and cf ℓ* = cf δ ≤ θ, so a mark is legal when cf δ > ω. (L1), (L2) concern tops and tests, all
below some ℓ_{q_i}; ℓ* lies in no test. For (L3′) at ℓ* (cf δ > ω): the set Inc of ζ < δ where the length increases
is unbounded, Z = acc(Inc) ∩ δ is club, and at ζ ∈ Z the fusion appended ℓ*_ζ = sup_{ζ′<ζ} ℓ_{q_{ζ′}}, a blank or a
mark. ζ ↦ ℓ*_ζ is strictly increasing and continuous on Z, so {ℓ*_ζ : ζ ∈ Z} is a club in ℓ* with no record and no
top. II plays the fusion at limits; I's moves are arbitrary (hence non-decreasing lengths). (b) A condition is a
length with, at each point, a type, a label and a set of size ≤ θ: Σ_{ℓ<λ} (λ^θ)^{|ℓ|} = λ. (c) From (a) and the
λ⁺-c.c. given by (b), with nice names. ∎

**Lemma 4.4 (the auxiliary graph) [ELC 2.5]. PROVED; refereed once (E-R1).** Let K be Q(θ)-generic over V ⊨ GCH and
H = ⋃_{q∈K} G_q. In V[K]: (a) H is triangle-free on λ; (b) for X ⊆ λ with |X| < λ, H[X] has a proper ω-colouring in
V; (c) χ(H) = λ.

*Proof.* (a) A triangle would lie in some G_q. (b) X ⊆ ℓ_q for some q ∈ K (λ regular); H↾ℓ_q = G_q, and LF1 colours
G_q in V. (c) Suppose q_0 ⊩ "ḣ: λ → θ is a proper colouring of Ḣ". In V build a descending sequence of length θ with
strictly increasing lengths and fusions at limits. At slot k < θ ask whether some s below the current condition and
δ < λ have s ⊩ "every top t with ḣ(t) = k has p(t) < δ": if so, k is *bounded* with bound δ_k; otherwise
*unbounded*. Let r be the fusion, γ < λ above all δ_k, and r′ ≤ r of length > γ. For unbounded k and s ≤ r′ there
are s′ ≤ s and a top t with p(t) ≥ ℓ_s and s′ ⊩ ḣ(t) = k. List the unbounded colours as (k_i : i < θ), each at least
once, and build (r_i)_{i≤θ} from r′ with tops t_i: at step i take r_{i+1} ⊩ ḣ(t_i) = k_i with p(t_i) ≥ ℓ_{r_i} (or a
fresh top if k_i is undefined); at limits i < θ add a record at β_i = sup_{i′<i} t_{i′} with x_{β_i} = {t_{i′} :
i′ < i} ((L1) holds since p(t_{i′}) ≥ ℓ_{r_{i′}} > sup_{i″<i′} t_{i″}; (L2) since its limit points are the earlier
β's); at i = θ add a top y = β_θ with p(y) = γ and L_y = {t_i : i < θ}. Some r* ≤ r_θ decides ḣ(y) = k. If k were
bounded, r* would force every k-coloured top to have label < δ_k < γ = p(y). So k = k_i for some i, and r* forces
ḣ(t_i) = ḣ(y) on the edge {t_i, y}, a contradiction. ∎

**Definition 4.5 (A(θ)) [ELC 3.1].** Work in V_1 = V[K].
- **R_θ**: conditions p = (A_p, F_p, (z^p_v)_{v∈A_p}) with A_p ∈ [λ]^{<θ}, F_p ⊆ H ∩ [A_p]² (the *activated* edges),
  z^p_v: d^p_v → E* with d^p_v ∈ [D_v]^{<θ}, and **(Sync)** d^p_v = d^p_w ∩ D_v for {v, w} ∈ F_p, v < w.
- p′ ≤ p iff A, F and the z's extend, and **(Diff)** for {v, w} ∈ F_p, v < w, and every
  j ∈ (d^{p′}_v ∩ d^{p′}_w) ∖ d^p_v: z^{p′}_v(j) ≠ z^{p′}_w(j). (≤ is transitive: a new common coordinate of p″ is
  either already common in p′, by (Sync), or new over p′.)
- **𝔻_θ**: sequences (w_i : i < ℓ), ℓ < θ, w_i: i → i, by end-extension. **A(θ)** = R_θ × 𝔻_θ.

**Lemma 4.6 (operations) [ELC 3.2]. PROVED; refereed once (E-R1).** Let p ∈ R_θ.
- (i) *Vertex:* adding v with an empty table gives a condition ≤ p.
- (ii) *Filling:* for j = (c, ζ) and e ∈ E*, let A^j = {v ∈ A_p : c < v}, Φ = {v ∈ A^j : j ∈ d^p_v}, U = A^j ∖ Φ, and
  κ: U → E* ∖ {e} a proper colouring of H[U] (Lemma 4.4(b)). Then p with z_v(j) = κ(v) added for v ∈ U is a
  condition ≤ p, whose new values differ from e.
- (iii) *Synchronise and activate:* for v < w in A_p with {v, w} ∈ H, fill the coordinates of
  (d^p_v ∪ d^p_w) ∩ D_v in turn, avoiding z^p_w(j) at j ∈ d^p_w ∖ d^p_v and z^p_v(j) at j ∈ d^p_v ∖ d^p_w, then add
  {v, w} to F. The result p″ ≤ p has {v, w} ∈ F_{p″} and z^{p″}_v(j) ≠ z^{p″}_w(j) for every
  j ∈ (d^p_v △ d^p_w) ∩ D_v.

*Proof.* (ii) No edge of F_p joins Φ to U, by (Sync). (Sync) for the new condition holds since both ends of an
activated edge are in Φ or both in U. (Diff): the only new common coordinate on an old edge is j, on an edge inside U,
where κ is proper. (iii) Filling never changes a value, each filling of j ∈ D_v reaches both v and w, the avoided
values give the differences, and (Sync) for the new edge is d^{p″}_w ∩ D_v = d^{p″}_v. ∎

**Lemma 4.7 (profile of A(θ)) [ELC 3.3]. PROVED; refereed once (E-R1).** (a) R_θ, 𝔻_θ, A(θ) are < θ-closed (unions).
(b) There is c: A(θ) → θ in V_1 such that fewer than θ conditions with one c-value have their union as a common
lower bound; so A(θ) is θ-centred, hence λ-Knaster. (c) |A(θ)| = λ. (d) A(θ) adds no sequences of length < θ and
preserves cardinals, cofinalities and GCH.

*Proof of (b).* Fix injections t_v of the partial functions D_v ⇀ E* of size < θ into θ; let c_R(p) be the EK-index
of v ↦ t_v(z^p_v) on A_p, and c(p, d) = (c_R(p), d). Conditions with one value have the same d and equal tables on
common vertices, so the union is well defined; (Sync) holds edge by edge and (Diff) is vacuous since no table at an
old vertex changes. The rest is counting. ∎

**Theorem 4.8 ((E2): Q(θ) ∗ A(θ) forces Prep(θ)) [ELC 3.4]. PROVED; refereed once (E-R1).** Let G be A(θ)-generic
over V_1 = V[K], z_a = ⋃ z^p_a and w⃗ = ⋃ d. In V_1[G] each z_a is total, (M)_θ holds, w⃗ is a functional
♦_θ-sequence, and the cardinals, cofinalities and GCH are those of V.

*Proof.* Totality by 4.6(i)–(ii); preservation by 4.3(c), 4.7(d). *(M)_θ.* Let (p^0, d^0) force that (k̇_a, u̇_a) is an
assignment, and fix (p′, d′) below it.
1. For each a < λ build in V_1 a descending (p^a_n, d^a_n)_{n≤ω} below (p′, d′): put a into A, decide k̇_a = k_a, then
   at step n + 1 decide u̇_a on d^{p^a_n}_a (a < θ-sequence, decided by one extension by 4.7(d)); take the union at ω.
   Then u̇_a↾d_a = ū_a is decided, d_a = d^{p^a_ω}_a.
2. Colour a by (k_a, c(p^a_ω, d^a_ω), EK-index of ū_a): θ colours in V_1.
3. χ(H) = λ (Lemma 4.4(c)) gives an H-edge {b, a}, b < a, in one class. The union of the two conditions is a common
   extension with unchanged rows at a and b (4.7(b)); apply 4.6(iii) to {b, a}.
4. The result forces k̇_b = k̇_a and that u̇_a↾d_a, u̇_b↾d_b agree on d_a ∩ d_b (one Φ_c extends both).
5. J_ba ⊆ d_a ∩ d_b: on (d_a △ d_b) ∩ D_b the values differ by 4.6(iii); for j ∉ d_a ∪ d_b, some later condition puts
   j at both ends, and (Diff) for the activated edge makes the values differ. So (b, a) is a match.

*♦_θ.* Given names ẇ: θ → θ and a club Ċ, build (p_n, d_n) deciding x_n = ẇ↾ℓ(d_n) and γ_n ∈ Ċ above ℓ(d_n), and
lengthen d_{n+1} beyond γ_n and sup ran x_n. With ℓ_ω = sup ℓ(d_n) and x = ⋃ x_n, the condition
(⋃ p_n, (⋃ d_n)⌢⟨x⟩) forces ẇ↾ℓ_ω = w_{ℓ_ω} and ℓ_ω ∈ Ċ. ∎

**Theorem 4.9 ((E1): the column forcing B(θ) adds a killer of θ⁺) [ELC 4.1–4.8, 5.1]. PROVED; refereed once (E-R1:
HOLDS; Claim 4.9.1, the histories, the selection rule T_{b_i} ⊆ V_i and the final contradiction were checked).**
B(θ) = P_Λ is [G5, Definition 2.5] at width θ: conditions r = (q_r, I_r, (f^r_ξ)_{ξ∈I_r}) with q_r ∈ Q(θ) (a fresh copy),
I_r ∈ [Λ]^{≤θ}, f^r_ξ: ℓ_{q_r} → ω good (omitting infinitely many odd numbers on every test), and r↾ξ forcing the
column condition (C_ξ) for the bookkept names g_ξ: λ → θ; G = ⋃_{r∈F} G_{q_r}. Let Prep(θ) hold in V. Then in V[F]:
cardinals, cofinalities and GCH are those of V; G is triangle-free on λ with χ(G) = λ; every subgraph of G with
χ ≤ θ, and every subgraph on < λ vertices, is countably chromatic. So G is a killer of λ = θ⁺.

*Proof.* [G5, Lemmas 4.1–4.7] hold verbatim at width θ (projections; density; fusion, where the fusion point is a
blank or a mark, never a top, so B(θ) is λ-strategically closed with arbitrary moves; Λ-Knaster by a Δ-system;
preservation; bookkeeping, which gives the countably chromatic small subgraphs). It remains to show χ(G) = λ.
Suppose r_0 ⊩ "h: λ → θ is a proper colouring of G". Follow [G5, §§5–7] with two changes.
- *Requests.* A request at a is R = (k, J, w) with k < θ, J ∈ [D_a]^{<θ} and w: J → θ; there are θ of them, so no
  window commitments are needed. The classification at step a ([G5, §5]) gives blocks S_c (c < a), an injection j,
  e_a↾S_{<a} = z_a∘j, and the invariant (Inv_a): every request (k_a, J, u_a↾J) is positive.
- *The trial at a, scheduled by ♦_θ* (replacing [G5, Lemma 6.1]'s phases). Let B = {b < a : |J_ba| < θ},
  R_b = (k_b, J_ba, u_b↾J_ba) and T_b = {ξ ∈ S_{<b} : j(ξ) ∈ J_ba} (|T_b| < θ). Fix injections l: S_{<a} → θ,
  ι: a → θ and a bijection π: θ × θ → θ; V_i = l⁻¹[i] (increasing, continuous, |V_i| < θ). A step 0 < i < θ is
  *selected*, with (σ_i, b_i), if every w_i(γ) (γ < i) is π(ε_γ, β) for one β ∈ ran ι, b_i := ι⁻¹(β) ∈ B,
  T_{b_i} ⊆ V_i, and σ_i(ξ) := ε_{l(ξ)} satisfies σ_i(ξ) = u_{b_i}(j(ξ)) on T_{b_i}.

**Claim 4.9.1 (scheduling) [ELC Claim 5.2]. PROVED.** If v: S_{<a} → θ and b ∈ B have v(ξ) = u_b(j(ξ)) on T_b, some
selected i has (σ_i, b_i) = (v↾V_i, b).
*Proof.* Let w(γ) = π(v(l⁻¹(γ)), ι(b)) on ran l and π(0, ι(b)) elsewhere, γ_0 = sup{l(ξ) + 1 : ξ ∈ T_b} < θ, and
pick i > γ_0 with w_i = w↾i. ∎

*Construction and conclusion.* For i ≤ θ build a common graph q^i, supports I^i (|I^i| ≤ θ), conditions r^i_σ
(σ: V_i → θ) and tops t_i with (T1) coherence r^i_σ ≤ r^{i′}_{σ↾V_{i′}}, (T2) the table at ξ depends only on
σ↾(V_i ∩ (ξ+1)), (T3) ℓ(q^i) ≤ p(t_i) < ℓ(q^{i+1}). At a selected step apply [G5, Lemma 5.3(ii)] at step b_i to R_{b_i}
from r^i_{σ_i}, obtaining s_i ⊩ ḣ(t_i) = k_{b_i}; the other histories copy s_i below their first difference from σ_i
and otherwise take LF2-extensions with value 1 at t_i. At limits i < θ add a record at β_i with x_{β_i} = {t_{i′}};
at θ add a top y with p(y) = γ_a and L_y = {t_i : i < θ}. The coincidence and realisation claims of [G5, Lemma 6.1]
hold with V_i in place of the phases (the selection rule contains "ξ ∈ T_{b_i} ⊆ V_i"). The outcome p** ≤ r*_a gives
(k_a, u_a) with (Inv_a). *No match at a:* if b ∈ B had k_b = k_a and u_b↾J_ba = u_a↾J_ba, Claim 4.9.1 gives a selected
i with (σ_i, b_i) = (v↾V_i, b), and p** ≤ s_i forces h(t_i) = k_a = h(y) on the edge {t_i, y}. *The recursion* [G5,
Theorem 7.1]: by recursion on a < λ in V build the descending chain with fusions at every limit and the assignment
(k_a, u_a)_{a<λ} ∈ V; it has no match, contradicting (M)_θ in V. ∎

The trial uses only (M)_θ and ♦_θ in the model where B(θ) is forced; not H_θ, and not where the rows came from.

**Lemma 4.10 (survival) [ELC 6.1–6.2]. PROVED; refereed once (E-R1).** Let ν be regular uncountable, σ = ν⁺.
- (a) A functional ♦_ν-sequence survives every ν-strategically closed forcing.
- (b) (M)_ν for rows z⃗ survives every σ-strategically closed forcing.

*Proof.* (a) Given names ẇ, Ċ, play G_ν(P): I decides ẇ(ξ) = w*(ξ) and c_ξ = min(Ċ ∖ (ξ+1)) at ξ + 1. The set of
limits δ with c_ξ < δ for ξ < δ is club in V; pick δ in it with w_δ = w*↾δ; p_δ forces ẇ↾δ = w_δ and δ ∈ Ċ. (b) P
adds no ν-sequences. Play G_σ(P), deciding (k̇_a, u̇_a) (a ground ν-sequence) at a + 1. The decided assignment is in
V and has a match (b, a) there; p_{a+1} forces it, since rows and windows are ground objects. ∎

**Definition 4.11.0 (ν-small of column type) [ELC 6.3].** Over V_1 ⊨ GCH, an A(ν)-name Ḃ is *ν-small of column type*
if V_1 has a set 𝔅 of candidates, maps len, code: 𝔅 → ν, an operation ⊕ and a fusion operation fus on sequences of
limit length < ν, such that A(ν) forces: (B0) Ḃ is ν-strategically closed; (B1) Ḃ ⊆ 𝔅 and conditions can be
lengthened; (B2) like-coded p, p′ ∈ Ḃ have p ⊕ p′ ∈ Ḃ below both; (B3) fus of a ground descending sequence with
strictly increasing len, fused at limits, is in Ḃ below all its terms.

**Theorem 4.11 (the composite A(ν) ∗ Ḃ) [ELC 6.4]. PROVED; refereed once (E-R1).** Let K be Q(ν)-generic over V ⊨ GCH
and Ḃ ν-small of column type over V_1 = V[K]. Then A(ν) ∗ Ḃ forces Prep(ν).

*Proof.* ♦_ν: Theorem 4.8, and Lemma 4.10(a) with (B0). (M)_ν: a *determined pair* is (α, p) with α ⊩ p̌ ∈ Ḃ. They
are dense with arbitrarily large len (decide ṗ, lengthen by (B1), decide again); plays of determined pairs with unions
at limits have determined lower bounds by (B3), with no extra A(ν)-step at the limit; like-coded determined pairs
below a common α* have (α*, p ⊕ p′) below both (B2). Given a name for an assignment, for each c < ν⁺ build a play of
length δ_c < ν that adds c, decides k̇_c, and in ω rounds decides u̇_c on the whole current row domain at c; the pair
(α^c, p^c) at δ_c decides u̇_c↾d_c = ū_c, with d_c the row domain (a union). Colour c by (k_c, c(α^c), EK-index of
ū_c, code(p^c)), ν colours; χ(H_ν) = ν⁺ gives a monochromatic H-edge {b, c}; unite α^b, α^c, synchronise and activate
(Lemma 4.6(iii)), and take p^b ⊕ p^c. As in Theorem 4.8 step 5, J_bc ⊆ d_b ∩ d_c, of size < ν, and (b, c) is a
match. ∎

**Corollary 4.11.1 [ELC 6.5, 9.1]. PROVED; (b) at cf ρ > ω modulo [COF 2.1–2.3] (the builder at uncountable
cofinality, §3.3); refereed once (E-R1: HOLDS; 9.1 WITH FIX, the arbitrary-move fusion).**
- (a) For ρ regular uncountable and ν = ρ⁺, B(ρ) defined in V_1^{A(ν)} is ν-small of column type (𝔅 = triples of
  V_1 of the right shape; len = graph length; code = the graph and the EK-index of the tables; ⊕ = union of supports
  and tables; fus = the fusion of [G5, Lemma 4.3] at width ρ). Hence Q(ν) ∗ A(ν) ∗ B(ρ) forces Prep(ν).
- (b) For ρ singular and ν = ρ⁺, P_Λ^ρ ([G5, Def 2.5], [COF 2.1]) over V_1^{A(ν)} is ν-small of column type: its
  graph has length < ν, its data are < ν-sized, |Q_ρ| = ν, and the fusion point is a blank or a mark at every
  cofinality. So P^ρ ∗ Q(ν) ∗ A(ν) ∗ P_Λ^ρ forces Prep(ν).
- (c) Q(ℵ1) ∗ A(ℵ1) forces Prep(ℵ1).

**Proposition 4.11.2 (profiles) [ELC 7.1]. PROVED; refereed once (E-R1).** Over ZFC + GCH, σ = ν⁺, ν regular
uncountable: Q(σ) is σ⁺-strategically closed, of size σ⁺; A(σ) is < σ-closed and σ-centred (so σ⁺-Knaster), of size
σ⁺; B(ν) is σ-strategically closed and σ⁺-Knaster, of size σ⁺; all preserve cardinals and GCH.

**Lemma 4.11A (what [Elc26] needs of the graph) [T 3.1]. PROVED (a re-reading of [ELC] §§3, 6, 9); refereed once (T-R1:
HOLDS after a line-by-line check).** Let W ⊨ ZFC + GCH, ν regular uncountable, and H ∈ W a graph on ν⁺ with (H1)
χ(H) = ν⁺ and (H2) H[Y] ω-colourable for |Y| < ν. Then, with A(ν) built on H over W: A(ν) forces Prep(ν); A(ν) ∗ Ḃ
forces Prep(ν) for every ν-small Ḃ of column type; and B(ρ), P_Λ^ρ (ν = ρ⁺) defined in W^{A(ν)} are ν-small of
column type.

*Proof.* The proofs above use the generic K only through H, and H only in two places: Lemma 4.6(ii) colours H[U]
with |U| < ν (that is (H2)), and Theorems 4.8 step 3 and 4.11 find a monochromatic edge (that is (H1)). Lemma 4.4(a)
is never used. Everything else uses only GCH. ∎

**Lemma 4.11B (H_σ up to A(σ)) [T 3.2]. PROVED modulo Lemma 4.4, [LIT-CF], [LIT-IT], Lemma 3.4; refereed once (T-R1).**
In 𝔻4, let σ be a successor cardinal and W^A_σ the model over which A(σ) is forced. Then H_σ satisfies (H1) and
(H2) in W^A_σ with ν := σ.

*Proof.* In M[Q(σ)] (M the model before Q(σ)) Lemma 4.4 gives χ(H_σ) = σ⁺ and ω-colourings of all H_σ[Y], |Y| < σ⁺.
Between M[Q(σ)] and W^A_σ come: the rest of 𝒬, which is (σ⁺+1)-strategically closed, so adds no function σ⁺ → σ;
the levels below σ, of dense size ≤ σ (Lemma 3.4's bound); and X_σ ∗ C(σ), of dense size ≤ σ. A proper colouring of
H_σ with ≤ σ colours in W^A_σ would give one in M[Q(σ)][rest of 𝒬] by T1 (Lemma 3.1), hence one in M[Q(σ)], which
is impossible. (H2): σ⁺ stays regular, so any small Y lies below some α < σ⁺, and H_σ↾α keeps its ω-colouring. ∎

**Corollary 4.12 (killers at successors of regulars in 𝔻4) [T 3.3]. PROVED modulo Lemma 4.4, Theorems 4.8, 4.9,
4.11, Corollary 4.11.1 (so, at ν = ρ⁺ with ρ singular of cf ρ > ω, also [COF 2.1–2.3]), Lemma 4.10, [LIT-CF], [LIT-IT], Lemma 3.4;
refereed once (T-R1).** Let ν be regular
uncountable and σ = ν⁺. In 𝔻4, Prep(ν) holds where B(ν) is forced, and B(ν) adds a killer of σ that survives to
(L⁻)^{𝔻4}.

*Proof.* After F_ν, Prep(ν) holds: for ν = ℵ1, F_{ℵ1} = A(ℵ1) and Lemma 4.11A applies with 4.11B; for ν = ρ⁺,
F_ν = X_ν ∗ C(ν) ∗ A(ν) ∗ Build(ρ) with Build(ρ) directly after A(ν), and Lemma 4.11A with 4.11B applies. Between F_ν
and B(ν) come only X_σ (trivial), C(σ) (σ-strategically closed) and A(σ) (< σ-closed), so Prep(ν) survives by Lemma
4.10. Theorem 4.9 gives the killer, which survives by (SC1) and Lemma 2.7 (a killer survives forcing that adds no
subsets of its size). ∎

**Remark 4.13 (where the design's use differs from [Elc26]) [ELC §8]. Refereed once (E-R1: HOLDS WITH FIX).** (D1) The
preparation at B(ρ) is positional: [Elc26] re-proves (M)_ν for A(ν) ∗ B(ρ), using χ(H_ν) = ν⁺; it is not a preservation
theorem. So B(ρ) (or P_Λ^ρ) must come directly after A(ν). In 𝔻4 the graph orders are moved to the front, which
breaks "nothing between Q(ν) and A(ν)"; Lemmas 4.11A–B repair this. (D2) Prep(ν) = (M)_ν + ♦_ν; H_ν is used only inside
its stage. (D3) Theorem 4.9 needs only GCH + Prep(θ). (D4) the profiles hold, some in stronger form; the iteration-size
bound is Lemma 3.4's dense-size bound. (D5) fusion with arbitrary moves (Lemma 4.3(a)). (D6) the pinned local copy
of [Elc26] lacked §§6–8, 11; [ELC] and the referee read them in a checkout of commit 79693fd (see the start of §4).
(D7) concerns an earlier design, not 𝔻4.

## 5. The capture tower

[F]'s chromatic results rest on a capture principle for a product of C-adders ([F, Lemma 9.2]). In 𝔻4 the C-adders
alternate with the [Elc26] stages, and the stage at level n has size ℵ_{n+2}, too large for the models of size
ℵ_{n+1} that [F]'s proof uses. This section proves the capture principle in that setting.

**Setting 5.0 (level iterations) [T 4.0].** V ⊨ ZFC + GCH with a well-order ◁ of H(Θ)^V; δ a limit that is not a
fixed point, η = ℵ_δ; j_0 a base; J = [j_0, δ). A **level iteration** for (δ, j_0) over V is a full-support
iteration ℙ = ⟨ℙ_i, Ḟ_i : i ∈ J⟩ (ℙ_{j_0} trivial, ℙ = ℙ_δ) with F_i = X_i ∗ C_i ∗ E_i in V^{ℙ_i}, where:
- (LI1) X_i is (ω_i+1)-strategically closed with dense size ≤ ℵ_{i+1};
- (LI2) C_i is [F]'s C-adder on ω_{i+1}, computed in V^{ℙ_i ∗ X_i};
- (LI3) E_i is (ω_i+1)-strategically closed and ℵ_{i+2}-c.c., with dense size ≤ ℵ_{i+2}.

*In 𝔻4*, with V the model after the levels σ ≤ ℵ_{j_0}, the levels ω_{i+1} (i ∈ J) form a level iteration with
X_i = X_{ω_{i+1}}, C_i = C(ω_{i+1}), E_i = A(ω_{i+1}) ∗ Build(ω_i) (A is ℵ_{i+2}-Knaster and Build ℵ_{i+2}-c.c.; dense
size by Lemma 3.2(a)). Blocks as in §2.4; bl(ζ) ∈ {pre} ∪ J is the block of ζ; I_pre = J. The **low part** of n ∈ J
is 𝕃_n := ℙ_{n+1} (the levels j_0, …, n) and the **high part** ℍ̇_n the remainder: ℙ ≅ 𝕃_n ∗ ℍ̇_n; 𝕃_pre is trivial.

**Lemma 5.1 (profile) [T 4.1]. PROVED modulo [LIT-IT]; refereed once (T-R1: HOLDS; (c) confirmed).**
- (a) In V^{ℙ_i}, ℙ/ℙ_i is (ω_i+1)-strategically closed; ℙ is (ω_{j_0}+1)-strategically closed and adds no sequences of
  length ≤ ℵ_{j_0}. In particular every function from a subset of J to the ordinals in V^ℙ is in V.
- (b) ℙ_i has dense size ≤ ℵ_{i+1}; in V^{ℙ_i}, F_i is ℵ_{i+2}-c.c. with dense size ≤ ℵ_{i+2}.
- (c) **For n ∈ J, the low part 𝕃_n is ℵ_{n+2}-c.c.**; its antichains have size ≤ ℵ_{n+1}.
- (d) V^ℙ and every intermediate model have the cardinals and cofinalities of V and satisfy GCH.

*Proof.* Simultaneous induction on i. (a) every iterand from i on is (ω_i+1)-strategically closed ([F, Lemma 6.1(b)]
for C_i), then [LIT-IT]. (b) X_i ∗ C_i has dense size ≤ ℵ_{i+1} (|C_i| = ℵ_{i+1}), F_i ≤ ℵ_{i+2} by Lemma 3.2(a), and
F_i is ℵ_{i+2}-c.c. as a two-step iteration of ℵ_{i+2}-c.c. forcings. ℙ_{k+1} = ℙ_k ∗ F_k has dense size ≤ ℵ_{k+2}; at
a limit i, Lemma 3.2(b) gives ≤ ∏_{k<i} ℵ_{k+2} ≤ ℵ_i^{|i|} ≤ ℵ_{i+1}. (c) ℙ_n has dense size ≤ ℵ_{n+1} and F_n is
ℵ_{n+2}-c.c. (d) cardinals ≤ ℵ_{j_0}⁺ by (a); ℵ_{l+1} for a successor l = l′ + 1 > j_0: ℙ_l is ℵ_{l+1}-c.c. and the
remainder adds no ℵ_l-sequences; ℵ_{l+1} for a limit l: a short cofinal sequence would appear after some ℙ_{l′+1} of
dense size < ℵ_{l+1}; above, the ℵ_{δ+2}-c.c.; GCH by nice names. ∎

**Lemma 5.2 (handling conditions) [T 4.2]. PROVED modulo [LIT-IT]; refereed once (T-R1: (i), (ii), (iv), (v) HOLD;
(iii) HOLDS WITH FIX, "λ ≤ ω_i" made a hypothesis).**
- (i) *Factoring.* ℙ ≅ 𝕃_n ∗ ℍ̇_n, and ℍ̇_n is a level iteration on I_n over V^{𝕃_n}.
- (ii) *Mixing.* For an antichain 𝒜 ⊆ 𝕃_n and names ṡ_a (a ∈ 𝒜), ṡ_def for elements of ℍ̇_n there is an 𝕃_n-name ṡ*
  with a ⊩ ṡ* = ṡ_a and ṡ* = ṡ_def off 𝒜.
- (iii) *Coordinatewise lower bounds.* Let ⟨r_ζ : ζ < λ⟩ be descending, λ a limit, and suppose that for each i ∈ J,
  below r_λ↾i (defined by induction), either (1) the r_ζ(i) are eventually constant, or (2) λ ≤ ω_i, the X- and
  E-components form partial plays of the closure games of X_i, E_i in which the limit moves were given by fixed
  winning strategies Σ^X_i, Σ^E_i, and the C-components have a lower bound c_λ(i) given by an explicit rule. Then
  r_λ (the eventual value in case (1); (Σ^X_i(…), c_λ(i), Σ^E_i(…)) in case (2)) is a condition below all r_ζ.
- (iv) *Ground tops.* top_r(i) is the ℙ_i ∗ X_i-name for the top of the C-component of r(i); r has *ground tops T on
  I* if r↾(ℙ_i ∗ X_i) ⊩ top_r(i) = T(i) with T ∈ V. **Every r has an extension with ground tops on any I ⊆ J.**
- (v) *Raising.* If r has ground tops T on I and T′ ≥ T with T′(i) < ω_{i+1} limit, r↑T′ end-extends each C-component
  on I by intervals up to T′(i) ([F, Def 6.0]: C_α = (T(i), α) at limits α ∈ (T(i), T′(i)], C_{α+1} = {α}); it is a
  condition ≤ r with ground tops T′.

*Proof of (iv).* Let r_{m+1} ≤ r_m decide ⟨top_{r_m}(i) : i ∈ I⟩ = T_m ∈ V (a ≤ ℵ_{j_0}-sequence, Lemma 5.1(a)). The
T_m are non-decreasing. Apply (iii) at λ = ω: Σ's first limit move on X, E; on C at i ∈ I, the union if T_m(i) is
eventually constant, and otherwise the union plus the top sup_m T_m(i) with the ladder {T_m(i) : m < ω} of order type
ω, so no coherence is owed ([F, Lemma 6.1(a)]). r_ω has ground tops. ∎

**Theorem 5.3 (the capture tower after a level iteration) [T 4.3]. PROVED modulo [LIT-IT]; refereed once (T-R1:
HOLDS as written, apart from wording; it checked the density of good conditions, the Fact, the mixing, (I1)–(I3),
the ladder rule with name-valued points, the play lengths, q* ∈ ℙ, the tops, genericity, (e), names vs ground
objects).** Let ℙ be a level iteration for (δ, j_0) over V, G ℙ-generic, and C⃗^{(i)} (i ∈ J) the generic
C-sequences. Then **SCP_δ with base j_0** holds in V[G]: for every x ∈ H(Θ)^{V[G]} and g ∈ ∏_{i∈J} ω_{i+1} there are
M′_ν (ν < ℵ_δ) and t_ζ ∈ ∏_{i∈I_{bl(ζ)}} ω_{i+1} (1 ≤ ζ < ℵ_δ) such that, with M′^{(j)} = ⋃_{ν<ω_j} M′_ν and
χ(i) = sup(M′^{(i)} ∩ ω_{i+1}):
- (a) M′^{(j)} ≺ H(Θ)^{V[G]} for j ∈ J ∪ {j_0}; x, g ∈ M′_0; the M′_ν are ⊆-increasing with ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1};
  |M′_ν| = ℵ_{j_0} and ω_{j_0} ⊆ M′_ν on B_pre; |M′_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M′_ν on B_n;
- (b) cf χ(i) = cf ω_i and min C^{(i)}_{χ(i)} > g(i);
- (c) t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for ζ ≥ 1 and i ∈ I_{bl(ζ)};
- (d) ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′^{(n+1)} for n ∈ J and λ < ω_{n+1};
- (e) for n ∈ J, every A ∈ M′^{(n+1)}, A ⊆ ∏_{i∈I_n} ω_{i+1}, large-min-C cofinal on I_n, contains some t_ζ, ζ ∈ B_n.

*Proof.* The skeleton is [F, Lemma 9.2] with the base blocks of [COF] 10.6 and the names of [COF] 13.3. **The one
change:** [F] answers a task with one condition of the small part and needs the small part inside the models. Here a
task is answered by a **maximal antichain 𝒜 ⊆ 𝕃_b of answers, mixed into one high-part name**; this uses only Lemma
5.1(c). By Lemma 5.1(a), g ∈ V and capture witnesses are ground objects. Fix q ∈ ℙ and a name ẋ; we find in V
q* ≤ q, models M_ν and names ṫ_ζ such that q* forces (a)–(e) with M′_ν = M_ν[Ġ], t_ζ = ṫ_ζ^G. Fix names Σ^X_i, Σ^E_i of
winning strategies; all choices are ◁-least.

*Models.* M_0 = Sk(ω_{j_0} ∪ {q, ẋ, g, ℙ, ⟨Ċ^{(i)}⟩, ⟨Σ^X_i, Σ^E_i⟩}) ≺ H(Θ)^V; M_{ν+1} = Sk(M_ν ∪ {⟨M_η : η ≤ ν⟩});
M_{ω_n} = Sk(⋃_{ν<ω_n} M_ν ∪ ω_{n+1} ∪ {⟨M_η : η < ω_n⟩}) for n ∈ J; unions at the other limits. Then δ ⊆ M_0
(|δ| ≤ ℵ_{j_0}); the sizes are as in (a); M^{(j)} ≺ H(Θ)^V; χ(i) := sup(M^{(i)} ∩ ω_{i+1}) < ω_{i+1} has cofinality
cf ω_i.

*Bookkeeping* ([F, 9.2]). Every element of M^{(n+1)} is the task a_ζ of some ζ ∈ B_n (n ∈ J), every element of
M^{(j_0)} the task of some ζ ∈ B_pre ∖ {0}, and ⟨a_η : η ≤ ζ⟩ is definable from ⟨M_η : η ≤ ζ⟩. Tasks: (0, D), D ⊆ ℙ
dense; (1, f), f ∈ ∏_{i∈J} ω_{i+1}; (2, Ȧ, n), n ∈ J, Ȧ a name for a subset of ∏_{i∈I_n} ω_{i+1}. At a stage of block
b, a task (2, Ȧ, n) with n ≠ b is ignored.

*Invariants* for the descending r_ζ: (I1) for ζ ∈ B_n, r_ζ↾𝕃_n = r*_n := r_{ω_n}↾𝕃_n (the low part is frozen during
its block); (I2) r_ζ has ground tops top_ζ on I_{bl(ζ)}; (I3) r_ζ, top_ζ, ṫ_ζ lie in M_{ζ+1}, and the construction up
to ζ is definable from ⟨M_η : η ≤ ζ⟩ and parameters in M_0.

*Stage 0.* Take r ≤ q with ground tops T_0 on J (5.2(iv)), put γ_i = max(T_0(i), g(i)) + ω, raise to the tops γ_i,
add t_0(i) = γ_i + ω with C_{γ_i+k+1} = {γ_i + k} and C_{t_0(i)} = {γ_i + k : k < ω}, and raise to
top_1(i) = t_0(i) + ω. r_0 is the first of these conditions and r_1 the last.

*Stage ζ ≥ 1, ζ ∈ B_b.* Let r = r_ζ = (r*_b, r^{>b}) with ground tops top_ζ on I_b. (For b = pre, 𝕃 is trivial and a
maximal antichain is {∅}.) For an antichain 𝒜 and ground tops T_a (a ∈ 𝒜) let sup_𝒜 T(i) = sup_{a∈𝒜} T_a(i) + ω.
- **Fact.** If b ∈ J and 𝒜 ⊆ 𝕃_b is an antichain, then sup_𝒜 T(i) < ω_{i+1} for every i ∈ I_b: |𝒜| ≤ ℵ_{b+1}
  (Lemma 5.1(c)), and i ≥ b + 1, so ω_{i+1} ≥ ω_{b+2} is regular. *This is where the earlier obstruction disappears:*
  the block-level piece E_b, of size ℵ_{b+2}, lies inside 𝕃_b, and only its antichains are ever summed.
1. *Genericity* (a_ζ = (0, D)). Call a ≤ r*_b in 𝕃_b *good* if there are an 𝕃_b-name ṡ_a, a ground T_a on I_b and
   d_a ∈ D with a ⊩ ṡ_a ≤ r^{>b}, (a, ṡ_a) ≤ d_a, and (a, ṡ_a) with ground tops T_a. Good a are dense below r*_b
   (extend (a_0, r^{>b}) into D, then to ground tops). Take a maximal antichain 𝒜 of good conditions, T := sup_𝒜 T,
   ṡ* the mixture of the ṡ_a↑T (default r^{>b}↑T), and r := (r*_b, ṡ*).
2. *Height* (a_ζ = (1, f)). Raise r to ground tops > f(i) on I_b.
3. g_ζ(i) := top_r(i) + 1 for i ∈ I_b (ground).
4. *Capture* (a_ζ = (2, Ȧ, b), b ∈ J). Call a ≤ r*_b *good* if some ṡ_a with a ⊩ ṡ_a ≤ r^{>b} and (a, ṡ_a) with
   ground tops T_a satisfy either (case 1) (a, ṡ_a) ⊩ "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) on I_b",
   or (case 2) for some t_a ∈ V with T_a(i) > t_a(i) on I_b, (a, ṡ_a) ⊩ "ť_a ∈ Ȧ, ť_a ≥ g_ζ and
   min Ċ^{(i)}_{t_a(i)} > g_ζ(i) on I_b". Good a are dense below r*_b: if some extension of (a_0, r^{>b}) forces the
   case-1 statement, extend it to ground tops; otherwise some extension decides a witness t, which is a function on
   I_b, hence in V (5.1(a)); extend to ground tops and raise above t. Take a maximal antichain 𝒜 of good conditions,
   T := sup_𝒜 T, ṡ* the mixture of the ṡ_a↑T, r := (r*_b, ṡ*). In case 2 the C-component of ṡ_a(i) has its top above
   t_a(i), so it contains the ladder C_{t_a(i)}, and (a, ṡ_a) forces min C_{t_a(i)} > g_ζ(i).
5. *Default.* Let γ(i) := top_r(i). Under the case-1 members of 𝒜, and everywhere if step 4 did not act, add
   t^d(i) = γ(i) + ω with C_{γ(i)+k+1} = {γ(i) + k} and C_{t^d(i)} = {γ(i) + 2 + k : k < ω}, so
   min C_{t^d(i)} = γ(i) + 2 > g_ζ(i). ṫ_ζ is the 𝕃_b-name equal to t_a under each case-2 member a, and to t^d
   otherwise.
6. Raise every branch to the common ground tops top_{ζ+1}(i) := γ(i) + ω·2 on I_b. This is r_{ζ+1}.

In every case, for i ∈ I_b: (†) top_ζ(i) < g_ζ(i) ≤ ṫ_ζ(i) < top_{ζ+1}(i) is forced outright, and
min C^{(i)}_{ṫ_ζ(i)} > g_ζ(i) is forced by r_{ζ+1}↾(ℙ_i ∗ X_i); (I1) holds at ζ + 1 (only r^{>b} changed); (I3): 𝒜 ∈
M_{ζ+1}, |𝒜| ≤ ℵ_{b+1} and ω_{b+1} ⊆ M_{ζ+1}, so 𝒜 ⊆ M_{ζ+1} and all ṡ_a, d_a, t_a lie in M_{ζ+1}.

*Limits λ < ℵ_δ.* Use 5.2(iii). If λ ≤ ω_i, the X- and E-components get Σ's moves, and the C-component is the union
plus the top η_λ(i) = sup_{ζ<λ} top_ζ(i) = sup_{ζ<λ} ṫ_ζ(i) (by (†)) with the ladder
C_{η_λ(i)} = {ṫ_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit}. This is a ℙ_i ∗ X_i-name (𝕃_b ⊆ ℙ_i for i > b); it is
forced to be club in η_λ(i), its accumulation points are the η_{λ′}(i), and it coheres as in [F, 9.2], since
ṫ_ζ(i) < η_{λ′}(i) iff ζ < λ′ by (†). If ω_i < λ, coordinate i keeps the value frozen at stage ω_i. Coordinate i is
changed only at stages ≤ ω_i, so every play has length ≤ ω_i + 1, as 5.2(iii) needs. At λ = ω_n coordinate n is
finished and (I1) starts for block n.

*End and tops.* q* is the sequence of the frozen values; q* ∈ ℙ by 5.2(iii) and q* ≤ r_ζ ≤ q. The top of the
C-component of q*(i) is η_{ω_i}(i) = χ(i): each top_ζ(i) (ζ < ω_i) lies in M_{ζ+1} ⊆ M^{(i)}; conversely every
β ∈ M^{(i)} ∩ ω_{i+1} gives a task (1, f) in some M_ν, ν < ω_i, handled at a stage < ω_i of a block b with i ∈ I_b.
Also min C_{χ(i)} = t_0(i) > g(i).

*Verification.* Let q* ∈ G.
- *(M^{(n+1)}, ℙ)-genericity* (n ∈ J; for M^{(j_0)} the same with 𝕃 trivial). Let D ∈ M^{(n+1)} be dense and s ≤ q*.
  D is the task of some ζ ∈ B_n, with antichain 𝒜; s↾𝕃_n ≤ r*_n is compatible with some a ∈ 𝒜, say a′ ≤ s↾𝕃_n, a;
  a′ forces s^{>n} ≤ q*^{>n} ≤ r_{ζ+1}^{>n} ≤ ṡ_a↑T ≤ ṡ_a, so (a′, s^{>n}) extends s and (a, ṡ_a) ≤ d_a ∈ D ∩ M^{(n+1)}.
  So D ∩ M^{(n+1)} is predense below q*, M′^{(n+1)} := M^{(n+1)}[G] ≺ H(Θ)^{V[G]} and M′^{(n+1)} ∩ V = M^{(n+1)}; for
  limit j, M′^{(j)} = ⋃_{n<j} M′^{(n+1)}. Genericity never needs 𝕃_n ⊆ M.
- (a) as in [F, 9.2]; (b) from the tops, cofinalities being preserved.
- (c) By the ladder rule the points of C_{χ(i)} below t_ζ(i) are the t_{ζ′}(i) (ζ′ < ζ) and the η_{λ′}(i) (λ′ ≤ ζ),
  all ≤ top_ζ(i). So for ζ ≥ 1, t_0(i) = min C_{χ(i)} ≤ sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top_ζ(i) < g_ζ(i) < min C_{t_ζ(i)},
  i.e. t_ζ(i) ∈ N^{LHR,i}_{χ(i)}.
- (d) ⟨ṫ_ζ : ζ < λ⟩ ∈ M_{λ+1} ⊆ M^{(n+1)} for λ < ω_{n+1}.
- (e) Let A = Ȧ^G with Ȧ ∈ M^{(n+1)} large-min-C cofinal on I_n. (2, Ȧ, n) is the task of some ζ ∈ B_n; its 𝒜 is
  maximal below r*_n = q*↾𝕃_n ∈ G↾𝕃_n, so some a ∈ 𝒜 is in G↾𝕃_n, and (a, ṡ_a) ∈ G. Case 1 would contradict
  cofinality at f = g_ζ. So a is a case-2 member and t_ζ = t_a ∈ A. ∎

*Remarks [T 4.3 (1)–(5)].* (1) [COF] 13.3 runs the same skeleton for products of C-adders, where the small part fits
the models and single answers suffice. (2) The bad coordinate of the earlier attempt was i = n + 1 and the bad piece
E_n; E_n lies in 𝕃_n, before C_{n+1}. (3) The ladders at i ∈ I_n are names over 𝕃_n, which comes earlier, so no ladder
depends on a later generic. (4) Nothing uses that E_i comes from [Elc26]: any (ω_i+1)-strategically closed,
ℵ_{i+2}-c.c. piece of dense size ℵ_{i+2} after each C_i, and any (ω_i+1)-strategically closed X_i of dense size
ℵ_{i+1} before it, is allowed. (5) **No captures in B_pre:** clause (e) is claimed only for n ∈ J. So this SCP gives
no block-0 captures (unlike the product model of [F]); everything below uses captures only in blocks n ∈ J.

**Corollary 5.4 (Theorem D and the label layer after a level iteration) [T 4.4]. PROVED modulo LIT-ρ, LIT-LHR, [E 8.2]
and [COF 10.5–10.6, 6.4–6.8, 5.4, 1.3] (the proof re-runs [COF 10.5–10.6] over V[G] and is outlined here);
refereed once (T-R1: HOLDS WITH FIX, citations).** In the setting of Theorem 5.3, let P^η be computed in
V[G]. In V[G][P^η]: χ(N_η) = η⁺; [COF]'s Corollary 6.8 (the rows of Theorem B with targets and commitments (W)) holds;
and Row wins the label layer of 𝔊_η.

*Proof.* [COF] Theorem 10.5 (proof 10.6) over V[G] in place of the product model. That proof uses of its ground: GCH
and cardinals (Lemma 5.1(d)); □_η, generic from P^η ([F, Lemmas 5.1–5.2], [COF 5.4]); G^{(i)}↾β countably chromatic
(LIT-LHR in V[G], since C⃗^{(i)} is ⊑-coherent on a regular cardinal); and SCP_δ with base j_0 (Theorem 5.3). P^η adds
no sequences of length ≤ η, and χ(N_η) ≤ η⁺ by GCH. ∎

*Single-level capture.* [T 9.1] (SCP_m⁺ after a level iteration, m = j_0 or a successor; PROVED modulo [LIT-IT];
refereed once, T-R2: HOLDS) and [T 9.2] (Theorem R_m and level-exact ¬(K) in 𝔻4) are the single-level analogue,
with [F, 6.4]'s skeleton; the low part at level m is ℵ_{m+1}-c.c. Nothing below depends on them.

## 6. The label layer at every singular

### 6.1 Non-fixed points

**Lemma 6.1 [T 5.1]. Refereed once (T-R1: HOLDS).** Let η = ℵ_δ be singular and not a fixed point, and j_0 any base
(e.g. j_0 = β + 1 where |δ| = ℵ_β; β < δ since ℵ_δ > δ). Then W_η = V[G] for a level iteration for (δ, j_0) over the
model V of 𝔻4 after the levels ≤ ℵ_{j_0}.

*Proof.* The levels strictly between ℵ_{j_0} and η are exactly the ω_{i+1}, i ∈ [j_0, δ); no Q(τ) lies among them
(all are in 𝒬); (LI1)–(LI3) hold by §3.3 and Setting 5.0. ∎

**Corollary 6.2 (the label layer at non-fixed points in 𝔻4) [T 5.2]. PROVED modulo Corollary 5.4's list and the
profiles; refereed once (T-R1: HOLDS WITH FIX, the survival argument replaced).** At every singular non-fixed-point η:
W_η[P^η] ⊨ χ(N_η) = η⁺; [COF] Cor 6.8 holds there; both survive to W_η[P^η × R^η] and to W_η⁺, and so does every
winning strategy of Row.

*Proof.* The first two items are Lemma 6.1 and Corollary 5.4. Survival: an η-colouring of N_η is an η⁺-sequence, so
"no new η-sequences" is not enough. Use the *play argument* ([ELC 6.2]; as in Lemma 2.8): if r_0 forces that ċ is a proper
colouring of N_η (or of H) with ≤ η colours, decide ċ(v_α) at move α + 1 of a play of the η⁺-closure game, II playing
at limits; the decisions along one descending play are compatible, so this gives a proper colouring in W_η[P^η], a
contradiction. So χ(N_η) = η⁺ and χ(H) > η survive C(η⁺) ∗ A(η⁺) (η⁺-strategically closed). [COF] 6.8(a) is re-derived
from χ(H) > η, and 6.8(b) and □_η are absolute. Row's strategies survive by Lemma 2.8. R^η is < η⁺-closed in
W_η[P^η], so the same play argument carries everything to W_η[P^η × R^η] and then to W_η⁺. ∎

### 6.2 Fixed points of countable cofinality

At a fixed point there is no base ((β1) fails), and [F]'s rows (Theorem B) break: the limit blocks accumulate
agreement. Our notes [COF] §§12–13 replace them by *windowed rows*: blocks P_b (b ∈ (s_0, η)) copy only a window
[ω_{st(b)}, ω_b) of earlier codes, where the *window start* st(b) < b satisfies a counting condition, and a *window
design* (injections π_b with pairwise disjoint ranges (D1) and alignment U(l) := sup{b : st(b) < l} < η (D2)) gives
agreement ≤ ℵ_{U(l)+1} < η on edges of level l ([COF 12.10, 13.7]; refereed there, C-R2–R4, C-R6). Window designs
exist iff cf η = ω and η is not a limit of weakly inaccessibles ([COF 13.8]; C-R6). The graph is H^{(J,η)} with the
property (A′) of [COF 13.2] (C-R5). In 𝔻4 the capture side is redone over the levels.

**Setting 6.3 [T 10.0, 10.7].** η ∈ F. A level iteration on J is as in Setting 5.0 with δ := η; in 𝔻4, W_η = V[G]
with V the model after the levels ω_{i+1}, i ≤ s_0, and G generic for the levels on J.
- *η not a limit of fixed points* [T 10.0]: s_0 := sup(F ∩ η) < η, j_0 = s_0 + 1, segments S_m = [j_m, ω_{j_m}] with
  j_{m+1} = ω_{j_m} + 1, and J = [j_0, η) = ⊔_m S_m. Here J contains no fixed point.
- *η a limit of fixed points* [T 10.7, 12.3]: any s_0 < η with no weakly inaccessible in (s_0, η) (over L⁻, s_0 = 0
  at cf η = ω; s_0 ∈ [cf η, η) at cf η > ω, §6.3), and J = (s_0, η), layered by the segments of [COF 13.14] as in
  [T 10.6]. Now J **contains fixed points** x, and at such a coordinate ℙ_x has antichains of size x⁺
  ([T 10.6]); Theorem 6.4 handles these coordinates by name tops.

**Theorem 6.4 (SCP at fixed points after a level iteration) [T 10.3, 10.7]. PROVED modulo [LIT-IT], [T 10.2–10.3,
10.6–10.7] (the layered tops, the name tops at fixed-point coordinates and the play lengths are proved there and
only outlined here) and [COF 12.10, 13.2, 13.12, 13.16 (N1)–(N6)] (refereed there, C-R8, C-R10); refereed once (T-R2:
HOLDS WITH FIX, the (†) clause on case-2 branches and the play lengths).** Let η ∈ F with cf η = ω and (s_0, η) free
of weakly inaccessibles (automatic over L⁻), J = (s_0, η), and ℙ a level iteration on J over V ⊨ GCH. Then V[G]
satisfies the capture conclusion of [COF] 13.16 (SCP with layered witnesses, fixed-point coordinates included, with
name-valued tops there).

*Proof outline* (the full proof is [T 10.2–10.3, 10.6–10.7]). Theorem 5.3's proof with three changes.
(i) *Layered ground tops at segment starts* [T 10.2]: j_m is a successor and ℙ_{j_m} is ℵ_{j_m+1}-c.c., so the
ω-fusion of Lemma 5.2(iv) can be run inside V^{𝔹_k} on the remainder with I = L_k; this dissolves the obstruction
found at segment starts. (ii) *Fixed-point coordinates* [T 10.6–10.7]: at a singular fixed point x, ℙ_x has an
antichain of size x^{cf x} = x⁺ (a product of ground antichains of the C-adders at successor coordinates cofinal in
x, [T 10.6]), so a top name at x can have ℵ_{x+1} values over the low part and the layered ground-tops bound of (i)
is not available at x. So at x the tops stay names: in steps 1 and 4 the common top sup_𝒜 T is formed only at
non-fixed coordinates, and at x the 𝕃_b-mixture of the name tops is used instead; the tops top_ζ(x) are
ℙ_x ∗ X_x-names in M_{ζ+1}, the relations between them are forced outright and those with a case-2 witness by
r_{ζ+1}↾(ℙ_x ∗ X_x); the limit rule, the names g(x), g_ζ(x) and the default above the name top are
[COF 13.16 (N1)–(N4)], and top(q*(x)) = χ(x) by (N6). (iii) *Long layer decisions* [T 10.7 (N7)]: [COF] 13.12's
fusion along segments of order type θ > ω; each layer decision is a separate Σ-play of length ≤ m(i) + 1 ≤ ω_i + 1
(the referee's fix: the earlier count c_i·ω_i failed at a fixed point x with m(x) = x). ∎

**Corollary 6.5 (the label layer at fixed points of cofinality ω in 𝔻4) [T 10.4, 10.8]. PROVED modulo LIT-ρ,
LIT-LHR, [E 8.2], [LIT-IT], Theorem 6.4, [T 10.1] and [COF 12.10, 13.2, 13.4, 13.7, 13.8(c), 13.11, 13.17] (refereed
there; the proof re-runs [COF 13.17] over W_η and is outlined here); refereed once (T-R2: HOLDS).**
In 𝔻4 over L⁻, at every fixed point η of countable cofinality: W_η[P^η] ⊨ χ(N_η) = η⁺; Row wins the label layer of
𝔊_η there; W_η ⊨ ¬(K) at η; these survive to W_η⁺.

*Proof.* Run [COF] Theorem 13.17's proof (13.4 if η is not a limit of fixed points) over W_η = V[G], with Theorem
6.4 for the SCP, Lemma 5.1-type model facts [T 10.1] for cardinals and GCH (at each fixed-point coordinate x the
arithmetic uses that x is singular, true over L⁻), and LIT-LHR in W_η. The rows (13.7, 13.8(c)), (A′) (13.2) and
Raise (13.11) concern P^η over the ground and are unchanged; □_η holds in W_η[P^η], and L⁻'s □_η survives to W_η
(needed for CI_η). Survival to W_η⁺ as in Corollary 6.2. ∎

**Corollary 6.6 (set forcing over L below φ_ω and φ_{ω1}) [T 10.5, 10.9]:** see Corollary 9.4.

### 6.3 Fixed points of uncountable cofinality

**Remark 6.7.0 (why windows fail at cf η > ω) [COF 14.0]. PROVED; refereed (C-R11).** Let η ∈ F with cf η = θ > ω, and
st(b) < b for limits b ∈ (s_0, η). Then there are a successor l and θ limit ordinals b, cofinal in η, with
st(b) < l ≤ b. *Proof.* Take c: θ → (s_0, η) continuous, increasing and cofinal with values in F. For limit ν,
g(ν) := min{ν′ : st(c_ν) < c_{ν′}} < ν; by Fodor g is constant, = ν_0, on a stationary set; put l = c_{ν_0} + 1. ∎ A
block with st(b) < l ≤ b is uncontrolled for edges of level l. So blocks at stationarily many points must be
controlled for every level ≤ b, as [F]'s full blocks pred_b(v) are; duplication is harmless on θ < η blocks.

**Definition 6.7.1 (hybrid design) [COF 14.1].** For η ∈ F and s_0 < η: blocks P_pre (size ℵ_{s_0+1}) and P_b
(b ∈ B = (s_0, η), size ℵ_{b+1}) partitioning η; a set Z ⊆ B of *full* blocks; window starts s_0 ≤ st(b) < b for
b ∉ Z; injections π_b into the earlier blocks, with domain [ω_{st(b)}, ω_b) for b ∉ Z and ω_b for b ∈ Z; such that
(D1) the ranges are pairwise disjoint, (D2) U(l) := sup{b ∈ B ∖ Z : st(b) < l} < η for every successor l, and
(D3) |Z| < η. For b ∈ Z, X_b(v) := pred_b(v) and h′_v(b) := ht_b(v); an edge of level l is aligned at b ∈ Z if l ≤ b.
(A′): each H′_b↾{w : h′_w(b) ≤ ζ} (aligned edges) is countably chromatic.

**Theorem 6.7 (rows from a hybrid design) [COF 14.2]. PROVED modulo LIT-ρ, [F, 4.1(iii)] and [COF 12.3, 12.8, 12.10];
refereed once (C-R11: no error; fix 3,
the absorption step, applied).** Let η ∈ F, □_η with walk ρ, a hybrid design, and H on η⁺ with (A′). Then there is
Φ: η⁺ → ω^η such that every edge {u, v} of level l has Φ(u) ≠ Φ(v) and
|agree(Φ(u), Φ(v))| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l), U′(l) = U(l) if l > s_0 and s_0 otherwise. So Φ maps H into N_η.

*Proof.* Φ(v)↾P_pre ≡ 0. For b ∈ B, with R_b(v) = Φ(v)↾P_b and d^b_ζ a proper ω-colouring of
H′_b↾{w : h′_w(b) ≤ ζ}: R_b(v)(ζ) = 2·Φ(v)(π_b(ρ̄(ξ, v))) + 1 if ζ < h′_v(b), with ξ the ζ-th element of X_b(v); and
R_b(v)(ζ) = 2·d^b_ζ(v) otherwise. This is defined, since ρ̄(ξ, v) lies in dom π_b ([COF 12.8] for b ∉ Z; [F, 4.1(iii)]
for b ∈ Z) and π_b points to earlier blocks. Fix an edge u < v of level l, A = agree(Φ(u), Φ(v)) and
Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}; ρ̄(u, v) < ω_l, so |Inc| < ℵ_l by LIT-ρ (a).
- *Uncontrolled part A_0:* P_pre and the blocks b < l (total ≤ ℵ_{s_0+1} + ℵ_l); the misaligned windowed blocks
  (b ∉ Z, b ≥ l, st(b) < l), which lie in [l, U(l)] if l > s_0 and do not exist otherwise (total ≤ ℵ_{U(l)+1}); and in
  each full block b ≥ l the positions whose element of pred_b(u) lies in Inc (≤ |Z|·ℵ_l in all). The term
  ℵ_{s_0+1} + ℵ_l is absorbed: if l ≤ s_0, U′(l) = s_0; if l > s_0 and l ∉ Z, st(l) < l gives U(l) ≥ l; if l ∈ Z,
  |Z|·ℵ_l ≥ ℵ_l.
- *Aligned windowed blocks:* as in [COF 12.10]: above both heights the d-colours differ; between them parity differs;
  below h′_u(b) the ζ-th elements coincide with the same code, and the values agree iff π_b(code) ∈ A.
- *Full blocks b ∈ Z, b ≥ l:* ρ(u, v) < ω_l ≤ ω_b, so u <_b v and pred_b(u) = pred_b(v) ∩ u. Above s_v the d-colours
  differ ({u, v} ∈ H′_b); on [s_u, s_v) parity differs; for ζ < s_u with ξ ∉ Inc, ρ̄(ξ, u) = ρ̄(ξ, v) by LIT-ρ, and the
  values agree iff π_b of that code is in A; ξ ∈ Inc is in A_0.
- *Copy map:* on A ∖ A_0, f(b, ζ) = π_b(ρ̄(ξ, u)) lies in A and in a strictly earlier block, and f is injective
  (within a block since ζ ↦ ξ and ρ̄(·, u) are injective; across blocks by (D1)). [COF 12.3] then gives
  |A| ≤ ℵ0·|A_0| < η (η a limit cardinal; U′(l), |Z|, l < η). ∎

(The upper-range clause R_b(v)(ζ) = 2·d^b_ζ(v) is the Erdős–Hajnal map of a graph whose initial pieces are countably
chromatic into an agreement graph, [EH66] as stated in [To11, Thm 8.2]; [F, Theorem 4.2] uses it in the same way.)

**Lemma 6.8 (hybrid designs exist) [COF 14.3]. PROVED modulo [COF 13.8(c)]'s Claim; refereed once (C-R11: no error;
fix 4, Z = nonzero limits).**
If η ∈ F, s_0 ∈ [cf η, η) and (s_0, η) contains no weakly inaccessible, there is a hybrid design with base s_0 and
|Z| ≤ cf η (Z = ∅ if cf η = ω).

*Proof* (θ = cf η > ω). F ∩ η is club in η (closed by continuity; unbounded since α ↦ sup_n ℵ^{(n)}_α stays below η
when cf η > ω). Fix c: θ → F ∩ (s_0, η) increasing, continuous, cofinal; Z := {c_ν : ν a nonzero limit}. Intervals
I_{−1} = (s_0, c_0], I_ν = (c_ν, c_{ν+1}]; write I_ν = (a_ν, y_ν] (so a_{−1} = s_0, y_{−1} = c_0, and a_ν = c_ν,
y_ν = c_{ν+1} for ν ≥ 0). B is their disjoint union with Z. *Window starts:* on the fixed points in
I_ν, [COF 13.8(c)]'s Claim gives st with a_ν ≤ st(x) < x and |{x : st(x) ≤ j < x}| ≤ |j| + ℵ0; on the other blocks of
I_ν, st as in 13.8(c) from the last fixed point below. *(D1):* the demands on P_j (s_0 ≤ j < η) come from b = j + 1,
from at most ℵ_{j+1} non-fixed limits, from ≤ |j| + ℵ0 windowed fixed points of the interval containing j, and from
the ≤ θ full blocks above j; since θ ≤ s_0 ≤ j there are ≤ ℵ_{j+1} demands of size ≤ ℵ_{j+1}, and P_j is split among
them; for z ∈ Z, ω_z = [0, ω_{s_0+1}) ⊔ ⊔_{s_0<j<z} [ω_j, ω_{j+1}) is covered once. *(D2):* for a successor l ∈ I_ν,
every windowed b with st(b) < l lies in an interval I_{ν′} with ν′ ≤ ν, so U(l) ≤ y_ν < η. *(D3):* |Z| ≤ θ < η. ∎

**Theorem 6.8′ (the label layer at fixed points of uncountable cofinality in 𝔻4) [T 12.1–12.5, 12.7; COF 14.4].
PROVED modulo LIT-ρ, LIT-LHR, [E 8.2], [LIT-IT], Theorem 6.7, Lemma 6.8, [T 12.1–12.7] (outlined here) and
[COF 13.11–13.12, 13.16, 14.4] (refereed there); refereed (T-R3: HOLDS; 12.5 and 12.7 WITH FIX; C-R11: no error).** In 𝔻4 over L⁻, let η ∈ F with θ = cf η > ω, s_0 ∈ [θ, η),
J = (s_0, η), W_η = V[G] with G generic for the level iteration on J. Then W_η[P^η] ⊨ χ(N_η) = η⁺ and Row wins the
label layer there; W_η ⊨ ¬(K) at η; all of this survives to W_η⁺.

*Proof.* The ingredients, with their sources:
- *Window starts at any cofinality* [T 12.1] (PROVED; T-R3, every step checked): if (a, y] (y ∈ F) contains no weakly
  inaccessible, there is st on F ∩ (a, y] with st(x) < x and N(j) ≤ |j| + ℵ0. The capture side uses the design only
  through st (the referee found no hidden use of cf η = ω) [T 12.0].
- *SCP at every fixed point below the least weakly inaccessible* [T 12.3] (T-R3: HOLDS): Theorem 6.4's proof with st
  from [T 12.1].
- *Theorem D for H at every such fixed point* [T 12.4] (T-R3: HOLDS): χ(H^{(J′,η)}) > η in W_η[P^η] for every J′ ⊆ J,
  by [COF]'s staircase, diagonal ladder and [COF] Theorem 6.6 over this SCP.
- *Plug-in* [T 12.5] (T-R3: HOLDS WITH FIX): a map Φ on H′ ⊇ H^{(J,η)} with agreement < η gives χ(N_η) = η⁺ (in
  W_η[P^η], W_η, W_η⁺), ¬(K) at η, and the label layer in [COF, Cor 1.3]'s sense, from χ(N_η) > η, CI_η and GCH.
- *The rows* [T 12.7, item 3]: Theorem 6.7 with Lemma 6.8's design, built in W_η[P^η] from P^η's generic □_η; (A′)
  for full blocks z ∈ Z holds because w ↦ ht_z(w) maps H′_z↾{w : h′_w(z) ≤ ζ} into G^{(z)}↾(ζ+1), countably chromatic
  by LIT-LHR ([COF 14.4] item 2). L⁻'s □_η serves only for CI_η.
- The bound 14.3′ (ℵ_{c_{ν+1}+1} for l ∈ I_ν) is < η. Survival to W_η⁺ is Corollary 6.2's play argument. ∎

### 6.4 The chain

**Theorem 6.9 (the label layer at every singular in 𝔻4 over L⁻) [T 12.8]. PROVED modulo LIT-ρ, LIT-LHR, [E 8.2],
[LIT-IT], and the lists of Corollaries 6.2, 6.5 and Theorem 6.8′, including the [COF] and [T] items cited in §§6.1–6.3
(all refereed there); refereed (T-R3: HOLDS WITH FIX, wording; C-R11 for [COF] §14).** In 𝔻4 over L⁻, at every singular η: W_η[X_{η⁺}] ⊨ χ(N_η) = η⁺ and the label layer holds
there (in [COF, Cor 1.3]'s sense), it survives to W_η⁺, and ¬(K) holds at η in W_η.

*Proof.* Over L⁻ every singular η is exactly one of: not a fixed point (Corollary 6.2, through R^η by its last
sentence); a fixed point of cofinality ω (Corollary 6.5); a fixed point of uncountable cofinality (Theorem 6.8′).
There are no weakly inaccessibles in L⁻, so the hypotheses "(s_0, η] has no weakly inaccessible" hold with s_0 = 0,
and s_0 ∈ [θ, η) can be chosen at cf η = θ > ω. ∎

So in 𝔻4 the open hypotheses of the global theorem are the **upper layers** of 𝔊^{T,W}_η. The 𝔖^{0,T} layer is proved
at every singular: at non-fixed points (§7.3), at fixed points of countable cofinality (§7.5) and at fixed points of
uncountable cofinality (§7.6). At fixed points the full game also needs [COF] 6.8(b)-type targets and commitments for
the windowed and hybrid rows: these are proved in §8.5 (Corollary 8.9), but without level-exact windows on all
H-targets.

## 7. The free coordinate and 𝔖^{0,T}

### 7.1 Setting

**Definition 7.1 (𝔖^{0,T}_η at any singular η) [FR 1.1].** λ steps. At step a Row plays z_a: D_a → ω and T_a ⊆ a;
Opponent plays k_a < η. Row wins at a if some b ∈ T_a with k_b = k_a has J_ba = ∅, or for some infinite cardinal
μ < η, |{b ∈ T_a : k_b = k_a, |J_ba| ≤ μ}| > μ. Every Row win below uses μ = ℵ_m with ℵ_m a successor cardinal, so it
is a win under every reading of "some μ". At ℵ_ω this is [G5]'s 𝔖^{0,T}. By Theorem 7.14 (Theorem M at every singular
when no weakly inaccessible lies below η, so in L⁻ and 𝔻4), it is the right game: a Row win in 𝔊^{T,W}_η gives Row
wins in every 𝔖^{υ,T}_η.

**Setting 7.0 [FR F.0].** δ a non-fixed-point limit, η = ℵ_δ, λ = η⁺, j_0 a base, J, I_m, lev*, blocks as in §2.4,
J* = successors in (j_0, δ); for κ < η, **n_0(κ)** is the least n ∈ J with κ < ω_n (it is j_0 or a successor). A
*good ground* W ⊨ ZFC + GCH has a well-order ◁ and ⊑-coherent C⃗^{(i)} on ω_{i+1} (i ∈ J) with C_{α+1} = {α} such that
(G1) each G^{(i)}↾β is countably chromatic (LIT-LHR) and (G2) SCP_δ with base j_0 holds ((a)–(e) of Theorem 5.3).
Examples: [COF] 10.6's product models, and V[G] for a level iteration, in particular W_η of 𝔻4 (Lemma 6.1).
- P = P^η over W; H = H^{(J,δ)} with the colourings d^i_ζ of [COF 10.2]; **R = R^η** as in §3.3 (|R| = λ under GCH).
- c^{(m)}_ζ (m ∈ J*, ζ < ω_{m+1}) is the ◁-least proper ω-colouring of G^{(m)}↾ζ. In W[G_P × G_R], π_m: λ → ω_{m+1}
  is the union of the m-components (total by density), and **E^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 1 for ζ > π_m(v), and 0
  otherwise.**

**Lemma 7.2 (free data with a base) [FR F.1]. PROVED modulo LIT-ρ, [E 8.2] and [COF 10.2] (the rows it modifies);
refereed once (F-R1: HOLDS).** Assume
□_η, H on λ with (A_J) and colourings d^i_ζ, I ⊆ J, and arbitrary E^m: λ → ω^{ω_{m+1}} (m ∈ I). Let Φ^E be [COF]
Theorem 10.2's rows (blocks P_0 of size ℵ_{j_0} and P_i, i ∈ J; Φ(v)↾P_0 ≡ 0; injections π_i: ω_i → P_{<i}), changed
only in the upper range of the blocks m ∈ I: R_m(v)(ζ) = 2·⟨d^m_ζ(v), E^m_v(ζ)⟩ for ht_m(v) < ζ < ω_{m+1}. Then:
- (a) every H-edge {u, v} has Φ^E(u) ≠ Φ^E(v) and |agree(Φ^E(u), Φ^E(v))| ≤ ℵ_{lev*(u,v)};
- (b) if x < α is an H-edge with lev(x, α) = m + 1, m ∈ I, and S_{xα} := {ζ > max(ht_m(x), ht_m(α)) :
  d^m_ζ(x) = d^m_ζ(α), E^m_x(ζ) = E^m_α(ζ)} has size ≤ ℵ_m, then |agree(Φ^E(x), Φ^E(α))| ≤ ℵ_m and the realisation
  window has |J_{xα}| ≤ ℵ_m.

*Proof.* For an edge u < v write A_i = agree(R_i(u), R_i(v)) and A_{<i} the union over the earlier blocks. In a block
i ∈ J with ρ(u, v) < ω_i, u <_i v and {u, v} ∈ H_i, so the upper range contributes nothing (the d-colours differ, hence
so do the pairs), the middle range (ht_i(u), ht_i(v)] is even against odd, ζ = ht_i(u) is one point, and the lower
range is the copy clause; so |A_i| ≤ |Inc| + 1 + |A_{<i}| as in [COF] 5.2, with
Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}. (a) With l = lev*(u, v): |A_{<l}| ≤ ℵ_l; for i ≥ l, |Inc| < ℵ_l by LIT-ρ (a);
by induction |A_{<i}| ≤ ℵ_l, using at limits |i| ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_l; and the rows differ at block l above ht_l(v).
(b) lev* = m + 1. Below block m: ≤ ℵ_m. Block m: ≤ ℵ_m coordinates up to max(ht_m(x), ht_m(α)), and above both heights
agreement means ζ ∈ S_{xα}. Blocks i > m: ρ(x, α) < ω_{m+1} ≤ ω_i, |Inc| ≤ |ρ̄(x, α)| + ℵ0 ≤ ℵ_m, and induction gives
|A_{<i}| ≤ ℵ_m, at limits because |i| ≤ ℵ_{j_0} ≤ ℵ_m — **this is where m ≥ j_0 is used**. Window: the rows are
z_a(c, ξ) = ⟨Φ^E_a(ψ_a(c)), Φ^E_a(ξ)⟩; as in [G5, Prop 8.3] and [COF] 6.8(a), J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A with
|Δ′| ≤ |ρ(x, α)| + ℵ0 ≤ ℵ_m, so |J_{xα}| ≤ ℵ_m. ∎

*The case used.* With E^m as in Setting 7.0 and {π_m(x), π_m(α)} ∈ G^{(m)}: for ζ > max(π_m(x), π_m(α)),
c^{(m)}_ζ properly colours G^{(m)}↾ζ, so E^m_x(ζ) ≠ E^m_α(ζ). Hence S_{xα} ⊆ max(π_m(x), π_m(α)) + 1 and (b) applies.

**Lemma 7.3 (chromatic choice) [GS 8.7, 8.17]. PROVED; ZFC; refereed (GS-R3 for 8.7; GS-R6: CORRECT for 8.17).** Let G
be a graph on a set Z of ordinals, μ a cardinal, V: Z → P(μ), and S = {θ : V(θ) ⊄ ⋃{V(β) : β ∈ N_G(θ) ∩ θ}}. Then
b(θ) = min(V(θ) ∖ ⋃{V(β) : β ∈ N_G(θ) ∩ θ}) properly colours G↾S into μ. So if D ⊆ Z and χ(G↾D) > μ, some θ ∈ D has
V(θ) ⊆ ⋃{V(β) : β ∈ N_G(θ) ∩ θ ∩ D}; in particular (all neighbours) some θ* has V(θ*) ⊆ ⋃_{β∈N(θ*)} V(β).

*Proof.* If d < e in S are adjacent with b(d) = b(e) = κ, then κ ∈ V(d) with d ∈ N_G(e) ∩ e, contradicting the choice
of b(e). For the consequence apply this to G↾D: if every θ ∈ D failed the inclusion, S would be D. ∎

**Lemma 7.4 (the chromatic input comes from the tower) [FR F.2]. PROVED, from (G2) alone; GCH not used; refereed once
(F-R1: HOLDS, "could not break it").** Let W ⊨ ZFC satisfy SCP_δ with base j_0 for ⊑-coherent C⃗^{(i)} with
C_{α+1} = {α}, and m ∈ J*, m = n + 1 with n ∈ J. Then χ^W(G^{(m)}) > ℵ_m.

*Proof.* Let c: ω_{m+1} → ω_m; we find a monochromatic edge. Write C = C⃗^{(m)} and S_k = c⁻¹(k).
- *Thin colours.* k is thin if some f_k < ω_{m+1} has: no β ∈ S_k has β ≥ f_k and min C_β > f_k. There are ≤ ℵ_m thin
  colours, so f* := sup of the f_k (k thin) is < ω_{m+1}.
- *A non-thin colour at the top.* Apply (G2) with x = c and g(m) = f*, g(i) = 0 otherwise. |M′^{(m)}| = ℵ_m, so
  χ(m) < ω_{m+1}; by (b), min C_{χ(m)} > f*, so χ(m) > f*. k := c(χ(m)) is not thin: otherwise β = χ(m) would have
  β ≥ f_k and min C_β > f_k.
- *The set to capture.* A = {t ∈ ∏_{i∈I_n} ω_{i+1} : c(t(m)) = k} (m ∈ I_n). It is large-min-C cofinal on I_n: given
  f, take β ∈ S_k with β ≥ f(m) and min C_β > f(m) (k is not thin), t(m) = β, and t(i) = f(i) + 2 elsewhere, since
  min C_{f(i)+2} = f(i) + 1. And A ∈ M′^{(n+1)}: it is definable from c, k, n, m, δ; c ∈ M′_0; δ = sup dom g with
  g ∈ M′_0 and ω_{j_0} ⊆ M′^{(j_0)}, |δ| ≤ ℵ_{j_0}, so δ ⊆ M′^{(n+1)}; k < ω_{n+1} ⊆ M′_ν for ν ∈ B_n; and M′^{(n+1)}
  is elementary.
- *Capture.* By (e) at block n, some t_ζ ∈ A with ζ ∈ B_n; by (c), t_ζ(m) ∈ N^{LHR,m}_{χ(m)}. So t_ζ(m) < χ(m) are
  adjacent in G^{(m)}, and both have colour k. ∎

This removes an earlier input (χ(G^{(m)}) = ℵ_{m+1} in L[K], [O2] O8.4) and gives the chromatic hypothesis of the
choice in every good ground, with no appeal to killers. It needs (e) at block n = m − 1, hence m ∈ J*.

**Lemma 7.5 (transfer) [FR F.3; GS 8.8.0]. PROVED; refereed (F-R1: HOLDS; GS-R4 for 8.8.0).**
- (a) For every v < λ and m ∈ J*, the conditions with v in their domain are dense in R, and the m-components of the
  generic are compatible, so π_m: λ → ω_{m+1} is a total function in W[G_P × G_R].
- (b) R is < λ-closed and |R| = λ. P adds no sequences of length ≤ η, so R^{W[G_P]} = R and P × R ≅ P ∗ Ř. P × R is
  (η+1)-strategically closed (P's strategy on the first coordinate, unions on the second) and of size λ, so it
  preserves cardinals, cofinalities and GCH; ρ, <_i, h_v, lev, H, G^{(i)}, d^i_ζ, c^{(m)}_ζ and H(λ) are as in W[G_P].
- (c) If W′ ⊆ W″ have the same H(λ) and λ = η⁺ in both, an Opponent winning strategy in 𝔖^{0,T}_η in W′ still wins
  in W″. So a Row win with fixed moves in W″ shows that Opponent has no winning strategy in W′. (Positions and "Row
  wins at a" are elements or properties of H(λ); a play in W″ following σ and won by Row at a has its position at
  a + 1 in W′, where it can be continued by σ. Against fixed moves an Opponent strategy is a labelling.)
- (d) Fixed Row moves that win 𝔖^{0,T}_η in W′ still win after any λ-strategically closed forcing S: given
  s_0 ⊩ "k̇: λ → η and Row never wins", play the closure game, deciding k̇(a) at a + 1; the decided k* ∈ W′ loses at
  some a, and s_{a+1} forces k̇↾(a+1) = k*↾(a+1), a contradiction.

### 7.2 Stabilisation

*Conventions [GS 8.8].* Conditions of P × R are q = (q^P, q^R), γ_q := γ_{q^P}. A *level-m triple* is t = (q, y, g)
with y ≤ γ_q a node and g ∈ ∏_{i∈I_m} ω_{i+1}; (r, y′, g′) ≤_m (q, y, g) iff r ≤ q, y ≤_{m+1} y′ and g′ ≥ g on I_m
(transitive, since <_{m+1} is a tree order by LIT-ρ (b)). F from triples to P(ω_m) is *monotone* if t′ ≤_m t implies
F(t′) ⊆ F(t); t is *stable* for F if F(t′) = F(t) for all t′ ≤_m t. Stability is hereditary.
For m ∈ J* and β < ω_{m+1}, **V^m_t(β)** is the set of k < ω_m such that some r ≤ q and v satisfy y <_{m+1} v ≤ γ_r,
min C^{(i)}_{h_v(i)} > g(i) on I_m, r ⊩ ċ(v) = k, and v ∈ dom r^R with r^R(v)(m) = β. These are monotone, and
U_m := ⋃_β V^m(β) is [COF]'s colour set at level m.

**Lemma 7.6 (parametrised stabilisation) [GS 8.8; FR §5.1]. PROVED modulo LIT-ρ and [F, 5.1–5.6] (at ℵ_δ: [COF 5.4]);
refereed (GS-R4: HOLDS; step (C)
is a direct walk computation; F-R1 for the ℵ_δ reading).** Over a GCH ground with [F, 5.1–5.6] (at ℵ_δ: [COF] Lemma
5.4), fix m ∈ J, monotone ⟨F_β : β < ω_{m+1}⟩ into P(ω_m), and a triple t_0 with y_0 = γ_{q_0}. Then some
t* = (q*, y*, g*) ≤_m t_0 has y* = γ_{q*} > y_0, ρ(y_0, y*) = 0, and is stable for every F_β.

*Proof.* **(A) One map.** If no triple ≤_m t is stable for F, build t_ν ≤_m t (ν < ω_{m+1}) with strictly increasing
tops: at successors some (r, y′, g′) ≤_m t_ν has F strictly smaller, and attach ([F, 5.5(a)]) gives q_{ν+1} ≤ r with
top y_{ν+1} and ρ(y′, y_{ν+1}) = 0, so ρ(y_ν, y_{ν+1}) < ω_{m+1} by LIT-ρ (b); at limits λ′ < ω_{m+1} the continuous
limit ([F, 5.6] / [COF 5.4]) with the ladder {y_ν : ν < λ′} and the union of R-parts gives y_ν <_{m+1} y_{λ′}, with
g_{λ′} = sup g_ν < ω_{i+1} on I_m. Then k_ν ∈ F(t_ν) ∖ F(t_{ν+1}) would be ℵ_{m+1} distinct elements of ω_m.
**(B) The chain.** Build t_ξ (ξ ≤ ω_{m+1}), ◁-least: at ξ + 1 take t′ ≤_m t_ξ stable for F_ξ by (A) and attach, with
y_{ξ+1} > γ_r and ρ(y_ξ, y_{ξ+1}) < ω_{m+1}; at limits λ′ < ω_{m+1} take the union of P-parts with top
y_{λ′} = sup y_ξ and **C_{y_{λ′}} = {y_ξ : ξ < λ′}, the set of all earlier tops** (so the continuous-limit hypotheses
hold at every later limit), the union of R-parts, and g_{λ′} = sup g_ξ.
**(C) The top at ω_{m+1}.** Let z = sup y_ξ and E = {y_ξ : ξ < ω_{m+1}}; q_z is the union of the P-parts plus (z, E)
and the union of the R-parts (a union of ℵ_{m+1} < λ conditions). E is closed, of order type ω_{m+1} (allowed: ladders
of type ≤ η), and its accumulation points y_{λ′} have C_{y_{λ′}} = E ∩ y_{λ′}. *ρ-bound:* for ξ = μ + k (μ = 0 or a
limit, k < ω), tp(E ∩ y_ξ) = ξ, min(E ∖ y_ξ) = y_ξ, and the last accumulation point ≤ y_ξ is y_μ, so
ρ(y_ξ, z) = max({ξ} ∪ {ρ(y_{μ+l}, y_ξ) : l < k}) < ω_{m+1} by the consecutive bounds and LIT-ρ (b); so y_ξ <_{m+1} z.
g_z = sup g_ξ < ω_{i+1} for i ∈ I_m since ω_{i+1} ≥ ω_{m+2} is regular. So t_z ≤_m t_ξ for all ξ.
**(D)** For each β, t_z ≤_m t_{β+1} ≤_m (the triple stable for F_β), so t_z is stable for F_β by heredity.
**(E)** Attach at z: q* with top y*, ρ(z, y*) = 0, g* = g_z; then ρ(y_0, y*) ≤ max(ρ(y_0, z), ρ(z, y*)) = 0. ∎

*Capacity.* The family may have size ≤ ℵ_{m+1}; for ℵ_{m+2} maps the chain would need length ω_{m+2} and ρ(y_ξ, z)
could reach ω_{m+1}. So ℵ_{m+1} is exactly the capacity of the argument at level m.

**Corollary 7.7 (the staircase with parametrised stability) [GS 8.8′; FR §5.2]. PROVED modulo LIT-ρ; refereed (GS-R4;
F-R1).** There are triples t*_n = (q*_n, y*_n, g*_n) (n ∈ J), conditions r_λ with tops y_λ (λ < δ limit, λ > j_0) and
r_δ with top α_0 satisfying every clause of [COF] Lemma 6.4 (with a base, as in [COF] 10.6), such that for every
m ∈ J*, t*_m is stable for every V^m(β) (β < ω_{m+1}) and for U_m.

*Proof.* Run [COF] 6.4's recursion with Lemma 7.6 in place of its one-map stabilisation: at j_0 with F = U_{j_0}; at
n + 1 ∈ J* from (q*_n, y*_n, g*_n↾I_{n+1}) with the family ⟨V^{n+1}(β)⟩ (stability for U_{n+1} follows, since a triple
witnessing k ∈ U_m can be extended to decide π_m(v), so U_m(t) = ⋃_β V^m_t(β)); at limits λ < δ the limit rule with
ladder {y*_n : n < λ} ∪ {y_{λ′} : λ′ < λ limit}, R-parts unions of ≤ |δ| conditions, then Lemma 7.6 with F = U_λ.
ρ(y_0, y*) = 0 at each level gives the ρ-inputs of [COF] 6.4, hence y*_n <_{n+1} α_0. ∎

Put ĝ(i) = sup_{n∈J∩i} g*_n(i) < ω_{i+1} and V^m(β) := V^m_{t*_m}(β) (m ∈ J*).

### 7.3 Free-coordinate capture at every non-fixed-point singular

**Theorem 7.8 (free-coordinate capture) [FR F.4 = GS 8.6 at ℵ_δ]. PROVED modulo LIT-ρ, LIT-LHR, (G2), [COF] Lemmas
5.1, 5.4, 10.3, §§6.3–6.6 and 10.6, [F, Theorem 9.6]'s task bookkeeping, the window inclusion of [G5, Prop 8.3],
[E 8.2], and Lemmas 7.3, 7.6, Corollary 7.7; refereed (F-R1: HOLDS WITH FIX, all fixes applied; at ℵ_ω: GS-R3 no
failing step, GS-R4 every step holds).** Let W be a good ground for (δ, j_0). In W[G_P × G_R] let Φ^π be Lemma 7.2's
map for H = H^{(J,δ)}, I = J* and the E^m of Setting 7.0; z_a its realisation rows, T_a = {b < a : {b, a} ∈ H}. Then:
- **(a) (UC^E_δ).** For every labelling c: λ → η there is α < λ such that, with κ = c(α) and n_0 = n_0(κ), for every
  m ∈ J* with m ≥ n_0 there are ℵ_{m+1} H-neighbours x < α with lev(x, α) = m + 1, c(x) = κ, π_m(x) = β_m for a
  single β_m with {β_m, π_m(α)} ∈ G^{(m)}, and |J_{xα}| ≤ ℵ_m;
- **(b)** Row wins 𝔖^{0,T}_η with the fixed moves (z_a, T_a);
- **(c)** Opponent has no winning strategy in 𝔖^{0,T}_η in W[G_P], nor in W.

(b) from (a): against fixed moves an Opponent strategy is a labelling c; at the α of (a), for m ∈ J*, m ≥ n_0, there are
ℵ_{m+1} > ℵ_m targeted arms with label κ and windows ≤ ℵ_m. (c) from (b) by Lemma 7.5(c), applied to
W[G_P] ⊆ W[G_P][G_R] and to W ⊆ W[G_P × G_R] (neither adds sequences of length ≤ η).

*Proof of (a).* Fix a P × R-name ċ for a labelling and a condition p.

*Setting up.*
- *Chromatic choice, one level at a time.* For m ∈ J*, χ^W(G^{(m)}) > ℵ_m (Lemma 7.4); Lemma 7.3 with Z = ω_{m+1},
  μ = ℵ_m and V = V^m gives θ*_m with V^m(θ*_m) ⊆ ⋃_{β∈N(θ*_m)} V^m(β), N = N_{G^{(m)}}. The choices are independent;
  θ* = ⟨θ*_m : m ∈ J*⟩ ∈ W.
- *Capture data.* x = (P × R, ċ, p, ⟨t*_n, U_n(t*_n)⟩_{n∈J}, ⟨V^m, θ*_m⟩_{m∈J*}, ⟨C⃗^{(i)}⟩_{i∈J}, X, r_δ, ◁); apply
  SCP_δ to x and ĝ, giving M′_ν, t_ζ, χ. (C⃗ and X must be in x, since (a) of SCP guarantees only x, g ∈ M′_0.)
- *Tasks.* X is [COF] 10.6's task set (colour tasks (0, n, k) and function tasks (1, f)) together with
  **(2, m, k, β, ι)** for m ∈ J*, β ∈ N(θ*_m), k ∈ V^m(β), ι < ω_{m+1}. Each lies in M′^{(m+1)}, and [F, 9.6]'s fusion
  bookkeeping makes every element of M′^{(m+1)} ∩ X the task of some stage of B_m. **Recurrence:** for fixed
  (m, k, β) the ℵ_{m+1} tasks (2, m, k, β, ι) are distinct, so they run at ℵ_{m+1} distinct stages of B_m. (This
  index route replaces a recurrence argument that would need tuple-closure of the single M′_ν; F-R1.)

*The fusion* ([COF] 10.6 / [COF] Theorem 6.6): ⟨p_ν : ν < ℵ_δ⟩ with p_ν ∈ M′^{(bl(ν)+1)}, Raise = [COF] Lemma 10.3, and the
diagonal ladder of [COF] Lemma 6.5, with four changes: (1) the staircase of Corollary 7.7; (2) the extra data and
tasks; (3) R-parts: unions at limits, and the **domain step** (before p_0 and before each attach that follows a
capture, extend the P-part past sup dom of the R-part, [F, 5.1(b)], then attach), keeping dom p_ν ⊆ w_ν; (4) the top
gets π(α) = θ*.
- *A stage ν ∈ B_m with task (2, m, k, β, ι).* y*_m <_{m+1} w := w_ν ([COF] 6.6). Put A = {h_v↾I_m : some r ≤ p_ν and
  v with w <_{m+1} v ≤ γ_r have r ⊩ ċ(v) = k ∧ π_m(v) = β}; A ∈ M′^{(m+1)} (definable from p_ν, w, ċ, the task, P × R).
  *A is large-min-C cofinal on I_m:* given f, Raise gives z′ with ρ(w, z′) = 0 and h_{z′}(i) > f(i); then
  (q, z′, max(g*_m, f)) ≤_m t*_m, and since V^m(β) is stable at t*_m and k ∈ V^m(β), a witness v exists above z′, with
  w <_{m+1} v and h_v > f on I_m ([COF] 5.1(ii)). By SCP (e) take the least ζ ∈ B_m with t_ζ ∈ A and ◁-least
  witnesses r, x_ν ∈ M′^{(m+1)}: h_{x_ν}↾I_m = t_ζ, w <_{m+1} x_ν ≤ γ_r, r ≤ p_ν, r ⊩ ċ(x_ν) = k ∧ π_m(x_ν) = β. Apply
  the domain step and attach at x_ν: p_{ν+1} with top w_{ν+1}, ρ(x_ν, w_{ν+1}) = 0, dom p_{ν+1} ⊆ w_{ν+1}; so
  ρ(w, w_{ν+1}) < ω_{m+1}, which is [COF] 6.5(i).
- *Other stages.* Colour tasks (0, n, k): [COF] 10.6's capture clause; the witness may carry a larger R-part, which is
  kept, with the domain step before the final attach (F-R1 fix). Function tasks: Raise, R-part unchanged. Any other
  task, including (2, m, …) at a block n ≠ m: attach. B_pre: raise or attach only, so p_ν ∈ M′^{(j_0)} needs only (a).
  Limits of any cofinality: the P-part by [COF] 6.5(ii), the R-part the union of < λ conditions, membership in
  M′^{(bl(λ′)+1)} by [COF] 6.6's regularity argument.
- *Top.* α = sup w_ν, C_α = {w_ν : ν < ℵ_δ}, s = ⋃ p_ν^R. Every element of dom s is below some w_ν < α, so α ∉ dom s,
  and r := (⋃ p_ν^P ∪ {(α, C_α)}, s ∪ {(α, θ*)}) is a condition below every p_ν.

*Verification.* Heights, stable classes and edges are [COF] 6.6 / 10.6 verbatim (P-parts only): h_α(i) = χ(i),
r ≤ q*_n, y*_n <_{n+1} α, min C^{(i)}_{h_α(i)} > ĝ(i) on I_n, and a point captured in B_n gives an H-edge with α of
lev* ≥ n + 1. **The star.** Let r′ ≤ r decide ċ(α) = κ, n_0 = n_0(κ), and m ∈ J* with m ≥ n_0 (cofinally many).
κ < ω_m, α ∈ dom r′^R with π_m(α) = θ*_m, y*_m <_{m+1} α ≤ γ_{r′}, the min-C bounds hold, and (r′, y*_m, g*_m) ≤_m t*_m;
so (r′, α) witnesses κ ∈ V^m(θ*_m). By the choice of θ*_m, κ ∈ V^m(β_m) for some (◁-least) β_m ∈ N(θ*_m). The tasks
(2, m, κ, β_m, ι) ran at ℵ_{m+1} distinct stages ν ∈ B_m, each producing x_ν ∈ (w_ν, w_{ν+1}) with
r′ ≤ p_{ν+1} ⊩ ċ(x_ν) = κ ∧ π_m(x_ν) = β_m. lev(x_ν, α) = m + 1: ρ(x_ν, α) ≥ ν + 1 > ω_m by [COF] 6.5(d), and
ρ(x_ν, α) ≤ max(ρ(x_ν, w_{ν+1}), ρ(w_{ν+1}, α)) < ω_{m+1}. So {x_ν, α} ∈ H. *Windows:* {π_m(x_ν), π_m(α)} =
{β_m, θ*_m} ∈ G^{(m)}, so |J_{x_ν α}| ≤ ℵ_m by Lemma 7.2(b). Such r′ are dense, so (a) holds. ∎

*Where cofinality and the base enter [FR §5.6].* Among the steps this theorem changes, cf δ > ω enters only where
[COF] already handles it (the staircase of length δ and the diagonal ladder of type ℵ_δ), and R adds only unions of
R-parts there; cf δ also enters the black boxes (Raise, the construction of SCP_δ), handled in their sources. The
chromatic choice is made per level, so no coherence across blocks is needed. The base enters twice: the agreement
count needs m ≥ j_0, and Lemma 7.4 needs m − 1 ∈ J; hence J*.

*Why the top's value can be chosen.* The stability property ("π_m(v) = β") never mentions the top's value, so no
self-witnessing is needed; θ*_m is chosen after the stabilisation, which is possible only because the coordinate is
free (the heights are dictated by SCP); adjacency comes from Lemma 7.3, since the set of bad tops is ℵ_m-chromatic and
G^{(m)} is not. This is the one cardinal between the ℵ_m colours of block m and χ(G^{(m)}) > ℵ_m.

**Corollary 7.9 (𝔻4) [FR F.7]. PROVED modulo the hypotheses of Theorem 7.8, Lemma 6.1 and Theorem 5.3; refereed once
(F-R1: HOLDS).** In 𝔻4 over L⁻ (or 𝔻4↾φ_0 over L), at every singular non-fixed-point η, Opponent has no winning
strategy in 𝔖^{0,T}_η in W_η, in W_η[P^η], in W_η[X_{η⁺}] = W_η[P^η × R^η] or in W_η⁺, and Row's fixed moves
(z_a, T_a) win it in the last two. *Proof.* W_η is a good ground (Lemma 6.1, Theorem 5.3, LIT-LHR); Theorem 7.8 covers
W_η[P^η × R^η], W_η[P^η] and W_η; W_η⁺ is Proposition 7.10(b). ∎ (Corollaries F.5–F.6 of our notes give the same in
[COF]'s product models and in one model for all non-fixed points, F-R1.)

**Proposition 7.10 (R^η in 𝔻4) [FR F.8; T 9.3; GS 8.15(d)]. (a), (b), (b′) PROVED modulo Theorem 7.8; (c) PROVED modulo
the profile lemmas of §3, Lemmas 4.11A–B, Corollary 4.12, Setting 5.0 with Remark (4), Corollary 6.2's play argument
and Lemmas 2.7–2.8; refereed (F-R1: (a), (b′) HOLD; (c) HOLDS modulo its inputs; T-R2: [T 9.3] HOLDS; GS-R5 for 8.15;
(b) in the form below is the one REFEREE-1 R6 and REFEREE-2 R4 asked for, not separately refereed).** Let η be a
singular non-fixed point and λ = η⁺.
- (a) *Theorem 7.8 applies in the real model.* By Definition 3.3, X_{λ} = P^η × R^η, so W_η[X_λ] = W_η[G_P × G_R] is
  exactly the model of Theorem 7.8; its conclusion descends to W_η[P^η] and W_η by Lemma 7.5(c).
- (b) *The builder's model.* W_η⁺ = W_η[P^η × R^η][G_S] with S = C(λ) ∗ A(λ) computed in W_η[P^η × R^η], which is
  λ-strategically closed there (§3.3). The fixed moves (z_a, T_a) win 𝔖^{0,T}_η in W_η[P^η × R^η] (Theorem 7.8(b)),
  hence in W_η⁺ (Lemma 7.5(d)); so Opponent has no winning strategy in W_η⁺. Likewise, by Lemma 2.8, "Row wins
  𝔊^{T,W}_η in W_η[P^η × R^η]" gives "Row wins 𝔊^{T,W}_η in W_η⁺", hence "Opponent has no w.s. in 𝔊^{T,W}_η in W_η⁺".
- (b′) *Levels with X_λ = P^η* (the fixed-point slot, or a design without R^η). Then W_η⁺ = W_η[P^η][G_S]. Let G_R be
  R-generic over W_η⁺; R is the same poset there and < λ-closed, and G_S is S-generic over W_η[P^η][G_R], where S is
  still λ-strategically closed (R adds no < λ-sequences, so partial plays lie in W_η[P^η]). The fixed moves win in
  W_η[P^η][G_R] (Theorem 7.8(b)), hence in W_η⁺[G_R] (Lemma 7.5(d)), and Lemma 7.5(c) for W_η⁺ ⊆ W_η⁺[G_R] gives
  "Opponent has no w.s. in 𝔖^{0,T}_η in W_η⁺". ∎
- (c) *The placement X_λ := P^η × R^η is consistent* (this is Definition 3.3's choice). P^η × R^η is
  (η+1)-strategically closed of size η⁺. Lemma 4.11B at σ = η⁺ asks only that X_{η⁺} ∗ C(η⁺) have dense size ≤ η⁺, so
  Lemmas 4.11A–B and Corollary 4.12 hold unchanged, and R^η need not precede Q(η⁺) (which is in 𝒬). For η′ > η the
  level η⁺ is a level of the level iteration below η′, and P^η × R^η satisfies (LI1) (Remark (4) after Theorem 5.3);
  for η′ < η, R^η adds no subset of η′⁺. Scheduling: R^η adds subsets of λ only; (SC1) and (SC3) hold; P_Λ^η still
  comes directly after A(η⁺). With (c) in force, the hypotheses at other singulars refer to the modified models; a
  Row strategy from W_η[P^η] survives R^η by Lemma 2.8, and killers survive by Lemma 2.7.

**Theorem 7.11 (I1: "Opponent has no winning strategy" suffices) [GS 1.1; FR2 T.1]. PROVED modulo [G5, §§4–7] and [COF 2.1, 2.3] (the builder and trial lemma at any cofinality); refereed (GS-R1: HOLDS
WITH FIX, "clean" includes o_b = Tr(p↾b); F-R2 for every cofinality: no failing step, with an explicit (L3′) sentence
added).** Let V ⊨ ZFC + GCH, η singular of any cofinality, λ = η⁺. If Opponent has no winning strategy in 𝔊^{T,W}_η in
V (indeed, if no strategy of the form Tr below wins), then the builder P_Λ^η ([G5, Def 2.5] at cf ω, [COF 2.1] in
general) forces the same cardinals, cofinalities and GCH, and a triangle-free G on λ with χ(G) = λ and no subgraph of
chromatic number exactly ℵ1.

*Proof.* Everything except χ(G) = λ is [G5, Lemmas 4.5–4.7] (cofinality-free by [COF] §2). Re-run [G5, Theorem 7.1].
Suppose r_0 ⊩ "ḣ: λ → η is a proper colouring of G"; fix ◁. *The trial strategy Tr.* A position at step a is a
sequence of Row moves m_b = (z_b, T_b, 𝒲_b) and Opponent moves o_b, ending with Row's move at a. By recursion on a
define *clean* positions (no faulty Row move at any b ≤ a, no match at any b < a, and o_b = Tr(p↾b) for every b < a),
Tr, and auxiliary data Aux(p) (the chain of [G5, Theorem 7.1] built so far, descending with strictly increasing
lengths and fusions at limits, and the step data S_b, j↾S_{≤b}, e_b, γ_b, r*_b). If p is not clean, Tr(p) = (0, 0).
If p is clean, let r be r_0 (a = 0), r*_{a−1} (a successor), or the fusion of the chain (a limit; it exists by the
fusion lemma at every cofinality, since the fusion point is a blank or a mark, and at cf a > ω the club of earlier
fusion points avoids the trial tops, F-R2); run the classification at a from r with Row's move m_a, ◁-least; the
hypotheses of the trial lemma ([G5, Lemma 6.1], [COF 2.3] at any cofinality) hold (the bases descend; (Inv_b) holds
since the Opponent moves in p are Tr's; m_a is not faulty); it gives (k_a, u_a) with (Inv_a) and no targeted dangerous
match at a. Put Tr(p) = (k_a, u_a). Tr ∈ V. *Contradiction.* Tr is not winning, so some play by Tr is won by Row at
some a (every play of 𝔊^{T,W}_η is won by exactly one player): no faulty move at b ≤ a, no match before a, a targeted
dangerous match at a. Its position at a is clean, so Tr's answer there admits no such match. Hence P_Λ^η ⊩ χ(G) > η. ∎

"Row has a w.s." ⇒ "Opponent has none" is trivial; the converse would need determinacy of a game of length λ, which is
not known (Gale–Stewart fails at limit steps). Row's play against Tr may depend on Tr, so no guessing of Opponent's
strategy is ever needed.

**Lemma 7.12 ((Club-χ)) [GS 8.17A]. PROVED from SCP alone; GCH not used; refereed once (GS-R6: CORRECT).** If W
satisfies SCP_δ with base j_0 (Theorem 5.3), then for every m = n + 1 with n ∈ J and every D ⊆ ω_{m+1} in W that
contains a club, χ^W(G^{(m)}↾D) > ℵ_m. (In W_η of 𝔻4 at η = ℵ_ω with j_0 = 1 this is every m ≥ 2.)

*Proof.* Lemma 7.4's proof with D a club: χ(m) ∈ D because D ∈ M′^{(m)} ≺ H(Θ), so D ∩ χ(m) is unbounded in the limit
χ(m), and D is closed. The rest is verbatim. The proof does not reach stationary D without a club. ∎

**Corollary 7.13 (Theorem 7.8 with a late free value) [GS 8.17B; COF 15.3 and its Remark]. PROVED modulo Theorem
7.8's inputs and Lemma 7.12 (at ℵ_ω in L[K]: GS-R6: CORRECT WITH FIXES, all applied); at every non-fixed ℵ_δ, at
fixed points of cofinality ω and in W_η of 𝔻4 PROVED modulo [COF 15.3, Remark] and the lists of Theorems 7.8, 7.15
(C-R12: HOLDS).** In the ℵ_ω form of the fusion, change (1) the colour tasks to act on every (m, k, β) with
k ∈ V^m(β), (2) remove θ*_m from the parameter, and (3) after the whole fusion choose clubs D_m ⊆ ω_{m+1} (depending
on everything in the final condition except the R-value at α) and θ*_m ∈ D_m by Lemmas 7.3 (down-neighbour form)
and 7.12. Then Theorem 7.8's conclusion holds with, in addition, β_m < θ*_m both in D_m. *At ℵ_δ and in 𝔻4:* the
same three changes are made in [FR]'s task set X itself (this is the step [GS 8.17] left unwritten); X is then
definable without θ*, so X ∈ M′_0, and Lemma 7.12 at every m ∈ J* uses only the SCP at block m − 1, which (G2)
gives ([COF 15.3, Remark]). (The idea is from the Fable note FABLE11 I1.)

### 7.4 Theorem M at every singular

Throughout this subsection η is singular, "cardinal" means infinite cardinal, and an online labelling (k_a) is
**sparse** on a family R of pairs if at every step a: (S1) for every cardinal μ < η,
|{b < a : (b, a) ∈ R, k_b = k_a, |J_ba| ≤ μ}| ≤ μ; and (S0) no same-label pair in R has J_ba = ∅. It is **sparse♯**
if also (S2) for every limit cardinal μ < η, |{b < a : (b, a) ∈ R, k_b = k_a, |J_ba| < μ}| < μ. At ℵ_ω the two
coincide with [G5]'s notion. A **cardinal design** for η is a family of pairwise disjoint sets E_μ ⊆ μ with
|E_μ| = μ, one for each uncountable cardinal μ < η.

**Lemma 7.14A [FR2 B.1]. PROVED; ZFC; refereed once (F-R2: HOLDS WITH FIX, κ_0 taken a successor).** A cardinal
design for η exists iff no weakly inaccessible cardinal lies below η.

*Proof.* (⇒) If κ < η is weakly inaccessible, μ ↦ min E_μ is regressive on the club of limit cardinals below κ, so by
Fodor it is constant on a stationary set, against disjointness. (⇐) Let D(κ) say: there is σ on the singular
cardinals μ < κ, σ(μ) a set of cardinals cofinal in μ, such that each cardinal ρ lies in σ(μ) for at most ρ⁺ many μ.
We prove D(κ) for every cardinal κ ≤ η by induction. D(κ) is trivial for κ ≤ ℵ_ω. D(κ) ⇒ D(κ⁺): if κ is singular
add any cofinal σ(κ); each count grows by at most 1. Limit κ ≤ η: κ is not weakly inaccessible, so it is singular;
let θ = cf κ and ⟨κ_ι : ι < θ⟩ continuous, increasing, cofinal, with κ_0 > θ and each κ_0, κ_{ι+1} a successor
cardinal. Take σ_{−1} witnessing D(κ_0) and σ_ι witnessing D(κ_{ι+1}); put σ(μ) = σ_{−1}(μ) for μ < κ_0,
σ(μ) = σ_ι(μ) ∖ (κ_ι + 1) for singular μ ∈ (κ_ι, κ_{ι+1}) (still cofinal in μ), and σ(κ_ι) = {κ_{ι′+1} : ι′ < ι} for
limit ι. For a cardinal ρ < κ: if ρ < κ_0 only σ_{−1} can use it; if κ_ι ≤ ρ < κ_{ι+1}, among the μ in the disjoint
open intervals only those in (κ_ι, κ_{ι+1}) can use ρ (at most ρ⁺ of them), and the σ(κ_{ι″}) use ρ only if ρ is some
κ_{ι′+1}, for at most θ < ρ values ι″. So D(κ) holds. Given D(η), split each [ρ, ρ⁺) into ρ⁺ disjoint pieces of size
ρ⁺; give one piece to ρ⁺ and a private piece to each singular μ with ρ ∈ σ(μ). Every uncountable μ < η is a successor
or singular, and E_μ := μ's pieces has size μ and lies in μ. ∎

**Lemma 7.14B (transversals) [FR2 B.2]. PROVED; ZFC; refereed once (F-R2: HOLDS).** Let ⟨J_b : b ∈ Q⟩ be nonempty
sets of size < η, Q_0 = {b : |J_b| ≤ ℵ0} and Q_μ = {b : |J_b| = μ}. If the family satisfies (S1) and (S2), or (S1)
alone and a cardinal design exists, there is j(b) ∈ J_b injective on Q ∖ Q_0 with range there disjoint from the
countable set j[Q_0]. If κ < η is weakly inaccessible, the family J_μ = μ (μ < κ a limit cardinal) satisfies (S0),
(S1) and has no countable-to-one transversal.

*Proof.* |Q_0| ≤ ℵ0 by (S1). It suffices to well-order Q ∖ Q_0 so that each b ∈ Q_μ has fewer than μ predecessors,
and then choose j(b) by recursion avoiding j[Q_0] and the earlier values (|J_b| = μ is uncountable). With (S2): order
by μ and each Q_μ (|Q_μ| ≤ μ) in type ≤ μ; ⋃_{μ′<μ} Q_{μ′} has size ≤ ν if μ = ν⁺ (by (S1)) and < μ if μ is a limit
(by (S2)). With a design: inject Q_μ into E_μ and order by the union of these injections; b ∈ Q_μ has at most
|p(b)| < μ predecessors. For the counterexample, (S1) holds since there are ≤ ν cardinals ≤ ν, and a transversal is
regressive on a club in κ, so by Fodor it has a fibre of size κ. ∎

**Theorem 7.14 (Theorem M at every singular) [FR2 B.3–B.5]. PROVED; refereed once (F-R2: HOLDS).** Suppose that at
each step a Opponent plays a label k_a < η and a first reply υ_a: D_a → ω1 (history-dependent), and let
R = {(b, a) : |J_ba| < η, υ_b↾J_ba = υ_a↾J_ba}. If (k_a) is sparse♯ on R, or sparse on R and a cardinal design for η
exists, then Opponent wins 𝔊_η, 𝔊^T_η and 𝔊^{T,W}_η. Consequently a Row win in 𝔊^{T,W}_η gives Row wins in
𝔖^{υ,T,W}_η (the ♯ form in general, the plain form with a design) for every υ, and [OP] P1, P1′, P2 of §8.1 hold at
η in the same reading.

*Proof.* At step a, Lemma 7.14B applied to the same-label pairs of R gives j(b) ∈ J_ba, countably many b per point on
Q_0 and one b per point elsewhere. Let d_a(j) avoid the countably many d_b(j) with j(b) = j, and u_a = ⟨υ_a, d_a⟩. A
dangerous same-label b with (b, a) ∉ R differs from a in υ on J_ba; one with (b, a) ∈ R differs in d at j(b). Targets
and commitments only add ways for Row to lose. For the consequence, Row runs its strategy and computes these replies;
a match would contradict the one-step argument unless sparseness failed at some earlier step. ∎

*In our models.* L⁻ has no weakly inaccessibles, and 𝔻4 preserves cardinals and cofinalities (Lemma 3.4), so a
cardinal design exists at every singular of V* and of every W_η: **𝔖^{0,T}_η of Definition 7.1 is the right game**.
Above a weakly inaccessible, whether plain sparse labellings win 𝔊_η is open (not needed here).

### 7.5 Fixed points of countable cofinality

**Theorem 7.15 (Theorem 7.8 at fixed points of cofinality ω) [FR2 D.1–D.4]. PROVED modulo [FR2 D.1–D.4] and Theorem 7.8's inputs,
[COF] 13.4 / 13.17's proofs with their lists (LIT-ρ, LIT-LHR, 13.2, 13.3 / 13.16, 13.7, 13.8(c), 13.11), Theorem 6.4
and [T 10.1]; refereed once (F-R2: no failing step; fixes 3, 5, 6 applied).** Let η be a fixed point of cofinality ω,
not a limit of weakly inaccessibles; W one of [COF]'s models at η or W_η of 𝔻4 over L⁻; H = H^{(J,η)}; J* the
successors in J above j_0. In W[G_P × G_R], with the windowed rows of [COF] 13.7 modified at each m ∈ J* by the
E-data as in Lemma 7.2, Theorem 7.8 (a)–(c) hold.

The new row facts:
- (D.1, (A″)) The colourings d^b_ζ can be taken proper on all H-edges of lev* ≤ b, not only the aligned ones (w ↦ h_w(b)
  is a homomorphism into G^{(b)}↾g_b(ζ), countably chromatic by LIT-LHR).
- (D.2, alignment; ZFC) If κ is infinite and X, Y are sets of ordinals with |X ∖ Y|, |Y ∖ X| ≤ κ, their increasing
  enumerations differ at ≤ κ positions below otp X. (For finite κ this fails: X = ω ∖ {0} and Y = ω differ at
  every position.)
- (D.3, level-exact windows) For an H-edge x < α with lev(x, α) = m + 1 (m ∈ J*) and |S_{xα}| ≤ ℵ_m (e.g.
  {π_m(x), π_m(α)} ∈ G^{(m)}): |agree| ≤ ℵ_m and |J_{xα}| ≤ ℵ_m. The misaligned blocks Mis(m+1) number ≤ ℵ_m for both
  designs, D.1 removes their upper ranges, and D.2 shows their copy ranges misalign in ≤ ℵ_m positions; the closure
  argument of Theorem 6.7 then applies. ([COF] 12.10's bound ℵ_{U(l)+1} would be too weak for the star.)

*Proof of the theorem.* §7.3 run with the replacements [COF] 13.4 / 13.17 make in 10.6 (in 𝔻4: Corollary 6.5's), D.3
for Lemma 7.2, and one change in Lemma 7.4 (A ∈ M′^{(n+1)} uses J = dom g ∈ M′_0 instead of δ ⊆ M′^{(j_0)}); Lemma
7.6 at every level n ∈ J, fixed-point levels included; n_0(κ) is never a fixed point, and J* is cofinal in η. ∎

**Corollary 7.16 [FR2 D.5(b), (c)]. PROVED modulo [FR2 D.5] and D.4's list (= Theorem 7.15's); refereed once (F-R2; the
wording of (b) fixed by F-R3).** (a) In 𝔻4 over L⁻, at every fixed point η of countable cofinality, Opponent has no
winning strategy in 𝔖^{0,T}_η in W_η[P^η] and in W_η⁺ (side extension W_η[G_P × G_R], then Lemma 7.5(c), (d) as in
Proposition 7.10(b′)). (b) Together with Corollary 7.9: in 𝔻4 over L⁻, at every singular η that is not a fixed point
of uncountable cofinality, Opponent has no winning strategy in 𝔖^{0,T}_η in W_η⁺; in particular at every singular
below φ_{ω1}. (The side-extension route needs no R^η in the X-slot at fixed points; with it, Proposition 7.21 gives
a Row win outright. By [FR2] Cor X.2 (F-R3), (b) depends on no SKETCH in either version. Fixed points of uncountable
cofinality: §7.6.)

### 7.6 Fixed points of uncountable cofinality, and every singular

Our notes [COF] §15 (written after [FR2] §D) run Theorem 7.8 on the hybrid rows of §6.3, and [FR2] §§F–G put the free
coordinate into the X-slot at fixed points. Referees: C-R12 for [COF] §15 (no failing step; fixes applied; follow-up
on 15.4(c′): HOLDS WITH FIX, wording) and F-R3 for [FR2] X.1, X.2 and G.1 (no failing step; G.1(c) and the D.5
edits HOLD WITH FIX, wording). The proofs are in the notes; here we state the results and outline the one new
estimate.

*Setting* [COF 15.0]. η ∈ F, θ = cf η > ω, s_0 ∈ [θ, η) with no weakly inaccessible in (s_0, η), J = (s_0, η),
j_0 = s_0 + 1, H = H^{(J,η)}, Lemma 6.8's design with intervals I_ν = (a_ν, y_ν] and full blocks Z, and
J* := {n + 1 : n ∈ J}. Every m ∈ J* is a successor ≥ s_0 + 2, so m ∉ Z ∪ F, st(m) = m − 1 and θ ≤ s_0 < ℵ_m. W is
[COF] 14.4's model, a one model of [COF] 14.6 / 14.8, or W_η of 𝔻4 over L⁻ (Theorem 6.8′, SCP from [T 12.3]).

**Lemma 7.17 (free data in hybrid rows) [COF 15.1]. PROVED modulo [COF 15.1], LIT-ρ, LIT-LHR, [E 8.2] and D.2; refereed once
(C-R12: (a) HOLDS; (b) HOLDS, nit applied).** In W[G_P × G_R] take Theorem 6.7's rows with D.1's colourings d^b_ζ
of H″_b at windowed blocks (the colourings of Theorem 6.8′ at full blocks) and the E-data of Lemma 7.2 at each
m ∈ J*. Then (a) every H-edge of level l has different rows with agreement ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η; and (b)
for an H-edge x < α of level m + 1 (m ∈ J*) with |S_{xα}| ≤ ℵ_m (e.g. {π_m(x), π_m(α)} ∈ G^{(m)}), the agreement and
|J_{xα}| are ≤ ℵ_m.

*Outline of (b)*, κ = ℵ_m. The misaligned blocks of level l = m + 1 all lie in the interval I_ν containing l (a block
in a later interval has st ≥ y_ν ≥ l, one in an earlier interval lies below a_ν < l), and there D.3's count for
[COF] 13.8(c)'s design applies: ≤ κ of them. The uncontrolled part A_0 consists of P_pre and the blocks b < m
(≤ ℵ_{s_0+1} + |m|·ℵ_m = κ), the part A ∩ P_m ⊆ max(h′_x(m), h′_α(m)) ∪ S_{xα} (≤ κ; parity separates between the heights), ≤ κ exceptional positions per
misaligned block (D.2), and, **the only new term**, ≤ κ positions per full block z ≥ l (those whose element lies in
Inc); |Z| ≤ θ < ℵ_m, so |A_0| ≤ κ. Outside A_0 every position separates or is a copy position, as in D.3 and
Theorem 6.7; the closure [COF 12.3] gives |agree| ≤ ℵ0·|A_0| ≤ κ, and [E 8.2] bounds J_{xα}. ∎

**Theorem 7.18 (Theorem 7.8 at fixed points of uncountable cofinality) [COF 15.2]. PROVED modulo [COF 15.2] and Theorem 7.8's
inputs, Theorem 6.8′'s list (in 𝔻4: [T 12.3], [T 10.1], Lemma 3.4), D.1, D.2, Theorem 7.15's proof and Lemma 7.17;
refereed once (C-R12: HOLDS WITH FIX, the definability of J; nits applied).** In the Setting, with Lemma 7.17's rows,
their realisation rows z_a and T_a the H-neighbours of a, Theorem 7.8 (a)–(c) hold in W[G_P × G_R].

*Outline.* Theorem 7.15's proof with the replacements that [COF] 14.4 makes in 13.17 and with Lemma 7.17 for D.3.
The chain of length ω_{m+1} and the chromatic choice are statements about P × R, H, the C⃗^{(i)} and the SCP, and H
does not depend on the design, so **the full blocks change nothing there**; they enter only through the arms'
windows (Lemma 7.17(b)). Lemma 7.4 at m ∈ J* uses the SCP only at block m − 1 ∈ J, which may be a full block, and A
is definable from J = dom g ∈ M′_0 (s_0 is a free choice, so J is not definable from η alone: C-R12's fix). The
staircase has length η and limit levels of every regular cofinality < η, handled by the limit rule of [COF 6.4]; the
diagonal ladder has type η and its top α has cf α = θ; all R-parts are unions of ≤ η conditions. ∎

**Corollary 7.19 (late free value) [COF 15.3 and its Remark]. PROVED modulo [COF 15.3], Theorem 7.18's list and Lemmas 7.3, 7.12;
refereed once (C-R12: HOLDS).** Corollary 7.13's three changes, made in [FR]'s task set, give Theorem 7.18 with,
in addition, β_m < θ*_m both in D_m. The same proof gives Corollary 7.13 at every non-fixed ℵ_δ and at fixed points
of countable cofinality.

**Corollary 7.20 (the 𝔖^{0,T} layer at every singular) [COF 15.4(c), (d); FR2 D.5]. PROVED modulo [COF 15.4(c), (d)], Theorem 7.18's
list and Corollaries 7.9, 7.16, and for its V_κ^{L[K]} clause [COF 15.4(b)] with [COF 13.15(iii)] / [COF 14.7(iii)]; refereed once (C-R12: HOLDS; F-R2 and F-R3 for the inputs from [FR2]).**
- (a) In 𝔻4 over L⁻, at every fixed point η with cf η > ω, Opponent has no winning strategy in 𝔖^{0,T}_η in W_η, in
  W_η[P^η] (Theorem 7.18(c)), or in W_η⁺ (Proposition 7.10(b′)'s proof verbatim: it uses only that C(η⁺) ∗ A(η⁺) is
  λ-strategically closed in W_η[P^η], and Lemma 7.5(c), (d)). No placement of R^η is used.
- (b) Hence, with Corollaries 7.9 and 7.16: **in 𝔻4 over L⁻, at every singular η, Opponent has no winning strategy
  in 𝔖^{0,T}_η in W_η⁺** (the plain sparse game, §7.4). The same holds at every singular cardinal of [COF] 14.9's
  model V_κ^{L[K]} ([COF 15.4(b), (d)]).

**Proposition 7.21 (the variant 𝔻4^R: R^ν in every X-slot) [FR2 X.0–X.2; COF 15.4(c′)]. PROVED modulo [FR2 X.1–X.2], [COF 15.4(c′)], Theorems
7.15, 7.18, the [T] results cited in Theorem 6.4, Corollary 6.5 and Theorem 6.8′, and Lemma 3.4; refereed (F-R3:
X.1(a)–(f), X.2 HOLD; C-R12 follow-up on the extension to cf > ω: HOLDS WITH FIX, wording).** Let 𝔻4^R be 𝔻4 with
X_{x⁺} := P^x × R^x also at every fixed point x (§3.3), R^x = R^x_{J*_x} computed in W_x, where J*_x is the J* of D.0
for cf x = ω (s_0 = sup(F ∩ x) if that is < x, s_0 = 0 otherwise) and of the Setting above for cf x > ω, with
s_0 := cf x. J*_x is definable in L⁻ from x.
- (a) *Profile.* R^x is < λ-closed in W_x and in W_x[G_P], P^x × R^x ≅ P^x ∗ Ř^x is (x+1)-strategically closed, and
  |P^x × R^x| = λ. So Lemmas 3.2, 3.4, the scheduling items and Corollary 4.12 hold for 𝔻4^R.
- (b) *Level iterations through x.* For singular η′ > x, every level iteration whose index set contains x (those of
  [T 10.7] and [T 12.3]) has X_x = P^x × R^x and satisfies (LI1)–(LI3); the results of §§5–6 built on them hold with
  unchanged proofs. The fixed-point coordinates enter only through the antichain of size x^{cf x} = x⁺, the
  ℵ_{x+2}-c.c. and name tops, none of which R^x changes.
- (c) *Row wins outright.* By induction along 𝔻4^R, at every singular η Theorem 7.8(b), 7.15 or 7.18(b) gives the
  fixed-row win in W_η[X_{η⁺}] = W_η[P^η × R^η], and Lemma 7.5(d) through the λ-strategically closed C(η⁺) ∗ A(η⁺)
  carries it to W_η⁺. So **in 𝔻4^R over L⁻, at every singular η, Row's fixed moves win 𝔖^{0,T}_η in W_η[X_{η⁺}]
  and in W_η⁺**, and Opponent has no winning strategy there.
- *Caveat.* As in Proposition 7.10(c), (RL) and LH^0 at higher singulars become hypotheses about the modified
  models; Row's strategies and killers from W_η[P^η] survive R^η by Lemmas 2.8 and 2.7.

**Proposition 7.22 (no (SL^T) is used) [FR2 G.1; COF 15.5]. PROVED modulo [FR2 G.1], [COF 15.5]; refereed (F-R3: G.1(a), (b), (d)–(g) HOLD, (c)
HOLDS WITH FIX, wording; C-R12: 15.5 HOLDS WITH FIX).**
- (a) Theorems 7.8, 7.15 and 7.18 use level-exact windows only on the arms of the star (edges of level m + 1,
  m ∈ J*, with G^{(m)}-adjacent free values), never (SL^T) on all targeted pairs, directly or through [GS 8.9] or
  [OP2] O5.
- (b) On the arms, level-exact windows hold for D.1's rows: [T] Remark 14.5(2)'s uncontrolled block P_l concerns
  rows whose d^b_ζ colour only the aligned edges; D.1's colourings separate the upper range of every block b ≥ l.
  The covering of [T 14.2], hence the commitments, contains P_l wholesale for every row system; this does not matter,
  since (SL^T) concerns |J_ba|.
- (c) With the restricted targets T^{π*}_a := {x < a : {x, a} ∈ H, lev(x, a) = m + 1 for some m ∈ J*,
  {π_m(x), π_m(a)} ∈ G^{(m)}}, (SL^T) holds for these rows, and Theorems 7.8(b), 7.15, 7.18(b) hold with the targets
  T^{π*}.
- (d) The commitments [T 14.2–14.3] hold verbatim for these rows (their covering uses the d's only on aligned
  edges, and at m ∈ J* the values 2·⟨d, E⟩ differ whenever the d-values do).
- Not decided: level-(m+1) edges with |S_{xα}| = ℵ_{m+1} (e.g. π_m(x) = π_m(α)) and levels ≤ s_0 + 2; whether the
  reply layer's use of (SL^T) in [OP2] transfers to fixed points (it is the reply layer, §8).

## 8. The reply layer: what is known, and the barrier

The reply layer asks Row to win against Opponents that also play replies u_a: D_a → ω1. This section states exactly
what that requires for fixed rows, proves the results we have towards it, and records why the one route we have does
not close. Nothing in this section proves the reply layer anywhere.

### 8.1 The logic for fixed rows

A first-reply rule υ gives R_υ = {(b, a) : |J_ba| < η, υ_b↾J_ba = υ_a↾J_ba}. A labelling is **CT** on a family of pairs
at a if P_a := {b ∈ T_a : k_b = k_a, (b, a) ∈ R_υ} has a countable-to-one transversal j(b) ∈ J_ba. 𝔖^{υ,T,W}_{CT} is
the game in which Row wins at the first non-faulty step where CT fails.

**Lemma 8.0 (the transversal Opponent) [OP P3, P3′]. PROVED; ZFC; refereed once (O-R1: CORRECT).** Let υ be a
first-reply rule and τ a label strategy such that along every play, at every non-faulty step a, P_a has a
countable-to-one transversal. Then Opponent wins 𝔊^{T,W}_η (and 𝔊^T_η, and 𝔊_η with T_a = a). Sparse implies CT
when a cardinal design exists (Lemma 7.14B), so Opponent wins 𝔖^{υ,T,W} ⇒ Opponent wins 𝔖^{υ,T,W}_{CT} ⇒ Opponent
wins 𝔊^{T,W}_η.

*Proof.* At step a let j be the ◁-least countable-to-one transversal of P_a. For j′ in its range,
V_{j′} = {u_b's second component at j′ : b ∈ P_a, j(b) = j′} is countable; let d_a(j′) = min(ω1 ∖ V_{j′}), d_a = 0
elsewhere, and u_a = ⟨υ_a, d_a⟩ under a pairing of ω1 × ω1 with ω1. Let b be targeted and dangerous with k_b = k_a. If
(b, a) ∉ R_υ, the υ-components differ on J_ba; if (b, a) ∈ R_υ, then b ∈ P_a and the d-components differ at
j(b) ∈ J_ba. So there is never a targeted match. ∎

**Proposition 8.1 (no gap for I1) [OP P1, P1′]. PROVED; refereed once (O-R1: P1 CORRECT, P1′ CORRECT WITH FIXES).** In
each of the pairs (𝔊_η, 𝔖^υ_η), (𝔊^T_η, 𝔖^{υ,T}_η), (𝔊^{T,W}_η, 𝔖^{υ,T,W}_η), Opponent has a winning strategy in the
𝔊-game iff for some first-reply rule υ Opponent has a winning strategy in the 𝔖-game with parameter υ; the same with
𝔖_{CT}. (At a singular with no weakly inaccessible below it; with 𝔖^♯ in general, §7.4.) Hence "Opponent has no w.s.
in 𝔊^{T,W}_η", the hypothesis of Theorem 7.11, is equivalent to: for every υ, Opponent has no w.s. in 𝔖^{υ,T,W}_η.

*Proof* (the (𝔊^{T,W}, 𝔖^{υ,T,W}) case). (⇐) From a winning label strategy τ in 𝔖^{υ,T,W}, Opponent answers in
𝔊^{T,W} with k_a = τ(Row's moves) and u_a = ⟨υ_a, d_a⟩ built as in Theorem 7.14 (Lemma 8.0 for 𝔖_{CT}). In any play
in which Row's moves up to a are non-faulty, the labelling is sparse up to a, so there is no targeted match at a.
(⇒) Let σ = (σ_k, σ_u) win 𝔊^{T,W}. A sequence of Row moves determines Opponent's σ-answers; put υ_a := σ_u and
τ := σ_k at that position (extended arbitrarily after the 𝔊-play stops). Both read only Row's moves, so υ is a
first-reply rule. If Row won a τ-play of 𝔖^{υ,T,W} at a, some targeted b < a would have k_b = k_a and (b, a) ∈ R_υ,
hence u_b↾J_ba = υ_b↾J_ba = υ_a↾J_ba = u_a↾J_ba: a targeted match in the 𝔊-play with the same Row moves. Faultiness
depends only on Row's moves, so Row would win that 𝔊-play at a or earlier, a contradiction. ∎ No determinacy is used:
Row's strategies are never combined, and the converse "Row has a w.s. in each 𝔖^υ" is not needed.

**Proposition 8.2 (the reply layer for fixed rows) [OP P2, F1; GS 8.9]. PROVED; refereed (O-R1: P2 CORRECT; O-R5: F1
CORRECT; GS-R4: 8.9 HOLDS).** (a) Fix rows z_a and targets T_a independent of Opponent's moves. The following are
equivalent: (i) these moves win 𝔖^{υ,T}_η for every υ; (ii) the same for 𝔖^{υ,T}_{CT}; (iii) every assignment
a ↦ (k_a, u_a) has a targeted match. (b) For the π-rows of Theorem 7.8 (Φ^π, the realisation rows z_a, the targets
T^H_a = {b < a : {b, a} ∈ H} or T^π_a = {b ∈ T^H_a : lev(b, a) = m + 1, {π_m(b), π_m(a)} ∈ G^{(m)} for some m}), in
W[G_P × G_R]:
- *Commitments.* The families 𝒲_b of [G5, Prop 8.3] (defined from ρ, ρ̄, the pred-sets, the e-maps and ψ_b, not
  from row values) satisfy 𝒲_b ⊆ [D_b]^{<η}, |𝒲_b| ≤ η, and every H-edge b < a has J_ba ⊆ W for some W ∈ 𝒲_b. So
  Row's moves (z_a, T_a, 𝒲_a) with T_a ⊆ T^H_a are never faulty.
- *Windows.* Every H-edge has |J_ba| ≤ ℵ_{lev(b,a)} < η; every T^π-pair has |J_ba| ≤ ℵ_{lev(b,a)−1} (level-exact,
  **(SL^T)**).
- *The reply layer for these rows is (RL^π):* every assignment a ↦ (k_a, u_a) in W[G_P × G_R] has a targeted match.
  Given (RL^π), Row wins 𝔊^{T,W}_η with these fixed moves directly. Theorem 7.8 is its case υ ≡ 0.
- *Not delivered:* window bounds on level-(m+1) H-edges whose free values are not G^{(m)}-adjacent (if
  π_m(b) = π_m(a), then E^m_b = E^m_a).

*Proof.* (a) Against fixed rows an Opponent strategy is an assignment. (i) ⇒ (iii) and (ii) ⇒ (iii): given (k, u)
without a targeted match, take υ := u; then R_υ has no targeted same-label pair, so k is sparse and CT on it. (iii)
⇒ (ii) ⇒ (i): if some k were CT on the targeted pairs of R_υ, Lemma 8.0's construction along the single fixed play
would give replies without a targeted match; and sparse ⇒ CT. (b) Commitments: [G5, Prop 8.3]'s proof applies to Φ^π
verbatim, since the E-data change a block only above both heights, where the d-colours already separate; below, the
copy clause and the Inc/coherent dichotomy depend only on ρ̄ and the pred-sets. Windows: Lemma 7.2. The rest is (a). ∎

### 8.2 (Q-lev⁺): one more cardinal at each level

Here **L[K]** is [F]'s model at ℵ_ω: L extended by the full-support product K of the C-adders on the ω_{i+1} (i ≥ 1),
in which SCP_ω holds ([F, Lemma 9.2]); P = P^{ℵ_ω}, λ = ℵ_{ω+1}, H = [F]'s graph, and H_{m+1} is the set of
H-edges of level exactly m + 1 (= [F]'s H^{(m)}). These results are at ℵ_ω.

**Theorem 8.3 ((Q-lev⁺)) [GS 8.13]. PROVED modulo LIT-ρ, SCP_ω, LIT-LHR, [F, 5.1–5.6] and [F, 9.6]'s task bookkeeping;
refereed once (GS-R5: HOLDS
WITH FIX, all applied).** In L[K][G_P] (and in L[K][G_P × G_R]), let m ≥ 1 and c: λ → ω_{m+1}. Then some α < λ has
ℵ_{m+1} H-neighbours x < α with lev(x, α) = m + 1 and c(x) = c(α). Hence χ(H_{m+1}) = ℵ_{m+2}.

*Proof.* Let p ⊩ ċ: λ → ω_{m+1}. *Stabilisation:* for a level-m triple t let U^+(t) be the set of k < ω_{m+1} such
that some r ≤ q and v with y <_{m+1} v ≤ γ_r have min C^{(i)}_{h_v(i)} > g(i) on I_m and r ⊩ ċ(v) = k. U^+ is monotone.
The ℵ_{m+1} single-bit maps F_k(t) = {0} if k ∈ U^+(t), ∅ otherwise, are monotone with values in P(ω_m); Lemma 7.6
gives t* = (q*, y*, g*) ≤_m (p, γ_p, 0) stable for every F_k, hence for U^+; put U* = U^+(t*). *Fusion* ([F, 9.6] with
one level): apply SCP_ω to x = (P, ċ, p, t*, U*, ◁) and g* (extended by 0); p_0 attaches to q* at y* (top w_0,
ρ(y*, w_0) = 0). The colour tasks are (m, k, ι) with k ∈ U* and ι < ω_{m+1}, each the task of one stage of B_m ([F, 9.6]'s
bookkeeping; the ι-index as in Theorem 7.8). At a stage ν ∈ B_m with task (m, k, ι): y* <_{m+1} w_ν; the set A of h_v↾I_m for which
some r ≤ p_ν and v with w_ν <_{m+1} v ≤ γ_r have r ⊩ ċ(v) = k lies in M′^{(m+1)} and is large-min-C cofinal on I_m
(raise to a top z′ above f, then (q, z′, max(g*, f)) ≤_m t*, and stability of F_k gives a witness above z′); SCP (e)
gives the least captured t_ζ ∈ A with ◁-least witnesses r, x_ν; attach at x_ν. Function tasks raise; other tasks
attach; limits and the top as in [F, 9.5–9.6]. *Verification:* h_α(i) = χ(i), r ≤ q*, ρ(y*, α) = 0 and the min-C bounds
hold, so if r′ ≤ r decides ċ(α) = κ then κ ∈ U^+(r′, y*, g*) ⊆ U*. The tasks (m, κ, ι), ι < ω_{m+1}, ran at ℵ_{m+1} distinct
stages of B_m, each
giving x_ν ∈ (w_ν, w_{ν+1}) with r′ ⊩ ċ(x_ν) = κ, lev(x_ν, α) = m + 1 and {x_ν, α} ∈ H. For χ(H_{m+1}) ≤ ℵ_{m+2}:
v ↦ h_v(m+1) is proper on H_{m+1}, since a level-(m+1) edge x < α has x <_{m+1} α. ∎

*Consequences (GS-R5).* (1) *All levels at once* [GS 8.13′]: for c: λ → η there is α such that for every
m ≥ max(1, n_0 − 1) (n_0 least with c(α) < ω_{n_0}) there are ℵ_{m+1} level-(m+1) H-neighbours of the same colour
(the staircase of Corollary 7.7 with the bit maps at each level). (2) Rerunning [F, §8] with ω_{m+1} colours and
Theorem 8.3 in place of [F, Theorem 7.2(b)] gives, in L[K], **ℵ_{m+2} ≤ χ(A(ℵ_ω, ω_{m+2})) ≤ ℵ_{m+3}** for every
m ≥ 1 (the upper bound is [D, Lemma 8.5(a)] under GCH); [F, Theorem 1.1] gave > ℵ_m. With [D, Lemma 8.5(b)]
(χ(A(μ′, ν)) ≤ χ(EH(μ, ω)) for ν ≤ μ ≤ μ′) this gives χ(EH(ω_{m+2})) ≥ ℵ_{m+2} in L[K], where EH(θ) = EH(θ, ω) is
the graph of [To11, §8] (this step is immediate and was not separately refereed). The chromatic number of EH(θ) at
θ = ω3, ω4, … and its value in L are posed as open problems in [To11, Problems 8.17 and 8.20] (2011); in L the survey records only
χ > ℵ0 [To11, Cor 8.19], and the only consistency of the maximal value θ⁺ that our search found is at θ = ω2
([Ko92, Thm 4], GCH + χ(EH(ω2)) = ℵ3 over L). Our bound is in
L[K], not in L, and is not an answer to either problem. (3) ℵ_{m+2} colours fail, by
v ↦ h_v(m+1): ℵ_{m+1} is the exact capacity of the parametrised stabilisation (Lemma 7.6). The case m = 0 is SKETCH.
The idea of applying Lemma 7.6 to single-bit maps is from the Fable note FABLE10 I1.

**Corollary 8.4 (non-specialness) [GS 8.11]. PROVED modulo LIT-ρ; refereed once (GS-R4: HOLDS).** In V[G_P], for any
GCH ground V in which [F, 5.1, 5.5, 5.6] hold, there is no f: λ → ω_{m+1} that is injective on <_{m+1}-chains.

*Proof.* Suppose p ⊩ "ḟ is such". With triples without thresholds and
U^+(q, y) = {k : some r ≤ q and v with y <_{m+1} v ≤ γ_r have r ⊩ ḟ(v) = k}, Lemma 7.6 gives (q*, y*) ≤ (p, γ_p)
stable for every single-bit map. Attach a top v above y* and let r ≤ q* decide ḟ(v) = k. Then k ∈ U^+(q*, y*) and
(r, v) ≤ (q*, y*), so by stability k ∈ U^+(r, v): some r_1 ≤ r and v_1 with v <_{m+1} v_1 have r_1 ⊩ ḟ(v_1) = k =
ḟ(v), against injectivity on chains. ∎ So the trees <_{m+1} of a generic □ are not ℵ_{m+1}-special; this closes the
cheapest route to refuting (Q-lev⁺) and fits the known fact that adding □ by initial segments adds Suslin-type trees
(recalled from memory, not checked).

### 8.3 The exact layers of an arm's window

Work with the π-rows at ℵ_ω (Theorem 7.8 with δ = ω), a top α of the fusion, m ≥ 1, θ* = π_m(α). An *arm* is
x = x_ν ∈ (w_ν, w_{ν+1}), ν ∈ B_m, with {x, α} ∈ H, lev(x, α) = m + 1 and π_m(x) ∈ N_{G^{(m)}}(θ*). Write
A_x = agree(Φx, Φα), A^{(j)}_x = A_x ∩ P_j, J¹_x = {c < x : Φα(ψ_α c) = Φx(ψ_x c)} (so J_{xα} = J¹_x × A_x),
E(ζ) = {c < α : ρ(c, α) < ζ} and Ē(ζ) = {c < α : ρ̄(c, α) < ζ} (increasing, continuous, of size ≤ ℵ_m for
ζ < ω_{m+1}).

**Lemma 8.5 (exact layers; the regressive chain) [OP F2, F3]. PROVED modulo LIT-ρ, [F, Theorem 4.2] and Lemma 7.2;
refereed once (O-R5: F2 CORRECT, F3 CORRECT).**
- (a) Δ′_x := {c < x : ρ(c, x) ≤ ρ(x, α)} = E(ρ(x, α) + 1) ∩ x, and E(ν) ⊆ Δ′_x.
- (b) For j ≥ m + 2, Inc^{(j)}_x := {ξ ∈ pred_{j−1}(x) : ρ̄(ξ, x) ≤ ρ̄(x, α)} = Ē(ρ̄(x, α)) ∩ x, the same for all j,
  and Ē(ν) ⊆ Inc_x.
- (c) A^{(m+1)}_x ⊆ K_1 := max(h_α(m), θ*) + 1, of size ≤ ℵ_m and independent of x.
- (d) For j ≥ m + 2, A^{(j)}_x ⊆ ht_{j−1}[Inc_x ∪ {x} ∪ (e^{j−1}_α)⁻¹[A^{(j−1)}_x]].
- (e) J¹_x ⊆ Δ′_x ∪ ψ_α⁻¹[A_x].
- (f) Define Y^{(j)}(ν) = P_j (j ≤ m), Y^{(m+1)}(ν) = K_1, Y^{(j)}(ν) = ht_{j−1}[Ē(ν) ∪ (e^{j−1}_α)⁻¹[Y^{(j−1)}(ν)]]
  (j ≥ m + 2), Y(ν) = ⋃_j Y^{(j)}(ν), Z(ν) = E(ν) ∪ ψ_α⁻¹[Y(ν)], W(ν) = Z(ν) × Y(ν). Then ⟨W(ν) : ν < ω_{m+1}⟩ is
  increasing and continuous with |W(ν)| ≤ ℵ_m, and if the *new layers* of the arm x_ν are killed (Φx and Φα disagree
  at ht_{j−1}(ξ) for j ≥ m + 2 and ξ ∈ N̄_x := {ξ ≤ x : ν ≤ ρ̄(ξ, α) ≤ ρ̄(x, α)}, and the first components disagree on
  N_x := {c < x : ν ≤ ρ(c, α) ≤ ρ(x, α)}), then J_{xα} ⊆ W(ν).

*Proof.* (a) For c < x < α, LIT-ρ (b), (c) give ρ(c, x) ≤ ρ(x, α) ⟺ ρ(c, α) ≤ ρ(x, α). If c ∈ E(ν): every
u ∈ [w_ν, α) has ρ(u, α) ≥ ν (tp(C_α ∩ w_μ) = μ, and ≥ μ + 1 inside (w_μ, w_{μ+1})), so c < w_ν < x, and
ρ(c, α) < ν ≤ ρ(x, α). (b) The same for ρ̄, with injectivity of ρ̄(·, α); membership in pred_{j−1}(x) is automatic since
ρ(ξ, x) < ω_{m+1} ≤ ω_{j−1}. (c) Block m + 1 of Lemma 7.2: below both heights the copy clause (inside h_α(m) + 1);
between them parity; above both, agreement needs E^m_x(ζ) = E^m_α(ζ), and for ζ > max(π_m(x), θ*) the colouring
c^{(m)}_ζ separates the adjacent values, while on (min, max] one side is 0. (d) x <_{j−1} α; [F, Theorem 4.2]'s three
ranges: above s_α the d-colours separate, between s_x and s_α parity, at s_x the point x, and below s_x either
ξ ∈ Inc_x or e_x(ξ) = ρ̄(ξ, α) = e_α(ξ) and agreement needs e_α(ξ) ∈ A^{(j−1)}_x. (e) ψ_x and ψ_α agree off Δ′_x.
(f) Images and preimages under the fixed injections commute with increasing unions; by (a), (b),
Δ′_x = E(ν) ⊔ N_x and Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x, so killing the new layers leaves A^{(j)}_x ⊆ Y^{(j)}(ν) by induction
on j and J¹_x ⊆ Z(ν). ∎

So an arm's window splits into an *old part* W(ν), shared by all later arms and growing regressively in ν, and *new
layers* N_x, N̄_x. Whether replies can be forced to agree on the new layers is the open part ([OP] F4, F5: the
anti-tag construction, from the Fable note FABLE10 I2, is SKETCH; the folding step is PROVED given Theorem 7.8, the
rest HOPE). At ℵ_δ the window part (the chain W(ν)) is PROVED in our notes ([FR2] C.3); its (Stat)/(Sp)/(W) steps are
SKETCH.

### 8.4 The π-coding barrier

The mechanism at issue (from our notes' analysis of a Fable proposal, [OP] Q4): fix in advance sets T_j ⊆ η × η
(j ≥ 1) with |T_j| = ℵ_j and a countable F; at level j + 1 colour v by c_j(v) = (k_v, u_v↾T_j, u_v↾F); a targeted arm
x < α with c_j(x) = c_j(α) and J_xα ⊆ T_j ∪ F is a match. Write H^π_{m+1} for the level-(m+1) edges of H with
G^{(m)}-adjacent free values.

**Proposition 8.6 [GS 8.14]. (a)–(c) PROVED modulo Theorems 7.8 and 8.3 with their inputs, Proposition 8.2 and [OP]
Q4, except the bullets marked HEURISTIC; (d) is a summary; refereed once (GS-R5: HOLDS WITH FIXES).** At ℵ_ω, in
L[K][G_P × G_R] (for the scope in 𝔻4 see the end of this subsection):
- **(a) The count closes at one sub-level, for rows with literal level-exact windows.** c_j takes ℵ_{j+1} values for
  fixed k < ω_{j+1} (GCH); code c(v) := ⟨j(v), c_{j(v)}(v)⟩ as an ordinal < ω_{j(v)+1}, j(v) least with
  k_v < ω_{j(v)+1} (and distinct private codes for the < λ vertices v whose domain misses T_j ∪ F). The code records
  j(v), so c(x) = c(α) gives j(x) = j(α) =: j and c_j(x) = c_j(α). Consequence (1) of Theorem 8.3 gives ℵ_{j+1}
  level-(j+1) arms x with c(x) = c(α), so k_x = k_α and u_x, u_α agree on T_j ∪ F. If every level-(j+1) edge had
  windows ≤ ℵ_j = |T_j|, only concentration (J_xα ⊆ T_j ∪ F) would remain.
- **(b) The π-coding barrier: for the π-rows, (Q-lev⁺) does not close the count.** The π-rows bound windows by ℵ_j at
  level j + 1 only on H^π-edges; if π_j(x) = π_j(α) the bound is ℵ_{j+1}. Opponent's defence: choose pairwise disjoint
  T′_j ⊆ T_j with |T′_j| = ℵ_j, and play u_v↾T′_j := ι_j(π_j(v)) whenever T′_j ⊆ D_v, with ι_j: ω_{j+1} → ω1^{T′_j}
  injective. This is a legitimate assignment (π is in the model, and (RL^π) quantifies over all assignments). Then
  c_j(x) = c_j(α) forces π_j(x) = π_j(α), so no c_j-monochromatic pair at level j + 1 is an H^π-edge: with targets T^π
  it is not targeted, and with targets T^H its window is bounded only by ℵ_{j+1} > |T_j|, so J_xα ⊆ T_j ∪ F is not
  certified. *Scope:* this blocks certification by this mechanism with sets T_j fixed in advance. It does not show that
  the windows are large, it does not reach targets T_α chosen per top or after Opponent's strategy, and it does not
  defeat Row (the coding uses up T′_j, and Opponent must still avoid every other match).
- **(c) The two chromatic numbers.** χ(H_{m+1}) = ℵ_{m+2} (Theorem 8.3) and χ(H^π_{m+1}) = ℵ_{m+1}: "≥" by Theorem 7.8
  applied to a labelling into ω_m; "≤" because v ↦ π_m(v) is proper on H^π_{m+1} (G^{(m)} is loopless). The part of
  H_{m+1} where the π-rows control windows is one cardinal lower, and (b) uses exactly this. [HEURISTIC: an escape
  inside this design would need the chromatic choice with more than ℵ_{m+1} colours, hence ℵ_{m+2} stabilised sets,
  beyond Lemma 7.6's capacity; raising the free coordinate one level moves the arms up one level too.]
- **(d) What (RL^π) still needs.** One of: (i) window control at level j + 1 that an ℵ_{j+1}-valued reply cannot code
  (by (c) not from a free coordinate at level j with ≤ ℵ_{j+1} values); (ii) targets depending on the top or chosen
  after Opponent's strategy, which escape (b), leaving concentration ([OP] F2–F5, Lemma 8.5) open; (iii) an argument
  not based on monochromatic captures of a colour fixed before the fusion.

*Scope of the barrier* (REFEREE-2; the transfer below is an observation that was not separately refereed). Proposition 8.6 is proved only at ℵ_ω in L[K][G_P × G_R], not in 𝔻4. Part (b)
uses only Lemma 7.2's window bounds and that π lies in the model, so its defence transfers verbatim to the π-rows of
Theorem 7.8 in W_η[P^η × R^η] of 𝔻4 at every non-fixed η (and to those of Theorems 7.15 and 7.18). Parts (a) and (c)
use Theorem 8.3, which is proved only in L[K]; in 𝔻4 they are not proved. So the barrier is a proved obstruction to
this one mechanism in L[K], and in 𝔻4 only its defence (b) is.

### 8.5 Targets and commitments at fixed points

**Setting [T 14.0].** M ⊨ ZFC + GCH; η a fixed point of any cofinality with □_η, walks ρ, ρ̄; a hybrid design 𝔇 with
base s_0 (Definition 6.7.1; Z = ∅ gives a window design); H on λ with (A′); Φ the map of Theorem 6.7; ψ_a the
injections of CI_η; the H-realisation rows z_a(c, ξ) = ⟨Φ(a)(ψ_a(c)), Φ(a)(ξ)⟩ and targets T^H_a. For r̄ < η, l(r̄) is
the least i ≥ 1 with r̄ < ω_i and Inc(u, r̄) = {ξ < u : ρ̄(ξ, u) ≤ r̄}.

**Lemma 8.7 [T 14.1]. PROVED; refereed once (T-R4: HOLDS).** lev(u, v) = l(ρ̄(u, v)). *Proof.* ρ ≤ ρ̄ gives
l(ρ̄) ≥ lev, and ρ̄(u, v) < ω_{lev(u,v)} ([F, Lemma 4.1(iii)], valid at every ordinal level) gives ≤. ∎

**Proposition 8.8 (agreement covering) [T 14.2]. PROVED modulo LIT-ρ and Theorem 6.7's case analysis; refereed once
(T-R4: HOLDS WITH FIX, the size step now uses Theorem 6.7's case split).** For u < λ and r̄ < η there is W(u, r̄) ⊆ η,
defined from u, r̄, ρ, ρ̄ and 𝔇 alone, with |W(u, r̄)| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η (l = l(r̄)), such that
agree(Φ(u), Φ(v)) ⊆ W(u, r̄) for every H-edge u < v with ρ̄(u, v) = r̄.

*Proof.* Define W_b ⊆ P_b along the blocks, with I = Inc(u, r̄): W_pre = P_pre; W_b = P_b for b < l and for misaligned
windowed b (st(b) < l ≤ b); for aligned windowed b, W_b = {ζ < h′_u(b) : π_b(ρ̄(ξ^{u,b}_ζ, u)) ∈ W_{<b}}; for full
z ≥ l, W_z = {ζ < h′_u(z) : ξ^{u,z}_ζ ∈ I} ∪ {ζ < h′_u(z) : ξ^{u,z}_ζ ∉ I, π_z(ρ̄(ξ^{u,z}_ζ, u)) ∈ W_{<z}}. The codes
lie in the domains of the π's, which map into earlier blocks, so the recursion is defined. *Covering* (by induction
along the blocks, with Lemma 8.7 giving the level): Theorem 6.7's case analysis with "∈ A" replaced by "∈ W" on the
copy targets. *Size:* the part W_0 formed by P_pre, the blocks below l, the misaligned blocks and the first clauses
has size ≤ ℵ_{U′(l)+1} + |Z|·ℵ_l (the absorption of Theorem 6.7); on W ∖ W_0 the copy map is injective into strictly
earlier blocks, and [COF 12.3] gives |W| ≤ ℵ0·|W_0| < η. ∎

**Corollary 8.9 (targets and (W) at fixed points) [T 14.3, 14.4]. PROVED modulo LIT-ρ, [E, Lemma 8.2] and
Theorem 6.7's proof; refereed once (T-R4: HOLDS; 14.4 with a wording fix).** Put
W*(b, r, r̄) = (Δ′(b, r) ∪ ψ_b⁻¹[W(b, r̄)]) × W(b, r̄) and 𝒲_b = {W*(b, r, r̄) : r, r̄ < η}.
- (a) 𝒲_b ⊆ [D_b]^{<η}, |𝒲_b| ≤ η, 𝒲_b is defined without row values, and every H-edge b < a has
  J_ba ⊆ W*(b, ρ(b, a), ρ̄(b, a)). So Row's moves (z_a, T_a, 𝒲_a), T_a ⊆ T^H_a, are never faulty in 𝔊^{T,W}_η.
- (b) Every H-edge of level l has |J_ba| ≤ ℵ0·(ℵ_{U′(l)+1} + |Z|·ℵ_l) < η, so every targeted pair is dangerous.
- (c) If χ(H) > η, every Opponent whose replies are constant on each row loses against (z_a, T^H_a, 𝒲_a).
- (d) In 𝔻4 over L⁻, at every fixed point η, (a)–(c) hold in W_η[P^η] for H = H^{(J,η)} and the designs of §§6.2–6.3;
  (a), (b) persist to every outer model with the same λ, and (c) to every such model where χ(H) > η, in particular
  W_η⁺.

*Proof.* (a) If (c, ξ) ∈ J_ba then ξ ∈ A ⊆ W(b, r̄) (Proposition 8.8), and if c ∉ Δ′(b, r) then ψ_a(c) = ψ_b(c) (CI_η),
so ψ_b(c) ∈ A. Sizes: |Δ′(b, r)| ≤ |r| + ℵ0, ψ_b is injective, and there are η pairs (r, r̄). (b) From (a) and
|Δ′| < ℵ_l ≤ K. (c) A play against such an Opponent with no match gives an η-colouring a ↦ (k_a, constant reply) of H;
χ(H) > η gives a same-colour H-edge, which is a targeted dangerous match, and no move is faulty. (d) Over L⁻ the designs
exist in W_η[P^η] (no weakly inaccessibles), (A′) and χ(H) > η are §6, and the persistence is as stated (Corollary
6.2's play argument for W_η⁺). ∎

**Remark 8.10 (the free-coordinate rows) [T 14.6; COF 15.5]. PROVED at cofinality ω (T-R5: holds at cf ω; fixes
applied); at cf η > ω PROVED modulo [COF 15.1, 15.5] (C-R12: HOLDS WITH FIX), see Proposition 7.22(d).** At a fixed point η of countable cofinality, Proposition 8.8 and Corollary 8.9(a), (b) hold verbatim for the
rows of Theorem 7.15 (the colourings of (A″) and the E-data), applied in W_η[P^η × R^η]: the covering uses d-colours
only on edges of H′_b, which is contained in the graph that (A″) colours; at a block m ∈ J* the values
2·⟨d^m_ζ(·), E^m_·(ζ)⟩ agree only if the d-colours agree (the pairing is injective); and W(u, r̄) is defined without
row values, so the same commitments serve both row systems. So these rows never make a faulty move. The case
cf η > ω is the same check for Lemma 7.17's rows in W_η[P^η × R^η] ([COF 15.5], "Commitments").

*What is not delivered at fixed points* [T 14.5, rewritten after T-R4 and T-R5]: level-exact windows (SL^T) on all
H-targets. For [T] 14.0's rows, Φ↾P_pre ≡ 0, so at levels l ≤ s_0 every edge agrees on all of P_pre, and at levels
l > s_0 the misaligned block P_l is uncontrolled. The free-coordinate rows get level-exact windows on their arms from
(A″) and the alignment lemma, at every fixed point (Theorem 7.15, D.3 at cf ω; Lemma 7.17 at cf > ω), and (SL^T) with
the restricted targets T^{π*} (Proposition 7.22(c)). Open (§10): level-(m+1) edges whose free values are not
G^{(m)}-adjacent, and the levels ≤ s_0 + 2.

### 8.6 Status of the reply layer

- **O1 (ℵ_ω)** and **O2 (the other non-fixed points):** for the π-rows, the reply layer is (RL^π) (Proposition 8.2),
  plus nothing else: commitments and windows on the targeted pairs are proved. (RL^π) is open. The count half is
  blocked for fixed target sets by Proposition 8.6(b) (proved in L[K] at ℵ_ω; in 𝔻4 only the defence (b) is proved,
  §8.4); concentration is open (Lemma 8.5).
- At fixed points (O6) the reply layer is open. The 𝔖^{0,T} layer is proved at every fixed point (§§7.5–7.6), and the
  targets and commitments are proved (Corollary 8.9, Remark 8.10).
- No result here shows that Opponent wins anywhere.

## 9. The conditional global theorem

**Lemma 9.0 (killers everywhere suffice) [GL 1.1]. PROVED modulo [LIT-ℵ1]; refereed once (GL-R1: HOLDS).** In a
model of ZFC in which every successor cardinal μ ≥ ℵ2 has a killer, no cardinal is a witness for ℵ1.

*Proof.* A witness μ for ℵ1 needs every graph of chromatic number μ to have a triangle-free subgraph of chromatic
number ℵ1. μ finite or μ = ℵ0: the complete graph K_μ has no subgraph of chromatic number ℵ1. μ = ℵ1: [LIT-ℵ1] gives
a graph of chromatic number ℵ1 whose triangle-free subgraphs are countably chromatic. μ ≥ ℵ2 a successor: a killer.
μ a limit: choose successors μ_i < μ cofinal in μ and killers G_i of μ_i; the disjoint union G has χ(G) = μ, and a *triangle-free*
subgraph of chromatic number ℵ1 would meet some G_i in a *triangle-free* subgraph of chromatic number ℵ1 (a disjoint union has
chromatic number the supremum of its pieces'), which a killer does not have. ∎

### 9.1 The hypotheses

- **LH^free(η)** (η singular, not a fixed point): in W_η[P^η × R^η], Row has a winning strategy in 𝔊^{T,W}_η, for
  example with the fixed π-rows Φ^π of Theorem 7.8 and their targets and commitments. By Theorem 7.8 these rows win
  𝔖^{0,T}_η there, and by Proposition 8.2 what is missing for them is exactly (RL^π). The label layer holds there
  (Corollary 6.2).
- **LH^glob(η)** (η a fixed point): in W_η[P^η], Row has a winning strategy in 𝔊^{T,W}_η. The label layer holds there
  (Theorem 6.9), and the rows of §§6.2–6.3 never make a faulty move and win against row-constant replies
  (Corollary 8.9).
- **(RL)** is LH^free(η) at every non-fixed-point singular and LH^glob(η) at every fixed point.
- **LH^0(η)** (any singular η): in W_η⁺, Opponent has no winning strategy in 𝔊^{T,W}_η. By Proposition 8.1 this is
  "for every first-reply rule υ, Opponent has no w.s. in 𝔖^{υ,T,W}_η in W_η⁺"; Corollary 7.20(b) is its case υ ≡ 0
  without commitments, at every singular.

LH^free(η) ⇒ LH^0(η) and LH^glob(η) ⇒ LH^0(η): Row's strategy, and so the absence of an Opponent strategy, survives
the closed forcings between the two models (Proposition 7.10(b) with Lemma 2.8; [FR2 T.2(b)], refereed F-R2).

**Theorem 9.2 (the global theorem) [T 5.3]. PROVED modulo (L), (RL) and the working-note results cited for Theorem
A(ii)–(iii); refereed (T-R1: HOLDS WITH FIX, citations
and the survival argument; the R^η addendum T-R2).** Let V* = (L⁻)^{𝔻4}. Assume the list (L) of §2.5, the [ELC] items
of §4 (proved and refereed there), the profiles of C(σ), P^ν and P_Λ^ν, and (RL). Then V* ⊨ ZFC + GCH, V* has the
cardinals of L⁻, every successor μ ≥ ℵ2 has a killer, and no cardinal is a witness for ℵ1.

*Proof.* (1) ZFC, GCH and the cardinals: Lemma 3.4; X_{η⁺} = P^η × R^η has the X-profile (Proposition 7.10(c)).
(2) μ = ν⁺, ν regular uncountable: Corollary 4.12. (3) μ = η⁺, η singular: Row has a winning strategy in 𝔊^{T,W}_η in
W_η[X_{η⁺}] (LH^free at non-fixed points, with the label layer from Corollary 6.2; LH^glob at fixed points); it
survives to W_η⁺, since C(η⁺) ∗ A(η⁺) is η⁺-strategically closed (Lemma 2.8); W_η⁺ satisfies GCH; P_Λ^η adds a killer of
η⁺ ([G5, Theorem 8.1] at cf ω, [COF 2.1] at every cofinality, §3.3); the killer survives the rest of 𝔻4 by (SC1) and
Lemma 2.7. (4) Lemma 9.0. ∎

**Remark 9.2′ (the weaker hypothesis) [FR2 T.2]. PROVED modulo Theorem 7.11; refereed once (F-R2: HOLDS).** Theorem 9.2
holds with LH^0(η) in place of LH^free(η) / LH^glob(η) at every singular η: in step (3), Theorem 7.11 applied in
W_η⁺ gives the killer of η⁺ from LH^0(η) alone, at every cofinality.

**Corollary 9.3 (set forcing over L below φ_0) [T 5.4]. PROVED modulo (L) without [LIT-CF] and the working-note
results cited for Theorem A(ii)–(iii); (iv) also modulo LH^free below φ_0; refereed (T-R1, two
passes).** Let φ_0 be the least fixed point and 𝔻4↾φ_0 the truncation (first the Q(σ), then the levels F_σ, for
successors σ < φ_0), a set forcing over L; W_η, W_η⁺ and LH^free(η) are read in its models. In L^{𝔻4↾φ_0}:
(i) ZFC + GCH, with the cardinals and cofinalities of L; (ii) every ν⁺ < φ_0 with ν regular uncountable has a killer;
(iii) at every singular η < φ_0, χ(N_η) = η⁺, and [COF] Cor 6.8 holds in W_η[P^η] and W_η⁺; (iv) if LH^free(η)
holds for every singular η < φ_0, then every successor μ with ℵ2 ≤ μ < φ_0 has a killer and **no cardinal ≤ φ_0 is a
witness for ℵ1**.

*Proof.* Below φ_0 there is no inaccessible of L, so L replaces L⁻ and Theorem 9.2's proof applies for σ, η < φ_0;
the pieces above enter only through their closure, which truncation keeps. χ(N_η) = η⁺ survives P_Λ^η (the play
argument) and the later levels (they add no η⁺-sequences). (iv) is Lemma 9.0's case analysis, with μ = φ_0 and the
other limits ≤ φ_0 as disjoint unions. *Cardinal arithmetic at φ_0:* 𝒬↾φ_0 has dense size ≤ ∏_{σ<φ_0} σ⁺ ≤
φ_0^{φ_0} = φ_0⁺ (Lemma 3.2), likewise 𝕃ev↾φ_0 over L[𝒬↾φ_0], so cardinals > φ_0⁺ are preserved and GCH above φ_0
holds by nice names. *Regularity of φ_0⁺:* if cf φ_0⁺ = κ′ < φ_0⁺ after one of the two parts, then κ′ ≠ φ_0 (cf φ_0 = ω
is preserved), so κ′ < φ_0; the cofinal sequence would appear after the pieces at cardinals ≤ some successor
π ∈ (κ′, φ_0), since the rest adds no π-sequences; those pieces have dense size ≤ π⁺ < φ_0⁺. *2^{φ_0}* = φ_0^ω is
computed in L, as no ω-sequences are added. No class forcing is involved. ∎

**Corollary 9.4 (below φ_ω and below φ_{ω1}) [T 10.5, 10.9]. PROVED modulo the same, the [COF] and [T] items of §6.2;
the last clause also modulo (RL) below the bound;
refereed once (T-R2: HOLDS; 10.9 with a wording fix).** Corollary 9.3 holds with φ_ω (the least limit of fixed points)
or φ_{ω1} (the least fixed point of uncountable cofinality) in place of φ_0, with (iii) at every singular below it and
(iv) read with LH^glob(η) at the fixed points η below it. So, relative to the reply layer, **no cardinal ≤ φ_{ω1} is a
witness for ℵ1** in L^{𝔻4↾φ_{ω1}}. *Proof.* Every fixed point below φ_{ω1} has countable cofinality, so Corollaries
6.2 and 6.5 cover every singular below it; φ_{ω1} is below the least inaccessible of L. The arithmetic at φ_{ω1}: cf
φ_{ω1} = ω1 is preserved; 2^{φ_{ω1}} = φ_{ω1}^{ω1}, since the only piece adding ω1-sequences is A(ℵ1), of dense size
ℵ2, so every ω1-sequence from φ_{ω1} has a nice A(ℵ1)-name over L[𝒬], and there are φ_{ω1}⁺ of them; regularity of
φ_{ω1}⁺ as in Corollary 9.3. ∎

Corollary 7.9 holds also in 𝔻4↾φ_0 over L ([FR F.7], refereed F-R1). We state Corollaries 7.16, 7.20 and Proposition 7.21
only for 𝔻4 (resp. 𝔻4^R) over L⁻.

**Remark 9.5 (what a proof of (RL) would give; conditional only).** DotCSV's submission rrzjvv gives, from large
cardinals (an inaccessible limit of measurables), a model of ZFC in which every λ ≥ ℵ2 is a witness for ℵ1; the site
checked its one-stage form (one measurable, CH, the pair (ℵ2, ℵ1)), not the iteration. If (RL) (or LH^0 at every
singular) were proved in 𝔻4, Theorem 9.2 would give a model with no witness for ℵ1 from Con(ZFC), and together with
rrzjvv the statement of #1175 at κ = ℵ1 would be independent of ZFC relative to those large cardinals. Neither (RL)
nor LH^0 is known to hold in any model.

## 10. Open questions

- **O1 / O2 (the reply layer at non-fixed points).** Prove (RL^π) for the π-rows (Proposition 8.2), or LH^0(η), in
  W_η of 𝔻4; or find other rows. Known: commitments and level-exact windows on the T^π-pairs (Proposition 8.2),
  (Q-lev⁺) (Theorem 8.3), the exact layers of an arm's window (Lemma 8.5). Blocked: the count for fixed target sets on
  the π-rows (Proposition 8.6(b)). Open routes: 8.6(d) (i)–(iii).
- **O6 (fixed points).** The reply layer at every fixed point. (The 𝔖^{0,T} layer is now proved at every fixed
  point, §§7.5–7.6, and targets and commitments by Corollary 8.9 and Remark 8.10.) Level-exact windows (SL^T) on all
  H-targets: they fail at levels ≤ s_0 for [T] 14.0's rows (Φ↾P_pre ≡ 0), and for the free-coordinate rows they are
  proved only on the arms and the restricted targets T^{π*} (Proposition 7.22); level-(m+1) edges with equal free
  values are not controlled.
- **The π-coding barrier.** Its defence (Proposition 8.6(b)) is proved in L[K] at ℵ_ω and transfers to the π-rows of
  𝔻4; (a) and (c) are proved only in L[K] (§8.4). Does any design give window control at level j + 1 that an
  ℵ_{j+1}-valued reply cannot code (Proposition 8.6(c), (d)(i))? Is there a version of the count with targets
  depending on the top?
- **Side points still SKETCH in our notes:** the case m = 0 of Theorem 8.3; the (Stat)/(Sp)/(W) steps of the anti-tag
  construction at ℵ_δ ([FR2] §C). (The X-slot placement of R^η at fixed points and Corollary 7.13 at ℵ_δ and in 𝔻4,
  listed here before, are now proved: Proposition 7.21, Corollary 7.19.)
- **Above a weakly inaccessible.** Whether plain sparse labellings win 𝔊_η when a weakly inaccessible lies below η
  (§7.4). Not needed over L⁻.
- **Class forcing.** Theorem 9.2 uses [LIT-CF]; Corollaries 9.3–9.4 avoid it below φ_{ω1}. A set-forcing version
  above φ_{ω1} is not attempted.
- **Not included, though in our notes:** a further analysis of π-reading rules and per-top targets (refereed once only
  as this note was being finished, and relying on an Opponent-side note outside this package's scope), a second
  Opponent-side note (an "echo" attack proposed in the Fable note FABLE11 I3), and all HOPE items.

## 11. Novelty (as far as we know)

The reading recorded in [D, §10], [E, §10], [F, §12] and [G5, §12] applies. For this note we also read, at the source,
Todorcevic's survey [To11, §8] and Komjáth [Ko92]. As far as we know:
- the capture tower after a level iteration (Theorem 5.3, antichain mixing) is new; its skeleton is [F, Lemma 9.2];
- hybrid designs and the label layer at fixed points of uncountable cofinality (§6.3) are new; the upper-range clause
  of their rows is the Erdős–Hajnal map [EH66] ([To11, Thm 8.2]), as in [F];
- the free coordinate with a parametrised stabilisation and a chromatic choice (§7, including §7.6), (Q-lev⁺) and the
  bounds ℵ_{m+2} ≤ χ(A(ℵ_ω, ω_{m+2})) in L[K] (Theorem 8.3) are new; Corollary 8.4 may be known to specialists in
  forcing □ by initial segments (we recalled, not checked, that such forcings add Suslin-type trees);
- the consequence χ(EH(ω_{m+2})) ≥ ℵ_{m+2} in L[K] (§8.2) concerns the chromatic numbers that [To11, Problems 8.17
  and 8.20] ask about (in L only χ > ℵ0 is recorded there, Cor 8.19); it is a bound in one model, not an answer;
- Lemma 7.14A (cardinal designs) is an elementary combinatorial lemma; it is very likely known in some form;
- the games, layers and the barrier are statements about our own constructions.

That is a reading, not a proof of priority. **An expert check is advised**, in particular of the use of class forcing
over L⁻ and over L⁻[𝒬] ([LIT-CF]; we could not pin the theorem numbers in [LIT-CF]) and of the □- and LHR-inputs.

## 12. INDEPENDENT REVIEW

All referees were Claude agents (Claude Opus 5.5), run blind, read-only, without web access and without running code.
The rows up to F-R3 refereed our working notes (shipped in [`notes/`](notes/), with their referee records), not this
README; REFEREE-1 and REFEREE-2 refereed this README and the submission. "Refereed once/twice" in the labels counts
the rounds below. These are AI reviews; **no human has checked this package.**

| referee | date and time (CET, 1 Jan 2027) | scope | verdict |
|---|---|---|---|
| GL-R1 | about 13:25 | [GL] Lemma 1.1 (= Lemma 9.0), Lemmas 5.1–5.2 (= Lemmas 2.7–2.8) | HOLDS; 5.1 WITH FIX (class clause) |
| E-R1 | about 14:05 | [ELC] §§1–9 (= §4) | no error; fixes 1–7 applied |
| T-R1 | 14:10–14:35, second pass 14:44 | [T] §§1–6 (§§3, 5, 6.1, Theorem 9.2, Corollary 9.3) | Theorem 5.3 HOLDS; Lemma 5.2(iii), Cors 5.4, 6.2 WITH FIX; fixes 1–9 and second-pass fixes applied |
| T-R2 | 15:11–15:26 | [T] §§9–10 (single-level capture; Theorem 6.4, Corollaries 6.5, 9.4) | HOLDS; 10.3/10.7 WITH FIX (play lengths, (†)); R^η citation fix |
| T-R3 | 15:33–15:42 | [T] §12 (Theorem 6.8′, Theorem 6.9) | no FAILS; 12.5, 12.7 WITH FIX; 12.8 wording |
| T-R4 | 15:48–15:55 | [T] §14 (§8.5) | every PROVED item holds; 14.2, 14.4 WITH FIX; a remark rewritten |
| T-R5 | 16:02–16:07 | [T] Remark 14.6 and the scope of 14.5 (Remark 8.10) | no step fails; 14.6 holds at cf ω; an overclaim and four wording points fixed |
| C-R1–C-R10 | morning to 15:04 | [COF] §§1–13 (cofinality-free inputs, window designs, the fixed-point capture) | no mathematical error standing: R4 found an error in the proof of [COF 12.9] (repaired, statement true); R8 found a wrong label on [COF 13.13] (corrected) |
| C-R11 | 15:33–15:47 | [COF] §14 (Remark 6.7.0, Theorem 6.7, Lemma 6.8) | no item wrong; 8 fixes applied |
| C-R12 | 16:05–16:16, follow-up 16:18–16:21 | [COF] §15 (Lemma 7.17, Theorem 7.18, Corollaries 7.19, 7.20, Remark 8.10 at cf > ω, Propositions 7.21–7.22 at cf > ω) and [FR2] D.1, D.2 | no failing step; 15.2, 15.5, 15.6 WITH FIX, nits applied; follow-up on 15.4(c′) HOLDS WITH FIX (wording) |
| GS Referee 1 | about 12:55–13:06 | [GS] Theorem 1.1 (Theorem 7.11 at cf ω) | HOLDS WITH FIX |
| GS Referees 3, 4 | 14:10–14:25; 14:40–14:51 | [GS] 8.6, 8.8, 8.9, 8.11 (Theorem 7.8 at ℵ_ω, Lemma 7.6, Prop 8.2(b), Cor 8.4) | no failing step; Referee 4 upgraded 8.6 to PROVED |
| GS Referee 5 | 15:08–15:21 | [GS] 8.13–8.15 (Theorem 8.3, Proposition 8.6, Proposition 7.10) | no failing step; fixes applied |
| GS Referee 6 | 15:24–15:35 | [GS] 8.17 (Lemma 7.12, Corollary 7.13) | no failing step; 8.17B WITH FIXES |
| F-R1 | 15:00–15:12 | [FR] F.1–F.8 (§§7.1–7.3) | no failing step; F.4 WITH FIX (i)–(viii) |
| F-R2 | 15:47–15:59 | [FR2] §§A, B, D (Theorem 7.11 at every cofinality, §7.4, §7.5, Remark 9.2′) | no failing step, no downgrade; 8 minor fixes applied |
| F-R3 | 16:07–16:17 | [FR2] §§F–G (X.0–X.2, G.1; Propositions 7.21–7.22) and the D.5 edits | no failing step, no downgrade; G.1(c) and the D.5 edits WITH FIX (wording) |
| O-R1 to O-R5 | 13:58–14:47 | [OP] P1–P3, Q1–Q4, F1–F5 (§§8.1, 8.3, 8.4) | P1, P2, P3 CORRECT; P1′ WITH FIXES; F1–F3 CORRECT; F4(i) WITH FIXES |
| REFEREE-1 | report at 16:31 | this README (in full) and submission.txt, with the cited parts of [D], [E], [F], [G5] | READY AFTER FIXES: 9 required fixes, 9 optional |
| REFEREE-2 | report at 16:32 | this README (§§1–11, 14) and submission.txt, with [G5] §§1–2; not the notes | READY AFTER FIXES: no failing step in what the README reproduces; 4 required fixes |
| REFEREE-3 | report at 17:12 | fix-check: the fixes of REFEREE-1 and REFEREE-2, the new §§2.7 and 7.6 in full, README–submission consistency, over 100 note labels spot-checked | READY AFTER FIXES: no mathematical error in the new material; 5 required fixes (applied, below) |

*The fixes after REFEREE-1 and REFEREE-2* (applied by the editor, 1 Jan 2027 from 16:42, then checked by REFEREE-3):
- the working notes are shipped in [`notes/`](notes/); every item that rests on them carries its label ("PROVED modulo
  [X n.m]"), and §2.6 lists what is proved in full here and what is only outlined (REFEREE-1 R4, REFEREE-2 R1, R3);
- the killer is [D]'s definition throughout (§§1.1, 2.1), and our killers are noted to be killers (REFEREE-1 R1);
- the reply layer is paired with 𝔖^{υ,T,W}_η (§2.2; REFEREE-1 R2, REFEREE-2 R2);
- the hypothesis is stated as "Row has a winning strategy" (RL), or LH^0 (header, §1.2, submission; REFEREE-1 R3);
- §1.5 now says that targets and commitments at fixed points are proved (Corollary 8.9; REFEREE-1 R5);
- Proposition 7.10(b) uses W_η⁺ = W_η[P^η × R^η][G_S] as in Definition 3.3, the old argument is (b′), and the
  submission's "side extension" is replaced by "in W_η[X_{η⁺}] and W_η⁺" (REFEREE-1 R6, REFEREE-2 R4);
- the [Elc26] checkout wording (§4, Remark 4.13(D6), below; REFEREE-1 R7); T-R5 in the submission (R8); Corollary B
  identical in both texts (R9);
- the survival lemmas are reproduced with proofs (§2.7); Setting 6.3 covers limits of fixed points; Theorem 6.4's
  name tops are outlined; Lemma 6.8 defines a_ν, y_ν; D.2 says κ infinite; Proposition 8.6(a) codes j; Theorem 8.3
  indexes its tasks by ι; Definition 4.2 names the (L3′) variant; Lemma 3.1 is folklore; [LIT-CF] is stated over
  L⁻[𝒬] with sets as conditions; Corollary 7.16's parts are (a), (b); the scope of the barrier (§8.4) (the optional
  items of both reports);
- new refereed results from the notes: §7.6 (C-R12, F-R3), Corollary 7.13 at ℵ_δ and in 𝔻4, Remark 8.10 at cf > ω.

*The fixes after REFEREE-3* (applied 1 Jan 2027, after 17:13; not re-refereed, all wording or labels): Lemma 9.0's
proof argues with triangle-free subgraphs (REFEREE-1 R1 completed); Lemma 7.17's outline counts the blocks b < m and
bounds A ∩ P_m by max(h′_x(m), h′_α(m)) ∪ S_{xα}; the in-text labels of §§7.5–7.6 name their note items, as §1.4
does, and Proposition 7.22 is "PROVED modulo [FR2 G.1], [COF 15.5]"; §14 says that only the defence of
Proposition 8.6(b) transfers to 𝔻4, and §8.4 marks that transfer as not separately refereed; the submission says
"a Row winning strategy in 𝔊^{T,W}_η".

*Correction after publication* (1 Jan 2027, found by a later blind check of the bounded result): §2.3 had
stated N^{LHR}_β as {t < β : sup(C_β ∩ t) < min C_t}, dropping the clauses t ∈ C_β and sup(C_β ∩ t) ≥ min C_β of
[F, §2]. That larger graph is not the one LIT-LHR covers. §2.3 now gives [F]'s form, which is the one the proofs
use (see the proof of clause (c) in §5); no conclusion changes.

*Which text of [Elc26] was read.* Our notes [ELC] read the copy of commit 79693fd pinned in our pipeline (§§0–5, 9,
10) and, for §§6–8 and 11, a checkout of the same commit made in the [ELC] session; E-R1 re-derived every PROVED
item from these. An earlier file-by-file hash check of the pinned copy against that commit ([U] and [ELC] headers)
could not be repeated by a later referee ([G5, §13]), so the identity of the pinned copy with the commit should
be treated as unconfirmed.

## 13. Authorship and AI disclosure (WHAT IS MINE)

The results and proofs labelled as ours were found and written by Claude agents (Anthropic: Claude Opus 5.5) in
Claude Code, working for Nacho Mascort, who directed the work. The referees were Claude agents (§12). Idea notes by
Claude agents on another Anthropic model (Claude Fable) proposed three of the mechanisms used here: **FABLE10 I1**
(raise the capacity of a block by a parametrised stabilisation: (Q-lev⁺), Theorem 8.3, and the single-bit use of
Lemma 7.6), **FABLE10 I2** (anti-tags: free data for the top chosen last, §8.3), and **FABLE11 I1** (a late free value
chosen on a club: Lemma 7.12, Corollary 7.13). The mechanism B1 analysed in §8.4 and the proposal of one free
coordinate beyond the label-coded part go back to the earlier Fable note FABLE9. Every statement and proof reproduced
here was written and refereed by Opus agents. **No human has verified any of it.**
- **Ours:** the design 𝔻4 and its scheduling (§3); Lemma 3.2 (Lemma 3.1 is folklore, included for completeness); the
  capture tower (Theorem 5.3) and §§5–6 as stated here; hybrid designs (Definition 6.7.1, Theorem 6.7, Lemma 6.8);
  the free coordinate (§7), Lemmas 7.2–7.6, Theorem 7.8, Lemmas 7.12, 7.14A–B, Theorems 7.14–7.15, and §7.6
  (Lemma 7.17, Theorem 7.18, Corollaries 7.19–7.20, Propositions 7.21–7.22); §8 (Lemma 8.0, Propositions 8.1, 8.2,
  8.6, Theorem 8.3, Corollary 8.4, Lemma 8.5, §8.5); §9 as an assembly. The fixes of §12 are the referees'.
- **elcontemplador's [Elc26]:** the stages Q(θ), A(θ), B(θ) and their proofs, which §4 re-proves at a regular width
  in the form 𝔻4 uses; the killers of ν⁺ for regular ν are theirs. Our text is a re-proof, not a copy.
- **Not ours:** Todorcevic's ρ and ρ̄ [To87]; the Lambie-Hanson–Rinot graphs [LHR17]; S. Friedman's class forcing
  over L [LIT-CF]; [LIT-ℵ1] (credited in [D] to Land and Beltran); the Erdős–Hajnal map [EH66] and the facts on EH(θ)
  quoted from [To11] and [Ko92]; the survival lemmas of §2.7 (standard arguments; our notes [GL] wrote them out); the
  results of [D], [E], [F], [G5] used here, with everything credited there (Yu, Lopez, DotCSV, elcontemplador, Land,
  Beltran, Komjáth, Seijo, Wang, Rinot, Eskew–Hayut, Ben-David–Magidor, Shelah, Jensen); DotCSV's rrzjvv, cited only
  in Remark 9.5; standard forcing facts (Fodor, nice names, strategic closure).

## 14. How to check, and scope

**What to check first.**
- Lemma 5.1(c) and the Fact in Theorem 5.3 (antichains of the low part have size ≤ ℵ_{b+1}, so the sup of their
  tops stays below ω_{i+1} for i ∈ I_b); the ladder rule at limits (name-valued points, coherence by (†)); clause (e)
  (a case-2 member lies in G).
- Theorem 6.7's absorption of ℵ_{s_0+1} + ℵ_l and the copy map; Lemma 6.8's (D1) count at the full blocks.
- Lemma 7.4 (A ∈ M′^{(n+1)}; this needs m − 1 ∈ J); Lemma 7.6(C) (ρ(y_ξ, z) < ω_{m+1} at the top of the chain);
  the star in Theorem 7.8 (the ι-route recurrence; the domain step; the top value θ* outside every task).
- Lemma 7.14A's limit step (σ(κ_ι) and the count at ρ = κ_{ι′+1}).
- Proposition 8.6(b): the coding defence is a legitimate assignment and kills exactly the H^π-pairs.
- Smallest cases: η = ℵ_ω with j_0 = 1 (then J* = [2, ω)); φ_0 for §6.2; φ_{ω1} for §6.3.

**Scope.**
- **ZFC + GCH:** Lemmas 2.7–2.8 (ZFC), 3.1–3.2, 5.1–5.2, Theorem 5.3 (over any ground with a level iteration), Lemmas 7.3,
  7.14A–B, Theorem 7.14, Lemma 8.0, Propositions 8.1, 8.2(a), Theorem 7.11.
- **Over L⁻ (from Con(ZFC)), modulo (L) and the working notes cited in the labels:** §§3–4, 6, Theorem 7.8 in W_η,
  Corollaries 7.9, 7.16, 7.20, Propositions 7.10, 7.21 (for 𝔻4^R), Corollary 8.9(d), Theorem 9.2 (conditional on
  (RL)), Remark 9.2′ (conditional on LH^0).
- **At ℵ_ω in [F]'s model L[K]:** Theorem 8.3, Proposition 8.6 (the defence in its part (b) also transfers to the π-rows of 𝔻4, §8.4; that transfer is an observation not separately refereed),
  Lemma 8.5, Corollary 7.13 (at ℵ_δ and in 𝔻4 by Corollary 7.19).
- **Over L by set forcing:** Corollaries 9.3–9.4 (their last clauses conditional on (RL) below φ_0, φ_ω, φ_{ω1}).
- No Lean formalisation. No human check. **Nothing here settles #1175.**

**Source map** (working note → README):

| working note | README |
|---|---|
| [T] §2 (Lemmas 2.1, 2.4, Def 2.3), §3 | §3, Corollary 4.12 |
| [ELC] §§1–9 | §4 |
| [T] §4 (4.0–4.4), §5 | §5, §6.1, Theorem 9.2, Corollary 9.3 |
| [T] §§9–10, 12 | §5 (single-level pointer), §§6.2, 6.4, Corollary 9.4 |
| [COF] §§12–14 | §§6.2–6.3 |
| [FR] F.0–F.8 | §§7.1, 7.3 |
| [GS] 1.1, 8.7, 8.8, 8.8′, 8.11, 8.13–8.15, 8.17 | Theorem 7.11, §7.2, Lemma 7.3, §8.2, §8.4, Lemma 7.12, Corollary 7.13 |
| [FR2] A, B, D | Theorem 7.11, §§7.4–7.5, Remark 9.2′ |
| [COF] §15 | §7.6 (Lemma 7.17, Theorem 7.18, Corollaries 7.19–7.20), Corollary 7.13, Remark 8.10 |
| [FR2] §§F–G | Propositions 7.21–7.22 |
| [OP] P1–P3, F1–F3, Q4 | §§8.1, 8.3, 8.4 |
| [T] §14 | §8.5 |
| [GL] 1.1, 5.1–5.2, 6.1, §3.1 | Lemma 9.0; Lemmas 2.7–2.8; Lemma 3.4; the scheduling profiles of §3.3 |
| [COF] §2 | the builder at uncountable cofinality (§3.3), Corollary 4.11.1(b), Theorem 7.11 |

## 15. References

- [Bu99] Some of Paul's favorite problems, booklet circulated at the conference "Paul Erdős and his mathematics",
  Budapest, July 1999, item 7.92.
- [D] Our second follow-up: "Erdős Problem #1175, partial results (second follow-up to uepndq): the
  singular-successor case at κ = ℵ1, reductions and obstructions", EPAD submission zkbsha,
  https://github.com/NachoSEO/erdos-results/tree/main/p1175d.
- [E] Our third follow-up: "Erdős Problem #1175, partial results (third follow-up to uepndq): reflection for
  Prikry-type forcings, the column spectrum, a first step in L, and obstructions to hosts at κ = ℵ1", EPAD submission
  92uv72, https://github.com/NachoSEO/erdos-results/tree/main/p1175e.
- [F] Our fourth follow-up: "Erdős Problem #1175, fourth follow-up: the consistency of ¬(K) — chromatic numbers of
  small-agreement graphs at ℵ_ω under GCH", EPAD submission dzzqeq,
  https://github.com/NachoSEO/erdos-results/tree/main/p1175f.
- [G5] Our fifth follow-up: "Erdős Problem #1175, fifth follow-up: a conditional route from the row game to a killer
  of η⁺, and a one-way reduction of the reply layer to a label game", EPAD submission rk3s8y,
  https://github.com/NachoSEO/erdos-results/tree/main/p1175g.
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research draft,
  31 Dec 2026, github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd.
- [LIT-CF] S. D. Friedman, Fine Structure and Class Forcing, de Gruyter, 2000.
- [LHR17] C. Lambie-Hanson, A. Rinot, Reflection on the coloring and chromatic numbers, arXiv:1708.06929;
  Combinatorica 39 (2019), 165–214.
- [To87] S. Todorcevic, Partitioning pairs of countable ordinals, Acta Math. 159 (1987), 261–294.
- [To11] S. Todorcevic, Combinatorial dichotomies in set theory, Bull. Symbolic Logic 17 (2011), 1–72; §8 (Thms 8.1,
  8.2, Problems 8.17, 8.20, Cor 8.19).
- [Ko92] P. Komjáth, The chromatic number of some uncountable graphs, in: Sets, Graphs and Numbers, Colloq. Math.
  Soc. J. Bolyai 60 (1992), 439–444; Thm 4.
- [EH66] P. Erdős, A. Hajnal, On chromatic number of graphs and set-systems, Acta Math. Acad. Sci. Hungar. 17
  (1966), 61–99 (statements read via [To11, §8]; we did not read the original).
- DotCSV, EPAD submission rrzjvv (18 Dec 2026; site verdict PARTIAL), cited in Remark 9.5 only.
- Our earlier work: EPAD uepndq (DOI 10.5281/zenodo.25843110; github.com/NachoSEO/erdos-1175-shift-graphs).
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`.
- Working notes [T], [GL], [ELC], [COF], [GS], [FR], [FR2], [OP], [U], MAP.md: Claude agents, 1 Jan 2027, with
  their internal referee records; shipped in [`notes/`](notes/) (snapshot 16:33 CET; see [`notes/README.md`](notes/README.md)).
  Their labels are as of the snapshot; where they differ from this README, the README supersedes them.

## 16. License

- **Text** (this README): MIT License, Copyright (c) 2026 Nacho Mascort. See [`LICENSE`](LICENSE).
- **Code:** there is no code in this package.
- **Formal Conjectures excerpt** (the quoted `erdos_1175` statement): Copyright 2026 The Formal Conjectures Authors,
  Apache License 2.0.
