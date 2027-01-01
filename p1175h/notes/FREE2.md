# FREE2.md: phases 2–3 — I1, Theorem M and OPP3 §F at every singular; F.4 at cf-ω fixed points; R^x in the X-slot

Started 1 Jan 2027, 15:13 CET. Text only; no web; no code run. Labels: **PROVED** (complete argument here or a
cited refereed one, self-checked; blind referees F2 in §E and F3 in §H: no downgrades), **SKETCH**, **HOPE**. Continues FREE.md (=[FR]).
Sources: [G] = p1175guess/GUESS.md (Theorem 1.1); [U] = p1175U/U.md; [COF] = p1175cof/COF.md (§2, §§10–13);
[O] = p1175opp/OPP.md (§§1–2); [O3] = p1175opp/OPP3.md (P1–P3, Q2, §F); [TOWER] = p1175glob/TOWER.md (§10).
The reply layer itself and fixed points of uncountable cofinality are not treated.

## 0. Summary

| item | statement | label |
|---|---|---|
| Theorem T.1 | [G] Theorem 1.1 (I1) at every singular η, via [COF] Thm 2.1/Lemma 2.3; Tr checked at cf η > ω | PROVED modulo [COF] §2 and [U] |
| Cor T.2 | "for every υ Row wins 𝔖^{υ,T,W}_{CT}" ⇒ killer of η⁺, any cofinality; [FR] F.8(b)'s full-game bullet no longer SKETCH at cf η > ω | PROVED modulo T.1 |
| Lemma B.1 | a *cardinal design* for η exists iff no weakly inaccessible cardinal lies below η | PROVED |
| Lemma B.2, Thm B.3 | Theorem M at ℵ_δ: sparse♯ always; plain sparse when a design exists | PROVED |
| Lemma B.2(c) | with a weakly inaccessible κ < η, a sparse family with no CT transversal | PROVED |
| Cor B.4, Prop B.5 | Cor M.1, [O3] P1, P1′, P2, P3, P3′ at every singular η (with the same proviso) | PROVED |
| §C | [O3] F1–F4 at every non-fixed-point ℵ_δ: F2, Lemma F3 (chain W(ν)), anti-tag decoder, Q2 | as in [O3]: window part PROVED, (Stat)/(Sp) SKETCH, (W) SKETCH |
| Lemmas D.1–D.3 | windowed rows at fixed points: (A″); alignment lemma; arm windows ≤ ℵ_m | PROVED |
| Prop X.1, Cor X.2 (§F, phase 3) | R^x in the X-slot X_{x⁺} = P^x × R^x at cf-ω fixed points of 𝔻4 costs nothing (profile; (LI1) is all [TOWER] §§4, 9, 10, 12 use of X_x); the fixed-row win passes C(x⁺) ∗ A(x⁺); D.5(c) in both versions of 𝔻4 | PROVED modulo D.4's list and [TOWER] as cited |
| Prop G.1 (§G) | D.4 uses neither (SL^T) nor level-exact windows; [TOWER] 14.5(1)–(2) do not affect the arms (D.1 colours H″_b, misaligned included); by-product: the (SL^T) bound on T^π-targets for D.3's rows | PROVED |
| Theorem D.4, Cor D.5 | [FR] Theorem F.4 at every fixed point of countable cofinality that is not a limit of weakly inaccessibles, in [COF] 13.4/13.17's models and in 𝔻4 over L⁻ ([TOWER] 10.4, 10.8) | PROVED modulo F.4's inputs, [COF] 13.4/13.17's proofs and [TOWER] 10.3/10.7 |

**Bottom line.**
- I1 holds at every singular η: "Opponent has no w.s. in 𝔊^{T,W}_η" suffices for the killer of η⁺.
- Theorem M and its corollaries hold at every singular η in the plain sparse form whenever no weakly inaccessible
  lies below η. This covers L⁻ and 𝔻4 over L⁻, which are the models we use. If there is a weakly inaccessible below
  η, the transversal step of the proof fails (B.2(c)), and only the sharpened form sparse♯ is proved; whether plain
  Theorem M still holds there is open. That is enough for us.
- The free-coordinate capture (F.4) also holds at the cf-ω fixed points of 𝔻4. It needs one new row fact, D.3:
  misaligned window blocks cost only ℵ_m each.

## A. I1 at every singular η

**Theorem T.1 ([G] Theorem 1.1 at cofinality θ) [PROVED modulo [COF] Theorem 2.1 / Lemma 2.3 (refereed R1) and [U]].**
Let V ⊨ ZFC + GCH, η singular of any cofinality θ, λ = η⁺, Λ = λ⁺. Suppose that in V no strategy of the form
Tr = Tr(r_0, ḣ, ◁) (defined below) wins for Opponent in 𝔊^{T,W}_η. Then the conclusion of [COF] Theorem 2.1 holds:
- P_Λ, built with [COF] Definition 2.2's graph order Q_η, is < λ-strategically closed and Λ-Knaster;
- in V[F] the cardinals, cofinalities and GCH are those of V;
- G is triangle-free with χ(G) = λ, and every subgraph with χ ≤ ℵ1, or on ≤ η vertices, is countably chromatic.

In particular this holds if Opponent has no winning strategy in 𝔊^{T,W}_η.

*Proof.* [G] Theorem 1.1's proof, word for word, with the following substitutions:
- [U] Def 2.1 is replaced by [COF] Def 2.2;
- [U] Lemma 6.1 is replaced by [COF] Lemma 2.3, which states that Lemma 6.1 holds at every singular η under GCH with
  the phase structure Φ_ν, V_ν, Π_ν, π̂_ν;
- [U] Lemma 4.4 and §5 are used in their cofinality-θ reading, which [COF] §2's check covers.

The cardinal facts other than χ(G) = λ are [U] Lemmas 4.6–4.8, and [COF] §2 shows they are cofinality-free ((G1)–(G4)
hold at every singular η under GCH).

The check of Tr at cf θ > ω, item by item:
- *Positions, clean positions, Aux, the case of a non-clean position.* These are definitions about the game
  𝔊^{T,W}_η. [COF] §2 ("the right cf-θ game is the same game") uses the same game.
- *The base at a limit step a.* It is the fusion of the chain, which is descending, has strictly increasing lengths,
  has fusions as its limit members, and has length < λ. The fusion is [U] Lemma 4.4 in [COF] §2's reading: the new
  point ℓ* is a blank if the chain has cofinality ω and a mark otherwise, **also when that cofinality is θ**, and never
  a top. So the fusion exists at limit steps a of every cofinality, in particular cf a = θ. New tops (cofinality θ)
  arise only in the trial and in appending ([U] Fact 2.2(c)), and both are covered by [COF] §2. The length bound uses
  only that λ is regular and each step adds < λ members.
  - *(L3′) at such a fusion (referee).* When cf a > ω, the new mark ℓ* needs a club with no record and no top. The
    chain lengths include the earlier trial tops y = β_η, which have cofinality θ. But the club of fusion points at
    the limit steps b < a avoids them: those points are blanks or marks. This is the case [COF] §2's remark "(L3′)
    is still needed" covers.
- *The classification at step a.* [U] §5 with ◁-least choices. Lemma 5.2's count η·Σ_{W∈𝒲_a} ω1^{|W|} ≤ η uses only
  that η is a strong limit; Lemmas 5.3–5.4 use no cofinality ([COF] §2).
- *The trial.* [COF] Lemma 2.3 with ◁-least choices of everything it fixes: the regular μ_ν (ν < θ), the enumerations
  of B and S_{<a}, the sets B_ν, and π̂_ν. So Tr is a function in V. Lemma 2.3's hypotheses are [U] 6.1's:
  - the bases descend;
  - the classification has run at every b ≤ a;
  - (Inv_b) holds for b < a;
  - Row's move at a is not faulty.

  At a clean position these hold exactly as in [G]: the Opponent moves in p are Tr's, and Tr's earlier outputs came
  from Lemma 2.3, which gives (Inv_b) as [U] 6.1 does. Its output (k_a, u_a) satisfies (Inv_a) and gives no targeted
  dangerous match.
- *Limit phases.* The phase boundaries π_ν with ν < θ a limit do not occur at cf ω. They are inside Lemma 2.3: (T1) at
  limit steps, with V_ν increasing and no continuity needed. So they do not reach Tr.
- *The trial's top y = β_η.* It has cofinality θ, which Definition 2.2 allows. This is also inside Lemma 2.3.
- *Chain bookkeeping.* Each step adds the trial chain (length η + 1 < λ) and r*_a. Repeated entries are listed once,
  as in [G], so the lengths increase strictly and limit members are fusions.
- *The contradiction.* It is game-theoretic: every play of 𝔊^{T,W}_η is won by exactly one player. It is independent
  of cofinality.

Nothing else in [G] 1.1's proof mentions cf η. ∎

**Corollary T.2 [PROVED modulo T.1, and modulo Theorem F.4 or D.4 where those are named].** Let η be singular, of
any cofinality, in a GCH model V.
- (a) Each of the following implies the conclusion of T.1 in V:
  - "Opponent has no w.s. in 𝔊^{T,W}_η";
  - "for every first-reply rule υ, Row wins 𝔖^{υ,T,W}_{CT}";
  - "for every υ, Row wins 𝔖^{υ,T,W,♯}".

  The last two go through Proposition B.5 (P1′ at ℵ_δ) below.
- (b) [FR] Proposition F.8(b), "the same argument for the full game", is now complete at cf η > ω. If Row wins
  𝔊^{T,W}_η in W_η[P^η × R^η], then Opponent has no w.s. in W_η⁺. T.1 applied in W_η⁺ then gives the killer of
  η⁺ by P_Λ^η. The bullet marked SKETCH there ("cf η > ω … not checked") is replaced by T.1. So **LH^{free}(η)** does
  the job of LH^rep(η) in [TOWER] Theorem 5.3 at every non-fixed-point singular η, of any cofinality.

*Proof.* (a) follows from T.1 and B.5. (b) follows from T.1, [FR] F.8(b)'s argument, and [G] Lemma 5.2. ∎

## B. Theorem M and Corollary M.1 at every singular η

Notation as in [O] §§1–2, with η singular, λ = η⁺, D_a = a × η, J_ba = agree(z_b, z_a) ∩ D_b, and dangerous meaning
|J_ba| < η. "Cardinal" means infinite cardinal.

**Definition B.0.** An online labelling (k_a) is *sparse* on a family R of pairs if at every step a:
- (S1) for every cardinal μ < η, |{b < a : (b, a) ∈ R, k_b = k_a, |J_ba| ≤ μ}| ≤ μ;
- (S0) no same-label pair in R has an empty window.

It is *sparse♯* if, in addition:
- (S2) for every limit cardinal μ < η, |{b < a : (b, a) ∈ R, k_b = k_a, |J_ba| < μ}| < μ.

At η = ℵ_ω there are no limit cardinals below η, so sparse♯ = sparse = [O]'s definition. 𝔖^{υ,T,W} (resp.
𝔖^{υ,T,W,♯}) is [O3]'s game in which Row wins at the first non-faulty step where sparseness (resp. sparse♯) fails on
the targeted pairs of R_υ. Sparse♯ is the stronger condition, so Row wins 𝔖 ⇒ Row wins 𝔖^♯. 𝔖^{0,T}_η of [FR]
Definition 1.1 is 𝔖^{υ,T} with υ ≡ 0.

**Definition B.0′.** A *cardinal design* for η is a family ⟨E_μ⟩ of pairwise disjoint sets indexed by the uncountable
cardinals μ < η, with E_μ ⊆ μ and |E_μ| = μ.

**Lemma B.1 [PROVED].** A cardinal design for η exists iff no weakly inaccessible cardinal lies below η.

*Proof.* (⇒) Let κ < η be weakly inaccessible. The limit cardinals below κ form a club in κ, and on it
μ ↦ min E_μ < μ is regressive. By Fodor it is constant on a stationary set, against disjointness.

(⇐) For a cardinal κ let D(κ) say: there is σ on the singular cardinals μ < κ, with σ(μ) a set of cardinals cofinal
in μ, such that every cardinal ρ lies in σ(μ) for at most ρ⁺ many μ. We prove D(κ) for every cardinal κ ≤ η by
induction.
- D(κ) is trivial for κ ≤ ℵ_ω.
- *D(κ) ⇒ D(κ⁺).* If κ is singular, add σ(κ) := any cofinal set of cardinals. Every count grows by at most 1.
- *Limit κ ≤ η.* κ is singular, since it is not weakly inaccessible (and η is singular). Let θ = cf κ < κ.
  - Choose a continuous increasing cofinal sequence ⟨κ_ι : ι < θ⟩ with κ_0 > θ a successor cardinal and every κ_{ι+1} a successor
    cardinal. The κ_ι with ι a limit are singular, of cofinality cf ι < θ.
  - By the induction hypothesis (and the well-order), fix σ_{−1} witnessing D(κ_0), and σ_ι witnessing D(κ_{ι+1})
    for each ι < θ.
  - Put σ(μ) := σ_{−1}(μ) for μ < κ_0.
  - Put σ(μ) := σ_ι(μ) ∖ (κ_ι + 1) for singular μ ∈ (κ_ι, κ_{ι+1}). This is still cofinal in μ.
  - Put σ(κ_ι) := {κ_{ι′+1} : ι′ < ι} for limit ι.
- *The count at the limit step.* Fix a cardinal ρ < κ.
  - If ρ < κ_0, then only σ_{−1} can use ρ, so the count is ≤ ρ⁺.
  - If κ_ι ≤ ρ < κ_{ι+1}: the open intervals (κ_{ι′}, κ_{ι′+1}) are disjoint, so among the μ in them only those with
    ι′ = ι can use ρ, at most ρ⁺ of them. The σ(κ_{ι″}) use ρ only if ρ = κ_{ι′+1}, and there are at most
    θ < κ_0 ≤ ρ such ι″.

Given D(η), split each [ρ, ρ⁺) (ρ a cardinal < η) into ρ⁺ disjoint pieces of size ρ⁺. Give piece 0 to ρ⁺, and a
private piece to each singular μ with ρ ∈ σ(μ). Let E_μ be μ's pieces. Every uncountable μ < η is a successor or
singular: a regular limit below η would be weakly inaccessible. So:
- |E_{ρ⁺}| = ρ⁺;
- for singular μ, |E_μ| = sup_{ρ∈σ(μ)} ρ⁺ = μ, and E_μ ⊆ μ. ∎

**Lemma B.2 (transversals) [PROVED].** Let ⟨J_b : b ∈ Q⟩ be nonempty sets with |J_b| < η. Let
Q_0 = {b : |J_b| ≤ ℵ0} and Q_μ = {b : |J_b| = μ} for uncountable cardinals μ < η.
- (a) If the family satisfies (S1) and (S2) (with R and labels suppressed), there is a transversal j(b) ∈ J_b that is
  injective on Q ∖ Q_0 and whose range on Q ∖ Q_0 avoids the countable set U_0 := j[Q_0].
- (b) The same conclusion holds under (S1) alone, if a cardinal design for η exists.
- (c) If κ < η is weakly inaccessible, the family J_μ := μ (μ < κ a limit cardinal) satisfies (S0) and (S1) but has
  no countable-to-one transversal.

*Proof.* In each case let j↾Q_0 be arbitrary; |Q_0| ≤ ℵ0 by (S1) at ℵ0, so U_0 is countable. It suffices to
well-order Q ∖ Q_0 so that each b ∈ Q_μ has fewer than μ predecessors. Then choose j(b) ∈ J_b outside U_0 and the
earlier points, by recursion. This is possible because |J_b| = μ is uncountable and more than the < μ points used.
- (a) Order by μ, and enumerate each Q_μ (|Q_μ| ≤ μ by (S1)) in type ≤ μ. The predecessors of b ∈ Q_μ are:
  - ⋃_{μ′<μ} Q_{μ′}: at most ν if μ = ν⁺ (by (S1) at ν), and fewer than μ if μ is a limit (by (S2));
  - fewer than μ earlier members of Q_μ.

  A union of two sets of size < μ has size < μ.
- (b) Inject each Q_μ into E_μ by p_μ, and let p = ⋃_μ p_μ, which is injective since the E_μ are disjoint. Order by p.
  Then b ∈ Q_μ has at most |p(b)| < μ predecessors, since p(b) ∈ E_μ ⊆ μ.
- (c) (S1): |{μ : |J_μ| ≤ ν}| ≤ |{cardinals ≤ ν}| ≤ ν. Let j be a transversal. Then j(μ) < μ is regressive on the
  club of limit cardinals below κ. By Fodor it is constant on a stationary set, which has size κ. That is an
  uncountable fibre. ∎

**Theorem B.3 (Theorem M at every singular η) [PROVED].** Suppose that at each step a Opponent chooses a label
k_a < η and a first reply υ_a: D_a → ω1 (history-dependent; static codes allowed). Let
R = {(b, a) : b < a, |J_ba| < η, υ_b↾J_ba = υ_a↾J_ba}. If (k_a) is sparse♯ on R, then Opponent wins 𝔊_η, 𝔊^T_η and
𝔊^{T,W}_η. If a cardinal design for η exists (for instance if no weakly inaccessible lies below η, by B.1), then
"sparse" suffices.

*Proof.* This is [O] Theorem M's proof, with Lemma B.2 in place of its greedy choice by classes ℵ_n.
- At step a, apply B.2 to the same-label pairs of R. This gives j(b) ∈ J_ba, with countably many b per point on Q_0
  and at most one b per point elsewhere.
- Let d_a(j) avoid the countably many d_b(j) with j(b) = j, and put u_a = ⟨υ_a, d_a⟩.
- A dangerous same-label b with (b, a) ∉ R differs from a in υ on J_ba. One with (b, a) ∈ R differs in d at j(b).
- Targets and window commitments only add ways for Row to lose. ∎

**Corollary B.4 (Cor M.1 at every singular η) [PROVED].** If Row wins 𝔊_η (or 𝔊^T_η, or 𝔊^{T,W}_η), then Row wins
𝔖^{υ,♯} (respectively the targeted and W forms) for every υ. If a cardinal design exists, Row wins 𝔖^υ.

*Proof.* [O]'s simulation, verbatim, with Theorem B.3's procedure. Row runs σ and computes u_b = ⟨υ_b, d_b⟩ by B.3's
construction, which is defined as long as sparseness (♯) has held. A match at a contradicts B.3's one-step argument
unless sparseness (♯) fails at some step ≤ a. ∎

**Proposition B.5 ([O3] P1, P1′, P2, P3, P3′ at every singular η) [PROVED].** Read 𝔖 as 𝔖^♯ in general, or as 𝔖 when
a cardinal design exists.
- P3 (transversal Opponent) holds verbatim. Its proof uses only countable subsets of ω1 and a pairing.
- P1 and P1′ (i)–(iii) hold:
  - (⇐) uses Theorem B.3 (or P3 for 𝔖_CT);
  - (⇒) uses only that failure of sparseness, or of CT, needs a targeted same-label pair in R_υ. Both (S1) and (S2)
    fail only if such a pair exists.
- P2 (fixed rows) holds. (c) ⇒ (b) is P3 along one play. (b) ⇒ (a) is "sparse (♯) ⇒ CT", which is B.2.
- P3′: "sparse♯ ⇒ CT" always. "Sparse ⇒ CT" holds when a design exists, and **fails as a statement about families**
  when a weakly inaccessible lies below η (B.2(c)).

*Proof.* As in [O3], with B.2 and B.3 for [O]'s Theorem M. ∎

**Remark B.6 (what this settles).**
- [FR] Remark 1.2 (HOPE) is resolved.
  - In every model with no weakly inaccessible below η, Theorem M, Cor M.1 and P1–P3′ hold at η in the plain sparse
    form of [FR] Definition 1.1. This includes L⁻, every GCH extension of L⁻ with the same cardinals and cofinalities
    (𝔻4: [TOWER] Lemma 2.4), and every model below the least inaccessible.
  - So in the models we use, 𝔖^{0,T}_η of [FR] Def 1.1 is the right game.
- Above a weakly inaccessible κ < η, B.2(c) shows that the transversal step of Theorem M's proof fails. Whether plain
  sparse labellings still win 𝔊_η there is open (the family of B.2(c) has to be realised as windows against
  Opponent's earlier replies). Theorem M holds there with sparse♯, and Cor M.1 then asks Row only for 𝔖^♯.
- Every Row win in [FR] and in §D is a win at μ = ℵ_m for a successor cardinal ℵ_m. So it is a win in 𝔖 and in 𝔖^♯.

## C. [O3] §F at every non-fixed-point ℵ_δ

*Setting.* As [FR] Setting F.0 and Theorem F.4.
- W is a good ground for (δ, j_0), and the work is in W[G_P × G_R].
- Φ^π is the map of [FR] Lemma F.1, in [COF] indexing: block P_i has size ℵ_{i+1}, is built on <_i, and copies through
  π_i: ω_i → P_{<i}.
- The rows are z_a(c, ξ) = ⟨Φa(ψ_a c), Φa(ξ)⟩, with targets the H-neighbours.
- α is a top of F.4's fusion, m ∈ J*, and θ* = θ*_m.
- An *arm* is x = x_ν ∈ (w_ν, w_{ν+1}) with ν ∈ B_m, captured at a task (2, m, κ, β_m, ι). So lev(x, α) = m + 1,
  π_m(x) = β_m, and {β_m, θ*} ∈ G^{(m)}.
- E(ζ), Ē(ζ), A_x, A^{(i)}_x = A_x ∩ P_i, J¹_x, N_x and N̄_x are as in [O3] §F.

The changes from ℵ_ω are:
- [O3]'s block j ≥ m + 2 is [COF]'s block i ≥ m + 1;
- [O3]'s block m + 1 is block m;
- "block j − 1" becomes "the blocks P_{<i}, through π_i".

**C.1 (F1 at ℵ_δ) [PROVED from B.5 (P2) and [FR] F.3(c); (W) SKETCH as in [O3]].**
- The rows are fixed in the sense of P2, so "Row wins 𝔖^{υ,T} (or 𝔖^{υ,T}_{CT}) for every υ" is equivalent to
  (RL^π): every assignment a ↦ (k_a, u_a) in W[G_P × G_R] has a targeted match. Here 𝔖 is read as in B.5.
- The proof of [FR] F.3(c) (stated there for 𝔖^{0,T}) covers 𝔊^{T,W} and 𝔖_{CT}: both are statements about H(λ),
  which P × R does not change.
- (W), the window commitment, is a SKETCH, as in [O3]. At ℵ_δ the block-by-block count has ≤ |δ| ≤ ℵ_{j_0} factors,
  so ℵ_l^{|δ|} ≤ ℵ_{l+1} < η windows per level by GCH. It is not re-proved line by line.

**C.2 (F2 at ℵ_δ) [PROVED from LIT-ρ (a)–(c), (2.4), (2.5), [COF] Lemma 5.1 and Theorem 10.2's three ranges].** Let
x be an arm.
- (a) Δ′_x = E(ρ(x, α) + 1) ∩ x, and E(ν) ⊆ Δ′_x.
  - [O3]'s proof uses ρ(u, α) ≥ ν for u ∈ [w_ν, α). Here C_α = {w_ν : ν < ℵ_δ} is closed, so tp(C_α ∩ u) ≥ ν, and
    ρ(u, α) ≥ tp(C_α ∩ u) by the definition of ρ.
  - It also uses ρ(x_ν, α) ≥ ν + 1, which is [COF] 6.5(d).
  - The rest of the proof concerns ρ alone.
- (b) For every i ∈ J with i ≥ m + 1, Inc^{(i)}_x := {ξ ∈ pred_i(x) : ρ̄(ξ, x) ≤ ρ̄(x, α)} = Ē(ρ̄(x, α)) ∩ x. This
  is one vertex set for every such i, and Ē(ν) ⊆ Inc_x.
  - This is [O3]'s proof. The bound ρ(ξ, x) < ω_{m+1} ≤ ω_i puts ξ into pred_i(x) for every i ≥ m + 1, limits
    included.
- (c) A^{(m)}_x ⊆ K_1 := max(ht_m(α), θ*) + 1, of size ≤ ℵ_m.
  - This is [FR] F.1(b)'s block-m analysis: copy range ⊆ min(ht_m(x), ht_m(α)) + 1; parity between the heights;
    above both heights, E^m_x(ζ) = E^m_α(ζ) forces ζ ≤ min(β_m, θ*).
- (d) For i ∈ J with i ≥ m + 1, A^{(i)}_x ⊆ ht_i[Inc_x ∪ {x} ∪ (π_i ∘ e^i_α)⁻¹[A^{(<i)}_x]].
  - Here ht_i is the position map on the chain pred_i(α) ∪ {α}, which contains x, since x <_i α.
  - A^{(<i)}_x = A_x ∩ (P_0 ∪ ⋃_{k∈J∩i} P_k).
  - The proof is [COF] 10.2's three ranges with u = x, v = α: above ht_i(α), d^i separates; between the heights,
    parity separates; at ζ = ht_i(x), ξ = x.
  - At ζ < ht_i(x) with ξ ∉ Inc_x, (2.5) gives e^i_x(ξ) = e^i_α(ξ). So agreement needs π_i(e^i_α(ξ)) ∈ A^{(<i)}_x.
  - **This is the only change from [O3]: the copy source is P_{<i} through π_i, also at limit i.**
- (e) J¹_x ⊆ Δ′_x ∪ ψ_α⁻¹[A_x] ([E, Lemma 8.2], cofinality-free).

The old/new decomposition Δ′_x = E(ν) ⊔ N_x and Inc_x ∪ {x} = Ē(ν) ⊔ N̄_x is as in [O3].

**Lemma C.3 (F3 at ℵ_δ: the regressive chain) [PROVED from C.2].** For ν < ω_{m+1} define:
- Y^{(<m)}(ν) := P_0 ∪ ⋃_{k∈J∩m} P_k and Y^{(m)}(ν) := K_1;
- for i ∈ J with i ≥ m + 1, by recursion on i:
  - Y^{(<i)}(ν) := Y^{(<m)}(ν) ∪ Y^{(m)}(ν) ∪ ⋃_{k∈J, m<k<i} Y^{(k)}(ν);
  - Y^{(i)}(ν) := ht_i[Ē(ν) ∪ (π_i ∘ e^i_α)⁻¹[Y^{(<i)}(ν)]];
- Y(ν) := Y^{(<δ)}(ν), Z(ν) := E(ν) ∪ ψ_α⁻¹[Y(ν)] and W(ν) := Z(ν) × Y(ν).

Then ⟨W(ν) : ν < ω_{m+1}⟩ is increasing and continuous, and |W(ν)| ≤ ℵ_m. If the new layers of the arm x = x_ν are
killed (as in [O3]: disagreement at every block-i coordinate ht_i(ξ), i ≥ m + 1, ξ ∈ N̄_x, and in the first component
at every c ∈ N_x), then J_{xα} ⊆ W(ν).

*Proof.*
- *Size.* By induction on i, |Y^{(<i)}(ν)| ≤ ℵ_m + |i|·ℵ_m = ℵ_m. This is where **m ≥ j_0** is used:
  |i| ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_m. The maps ht_i, π_i ∘ e^i_α and ψ_α are injective, so images and preimages keep the bound.
- *Monotonicity and continuity in ν,* by induction on i. E(ν) and Ē(ν) are increasing and continuous. Images and
  preimages under fixed maps commute with increasing unions. A union over k < i of increasing continuous chains is
  increasing and continuous.
- *Inclusion.* A^{(i)}_x ⊆ Y^{(i)}(ν) by induction on i ∈ J, i ≥ m + 1. The base (blocks < m and block m) is C.2(c).
  At i, C.2(d) and the killed layers leave only ht_i-images of points of Ē(ν) ∪ (π_i ∘ e^i_α)⁻¹[A^{(<i)}_x], and
  A^{(<i)}_x ⊆ Y^{(<i)}(ν) by induction (at limit i, by the union). Then J¹_x ⊆ Z(ν) by C.2(e). ∎

**C.4 (F4 at ℵ_δ: anti-tags) [window part PROVED by C.3 and Q2; the construction SKETCH exactly where [O3]'s is:
(Stat), (Sp) and the inherited (U1)–(U3)].**
- *Rows.* Add R-coordinates τ_v(i, ζ) ∈ ω (i ∈ J, ζ < ω_{i+1}) and τ′_v(c) ∈ ω (c < v).
  - The copy clause becomes R_i(v)(ζ) = 2·⟨Φ(v)(π_i(e^i_v(ξ^{v,i}_ζ))), τ_v(i, ζ)⟩ + 1.
  - The first components become ⟨Φa(ψ_a c), τ′_a(c)⟩.
  - A vertex now carries η new values, so R^η's conditions still have size ≤ η, |R| ≤ λ^η = λ (GCH), and R is still
    < λ-closed ([FR] F.3(b) unchanged).
- *Decoder.* [O3]'s f (f(n) = n for even n, f(n) = 2·f(π_1((n−1)/2)) + 1 for odd n) gives old value = f(new value)
  at every coordinate. The proof is by induction along the well-order of the blocks (P_0 first). Every copy source
  π_i(·) lies in an earlier block, so limit blocks cause no problem. So new agreement ⊆ old agreement, and F.1,
  F.4(a) and their window bounds survive.
- *(Stat), (Sp), top.*
  - These are as in [O3], with B_m = [ω_m, ω_{m+1}) and the regular ω_{m+1} (m ∈ J*).
  - C_m ⊆ ω_{m+1} is a club, and the intervals [ν, ρ̄(x_ν, α)] lie inside [ω_m, ω_{m+1}). So blocks m ≠ m′ use
    disjoint intervals.
  - The top sets τ_α(i, ht_i(ξ)) ≠ τ_x(i, ht_i(ξ)) for i ≥ m + 1 and ξ ∈ N̄_x, and τ′_α(c) ≠ τ′_x(c) for c ∈ N_x.
    This is legal because α lies in no earlier R-domain ([FR] §5.4, "Top").
- *Conclusion.*
  - S′ = (the stages of the task family (m, κ, β_m)) ∩ C_m ∩ Lim is stationary (SKETCH, (Stat)).
  - By C.3, J_{x_ν α} ⊆ W(ν) for ν ∈ S′.
  - By [O3] Lemma Q2 with θ = ω_{m+1}, every transversal of the arm family has a fibre of size ℵ_{m+1}.
  - So **Row wins 𝔖^{0,T}_{CT} in W[G_P × G_R]**, and by [FR] F.3(c) Opponent has no w.s. in 𝔖^{0,T}_{CT} in W[G_P]
    and W. This holds modulo the SKETCH items, exactly as at ℵ_ω.

[O3] F5 (HOPE) is not treated.

## D. F.4 at the fixed points of countable cofinality

**Setting D.0.** η ∈ F (a fixed point of the ℵ-function), cf η = ω, η not a limit of weakly inaccessibles, λ = η⁺.
The ground W is one of:
- (i) [COF] 13.0's V[K] when s_0 = sup(F ∩ η) < η, with J = [j_0, η), j_0 = s_0 + 1, and the design of 12.7 with
  13.0's s_n, so that s_{n+1} = ω_{j_n} and j_n = s_n + 1;
- (ii) [COF] 13.16's V[K], with J = (s_0, η) and the design of 13.8(c);
- (iii) W_η of 𝔻4 over L⁻, in the setting of [TOWER] 10.0 (case (i)'s J and design) or [TOWER] 10.7 (case (ii)'s,
  with s_0 = 0).

Further notation:
- B = J, the blocks P_pre and P_b (b ∈ B, |P_b| = ℵ_{b+1}, identified with ω_{b+1}), st, π_b, X_b(v), h′_v(b),
  "aligned" and U(l) are those of the design ([COF] 12.7, Def 13.6).
- H = H^{(J,η)}, with lev* = max(j_0, lev) (j_0 := s_0 + 1 in (ii)).
- J* := {m ∈ J : m = n + 1 for some n ∈ J}, the successors in J above j_0. No m ∈ J* is a fixed point.
- **Mis(l)** := {b ∈ B : b ≥ l, st(b) < l}, the blocks misaligned for edges of level l.

**Lemma D.1 ((A″)) [PROVED modulo LIT-LHR, by [COF] Lemma 13.2's proof].** In W[G_P], for every b ∈ B and
ζ < ω_{b+1}, the graph H″_b↾{v : h′_v(b) ≤ ζ} is countably chromatic, where H″_b := {{u, v} ∈ H : lev*(u, v) ≤ b}.
H″_b contains the aligned edges H′_b, so (A″) implies (A′).

*Proof.* 13.2's proof.
- For every w, ht_b(w) ≤ ht_{st(b)}(w) ⊕ h′_w(b). So h′_w(b) ≤ ζ gives ht_b(w) < g_b(ζ) < ω_{b+1}.
- For an H-edge {u, v} with lev*(u, v) ≤ b, the definition of H gives {h_u(b), h_v(b)} ∈ G^{(b)}. So
  w ↦ h_w(b) is a homomorphism of H″_b↾{h′ ≤ ζ} into G^{(b)}↾g_b(ζ), which is countably chromatic (LIT-LHR in W).
- 13.2 used alignment only to get b ≥ lev*. [COF] R6 checked the fixed-point blocks (13.17). ∎

So in the rows of [COF] 12.10 / 13.7 we take d^b_ζ to be a proper ω-colouring of H″_b↾{h′ ≤ ζ}. This only
strengthens them, and 12.10 / 13.7 hold verbatim.

**Lemma D.2 (alignment) [PROVED].** Let κ be an infinite cardinal.
- (a) *(Insertion.)* If S ⊆ γ and |γ ∖ S| ≤ κ, then γ = otp(S) + t with |t| ≤ κ.
- (b) If C ⊆ X are sets of ordinals with |X ∖ C| ≤ κ, then |{β ∈ C : otp(X ∩ β) ≠ otp(C ∩ β)}| ≤ κ.
- (c) If X, Y are sets of ordinals with |X ∖ Y|, |Y ∖ X| ≤ κ, then
  |{ζ < otp X : ζ ≥ otp Y or e_X(ζ) ≠ e_Y(ζ)}| ≤ κ, where e_X and e_Y are the increasing enumerations.

*Proof.*
- (a) By induction on γ. Let γ′ = sup{ξ + 1 : ξ ∈ S}.
  - *If γ′ < γ:* [γ′, γ) ⊆ γ ∖ S, so γ = γ′ + t″ with |t″| ≤ κ. The induction hypothesis applied to S ⊆ γ′ gives
    γ′ = otp S + t′, so γ = otp S + (t′ + t″).
  - *If γ = ξ + 1 with ξ ∈ S:* apply the hypothesis to S ∩ ξ, getting ξ = otp(S ∩ ξ) + t′. Then
    γ = otp(S ∩ ξ) + t′ + 1 = otp S + t, with t = t′ if t′ is finite and t = t′ + 1 otherwise (1 + t′ = t′ for
    infinite t′).
  - *If γ is a limit, S is unbounded and cf γ > κ:* γ ∖ S is bounded by some γ_1 < γ. Write γ_1 = otp(S ∩ γ_1) + t_1
    and ε = otp[γ_1, γ). Then cf ε > κ, so ε ≥ κ⁺ > t_1·ω, and hence t_1 + ε = ε. So γ = otp(S ∩ γ_1) + ε = otp S.
  - *If γ is a limit, S is unbounded and cf γ ≤ κ:* let γ = sup_i γ_i (i < cf γ) with
    γ_i = otp(S ∩ γ_i) + t_i, and s = otp S = sup_i otp(S ∩ γ_i). If every γ_i ≤ s, then γ = s. Otherwise, for all
    large i, −s + γ_i ≤ t_i, so t = −s + γ = sup_i(−s + γ_i) has size ≤ cf γ·κ = κ.
- (b) Suppose the set B of such β has size ≥ κ⁺. Let B′ be its first κ⁺ elements and β* = sup B′, so cf β* = κ⁺.
  - D := X ∖ C is bounded below β*, since |D| ≤ κ. So pick β_0 ∈ B′ with D ∩ [β_0, β*) = ∅.
  - For β ∈ B′ above β_0, put ε_β = otp(C ∩ [β_0, β)). Then otp(X ∩ β) = otp(X ∩ β_0) + ε_β and
    otp(C ∩ β) = otp(C ∩ β_0) + ε_β.
  - By (a), applied to the image of C ∩ β_0 in the collapse of X ∩ β_0, otp(X ∩ β_0) = otp(C ∩ β_0) + t with
    |t| ≤ κ.
  - So β ∈ B iff t + ε_β ≠ ε_β, iff ε_β < t·ω. But the ε_β are κ⁺ distinct ordinals, and |t·ω| ≤ κ.
- (c) Let C = X ∩ Y and bad_X = {ζ < otp X : e_X(ζ) ∉ C, or e_X(ζ) = β ∈ C with otp(X∩β) ≠ otp(C∩β)}. By (b),
  |bad_X| ≤ κ; define bad_Y likewise.
  - For ζ ∉ bad_X, e_X(ζ) = e_C(ζ) and ζ < otp C ≤ otp Y.
  - If also ζ ∉ bad_Y, then e_Y(ζ) = e_C(ζ).
  - So the set in (c) is contained in bad_X ∪ bad_Y. ∎

**Lemma D.3 (free data in windowed rows) [PROVED modulo LIT-ρ, LIT-LHR and [E, Lemma 8.2]].** In W[G_P × G_R]
(the E-data use π from G_R; referee), let Φ be
[COF] 13.7's rows for the design of D.0, with the d^b of D.1. Modify them at each block m ∈ J*: for
h′_v(m) ≤ ζ < ω_{m+1} put R_m(v)(ζ) = 2·⟨d^m_ζ(v), E^m_v(ζ)⟩, with E^m_v as in [FR] Setting F.0 (π_m(v) < ω_{m+1}).
- (a) Every H-edge {u, v} has Φ(u) ≠ Φ(v) and |agree(Φ(u), Φ(v))| < η. So Φ maps H into N_η.
- (b) Let m ∈ J*, and let x < α be an H-edge with lev(x, α) = m + 1. Suppose that
  S_{xα} := {ζ < ω_{m+1} : ζ ≥ max(h′_x(m), h′_α(m)), R_m(x)(ζ) = R_m(α)(ζ)} has size ≤ ℵ_m. This holds, for
  example, when {π_m(x), π_m(α)} ∈ G^{(m)}, since then S_{xα} ⊆ max(π_m(x), π_m(α)) + 1.
  Then |agree(Φ(x), Φ(α))| ≤ ℵ_m, and the realisation window has |J_{xα}| ≤ ℵ_m.

*Proof.*
- (a) 13.7 verbatim: the E-data only add separation in upper ranges.
- (b) Write l = m + 1, A = agree(Φ(x), Φ(α)) and κ = ℵ_m.
  - ρ(x, α) < ω_l, so ρ(x, α) and ρ̄(x, α) are < ω_{m+1}. Let D_x = {ξ < x : ρ(ξ, x) ≤ ρ(x, α)}. By LIT-ρ (a),
    |D_x| ≤ κ, and likewise for ρ̄.
  - *The count |Mis(l)| ≤ κ.*
    - Design (i): for l ∈ (s_n, s_{n+1}], Mis(l) = {l} ∪ {limits k ∈ [l, s_{n+1}]}. It has size
      ≤ |s_{n+1}| = ℵ_{j_n}. Since m is a successor > s_n, m ≥ j_n.
    - Design (ii), for the non-fixed successor l:
      - Mis(l) consists of l itself;
      - the non-fixed limits k ≥ l with st(k) = σ_i < l. Then l, k ∈ (σ_i, σ_{i+1}] (13.8(c)'s gap chain), so there
        are ≤ |σ_{i+1}| = ℵ_{σ_i+1} ≤ ℵ_m of them, as m ≥ σ_i + 1;
      - the x ∈ F with st(x) ≤ m < x. By 13.8(c)'s count (Claim, "N(j) ≤ |j| + ℵ0") there are ≤ |m| + ℵ0 ≤ κ of them.
  - *Uncontrolled part A_0.* Let A_0 be the part of A in:
    - P_pre and the P_b with b < m: total size ≤ ℵ_{s_0+1} + |m|·ℵ_m = κ;
    - block m: A ∩ P_m ⊆ max(h′_x(m), h′_α(m)) ∪ S_{xα}, of size ≤ κ, because between the two heights parity
      separates and h′ < ω_{m+1};
    - for each b ∈ Mis(l), the *exceptional positions* of P_b: the ζ < min(h′_x(b), h′_α(b)) at which the ζ-th
      elements of X_b(x) and X_b(α) differ, or coincide in a ξ with ρ̄(ξ, x) ≤ ρ̄(x, α). By D.2(c) and the next bullet
      there are ≤ κ of them.
    - So |A_0| ≤ κ + κ + |Mis(l)|·κ = κ.
  - *Windows differ by ≤ κ.* For ξ < x, LIT-ρ (b), (c) give ρ(ξ, α) = ρ(ξ, x) whenever either exceeds ρ(x, α). So
    X_b(x) Δ (X_b(α) ∩ x) ⊆ D_x. Also X_b(α) ∖ x is not reached at positions < otp(X_b(α) ∩ x), and D.2(c) with
    Y = X_b(α) ∩ x counts the positions where that fails.
  - *Every block b ≥ l, aligned or misaligned, outside A_0.*
    - Above both window heights, d^b_ζ separates x and α, since lev*(x, α) = l ≤ b (D.1).
    - Between the heights, parity separates.
    - At the remaining copy positions the ζ-th elements coincide in a ξ with ρ̄(ξ, x) > ρ̄(x, α). By (2.5),
      ρ̄(ξ, x) = ρ̄(ξ, α) =: r, so agreement iff π_b(r) ∈ A.
    - For aligned b this is [COF] 12.10's case. There D_x lies outside the window, since ω_{st(b)} ≥ ω_l > ρ(x, α).
  - *Closure.* Let f(b, ζ) = π_b(r) on A ∖ A_0. It maps into A and into a strictly earlier block. It is injective: within
    a block because ζ ↦ ξ ↦ ρ̄(ξ, x) ↦ π_b is injective, and across blocks by (D1). By [COF] Lemma 12.3,
    |A| ≤ ℵ0·|A_0| ≤ κ.
  - *Window.* J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A, with |Δ′| ≤ |ρ(x, α)| + ℵ0 ≤ κ ([R] Prop W; [COF] Cor 6.8(a);
    [E, Lemma 8.2] for □_η). ∎

*Why the level-exact bound needed D.1 and D.2.* [COF] 12.10 bounds every misaligned block by its size, which gives
only ℵ_{U(l)+1}. That is larger than the ℵ_{m+1} arms a level-(m+1) star can have, so F.4's win would be lost. D.1
removes the upper ranges of misaligned blocks, and D.2 shows that their copy ranges are misaligned in only ≤ ℵ_m
positions.

**Theorem D.4 (F.4 at the fixed points of D.0) [PROVED modulo: F.4's inputs at ℵ_δ ([FR] Theorem F.4's list); [COF]
Theorem 13.4's proof (case (i)) or 13.17's proof (case (ii)), with their modulo lists (LIT-ρ, LIT-LHR, 13.2, 13.3 /
13.16, 13.7, 13.8(c), 13.11); [TOWER] Theorems 10.3 / 10.7 and Lemma 10.1 in case (iii); and D.1–D.3].** Let W be as
in D.0. In W[G_P × G_R] (R = R^η with coordinates m ∈ J*), let Φ^π be D.3's rows with the E^m of [FR] F.0, z_a the
realisation rows, and T_a the H-neighbours. Then [FR] Theorem F.4 (a)–(c) hold, with J, J* and n_0(κ) := least
n ∈ J with κ < ω_n read as in D.0:
- for every labelling c there is α such that, for every m ∈ J* with m ≥ n_0(c(α)), there are ℵ_{m+1} arms x with
  lev(x, α) = m + 1, c(x) = c(α), π_m(x) = β_m adjacent to π_m(α) in G^{(m)}, and |J_{xα}| ≤ ℵ_m;
- Row wins 𝔖^{0,T}_η with these fixed moves;
- Opponent has no w.s. in 𝔖^{0,T}_η in W[G_P], nor in W.

*Proof.* [FR] §5, run with the replacements that [COF] 13.4 / 13.17 make in [COF] 10.6 (in case (iii), those of
[TOWER] 10.4 / 10.8). F.4's own additions to 10.6 ([G8] (U2), changes (1)–(4)) are checked here. D.3 replaces F.1.
- *The good ground.* (G1) is LIT-LHR in W.
  - (G2) is the SCP with (a)–(e) for n ∈ J: Lemma 13.3 in (i), Lemma 13.16 in (ii), [TOWER] 10.3 / 10.7 in (iii).
    Its witnesses are layered names, and at fixed-point coordinates the tops are names. But its conclusion in W is
    (a)–(e) of [COF] 6.2, which is all F.4 uses.
  - GCH and □_η: 13.1(a) / (N0) / [TOWER] 10.1(d) and Cor 10.4.
- *Lemma F.2 at m ∈ J*.* The proof uses block n = m − 1 ∈ J of the SCP. One sentence changes: "A ∈ M′^{(n+1)}" no
  longer uses δ ⊆ M′^{(j_0)}, which fails at a fixed point. A is definable from c, k, n, m and J. Here c ∈ M′_0,
  J = dom g ∈ M′_0 (g ∈ M′_0; in (ii), (iii) J is not definable from η alone, since s_0 is a free choice; referee),
  and n, m, k < ω_{n+1} ⊆ M′^{(n+1)}. So A ∈ M′^{(n+1)} by elementarity.
  This also covers n = x ∈ F in (ii), where B_x = [x, x⁺).
- *F.3 (transfer).* Cofinality-free; λ = η⁺, and R^η is < λ-closed of size λ.
- *Stabilisation and staircase (§§5.1–5.2).*
  - Lemma 8.8 is used at every level n ∈ J: with the family V^n(β) for n ∈ J*, and with U_n alone otherwise,
    including fixed-point levels n = x in (ii).
  - It needs only [COF] Lemma 5.4's continuous limits below the regular ω_{n+1}, attach, and ladders of order type
    ω_{n+1} < η. [COF] 13.17 lists these as valid at every level, fixed points included.
  - The staircase is 13.17's (Lemma 6.4 with a base, ĝ(x) an ordinal at fixed x), with Lemma 8.8 in place of 6.3.
    R-parts are unions of ≤ |J| ≤ η conditions.
- *Chromatic choice and tasks (§5.3).* θ*_m for m ∈ J* is chosen by F.3(a) and F.2.
  - x contains ⟨V^m, θ*_m : m ∈ J*⟩, ⟨C⃗^{(i)} : i ∈ J⟩ and X. In (ii) and (iii) it also contains the design (13.16
    (N5)).
  - The tasks (2, m, k, β, ι) lie in M′^{(m+1)}: m, k, β, ι < ω_{m+1} ⊆ M′^{(m+1)}.
  - The bookkeeping is [F] Theorem 9.6's fusion bookkeeping ("Tasks": e′_ξ and the block pairing), as in [FR] §5.3,
    not the SCP's (W6) (referee). It works unchanged at every n ∈ J and makes every element of M′^{(n+1)} ∩ X the
    task of a stage of B_n. Remark 5.2's ι-route applies.
- *Fusion (§5.4).*
  - Raise is [COF] 10.3 in (i) (valid since i + 1 < ω_i for i ∈ J, 13.4) and 13.11 in (ii). Both give ρ(w, z′) = 0
    and h_{z′}(i) > f(i) for all i ∈ J, which is all the capture stage uses.
  - The domain step, R-unions and the top with π(α) = θ* are unchanged.
  - The diagonal ladder has order type η ([COF] 6.5, allowed in the □_η-forcing).
- *Verification (§5.5).*
  - Heights h_α(i) = χ(i) come from 13.4's (W6) / 13.17's (N5) argument.
  - Stable classes and edges: 13.4 / 13.17.
  - The star at m ∈ J*: lev(x_ν, α) = m + 1 by [COF] 6.5(b), (d), as in F.4.
  - The windows are D.3(b) in place of F.1(b), since {β_m, θ*_m} ∈ G^{(m)}.
  - n_0(κ) is j_0 or a successor, never a fixed point (13.17's colour-task bullet), and J* is cofinal in η.
- *(b), (c)* follow from (a) as in F.4: Row wins at α with μ = ℵ_m. ∎

**Corollary D.5 (the models) [PROVED modulo D.4's list].**
- (a) In [COF] 13.5's one model (V = L, K for R^E_{k*}): at every fixed point η < j_{k*} that is not a limit of fixed
  points, Opponent has no w.s. in 𝔖^{0,T}_η.
  - Apply D.4(i) over V′ = V[K_{<k}], as 13.5 applies 13.4. This gives no Opponent w.s. in V[K_{<k+ω}].
  - The tail is ω_{η+2}-strategically closed ([COF] 13.5: ω_{j_{k+ω}+1} with j_{k+ω} = η + 1; referee) and adds no
    sequences of length ≤ η⁺. So an Opponent w.s. in V[K], which
    is a subset of H(λ) of size λ, would already lie in V[K_{<k+ω}]. It would win there too, since there are fewer
    plays there, and that is a contradiction.
- (b) In 𝔻4 over L⁻, at every fixed point η of countable cofinality, the analogue of [FR] Corollary F.7 and of
  Proposition F.8 (a), (b) holds. Run D.4(iii) in the side extension W_η[G_P × G_R], then use F.3(c) and (d) as in
  F.8(b). So Opponent has no w.s. in 𝔖^{0,T}_η in W_η[P^η] and in W_η⁺.
  - The optional placement F.8(c) (X_{η⁺} := P^η × R^η) has the same profile at fixed points: size η⁺, and
    (η + 1)-strategically closed.
  - For η′ > η, the level η⁺ = ω_{x+1} (x = η) of the level iteration below η′ is a fixed-point level. Its X-slot may
    be any (ω_x + 1)-strategically closed forcing of dense size ℵ_{x+1} ([TOWER] Setting 4.0, Remark (4)). So
    [TOWER] 10.7 and D.4 at η′ still hold. *(Phase 3: this was a SKETCH; it is now Proposition X.1 in §F, PROVED.)*
    The side-extension route (a), (b) does not need it.
- (c) Together with [FR] Corollary F.7 (non-fixed points): in 𝔻4 over L⁻, for **every singular η that is not a fixed
  point of uncountable cofinality**, Opponent has no w.s. in 𝔖^{0,T}_η in W_η⁺. This includes every singular below
  φ_{ω1}. By Remark B.6 it is the plain sparse game, since L⁻ has no inaccessibles.
  - (c) does not depend on the X-slot placement. (b)'s side-extension route gives it in the version of 𝔻4 with
    X_{η⁺} = P^η at fixed points ([TOWER] 2.2, first bullet) (referee F3).
  - With [TOWER] 2.2's design rule (X_{η⁺} := P^η × R^η also at fixed points), Corollary X.2 (§F) gives more:
    Row's fixed rows win outright in W_η⁺.
  - This does not use (SL^T) or level-exact windows; see §G.

*Not covered:* fixed points of uncountable cofinality, where no window design exists ([COF] 13.8(a)); the reply
layer; and [O3] §F at fixed points (C.2–C.4 would need D.3's exceptional positions as a further "old layer"; not
attempted).

## E. Referee record

**Referee F2** (blind; Claude Opus 5.5; read-only, no web, no code; 1 Jan 2027, about 15:47–15:59 CET). It checked
every PROVED item against the cited sources: T.1, T.2, B.1–B.5, C.1–C.4 (window parts), D.1–D.5.

**Verdict:** no failing step, no downgrade. Minor fixes, all applied:
1. B.1: κ_0 must be a successor cardinal; otherwise σ(κ_0) is undefined when κ_0 is singular.
2. §0: the plain sparse form is proved "whenever" (not "exactly when") there is no weakly inaccessible below η. The
   converse is open, as B.6 says.
3. D.4: J = dom g ∈ M′_0, since J is not definable from η when s_0 is a free choice. The task bookkeeping is
   [F] 9.6's fusion bookkeeping, not the SCP's (W6).
4. D.5(a): the tail is ω_{η+2}-strategically closed. ω_{η+1} = λ would give only < λ-sequences.
5. D.3: the rows live in W[G_P × G_R].
6. D.2(a), first case: t = t′ + t″.
7. C.1: it is the proof of F.3(c) (stated for 𝔖^{0,T}) that covers 𝔊^{T,W} and 𝔖_CT.
8. T.1: an explicit sentence on (L3′) at fusions with cf a > ω (the club of earlier fusion points has no tops).

The referee's checks include:
- B.1's counts at ρ = κ_ι;
- D.2's ordinal arithmetic (t + ε = ε iff ε ≥ t·ω; the cf γ ≤ κ case);
- D.3's |Mis(m+1)| ≤ ℵ_m for both designs;
- C.3's continuity, including the product Z × Y;
- the injectivity of ht_i, which keeps killed positions apart.

## F. Phase 3: the free coordinate in the X-slot at fixed points

*Written 1 Jan 2027 from 16:00 CET. Task: [TOWER] 2.2's design rule (15:40) puts X_{x⁺} := P^x × R^x also at a
fixed point x. Check that this costs 𝔻4 nothing, and carry the fixed-row win through C(x⁺) ∗ A(x⁺), as [FR] F.8(c)
does at non-fixed points. Sources re-read for this: [TOWER] 2.2–2.4, Setting 4.0, Lemmas 4.1–4.2, Remark (4), 9.3,
§10 (10.0–10.7), 12.3, §14.*

**Setting X.0.** 𝔻4 over L⁻ with [TOWER] 2.2's design rule at the fixed points of countable cofinality:
- X_{x⁺} := P^x × R^x, with R^x computed in W_x;
- R^x = R^x_{J*_x}, where J*_x is the J* of D.0 for x: J = [s_0 + 1, x) with s_0 = sup(F ∩ x) if that is < x, and
  J = (0, x) otherwise, and J*_x = the successors in J above j_0.
- J*_x is definable in L⁻ from x, so the class iteration is still definable.
- The non-fixed singulars keep X_{ν⁺} = P^ν × R^ν ([TOWER] 2.2, Lemma 9.3). Fixed points of uncountable cofinality
  keep X_{x⁺} = P^x. Part (a) below would allow R^x there too, but no Row win is claimed there.

**Proposition X.1 (R^x in the X-slot at fixed points) [PROVED modulo the cited [TOWER] results and D.4's list].** In
Setting X.0, let x be a fixed point of countable cofinality and λ = x⁺.
- **(a) Profile.** In W_x:
  - R^x is < λ-closed, in W_x and in W_x[G_P];
  - P^x × R^x ≅ P^x ∗ Ř^x is (x+1)-strategically closed;
  - |P^x × R^x| = λ, so X_λ has dense size ≤ λ.
- **(b) 𝔻4's own checks.** [TOWER] Lemma 2.4 (ZFC, GCH, cardinals) holds. So do the scheduling items (SC1)–(SC3),
  (D1) and (Label layer first), and Lemma 3.2 with Cor 3.3 for ν = λ.
- **(c) Level iterations through the coordinate x.** Let η′ > x be singular. Every level iteration of [TOWER]
  (Setting 4.0, 10.0, Theorem 10.7's J = (s_0, η′), Theorem 12.3's) whose index set contains x has iterand
  F_x = X_x ∗ C_x ∗ E_x with X_x = P^x × R^x, and it satisfies (LI1)–(LI3). Lemmas 4.1, 4.2, 10.1, 10.2, Theorems 4.3,
  9.1, 10.3, 10.7, 12.3 and Lemma 10.6 hold for it with unchanged proofs. Hence so do the results built on them at
  η′: [TOWER] Cor 4.4, 5.2, 10.4, 10.8, 12.7, 14.4, [FR] F.4 and F.7, and D.4(iii).
- **(d) Singulars η′ < x** are unaffected.
- **(e) The win at x reaches the builder.**
  - In W_x[X_λ] = W_x[G_P × G_R], D.4's fixed moves (the realisation rows of Φ^π with H-targets) win 𝔖^{0,T}_x.
  - They still win in W_x⁺ = W_x[X_λ][C(λ)][A(λ)].
  - So Opponent has no w.s. in 𝔖^{0,T}_x in W_x⁺, nor in W_x[G_P] or W_x.
- **(f) All at once.** (a)–(e) hold simultaneously for all fixed points of countable cofinality and all non-fixed
  singulars.

*Proof.*
- **(a)**
  - *Closure.* A descending sequence of < λ conditions of R^x has a union with ≤ x vertices. That union is a condition.
  - *No new x-sequences.* P^x is (x+1)-strategically closed ([COF] 5.4; [G] §3.1; already used by [TOWER] 2.3 at
    fixed points). So it adds no x-sequences, R^{W_x[G_P]} = R^x, R^x stays < λ-closed there, and
    P^x × R^x ≅ P^x ∗ Ř^x.
  - *Strategic closure.* II plays P^x's strategy on the first coordinate and unions on the second. At a stage ≤ x the
    R-parts form a descending sequence of length < λ. This is [FR] F.3(b)'s proof; no cofinality or base is used.
  - *Size.* By GCH in W_x ([TOWER] 2.4):
    - |P^x| ≤ 2^x = λ;
    - |∏_{m∈J*_x} ω_{m+1}| ≤ x^{|J*_x|} ≤ x^x = λ;
    - so |R^x| ≤ |[λ]^{≤x}|·λ^x = λ^x = λ, since cf λ > x.
- **(b)** These use X_λ only through its profile, and (a) supplies it. This is [TOWER] Lemma 9.3(c)'s proof verbatim,
  as 2.2's design rule says.
  - Lemma 2.4 needs "X_σ of size ≤ σ" and F_σ (ν+1)-strategically closed.
  - Lemma 3.2 item 3: X_λ ∗ C(λ) has dense size ≤ λ by Lemma 2.1(a), since |C(λ)| = λ under GCH.
  - (SC1): X_λ is (x+1)-strategically closed, so it adds no subset of any σ ≤ x. (SC2) is unaffected.
  - (SC3): R^x adds subsets of λ only, in the level λ.
  - (D1): X_λ sits before C(λ).
  - (Label layer first): X_λ precedes C(λ) ∗ A(λ) ∗ P_Λ^x.
- **(c)** Write i for the coordinate with ω_i = x (so i = x). (LI1) holds by (a), and (LI2), (LI3) do not involve
  X_x. [TOWER] Remark (4) already allows any (ω_i+1)-strategically closed X_i of dense size ℵ_{i+1}. What had to be
  checked (the phase-2 SKETCH) is that the fixed-point-coordinate arguments of §10 and §12 look at X_x through
  nothing else. I went through every occurrence of X_i, X_x and Σ^X in [TOWER] §§4, 9, 10, 12. Each is one of:
  1. *Strategic closure of the remainder after ℙ_x*, which contains X_x: Lemma 4.1(a) from (LI1)–(LI3) and [I1],
     [I2]. It is used by:
     - 10.1(a) layering;
     - 10.6–10.7's singleton layer {x} ("extend the remainder after ℙ_x, which includes X_x"), which makes τ(x) a
       ℙ_x-name;
     - 13.12's long layer decision in 10.7 (N7), which needs only ℵ_{j_k} moves.
  2. *Dense size and chain condition.* X_x ∗ C_x has dense size ≤ ℵ_{x+1}, by (LI1) and |C_x| = ℵ_{x+1}. So F_x is
     ℵ_{x+2}-c.c. (4.1(b)), and 𝕃_x = ℙ_{x+1} is ℵ_{x+2}-c.c., since ℙ_x has dense size ≤ x^{|x|} = x⁺
     (Lemma 2.1(b)). These are the facts cited in 10.7's "non-fixed segment starts" (s = x), its "small parts at
     fixed-point blocks" (antichains of 𝕃_x of size ≤ ℵ_{x+1} lie in the models of B_x), 12.3's bullet on
     coordinates x ∈ F, and 4.1(d)'s cardinal count at ℵ_{x+2}. Adding R^x changes none of these numbers.
  3. *II's strategy Σ^X_x.* It exists by (LI1). Every play it answers has length ≤ ω_x + 1: 4.2(iii)(2), and 10.7's
     corrected play lengths (layer sub-plays ≤ m(x) + 1, main play ≤ ω_x + 1).
  4. *Names.* The C-tops at x are ℙ_x ∗ X_x-names, and (†) is forced by r_{ζ+1}↾(ℙ_x ∗ X_x). The limit rule (N2), the
     names g(x) and g_ζ(x) (N3), and the default above γ̇_x (N4) are statements about ℙ_x ∗ X_x-names. They hold
     for any X_x; only X_x's position as a factor is used.
  5. *Segment starts and Lemma 10.6.*
     - 10.1(e) and 10.7 need X_j trivial at the successor starts j. R is placed only at singular, hence limit,
       coordinates, so this is unchanged.
     - 10.6's antichain of size x⁺ lives in ℙ_x, built from C-components at successor coordinates below x (where X
       is trivial). So it is unchanged, and it forces name tops at x, as before.
  6. *(N5), (N6), (W6), (I3).* These are statements about the models M_ν, the design st, and 𝒜 ⊆ 𝕃_b. They do not
     mention X_x.

  The index sets of Setting 4.0 and 10.0 contain no fixed point: in 4.0, a fixed x ∈ [j_0, δ) would give
  x ≤ |δ| ≤ ℵ_{j_0}. There x lies in the ground and matters only through GCH. So the real cases are 10.7 and 12.3
  (referee F3).

  [TOWER] already runs Theorems 4.3, 9.1 and 10.3 with X_i = P^{ℵ_i} × R^{ℵ_i} at non-fixed limit coordinates
  (Lemma 9.3(b)). R^ν at the non-fixed coordinates of 10.7 / 12.3 is covered by 10.3's argument. At a fixed-point
  coordinate the only new ingredient of 10.7 / 12.3 is the name tops (items 4 and 5),
  and they do not look inside X_x.

  The remaining inputs at η′ do not see X-slots either:
  - the designs, rows and graph results ([COF] 12.7–12.10, 13.2, 13.6–13.8, 14.x; D.1–D.3; [TOWER] 14.1–14.3) are
    ZFC + GCH + □_{η′} constructions in W_{η′}[G_P];
  - LIT-LHR holds in W_{η′} because the C⃗^{(i)} are ⊑-coherent ([TOWER] Cor 4.4's proof);
  - GCH and the cardinals come from (b).
- **(d)** Let η′ < x. Then x ≥ η′⁺⁺, since x is a limit cardinal. X_λ sits in the level λ = x⁺, after W_{η′}, W_{η′}⁺
  and P_Λ^{η′}, and it adds no subset of x. So those models are literally unchanged, and the killer of η′⁺ survives
  ([G] Lemma 5.1; [TOWER] (SC1)).
- **(e)**
  - W_x is W of D.0(iii): a level iteration as in (c), over the model after the levels ≤ ℵ_{j_0} (case (i)), or on
    J = (0, x) (case (ii)).
  - By (c) and (f), D.4's list holds in W_x for the modified iteration. G_P × G_R is X_λ-generic over W_x. So
    D.4(iii)(b) gives the fixed-row win in W_x[X_λ].
  - S := C(λ) ∗ A(λ), computed in W_x[X_λ], is λ-strategically closed there: [F] Lemma 6.1(b) for C, [ELC] Prop 7.1
    for A, [TOWER] 2.3 (Label layer first).
  - [FR] Lemma F.3(d) carries the fixed-row win to W_x[X_λ][G_S] = W_x⁺.
  - A fixed-row win leaves Opponent no w.s. ([FR] F.3(c), last bullet). In W_x[G_P] and W_x the same follows by
    F.3(c), since W_x[G_P × G_R] adds no < λ-sequences over them.
  - The label layer at x in W_x[X_λ] comes from [TOWER] Cor 10.4 / 10.8, through 2.2's design-rule bullet and
    Cor 5.2's addendum (the play argument through the < λ-closed R^x; referee F3). Independently, D.3(a) and D.4(a) give χ(H) > x and H → N_x there.
- **(f)** Induction along 𝔻4. At each singular η, W_η is a level iteration whose X-slots are P^ν, P^ν × R^ν or
  P^x × R^x, all satisfying (LI1) by (a) and [TOWER] 9.3(a). So (c) applies at η with all earlier placements in
  force. (e) at fixed points and [FR] F.8(c) at non-fixed points then hold at every η at once.
  - *Caveat, as in F.8(c).* LH^glob / LH^free at the higher levels become hypotheses about these modified models.
    A Row strategy from W_η[P^η] survives R^η by [G] Lemma 5.2. ∎

**Corollary X.2 (D.5(c), now without the side route) [PROVED modulo D.4's list and X.1].**
- In 𝔻4 over L⁻ with Setting X.0's placement: for every singular η that is not a fixed point of uncountable
  cofinality, Row's fixed moves win 𝔖^{0,T}_η in W_η[X_{η⁺}] and in W_η⁺. So Opponent has no w.s. there.
- Sources: [FR] F.8(c) and F.7 at non-fixed points, X.1(e) at cf-ω fixed points. The game is the plain sparse one
  (Remark B.6).
- Without the placement at fixed points, D.5(b)'s side extension gives "Opponent has no w.s." in W_η⁺.
- So D.5(c) holds in both versions of 𝔻4. It no longer depends on any SKETCH.

## G. Level-exactness and (SL^T): cross-check with [TOWER] §14

*Written 1 Jan 2027, about 16:05 CET, at the coordinator's request. It compares [TOWER] Prop 14.2 / Remark 14.5 (R4)
with D.3–D.4. I checked it against my own text. I did not take the COF agent's summary (R12, pending) on trust; my
conclusion agrees with it.*

**Proposition G.1 (D.4 uses neither (SL^T) nor level-exactness) [PROVED].**
- **(a) What D.4 needs.** 𝔖^{0,T}_η ([FR] Def 1.1) has no commitments and no faulty moves. Row wins at α if more than
  μ targeted b with k_b = k_α have |J_bα| ≤ μ (or one has J_bα = ∅).
  - [FR] F.4(b) / D.4(b) use only the ℵ_{m+1} arms of the star at α, with μ = ℵ_m. An arm is an H-edge x < α of
    level m + 1 (m ∈ J*) with {π_m(x), π_m(α)} ∈ G^{(m)}.
  - The other targets (all H-neighbours) may have any window.
  - Windows enter the proof only in the verification step ([FR] §5.5: "Windows"; D.4: "The windows are D.3(b)").
  - D.4 cites neither [G8] 8.9(b) ((SL^T) for T^π) nor [O2] O5. Its [G8] inputs are 8.7, 8.8, 8.8′ and (U2).
  - [G8] §8.8's text mentions only O5's steps 3 and 5 (recurrence and level). F.4 re-derives both ([FR] Remark 5.2;
    [COF] 6.5). [G8] 8.9 records that O5 uses (SL_I) only in step 7 (referee F3).
  - So level-exact windows on all targeted pairs, i.e. (SL^T), are not used, directly or indirectly.
- **(b) TOWER 14.5(1), levels ≤ s_0.** Arms have level l = m + 1 with m ∈ J*, so m ≥ j_0 + 1 = s_0 + 2 (in case
  (iii) with 10.7's J, s_0 = 0 and m ≥ 2). The block P_pre, where all rows vanish, has size ≤ ℵ_{s_0+1} ≤ ℵ_m. So it
  is part of D.3's A_0 and costs ≤ ℵ_m.
- **(c) TOWER 14.5(2), the misaligned blocks.** 14.5(2) is about 14.0's rows, whose d^b_ζ properly colour only the
  aligned edges H′_b. For those rows the upper range of a misaligned block, in particular P_l, is uncontrolled.
  D.3 uses different rows: D.1's d^b_ζ properly colour H″_b↾{h′ ≤ ζ}, where H″_b = {lev* ≤ b} ⊇ H′_b. On an arm
  (lev* = lev = l ≤ b for every block b ≥ l), each misaligned block b ∈ Mis(l) splits as follows:
  - *Above both heights:* d-colours, which differ by D.1.
  - *Between the heights:* parity (odd copy values against even d-values).
  - *Copy range:* X_b(x) Δ (X_b(α) ∩ x) ⊆ D_x, with |D_x| ≤ ℵ_m. The windows are ρ-defined ([COF] 12.7:
    X_b(v) = {ξ < v : ω_{st(b)} ≤ ρ(ξ, v) < ω_b}).
    - D.2(c) gives ≤ ℵ_m exceptional positions.
    - The ξ with ρ̄(ξ, x) ≤ ρ̄(x, α) add ≤ ℵ_m more, since ρ̄(x, α) < ω_{m+1} ([TOWER] 14.1).
    - At every other copy position, (2.5) gives ρ̄(ξ, x) = ρ̄(ξ, α), and agreement reduces to an earlier block.
  - *Count.* |Mis(l)| ≤ ℵ_m (D.3). In R4's example (13.8(c)), U(l) can exceed e_{n+1}. This happens at arm levels
    too: the arm level σ_1 + 2 has the same U(l) ≥ σ_2 > e_{n+1}. The count is unaffected only because it never uses
    U(l). It counts blocks: for arm levels, l > σ_i forces m ≥ σ_i + 1 (m is a successor and σ_i a limit), and the
    count ≤ ℵ_{σ_i+1} ≤ ℵ_m applies (referee F3).
  - *Block m itself* is bounded by the π_m-adjacency: S_{xα} ⊆ max(π_m(x), π_m(α)) + 1.
  - [COF] Lemma 12.3's closure gives |agree| ≤ ℵ_m.
  So 14.5(2)'s open question ("whether the actual agreement is ≤ ℵ_l on a large class of edges") is answered
  positively for D.3's rows on the edges of level m + 1 (m ∈ J*): ≤ ℵ_m on arms, and ≤ ℵ_{m+1} in general. The
  general bound is D.3(b)'s proof with S_{xα} replaced by P_m: block m then costs ≤ ℵ_{m+1}, and every other term
  is ≤ ℵ_m (referee F3). It is not answered for 14.0's rows, and not at levels ≤ s_0.
- **(d) Full blocks.** D.0's designs (12.7, 13.8(c)) have Z = ∅. The hybrid rows' full blocks (cf > ω) are not
  checked here.
- **(e) 14.2–14.4 stay valid for D.3's rows.** 14.2's covering W(u, r̄) is defined from the design alone. Its
  separation steps use:
  - "d-colours differ on aligned edges": this holds, since H′_b ⊆ H″_b;
  - parity: at the blocks m ∈ J*, the upper values 2·⟨d^m_ζ(v), E^m_v(ζ)⟩ are still even;
  - separation there: the pairing ⟨·,·⟩ is injective, so these values differ whenever the d^m_ζ differ.
  So 14.3, re-applied in W[G_P × G_R] where D.3's rows live, gives the commitments (W) and "no faulty move" for
  D.3's rows too. The families 𝒲_b are the same, and they do not depend on G_R.
- **(f) A by-product.** Take the targets T^π_a := {b < a : {b, a} ∈ H, lev(b, a) = m + 1 for some m ∈ J*, {π_m(b), π_m(a)} ∈ G^{(m)}}. On
  them, D.3(b) gives |J_ba| ≤ ℵ_{lev(b,a)−1}. That is the shape of (SL^T) at D.0's fixed points, for D.3's rows in
  W[G_P × G_R]. Whether [O2]'s reply-layer use of (SL^T) transfers to ℵ_δ fixed points (index set J*, singular
  window sizes, cf. [FR] Remark 1.2) is **not checked**. It is the reply layer, which is outside this task.
- **(g) Conclusion.** No downgrade of D.3, D.4 or D.5(c) is needed. ∎

## H. Referee record, phase 3

**Referee F3** (blind; Claude Opus 5.5; read-only, no web, no code; 1 Jan 2027, about 16:07–16:17 CET). It checked
§F (X.0, X.1(a)–(f), X.2), §G (G.1(a)–(g)) and the D.5 edits against [FR], [TOWER] §§2, 4, 9, 10, 12, 14–15, [COF]
12.7–12.10 and 13.2–13.8, and [G8] 8.9. On X.1(c) it did its own grep of every X_i, X_x, Σ^X, "X-component" and
"remainder" in [TOWER] §§4, 9, 10, 12.

**Verdict:** no failing step, no downgrade.
- HOLDS: X.1(a)–(f), X.2, G.1(a), (b), (d)–(g).
- HOLDS WITH FIX: G.1(c) and the D.5 edits. Both were wording fixes, and both are applied.

On the coordinator's question, it answered independently: D.4 does not use (SL^T) or level-exact windows, directly or
through [G8] 8.9 / O5. [TOWER] 14.5(1) and (2) do not break D.3(b) on the arms. It re-derived D.1's H″_b colourings,
D.2(a)–(c), the copy-range inclusion and |Mis(m+1)| ≤ ℵ_m for both designs.

Required fixes (applied):
1. G.1(c):
   - the ≤ ℵ_{m+1} bound for general level-(m+1) edges is D.3(b)'s proof with S_{xα} replaced by P_m;
   - R4's U(l) phenomenon also occurs at arm levels (σ_1 + 2). The count is safe only because it never uses U(l).
2. D.5(c): "in 𝔻4 as defined" now reads "in the version with X_{η⁺} = P^η at fixed points".

Optional remarks (applied):
- X.1(c): the index sets of 4.0 and 10.0 contain no fixed point, so the real cases are 10.7 and 12.3; R^ν at
  non-fixed coordinates of 10.7 / 12.3 is covered by 10.3's argument; §0 now says §§4, 9, 10, 12.
- X.1(b): (SC1) is now justified by strategic closure; (SC2) is mentioned; "Cor 3.3 for ν = λ".
- G.1(a): the O5 step 3/5/7 pointer.
- G.1(e): 14.3 is re-applied in W[G_P × G_R]; parity and the pairing's injectivity are now separate bullets.
- X.1(e): the label layer is cited via Cor 10.4 / 10.8 with 2.2's design rule and Cor 5.2's addendum.
