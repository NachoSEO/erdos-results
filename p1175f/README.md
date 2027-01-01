# Erdős Problem #1175, fourth follow-up: the consistency of ¬(K) — chromatic numbers of small-agreement graphs at ℵ_ω under GCH

**Author:** Nacho Mascort (with Claude, Anthropic).

**Claim: partial. This does NOT settle #1175.** It answers one side of question (K) of our second follow-up
[D, §8]: (K) at ℵ_ω is not a theorem of ZFC + GCH. The open case of #1175 at κ = ℵ1 (η⁺ for η a singular strong
limit, for example ℵ_{ω+1} under GCH) is not decided here, and (K) in L is still open. In the same model,
χ(N_{ℵ_ω}) = ℵ_{ω+1} (Theorem D, §9), so Row wins the label layer of the row game 𝔊_{ℵ_ω} there; the reply layer
is open.

This note follows our submission uepndq (shift graphs; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110)) and its follow-ups
[[D]](https://github.com/NachoSEO/erdos-results/tree/main/p1175d) (EPAD zkbsha, the second follow-up: the
singular-successor case at κ = ℵ1, reductions and obstructions) and
[[E]](https://github.com/NachoSEO/erdos-results/tree/main/p1175e) (EPAD 92uv72, the third follow-up). Results of [D]
and [E] are cited by number, for example [D, Thm 8.6].

Every result is labelled **PROVED**, **PROVED modulo X** (X a cited theorem, stated with its hypotheses in §3) or
**SKETCH**. "Refereed" means checked by at least one blind AI referee; §13 lists them. The main chain contains no
SKETCH. **No human has checked any of this.**

## 1. Summary

### 1.1 The main theorems

**Theorem 1.1 (Con ¬(K)). PROVED modulo LIT-ρ and LIT-LHR (§3); refereed.** There is a forcing extension L[K] of L
with the same cardinals and cofinalities as L, satisfying GCH, in which
- **χ(A(ℵ_ω, ω_{m+2})) > ℵ_m for every m ≥ 1.**

Hence, in L[K]:
- sup_{ν<ℵ_ω} χ(A(ℵ_ω, ν)) = ℵ_ω, so question (K) has a negative answer at ℵ_ω;
- χ(N_{ℵ_ω}) ≥ ℵ_ω.

In particular, **Con(ZFC) ⇒ Con(ZFC + GCH + sup_{ν<ℵ_ω} χ(A(ℵ_ω, ν)) = ℵ_ω).**

Here A(μ, ν) is the graph on all functions μ → ω in which f ~ g iff f ≠ g and f, g agree on fewer than ν points, and
N_η = ⋃_{ν<η} A(η, ν) (§2). Under GCH, χ(A(ℵ_ω, ω_{m+2})) ≤ 2^{ℵ_{m+2}} = ℵ_{m+3} [D, Lemma 8.5(a)]. So every value
lies below ℵ_ω and the supremum is exactly ℵ_ω. By monotonicity in ν [D, Lemma 8.5(b)], also
χ(A(ℵ_ω, ν)) > ℵ_m for every ν ∈ [ω_{m+2}, ℵ_ω).

**The model.** K is generic over L for the full-support product Q = ∏_{i≥1} Q_i, where Q_i adds a ⊑-coherent
C-sequence C⃗^{(i)} on ω_{i+1} by initial segments (§6). The lower bounds are proved in a further extension L[K][G],
where G is generic over L[K] for the forcing P that adds a □_{ℵ_ω}-sequence by initial segments (§5). They come down
to L[K] because P adds no new sequences of length ≤ ℵ_ω (Transfer Lemma 5.2).

**Theorem D (Theorem 9.7; the label layer). PROVED modulo LIT-ρ and LIT-LHR; refereed once (agent referee).** In the
same model L[K],
- **χ(N_{ℵ_ω}) = ℵ_{ω+1}.**

This is strictly more than the second consequence of Theorem 1.1. Under GCH every χ(A(ℵ_ω, ν)) with ν < ℵ_ω is
< ℵ_ω, yet their union N_{ℵ_ω} has the largest possible chromatic number, 2^{ℵ_ω} = ℵ_{ω+1}. With [E, Cor 8.3]
(under CI_η and GCH, Opponent wins the row game with labels alone iff χ(N_η) ≤ η), **Row wins the label layer of
𝔊_{ℵ_ω} in L[K]** (Corollary 9.8). The reply layer (Q19) stays open, and nothing about #1175 is settled. (Theorem D
is our name for Theorem 9.7; it is unrelated to [Ri14, Theorem D], which is used in §10.)

### 1.2 Why it matters for #1175

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement, tagged `research open`:

```lean
theorem erdos_1175 :
    ∀ (κ : Cardinal), ℵ₀ < κ →
      ∃ (μ : Cardinal),
        ∀ (V : Type*) (G : SimpleGraph V), G.chromaticCardinal = μ →
          ∃ (H : G.Subgraph), H.coe.CliqueFree 3 ∧ H.coe.chromaticCardinal = κ
```

In words (Erdős–Hajnal, [Bu99, item 7.92]): for every uncountable κ, is there μ such that every graph of chromatic
number μ has a triangle-free (not necessarily induced) subgraph of chromatic number κ? Such μ is a *witness* for κ.

- At κ = ℵ1 the open case is η⁺ for η a singular strong limit, for example ℵ_{ω+1} under GCH ([D, §9], [E, §9]).
- The natural way to refute "ℵ_{ω+1} is a witness" in an L-like model is the lower-bound mechanism of elcontemplador's
  model M [Elc26]: a matched pair of countable-valued rows with small agreement, equal labels and equal replies on
  the agreement set. In [D, §7.4] we formalised it at width η as the row game 𝔊_η and the matrix property (M_η). The
  link from a winning strategy to an actual killer of η⁺ is a SKETCH there.
- **The block.** By [D, Thm 8.6], if (K) holds at η (a singular strong limit of countable cofinality), then Opponent
  wins 𝔊_η with labels alone and (M_η) fails for every family of rows. (K) holds at ℵ_ω in the Eskew–Hayut model
  (GCH, from a huge cardinal), in the Ben-David–Magidor model (granted a property quoted from [Sh:347]), and at
  limits of ω measurables [D, Cor 8.7.1, Cor 8.8.1]. In those models the mechanism cannot reach ℵ_{ω+1}. Before
  this note, (K) could have been a theorem of ZFC + GCH; then the mechanism could never reach ℵ_{ω+1} in any GCH
  model.
- **What Theorem 1.1 does.** It shows that the block is not a consequence of ZFC + GCH: in L[K] it is absent at
  ℵ_ω. With [D, Cor 8.8.1(a)], (K) at ℵ_ω is independent of ZFC + GCH, relative to a huge cardinal (Corollary 8.2).
- **What Theorem D does.** It removes the next block, on the label side. Under GCH every χ(A(ℵ_ω, ν)) with
  ν < ℵ_ω is < ℵ_ω, and before Theorem D it could have been a theorem of ZFC + GCH (as far as we knew) that then
  χ(N_{ℵ_ω}) ≤ ℵ_ω; by [E, Cor 8.3], Opponent would then win 𝔊_{ℵ_ω} with labels alone in every GCH model with
  □_{ℵ_ω}. In L[K], χ(N_{ℵ_ω}) = ℵ_{ω+1}, so labels alone do not win for Opponent there (Corollary 9.8).

### 1.3 What it does not do

- **It does not solve #1175.** No killer of ℵ_{ω+1} is built and no cardinal is shown to be, or not to be, a
  witness.
- **The label layer is settled only in L[K].** By [E, Cor 8.3], under CI_η (which follows from □_η, [E, Lemma 8.2])
  and GCH, Opponent wins 𝔊_η with labels alone iff χ(N_η) ≤ η. Theorem 1.1 alone gives only χ(N_{ℵ_ω}) ≥ ℵ_ω;
  Theorem D gives χ(N_{ℵ_ω}) = ℵ_{ω+1} in L[K], so Row wins the label layer there (Corollary 9.8). Whether
  χ(N_{ℵ_ω}) > ℵ_ω in L is open (Q18).
- **The reply layer** ([D, (Q3)]) is not touched, in L[K] or elsewhere (Q19). Winning the label layer is not winning
  𝔊_{ℵ_ω}, and even a win of the whole game would give a killer of ℵ_{ω+1} only through the link of [D, §7.4], which
  is a SKETCH.
- **(K) in L is open.** Q adds new subsets of ω_2, so the Transfer Lemma does not bring ¬(K) down from L[K] to L.
  What would be needed in L is the capturing principle SCP_m⁺ (Remark 8.3, (Q17)).
- L[K] is not elcontemplador's model M. Whether the construction of [Elc26] can be run over L[K] instead of L was not
  studied.
- (K) and 𝔊_η concern cofinality ω. Nothing here is about singular cardinals of uncountable cofinality (Q20).

### 1.4 How the proof goes

1. **Theorem B (§4).** A □_{ℵ_ω}-sequence gives Todorcevic's ρ: [ℵ_{ω+1}]² → ℵ_ω and trees T_i = (ℵ_{ω+1}, <_i),
   with ξ <_i β iff ρ(ξ, β) < ω_i, whose heights are < ω_{i+1}. Suppose a graph H on ℵ_{ω+1} satisfies (A), a tree
   form of "countably chromatic initial segments". Then the vertices of H get rows in ω^{ℵ_ω} whose agreement on an
   edge with ρ < ω_i has size ≤ ℵ_i. So H → A(ℵ_ω, ω_{i₀+1}) if every edge has ρ < ω_{i₀}.
2. **Aligned pullbacks (§7).** Let G^{(i)} be graphs on ω_{i+1} with countably chromatic initial segments. The graph
   H^{(m)}, in which u < v are adjacent iff ω_m ≤ ρ(u, v) < ω_{m+1} and {ht_i(u), ht_i(v)} ∈ G^{(i)} for all i > m,
   satisfies (A), so it maps into A(ℵ_ω, ω_{m+2}).
3. **Genericity (§5, §6).** The □-sequence is generic, so heights can be raised at will (Lemma 5.5) and computed
   exactly at limits (Lemma 5.6). The G^{(i)} are Lambie-Hanson–Rinot graphs of generic ⊑-coherent C-sequences. They
   satisfy a simultaneous capturing principle SCP_m⁺ at internally approachable models of size ℵ_m (Theorem 6.4).
4. **Theorem R_m (§7).** Cone stability and a fusion of length ω_m inside such a model build a top α whose height
   vector agrees on I_m with the characteristic function of the model, and which is joined to a vertex of every
   colour that α could receive. So H^{(m)} has no ℵ_m-colouring in L[K][G].
5. **Transfer (§5, §8).** P adds no ℵ_ω-sequences, so A(ℵ_ω, ω_{m+2}) is the same graph in L[K] and L[K][G]. An
   ℵ_m-colouring of it in L[K] would pull back to H^{(m)}.
6. **Theorem D (§9).** The graph H^{(ω)}, in which u < v are adjacent iff {ht_i(u), ht_i(v)} ∈ G^{(i)} for every
   i ≥ lev(u, v), satisfies (A), so Theorem B maps it into N_{ℵ_ω}. To beat ℵ_ω colours, the colours are split into
   levels (level n: the colours < ω_n). Each level n is stabilised along T_{n+1}, all levels first, on an
   ω-staircase whose limit lies in every stable cone. Then one top α is built on a ladder of order type ℵ_ω. Its
   n-th block of ω_{n+1} steps captures the level-n colours, with edges of level ≥ n + 1. A diagonal capturing
   principle SCP_ω in L[K] makes ht_i(α) = χ(i) of cofinality ω_i for every i, and supplies the LHR-adjacency at
   every coordinate i > n. Whatever colour α gets lies in some level n, and was captured in block n.

**Theorem C (ours, earlier; PROVED modulo LIT-ρ; refereed; not reproduced).** The same scheme with countable models
and non-reflecting ladder graphs was carried out first, in our working notes. It gives a cardinal- and
GCH-preserving extension of L, different from L[K], in which χ(A(ℵ_ω, ω_2)) > ℵ0. This is our own earlier result,
not prior literature. It was refereed (R6 in §13), but it is not reproduced here, and nothing in this note uses it.

### 1.5 The companion result in L

**Theorem 10.2 (Theorem W). PROVED modulo LIT-D, LIT-LHR and (Sh) (§3, §10.1); refereed twice.** In L,
ℵ_m ≤ χ(A(ω_k, ω_m)) ≤ ℵ_{m+1} for all k ≥ m ≥ 1. With the Eskew–Hayut model, ZFC + GCH does not decide
χ(A(ω_{m+1}, ω_m)) for m ≥ 2, relative to a huge cardinal (Remark 10.3). This is the regular-width form of ¬(K) in L.
It gives no lower bound at the singular width ℵ_ω.

### 1.6 Results and labels

| Result | Label |
|---|---|
| Lemma 4.1 (ρ-trees), Theorem 4.2 (Theorem B) | PROVED modulo LIT-ρ; refereed |
| Remark 4.3 (why the □-sequence is made generic) | PROVED modulo LIT-ρ; refereed; a false, unused "freezing" sentence deleted (R11) |
| Lemma 5.1 (the forcing P), Lemma 5.2 (Transfer) | PROVED; standard; refereed |
| Lemmas 5.3–5.6 (blocks, ω-limits, attach and raise, continuous limits) | PROVED modulo LIT-ρ (5.3: PROVED); refereed; 5.5 needs no (H□) (R11) |
| Lemmas 6.1–6.2 (the forcing Q preserves cardinals, cofinalities, GCH, (H□)) | PROVED; refereed |
| Lemma 6.3 (LHR graphs have countably chromatic initial segments) | PROVED modulo LIT-LHR; refereed |
| Theorem 6.4 (SCP_m⁺ holds in L[K]) | PROVED; refereed; three referee fixes applied |
| Lemma 7.1 (cone stability with ℵ_m colours) | PROVED modulo LIT-ρ; refereed |
| Theorem 7.2 (R_m) | PROVED modulo LIT-ρ and LIT-LHR; refereed |
| Theorem 1.1, Corollary 8.2(a) | PROVED modulo LIT-ρ and LIT-LHR; refereed |
| Corollary 8.2(b) (independence of (K)) | PROVED modulo [EsHa24] as used in [D]; immediate |
| Lemma 9.1 (H^{(ω)} satisfies (A)) | PROVED modulo LIT-ρ and LIT-LHR; refereed twice (R12, R13) |
| Lemma 9.2 (SCP_ω, diagonal capture in L[K]) | PROVED; refereed twice (R12, R13) |
| Lemmas 9.3–9.5 (level-n cone stability, staircase, diagonal ladder), Theorem 9.6 (χ(H^{(ω)}) > ℵ_ω) | PROVED modulo LIT-ρ; refereed twice (R12, R13) |
| Theorem 9.7 (Theorem D: χ(N_{ℵ_ω}) = ℵ_{ω+1} in L[K]) | PROVED modulo LIT-ρ and LIT-LHR; refereed twice (agent referees R12, R13) |
| Corollary 9.8 (Row wins the label layer in L[K]) | PROVED modulo LIT-ρ, LIT-LHR and [E, Lemma 8.2, Cor 8.3]; refereed twice (R12, R13) |
| Theorem C (§1.4; an earlier model, not reproduced) | PROVED modulo LIT-ρ; refereed; not reproduced |
| Lemma 10.1 (Lemma T^□), Theorem 10.2 (Theorem W) | PROVED modulo LIT-D, LIT-LHR, (Sh); refereed twice |
| Remark 10.3 (independence at regular widths) | PROVED modulo the inputs of 10.2 and [EsHa24] |

## 2. Definitions and notation

**Graphs.** Graphs are simple. χ(H) is the chromatic number, H↾X is the induced subgraph on X, and a homomorphism
Φ: H → G maps edges to edges, so χ(H) ≤ χ(G). For f, g: μ → ω, agree(f, g) = {x < μ : f(x) = g(x)}.
- **A(μ, ν)**, for cardinals ν ≤ μ, is the graph on ω^μ with f ~ g iff f ≠ g and |agree(f, g)| < ν. EH(μ, ω) is
  A(μ, μ). For η singular, **N_η** = ⋃_{ν<η} A(η, ν) = EH(η, ω).
- From [D, Lemma 8.5]: (a) χ(A(μ, ν)) ≤ 2^ν for infinite ν ≤ μ; (b) χ(A(μ, ν)) is non-decreasing in ν, and
  χ(A(μ′, ν)) ≤ χ(EH(μ, ω)) for ν ≤ μ ≤ μ′.
- **(K) at η**, for η a singular strong limit of countable cofinality: sup_{ν<η} χ(A(η, ν)) < η. By [D, Thm 8.6] it
  is equivalent to χ(N_η) < η. Under GCH, ℵ_ω is such an η, and ¬(K) at ℵ_ω says that χ(A(ℵ_ω, ν)) is unbounded
  below ℵ_ω.

**Ordinals and C-sequences.**
- tp and otp denote order type. For a set C of ordinals, acc(C) = {β ∈ C : sup(C ∩ β) = β > 0}. We put
  min ∅ = sup ∅ = 0.
- A *C-sequence up to γ* is ⟨C_α : α ≤ γ⟩ with C_0 = ∅, C_{α+1} = {α}, and C_α a club subset of α for limit α; the
  same for sequences of length κ. It is **⊑-coherent** if C_ᾱ = C_α ∩ ᾱ whenever ᾱ ∈ acc(C_α). (For a club C_α ⊆ α,
  acc(C_α) is the set of all its accumulation points below α.)
- A **□_κ-sequence** (κ an infinite cardinal) is a ⊑-coherent C-sequence ⟨C_α : α < κ⁺⟩ with otp(C_α) ≤ κ for all α;
  □_κ says that one exists. **(H□)** is the statement "□_{ω_n} for every n ≥ 1". V = L implies GCH and □_κ for every
  infinite κ [Je72].
- **LHR graphs** [LHR17]. For a C-sequence C⃗ on a regular κ and β < κ, put
  N^{LHR}_β = {α ∈ C_β : min C_α > sup(C_β ∩ α) ≥ min C_β}.
  G(C⃗) is the graph on κ in which α < β are adjacent iff α ∈ N^{LHR}_β. So N^{LHR}_β is the set of lower neighbours
  of β, and N^{LHR}_β ⊆ C_β ∖ {min C_β}. (LHR write N_β; the superscript avoids a clash with the graph N_η. LHR
  define G(C⃗) on a set G ⊆ κ; here G = κ.)

**Walks on ordinals** [To87, §2]. Let C⃗ be a □_{ℵ_ω}-sequence, or an initial segment ⟨C_α : α ≤ γ⟩ of one (see
Remark 5.1′).
- For α < β, η_{αβ} is the largest accumulation point of C_β ∩ (α + 1) if there is one, and 0 otherwise. The set
  C_β ∩ [η_{αβ}, α) is finite (an infinite subset would have an accumulation point in (η_{αβ}, α]).
- ρ(α, α) = 0, and for α < β, by recursion on β,
  **ρ(α, β) = max({tp(C_β ∩ α), ρ(α, min(C_β ∖ α))} ∪ {ρ(ξ, α) : ξ ∈ C_β ∩ [η_{αβ}, α)}).**
  Here α ≤ min(C_β ∖ α) < β. So ρ(α, β) depends only on ⟨C_γ : γ ≤ β⟩.
- ρ̄(α, β) = 2^{ρ(α,β)} · (2 · tp{ξ ≤ α : ρ(ξ, β) ≤ ρ(α, β)} + 1), in ordinal arithmetic. So ρ̄ ≥ 1.
- For i ≥ 1: ξ <_i β iff ξ < β and ρ(ξ, β) < ω_i; ≤_i means "= or <_i". pred_i(β) = {ξ : ξ <_i β} and
  ht_i(β) = otp(pred_i(β)).
- The **height vector** of v is h_v = ⟨ht_i(v) : i ≥ 1⟩. For u < v, **lev(u, v)** is the least i ≥ 1 with
  ρ(u, v) < ω_i.
- For a graph H on ℵ_{ω+1} and i ≥ 1: H_i is the set of edges {u, v} of H with ρ(u, v) < ω_i, and
  L^i_ζ = {v : ht_i(v) < ζ}.
- For m ≥ 0, I_m = {i < ω : i > m}; so I_0 = {i : i ≥ 1}. For f, t ∈ ∏_{i∈I_m} ω_{i+1}, t ≥ f means t(i) ≥ f(i)
  for every i ∈ I_m.

**Models.**
- θ is a fixed regular cardinal, large enough that P, Q and H(ℵ_{ω+2}) lie in H(θ) and the forcing relations of P
  and Q are definable there. For M ≺ H(θ) and i ≥ 1, **χ_M(i) = sup(M ∩ ω_{i+1})**.
- M is **internally approachable of length ω_m** if M = ⋃_{ξ<ω_m} M_ξ for a ⊆-increasing sequence, continuous at
  limits, with |M_ξ| ≤ ℵ_m and ⟨M_η : η ≤ ξ⟩ ∈ M for every ξ < ω_m. This is weaker than the usual notion, which asks
  |M_ξ| < |M|. Here the pieces have size ℵ_m, as a referee noted, and only this weak form is used.
- Given C-sequences C⃗^{(i)} on ω_{i+1} (i ≥ 1), with N^{LHR,i}_β the sets N^{LHR}_β of C⃗^{(i)}, a set
  A ⊆ ∏_{i∈I_m} ω_{i+1} (m ≥ 0) is **large-min-C cofinal** (on I_m) if for every f ∈ ∏_{i∈I_m} ω_{i+1} some t ∈ A
  has t ≥ f and min C^{(i)}_{t(i)} > f(i) for every i ∈ I_m.
- **SCP_m** (simultaneous capturing at cofinality ω_m; m ≥ 1). For every x ∈ H(θ) and g ∈ ∏_{i∈I_m} ω_{i+1} there is
  M′ ≺ H(θ) of size ℵ_m, internally approachable of length ω_m, with ω_m ⊆ M′ and x, g ∈ M′, such that for every
  i ∈ I_m, cf χ_{M′}(i) = ω_m and min C^{(i)}_{χ_{M′}(i)} > g(i), and every large-min-C cofinal A ∈ M′ contains some
  t ∈ M′ with t(i) ∈ N^{LHR,i}_{χ_{M′}(i)} for all i ∈ I_m at once.
- **SCP_m⁺** (m ≥ 1) is the conjunction of the following: for every x ∈ H(θ) and g ∈ ∏_{i∈I_m} ω_{i+1} there are
  M′ ≺ H(θ) and a sequence ⟨t_ζ : 1 ≤ ζ < ω_m⟩ such that, writing χ(i) = χ_{M′}(i),
  - (a) |M′| = ℵ_m, ω_m ⊆ M′, x, g ∈ M′, and M′ is internally approachable of length ω_m;
  - (b) for every i ∈ I_m: cf χ(i) = ω_m and min C^{(i)}_{χ(i)} > g(i);
  - (c) t_ζ ∈ M′ ∩ ∏_{i∈I_m} ω_{i+1}; ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′ for every λ < ω_m; and t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for
    every ζ ≥ 1 and every i ∈ I_m;
  - (d) every large-min-C cofinal A ∈ M′ contains t_ζ for some ζ ≥ 1.

  So the captured points come from one sequence whose initial segments lie in M′, and SCP_m⁺ implies SCP_m (take
  t = t_ζ from (d)). Theorem 6.4 proves SCP_m⁺ in L[K]; Remark 8.3 and (Q17) ask for it in L.

**Forcing conventions.** A forcing is λ-strategically closed if player II has a winning strategy in the game of
length λ in which the players build a descending sequence of conditions, II playing at even stages (limits count as
even). Then it adds no new sequences of ordinals of length < λ. A full-support product of λ-strategically closed
forcings is λ-strategically closed (play coordinatewise). We use the product lemma, preservation of cofinalities ≥ λ
by λ-c.c. forcings, nice-name counting, and the standard facts on (M, R)-generic conditions: if M ≺ H(θ), R ∈ M and
q is (M, R)-generic, then q forces M[Ġ] ≺ H(θ)[Ġ] and M[Ġ] ∩ H(θ)^V = M.

## 3. Cited inputs

**LIT-ρ** [To87, §2, (2.3)–(2.5)].
- *Hypothesis.* ⟨C_α : α < κ⁺⟩ is a □_κ-sequence, κ an infinite cardinal (here κ = ℵ_ω), with C_{α+1} = {α}, and ρ,
  ρ̄ are as in §2.
- *Conclusion.* For α < β < γ < κ⁺:
  - (a) |{ξ < α : ρ(ξ, α) ≤ ν}| ≤ |ν| + ℵ0 for every ν < κ;
  - (b) ρ(α, γ) ≤ max(ρ(α, β), ρ(β, γ));
  - (c) ρ(α, β) ≤ max(ρ(α, γ), ρ(β, γ));
  - (2.4) ρ̄ also satisfies (a)–(c), and ρ̄(·, β) is injective on β;
  - (2.5) if ξ < α < β and ρ̄(ξ, α) > ρ̄(α, β), then ρ̄(ξ, α) = ρ̄(ξ, β). (This follows from (b) and (c) for ρ̄.)
- *Where read.* §2 of [To87] was read in an OCR copy. The final referee (R10, §13) checked (2.3)–(2.5) there. The OCR
  prints ρ̄ with ρ(ξ, α) inside the order type. The two versions agree: with ν = ρ(α, β), (b) and (c) give
  {ξ ≤ α : ρ(ξ, α) ≤ ν} = {ξ ≤ α : ρ(ξ, β) ≤ ν} (R11). R10 verified (a)–(c) and injectivity directly for the version
  of ρ̄ in §2; R11, who could not read [To87], checked them and (2.5) from (a)–(c), not against the source.
- *Where the hypothesis is verified.* In L[K][G] the generic sequence is a □_{ℵ_ω}-sequence (Lemma 5.1(b)). For
  computations inside a condition of P, see Remark 5.1′. LIT-ρ is used in Lemma 4.1, Theorem 4.2, Lemmas 5.4–5.6,
  Lemma 7.1, Theorem 7.2 and §9.

**LIT-LHR** [LHR17, Lemma 2.11(1)], in the form used here.
- *Hypotheses.* κ is regular uncountable, χ < κ is an infinite regular cardinal (here χ = ω),
  C⃗ = ⟨C_α : α < κ⟩ is a C-sequence over κ, and G ⊆ κ is cofinal, with
  - (ℵ) C_α ∩ G = ∅ for α ∉ G;
  - (ℶ) for α ∈ G and ᾱ ∈ acc(C_α) of cofinality ω: ᾱ ∈ G and C_ᾱ = C_α ∩ ᾱ.
- *Conclusion.* For ε ≤ δ < κ, every suitable colouring of G(C⃗)↾ε extends to a suitable colouring of G(C⃗)↾δ
  with χ colours. Here a colouring c is *suitable* if it is proper and |c[N^{LHR}_γ]| < χ for every γ < κ (as R11
  read the definition in the source). *Used* with ε = 0 and the empty colouring: for every δ < κ, G(C⃗)↾δ has a
  proper colouring with ω colours. (LHR's parameter x ∈ [χ]^χ is omitted; this is harmless, R11.)
- *Our instance.* G = κ, so (ℵ) is vacuous, and (ℶ) follows from ⊑-coherence.
- *Where read.* The arXiv e-print source of 1708.06929 (title and authors checked against the abstract page), by the
  first referee of Theorem W (W1) and by R11. R11 confirmed the numbering (Results 2.1–2.2, Definitions 2.3–2.4,
  Remarks 2.5–2.6, Definitions 2.7–2.8, Lemmas 2.9–2.11), the hypotheses and the definition of N_β. R10's record
  says it read the e-print source, but the fetches it lists are the abstract page and the PDF (§13).
- *Where the hypothesis is verified.* Lemma 6.3 (⊑-coherence of the generic C⃗^{(i)}; used again in Lemma 9.1)
  and Lemma 10.1(1) (Claim B).

**Inputs used only in §10** (Theorem W): LIT-D (Rinot's sd^{reg(λ)}_λ, [Ri14, Theorem D]), (Sh) (Shelah's graphs in
L), [E, Lemmas 6.5–6.6], and the graph theorem of [EsHa24]. They are stated in §10.1.

**Standard facts** (not re-proved): those listed under *Forcing conventions* in §2, and Jensen's □ in L [Je72].

## 4. Theorem B: rows from ρ-trees

**Lemma 4.1 (ρ-trees). PROVED modulo LIT-ρ; refereed (R1).** Let C⃗ be a □_{ℵ_ω}-sequence and i ≥ 1.
- (i) <_i is a tree order, |pred_i(β)| ≤ ℵ_i, ht_i(β) < ω_{i+1}, and <_i ⊆ <_{i+1}.
- (ii) If u <_i v, then pred_i(u) = pred_i(v) ∩ u. So ht_i(u) < ht_i(v), and u is the element of pred_i(v) at
  position ht_i(u).
- (iii) e^i_v, defined by e^i_v(ξ) = ρ̄(ξ, v) for ξ ∈ pred_i(v) and e^i_v(v) = 0, is an injection of
  pred_i(v) ∪ {v} into ω_i.

*Proof.*
- (i) Transitivity is (b). For ξ < ξ′ in pred_i(β), (c) gives ρ(ξ, ξ′) ≤ max(ρ(ξ, β), ρ(ξ′, β)) < ω_i, so pred_i(β)
  is a chain. pred_i(β) = ⋃_{ν<ω_i} {ξ < β : ρ(ξ, β) ≤ ν} is a union of ℵ_i sets of size ≤ ℵ_{i−1} by (a). The last
  claim is clear.
- (ii) Let ξ < u. If ρ(ξ, u) < ω_i, then ρ(ξ, v) < ω_i by (b). If ρ(ξ, v) < ω_i, then ρ(ξ, u) < ω_i by (c), since
  ρ(u, v) < ω_i. So pred_i(u) = pred_i(v) ∩ u, an initial segment of pred_i(v) that stops just below u ∈ pred_i(v).
- (iii) Injectivity on pred_i(v) is (2.4), and e^i_v(v) = 0 < 1 ≤ ρ̄. If ρ(ξ, v) < ω_i, then 2^{ρ(ξ,v)} < ω_i (ω_i is
  closed under ordinal exponentiation), and the order-type factor is < ω_i by (a). So ρ̄(ξ, v) < ω_i. ∎

**Hypothesis (A)** on a graph H on ℵ_{ω+1}: for every i ≥ 1 and every ζ < ω_{i+1}, the graph H_i↾L^i_ζ is countably
chromatic. (Recall that H_i is the set of edges with ρ < ω_i, and L^i_ζ the set of vertices of i-height < ζ.)

**Theorem 4.2 (Theorem B). PROVED modulo LIT-ρ; refereed (R1, R10).** Assume □_{ℵ_ω}, with ρ as in §2, and let H on
ℵ_{ω+1} satisfy (A). Then there is Φ: ℵ_{ω+1} → ω^{ℵ_ω} such that every edge {u, v} of H has Φ(u) ≠ Φ(v) and
|agree(Φ(u), Φ(v))| ≤ ℵ_{lev(u,v)}. Consequently:
- Φ: H → N_{ℵ_ω}, so χ(N_{ℵ_ω}) ≥ χ(H);
- if every edge of H has ρ < ω_{i₀} (i₀ ≥ 1), then Φ: H → A(ℵ_ω, ω_{i₀+1}).

*Proof.* Fix a partition ℵ_ω = ⊔_{j<ω} P_j with |P_0| = ℵ0 and |P_j| = ℵ_j for j ≥ 1, and identify P_j with ω_j
(P_0 with ω). The row Φ(v) is built block by block; R_j(v) = Φ(v)↾P_j.
- R_0(v) = 0 and R_1(v) = 0.
- Let j ≥ 2. For ζ < ω_j fix, by (A) with i = j − 1, a proper colouring d^j_ζ: L^{j−1}_ζ → ω of H_{j−1}↾L^{j−1}_ζ.
  For ζ ≤ ht_{j−1}(v) let ξ^v_ζ be the ζ-th element of pred_{j−1}(v) ∪ {v}, so ξ^v_{ht_{j−1}(v)} = v. Put:
  - R_j(v)(ζ) = 2·d^j_ζ(v) if ht_{j−1}(v) < ζ < ω_j (then v ∈ L^{j−1}_ζ);
  - R_j(v)(ζ) = 2·R_{j−1}(v)(e^{j−1}_v(ξ^v_ζ)) + 1 if ζ ≤ ht_{j−1}(v). This is defined because
    e^{j−1}_v(ξ^v_ζ) < ω_{j−1}, a coordinate of P_{j−1} (Lemma 4.1(iii)).

Fix an edge {u, v} with u < v. Let i = lev(u, v), and let a_j be the size of agree(R_j(u), R_j(v)).
- For j ≤ i: a_j ≤ |P_j| ≤ ℵ_i.
- For j ≥ i + 1: ρ(u, v) < ω_i ≤ ω_{j−1}, so u <_{j−1} v. By Lemma 4.1(ii), s_u := ht_{j−1}(u) < s_v := ht_{j−1}(v),
  ξ^u_ζ = ξ^v_ζ for ζ ≤ s_u, and ξ^u_{s_u} = u. We check the coordinates ζ < ω_j in three ranges.
  - ζ > s_v. Then u, v ∈ L^{j−1}_ζ and {u, v} ∈ H_{j−1}, so d^j_ζ(u) ≠ d^j_ζ(v). No agreement.
  - s_u < ζ ≤ s_v. R_j(u)(ζ) is even and R_j(v)(ζ) is odd. No agreement.
  - ζ ≤ s_u. Put ξ = ξ^u_ζ = ξ^v_ζ and write e_u, e_v for e^{j−1}_u, e^{j−1}_v.
    - ζ = s_u (ξ = u): one coordinate.
    - ζ < s_u and ρ̄(ξ, u) ≤ ρ̄(u, v): then ξ ∈ Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}. Since ρ̄(u, v) < ω_i
      (Lemma 4.1(iii)), (a) for ρ̄ gives |Inc| ≤ ℵ_i.
    - ζ < s_u and ρ̄(ξ, u) > ρ̄(u, v): then e_u(ξ) = ρ̄(ξ, u) = ρ̄(ξ, v) = e_v(ξ) by (2.5). So R_j(u)(ζ) = R_j(v)(ζ)
      iff y = e_u(ξ) lies in agree(R_{j−1}(u), R_{j−1}(v)). The map ζ ↦ ξ^u_ζ ↦ e_u(ξ^u_ζ) is injective, so there are
      at most a_{j−1} such ζ.
  - Hence a_j ≤ ℵ_i + 1 + a_{j−1}.

By induction on j, a_j ≤ ℵ_i for every j, so |agree(Φ(u), Φ(v))| = Σ_j a_j ≤ ℵ_i. And Φ(u) ≠ Φ(v): take j = i + 1
and any ζ ∈ (s_v, ω_j), where s_v = ht_i(v). ∎

**Remark 4.3 (why the □-sequence is made generic). PROVED modulo LIT-ρ; refereed (R2).** Let H satisfy (A), let every
edge of H have lev ≤ i₀, and let f ∈ ∏_{i≥1} ω_{i+1}. Then H↾V_f is countably chromatic, where
V_f = {v : h_v(i) < f(i) for some i ≥ i₀}.
- *Proof.* Let i(v) be the least i ≥ i₀ with h_v(i) < f(i), and colour v ∈ V_f by (i(v), d^{i(v)}_{f(i(v))}(v)), where
  d^i_ζ properly colours H_i↾L^i_ζ. If an edge has i(u) = i(v) = i, both ends lie in L^i_{f(i)}, and the edge lies in
  H_i because lev ≤ i₀ ≤ i. ∎
- So if χ(H) > ℵ0, the height vectors of H are pointwise cofinal in ∏_{i≥i₀} ω_{i+1}. Nothing in Theorem B
  controls the heights of a given □_{ℵ_ω}-sequence. In §5 the sequence is generic, and heights can be raised at will
  (Lemma 5.5).

## 5. The generic □ and the Transfer Lemma

**Definition 5.0.** The conditions of **P** are the ⊑-coherent C-sequences p = ⟨C_α : α ≤ γ_p⟩ with
γ_p < ℵ_{ω+1} and otp(C_α) ≤ ℵ_ω for all α ≤ γ_p (γ_p need not be a limit). P is ordered by end-extension. For
u < v ≤ γ_p, the values ρ(u, v), the relations <_i below v, ht_i(v) and h_v are computed in p, and they do not change
in extensions.

**Lemma 5.1. PROVED; standard; refereed (R4, R10).**
- (a) P is (ℵ_ω + 1)-strategically closed. So it adds no new sequences of ordinals of length ≤ ℵ_ω.
- (b) If G is P-generic, then ⋃G is a □_{ℵ_ω}-sequence of length ℵ_{ω+1}.
- (c) Under GCH, |P| = ℵ_{ω+1}, and P preserves all cardinals.

*Proof.*
- (a) In the game of length ℵ_ω + 1, player II plays at even and limit stages. At a successor stage with current
  condition r, II extends r by the top γ_r + ω, with C_{γ_r+k+1} = {γ_r + k} and C_{γ_r+ω} = {γ_r + k : k < ω}. At a
  limit stage ξ ≤ ℵ_ω, II puts γ_ξ = sup_{η<ξ} γ_η and C_{γ_ξ} = {γ_η : η < ξ a stage of II}. This set is club in
  γ_ξ of order type ≤ ξ ≤ ℵ_ω. Its accumulation points are the γ_η for limit η < ξ, where
  C_{γ_η} = C_{γ_ξ} ∩ γ_η by II's own earlier moves. So the union plus this ladder is a condition.
- (b) By (a), ℵ_{ω+1} is not collapsed. Every condition has extensions with arbitrarily large tops: by a standard
  induction on δ < ℵ_{ω+1}, there is a ⊑-coherent C-sequence up to δ with all order types ≤ ℵ_ω, and it can be
  shifted above γ_p as in Lemma 5.3(a). Coherence and the bound on order types are checked inside conditions.
- (c) A condition is a sequence of length < ℵ_{ω+1} of sets of size ≤ ℵ_ω, so there are ℵ_{ω+1}^{ℵ_ω} = ℵ_{ω+1} of
  them. So P has the ℵ_{ω+2}-c.c., and cardinals ≤ ℵ_{ω+1} are preserved by (a). ∎

**Remark 5.1′ (ρ inside a condition).** Let p ∈ P. Then p forces that ⋃Ġ is a □_{ℵ_ω}-sequence extending p, and
ρ-values on pairs below γ_p + 1 are computed from p alone. So every instance of LIT-ρ and of Lemma 4.1 that concerns
ordinals ≤ γ_p is a statement about p that is forced by p, and it holds in the ground model. All ρ-computations in §5
and §7 are of this kind.

**Lemma 5.2 (Transfer). PROVED; refereed (R4, R10).** Let R be a forcing that adds no new sequences of ordinals of
length ≤ ℵ_ω, and let G be R-generic over V. Then V and V[G] have the same cardinals ≤ ℵ_{ω+1}, the same set ω^{ℵ_ω},
the same agreement sets, and the same cardinalities of subsets of ℵ_ω. Hence, for ν ≤ ℵ_ω, the graphs A(ℵ_ω, ν) and
N_{ℵ_ω} are literally the same in V and V[G]. Every proper colouring in V remains one in V[G], and
χ^{V[G]}(A(ℵ_ω, ν)) ≤ χ^V(A(ℵ_ω, ν)).

*Proof.* A bijection between a subset of ℵ_ω and a cardinal ≤ ℵ_ω is an ℵ_ω-sequence, so none is added; hence
cardinalities of subsets of ℵ_ω are absolute. A collapse of ℵ_{ω+1} would add a cofinal ℵ_ω-sequence. The rest is
immediate. ∎

So a lower bound on χ(A(ℵ_ω, ν)) in an extension by such a forcing is a lower bound in the ground model.

**Lemma 5.3 (shifted blocks). PROVED; refereed (R4).** Let n ≥ 1, δ < ω_{n+1}, and let ⟨E_ξ : ξ ≤ δ⟩ be a
⊑-coherent C-sequence up to δ with otp(E_ξ) ≤ ω_n for all ξ (one exists in ZFC; see Lemma 5.5). Let ρ_E be ρ
computed from it. Let p ∈ P and w = γ_p, and extend p by C_{w+ξ} = w + E_ξ := {w + ε : ε ∈ E_ξ} for 0 < ξ ≤ δ
(so C_{w+ξ+1} = {w + ξ}). Then:
- (a) the result is a condition q with γ_q = w + δ;
- (b) ρ_E(η, ξ) < ω_n for η < ξ ≤ δ;
- (c) ρ(w + η, w + ξ) = ρ_E(η, ξ) for η < ξ ≤ δ;
- (d) ρ(ζ, w + ξ) = ρ(ζ, w) for ζ < w and 0 < ξ ≤ δ;
- (e) for i ≥ n and 0 < ξ ≤ δ: pred_i(w + ξ) = pred_i(w) ∪ [w, w + ξ). So w <_i w + ξ and
  ht_i(w + ξ) = ht_i(w) + ξ.

*Proof.*
- (a) w + E_ξ is club in w + ξ, of order type ≤ ω_n. Its accumulation points are the w + ε with ε ∈ acc(E_ξ), where
  C_{w+ε} = w + E_ε = (w + E_ξ) ∩ (w + ε). All new ladders lie in [w, w + ξ) and do not accumulate at w, so no old
  ladder is involved.
- (b) Induction on ξ. E_ξ ∩ η is a proper initial segment of E_ξ, so tp(E_ξ ∩ η) < otp(E_ξ) ≤ ω_n. The other terms
  are ρ_E-values of pairs with a smaller top, and there are finitely many terms.
- (c) Induction on ξ. The walk from w + ξ to w + η is the shifted walk from ξ to η:
  tp(C_{w+ξ} ∩ (w + η)) = tp(E_ξ ∩ η); min(C_{w+ξ} ∖ (w + η)) = w + min(E_ξ ∖ η); C_{w+ξ} ∩ (w + η + 1) has an
  accumulation point iff E_ξ ∩ (η + 1) has one, and then the largest is shifted by w; and the finite tails correspond.
  (With no accumulation point, the tail is C_{w+ξ} ∩ (w + η) = w + (E_ξ ∩ η), because C_{w+ξ} ∩ w = ∅.) The recursive
  calls are on pairs with tops w + ε, 0 < ε < ξ, or on pairs (w, w + ε) starting from w itself. So the old ladder C_w
  is never used, and the induction hypothesis applies.
- (d) Induction on ξ > 0. C_{w+ξ} ∩ (ζ + 1) = ∅, so the order-type term is 0 and there is no tail. Hence
  ρ(ζ, w + ξ) = ρ(ζ, w + ε) for w + ε = min C_{w+ξ}, with ε < ξ. That is ρ(ζ, w), by induction or because ε = 0.
- (e) By (b) and (c), every w + η with η < ξ lies in pred_i(w + ξ) for i ≥ n. By (d), pred_i(w + ξ) ∩ w = pred_i(w).
  ∎

**Lemma 5.4 (ω-limits). PROVED modulo LIT-ρ; refereed (R3, R4).** Let w_0 < w_1 < ⋯ with ρ(w_{n−1}, w_n) < ω_n for
n ≥ 1, let α = sup_n w_n, and let C_α = {w_n : n < ω} be the ladder at a new top α. Then ρ(w_0, α) = 0 and
ρ(w_n, α) < ω_n for n ≥ 1.

*Proof.* C_α has no accumulation points, so η_{w_n α} = 0, tp(C_α ∩ w_n) = n and min(C_α ∖ w_n) = w_n. Hence
ρ(w_n, α) = max({n, 0} ∪ {ρ(w_k, w_n) : k < n}), and by (b), ρ(w_k, w_n) ≤ max_{k≤l<n} ρ(w_l, w_{l+1}) < ω_n. ∎

**Lemma 5.5 (attach and raise). PROVED modulo LIT-ρ; refereed (R5); no (H□) needed (R11).** Let p ∈ P, let
y ≤ γ_p, and let f ∈ ∏_{i≥1} ω_{i+1}.
- (a) (*Attach.*) Some q ≤ p has ρ(y, γ_q) = 0, so y <_i γ_q for every i ≥ 1.
- (b) (*Raise.*) Some q ≤ p has ρ(y, γ_q) = 0 and ht_i(γ_q) > f(i) for every i ≥ 1.

In both cases q can be chosen canonically from p, y, f and a fixed well-order of the C-sequences used in (b).

*Proof.*
- (a) Let z = γ_p. Put C_{z+j+1} = {z + j} for j < ω, and take the new top z′ = z + ω with
  C_{z′} = {y} ∪ {z + j : j < ω}, a set of order type ω with no accumulation points. Then C_{z′} ∩ y = ∅,
  min(C_{z′} ∖ y) = y, and C_{z′} ∩ (y + 1) = {y} has no accumulation point. So ρ(y, z′) = ρ(y, y) = 0.
- (b) Attach first, getting q_0 with top w_0 and ρ(y, w_0) = 0. For n = 1, 2, …, extend the current condition, with
  top w_{n−1}, by a shifted block (Lemma 5.3) built from a ⊑-coherent C-sequence up to δ_n = f(n) + 1 < ω_{n+1}
  with all order types ≤ ω_n. Such a sequence exists in ZFC, by the induction of Lemma 5.1(b) with ω_n in place of
  ℵ_ω (a club of order type cf δ in δ, with shifted blocks between consecutive points; R11). Its top is
  w_n = w_{n−1} + δ_n. By 5.3(b), (c), ρ(w_{n−1}, w_n) < ω_n; by 5.3(e), ht_n(w_n) ≥ δ_n > f(n). The union of these
  conditions, with the new top α′ = sup_n w_n and C_{α′} = {w_n : n < ω}, is a condition q: every
  limit below α′ has its ladder in some stage, and the new ladder has no accumulation points. By Lemma 5.4,
  ρ(w_0, α′) = 0 and w_n <_n α′, so ht_n(α′) > ht_n(w_n) > f(n) by Lemma 4.1(ii). Finally
  ρ(y, α′) ≤ max(ρ(y, w_0), ρ(w_0, α′)) = 0 by (b). ∎

**Lemma 5.6 (continuous limits). PROVED modulo LIT-ρ; refereed (R9, R10); R9's fix applied.** Let m ≥ 1, let
λ < ω_{m+1} be a limit, and let ⟨p_ν : ν < λ⟩ be descending in P with strictly increasing tops y_ν = γ_{p_ν}. Let
D be either empty or a closed set of ordinals with a maximum, max D < y_0, such that otp(D) < ω_{m+1} and
C_d = D ∩ d for every d ∈ acc(D). Put η_D = max(acc(D) ∪ {0}); it exists because acc(D) is closed and bounded by
max D. Assume:
- (i) ρ(y_ν, y_{ν+1}) < ω_{m+1} for every ν < λ;
- (ii) C_{y_{ν′}} = D ∪ {y_ν : ν < ν′} for every limit ν′ < λ;
- (iii) ρ(d, y_0) < ω_{m+1} for every d in the finite set D ∩ [η_D, y_0).

Let y_λ = sup_ν y_ν. Then r = ⋃_ν p_ν ∪ {(y_λ, D ∪ {y_ν : ν < λ})} is a condition below every p_ν, and for every
i ≥ m + 1:
- y_ν <_i y_λ for every ν < λ;
- pred_i(y_λ) = ⋃_ν (pred_i(y_ν) ∪ {y_ν}), so ht_i(y_λ) = sup_ν ht_i(y_ν).

*Proof.*
- **Condition.** Every limit below y_λ has its ladder in some p_ν. The new ladder E = D ∪ {y_ν : ν < λ} is club in
  y_λ, of order type otp(D) + λ < ω_{m+1}. By (ii), y_{ν′} = sup_{ν<ν′} y_ν for limit ν′. Since max D < y_0, the
  accumulation points of E are the points of acc(D) and the y_{ν′} with ν′ < λ limit. Coherence holds at the first
  kind by hypothesis and at the second by (ii).
- **ρ-bound.** Fix ν < λ. tp(E ∩ y_ν) = otp(D) + ν < ω_{m+1}, and min(E ∖ y_ν) = y_ν contributes 0. Let η be the
  largest accumulation point of E ∩ (y_ν + 1).
  - If ν is a limit, η = y_ν and there is no tail.
  - If ν = ν′ + k with ν′ ≥ ω a limit and 0 < k < ω, then η = y_{ν′}. The tail consists of the y_{ν′+l} (l < k), and
    ρ(y_{ν′+l}, y_ν) < ω_{m+1} by (i) and (b).
  - If ν < ω, then η = η_D, and the tail is (D ∩ [η_D, y_0)) ∪ {y_0, …, y_{ν−1}}. For d in the first part,
    ρ(d, y_ν) ≤ max(ρ(d, y_0), ρ(y_0, y_ν)) < ω_{m+1} by (iii), (i) and (b); the y_l are as before.

  So ρ(y_ν, y_λ) < ω_{m+1}.
- **Heights.** Let i ≥ m + 1 and u < y_λ, and pick ν with u < y_ν. By Lemma 4.1(ii) applied to y_ν <_i y_λ,
  u <_i y_λ iff u <_i y_ν. The ht_i(y_ν) increase strictly, because the y_ν form a <_i-chain (by (c)). ∎

## 6. The forcing Q and the capturing principle

**Definition 6.0.** For i ≥ 1, the conditions of **Q_i** are the ⊑-coherent C-sequences q = ⟨C_α : α ≤ γ_q⟩ with
γ_q < ω_{i+1} a limit ordinal; there is no bound on order types. Q_i is ordered by end-extension.
**Q = ∏_{i≥1} Q_i** is the full-support product, defined in L. For j ≥ 1 put Q_{<j} = ∏_{1≤i<j} Q_i and
Q_{≥j} = ∏_{i≥j} Q_i, so Q ≅ Q_{<j} × Q_{≥j}. For r in Q_{≥j} or Q, top(r)(i) is the top γ of its i-th coordinate.
In L[K], C⃗^{(i)} is the union of the i-th coordinates of the conditions in K, G^{(i)} = G(C⃗^{(i)}), and N^{LHR,i}_β
is N^{LHR}_β computed from C⃗^{(i)}.
- *Extensions.* A condition of Q_i with top γ extends to any limit top γ′ > γ, for example by C_α = (γ, α) for limit
  α ∈ (γ, γ′] and C_{α+1} = {α}. These intervals cohere.
- Q_i resembles the poset P(ω_{i+1}, ω) of [LHR17], but it is not literally that poset: theirs uses a weaker
  coherence (⊑_χ). Nothing depends on the comparison, since the closure of Q_i is proved directly (R10).

**Lemma 6.1. PROVED; refereed (R8).**
- (a) Every descending sequence in Q_i whose length has cofinality ω has a lower bound.
- (b) Q_i is ω_{i+1}-strategically closed. Hence Q_{≥j} is ω_{j+1}-strategically closed for j ≥ 1, and Q is
  ω_2-strategically closed.
- (c) Under GCH, |Q_i| = ℵ_{i+1}. Hence |Q_{<j}| ≤ ℵ_j and |Q| = ℵ_ω^{ℵ0} = ℵ_{ω+1}.

*Proof.*
- (a) If the tops are eventually constant, the union is a condition. Otherwise take the union, and put at the new top
  any cofinal ω-sequence. It has no accumulation points, so no coherence is owed.
- (b) II always raises the top strictly. At a limit stage λ, II puts γ_λ = sup of the earlier tops and
  C_{γ_λ} = {γ_ν : ν < λ a stage of II}, which is club in γ_λ. Its accumulation points are II's earlier limit-stage
  tops γ_{λ′}, where C_{γ_{λ′}} = {γ_ν : ν < λ′ a stage of II} = C_{γ_λ} ∩ γ_{λ′}. The rest follows from the
  conventions of §2.
- (c) A condition is a sequence of length < ω_{i+1} of sets of size ≤ ℵ_i, so there are ℵ_{i+1}^{ℵ_i} = ℵ_{i+1}
  conditions. ∎

**Lemma 6.2 (preservation). PROVED; refereed (R6 for this argument, R8, R10).** L[K] has the same cardinals and
cofinalities as L, and it satisfies GCH and (H□). Q adds no new ω-sequences of ordinals.

*Proof.*
- **No new ω-sequences, and ℵ1.** Q is ω_2-strategically closed.
- **ℵ_j for j ≥ 2.** Write Q = Q_{<j−1} × Q_{≥j−1}. Q_{≥j−1} is ω_j-strategically closed, so it adds no sequences of
  length < ω_j, and ω_j stays regular in L[K_{≥j−1}]. Over that model Q_{<j−1} has size ≤ ℵ_{j−1}, so it is ℵ_j-c.c.
  Hence ℵ_j stays a regular cardinal.
- **ℵ_{ω+1}.** Q adds no countable sets of ordinals, so [ℵ_ω]^ω is the same set as in L, of L-cardinality ℵ_{ω+1}.
  - If ℵ_{ω+1}^L were collapsed, then |[ℵ_ω]^ω| = ℵ_ω in L[K], against König's theorem.
  - If cf(ℵ_{ω+1}) = ω_j in L[K] (j ≥ 1), split at j + 1. Q_{≥j+1} is ω_{j+2}-strategically closed, so it adds no
    cofinal sequence of length ≤ ω_{j+1}. Q_{<j+1} is ℵ_{j+2}-c.c., so it preserves cofinalities ≥ ℵ_{j+2}. So
    cf(ℵ_{ω+1}) ≥ ω_{j+2}, a contradiction.
- **Above ℵ_{ω+1}.** |Q| = ℵ_{ω+1}, so Q is ℵ_{ω+2}-c.c.

  So all cardinals are preserved, and every regular cardinal stays regular; hence cofinalities are preserved.
- **GCH.** 2^{ℵ_0} = ℵ_1 as no reals are added. For m ≥ 1, Q_{≥m} adds no subsets of ω_m, and over L[K_{≥m}] the
  factor Q_{<m} has size ≤ ℵ_m, which gives ≤ ℵ_{m+1} nice names for subsets of ω_m. 2^{ℵ_ω} = ℵ_ω^{ℵ0} = ℵ_{ω+1}, by
  GCH below ℵ_ω and the paragraph on ℵ_{ω+1}. Above, count nice names using the ℵ_{ω+2}-c.c.
- **(H□).** L's □_{ω_n}-sequences remain □_{ω_n}-sequences, since clubs, order types and the cardinals ω_n, ω_{n+1}
  are unchanged. ∎

**Lemma 6.3. PROVED modulo LIT-LHR; refereed (R8, R10).** In L[K], for every i ≥ 1 and δ < ω_{i+1}, the graph
G^{(i)}↾δ is countably chromatic.

*Proof.* C⃗^{(i)} is a ⊑-coherent C-sequence on ω_{i+1}, since coherence is checked inside conditions. So LIT-LHR
applies with κ = ω_{i+1} and G = κ: (ℵ) is vacuous and (ℶ) holds. ∎

**Theorem 6.4 (SCP_m⁺ holds in L[K]). PROVED; refereed (R7, R8, R10); fixes F1–F3 of R8 applied.** Let m ≥ 1. In
L[K], SCP_m⁺ holds: for every x ∈ H(θ) and every g ∈ ∏_{i∈I_m} ω_{i+1}, there are M′ ≺ H(θ) and
⟨t_ζ : 1 ≤ ζ < ω_m⟩ satisfying (a)–(d) of the definition in §2, that is, writing χ(i) = χ_{M′}(i):
- (a) |M′| = ℵ_m, ω_m ⊆ M′, x, g ∈ M′, and M′ is internally approachable of length ω_m;
- (b) for every i ∈ I_m: cf χ(i) = ω_m and min C^{(i)}_{χ(i)} > g(i);
- (c) t_ζ ∈ M′ ∩ ∏_{i∈I_m} ω_{i+1}; ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′ for every λ < ω_m; and t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for every
  ζ ≥ 1 and every i ∈ I_m;
- (d) every large-min-C cofinal A ∈ M′ contains t_ζ for some ζ ≥ 1.

In particular SCP_m holds in L[K].

*Proof.* Work in L. By Lemma 6.2, g ∈ L. Let q = (q_<, q_≥) ∈ Q_{<m} × Q_{≥m} and let ẋ be a Q-name. We find q* ≤ q
and M, ⟨t_ζ⟩ in L such that q* forces (a)–(d) for ẋ and g with M′ = M[K̇]. By density this proves the theorem. All
choices below are <_L-least.

**The models.** Build M_ξ ≺ L_θ = H(θ)^L for ξ < ω_m, each of size ℵ_m:
- M_0 ⊇ ω_m ∪ {q, ẋ, g, Q, ⟨Ċ^{(i)} : i ≥ 1⟩};
- M_{ξ+1} is the Skolem hull of M_ξ ∪ {⟨M_η : η ≤ ξ⟩};
- M_λ = ⋃_{ξ<λ} M_ξ for limit λ.

Put M = ⋃_ξ M_ξ. Since |Q_{<m}| ≤ ℵ_m, Q_{<m} ∈ M and ω_m ⊆ M, we get Q_{<m} ⊆ M. (Q_m has size ℵ_{m+1} and does not
fit inside M; it is fused together with Q_{>m}. This is R7's correction.)

**Tasks.** Let e_ξ: ω_m → M_ξ be the <_L-least bijection; it lies in M_{ξ+1}. Let π: ω_m → ω_m × ω_m be Gödel
pairing, so π(ζ′) = (ξ, β) has ξ ≤ ζ′. The task of stage ζ ≥ 1 is a_ζ = e_ξ(β), where ζ = 1 + ζ′ and π(ζ′) = (ξ, β).
Since ζ′ ↦ 1 + ζ′ maps ω_m onto ω_m ∖ {0}, every element of M is the task of some stage ζ ≥ 1. The sequence
⟨a_ζ : 1 ≤ ζ < λ⟩ is definable from ⟨M_η : η ≤ λ⟩, so it lies in M_{λ+1}. Three kinds of tasks are used,
tagged: (0, D, p) with D ⊆ Q dense and p ∈ Q_{<m}; (1, f) with f ∈ ∏_{i∈I_m} ω_{i+1}; and (2, Ȧ, p) with Ȧ a Q-name
for a subset of ∏_{i∈I_m} ω_{i+1} and p ∈ Q_{<m}. Other tasks are ignored.

**The fusion.** We build conditions r_ζ ∈ Q_{≥m} ∩ M (ζ < ω_m), descending, and points
t_ζ ∈ M ∩ ∏_{i∈I_m} ω_{i+1}, such that for every ζ:
- top(r_ζ)(i) < t_ζ(i) < top(r_{ζ+1})(i) for every i ∈ I_m (*interleaving*), and top(r_ζ)(m) < top(r_{ζ+1})(m).

*Stage 0.* Let r_0 ≤ q_≥ be a condition of Q_{≥m} whose top γ_i at each i ∈ I_m is ≥ g(i). Put t_0(i) = γ_i + ω,
with C_{γ_i+k+1} = {γ_i + k} and C_{t_0(i)} = {γ_i + k : k < ω}. Then let r_1 ≤ r_0 contain these ladders, with
top(r_1)(i) > t_0(i) for i ∈ I_m and top(r_1)(m) > top(r_0)(m).

*Stage ζ ≥ 1.* Start with r = r_ζ and the task a = a_ζ.
1. *(Genericity.)* If a = (0, D, p), pick (p′, r′) ∈ D with p′ ≤ p and r′ ≤ r, and set r := r′.
2. *(Height.)* If a = (1, f), extend r so that top(r)(i) > f(i) for every i ∈ I_m.
3. Put g_ζ(i) = top(r)(i) + 1 for i ∈ I_m.
4. *(Capture.)* If a = (2, Ȧ, p), consider the set of conditions (p′, r′) ≤ (p, r) that force one of:
   - (case 1) "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_m";
   - (case 2) "ť ∈ Ȧ, ť ≥ g_ζ, and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_m", for a specific t.

   This set is dense below (p, r), because every such t lies in L (Lemma 6.2), and it lies in M. Pick (p′, r′) in
   it, call p′ the **answer** of stage ζ, and **set r := r′ in both cases** (R8's fix F1). In case 2, let t be the
   least witness, so t ∈ M. Extend r to r″ with top(r″)(i) > t(i) for i ∈ I_m, and put t_ζ = t and r := r″. The
   coordinates i ∈ I_m belong to Q_{≥m}, so r″ contains the ladders C_{t(i)}. Since (p′, r″) forces
   min Ċ^{(i)}_{t(i)} > g_ζ(i), these ladders satisfy min C_{t(i)} > g_ζ(i).
5. If t_ζ is still undefined, then for i ∈ I_m let γ = top(r)(i), t_ζ(i) = γ + ω, C_{γ+k+1} = {γ + k} and
   C_{t_ζ(i)} = {γ + 2 + k : k < ω}. So min C_{t_ζ(i)} = γ + 2 > g_ζ(i).
6. Let r_{ζ+1} ≤ r have top(r_{ζ+1})(i) > t_ζ(i) for i ∈ I_m and top(r_{ζ+1})(m) > top(r)(m) (R8's fix F3).

In every case, for i ∈ I_m:
- (†) top(r_ζ)(i) < g_ζ(i) ≤ t_ζ(i) and min C^{(i)}_{t_ζ(i)} > g_ζ(i).

*Limit stages λ < ω_m.* r_λ is the coordinatewise union of the r_ζ (ζ < λ), with these new tops:
- at coordinate m, the top sup_{ζ<λ} top(r_ζ)(m), with ladder {top(r_ζ)(m) : ζ < λ};
- at i ∈ I_m, the top η_λ(i) = sup_{ζ<λ} top(r_ζ)(i) = sup_{ζ<λ} t_ζ(i) (by interleaving), with ladder
  C_{η_λ(i)} = {t_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit}.

These sets are club in their tops, and their accumulation points are exactly the earlier limit-stage tops. At such a
top the same formula was used, and by interleaving t_ζ(i) < η_{λ′}(i) iff ζ < λ′. So coherence holds and r_λ is a
condition. All choices are <_L-least, so ⟨(r_ζ, t_ζ, answers) : ζ < λ⟩ is definable from ⟨M_η : η ≤ λ⟩ and
parameters in M_0. Hence r_λ ∈ M and ⟨t_ζ : ζ < λ⟩ ∈ M.

*The end.* Let r* be the union of all r_ζ, with the same rule at the new tops. At i ∈ I_m the new top is
χ(i) := sup_{ζ<ω_m} t_ζ(i) < ω_{i+1}, and C_{χ(i)} = {t_ζ(i) : ζ < ω_m} ∪ {η_λ(i) : λ < ω_m limit}. Let
q* = (q_<, r*).
- χ(i) = sup(M ∩ ω_{i+1}). The inequality ≤ holds because every t_ζ(i) ∈ M. For ≥, let β ∈ M ∩ ω_{i+1}. With f the
  function with value β at i and 0 elsewhere, (1, f) is in M, so it is the task of some stage ζ, and then
  t_ζ(i) > β by steps 2–3.
- cf χ(i) = ω_m, and min C_{χ(i)} = t_0(i) > g(i).

**Verification.** Let K ∋ q* be Q-generic over L, and M′ = M[K].
- *(M, Q)-genericity.* Let D ∈ M be dense and (p″, r″) ≤ q*. Then p″ ∈ Q_{<m} ⊆ M, so (0, D, p″) was the task of
  some stage ζ. It produced (p′, r′) ∈ D ∩ M with p′ ≤ p″ and r′ ≥ r_{ζ+1} ≥ r* ≥ r″. So (p′, r″) extends both (p″, r″)
  and (p′, r′) ∈ D. Hence q* is (M, Q)-generic. Therefore M′ ≺ H(θ)^{L[K]} and M′ ∩ L_θ = M; in particular
  χ_{M′} = χ on I_m, and g ∈ M′.
- *(a).* M′ = ⋃_ξ M_ξ[K], continuously, with |M_ξ[K]| = ℵ_m. The sequence ⟨M_η[K] : η ≤ ξ⟩ is the value of a name
  definable from ⟨M_η : η ≤ ξ⟩ ∈ M, so it lies in M′. Also |M′| = ℵ_m, ω_m ⊆ M′, and x = ẋ^K ∈ M′.
- *(b).* Shown above.
- *(c): N-points.* Let ζ ≥ 1 and i ∈ I_m. Then t_ζ(i) ∈ C_{χ(i)}. The elements of C_{χ(i)} below t_ζ(i) are the
  t_{ζ′}(i) with ζ′ < ζ and the η_{λ′}(i) with λ′ ≤ ζ, all ≤ top(r_ζ)(i). So
  - sup(C_{χ(i)} ∩ t_ζ(i)) ≥ t_0(i) = min C_{χ(i)}, because ζ ≥ 1;
  - sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top(r_ζ)(i) < g_ζ(i) < min C_{t_ζ(i)}, by (†).

  Hence t_ζ(i) ∈ N^{LHR,i}_{χ(i)}. (For ζ = 0 the first inequality fails, so t_0 is not an N-point. This is why (c)
  and (d) say ζ ≥ 1; R10.) The sequences ⟨t_ζ : ζ < λ⟩ lie in M ⊆ M′.
- *(d): capture.* Let A ∈ M′ be large-min-C cofinal, say A = Ȧ^K with Ȧ ∈ M a nice Q-name for a subset of
  ∏_{i∈I_m} ω_{i+1}.
  - Let E be the set of answers of the stages whose task has the form (2, Ȧ, p), p ∈ Q_{<m}. Each answer to
    (2, Ȧ, p) extends p, so E is dense in Q_{<m}, and E ∈ L.
  - K_{<m} is Q_{<m}-generic over L, so some answer p′ ∈ E ∩ K_{<m}, found at a stage ζ ≥ 1.
  - The partner of p′ at that stage (r′ in case 1, r″ in case 2) is ≥ r* ∈ K_{≥m}, so the pair lies in K.
  - Case 1 would contradict large-min-C cofinality at f = g_ζ. So case 2 occurred, and t_ζ ∈ A.
- *Density.* Every q has such an extension q*, so K contains one. ∎

## 7. Theorem R_m: the □-side

**Setting.** Work in L[K], with C⃗^{(i)}, G^{(i)} and N^{LHR,i} from §6. Let P be the forcing of §5, defined in L[K],
and G a P-generic filter. In L[K][G], ρ, <_i, ht_i and h_v are computed from the generic □_{ℵ_ω}-sequence ⋃G.
Fix m ≥ 1.

**Definition 7.0.** In L[K][G], **H^{(m)}** is the graph on ℵ_{ω+1} in which u < v are adjacent iff
- ω_m ≤ ρ(u, v) < ω_{m+1}, that is, lev(u, v) = m + 1; and
- {h_u(i), h_v(i)} ∈ G^{(i)} for every i ∈ I_m. (Since u <_i v, h_u(i) < h_v(i), so this says
  h_u(i) ∈ N^{LHR,i}_{h_v(i)}.)

**Lemma 7.1 (cone stability with ℵ_m colours). PROVED modulo LIT-ρ; refereed (R9, R10).** Let p ⊩ "ċ: ℵ_{ω+1} → ω_m".
For q ≤ p, y ≤ γ_q and g ∈ ∏_{i∈I_m} ω_{i+1}, let U(q, y, g) be the set of k < ω_m for which some r ≤ q and some v
with y <_{m+1} v ≤ γ_r satisfy min C^{(i)}_{h_v(i)} > g(i) for all i ∈ I_m, and r ⊩ ċ(v) = k. Say that (r, y′, g′) is
*below* (q, y, g) if r ≤ q, y ≤_{m+1} y′ ≤ γ_r and g′ ≥ g.
- (a) If (r, y′, g′) is below (q, y, g), then U(r, y′, g′) ⊆ U(q, y, g).
- (b) There is a *stable* triple (q*, y*, g*) with q* ≤ p: U(r, y′, g′) = U(q*, y*, g*) for every triple
  (r, y′, g′) below it.

*Proof.* (a) holds because <_{m+1} is transitive. For (b), suppose no stable triple exists. We build triples
(q_ν, y_ν, g_ν) for ν < ω_{m+1}, each below all earlier ones, with y_ν = γ_{q_ν} and U strictly decreasing at
successor steps. Start with (p, γ_p, 0).
- *Successor step.* Some (r, y′, g′) below (q_ν, y_ν, g_ν) has U(r, y′, g′) ⊊ U(q_ν, y_ν, g_ν). Attach (Lemma 5.5(a))
  to get q_{ν+1} ≤ r with ρ(y′, y_{ν+1}) = 0, where y_{ν+1} = γ_{q_{ν+1}}, and put g_{ν+1} = g′. Then
  ρ(y_ν, y_{ν+1}) < ω_{m+1} by (b), and U(q_{ν+1}, y_{ν+1}, g_{ν+1}) ⊆ U(r, y′, g′) by (a).
- *Limit step λ < ω_{m+1}.* Apply Lemma 5.6 with D = ∅; its hypotheses (i) and (ii) hold by construction. So
  y_ν <_{m+1} y_λ for all ν < λ. Put g_λ = sup_{ν<λ} g_ν pointwise. This is < ω_{i+1} for i ∈ I_m, since
  ω_{i+1} > ω_{m+1} is regular.

Choosing k_ν ∈ U(q_ν, y_ν, g_ν) ∖ U(q_{ν+1}, y_{ν+1}, g_{ν+1}) gives distinct k_ν, an injection of ω_{m+1} into ω_m.
∎

**Theorem 7.2 (Theorem R_m). PROVED modulo LIT-ρ and LIT-LHR; refereed (R9, R10).** In L[K][G]:
- (a) H^{(m)} satisfies (A);
- (b) χ(H^{(m)}) > ℵ_m.

*Proof of (a).*
- For i ≤ m, H^{(m)}_i = ∅, since every edge has ρ ≥ ω_m ≥ ω_i.
- For i ≥ m + 1, H^{(m)}_i = H^{(m)}. For ζ < ω_{i+1}, the map v ↦ h_v(i) sends L^i_ζ into ζ and edges to edges of
  G^{(i)}↾ζ (i ∈ I_m). So it is a homomorphism H^{(m)}↾L^i_ζ → G^{(i)}↾ζ. The ω-colouring of G^{(i)}↾ζ given by
  Lemma 6.3 in L[K] is still a colouring in L[K][G], and it pulls back. ∎

*Proof of (b).* Let p ⊩ "ċ: ℵ_{ω+1} → ω_m". We find r′ ≤ p forcing that ċ is constant on an edge of H^{(m)}. So no
condition forces ċ to be a proper colouring.

**Setting up.**
- Let (q*, y*, g*) be stable with q* ≤ p (Lemma 7.1), and U* = U(q*, y*, g*).
- Let ◁ be a well-order of H(ℵ_{ω+2})^{L[K]}. All sets used below lie in H(ℵ_{ω+2}), and all choices are ◁-least.
- Apply Theorem 6.4 in L[K] with x = (P, ċ, p, q*, y*, g*, U*, ◁) and g = g*. This gives M′ = ⋃_{ξ<ω_m} M′_ξ,
  χ = χ_{M′} and ⟨t_ζ : 1 ≤ ζ < ω_m⟩. Since ω_m ⊆ M′, U* ⊆ M′.
- **Tasks.** Let X = ({0} × U*) ∪ ({1} × ∏_{i∈I_m} ω_{i+1}), and let 0̄ be the constant function 0 on I_m, so that
  (1, 0̄) ∈ X ∩ M′. M′_ξ ∈ M′ because ⟨M′_η : η ≤ ξ⟩ ∈ M′. Let e_ξ: ω_m → (M′_ξ ∩ X) ∪ {(1, 0̄)} be the ◁-least
  surjection; the target is nonempty, of size ≤ ℵ_m, and in M′, so e_ξ lies in M′. (Theorem 6.4(a) does not say
  that M′_ξ ∩ X is nonempty; the point (1, 0̄) makes this unnecessary, R11.) With
  Gödel pairing as in 6.4, stage ν < ω_m gets the task a_ν = e_ξ(β), where π(ν) = (ξ, β). Every element of M′ ∩ X is
  the task of some stage, and ⟨a_ν : ν < λ⟩ ∈ M′ for every λ < ω_m.

**The block.**
- Attach (Lemma 5.5(a)) to q*, getting a condition with top z and ρ(y*, z) = 0.
- Put C_{z+ε} = [z, z + ε) for limit ε < ω_m, C_{z+ε+1} = {z + ε}, and b* = z + ω_m with C_{b*} = [z, b*). These
  intervals cohere. Let D′ = [z, b*] = [z, b*) ∪ {b*}. It is closed, otp(D′) = ω_m + 1, C_d = D′ ∩ d for every
  d ∈ acc(D′) (including d = b*), and η_{D′} = b*.
- ρ(y*, b*) = ρ(y*, z) = 0, since C_{b*} ∩ (y* + 1) = ∅ and min C_{b*} = z.
- Attach again, getting w_0 with ρ(b*, w_0) = 0. Call the result p_0. It lies in M′, and
  ρ(y*, w_0) ≤ max(ρ(y*, b*), ρ(b*, w_0)) = 0.

**The fusion.** We build p_ν ∈ M′ (ν < ω_m), descending, with tops w_ν, such that ρ(w_ν, w_{ν+1}) < ω_{m+1} and
C_{w_λ} = D′ ∪ {w_ν : ν < λ} for limit λ. By Lemma 5.6 at limits and (b) at successors,
y* <_{m+1} w_0 ≤_{m+1} w_ν for every ν.

*Stage ν → ν + 1.* Let p = p_ν and w = w_ν.
- **Colour task a_ν = (0, k).** Let A be the set of h_v↾I_m for which some r ≤ p and some v with w <_{m+1} v ≤ γ_r
  satisfy r ⊩ ċ(v) = k. (A consists of restrictions to I_m; R9's fix.) A is definable from parameters in M′, so
  A ∈ M′.
  - *A is large-min-C cofinal.* Let f ∈ ∏_{i∈I_m} ω_{i+1}. Raise (Lemma 5.5(b)) to q ≤ p with top z′, ρ(w, z′) = 0
    and h_{z′}(i) > f(i) for i ∈ I_m. Put g′ = max(g*, f) pointwise. Then q ≤ q* and y* <_{m+1} w <_{m+1} z′, so
    (q, z′, g′) is below (q*, y*, g*), and stability gives k ∈ U(q, z′, g′). So some r ≤ q and v with
    z′ <_{m+1} v ≤ γ_r satisfy min C^{(i)}_{h_v(i)} > g′(i) ≥ f(i) and r ⊩ ċ(v) = k. Then w <_{m+1} v, so
    h_v↾I_m ∈ A. And h_v(i) > h_{z′}(i) > f(i) for i ∈ I_m, by Lemma 4.1(ii).
  - By Theorem 6.4(d), take the least ζ ≥ 1 with t_ζ ∈ A. Take the ◁-least witnesses r and x_ν, so that r ≤ p,
    w <_{m+1} x_ν ≤ γ_r, h_{x_ν}↾I_m = t_ζ and r ⊩ ċ(x_ν) = k. They lie in M′, since t_ζ ∈ M′.
  - Attach to get p_{ν+1} ≤ r with top w_{ν+1} and ρ(x_ν, w_{ν+1}) = 0. We say x_ν is *captured at stage ν, with
    colour k*.
- **Function task a_ν = (1, f).** Raise to p_{ν+1} ≤ p with top w_{ν+1}, ρ(w, w_{ν+1}) = 0 and
  h_{w_{ν+1}}(i) > f(i) for i ∈ I_m.
- In both cases ρ(w_ν, w_{ν+1}) < ω_{m+1}, by (b).

*Limit λ < ω_m.* p_λ = ⋃_{ν<λ} p_ν ∪ {(w_λ, D′ ∪ {w_ν : ν < λ})}. This is a condition by Lemma 5.6, applied with D′:
(i) and (ii) hold by construction, and (iii) asks only ρ(b*, w_0) < ω_{m+1}, since D′ ∩ [η_{D′}, w_0) = {b*}.
- *p_λ ∈ M′.* The stages before λ use points t_ζ for fewer than ω_m values of ζ. Since ω_m is regular, these ζ lie
  below some ζ* < ω_m. So ⟨p_ν : ν < λ⟩ is definable in H(θ) from ⟨M′_η : η ≤ λ⟩, ⟨t_ζ : 1 ≤ ζ < ζ*⟩ and x, by the
  recursion above with "the least ζ < ζ* with t_ζ ∈ A". All of these parameters lie in M′, so p_λ ∈ M′.

**The top.** Let α = sup_{ν<ω_m} w_ν and C_α = D′ ∪ {w_ν : ν < ω_m}. By Lemma 5.6 with λ = ω_m,
r = ⋃_ν p_ν ∪ {(α, C_α)} is a condition.
- *Heights.* For i ∈ I_m, h_α(i) = sup_ν h_{w_ν}(i) by Lemma 5.6. Each h_{w_ν}(i) is computed from p_ν ∈ M′, so it
  lies in M′ and the supremum is ≤ χ(i). For ≥, let β ∈ M′ ∩ ω_{i+1}: the function with value β at i and 0
  elsewhere is a task (1, f), and then h_{w_{ν+1}}(i) > β. So **h_α(i) = χ(i) for every i ∈ I_m.**
- *Cone and colour class.* C_α ∩ (y* + 1) = ∅ and min C_α = z, so ρ(y*, α) = ρ(y*, z) = 0 and y* <_{m+1} α. Also
  min C^{(i)}_{h_α(i)} = min C^{(i)}_{χ(i)} > g*(i) for i ∈ I_m, by Theorem 6.4(b).
- *Edges.* Let x_ν be captured at stage ν. Then w_ν < x_ν < w_{ν+1}, so C_α ∩ x_ν = D′ ∪ {w_{ν′} : ν′ ≤ ν} and
  min(C_α ∖ x_ν) = w_{ν+1}.
  - tp(C_α ∩ x_ν) = ω_m + 1 + ν + 1 ≥ ω_m + 1.
  - The other terms of ρ(x_ν, α) are ρ(x_ν, w_{ν+1}) = 0 and the ρ(ξ, x_ν) for ξ in the finite tail of C_α below
    x_ν. That tail consists of consecutive tops w_{ν′}, possibly preceded by b*. Each such term is ≤
    max(ρ(ξ, w_ν), ρ(w_ν, x_ν)) < ω_{m+1}, by (b), the chain through consecutive tops, and ρ(b*, w_0) = 0.
  - So ω_m < ρ(x_ν, α) < ω_{m+1}, and lev(x_ν, α) = m + 1.
  - For i ∈ I_m, h_{x_ν}(i) = t_ζ(i) ∈ N^{LHR,i}_{χ(i)} = N^{LHR,i}_{h_α(i)} by Theorem 6.4(c), where ζ ≥ 1.
  - So {x_ν, α} is an edge of H^{(m)}, and r already decides this.
- *A monochromatic edge.* Let r′ ≤ r decide ċ(α) = k. Then (r′, α) witnesses k ∈ U(r, y*, g*), by the cone and
  colour-class facts. Since (r, y*, g*) is below the stable triple, U(r, y*, g*) = U*, so k ∈ U*. The task (0, k)
  was handled at some stage ν, and r′ ≤ p_{ν+1} ≤ (the witness chosen there), which forces ċ(x_ν) = k. So r′ forces
  ċ(x_ν) = ċ(α) on the edge {x_ν, α}. (If U* were empty, no r′ could decide ċ(α) at all.) ∎

## 8. The main theorem

*Proof of Theorem 1.1.* By Lemma 6.2, L[K] has the cardinals and cofinalities of L and satisfies GCH and (H□). Fix
m ≥ 1, and let G be P-generic over L[K].
- By Lemma 5.1(b), ⋃G is a □_{ℵ_ω}-sequence in L[K][G]. By Theorem 7.2(a), H^{(m)} satisfies (A), and every edge of
  H^{(m)} has ρ < ω_{m+1}. So Theorem 4.2 with i₀ = m + 1 gives Φ: H^{(m)} → A(ℵ_ω, ω_{m+2}) in L[K][G].
- Suppose that c: A(ℵ_ω, ω_{m+2}) → ω_m were a proper colouring in L[K]. P adds no new sequences of length ≤ ℵ_ω
  (Lemma 5.1(a)), so by Lemma 5.2 the graph A(ℵ_ω, ω_{m+2}) of L[K][G] is that of L[K], and c is still proper. Then
  c ∘ Φ is a proper ℵ_m-colouring of H^{(m)} in L[K][G], against Theorem 7.2(b).
- So χ(A(ℵ_ω, ω_{m+2})) > ℵ_m in L[K]. The supremum and the bound on χ(N_{ℵ_ω}) follow as in §1.1, since
  A(ℵ_ω, ν) ⊆ N_{ℵ_ω}. L[K] is a forcing extension of L, which gives the relative consistency. ∎

**Corollary 8.2.**
- (a) **PROVED modulo LIT-ρ and LIT-LHR.** In L[K], χ(N_{ℵ_ω}) ≥ ℵ_ω, and χ(A(ℵ_ω, ν)) > ℵ_m for every
  ν ∈ [ω_{m+2}, ℵ_ω).
- (b) **PROVED modulo [EsHa24] as used in [D]; immediate, not separately refereed.** (K) at ℵ_ω is independent of
  ZFC + GCH, relative to a huge cardinal. It holds in the Eskew–Hayut model [D, Cor 8.8.1(a)], which satisfies GCH
  [E, §2], and it fails in L[K].

**Remark 8.3 (what the proof uses, and the route to L).** The proof of Theorem 7.2 uses, about L[K], only: ZFC + GCH;
one family of graphs G^{(i)} = G(C⃗^{(i)}) of ⊑-coherent C-sequences on the ω_{i+1} (for Lemma 6.3); and SCP_m⁺ for
this family (Theorem 6.4). (Lemma 5.5 needs no □_{ω_n}: its blocks exist in ZFC, R11.) P is forced over L[K], not as a
product with Q (R10). So if L itself satisfied SCP_m⁺ for every m ≥ 1, for one family of ⊑-coherent C-sequences in L,
then the same proof, with P forced over L and Lemma 5.2, would give ¬(K) in L. SCP_m⁺ in L asks for a simultaneous ♦
at the characteristic functions of internally approachable models: at each χ(i) separately it is ♦-like guessing, but
one vector t must be captured in every coordinate at once. This is open (Q17). (This remark reads the proof; it was
not refereed as a separate statement.)

**Remark 8.4 (bounds). PROVED.**
- In L[K][G], ℵ_m < χ(H^{(m)}) ≤ ℵ_{m+2}: colouring v by ht_{m+1}(v) is proper, since the ends of an edge are
  <_{m+1}-comparable and so have different heights (Lemma 4.1(ii)). In L[K],
  ℵ_m < χ(A(ℵ_ω, ω_{m+2})) ≤ ℵ_{m+3}. So there is no ZFC obstruction of this kind.
- The lower bounds are not clique bounds (refereed in our notes): if μ > ℵ1 · ν, every clique of A(μ, ν) is
  countable. Indeed, given ℵ1 vertices, at every coordinate two of them agree (each coordinate takes only ω values),
  so μ would be covered by ℵ1 agreement sets of size < ν. So A(ℵ_ω, ν) has no uncountable clique for ν < ℵ_ω, and
  χ(A(ℵ_ω, ν)) > ℵ0 is an incompactness phenomenon: by [D, Lemma 8.5(c)], subgraphs on at most ℵ_ω vertices are
  countably chromatic.

## 9. The label layer: χ(N_{ℵ_ω}) = ℵ_{ω+1} in L[K]

This section proves **Theorem D** (Theorem 9.7): in the model L[K] of §6, the same model as in Theorem 1.1 and with
no new forcing, χ(N_{ℵ_ω}) = ℵ_{ω+1}. By [D, Thm 8.6], ¬(K) at ℵ_ω is χ(N_{ℵ_ω}) ≥ ℵ_ω, so Theorem D is strictly
stronger. (Theorem D is our name; it is unrelated to [Ri14, Theorem D], used in §10.)

**The idea.** Theorem 7.2 beats ℵ_m colours one m at a time: a top of cofinality ω_m captures the ≤ ℵ_m colours of a
stable cone. An ℵ_ω-colouring has ℵ_ω colours, and no tree T_i has chains long enough to stabilise them all at once.
So the colours are split into levels (level n: the colours < ω_n), level n is stabilised along T_{n+1}, and this is
done for all n **first**, on an ω-staircase of stable triples (Lemma 9.4). Its limit α_0 lies in every stable cone,
and all thresholds are then fixed. Only then is **one diagonal top** α built: its ladder has order type ℵ_ω, and its
n-th block of ω_{n+1} steps captures the level-n colours. The captures of block n give edges of level ≥ n + 1, which
need G^{(i)}-adjacency only at the coordinates i > n. That adjacency comes from a diagonal capturing principle SCP_ω
(Lemma 9.2): the height ht_i(α) = χ(i) has cofinality ω_i, and its ladder collects captures from the blocks
0, …, i − 1. Whatever colour α receives lies in some level n, and was captured in block n.

**Conventions.** B_0 = [0, ω_1) and B_n = [ω_n, ω_{n+1}) for n ≥ 1, so ℵ_ω = ⋃_n B_n, and bl(ζ) is the n with
ζ ∈ B_n. Thus ζ < ω_i iff bl(ζ) < i iff i ∈ I_{bl(ζ)}. We write ω_0 = ω, so the *level-n colours*, the ordinals
< ω_n, form a set of size ℵ_n. Q_{≤n} = Q_{<n+1} (trivial for n = 0) and Q_{>n} = Q_{≥n+1}, so Q = Q_{≤n} × Q_{>n} and
|Q_{≤n}| ≤ ℵ_{n+1} by Lemma 6.1(c). 0̄ is the constant function 0. For a sequence ⟨M′_ν : ν < ℵ_ω⟩ we write
M′^{(j)} = ⋃_{ν<ω_j} M′_ν (j ≥ 1), and similarly M^{(j)}.

### 9.1 The graph

**Definition 9.0.** In L[K][G], with G P-generic over L[K] as in §7, **H^{(ω)}** is the graph on ℵ_{ω+1} in which
u < v are adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every i ≥ lev(u, v). (For such i, u <_i v, so h_u(i) < h_v(i)
and this says h_u(i) ∈ N^{LHR,i}_{h_v(i)}.)

**Lemma 9.1. PROVED modulo LIT-ρ and LIT-LHR; refereed twice (R12, R13).** In L[K][G], H^{(ω)} satisfies (A). Hence Theorem 4.2
gives a homomorphism Φ: H^{(ω)} → N_{ℵ_ω}, and χ(N_{ℵ_ω}) ≥ χ(H^{(ω)}) in L[K][G].

*Proof.* As for Theorem 7.2(a). Let i ≥ 1 and ζ < ω_{i+1}. An edge {u, v} of H^{(ω)}_i has ρ(u, v) < ω_i, so
lev(u, v) ≤ i and {h_u(i), h_v(i)} ∈ G^{(i)}. So v ↦ h_v(i) is a homomorphism from H^{(ω)}_i↾L^i_ζ into
G^{(i)}↾ζ, and the ω-colouring of G^{(i)}↾ζ given in L[K] by Lemma 6.3 pulls back. Theorem 4.2 applies because ⋃G
is a □_{ℵ_ω}-sequence (Lemma 5.1(b)). ∎

### 9.2 Diagonal capture in L[K]

**Lemma 9.2 (SCP_ω). PROVED (from Lemmas 6.1–6.2; LIT-LHR is not used); refereed twice (R12, R13).** In L[K], for every
x ∈ H(θ) and every g ∈ ∏_{i≥1} ω_{i+1} there are sets M′_ν (ν < ℵ_ω) and vectors t_ζ ∈ ∏_{i∈I_{bl(ζ)}} ω_{i+1}
(1 ≤ ζ < ℵ_ω) such that, writing χ(i) = sup(M′^{(i)} ∩ ω_{i+1}):
- (a) M′^{(j)} ≺ H(θ) for every j ≥ 1; x, g ∈ M′_0; the M′_ν are ⊆-increasing; ⟨M′_η : η ≤ ν⟩ ∈ M′_{ν+1}; and for
  ν ∈ B_n, |M′_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M′_ν;
- (b) for every i ≥ 1: cf χ(i) = ω_i and min C^{(i)}_{χ(i)} > g(i);
- (c) t_ζ(i) ∈ N^{LHR,i}_{χ(i)} for every ζ ≥ 1 and every i ∈ I_{bl(ζ)};
- (d) ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M′^{(n+1)} for every n ≥ 0 and every λ < ω_{n+1};
- (e) for every n ≥ 0, every A ∈ M′^{(n+1)} with A ⊆ ∏_{i∈I_n} ω_{i+1} that is large-min-C cofinal on I_n contains
  t_ζ for some ζ ∈ B_n ∖ {0}.

The M′_ν themselves need not be elementary. The proof is that of Theorem 6.4, run block by block: in block n the
coordinates i ≤ n are *small* and are handled by answers, as Q_{<m} is there, and the coordinates i > n are *fused*,
as Q_{≥m} is there. Coordinate i is fused during the stages < ω_i and receives its top χ(i) at stage ω_i.

*Proof.* Work in L. By Lemma 6.2, g ∈ L. Let q ∈ Q and let ẋ be a Q-name. We find q* ≤ q and ⟨M_ν⟩, ⟨t_ζ⟩ in L such
that q* forces (a)–(e) for ẋ and g with M′_ν = M_ν[K̇]. By density this proves the lemma. All choices below are
<_L-least.

**The models.** Build M_ν ≺ L_θ for ν < ℵ_ω:
- M_0 is the Skolem hull of ω_1 ∪ {q, ẋ, g, Q, ⟨Ċ^{(i)} : i ≥ 1⟩};
- M_{ν+1} is the Skolem hull of M_ν ∪ {⟨M_η : η ≤ ν⟩};
- M_λ = ⋃_{ν<λ} M_ν for limit λ, except that for n ≥ 1, M_{ω_n} is the Skolem hull of
  ⋃_{ν<ω_n} M_ν ∪ ω_{n+1} ∪ {⟨M_η : η < ω_n⟩}.

So for ν ∈ B_n, |M_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M_ν. Each M^{(j)} is ≺ L_θ, and ω_j ⊆ M^{(j)}. Put
χ(i) = sup(M^{(i)} ∩ ω_{i+1}). For ν < ω_i, |M_ν| ≤ ℵ_i, so σ_ν = sup(M_ν ∩ ω_{i+1}) < ω_{i+1}; and σ_ν ∈ M_{ν+1}, so
σ_{ν+1} > σ_ν. So ⟨σ_ν : ν < ω_i⟩ is non-decreasing and not eventually constant, χ(i) = sup_ν σ_ν < ω_{i+1}, and
cf χ(i) = ω_i. Since Q_{≤n} ∈ M_ν, |Q_{≤n}| ≤ ℵ_{n+1} and ω_{n+1} ⊆ M_ν, we get **Q_{≤n} ⊆ M_ν for ν ∈ B_n.**

**Bookkeeping.** For ξ < ℵ_ω let e_ξ: ω_{bl(ξ)+1} → M_ξ be the <_L-least surjection; it lies in M_{ξ+1}. For n ≥ 0
let π_n: ω_{n+1} → ω_{n+1} × ω_{n+1} be Gödel pairing, so π_n(ζ′) = (ξ, β) has ξ, β ≤ ζ′. Write a stage ζ ∈ B_n as
ζ = ω_n + ζ′ (ζ′ = ζ if n = 0), and let π_n(ζ′) = (ξ, β); the task of stage ζ is a_ζ = e_ξ(β) if
β < ω_{bl(ξ)+1}, and there is none otherwise. As ζ′ runs through ω_{n+1}, (ξ, β) runs through ω_{n+1} × ω_{n+1}. So
**every element of M^{(n+1)} is the task of some stage ζ ∈ B_n ∖ {0}**: stage 0 is skipped, which is harmless, since
π_0(0) = (0, 0) and e_0(0) ∈ M_0 ⊆ M_1 is also e_1(β) for some β. The sequence ⟨a_ζ : ζ < λ⟩ is definable from
⟨M_η : η ≤ λ⟩, so it lies in M_{λ+1}. Three kinds of tasks are used, tagged: (0, D, p) with D ⊆ Q dense and
p ∈ Q_{≤n}; (1, f) with f ∈ ∏_{i≥1} ω_{i+1}; and (2, Ȧ, n, p) with Ȧ a Q-name for a subset of ∏_{i∈I_n} ω_{i+1}
and p ∈ Q_{≤n}. At a stage of B_n, every other task is ignored (among them (0, D, p) with p ∉ Q_{≤n}, and
(2, Ȧ, n′, p) with n′ ≠ n).

**The fusion.** For each i ≥ 1 we build conditions r_ζ(i) ∈ Q_i (ζ < ω_i), descending in ζ, with tops top_ζ(i), and
points t_ζ(i) (ζ < ω_i), interleaved: top_ζ(i) < t_ζ(i) < top_{ζ+1}(i). At a stage ζ ∈ B_n only the coordinates
i ∈ I_n are extended; we write r_ζ↾I_n = ⟨r_ζ(i) : i ∈ I_n⟩ ∈ Q_{>n}. The coordinates i ≤ n were finished at the
stages ω_i (below), as conditions r*(i).
- *Stage 0.* Let r_0 ≤ q be a condition whose top γ_i at each i ≥ 1 is ≥ g(i). Put t_0(i) = γ_i + ω, with
  C_{γ_i+k+1} = {γ_i + k} and C_{t_0(i)} = {γ_i + k : k < ω}, and let r_1 ≤ r_0 contain these ladders, with
  top_1(i) > t_0(i) for every i ≥ 1.
- *Stage ζ ≥ 1, ζ ∈ B_n.* Start with r = r_ζ↾I_n and the task a = a_ζ.
  1. *(Genericity.)* If a = (0, D, p), pick (p′, r′) ∈ D with p′ ≤ p in Q_{≤n} and r′ ≤ r in Q_{>n}, and set
     r := r′.
  2. *(Height.)* If a = (1, f), extend r so that top(r)(i) > f(i) for every i ∈ I_n.
  3. Put g_ζ(i) = top(r)(i) + 1 for i ∈ I_n.
  4. *(Capture.)* If a = (2, Ȧ, n, p), consider the set of conditions (p′, r′) ≤ (p, r) in Q_{≤n} × Q_{>n} that force
     one of:
     - (case 1) "no t ∈ Ȧ has t ≥ g_ζ and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_n";
     - (case 2) "ť ∈ Ȧ, ť ≥ g_ζ, and min Ċ^{(i)}_{t(i)} > g_ζ(i) for all i ∈ I_n", for a specific t.

     This set is dense below (p, r), because every such t lies in L (Lemma 6.2), and it lies in M_{ζ+1}. Pick
     (p′, r′) in it, call p′ the **answer** of stage ζ, and set r := r′ in both cases. In case 2 let t be the least
     witness, so t ∈ M_{ζ+1}. Extend r to r″ ≤ r in Q_{>n} with top(r″)(i) > t(i) for i ∈ I_n, and put t_ζ = t and
     r := r″. The coordinates i ∈ I_n belong to Q_{>n}, so r″ contains the ladders C_{t(i)}; since (p′, r″) forces
     min Ċ^{(i)}_{t(i)} > g_ζ(i), they satisfy min C_{t(i)} > g_ζ(i).
  5. If t_ζ is still undefined, then for i ∈ I_n let γ = top(r)(i), t_ζ(i) = γ + ω, C_{γ+k+1} = {γ + k} and
     C_{t_ζ(i)} = {γ + 2 + k : k < ω}. So min C_{t_ζ(i)} = γ + 2 > g_ζ(i).
  6. Let r_{ζ+1}↾I_n ≤ r have top_{ζ+1}(i) > t_ζ(i) for i ∈ I_n.

  In every case, for i ∈ I_n:
  - (†) top_ζ(i) < g_ζ(i) ≤ t_ζ(i) and min C^{(i)}_{t_ζ(i)} > g_ζ(i).
- *Limit λ < ℵ_ω, λ ∈ B_n.* For i ∈ I_n, r_λ(i) is the union of the r_ζ(i) (ζ < λ) with the new top
  η_λ(i) = sup_{ζ<λ} top_ζ(i) = sup_{ζ<λ} t_ζ(i) (by interleaving) and the ladder
  C_{η_λ(i)} = {t_ζ(i) : ζ < λ} ∪ {η_{λ′}(i) : λ′ < λ limit}. As in Theorem 6.4, this set is club in η_λ(i), its
  accumulation points are the η_{λ′}(i), and C_{η_{λ′}(i)} = C_{η_λ(i)} ∩ η_{λ′}(i) because the same formula was
  used at λ′ and t_ζ(i) < η_{λ′}(i) iff ζ < λ′. So r_λ(i) ∈ Q_i. (λ < ω_i, so η_λ(i) < ω_{i+1}.)
- *Finishing coordinate n at λ = ω_n (n ≥ 1).* r*(n) is the union of the r_ζ(n) (ζ < ω_n) with the new top
  η_{ω_n}(n) and its ladder given by the same rule; the other coordinates i > n get the limit rule at ω_n. From then
  on, coordinate n is small and the fusion never extends it again.
- *The end.* q* = ⟨r*(i) : i ≥ 1⟩. It lies in Q (full support), and q* ≤ r_0 ≤ q.

All choices are <_L-least, so the construction below λ is definable from ⟨M_η : η ≤ λ⟩ and parameters in M_0. Hence
every r_ζ(i), every t_ζ and every answer of a stage ζ lies in M_{ζ+1}, and ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M_{λ+1}.

**The tops.** For every i ≥ 1 the top of r*(i) is η_{ω_i}(i) = χ(i). It is ≤ χ(i), because every t_ζ(i) (ζ < ω_i)
lies in M_{ζ+1} ⊆ M^{(i)}. For ≥, let β ∈ M^{(i)} ∩ ω_{i+1}, say β ∈ M_η with η < ω_i, and let f be β at i and 0
elsewhere. Then (1, f) ∈ M_η ⊆ M^{(bl(η)+1)}, so it is the task of a stage ζ ∈ B_{bl(η)}. There ζ < ω_i and
i ∈ I_{bl(η)}, so steps 2–3 give t_ζ(i) ≥ g_ζ(i) > β. Also min C_{χ(i)} = t_0(i) > g(i), and cf χ(i) = ω_i.

**Verification.** Let K ∋ q* be Q-generic over L, M′_ν = M_ν[K] = {τ^K : τ ∈ M_ν}, and M′^{(j)} = M^{(j)}[K].
- *(M^{(n+1)}, Q)-genericity, for every n ≥ 0.* Let D ∈ M^{(n+1)} be dense and (p″, r″) ≤ q* with p″ ∈ Q_{≤n} and
  r″ ∈ Q_{>n}. Then p″ ∈ Q_{≤n} ⊆ M^{(n+1)}, so (0, D, p″) is the task of some stage ζ ∈ B_n ∖ {0}. It produced
  (p′, r′) ∈ D ∩ M^{(n+1)} with p′ ≤ p″ and r″ ≤ q*↾I_n ≤ r_{ζ+1}↾I_n ≤ r′. So (p′, r″) extends both (p″, r″) and
  (p′, r′) ∈ D. Hence q* is (M^{(n+1)}, Q)-generic, so M′^{(n+1)} ≺ H(θ)^{L[K]} and M′^{(n+1)} ∩ L_θ = M^{(n+1)}
  (§2, *Forcing conventions*). In particular sup(M′^{(i)} ∩ ω_{i+1}) = χ(i) for every i ≥ 1.
- *(a).* Elementarity was just shown. x = ẋ^K and g lie in M′_0. The sequence ⟨M′_η : η ≤ ν⟩ is the value of a name
  definable from ⟨M_η : η ≤ ν⟩ ∈ M_{ν+1}, so it lies in M′_{ν+1}. For ν ∈ B_n, M_ν ⊆ M′_ν (by check names) and
  |M′_ν| ≤ |M_ν|, so |M′_ν| = ℵ_{n+1} and ω_{n+1} ⊆ M′_ν.
- *(b).* Shown above.
- *(c): N-points.* Let ζ ≥ 1 and i ∈ I_{bl(ζ)}, so ζ < ω_i and t_ζ(i) ∈ C_{χ(i)}. The elements of C_{χ(i)} below
  t_ζ(i) are the t_{ζ′}(i) (ζ′ < ζ) and the η_{λ′}(i) (λ′ ≤ ζ limit), all ≤ top_ζ(i). So
  - sup(C_{χ(i)} ∩ t_ζ(i)) ≥ t_0(i) = min C_{χ(i)}, because ζ ≥ 1;
  - sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top_ζ(i) < g_ζ(i) < min C_{t_ζ(i)}, by (†).

  Hence t_ζ(i) ∈ N^{LHR,i}_{χ(i)}.
- *(d).* The t_ζ lie in L, and ⟨t_ζ : 1 ≤ ζ < λ⟩ ∈ M_{λ+1} ⊆ M^{(n+1)} for λ < ω_{n+1}.
- *(e): capture.* Let A ∈ M′^{(n+1)} be large-min-C cofinal on I_n, say A = Ȧ^K with Ȧ ∈ M^{(n+1)} a nice Q-name for
  a subset of ∏_{i∈I_n} ω_{i+1}.
  - Let E be the set of answers of the stages whose task is (2, Ȧ, n, p) for some p ∈ Q_{≤n}. Every such p lies in
    M^{(n+1)}, so (2, Ȧ, n, p) is the task of a stage of B_n ∖ {0}, and its answer extends p. So E is dense in
    Q_{≤n}, and E ∈ L.
  - K_{≤n}, the projection of K onto Q_{≤n}, is Q_{≤n}-generic over L, so it contains some p′ ∈ E, the answer of a
    stage ζ ∈ B_n ∖ {0}.
  - The partner of p′ at that stage (r′ in case 1, r″ in case 2) is ≥ q*↾I_n, which lies in the projection of K
    onto Q_{>n}; so the pair lies in K.
  - Case 1 would contradict large-min-C cofinality at f = g_ζ. So case 2 occurred, and t_ζ ∈ A.
- *Density.* Every q has such an extension q*, so K contains one. ∎

*Differences from Theorem 6.4.* (1) The small part grows with the block; every p ∈ Q_{≤n} lies in the models of
block n because ω_{n+1} ⊆ M_ν there (in Theorem 6.4, Q_m did not fit). (2) A coordinate is fused for at most ω_i
stages, so only the explicit limit rule is used, never strategic closure. (3) Tasks of level n are handled in block
n, where the fused coordinates are exactly I_n. (4) The models are discontinuous at the ω_n, which is harmless: only
the elementarity of the M^{(j)} is used.

### 9.3 The □-side

**Setting.** Work in L[K], with P, G, ρ, <_i, ht_i and h_v as in §7 (P is defined in L[K]). Fix
p ⊩ "ċ: ℵ_{ω+1} → ℵ_ω".

**Level-n colour sets.** For n ≥ 0, q ≤ p, y ≤ γ_q and g ∈ ∏_{i∈I_n} ω_{i+1}, let U_n(q, y, g) be the set of
k < ω_n for which some r ≤ q and some v with y <_{n+1} v ≤ γ_r satisfy min C^{(i)}_{h_v(i)} > g(i) for all i ∈ I_n,
and r ⊩ ċ(v) = k. Write (r, y′, g′) ≤_n (q, y, g) if r ≤ q, y ≤_{n+1} y′ ≤ γ_r and g′ ≥ g on I_n.

**Lemma 9.3 (level-n cone stability). PROVED modulo LIT-ρ; refereed twice (R12, R13).** Let n ≥ 0.
- (a) If (r, y′, g′) ≤_n (q, y, g), then U_n(r, y′, g′) ⊆ U_n(q, y, g).
- (b) Below every triple (q, y, g) with q ≤ p there is a *stable* triple (q*, y*, g*) ≤_n (q, y, g), that is,
  U_n(r, y′, g′) = U_n(q*, y*, g*) for every (r, y′, g′) ≤_n (q*, y*, g*). Moreover y* = γ_{q*} > γ_q.

*Proof.* For n ≥ 1 this is Lemma 7.1 with m = n and the colours restricted to k < ω_n: ċ now ranges over ℵ_ω, but
U_n ⊆ ω_n by definition, and the proof uses only that. In detail:
- (a) holds because <_{n+1} is transitive.
- (b) First attach (Lemma 5.5(a)): q_0 ≤ q has top y_0 > γ_q and ρ(y, y_0) = 0, so (q_0, y_0, g) ≤_n (q, y, g).
  Suppose that no triple ≤_n (q_0, y_0, g) is stable. Build triples (q_ν, y_ν, g_ν) (ν < ω_{n+1}), each ≤_n all
  earlier ones, with y_ν = γ_{q_ν} and U_n strictly decreasing at successor steps, exactly as in the proof of Lemma
  7.1: at successors attach, and at limits λ < ω_{n+1} use Lemma 5.6 with m = n and D = ∅, and put
  g_λ = sup_{ν<λ} g_ν pointwise, which is < ω_{i+1} for i ∈ I_n since ω_{i+1} > ω_{n+1} is regular. For n = 0,
  Lemma 5.6 with D = ∅ holds verbatim for m = 0: then λ < ω_1, tp(E ∩ y_ν) = ν < ω_1, the finite tails are bounded by
  (i) and (b), and the conclusions hold for every i ≥ 1. Colours k_ν ∈ U_n(q_ν, y_ν, g_ν) ∖ U_n(q_{ν+1}, y_{ν+1},
  g_{ν+1}) are distinct, which gives an injection of ω_{n+1} into ω_n (into ω if n = 0), a contradiction. So some
  (q′, y′, g*) ≤_n (q_0, y_0, g) is stable. Attach once more: q* ≤ q′ has top y* and ρ(y′, y*) = 0. Every triple
  ≤_n (q*, y*, g*) is ≤_n (q′, y′, g*), so (q*, y*, g*) is stable, with the same value, and
  y* = γ_{q*} > γ_{q_0} > γ_q. ∎

**Lemma 9.4 (the staircase). PROVED modulo LIT-ρ; refereed twice (R12, R13).** There are triples (q*_n, y*_n, g*_n)
(n < ω) and a condition r_ω such that:
- (q*_0, y*_0, g*_0) ≤_0 (p, γ_p, 0̄) is stable for level 0;
- (q*_{n+1}, y*_{n+1}, g*_{n+1}) ≤_{n+1} (q*_n, y*_n, g*_n↾I_{n+1}) is stable for level n + 1;
- y*_n = γ_{q*_n} < y*_{n+1}, and y*_n <_{n+2} y*_{n+1};
- r_ω ≤ q*_n for every n, its top is α_0 = sup_n y*_n, and y*_n <_{n+1} α_0 for every n.

*Proof.* The triples come from Lemma 9.3(b) by recursion, which also gives the strict increase of the tops. Let
r_ω = ⋃_n q*_n ∪ {(α_0, {y*_k : k < ω})}. It is a condition: every limit below α_0 has its ladder in some q*_n, and
the new ladder has order type ω and no accumulation points. As in the proof of Lemma 5.4,
ρ(y*_n, α_0) = max({n} ∪ {ρ(y*_j, y*_n) : j < n}), and by (b), ρ(y*_j, y*_n) ≤ max_{j≤k<n} ρ(y*_k, y*_{k+1}). Each
ρ(y*_k, y*_{k+1}) is < ω_{k+2} ≤ ω_{n+1} for k < n. So ρ(y*_n, α_0) < ω_{n+1}. ∎

Put U*_n = U_n(q*_n, y*_n, g*_n) ⊆ ω_n, and ĝ(i) = max_{n<i} g*_n(i) for i ≥ 1.

**Lemma 9.5 (the diagonal ladder). PROVED modulo LIT-ρ; refereed twice (R12, R13).** Let ⟨p_ν : ν < ℵ_ω⟩ be descending in
P with strictly increasing tops w_ν = γ_{p_ν}, such that
- (i) ρ(w_ν, w_{ν+1}) < ω_{bl(ν)+1} for every ν, and
- (ii) for every limit λ < ℵ_ω, w_λ = sup_{ν<λ} w_ν and p_λ = ⋃_{ν<λ} p_ν ∪ {(w_λ, {w_ν : ν < λ})}.

Let α = sup_ν w_ν, C_α = {w_ν : ν < ℵ_ω} and r = ⋃_ν p_ν ∪ {(α, C_α)}. Then:
- (a) each p_λ, and r, is a condition;
- (b) for every limit λ ≤ ℵ_ω (with w_{ℵ_ω} = α), every ν < λ and every i ≥ 1 with ν < ω_i: ρ(w_ν, w_λ) < ω_i. In
  particular w_ν <_i α for ν < ω_i. Also ρ(w_0, w_ν) < ω_{bl(ν)+1} for every ν;
- (c) ht_i(α) = sup_{ν<ω_i} ht_i(w_ν) for every i ≥ 1;
- (d) if w_ν < u < w_{ν+1}, then ρ(u, α) ≥ ν + 1; so lev(u, α) ≥ n + 1 if ν ∈ B_n.

*Proof.*
- (a) Every limit below w_λ has its ladder in some p_ν. The ladder {w_ν : ν < λ} is club in w_λ, of order type
  λ ≤ ℵ_ω; its accumulation points are the w_{λ′} with λ′ < λ limit, and C_{w_{λ′}} = {w_ν : ν < λ′} =
  C_{w_λ} ∩ w_{λ′} by (ii). The same holds for r at λ = ℵ_ω.
- (b) Let λ ≤ ℵ_ω be a limit and ν < λ, and write ν = μ + k with μ = 0 or a limit, and k < ω. In the walk from w_λ
  to w_ν: tp(C_{w_λ} ∩ w_ν) = ν; min(C_{w_λ} ∖ w_ν) = w_ν, which contributes ρ(w_ν, w_ν) = 0; and the finite tail
  C_{w_λ} ∩ [η_{w_ν w_λ}, w_ν) is {w_{μ+j} : j < k} (empty if k = 0). So
  ρ(w_ν, w_λ) = max({ν} ∪ {ρ(w_{μ+j}, w_ν) : j < k}). By (b) of LIT-ρ, each ρ(w_{μ+j}, w_ν) is at most
  max_{j≤l<k} ρ(w_{μ+l}, w_{μ+l+1}), which is < ω_{bl(ν)+1} by (i), since bl(μ + l) ≤ bl(ν). If ν < ω_i, then
  ω_{bl(ν)+1} ≤ ω_i, so ρ(w_ν, w_λ) < ω_i. For the last claim: ρ(w_0, w_ν) = 0 if ν is a limit, since
  w_0 = min C_{w_ν}; and for ν = μ + k with k ≥ 1 it is at most max(ρ(w_0, w_μ), ρ(w_μ, w_ν)) by (b) (only the
  second term if μ = 0), where ρ(w_0, w_μ) = 0 and ρ(w_μ, w_ν) ≤ max_{l<k} ρ(w_{μ+l}, w_{μ+l+1}) < ω_{bl(ν)+1}.
- (c) Let i ≥ 1. By (b), w_ν <_i α for ν < ω_i, so pred_i(w_ν) = pred_i(α) ∩ w_ν by Lemma 4.1(ii), and the w_ν
  (ν < ω_i) form a <_i-chain by (c) of LIT-ρ. If u <_i α and u ≥ w_ν for every ν < ω_i, then
  C_α ∩ u ⊇ {w_ν : ν < ω_i}, so ρ(u, α) ≥ tp(C_α ∩ u) ≥ ω_i, a contradiction. So
  pred_i(α) = ⋃_{ν<ω_i} (pred_i(w_ν) ∪ {w_ν}), and ht_i(α) = sup_{ν<ω_i} ht_i(w_ν), the ht_i(w_ν) being strictly
  increasing.
- (d) C_α ∩ u = {w_{ν′} : ν′ ≤ ν} has order type ν + 1, and ρ(u, α) ≥ tp(C_α ∩ u). If ν ∈ B_n with n ≥ 1, then
  ν ≥ ω_n, so ρ(u, α) ≥ ω_n and lev(u, α) ≥ n + 1. For n = 0 there is nothing to prove. ∎

**Theorem 9.6. PROVED modulo LIT-ρ; refereed twice (R12, R13).** No condition of P forces ċ to be a proper colouring of
H^{(ω)}. So χ(H^{(ω)}) > ℵ_ω in L[K][G].

*Proof.* We find r′ ≤ p forcing that ċ is constant on an edge of H^{(ω)}.

**Setting up.**
- Take the staircase of Lemma 9.4, with r_ω, α_0, the U*_n and ĝ.
- Let ◁ be a well-order of H(ℵ_{ω+2})^{L[K]}. All sets used below lie in H(ℵ_{ω+2}), and all choices are ◁-least.
- Apply Lemma 9.2 in L[K] with x = (P, ċ, p, ⟨(q*_n, y*_n, g*_n, U*_n) : n < ω⟩, r_ω, ◁) and g = ĝ. This gives the
  M′_ν and M′^{(j)}, χ, and ⟨t_ζ : 1 ≤ ζ < ℵ_ω⟩.
- **Tasks.** Let X = {(0, n, k) : n < ω, k < ω_n} ∪ {(1, f) : f ∈ ∏_{i≥1} ω_{i+1}}. For ξ < ℵ_ω let
  e′_ξ: ω_{bl(ξ)+1} → (M′_ξ ∩ X) ∪ {(1, 0̄)} be the ◁-least surjection. It is definable from M′_ξ, X and ◁, and
  M′_ξ ∈ M′_{ξ+1} ⊆ M′^{(bl(ξ)+1)}, so e′_ξ lies in the elementary submodel M′^{(bl(ξ)+1)}. For a stage ν ∈ B_n,
  written ν = ω_n + ν′ (ν′ = ν if n = 0), with π_n(ν′) = (ξ, β) as in Lemma 9.2, the task is a_ν = e′_ξ(β) if
  β < ω_{bl(ξ)+1}, and (1, 0̄) otherwise. So **every element of M′^{(n+1)} ∩ X is the task of some stage ν ∈ B_n**,
  and ⟨a_ν : ν < λ⟩ ∈ M′^{(n+1)} for λ < ω_{n+1}. For every n and k < ω_n, (0, n, k) ∈ M′^{(n+1)}, since
  ω_{n+1} ⊆ M′^{(n+1)}.

**The fusion.** We build p_ν ∈ M′^{(bl(ν)+1)} (ν < ℵ_ω), descending, with tops w_ν, satisfying (i) and (ii)
of Lemma 9.5.
- *p_0.* Attach (Lemma 5.5(a)) to r_ω at y = α_0: p_0 ≤ r_ω has top w_0 and ρ(α_0, w_0) = 0. p_0 is definable from
  x, so p_0 ∈ M′^{(1)}.
- *Stage ν ∈ B_n*, with p = p_ν and w = w_ν. First, y*_n <_{n+1} w. Indeed, by (b) twice,
  ρ(y*_n, w) ≤ max(ρ(y*_n, α_0), ρ(α_0, w_0), ρ(w_0, w)), and the three terms are < ω_{n+1} by Lemma 9.4, by the
  choice of w_0, and by Lemma 9.5(b) applied to the part already built.
  - *Colour task a_ν = (0, n, k) with k ∈ U*_n.* Let A be the set of h_v↾I_n for which some r ≤ p and some v with
    w <_{n+1} v ≤ γ_r satisfy r ⊩ ċ(v) = k. A is definable from parameters in M′^{(n+1)}, so A ∈ M′^{(n+1)}.
    - *A is large-min-C cofinal on I_n.* Let f ∈ ∏_{i∈I_n} ω_{i+1}, extended by 0 to all i ≥ 1. Raise (Lemma 5.5(b))
      to q ≤ p with top z′, ρ(w, z′) = 0 and ht_i(z′) > f(i) for every i ≥ 1. Put g′ = max(g*_n, f) on I_n. Then
      (q, z′, g′) ≤_n (q*_n, y*_n, g*_n), since q ≤ p ≤ p_0 ≤ r_ω ≤ q*_n, y*_n <_{n+1} w <_{n+1} z′ and g′ ≥ g*_n.
      By stability, k ∈ U_n(q, z′, g′): some r ≤ q and v with z′ <_{n+1} v ≤ γ_r satisfy
      min C^{(i)}_{h_v(i)} > g′(i) ≥ f(i) for i ∈ I_n and r ⊩ ċ(v) = k. Then w <_{n+1} v, so h_v↾I_n ∈ A; and
      h_v(i) > h_{z′}(i) > f(i) for i ∈ I_n, by Lemma 4.1(ii).
    - By Lemma 9.2(e), take the least ζ ∈ B_n ∖ {0} with t_ζ ∈ A, and the ◁-least witnesses r and x_ν: r ≤ p,
      w <_{n+1} x_ν ≤ γ_r, h_{x_ν}↾I_n = t_ζ and r ⊩ ċ(x_ν) = k. They lie in M′^{(n+1)}, since t_ζ does (Lemma
      9.2(d)).
    - Attach to get p_{ν+1} ≤ r with top w_{ν+1} and ρ(x_ν, w_{ν+1}) = 0. Then w_ν < x_ν < w_{ν+1}, and
      ρ(w_ν, w_{ν+1}) ≤ max(ρ(w_ν, x_ν), 0) < ω_{n+1}. We say that x_ν is *captured at stage ν, with colour k*.
  - *Function task a_ν = (1, f).* Raise to p_{ν+1} ≤ p with top w_{ν+1}, ρ(w, w_{ν+1}) = 0 and
    ht_i(w_{ν+1}) > f(i) for every i ≥ 1.
  - *Any other task* (a colour task (0, n′, k) with n′ ≠ n or k ∉ U*_n): attach, getting p_{ν+1} ≤ p with
    ρ(w, w_{ν+1}) = 0.
  - In every case ρ(w_ν, w_{ν+1}) < ω_{n+1} = ω_{bl(ν)+1}, and p_{ν+1} ∈ M′^{(n+1)}.
- *Limit λ < ℵ_ω.* p_λ is given by Lemma 9.5(ii), and it is a condition by 9.5(a). *p_λ ∈ M′^{(bl(λ)+1)}:* the stages
  before λ are fewer than ω_{bl(λ)+1}, and each used at most one t_ζ, with ζ < ω_{bl(λ)+1}. Since ω_{bl(λ)+1} is
  regular, these ζ lie below some ζ* < ω_{bl(λ)+1}. So ⟨p_ν : ν < λ⟩ is definable in H(θ) from ⟨M′_η : η ≤ λ⟩,
  ⟨t_ζ : 1 ≤ ζ < ζ*⟩ and x, by the recursion above with "the least ζ < ζ* in B_n ∖ {0} with t_ζ ∈ A". These
  parameters lie in M′^{(bl(λ)+1)} by Lemma 9.2(a) and (d), and hence so does p_λ.
- *The top.* α = sup_ν w_ν, and r is as in Lemma 9.5, a condition below every p_ν.

**Heights: h_α(i) = χ(i) for every i ≥ 1.** By Lemma 9.5(c), h_α(i) = sup_{ν<ω_i} h_{w_ν}(i). For ν < ω_i,
p_ν ∈ M′^{(bl(ν)+1)} ⊆ M′^{(i)}, and h_{w_ν}(i) is computed from p_ν, so it lies in M′^{(i)} ∩ ω_{i+1}; hence the
supremum is ≤ χ(i). Conversely, let β ∈ M′^{(i)} ∩ ω_{i+1}, say β ∈ M′_η with η < ω_i, and let f be β at i and 0
elsewhere. Then (1, f) ∈ M′^{(bl(η)+1)} ∩ X is the task of a stage ν ∈ B_{bl(η)}, so ν + 1 < ω_i and
h_{w_{ν+1}}(i) > β.

**α lies in every stable class.** Fix n. Then r ≤ q*_n. Since w_0 = min C_α, ρ(w_0, α) = 0, so
ρ(y*_n, α) ≤ max(ρ(y*_n, α_0), ρ(α_0, w_0), ρ(w_0, α)) < ω_{n+1} and y*_n <_{n+1} α. And
min C^{(i)}_{h_α(i)} = min C^{(i)}_{χ(i)} > ĝ(i) ≥ g*_n(i) for i ∈ I_n, by Lemma 9.2(b).

**Edges.** Let x_ν be captured at a stage ν ∈ B_n, with t_ζ (ζ ∈ B_n ∖ {0}). By Lemma 9.5(d), lev(x_ν, α) ≥ n + 1,
so every i ≥ lev(x_ν, α) lies in I_n. For those i, h_{x_ν}(i) = t_ζ(i) ∈ N^{LHR,i}_{χ(i)} = N^{LHR,i}_{h_α(i)} by
Lemma 9.2(c). So {x_ν, α} is an edge of H^{(ω)}, and r decides this.

**A monochromatic edge.** Let r′ ≤ r decide ċ(α) = k, and let n be least with k < ω_n (recall ω_0 = ω). By the
stable-class facts, (r′, α) witnesses k ∈ U_n(r, y*_n, g*_n), and (r, y*_n, g*_n) ≤_n (q*_n, y*_n, g*_n), so
k ∈ U*_n by stability. The task (0, n, k) was handled at some stage ν ∈ B_n, and r′ ≤ r ≤ p_{ν+1} ≤ (the witness
chosen there), which forces ċ(x_ν) = k. So r′ forces ċ(x_ν) = ċ(α) on the edge {x_ν, α}. ∎

### 9.4 Theorem D and the label layer

**Theorem 9.7 (Theorem D). PROVED modulo LIT-ρ and LIT-LHR; refereed once (agent referee).** In L[K],
χ(N_{ℵ_ω}) = ℵ_{ω+1}.

*Proof.* In L[K][G], Lemma 9.1 and Theorem 9.6 give χ(N_{ℵ_ω}) ≥ χ(H^{(ω)}) > ℵ_ω. P adds no new sequences of
length ≤ ℵ_ω (Lemma 5.1(a)), so by Lemma 5.2, N_{ℵ_ω} is the same graph in L[K] and in L[K][G], and a proper
colouring of it with ≤ ℵ_ω colours in L[K] would still be one in L[K][G]. So χ(N_{ℵ_ω}) > ℵ_ω in L[K]. By GCH in L[K]
(Lemma 6.2), N_{ℵ_ω} has 2^{ℵ_ω} = ℵ_{ω+1} vertices, so χ(N_{ℵ_ω}) ≤ ℵ_{ω+1}. ∎

**Corollary 9.8 (Row wins the label layer in L[K]). PROVED modulo LIT-ρ, LIT-LHR and [E, Lemma 8.2, Cor 8.3] (the
first uses a ρ-characterisation of □_η); refereed twice (R12, R13).** In L[K], Opponent does not win the row game
𝔊_{ℵ_ω} with labels alone. In the form of [E, Cor 8.3(a)]: there is one fixed sequence of rows in 𝔊_{ℵ_ω} that
beats every Opponent whose replies are constant within each row.

*Proof.* By [E, Cor 8.3], under CI_η and GCH, Opponent wins 𝔊_η with labels alone iff χ(N_η) ≤ η. Take η = ℵ_ω.
L's □_{ℵ_ω}-sequence remains one in L[K]: clubness, coherence and order types ≤ ℵ_ω are absolute, and Q preserves
cardinals (Lemma 6.2). So CI_{ℵ_ω} holds [E, Lemma 8.2]. GCH holds (Lemma 6.2), and χ(N_{ℵ_ω}) > ℵ_ω by Theorem D.
Apply [E, Cor 8.3(a)]. ∎

**What Theorem D gives, and what it does not.**
- It refutes in L[K] the possible obstruction "each χ(A(η, ν)) < η ⇒ χ(N_η) ≤ η" at η = ℵ_ω. Under GCH,
  χ(A(ℵ_ω, ν)) ≤ 2^ν < ℵ_ω for every infinite ν < ℵ_ω [D, Lemma 8.5(a)], yet χ(N_{ℵ_ω}) = ℵ_{ω+1}. This agrees with
  the bound χ(N_η) ≤ ∏_n χ(A(η, ω_n)) ≤ ℵ_ω^{ℵ0} = ℵ_{ω+1} (colour by the sequence of colours).
- **Row wins the label layer of 𝔊_{ℵ_ω} in L[K]** (Corollary 9.8). The label layer is one part of the game: the reply
  layer (Q19) stays open in L[K], and even a Row win of the whole game would give a killer of ℵ_{ω+1} only through
  the link of [D, §7.4], which is a SKETCH. **Nothing about #1175 is settled.**
- The graph H^{(ω)} and its rows live in L[K][G], not in L[K]. Only χ(N_{ℵ_ω}) is transferred back to L[K], where
  [E, Cor 8.3(a)] supplies the rows of Corollary 9.8.
- Theorem D is proved in L[K], not in L: whether χ(N_{ℵ_ω}) > ℵ_ω in L is open ((Q18); [D, (Q2)]). It concerns
  ℵ_ω and cofinality ω only.

## 10. The companion result in L: Theorem W

### 10.1 Inputs

- **(LIT-D)** [Ri14, the definition of sd^Γ_λ and Theorem D]. For uncountable λ, □_λ + 2^λ = λ⁺ implies
  sd^{reg(λ)}_λ, where reg(λ) is the set of regular infinite cardinals below λ. sd^Γ_λ gives a □_λ-sequence
  ⟨D_α : α < λ⁺⟩ and sets X_α ⊆ α such that:
  - (a) if β ∈ acc(D_α), then X_β = X_α ∩ β;
  - (b) for every club E ⊆ λ⁺, every X ⊆ λ⁺ and every θ₀ ∈ Γ there is α with D_α ⊆ E, X_α = X ∩ α, cf(α) = θ₀ and
    sup acc(D_α) = α.

  *Where read:* the TeX source of arXiv:1105.2944: the statement, the definition, and the derivation of Theorem D in
  its Section 5. For λ = ω_k with k ≥ 2 that derivation uses clause (1) of the theorem with TeX label `0034`, and
  for λ = ω_1 the third bullet of its clause (2) (corrected by referee W1). Both clauses are proved there as "a
  careful look at" the proof of an earlier theorem (TeX label `61`), which we read in outline only. That step is the
  residual risk of LIT-D.
- **(LIT-LHR)** as in §3.
- **(Sh)** In L, for every m ≥ 1 there is a graph Γ_m on ω_m with χ(Γ_m) = ℵ_m whose initial segments Γ_m↾α
  (α < ω_m) are countably chromatic. *Source:* Shelah [Sh:347], as quoted in [EsHa24]; we did not check this form at
  the source ([D, Remark 8.8.3]). For m = 1, Γ_1 = K_{ω1} works, with no citation.
- **(EH map) PROVED.** A graph Γ on a cardinal μ with countably chromatic initial segments maps into A(μ, μ): fix
  proper colourings c_α of Γ↾α and put z_v(α) = 2c_α(v) + 2 for α > v, z_v(v) = 0, z_v(α) = 1 for α < v. For an edge
  u < v the rows differ at every α ≥ u, so they agree exactly on u, a set of size < μ.
- **(CI) [E, Lemma 6.5], PROVED there.** Let λ = κ⁺ and <_T a tree order on λ with |pred_T(v)| ≤ θ for all v, where
  θ < cf κ. Then there are injections e_v: v → κ with e_u = e_v↾u whenever u <_T v.
- **(R) [E, Lemma 6.6], PROVED there.** Let λ = κ⁺ and ν an infinite cardinal. Let H be a graph on λ with countably
  chromatic initial segments, such that every edge {β, δ} with β < δ has β <_T δ for a tree order as in (CI), and
  let Φ: H → A(κ, ν). Then H → A(λ, ν).

A *tree order* on an ordinal is a strict order <_T ⊆ ∈ in which every pred_T(v) = {u : u <_T v} is a chain;
cone(u) = {v : u <_T v}.

### 10.2 Lemma T^□

**Lemma 10.1 (Lemma T^□). PROVED modulo LIT-D and LIT-LHR; refereed twice (W1, W2), with one real gap repaired.** Let
k ≥ 1, λ = ω_k and θ = ω_{k−1}. Assume □_λ, 2^λ = λ⁺, λ^θ = λ and (λ⁺)^θ = λ⁺. Let G′ be a graph on λ with
χ(G′) ≥ ℵ1. Then there are a graph H on λ⁺, a map p: λ⁺ → λ and a tree order <_T on λ⁺ such that:
1. H↾δ is countably chromatic for every δ < λ⁺;
2. p is a homomorphism H → G′;
3. χ(H) ≥ χ(G′);
4. |pred_T(v)| ≤ θ for every v, and β <_T δ for every edge {β, δ} of H with β < δ.

**Fixed data.**
- ⟨(D_α, X_α) : α < λ⁺⟩ is an sd^{reg(λ)}_λ-sequence (LIT-D).
- I = (λ × λ) ⊔ {∗}. Fix bijections ψ: λ⁺ × I → λ⁺ and π: (λ⁺)³ → λ⁺. Cl is the club of limit δ < λ⁺ with
  ψ[δ × I] = δ and π[δ³] = δ.
- ⟨Y_j : j < λ⁺⟩ enumerates [λ⁺]^{≤θ} (using (λ⁺)^θ = λ⁺). f maps the successor ordinals into λ⁺ with every fibre
  unbounded.

**Coherent parameters.** For limit α, if X_α ≠ ∅ and c₀ := min X_α < min D_α, write c₀ = λ·b + q with q < λ, put
q(α) = q, b(α) = b and Data(α) = {x : c₀ + 1 + x ∈ X_α}. Otherwise q(α) = b(α) = c₀ = 0 and Data(α) = ∅.
- *Coherence.* If ᾱ ∈ acc(D_α), then D_ᾱ = D_α ∩ ᾱ, so min D_ᾱ = min D_α, and X_ᾱ = X_α ∩ ᾱ. So q, b and c₀ agree at
  ᾱ and α, and Data(ᾱ) ∩ y = Data(α) ∩ y whenever c₀ + 1 + y ≤ ᾱ.
- *The guard* (added after referee W1). Step i at α (below) is *guarded* if α_{i+1} ∈ Cl, c₀ + 1 + α_{i+1} = α_{i+1}
  (true once α_{i+1} ≥ (c₀ + 1)·ω), and u_i < α_{i+1} where u_i is defined. Under the guard every value x tested
  below is < α_{i+1}, so the test "x ∈ Data(α)" reads X_α only below α_{i+1}.

**The recursion.** By recursion on v < λ⁺ define pred_T(v), p(v), C_v and the set L_v of *hits* of v.
- *v = 0 or a successor.* C_0 = ∅, C_{γ+1} = {γ}, p(v) = 0, L_v = ∅. For v = γ + 1: if Y_{f(v)} ⊆ v is a chain of
  T↾v, pred_T(v) is its downward closure in T↾v; otherwise pred_T(v) = ∅. pred_T(0) = ∅.
- *v = α a limit.* p(α) = q := q(α).
  - *Skeleton.* If sup acc(D_α) = α, let d_α = acc(D_α); otherwise let d_α be a cofinal ω-sequence of successor
    ordinals. Enumerate d_α increasingly as ⟨α_i : i < o⟩.
  - *Hit chain.* By recursion on i < o define a node u_i or "abort", and, when i + 1 < o, a point α_i″ ∈ (α_i, α_{i+1}].
    For i + 1 < o let K^α_i = {ξ < α_{i+1} : ψ(ξ, ∗) ∈ Data(α)} if α_{i+1} ∈ Cl and c₀ + 1 + α_{i+1} = α_{i+1}, and
    K^α_i = ∅ otherwise (this does not use u_i); let α_i′ = min((K^α_i ∪ {α_{i+1}}) ∖ (α_i + 1)).
    - u_0 = b(α).
    - For limit i < o: if no earlier step aborted, u_i is the least v < α_i′ with {u_j : j < i} ⊆ pred_T(v). If
      there is none, or some earlier step aborted, step i and all later steps abort.
    - Step i = 1 + n with 1 ≤ i < θ, i + 1 < o, not aborted: let h^{α,i} be the relation h^{α,i}(τ) = w iff
      τ, w < α_{i+1} and ψ(π(u_i, τ, w), (n, q)) ∈ Data(α); if step i is not guarded or this relation is not a
      function, h^{α,i} = ∅. The *candidates* are the w ∈ ran(h^{α,i}) with w ≥ α_i′, u_i <_T w and p(w) ~_{G′} q.
      If there is a candidate, α_i″ is the least one; it is a hit, α_i″ ∈ L_α, and u_{i+1} = α_i″. Otherwise
      α_i″ = α_{i+1} and u_{i+1} = u_i.
    - Every other step i with i + 1 < o (i = 0, i ≥ θ, or aborted): α_i″ = α_{i+1}, and u_{i+1} = u_i if step i did
      not abort.
  - *Ladder.* C_α = acc(d_α) ∪ {α_i″ : i + 1 < o}.
  - *Tree.* Z_α is the set of the u_i defined with i < min(θ, o), and pred_T(α) is the downward closure of Z_α in
    T↾α.
- **H** has the edges {w, α} with α limit, w ∈ L_α ∩ N^{LHR}_α (computed from the final C⃗) and p(w) ~_{G′} p(α).

Every ingredient of steps ≤ i at α is computed from α_0, …, α_{i+1}, i, c₀, q(α), b(α), X_α ∩ α_{i+1} (by the guard)
and ⟨pred_T(u), p(u) : u < α_{i+1}⟩.

**Claim A (T is a tree order).** Z_α is a <_T-chain: a hit w has u_i <_T w, so u_{i+1} ∈ {u_i} ∪ cone(u_i), and at a
limit i, {u_j : j < i} ⊆ pred_T(u_i). Also pred_T(α) ⊆ α, since u_i < α_{i+1} < α or u_0 = b(α) < min D_α. The
downward closure of a chain of a tree is a chain, so by induction on v, <_T is a tree order. |pred_T(α)| ≤ |Z_α|·θ ≤ θ.

**Claim B (C⃗ is ⊑-coherent).** C_α is club in α, acc(C_α) = acc(d_α), and α_i″ is the only point of C_α in
(α_i, α_{i+1}]. Let ᾱ ∈ acc(C_α). Then d_α = acc(D_α) and ᾱ ∈ acc(D_α), so D_ᾱ = D_α ∩ ᾱ, d_ᾱ = d_α ∩ ᾱ and ᾱ_i = α_i
for i < otp(d_ᾱ). The coherent parameters agree. By induction on i < otp(d_ᾱ), K_i, α_i′, u_i, the abort status and
α_i″ agree at ᾱ and α: each is computed from the same data, the guard depends only on α_{i+1}, c₀ and u_i, and under
the guard only X_α ∩ α_{i+1} = X_ᾱ ∩ α_{i+1} is read, with α_{i+1} < ᾱ. Points of C_α at steps with α_i ≥ ᾱ are > ᾱ.
So C_ᾱ = C_α ∩ ᾱ.

**(1), (2), (4).** (1): LIT-LHR with κ = G = λ⁺ applies by Claim B, and H is a subgraph of G(C⃗) because
w ∈ N^{LHR}_α is required. (2) is the edge rule. (4): an edge {w, α} has w = α_i″ = u_{i+1} ∈ Z_α ⊆ pred_T(α);
|pred_T| ≤ θ by Claim A.

**Bookkeeping.** Every chain Y of T with |Y| ≤ θ has unboundedly many upper bounds: the successors v > sup Y with
Y_{f(v)} = Y. In particular every cone is nonempty.

**(3).** Suppose c: λ⁺ → θ′ is a proper colouring of H, where θ′ is an infinite cardinal with θ′ < χ(G′). (This
suffices: a proper colouring with fewer than χ(G′) colours gives one with max(its size, ℵ0) < χ(G′) colours.) Then
θ′ < χ(G′) ≤ ℵ_k, so θ′ = ω_j for some j < k, θ′ ≤ θ and θ′ ∈ reg(λ).
- For n < θ′, q < λ and u < λ⁺ put H_{n,q} = {v : c(v) = n, p(v) ~_{G′} q} and
  U_q(u) = {n < θ′ : sup{min C_v : v ∈ H_{n,q} ∩ cone(u)} = λ⁺}. If u <_T u′, then U_q(u′) ⊆ U_q(u). Call u
  *q-stable* if U_q(u′) = U_q(u) for every u′ ∈ cone(u).
- **Claim 1.** For every u and q there is a q-stable u* ∈ {u} ∪ cone(u). Otherwise build w_0 = u and w_ξ (ξ < θ′⁺)
  with w_{ξ+1} ∈ cone(w_ξ) and U_q(w_{ξ+1}) ⊊ U_q(w_ξ), taking upper bounds of chains of size ≤ θ′ ≤ θ at limits.
  Picking n_ξ ∈ U_q(w_ξ) ∖ U_q(w_{ξ+1}) gives θ′⁺ distinct elements of θ′. ∎
- **Hit functions and the club K.** For n ∈ U_q(u) put h_{n,q,u}(τ) = min{v ∈ H_{n,q} ∩ cone(u) : min C_v > τ}, which
  is defined for every τ and is > τ. Let K be the set of δ ∈ Cl such that h_{n,q,u}(τ) < δ for all u, τ < δ, n < θ′
  and q < λ with n ∈ U_q(u), and such that every chain Y ⊆ β of T with |Y| ≤ θ and β < δ has an upper bound below
  δ. K is club: below a given δ₀ there are at most |δ₀|²·θ′·λ ≤ λ values of the first kind and |δ₀|^θ ≤ λ^θ = λ
  chains, and λ < cf(λ⁺).
- **The guess.** Let X = {ψ(π(u, τ, w), (n, q)) : n ∈ U_q(u), h_{n,q,u}(τ) = w} ∪ {ψ(ξ, ∗) : ξ ∈ K}. Fix q < λ,
  b < λ⁺ and τ₀ < λ⁺. Put c₀ = λ·b + q, X′ = {c₀} ∪ {c₀ + 1 + x : x ∈ X}, ζ = max(τ₀, (c₀ + 1)·ω) and
  E = acc(K) ∩ (ζ, λ⁺). By LIT-D(b) with θ₀ = θ′ there is α with D_α ⊆ E, X_α = X′ ∩ α, cf(α) = θ′ and
  sup acc(D_α) = α. Call it α[q, b, τ₀]. Then:
  - min D_α > ζ ≥ c₀ = min X_α, so q(α) = q and b(α) = b;
  - d_α = acc(D_α) ⊆ E and o ≥ cf(α) = θ′, so every step i = 1 + n with n < θ′ has i + 1 < θ′ ≤ o and i < θ;
  - *correct decoding:* every α_{i+1} lies in K ⊆ Cl and above (c₀ + 1)·ω. So once u_i < α_{i+1} (Claim 2), step i
    is guarded, K^α_i = K ∩ α_{i+1}, and h^{α,i} = h_{n,q,u_i} ∩ (α_{i+1} × α_{i+1}) if n ∈ U_q(u_i), and ∅
    otherwise;
  - α_{i+1} ∈ acc(K), so α_i′ = min(K ∖ (α_i + 1)) ∈ K ∩ (α_i, α_{i+1});
  - min C_α = α_0″ = α_1 > τ₀.
- **Claim 2 (goodness).** Let b be q-stable and α = α[q, b, τ₀]. For every i < θ′: no step ≤ i aborts;
  u_i ∈ {b} ∪ cone(b); u_i < α_i for i = 0 and for successor i, and u_i < α_i′ for limit i, so u_i < α_{i+1}.
  Moreover, for every n ∈ U_q(b), step i = 1 + n produces a hit w ∈ H_{n,q} with {w, α} ∈ E(H). Hence
  c(α) ∉ U_q(b). Also b <_T α and p(α) = q.

  *Proof,* by induction on i < θ′.
  - i = 0: u_0 = b < min D_α ≤ α_0.
  - i = j + 1: u_i ∈ {u_j, α_j″}, α_j″ < α_{j+1} = α_i for a hit, and u_j < α_{j+1} = α_i. So u_i < α_i < α_i′.
  - Limit i: Y = {u_j : j < i} is a chain in {b} ∪ cone(b), contained in α_i, of size < θ′ ≤ θ. Since α_i′ ∈ K and
    α_i < α_i′, Y has an upper bound below α_i′. So u_i exists, u_i < α_i′, and u_i ∈ cone(b).
  - The hit at i = 1 + n with n ∈ U_q(b). By stability n ∈ U_q(u_i); let h = h_{n,q,u_i}. Since u_i, α_i′ < α_{i+1} ∈ K,
    α_i′ < h(α_i′) < α_{i+1}, so h(α_i′) is a candidate and a hit occurs. By correct decoding α_i″ = h(τ′) for some
    τ′ < α_{i+1}. If τ′ < α_i′, then u_i, τ′ < α_i′ ∈ K would give h(τ′) < α_i′ ≤ α_i″. So τ′ ≥ α_i′, and
    min C_{α_i″} > τ′ ≥ α_i′ > α_i ≥ sup(C_α ∩ α_i″), because α_i″ is the only point of C_α in (α_i, α_{i+1}]. For
    i ≥ 1, min C_α = α_1 ≤ α_i < α_i″, so sup(C_α ∩ α_i″) ≥ min C_α. Hence α_i″ ∈ N^{LHR}_α ∩ L_α,
    p(α_i″) ~ q = p(α), and {α_i″, α} ∈ E(H). Since α_i″ ∈ H_{n,q}, c(α) ≠ n. And u_{i+1} = α_i″ ∈ cone(b).
  - Step i = 1 + n with n ∉ U_q(b) = U_q(u_i): h^{α,i} = ∅, so u_{i+1} = u_i.
  - Finally b = u_0 ∈ Z_α ⊆ pred_T(α). ∎
- **Claim 3 (a colouring of G′).** Build a ≤_T-increasing ⟨a_ξ : ξ < λ⟩: a_0 = 0; a_{ξ+1} ∈ {a_ξ} ∪ cone(a_ξ) is
  ξ-stable (Claim 1; labels q are the vertices ξ of G′); at limit ξ, a_ξ is an upper bound of the chain
  {a_η : η < ξ}, of size ≤ |ξ| ≤ θ. Put b_ξ = a_{ξ+1} and α_{ξ,τ₀} = α[ξ, b_ξ, τ₀]. Since θ′ < cf(λ⁺), some colour
  g(ξ) < θ′ equals c(α_{ξ,τ₀}) for unboundedly many τ₀, and g(ξ) ∉ U_ξ(b_ξ) by Claim 2. If ξ < ζ are adjacent in G′,
  then b_ξ ≤_T b_ζ, and the α_{ζ,τ₀} with colour g(ζ) lie in cone(b_ζ) ⊆ cone(b_ξ), have label ζ ~ ξ and
  min C > τ₀. So g(ζ) ∈ U_ξ(b_ξ) ∌ g(ξ). So g: G′ → θ′ is proper, against θ′ < χ(G′). ∎

This proves (3) and Lemma 10.1. ∎

### 10.3 Theorem W

**Theorem 10.2 (Theorem W; V = L). PROVED modulo LIT-D, LIT-LHR and (Sh); refereed (W1, W2).** For all k ≥ m ≥ 1,
χ(A(ω_k, ω_m)) ≥ ℵ_m. Hence ℵ_m ≤ χ(A(ω_k, ω_m)) ≤ ℵ_{m+1}, the upper bound by [D, Lemma 8.5(a)] and 2^{ℵ_m} = ℵ_{m+1}.

*Proof.* Fix m.
- **Base.** G_m = Γ_m from (Sh), with χ(G_m) = ℵ_m. The EH map gives R_m: G_m → A(ω_m, ω_m).
- **Step k → k + 1 (k ≥ m).** In L, □_{ω_k} holds and GCH gives the three cardinal equalities of Lemma 10.1 for
  λ = ω_k, θ = ω_{k−1}. Lemma 10.1 with G′ = G_k gives G_{k+1} on ω_{k+1}, p_k: G_{k+1} → G_k and T, with
  χ(G_{k+1}) ≥ χ(G_k) ≥ ℵ_m. (CI) with κ = ω_k and θ = ω_{k−1} < cf ω_k gives injections coherent along T. (R) with
  ν = ω_m and Φ = R_k ∘ p_k gives R_{k+1}: G_{k+1} → A(ω_{k+1}, ω_m).
- Hence χ(A(ω_k, ω_m)) ≥ χ(G_k) ≥ ℵ_m for every k ≥ m. ∎

The hypotheses used for each k ≥ m are □_{ω_k}, 2^{ℵ_k} = ℵ_{k+1}, ℵ_k^{ℵ_{k−1}} = ℵ_k and
ℵ_{k+1}^{ℵ_{k−1}} = ℵ_{k+1}, plus the base graph. The case m = 1 also follows from [E, Thm 6.3]
(χ(A(ω_n, ω)) = ℵ1 in L) and monotonicity in ν. The case k = m is the Erdős–Hajnal universality of EH(ω_m, ω) applied
to Shelah's graphs ([D, Remark 8.8.3]).

**Remark 10.3 (independence at regular widths). PROVED modulo the inputs of 10.2 and [EsHa24]; recorded in our working
notes.** In the Eskew–Hayut model, which satisfies GCH [E, §2], χ(EH(ω_m, ω)) = ℵ1, so χ(A(ω_{m+1}, ω_m)) ≤ ℵ1 by
[D, Lemma 8.5(b)]. In L it is ≥ ℵ_m by Theorem 10.2. So for every m ≥ 2, **ZFC + GCH does not decide
χ(A(ω_{m+1}, ω_m))**, relative to a huge cardinal. For example, χ(A(ω_3, ω_2)) is ≤ ℵ1 there and ≥ ℵ2 in L. This
parallels Komjáth's independence of χ(EH(ω_2, ω)) [Ko92], as reported by Eskew–Hayut (we have not read [Ko92]).

**What Theorem W does not give.** By [D, Lemma 8.5(b)], restriction to the first ω_k coordinates gives
χ(A(ℵ_ω, ω_m)) ≤ χ(A(ω_k, ω_m)), an upper bound. A lower bound at ℵ_ω needs one graph that serves all the widths at
once; Theorem W gives none, and (K) in L remains open.

## 11. Open questions

The numbering continues (Q1)–(Q8) of [D, §9] and (Q9)–(Q16) of [E, §9].
- **(Q17) (K) in L.** Does (K) hold at ℵ_ω in L? By Remark 8.3, ¬(K) in L would follow from SCP_m⁺ in L (for every
  m ≥ 1 and one family of ⊑-coherent C-sequences in L), a simultaneous ♦ at the characteristic functions of
  internally approachable models. Does condensation in L give it? A natural source of the C-sequences would be
  fine-structural ("square with built-in diamond"), which we have not examined.
- **(Q18) The label layer in L.** Theorem D settles the L[K] half of this question: χ(N_{ℵ_ω}) = ℵ_{ω+1} in L[K],
  through the graph H^{(ω)} of §9, which satisfies (A) and has χ(H^{(ω)}) > ℵ_ω in L[K][G] (the graphs
  H^{(m)} have χ ≤ ℵ_{m+2}, Remark 8.4). So the possible obstruction "each χ(A(η, ν)) < η ⇒ χ(N_η) ≤ η" is
  refuted in L[K], and it is not a theorem of ZFC + GCH. Is χ(N_{ℵ_ω}) > ℵ_ω in L ([D, (Q2)])? As for (K), Q adds
  new subsets of ω_2, so Theorem D does not come down to L. Read as in Remark 8.3, the proof of Theorem 9.6 would
  give it from SCP_ω (the conclusion of Lemma 9.2) in L, for one family of ⊑-coherent C-sequences in L; this
  reading was not refereed.
- **(Q19) The reply layer** ([D, (Q3)]). In L[K], where Row wins the label layer (Corollary 9.8), can Row also
  beat the replies in 𝔊_{ℵ_ω}? Can the construction of [Elc26] be run over such a ground instead of L?
- **(Q20) Cofinality ω1.** (K), the row game and Theorem B are set up for singular cardinals of countable cofinality.
  Is there an analogue of Theorem 1.1 at ℵ_{ω1}, with ω1 blocks of coordinates, and what would it mean for #1175 at
  ℵ_{ω1+1} (compare [E, §4] and (Q16))?
- **(Q21) Small ν in L[K].** Is χ(A(ℵ_ω, ω_2)) > ℵ0 in L[K]? (It holds in the model of Theorem C, §1.4: our own
  earlier result, not reproduced here, in a different model.) What are the exact values of χ(A(ℵ_ω, ω_n)) in L[K]?

## 12. Novelty (as far as we found)

- **Theorem 1.1.** As far as we found, there is no earlier model in the literature in which ℵ_ω is a strong limit and
  χ(A(ℵ_ω, ν)) ≥ ℵ1 for some ν < ℵ_ω (question (K) is posed only at strong limits; models in which ℵ_ω is not a strong
  limit were not considered). The first such models, as far as we found, are Theorem C (ours, not reproduced; §1.4) and
  Theorem 1.1. Theorem 1.1 is, as far as we found, the first model in which χ(A(ℵ_ω, ν)) is unbounded below ℵ_ω.
  - *Sources searched:* the reading recorded in [D, §10] and [E, §10] (among them Sh:347; Komjáth 1992, 2002, his 2011
    survey and his Erdős–Hajnal problem list; Eskew–Hayut; Lambie-Hanson–Rinot; Rinot 2013 and 2015), and two targeted
    arXiv searches by the final referee R10, which found no earlier model of either kind.
  - *Not checked:* work of Komjáth, Hajnal or Shelah that is not on arXiv. An expert check (for example by
    Lambie-Hanson, Rinot or Komjáth) is advised before any announcement. The claim is unverified, not refuted.
- **Theorem D.** The claim is restricted to models in which ℵ_ω is a strong limit. Without that, it is false: in ZFC,
  N_{ℵ_ω} contains a clique of size 2^{ℵ0} (take f_x, x ∈ 2^ω, with value ⌜x↾(n+1)⌝ on the n-th block of a partition
  of ℵ_ω into blocks of size < ℵ_ω), so after adding ℵ_{ω+1} Cohen reals to L, χ(N_{ℵ_ω}) = χ(EH(ℵ_ω, ω)) = ℵ_{ω+1}
  (R13). As far as we found, L[K] is the first model in which ℵ_ω is a strong limit (here GCH holds) and
  χ(N_{ℵ_ω}) > ℵ_ω, that is, χ(EH(ℵ_ω, ω)) = ℵ_{ω+1}. No separate search was made. Under GCH, a model with χ(N_{ℵ_ω}) > ℵ_ω has ¬(K) at ℵ_ω
  ([D, Thm 8.6]), so χ(A(ℵ_ω, ν)) is unbounded below ℵ_ω there, and the search for Theorem 1.1 covers such GCH
  models; models without GCH were not searched for. The same caveats apply.
- **Methods, credited.** Todorcevic's walks on ordinals and the coherence of ρ and ρ̄ [To87]; the C-sequence graphs
  of Lambie-Hanson and Rinot and their colouring lemma [LHR17]; Jensen's □ [Je72]; adding □ and coherent C-sequences
  by initial segments with strategic closure, (M, P)-generic conditions and internally approachable models, all
  standard; the reduction of lower bounds to homomorphisms into A(μ, ν), and the label layer, from [D] and [E]. The
  architecture (Theorem B on the ω-sequence of ρ-trees, the aligned pullback H^{(m)} and the principle SCP_m⁺; for
  Theorem D, the pullback H^{(ω)}, the staircase of stable triples, the diagonal ladder and SCP_ω) is ours as far as
  we found.
- **Theorem W.** New as far as we found for k > m. The case m = 1 follows from [E, Thm 6.3], and the case k = m from
  Shelah's graphs ([D, Remark 8.8.3]). Its ingredients are Rinot's sd^{reg(λ)}_λ [Ri14], the LHR lemma [LHR17],
  Shelah's graphs [Sh:347] and the tree-lifting scheme of [E, §6]. No separate literature search was made for it.
- **Remark 10.3** parallels Komjáth's independence result for χ(EH(ω_2, ω)) [Ko92].

That is a search, not a proof of priority.

## 13. INDEPENDENT REVIEW

All referees were Claude agents, run blind (they saw the working notes, not the earlier verdicts, unless stated),
read-only and without web access unless stated. R2's model is not recorded in our notes; all the others were Claude
Opus 5.5. R11 refereed this README and submission.txt before §9 was added; none of the others saw this README.

| Referee | Scope (numbering of this note) | Verdict | Fixes applied |
|---|---|---|---|
| R1 | Lemma 4.1, Theorem 4.2, LIT-ρ as quoted, Remark 8.4 (cliques), and obstructions not reproduced here | every PROVED item correct; Theorem B holds modulo LIT-ρ | cosmetic only |
| R2 | the height lemma behind Remark 4.3, the pullback argument behind 7.2(a), and upper bounds | every PROVED item HOLDS | one simplification, in a part not reproduced here |
| R3 | the height-vector analysis: a freezing claim (not reproduced), the ω-limit lemma (Lemma 5.4) | core items HOLD; side remarks FIXABLE or FAIL | the failing side remark is not used here; a one-line summary of freezing in Remark 4.3 was false as stated and has been deleted (R11) |
| R4 | Lemmas 5.1–5.4, Transfer (5.2), the raising theorem behind 5.5(b) | every PROVED item HOLDS | four wording fixes |
| R5 | Lemma 5.5, cone stability and the reduction at cofinality ω | HOLDS | three fixes (initial condition, θ and nice names, product unchanged) |
| R6 | the countable-cofinality model (Theorem C, §1.4, not reproduced); its preservation lemma is the argument of Lemma 6.2 | HOLDS; one lemma FIXABLE, fixed | an unsatisfiable clause dropped; wording |
| R7 | red team of the sketch at cofinality ω_m | plausible, no fatal flaw | only Q_{<m} fits inside M; the "C_{t(i)} undecided" step replaced by the case 1/case 2 dichotomy; the block made concrete |
| R8 | Lemmas 6.1–6.3, Theorem 6.4 | 6.1–6.3 HOLD; 6.4 FIXABLE, fixed | F1: r updated in case 1 too (a real gap in the capture step); F2: task indexing, so that every task is handled; F3: the top at coordinate m raised strictly |
| R9 | Lemma 5.6, Lemma 7.1, Theorem 7.2, Theorem 1.1; every ρ-walk checked by hand | HOLDS; Lemma 5.6 FIXABLE as stated, HOLDS as used | the finite-tail hypothesis (iii) of 5.6; A consists of restrictions h_v↾I_m |
| R10 | final adversarial referee of the whole chain (§§4–8) | **PROVED modulo the two citations**, both checked at the source and used within their hypotheses | four wording fixes (below) |
| W1 | Lemma 10.1 and Theorem 10.2, against the sources of LIT-D and LIT-LHR | correct after one real gap is repaired | the decoding guard in Claim B (a real gap); a false, unused inequality in Claim 2; the clause of LIT-D used for λ = ω_1 |
| W2 | fresh referee of the repaired Claim B and the guard | all five items HOLD | wording |
| R11 | this README (§§1–8 and 10–15 of the present numbering) and submission.txt, read as a paper; LIT-LHR and LIT-D checked in the arXiv TeX sources | **READY AFTER FIXES**: §§4–8 and Theorem W hold as written, modulo the cited inputs; no gap in a load-bearing step | five required fixes and several optional ones, all applied (below) |
| R12 | Theorem D in our working notes (here §9: Lemma 9.1, Lemma 9.2 (SCP_ω), Lemmas 9.3–9.5, Theorem 9.6, Theorem D, Corollary 9.8) | **correct**: every PROVED item HOLDS, modulo LIT-ρ, LIT-LHR and the cited refereed inputs; no failing step | seven fixes, all applied (below) |

**R10 in more detail.** R10 read the notes behind §§4–8 and checked them by hand before reading the earlier referee
records. It read [To87, §2] in an OCR copy. Its record says that it read LIT-LHR in the arXiv e-print source of
[LHR17], but the web use it lists is four fetches (the abstract page and the PDF of arXiv:1708.06929, and two arXiv
searches), so the record does not settle which form of [LHR17] it read (R11 noted this). LIT-LHR has since been
checked in the TeX source by W1 and by R11 (§3). R10 checked in particular: the
Transfer Lemma; preservation for Q and its independence from P (P is forced over L[K]); the fusion of Theorem 6.4,
the N-point inequality and capture; all ρ-computations of §7 (ρ(y*, b*) = ρ(y*, w_0) = ρ(y*, α) = 0,
ρ(w_ν, w_λ) < ω_{m+1} including the tail {b*, w_0, …}, and ω_m + 1 + ν + 1 = tp(C_α ∩ x_ν) ≤ ρ(x_ν, α) < ω_{m+1});
Theorem B with the agreement bound; and cone stability, the definability through ζ* and ◁, and the colour step.
R10 lists two wording fixes, both applied here: Q_i is not identified with LHR's P(ω_{i+1}, ω) (Definition 6.0), and
the captured points are t_ζ with ζ ≥ 1 (Theorem 6.4(c)–(d)). Two editorial fixes made with them are also applied:
the stage indexing of the fusion is cleaned (stage 0 is an initialisation, and stage ζ ≥ 1 handles task a_ζ, where
a_ζ is read off ζ′ with ζ = 1 + ζ′), and a stale line of the notes calling everything a SKETCH is dropped.

**R11 in more detail.** R11 read this README in full as a self-contained paper, before §9 was added, and checked
submission.txt against it. Web use: three arXiv fetches; the PDF of 1708.06929 was unreadable, and the e-print TeX
sources of 1708.06929 [LHR17] and 1105.2944 [Ri14] were read. [To87] was not read at the source. R11 checked in
particular: all three ranges of ζ and the recursion in Theorem 4.2; Lemma 5.3(c)–(d); Lemma 5.6 as restated; the
(M, Q)-genericity, the capture and step 5 (min C_{t_ζ(i)} = γ + 2) of Theorem 6.4; the ρ-computations, the
definability through ζ* and the colour step of §7; and Lemma 10.1 modulo LIT-D and LIT-LHR. Required fixes, all
applied: (1) the "freezing" sentence of Remark 4.3 was false as stated (C_{α+1} = {α} gives ρ(α, α + 1) = 0, so
α ∈ pred_i(α + 1)) and unused; it is deleted. (2) The countable-cofinality model was mentioned without a label, against
the novelty claim; it is now labelled as our own earlier Theorem C (§1.4), and §12 and the submission say that the
first such models, as far as we found, are Theorem C and Theorem 1.1. (3) The repository line of submission.txt is a
placeholder, filled at publication. (4) §7 used "M′_ξ ∩ X nonempty", which Theorem 6.4(a) does not state; the
surjections are now padded by (1, 0̄). (5) SCP_m⁺ is now defined in §2 as the conjunction of (a)–(d). Optional
fixes applied: Lemma 5.5 needs no (H□), and Remark 8.3 and §15 no longer say so; Remark 10.3 says "≤ ℵ1"; §15 says
"Lemmas 6.1–6.3 and Theorem 6.4", adds Lemma 7.1, and notes that 5.1(c) uses GCH; Lemma 5.3(c) has its parentheses;
the LHR neighbour sets are written N^{LHR}_β and N^{LHR,i}_β, to avoid the clash with N_η; h_u in the proof of
Theorem 4.2 is renamed s_u; the OCR form of ρ̄ is shown to agree with §2; "suitable" is defined in §3; the tasks of
Theorem 6.4 are tagged and its stage 0 is reworded; §1.4 says that the height vector agrees with χ_M on I_m; and the
provenance of the LHR reading is clarified (above and in §3). The other notation clashes that R11 lists (θ, χ, η, K,
D, A, G, P, ζ, p) are left as they are; each is fixed within its section.

**R12 in more detail.** A blind referee of Theorem D in our working notes (1 Jan 2027; Claude Opus 5.5, read-only,
no web; given only the file paths and the points to attack). Verdict: correct; every PROVED item HOLDS modulo LIT-ρ,
LIT-LHR and the cited refereed inputs; no failing step. Its fixes, all applied in §9: the N-points at fresh points
are argued through sup(C_{χ(i)} ∩ t_ζ(i)) ≤ top_ζ(i) < min C_{t_ζ(i)}; stage 0 of Lemma 9.2 handles no task, and this
is harmless; the name Ȧ in 9.2(e) is a nice name; Lemma 9.3 is Lemma 7.1 with the colours restricted to k < ω_n;
the staircase tops must increase strictly (so Lemma 9.3(b) always attaches); p_0 lies in M′^{(1)}, not necessarily
in M′_0 (the M′_ν need not be elementary); and the upper bound χ(N_{ℵ_ω}) ≤ ℵ_{ω+1} uses GCH. R12 checked explicitly:
Q_{≤n} ⊆ M_ν for ν ∈ B_n; that the bookkeeping of block n covers M^{(n+1)}; that no hidden strategic closure is used;
that the top of coordinate i is χ(i), of cofinality ω_i (the models are discontinuous at the ω_n, which is
harmless); the ρ-bounds of the staircase; that level-n stability is used only inside the T_{n+1}-cone above y*_n;
the walks of Lemma 9.5; h_α = χ; that α lies in every stable class; that adjacency is needed only at i ∈ I_n; that
the colour of α lies in some U*_n ⊆ ω_n; and the bound χ(N_{ℵ_ω}) ≤ ∏_n χ(A(ℵ_ω, ω_n)) ≤ ℵ_{ω+1}. R12 read the
working notes, not this README.

**R13.** A blind referee (Claude Opus 5.5, read-only, no web) read §9 in this form, and the fixes to R11's report
against the earlier text. Every statement of §9 HOLDS (Lemmas 9.1–9.5, Theorems 9.6–9.7, Corollary 9.8; the
staircase, the ladder of type ℵ_ω, the level-by-level capture, h_α = χ and the upper bound checked by hand; [E, Cor 8.3]
checked against [E]). R11's fixes R1–R5 are done correctly and introduce no new error. Its one required fix: the novelty
claim for Theorem D must be restricted to models in which ℵ_ω is a strong limit (§12, applied). Optional fixes applied:
Lemma 9.1 also names LIT-ρ; the remark on χ(N_{ℵ_ω}) ≥ ℵ1 in §15.

**Writer's changes in §9.** §9 was written after R11's report, from the working notes of Theorem D as refereed by R12,
and then refereed by R13 in this form. The writer's changes there: (A) for H^{(ω)} is proved directly, as in Theorem 7.2(a)
(the notes cite an earlier refereed section); Lemma 5.6 is spelled out for m = 0; Lemma 9.3(b) begins and ends by
attaching, which gives the strict increase of the staircase tops; the tasks are tagged and the surjections padded, as
in §6 and §7; the fresh points of Lemma 9.2 use ladders with minimum γ + 2, as in Theorem 6.4; the genericity and
capture tasks range over all p ∈ Q_{≤n}; the stage-0 condition r_0 is chosen below q with tops ≥ g. Outside §9, the
changes made after R11's report are R11's fixes (listed above), the updates for Theorem D in §§1, 11–15, the reading
of the proof in (Q18), and "a nice Q-name" in Theorem 6.4(d) (parallel to R12's fix). The rest of the README was
written from the notes and the reports, and then refereed by R11 as a whole. The writer's changes in it, made before
R11, are: step 5 of the fusion in 6.4 chooses the ladder so that min C_{t_ζ(i)} > g_ζ(i) explicitly (the notes say "an
ω-sequence above top(r)(i)"; the N-point claim needs the strict inequality); the bookkeeping of §7 uses surjections
onto parts of X, with tagged tasks (padded by (1, 0̄) after R11); Remark 5.1′ on ρ inside conditions; the interval
extensions in Definition 6.0; Lemma 5.6 stated with acc(D) and the finite tail explicitly; Remark 8.4's bound
χ(H^{(m)}) ≤ ℵ_{m+2} (a side remark of the red team claims ℵ_{m+1} "by the colouring number"; we see no argument for
that, since the lower neighbours of v range over pred_{m+1}(v), of size up to ℵ_{m+1}; it is not used); Corollary
8.2(b); and the reading of the proof in Remark 8.3. These are AI reviews; **no human has checked this package.**

## 14. Authorship and AI disclosure (WHAT IS MINE)

The results and proofs labelled here as ours were found and written by Claude agents (Anthropic: Claude Opus 5.5)
working in Claude Code. Nacho Mascort directed the work. The referees were Claude agents as listed in §13. **No human
has verified any of it.**

**Ours:** Theorem 4.2 and Lemma 4.1 (from LIT-ρ), Remark 4.3; Lemmas 5.3–5.6 and the use of the Transfer Lemma;
Definition 6.0 as used, Theorem 6.4; Lemma 7.1 and Theorem 7.2; Theorem 1.1 and Corollary 8.2; Definition 9.0,
Lemmas 9.1–9.5, Theorem 9.6, Theorem 9.7 (Theorem D) and Corollary 9.8 (with the cited inputs); Lemma 10.1, Theorem
10.2 and Remark 10.3. Theorem C (§1.4) is also ours; it is not reproduced. The fixes listed in §13 are the
referees'.

**Standard, not claimed:** Lemma 5.1, Lemma 5.2, Lemmas 6.1–6.2 (routine strategic-closure and chain-condition
arguments), the facts listed in §2 under *Forcing conventions*.

**Not ours:** Todorcevic's ρ and ρ̄ and their properties [To87]; the LHR graphs and Lemma 2.11 [LHR17]; Rinot's sd
and his Theorem D [Ri14] (not our Theorem D); Shelah's graphs [Sh:347]; Jensen's □ [Je72]; the Eskew–Hayut model
and graph theorem [EsHa24]; Komjáth's independence result [Ko92]; elcontemplador's lower-bound mechanism [Elc26];
the results of [E] used in Corollary 9.8; and everything credited in [D] and [E].

**Writing.** This text was written by Claude Opus 5.5 from the working notes and the referee reports, with the
referees' fixes applied.

## 15. How to check, and scope

**What to check first.**
- **Theorem 4.2:** the recursion a_j ≤ ℵ_i + 1 + a_{j−1}, and the use of (2.5) at coherent coordinates.
- **Lemma 5.3(c)–(d):** that the walk from a shifted block never uses the old ladder C_w.
- **Lemma 5.6:** the ρ-bound when ν is finite (the finite tail of D).
- **Theorem 6.4:** why Q_m is fused with Q_{>m}; the case 1/case 2 dichotomy, with r := r′ in both cases; the N-point
  inequality (†); capture through the projection of K onto Q_{<m}.
- **Lemma 7.1:** a decreasing chain of length ω_{m+1} against ω_m colours; g_λ < ω_{i+1} at limits.
- **Theorem 7.2(b):** large-min-C cofinality of A (raise, then stability); p_λ ∈ M′ through ζ*; h_α = χ on I_m;
  ω_m < ρ(x_ν, α) < ω_{m+1}; the colour step.
- **§8:** that A(ℵ_ω, ω_{m+2}) is literally the same graph in L[K] and L[K][G].
- **Lemma 9.2 (SCP_ω):** Q_{≤n} ⊆ M_ν for ν ∈ B_n; that every element of M^{(n+1)} is a task of block n; that the top
  of coordinate i is χ(i), of cofinality ω_i; the N-point inequality (†); capture through the projection of K onto
  Q_{≤n}.
- **Lemmas 9.3–9.5 and Theorem 9.6:** level-n stability for n = 0 (Lemma 5.6 at m = 0); the staircase bound
  ρ(y*_n, α_0) < ω_{n+1}; the walks of Lemma 9.5(b)–(d); h_α = χ at every i ≥ 1; α in every stable class;
  lev(x_ν, α) ≥ n + 1, so that adjacency is needed only on I_n; the colour of α lies in some U*_n.
- **The smallest case m = 1:** I_1 = {2, 3, …}, Q_{<1} is trivial, the models have size ℵ1, the edges of H^{(1)}
  have ω_1 ≤ ρ < ω_2, and the target is A(ℵ_ω, ω_3).

**Scope.**
- **ZFC + □_{ℵ_ω}, modulo LIT-ρ:** Lemma 4.1, Theorem 4.2, Remark 4.3.
- **ZFC:** Lemma 5.1(a), (b) and Lemma 5.2 (Lemma 5.1(c) uses GCH); Lemmas 5.3–5.6 for P over any ground.
- **Over L, from Con(ZFC):** Lemmas 6.1–6.3 and Theorem 6.4, Lemma 7.1, Theorem 7.2, Theorem 1.1, Corollary 8.2(a);
  §9, Theorem D and Corollary 9.8 (the latter also modulo [E, Lemma 8.2, Cor 8.3]).
- **From a huge cardinal:** Corollary 8.2(b), Remark 10.3.
- **V = L:** Theorem 10.2, modulo LIT-D, LIT-LHR and (Sh).
- **Sketch only:** none of the above. The link from the row game to a killer of η⁺ stays a SKETCH of [D, §7.4].
- **Left out, though refereed in our notes:** Theorem C, the countable-cofinality model (§1.4); the analysis of the
  height vectors of a fixed □-sequence beyond Remark 4.3; the raising theorem for the generic □ (only its construction
  is used, in Lemma 5.5(b)); the obstructions at the singular width (bounded drift, cofinal agreement sets, the closed
  LHR thread route and block avoidance). (A ♦ argument for χ(N_{ℵ_ω}) ≥ ℵ1 in the notes is superseded: in ZFC,
  N_{ℵ_ω} has a clique of size 2^{ℵ0}, R13.) All HOPE items of the notes are left out.
- No Lean formalisation. No human check. **Nothing here settles #1175.**

## References

- [Bu99] Some of Paul's favorite problems, booklet circulated at the conference "Paul Erdős and his mathematics",
  Budapest, July 1999, item 7.92.
- [D] Our second follow-up: "Erdős Problem #1175, partial results (second follow-up to uepndq): the
  singular-successor case at κ = ℵ1, reductions and obstructions", EPAD submission zkbsha,
  https://github.com/NachoSEO/erdos-results/tree/main/p1175d.
- [E] Our third follow-up: "Erdős Problem #1175, partial results (third follow-up to uepndq): reflection for
  Prikry-type forcings, the column spectrum, a first step in L, and obstructions to hosts at κ = ℵ1", EPAD
  submission 92uv72, https://github.com/NachoSEO/erdos-results/tree/main/p1175e.
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research draft,
  31 Dec 2026, github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd.
- [EsHa24] M. Eskew, Y. Hayut, Dense ideals, arXiv:2410.14359 (v1, 2024).
- [Je72] R. B. Jensen, The fine structure of the constructible hierarchy, with an appendix by J. Silver, Ann. Math.
  Logic 4 (1972), 229–308.
- [Ko92] P. Komjáth, The chromatic number of some uncountable graphs, in: Sets, Graphs and Numbers, Colloq. Math.
  Soc. János Bolyai 60, North-Holland, 1992, 439–444 (cited as reported by [EsHa24]; not read by us).
- [LHR17] C. Lambie-Hanson, A. Rinot, Reflection on the coloring and chromatic numbers, arXiv:1708.06929;
  Combinatorica 39 (2019), 165–214.
- [Ri14] A. Rinot, The Ostaszewski square, and homogenous Souslin trees, arXiv:1105.2944; Israel J. Math. (2014).
- [Sh:347] S. Shelah, Incompactness for chromatic numbers of graphs, in: A Tribute to Paul Erdős, Cambridge Univ.
  Press, 1990, 361–371.
- [To87] S. Todorcevic, Partitioning pairs of countable ordinals, Acta Math. 159 (1987), 261–294.
- Our earlier work: EPAD uepndq (DOI 10.5281/zenodo.25843110; github.com/NachoSEO/erdos-1175-shift-graphs).
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`.

## License

- **Text** (this README): MIT License, Copyright (c) 2026 Nacho Mascort. See [`LICENSE`](LICENSE).
- **Code:** there is no code in this package.
- **Formal Conjectures excerpt** (the quoted `erdos_1175` statement): Copyright 2026 The Formal Conjectures Authors,
  Apache License 2.0.
