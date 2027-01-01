# FREE.md: the free coordinate at every non-fixed-point singular (Erdős #1175, κ = ℵ1)

Written 1 Jan 2027, from 14:30 CET. Labels: **PROVED** (complete argument here, self-checked), **PROVED modulo X**
(X used as a black box and named), **SKETCH**, **HOPE**. Text only; no web; no code run. Referee record: §9.

**Sources.**
- [G8] = p1175guess/GUESS.md §8, in its 14:52 version. Its Theorem 8.6 is there PROVED modulo LIT-ρ, SCP_ω,
  LIT-LHR, [O2] O8.4 and [F] 5.1–5.6 (Referee 4, §8.12). I use:
  - Lemmas 8.1, 8.3 and 8.7;
  - §8.8: Lemma 8.8.0, Lemma 8.8 with steps (A)–(E), Corollary 8.8′, the fusion (U2), (U3), and "Legitimacy";
  - §8.9 and §8.10.

  [G8] Theorem 1.1 is GUESS Theorem 1.1 (I1).
- [COF] = p1175cof/COF.md: Theorem 5.2; Lemmas 5.1 and 5.4; §§6.2–6.8; §10 including 10.6; §11.
- [TOWER] = p1175glob/TOWER.md, refereed (R1): 2.2; Definition 2.3 (𝔻4); Lemma 2.4; Lemma 3.2; Setting 4.0;
  Theorem 4.3 with Remark (4); Corollaries 4.4 and 5.2; LH^rep; Theorem 5.3; Corollary 5.4.
- [G] = p1175glob/GLOBAL.md: §3.1 profiles, §3.2 (P-pos), Lemmas 5.1–5.2, §7 hypothesis list.
- Others:
  - [LABEL] = p1175reply/LABEL.md;
  - [R] = p1175reply/REPLY.md (Proposition W, Theorem U);
  - [O] = p1175opp/OPP.md (Theorem M, Cor M.1);
  - [O2] = p1175opp/OPP2.md;
  - [F] = p1175f/repo/README.md (§2, Def 6.0).
- [E, Lemma 8.2] is used in the cofinality-free form of [COF] Cor 1.3, with |Δ′(b, r)| ≤ |r| + ℵ0, just as [G8]
  Lemma 8.1 uses it.

**How [G8] is used.** Theorem F.4 below is [G8] Theorem 8.6 at ℵ_δ. It is labelled PROVED modulo the ℵ_δ forms of
8.6's cited inputs:

| [G8]'s input at ℵ_ω | what replaces it at ℵ_δ |
|---|---|
| LIT-ρ, LIT-LHR | the same |
| SCP_ω ([LABEL] 3.1) | SCP_δ with a base ((G2): [COF] 6.2 + 10.6, or [TOWER] Theorem 4.3) |
| [F] 5.1–5.6 (P, attach, raise, continuous limits F1_m) | [COF] Lemmas 5.1 and 5.4, and 10.3 (Raise with a base) |
| [LABEL] 4.2–4.4 (staircase, diagonal ladder, fusion) | [COF] Lemmas 6.4–6.5, Theorem 6.6, and 10.6 |
| [G8] Lemma 8.1 (rows) | Lemma F.1 below, built on [COF] Theorem 10.2 |
| [O2] O8.4 (χ(G^{(m)}) = ℵ_{m+1} in L[K]) | **Lemma F.2 below** (χ(G^{(m)}) > ℵ_m from SCP_δ; no extra input) |
| [E, Lemma 8.2] | [COF] Cor 1.3 |

[G8] §8.8's text is used step by step, with the changes listed in §5. Each step is cited by name, so any later
change to [G8] can be checked against that list.

## 0. Summary

| item | status |
|---|---|
| Definition 1.1: the label game 𝔖^{0,T}_η at every singular η | definition |
| **Lemma F.1** (= [G8] Lemma 8.1 with a base): free data in [COF] Theorem 10.2's rows | PROVED modulo LIT-ρ, [E, Lemma 8.2] |
| **Lemma F.2**: the tower capture SCP_δ alone gives χ(G^{(m)}) > ℵ_m for every successor m ∈ (j_0, δ) | PROVED, from SCP_δ |
| Corollary F.2′: [G8] §8.10's transport item (T^χ) follows from (T0) + LIT-LHR, with Z_m = G^{(m)} | PROVED |
| Lemma F.3: [G8] Lemmas 8.3, 8.7 and 8.8.0 at ℵ_δ; fixed-row wins survive λ-strategically closed forcing | PROVED |
| **Theorem F.4** (= [G8] Theorem 8.6 at every non-fixed-point ℵ_δ, any cofinality, over any good ground) | PROVED modulo 8.6's cited inputs at ℵ_δ (table above) |
| §5.6: where cofinality > ω and the base j_0 enter | analysis; each point checked in §5 |
| Corollary F.5: [COF] §10's models | PROVED modulo the same |
| **Corollary F.6**: [COF] §11's single model, all non-fixed-point singulars at once | PROVED modulo the same and [COF] Lemma 11.3 or 11.5 |
| **Corollary F.7**: 𝔻4 (and 𝔻4↾φ_0), in W_η, W_η[P^η] and W_η⁺ | PROVED modulo the same and [TOWER] Lemma 5.1, Theorem 4.3 |
| **Proposition F.8**: R^η in 𝔻4. (a) It need not be forced; (b) "no Opponent w.s." reaches W_η⁺; (c) the optional slot X_{η⁺} := P^η × R^η, after 𝒬's Q(η⁺) and before C(η⁺) ∗ A(η⁺), is consistent | (a), (b) PROVED (modulo F.4); (c) PROVED modulo [TOWER]'s profile lemmas and [G] Lemmas 5.1–5.2 |
| Remark 1.2: [O] Cor M.1 at ℵ_δ (Theorem M with singular window sizes) | not checked (HOPE) |
| [G8] Theorem 1.1 at cf η > ω | not checked (SKETCH pointer, §7(b)) |

**Bottom line.**
- **Theorem 8.6 holds at every non-fixed-point singular η = ℵ_δ, of any cofinality**, modulo 8.6's inputs at ℵ_δ:
  - in [COF] §10's models;
  - in [COF] §11's single model, for all such η at once;
  - in W_η, W_η[P^η] and W_η⁺ of 𝔻4.

  Conclusion: Opponent has no winning strategy in the first layer 𝔖^{0,T}_η.
- **The free-coordinate layer is local to one level.** Stabilisation, chromatic choice and capture at level m all
  live on ω_{m+1} and in block B_m.
  - Cofinality > ω enters only through [COF]'s staircase of length δ and diagonal ladder of type ℵ_δ. There R adds
    only unions of R-parts, which < λ-closure covers.
  - The base enters twice. The agreement count needs m ≥ j_0, and the chromatic input needs m − 1 ∈ J. So the free
    coordinates live on J* = the successors in (j_0, δ).
- **New: χ(G^{(m)}) > ℵ_m follows from the tower capture itself** (Lemma F.2). This removes [O2] O8.4 from the list
  of inputs, and it makes (T^χ) a consequence of (T0) + LIT-LHR with no appeal to killers or [ELC].
- **R^η fits 𝔻4 in either of two ways.**
  - As a side forcing that is never forced. A product argument through C(η⁺) ∗ A(η⁺) carries "no Opponent w.s." to
    W_η⁺, where P_Λ^η is forced.
  - Or in the slot X_{η⁺} = P^η × R^η. In 𝔻4, Q(η⁺) lies in 𝒬, long before R^η. What A(η⁺) needs of H_{η⁺} is
    [TOWER] Lemma 3.2, whose only demand on X_{η⁺} is dense size ≤ η⁺; P^η × R^η meets it.

  Either way the R^η for different η do not interfere, and "small forcing first", (SC1)–(SC3), the builder half of
  (P-pos), and the capture at every other η′ are kept.
- **Not addressed** (as in [G8] (U4)): υ ≠ 0, the reply layer, and fixed points (which have no base).

## 1. Setting and the game

**Setting F.0.**
- δ is a limit ordinal with |δ| < ℵ_δ, so η = ℵ_δ is not a fixed point. λ = η⁺, and cf δ is arbitrary.
- j_0 is a *base* ([COF] §10): j_0 < δ, j_0 = 1 or a successor, and |δ| ≤ ℵ_{j_0}.
  - J = [j_0, δ); I_m = (m, δ) for m ∈ J; lev*(u, v) = max(j_0, lev(u, v)).
  - The blocks are B_pre = [0, ω_{j_0}) and B_n = [ω_n, ω_{n+1}) for n ∈ J, as in [COF] 10.6.
- **J* = {m ∈ J : m = n + 1 for some n ∈ J}** is the set of successor ordinals in (j_0, δ). It is cofinal in δ.
- For κ < η, **n_0(κ)** is the least n ∈ J with κ < ω_n. It is j_0 or a successor: if n > j_0 is a limit and
  κ < ω_n = sup_{k<n} ω_k, then κ < ω_k for some k ∈ [j_0, n).

**Good grounds.** A *good ground* for (δ, j_0) is a model W ⊨ ZFC + GCH with a fixed well-order ◁ of H(Θ)^W and
⊑-coherent C-sequences C⃗^{(i)} on ω_{i+1} (i ∈ J) with C_{α+1} = {α} ([F] Def 6.0), such that:
- (G1) for i ∈ J and β < ω_{i+1}, G^{(i)}↾β is countably chromatic.
  - G^{(i)} = G(C⃗^{(i)}) is the LHR graph of [F] §2: α < β are adjacent iff α ∈ N^{LHR}_β.
  - LIT-LHR gives (G1) for every ⊑-coherent C-sequence on a regular cardinal ([COF] 13.1(c), [TOWER] Cor 4.4).
- (G2) SCP_δ with base j_0 holds for ⟨C⃗^{(i)} : i ∈ J⟩, in the form (a)–(e) of [TOWER] Theorem 4.3. That is
  [COF] Lemma 6.2 with the conventions of [COF] 10.6.

Examples:
- (i) V[K], where K is Q^J-generic over a GCH model V ([COF] 10.6, Lemma 10.1(d));
- (ii) V[G], for a level iteration for (δ, j_0) ([TOWER] Theorem 4.3). In particular, W_η of 𝔻4 ([TOWER] Lemma 5.1).

**Objects.** Let W be a good ground.
- P = P^η is [COF] §5.3's □_η-forcing, computed in W. In W[G_P] we have ρ, <_i and h_v = ⟨ht_i(v) : i ∈ J⟩.
- **H = H^{(J,δ)}** ([COF] 10.6): u < v are adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every i ∈ J with
  i ≥ lev*(u, v). H satisfies (A_J). The d^i_ζ (i ∈ J, ζ < ω_{i+1}) are proper ω-colourings of H_i↾L^i_ζ
  ([COF] Theorem 10.2).
- **R = R^η** has as conditions the functions s with dom s ⊆ λ, |dom s| ≤ η, and s(v) = ⟨π_m(v) : m ∈ J*⟩ with
  π_m(v) < ω_{m+1}. It is ordered by extension, and |R| ≤ (λ·η^{|δ|})^η = λ under GCH.
- For m ∈ J* and ζ < ω_{m+1}, c^{(m)}_ζ is the ◁-least proper ω-colouring of G^{(m)}↾ζ, which exists by (G1).
- In W[G_P × G_R], π_m: λ → ω_{m+1} is the union of the m-components; it is total by density. Put
  **E^m_v(ζ) = c^{(m)}_ζ(π_m(v)) + 1 for ζ > π_m(v), and E^m_v(ζ) = 0 otherwise** (m ∈ J*, ζ < ω_{m+1}).

**Definition 1.1 (𝔖^{0,T}_η for any singular η).**
- The game has λ steps. At step a, Row plays a row z_a: D_a → ω (D_a = a × η) and a target set T_a ⊆ a. Then
  Opponent plays a label k_a < η. Put J_ba = {j ∈ D_b : z_b(j) = z_a(j)}.
- Row wins at step a if either:
  - some b ∈ T_a with k_b = k_a has J_ba = ∅; or
  - for some infinite cardinal μ < η, |{b ∈ T_a : k_b = k_a, |J_ba| ≤ μ}| > μ.

  Opponent wins if Row never wins.
- At η = ℵ_ω this is [O] Cor M.1's 𝔖^{υ,T} with υ ≡ 0 (there μ = ℵ_n). With υ ≡ 0, every pair with |J_ba| < η
  counts as unseparated.
- Every Row win in this file uses μ = ℵ_m with m ∈ J*, a successor cardinal. So it is a win under any reading of
  "some μ" whose range contains these ℵ_m, including the reading hardest for Row (successor cardinals only).

**Remark 1.2 ([O] Cor M.1 at ℵ_δ) [HOPE].** 𝔖^{0,T}_η matters because "Row wins 𝔊^{T,W}_η" implies "Row wins
𝔖^{υ,T}_η" ([O] Cor M.1, via Theorem M).
- At ℵ_ω every window size < η is ≤ ℵ_n for some n. When Theorem M's greedy choice of points j(b) ∈ J_ba reaches a
  window of size ℵ_n, it has used fewer than ℵ_n points.
- At ℵ_δ with δ > ω, a window can have singular size μ < η, and the points already used for smaller windows can
  number μ. So Theorem M at ℵ_δ needs an extra argument. An induction on singular μ looks possible.
- This is not checked here. It affects what 𝔖^{0,T}_η means at ℵ_δ, not the theorems below.

## 2. Free data with a base (= [G8] Lemma 8.1 at ℵ_δ)

*Indexing.* [G8] uses [F]'s blocks, where P_{m+1} (of size ℵ_{m+1}) is built on the tree <_m. This file uses [COF]'s
indexing: P_m has size ℵ_{m+1}, is identified with ω_{m+1}, and is built on <_m. So [G8]'s block P_{m+1} is
[COF]'s P_m.

**Lemma F.1 [PROVED modulo LIT-ρ and [E, Lemma 8.2]].** Assume □_{ℵ_δ} (with its ρ), and let H on λ satisfy (A_J)
with colourings d^i_ζ. Let I ⊆ J, and for m ∈ I let E^m: λ → ω^{ω_{m+1}} be arbitrary.
- Define Φ^E as in [COF] Theorem 10.2: blocks P_0 of size ℵ_{j_0} and P_i (i ∈ J); Φ(v)↾P_0 ≡ 0; injections
  π_i: ω_i → P_{<i}. The one change is that for m ∈ I and ht_m(v) < ζ < ω_{m+1},

    R_m(v)(ζ) = 2·⟨d^m_ζ(v), E^m_v(ζ)⟩  (⟨·,·⟩ a pairing on ω).

- The copy clause (ζ ≤ ht_i(v)) is unchanged. It copies the modified blocks.

Then:
- (a) every H-edge {u, v} has Φ^E(u) ≠ Φ^E(v) and |agree(Φ^E(u), Φ^E(v))| ≤ ℵ_{lev*(u,v)};
- (b) let x < α be an H-edge with lev(x, α) = m + 1 for some m ∈ I, and put

    S_{xα} = {ζ < ω_{m+1} : ζ > max(ht_m(x), ht_m(α)), d^m_ζ(x) = d^m_ζ(α), E^m_x(ζ) = E^m_α(ζ)}.

  If |S_{xα}| ≤ ℵ_m, then |agree(Φ^E(x), Φ^E(α))| ≤ ℵ_m, and the H-realisation window satisfies |J_{xα}| ≤ ℵ_m.

*Proof.* For an edge u < v, write A_i = agree(R_i(u), R_i(v)) ⊆ P_i (i ∈ J), A_0 ⊆ P_0, and
A_{<i} = A_0 ∪ ⋃_{k∈J∩i} A_k.
- *Blocks i ∈ J with ρ(u, v) < ω_i.*
  - Then u <_i v and {u, v} ∈ H_i. In the upper range ζ > ht_i(v), u, v ∈ L^i_ζ, so d^i_ζ(u) ≠ d^i_ζ(v). If i ∈ I,
    the pairs ⟨d, E⟩ then differ too. So this range contributes no agreement, as in [COF] 5.2 / 10.2.
  - In the middle range (ht_i(u), ht_i(v)] one value is even and the other odd. ζ = ht_i(u) is one point.
  - The lower range is the copy clause, exactly as in [COF].
  - So [COF] Theorem 5.2's bound |A_i| ≤ |Inc| + 1 + |A_{<i}| holds, with Inc = {ξ < u : ρ̄(ξ, u) ≤ ρ̄(u, v)}.
- (a) Let l = lev*(u, v).
  - |A_{<l}| ≤ |P_{<l}| = ℵ_l.
  - For i ∈ J with i ≥ l: ρ(u, v) < ω_l ≤ ω_i, and |Inc| < ℵ_l, since ρ̄(u, v) = e^l_v(u) < ω_l and LIT-ρ (a).
  - By induction on i, |A_{<i}| ≤ ℵ_l. Successor steps use the bullet above. At limits i, |A_{<i}| ≤ |i|·ℵ_l = ℵ_l,
    since |i| ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_l ((β1) of [COF] §10).
  - Φ^E(u) ≠ Φ^E(v) at block l, at any ζ > ht_l(v). This is [COF] 10.2's proof.
- (b) Here lev(x, α) = m + 1 > j_0, so lev* = m + 1.
  - *Below block m.* |A_{<m}| ≤ |P_{<m}| = ℵ_m.
  - *Block m.* Here ρ(x, α) ≥ ω_m, so the d^m_ζ need not separate x and α.
    - At most ℵ_m coordinates have ζ ≤ max(ht_m(x), ht_m(α)) < ω_{m+1}.
    - Above both heights, R_m(x)(ζ) = R_m(α)(ζ) iff ζ ∈ S_{xα}.
    - So |A_m| ≤ ℵ_m.
  - *Blocks i ∈ J with i > m.* ρ(x, α) < ω_{m+1} ≤ ω_i, so the first bullet applies with
    |Inc| ≤ |ρ̄(x, α)| + ℵ0 ≤ ℵ_m. Here ρ̄(x, α) = e^{m+1}_α(x) < ω_{m+1}, as in [COF] 5.2 with l = m + 1, and
    LIT-ρ (a) gives the bound.
  - *Induction on i ∈ J, i > m.* |A_{<i}| ≤ ℵ_m. At limits, |A_{<i}| ≤ |i|·ℵ_m = ℵ_m because |i| ≤ ℵ_{j_0} ≤ ℵ_m.
    **This is where m ≥ j_0 is used.** So |agree(Φ^E(x), Φ^E(α))| = |A_{<δ}| ≤ ℵ_m.
  - *Window.* The rows are z_a(c, ξ) = ⟨Φ^E_a(ψ_a(c)), Φ^E_a(ξ)⟩, with ψ from [E, Lemma 8.2] for the same □_{ℵ_δ}.
    - As in [R] Proposition W and [COF] Cor 6.8(a), J_{xα} ⊆ (ψ_x⁻¹[A] ∪ Δ′) × A. Here
      A = agree(Φ^E(α), Φ^E(x)), ψ_x is injective, and |Δ′| ≤ |ρ(x, α)| + ℵ0 ≤ ℵ_m.
    - So |J_{xα}| ≤ (ℵ_m + ℵ_m)·ℵ_m = ℵ_m. ∎

*The case used.* Take E^m as in Setting F.0, and suppose {π_m(x), π_m(α)} ∈ G^{(m)}.
- For every ζ > max(π_m(x), π_m(α)), c^{(m)}_ζ properly colours G^{(m)}↾ζ, so E^m_x(ζ) ≠ E^m_α(ζ).
- Hence S_{xα} ⊆ max(π_m(x), π_m(α)) + 1, which has size ≤ ℵ_m, and (b) applies.

This is [G8] §8.6 "Data". Any graph Z_m on ω_{m+1} with countably chromatic initial segments can replace G^{(m)}
here; [G8] §8.10 uses the [Elc26] killers.

## 3. The chromatic input comes from the tower

[G8] Theorem 8.6 uses χ^{L[K]}(G^{(m)}) = ℵ_{m+1} ([O2] Prop O8.4) in Lemma 8.7. For other models, [G8] §8.10
(after Referee 4) obtains the needed graph Z_m from the [Elc26] killer of ℵ_{m+1}, via GLOBAL (E1) and (E4). The
tower capture gives G^{(m)} itself, with no further input.

**Lemma F.2 [PROVED, from (G2) alone; GCH is not used].** Let W ⊨ ZFC satisfy SCP_δ with base j_0 ((G2)) for ⊑-coherent
C⃗^{(i)} (i ∈ J) with C_{α+1} = {α}. Let m ∈ J*, so m = n + 1 with n ∈ J. Then χ^W(G^{(m)}) > ℵ_m.

*Proof.* Let c: ω_{m+1} → ω_m be in W. We find a monochromatic edge. Write C = C⃗^{(m)} and S_k = c⁻¹(k) for k < ω_m.
- *Thin colours.* Call k *thin* if some f_k < ω_{m+1} has the property that no β ∈ S_k has both β ≥ f_k and
  min C_β > f_k. Let f* be the supremum of the f_k over the thin k. There are ≤ ℵ_m of them and ω_{m+1} is regular,
  so f* < ω_{m+1}.
- *A non-thin colour at the top.* Apply (G2) with x = c and g ∈ ∏_{i∈J} ω_{i+1}, where g(m) = f* and g(i) = 0 for
  i ≠ m. This gives M′_ν, t_ζ and χ(i) = sup(M′^{(i)} ∩ ω_{i+1}).
  - By (a), |M′^{(m)}| = ℵ_m, so χ(m) < ω_{m+1}.
  - By (b), min C_{χ(m)} > f*. Since C_{χ(m)} ⊆ χ(m), also χ(m) > f*.
  - Let k = c(χ(m)). Then k is not thin. Otherwise β = χ(m) ∈ S_k would have β ≥ f_k and min C_β > f_k, since
    f* ≥ f_k.
- *The set to capture.* Put A = {t ∈ ∏_{i∈I_n} ω_{i+1} : c(t(m)) = k}. Note that m ∈ I_n.
  - *A is large-min-C cofinal on I_n.* By [F] §2 this means: for every f, some t ∈ A has t ≥ f and
    min C^{(i)}_{t(i)} > f(i) for all i ∈ I_n.
    - Given f, take β ∈ S_k with β ≥ f(m) and min C_β > f(m); it exists because k is not thin.
    - Put t(m) = β and t(i) = f(i) + 2 for i ∈ I_n ∖ {m}. Then min C^{(i)}_{f(i)+2} = f(i) + 1 > f(i), so t ∈ A
      works.
  - *A ∈ M′^{(n+1)}.* A is definable in H(Θ) from c, k, n, m and δ.
    - c ∈ M′_0. δ = sup dom g with g ∈ M′_0, so δ ∈ M′^{(j_0)} ≺ H(Θ). With ω_{j_0} ⊆ M′^{(j_0)} and |δ| ≤ ℵ_{j_0}
      ((β1)), this gives δ ⊆ M′^{(j_0)} ⊆ M′^{(n+1)} (referee nit).
    - k < ω_m = ω_{n+1}, and ω_{n+1} ⊆ M′_ν for ν ∈ B_n.
    - M′^{(n+1)} ≺ H(Θ)^W by (a).
- *Capture.* By (e) (n ∈ J), t_ζ ∈ A for some ζ ∈ B_n. By (c) (bl(ζ) = n, m ∈ I_n), t_ζ(m) ∈ N^{LHR,m}_{χ(m)}.
  So t_ζ(m) < χ(m) are adjacent in G^{(m)}, and c(t_ζ(m)) = k = c(χ(m)). ∎

*Remarks.*
- The proof uses block n = m − 1 of the tower. Its models have size ℵ_m and contain all colours < ω_m, and they
  capture at coordinate m below a top χ(m) of cofinality cf ω_m. This is the idea of [F] Theorem R_m at a single
  coordinate, with no □-side.
- It needs (e) at block n. [TOWER] 4.3 and [COF] 10.6 give (e) for n ∈ J but not for B_pre, hence m ∈ J*. [COF]
  Lemma 6.2 without a base (|δ| ≤ ℵ1) also gives (e) at n = 0, which yields m = 1 as well. Nothing below needs m = 1.
- Only χ > ℵ_m is obtained, not [O2] O8.4's χ = ℵ_{m+1}. Lemma 8.7 needs only the former.
- At ℵ_ω in L[K], Lemma F.2 with j_0 = 1 gives [G8] Theorem 8.6 for the levels m ≥ 2 without [O2] O8.4. The star
  needs only one level, so this is enough.

**Corollary F.2′ ((T^χ) from (T0) + LIT-LHR) [PROVED].** In [G8] §8.10's terms:
- In any design, (T0) at η, together with LIT-LHR (for the countably chromatic initial segments), implies (T^χ) at η for every m ∈ J*, with Z_m = G^{(m)} and its LHR colourings. Here
  (T0) is the tower capture SCP in W_η for the frame's C-sequences, with the block structure of [COF] 10.6 /
  [F] 9.2.
- This is independent of [G8]'s killer route (GLOBAL (E1), (E4)). Both routes work in 𝔻4:
  - (T0) is [TOWER] Theorem 4.3;
  - the killers of ℵ_{m+1} (m ∈ J*, so ℵ_m is regular) are built in levels below η and survive by (SC1).

*Proof.* Lemma F.2 in W_η. (G1) there is LIT-LHR. ∎

## 4. Transfer lemmas at ℵ_δ

**Lemma F.3 [PROVED].** Let W be a good ground, and let P and R be as in Setting F.0.
- (a) ([G8] Lemma 8.7, ZFC.) Let G be a graph on Z, μ infinite, χ(G) > μ and V: Z → P(μ). Then some θ* ∈ Z has
  V(θ*) ⊆ ⋃_{β∈N_G(θ*)} V(β). [G8]'s proof uses no cardinal arithmetic and applies verbatim.
- (b) ([G8] Lemma 8.8.0 at ℵ_δ.) R is < λ-closed, since a union of < λ conditions has ≤ η vertices, and |R| = λ.
  - P is (ℵ_δ + 1)-strategically closed ([COF] Lemma 5.4), so it adds no sequences of length ≤ ℵ_δ. Hence
    R^{W[G_P]} = R, R is < λ-closed in W[G_P], and P × R ≅ P ∗ Ř.
  - P × R is (ℵ_δ + 1)-strategically closed. Player II plays P's strategy on the first coordinate and unions on the
    second. At a stage ξ ≤ ℵ_δ, the R-parts form a descending sequence of length < λ.
  - P × R is (η + 1)-strategically closed and of size λ (so λ⁺-c.c.), so it preserves cardinals, cofinalities and
    GCH.
  - In W[G_P × G_R], the objects ⋃G_P, ρ, <_i, h_v, lev, H, the G^{(i)}, the d^i_ζ, the c^{(m)}_ζ and (A_J) are as in
    W[G_P], and H(λ) is as in W.
- (c) ([G8] Lemma 8.3 / Lemma 2.1 at ℵ_δ.) Let W′ ⊆ W″ be models with the same H(λ) and with λ = η⁺ in both; for
  example, W″ = W′[G] for a forcing that adds no sequences of ordinals of length < λ.
  - If Opponent has a winning strategy in 𝔖^{0,T}_η in W′, then the same strategy wins in W″.
  - So if Row wins in W″ with fixed moves, Opponent has no winning strategy in W′.
- (d) (Fixed-row wins survive λ-strategically closed forcing.) Let ⟨(z_a, T_a) : a < λ⟩ ∈ W′ be fixed Row moves that
  win 𝔖^{0,T}_η in W′, meaning that every labelling k: λ → η in W′ has a step where Row wins. Let S ∈ W′ be
  λ-strategically closed. Then the same moves win in W′[G_S].

*Proof.*
- (a), (b): as cited. The only point in (b) that depends on cofinality is that the R-part at a limit stage, of any
  cofinality ≤ ℵ_δ, is a union of < λ conditions.
- (c): the proof of [G8] Lemma 2.1 uses only that λ = η⁺ in both models and that H(λ)^{W″} = H(λ)^{W′}.
  - Positions of length < λ, "Row wins at a", and window sizes are all elements or properties of H(λ).
  - Suppose a play in W″ follows σ and Row wins at step a. Its position at a + 1 is in W′, and there it can be
    continued according to σ. This contradicts σ winning in W′.
  - Against fixed Row moves, an Opponent strategy produces a labelling, so a fixed-row Row win in W″ beats it.
- (d): the argument of [G] Lemma 5.2.
  - Suppose s_0 ⊩_S "k̇: λ → η, and Row never wins against k̇".
  - In W′, build a play ⟨s_a : a < λ⟩ of the strategic-closure game below s_0. At successors, s_{a+1} ≤ s_a decides
    k̇(a) = k*(a). At limits, II's winning strategy gives s_a.
  - Then k* ∈ W′ is a labelling, so Row wins against k* at some step a.
  - That win depends only on k*↾(a + 1) and the fixed moves, and s_{a+1} ⊩ k̇↾(a + 1) = k*↾(a + 1). This is a
    contradiction. ∎

## 5. Theorem 8.6 at every non-fixed point

**Theorem F.4 (free-coordinate capture at ℵ_δ) [PROVED modulo [G8] 8.6's cited inputs at ℵ_δ: LIT-ρ, LIT-LHR,
(G2), [COF] Lemmas 5.1, 5.4, 10.3, §§6.3–6.6 and 10.6, [F] Theorem 9.6's task bookkeeping, [R] Proposition W's
window inclusion, [E, Lemma 8.2], and the text of [G8] Lemmas 8.7, 8.8, Cor 8.8′ and (U2)].** Let W be a good ground for (δ, j_0).
In W[G_P × G_R], let Φ^π be the map of Lemma F.1 for H = H^{(J,δ)}, I = J* and E^m as in Setting F.0. Let z_a be
its H-realisation rows, with targets T_a = {b < a : {b, a} ∈ H}. Then:
- **(a) (UC^E_δ).** For every labelling c: λ → η there is α < λ with the following property. Let κ = c(α) and
  n_0 = n_0(κ). For *every* m ∈ J* with m ≥ n_0, there are ℵ_{m+1} H-neighbours x < α such that:
  - lev(x, α) = m + 1 and c(x) = κ;
  - π_m(x) = β_m, for a single value β_m with {β_m, π_m(α)} ∈ G^{(m)};
  - |J_{xα}| ≤ ℵ_m.
- **(b)** Row wins 𝔖^{0,T}_η with the fixed moves (z_a, T_a).
- **(c)** Opponent has no winning strategy in 𝔖^{0,T}_η in W[G_P], nor in W.

(b) follows from (a).
- Against fixed moves, an Opponent strategy yields a labelling c ([R] Theorem U's proof).
- Take the α of (a) and any m ∈ J* with m ≥ n_0. The ℵ_{m+1} arms are targeted, have label κ and have windows
  ≤ ℵ_m. So |{b ∈ T_α : k_b = k_α, |J_bα| ≤ ℵ_m}| > ℵ_m, and Row wins at α with μ = ℵ_m in Definition 1.1.

(c) follows from (b) by Lemma F.3(c), applied twice:
- to W[G_P] ⊆ W[G_P][G_R], since R adds no sequences of length ≤ η over W[G_P] (Lemma F.3(b));
- to W ⊆ W[G_P × G_R], since P × R adds none over W.

The rest of this section proves (a). It follows [G8] §8.8 with the changes stated.

### 5.1 Stabilisation at a level ([G8] Lemma 8.8 at ℵ_δ)

Level-m triples (m ∈ J), ≤_m, monotone maps, stability and heredity follow [G8] §8.8's conventions, with
I_m = (m, δ) and P × R over W. For t = (q, y, g), m ∈ J* and β < ω_{m+1}, V^m_t(β) is the set of k < ω_m for which
some r ≤ q and v satisfy all of:
- y <_{m+1} v ≤ γ_r;
- min C^{(i)}_{h_v(i)} > g(i) for every i ∈ I_m;
- r ⊩ ċ(v) = k;
- v ∈ dom r^R and r^R(v)(m) = β.

For m ∈ J ∖ J*, use U_m ([COF] §6.3). These maps are monotone ([G8] Cor 8.8′, "Monotonicity", verbatim).

**Lemma 8.8 at ℵ_δ.** [G8] Lemma 8.8 is stated "over any GCH ground in which [F] 5.1–5.6 hold". Read it with [COF]
Lemma 5.4 in place of [F] 5.1–5.6, for every m ∈ J (limit m and m = j_0 included). Let ⟨F_β : β < ω_{m+1}⟩ be
monotone maps into P(ω_m), and let t_0 be a triple with y_0 = γ_{q_0}. Then there is t* ≤_m t_0 with
y* = γ_{q*} > y_0 and ρ(y_0, y*) = 0 that is stable for every F_β.

*The points of [G8]'s proof that depend on cofinality or on the base, re-checked:*
- (A) and the successor steps of (B) use attach, with ρ = 0 ([F] 5.5(a), per Referee 4; [COF] Lemma 5.4 at ℵ_δ),
  and LIT-ρ (b). The counting step needs only F(·) ⊆ ω_m: there cannot be pairwise distinct k_ν < ω_m for all
  ν < ω_{m+1}. This also holds for limit m.
- Limits λ′ < ω_{m+1} in (A) and (B): [COF] Lemma 5.4's continuous limits replace F1_m ([F] 5.6). They are stated
  "for 0 ≤ m < δ, with conclusions for every i with m + 1 ≤ i < δ".
  - Thresholds: a sup of < ω_{m+1} values below ω_{i+1} (i ∈ I_m) is below ω_{i+1}, since ω_{i+1} ≥ ω_{m+2} is
    regular. This holds for limit i as well.
  - R-parts: unions of < ω_{m+1} < λ conditions.
- (C), the top at ω_{m+1}:
  - The ladder E has order type ω_{m+1} < ℵ_δ, which [COF] §5.3 allows (ladders of order type ≤ ℵ_δ).
  - The ρ-bound is [G8]'s direct walk computation, ρ(y_ξ, z) = max({ξ} ∪ {ρ(y_{μ+l}, y_ξ) : l < k}) < ω_{m+1}. It
    uses only tp(E ∩ y_ξ) = ξ, the consecutive bounds ρ(y_ξ, y_{ξ+1}) < ω_{m+1}, and LIT-ρ (b). These are facts
    about ρ of the generic □_η, the same at ℵ_δ (as in [COF] Lemma 6.5(b)).
  - The R-part is a union of ℵ_{m+1} < λ conditions.
- (D), (E): heredity and attach, unchanged.

### 5.2 The staircase ([G8] Cor 8.8′ with [COF] Lemma 6.4 in place of [LABEL] 4.2)

There are triples t*_n = (q*_n, y*_n, g*_n) (n ∈ J), conditions r_λ with tops y_λ (λ < δ limit, λ > j_0), and r_δ
with top α_0, such that:
- every clause of [COF] Lemma 6.4 holds, with levels n ∈ J starting at j_0 as in [COF] 10.6;
- in addition, **for every m ∈ J*, t*_m is stable for every V^m(β) (β < ω_{m+1}).**

*Proof.* Run [COF] Lemma 6.4's recursion, with Lemma 6.3 replaced by Lemma 8.8.
- *Level j_0.* Lemma 8.8 with t_0 = (p, γ_p, 0̄) and F = U_{j_0} (one map).
- *Successor level n + 1.* Take t_0 = (q*_n, y*_n, g*_n↾I_{n+1}) and the family ⟨V^{n+1}(β)⟩_β. Here n + 1 ∈ J*,
  since n ∈ J. This also gives stability for U_{n+1} ([G8] Cor 8.8′, "U_m = ⋃_β V^m(β)").
- *Limit level λ < δ.* r_λ and y_λ come from [COF] 6.4's limit rule, with ladder {y*_n : n < λ} ∪ {y_{λ′} : λ′ < λ
  limit}. The R-part is the union of the R-parts of the q*_n (n < λ), at most |δ| < η⁺ conditions. Then apply Lemma 8.8
  with t_0 = (r_λ, y_λ, 0̄) (y_λ = γ_{r_λ}) and F = U_λ.
- *r_δ.* The same limit rule at δ.

Lemma 8.8 gives ρ(y_0, y*) = 0 at each level, so the ρ-inputs of [COF] 6.4 hold: ρ(y*_j, y*_{j+1}) = 0 < ω_{j+2} and
ρ(y_μ, y*_μ) = 0 < ω_{μ+1}. [COF] 6.4's ρ-bound then gives y*_n <_{n+1} α_0 for every n ∈ J. The conditions
descend. ∎

Put ĝ(i) = sup_{n∈J∩i} g*_n(i) < ω_{i+1} ([COF] 10.6), and V^m(β) := V^m_{t*_m}(β) for m ∈ J*.

### 5.3 Setting up

- **Chromatic choice, one level at a time.** Fix m ∈ J*.
  - χ^W(G^{(m)}) > ℵ_m by Lemma F.2, since W is good.
  - Apply Lemma F.3(a) with Z = ω_{m+1}, G = G^{(m)}, μ = ℵ_m and V = V^m (values ⊆ ω_m). This gives
    θ*_m < ω_{m+1} with V^m(θ*_m) ⊆ ⋃_{β∈N(θ*_m)} V^m(β), where N = N_{G^{(m)}}.
  - The choices for different m are independent, and the vector θ* = ⟨θ*_m : m ∈ J*⟩ lies in W.
- **Capture.** Put x = (P × R, ċ, p, ⟨t*_n, U_n(t*_n) : n ∈ J⟩, ⟨V^m, θ*_m : m ∈ J*⟩, ⟨C⃗^{(i)} : i ∈ J⟩, X, r_δ, ◁),
  with X as in the next bullet. Apply SCP_δ ((G2)) to x and ĝ. This gives M′_ν, t_ζ and χ. (Referee fix: X uses
  N(θ*_m), so C⃗ and X must be in x, because (a) guarantees only x, g ∈ M′_0.)
- **Tasks.** X is [COF] 10.6's X (the tasks (0, n, k) and (1, f)) together with the tasks
  **(2, m, k, β, ι)** for m ∈ J*, β ∈ N(θ*_m), k ∈ V^m(β) and ι < ω_{m+1}.
  - Each (2, m, k, β, ι) lies in M′^{(m+1)}. Its entries are in δ ∪ ω_{m+1} ⊆ M′^{(m+1)}, V^m and θ*_m are in M′_0,
    and M′^{(m+1)} is elementary.
  - The fusion bookkeeping of [F] Theorem 9.6's "Tasks" paragraph (e′_ξ and the block pairing π_n), as used in
    [COF] 6.6 and 10.6, makes every element of M′^{(m+1)} ∩ X the task of some stage of B_m. (Referee: this is
    the fusion bookkeeping, not [COF] 6.2's SCP bookkeeping.)

**Remark 5.2 (recurrence).** Fix (m, k, β). The ℵ_{m+1} tasks (2, m, k, β, ι), ι < ω_{m+1}, are pairwise distinct,
and each stage has one task. So they are the tasks of ℵ_{m+1} distinct stages of B_m.
- This replaces [G8] (U3). Transferring (U3) verbatim would need (2, m, k, β) ∈ M′_{ω_m}, so that the task lies in
  every M′_ξ with ξ ∈ B_m. That requires the individual M′_ν to be closed under tuples, which (G2)(a) as stated does
  not give. The ι-route uses only the bookkeeping clause, so it is the one used here (referee).

### 5.4 The fusion

The fusion is [COF] 10.6 / Theorem 6.6: ⟨p_ν : ν < ℵ_δ⟩ with p_ν ∈ M′^{(bl(ν)+1)}, Raise = [COF] Lemma 10.3, and the
diagonal ladder of [COF] Lemma 6.5. [G8] (U2) makes four changes to it, and they are used here verbatim:
- (1) the staircase of §5.2;
- (2) the extra tasks and data in x (§5.3);
- (3) R-parts: unions at limit stages, and the **domain step**. Before p_0, and before the attach that follows a
  capture, extend the P-part past sup dom of the R-part ([F] 5.1(b), as in [COF] 5.4), then attach. This keeps the
  invariant "every element of dom p_ν is < w_ν";
- (4) the top gets π(α) = θ*.

*A stage ν ∈ B_m with task (2, m, k, β, ι).* Here p = p_ν, w = w_ν, m ∈ J*, β ∈ N(θ*_m) and k ∈ V^m(β).
- y*_m <_{m+1} w, by [COF] 6.6's bullet (via α_0, w_0 and Lemma 6.5(b)).
- Put A = {h_v↾I_m : some r ≤ p and v with w <_{m+1} v ≤ γ_r have r ⊩ ċ(v) = k ∧ π_m(v) = β}. A is definable from
  p, w, ċ, the task and P × R, so A ∈ M′^{(m+1)}.
- *A is large-min-C cofinal on I_m.* This is [G8] (U2)'s argument verbatim, with Raise = [COF] Lemma 10.3. Raise
  acts on the P-part and gives ρ(w, z′) = 0 and h_{z′}(i) > f(i) for all i ∈ J.
  - Take g′ = max(g*_m, f) on I_m. Then (q, z′, g′) ≤_m t*_m, and V^m(β) is stable at t*_m.
  - Then w <_{m+1} v, and h_v(i) > f(i) on I_m by [COF] Lemma 5.1(ii).
- By SCP_δ (e) (m ∈ J), take the least ζ ∈ B_m with t_ζ ∈ A. Take ◁-least witnesses r, x_ν ∈ M′^{(m+1)} with
  h_{x_ν}↾I_m = t_ζ, w <_{m+1} x_ν ≤ γ_r, r ≤ p, and r ⊩ ċ(x_ν) = k ∧ π_m(x_ν) = β.
- Apply the domain step and attach at x_ν. This gives p_{ν+1} with top w_{ν+1}, ρ(x_ν, w_{ν+1}) = 0 and
  dom p_{ν+1} ⊆ w_{ν+1}. Then ρ(w, w_{ν+1}) < ω_{m+1} = ω_{bl(ν)+1}, which is (i) of [COF] Lemma 6.5.

*Other stages.*
- *Colour tasks (0, n, k), k ∈ U*_n* (at stages of B_n, n ∈ J): [COF] 10.6's capture clause. As in [G8] (U2)'s
  "Colour task (n, k)", its witness r may carry a larger R-part. So p_{ν+1} keeps r^R, and the final attach is
  preceded by the domain step, which keeps the invariant dom p_{ν+1} < w_{ν+1} (referee fix). Part (a) does not use
  these tasks, so they could also be dropped.
- *Function tasks (1, f):* raise ([COF] Lemma 10.3). The R-part is unchanged.
- *Any other task*, including a (2, m, k, β, ι) at a stage of a block B_n with n ≠ m: attach. The R-part is
  unchanged.
- *Stages of B_pre.* These are [COF] 10.6's (no captures there: raise or attach). The R-part is unchanged, so
  p_ν ∈ M′^{(j_0)} needs only (a) and ◁-definability, not (d) (which [TOWER] 4.3 states only for n ∈ J).
- Limits λ′ < ℵ_δ, of any cofinality:
  - the P-part by [COF] 6.5 (ii);
  - the R-part is the union of fewer than ℵ_δ < λ conditions;
  - p_{λ′} ∈ M′^{(bl(λ′)+1)} by [COF] 6.6's regularity argument (bl(λ′) + 1 is a successor).
- The extra ◁-least choices (the domain steps) are definable from the same data.

**Top.** Let α = sup_ν w_ν, C_α = {w_ν : ν < ℵ_δ} (order type ℵ_δ), and s = ⋃_ν p_ν^R.
- Every element of dom s lies below some w_ν < α, so α ∉ dom s.
- r := (⋃_ν p_ν^P ∪ {(α, C_α)}, s ∪ {(α, θ*)}) is a condition below every p_ν ([COF] 6.5(a); s is a union of
  ℵ_δ < λ conditions).

### 5.5 Verification

- *Heights, stable classes, edges.* These are [COF] 6.6 / 10.6 verbatim, since they concern P-parts only.
  - h_α(i) = χ(i) for i ∈ J.
  - For every n ∈ J: r ≤ q*_n, y*_n <_{n+1} α, and min C^{(i)}_{h_α(i)} > ĝ(i) ≥ g*_n(i) on I_n.
  - A point captured at a stage of B_n gives an H-edge with α, of lev* ≥ n + 1.
- *The star.* Let r′ ≤ r decide ċ(α) = κ, and let n_0 = n_0(κ). Fix m ∈ J* with m ≥ n_0; there are cofinally many.
  - We have κ < ω_{n_0} ≤ ω_m, α ∈ dom r′^R with π_m(α) = θ*_m, y*_m <_{m+1} α ≤ γ_{r′}, the min-C bounds on I_m,
    and (r′, y*_m, g*_m) ≤_m t*_m. So (r′, α) witnesses κ ∈ V^m(θ*_m), by definition and monotonicity.
  - By the choice of θ*_m, κ ∈ V^m(β_m) for some β_m ∈ N(θ*_m). Take the ◁-least.
  - The tasks (2, m, κ, β_m, ι), ι < ω_{m+1}, are in X. By Remark 5.2 they ran at ℵ_{m+1} distinct stages ν ∈ B_m.
  - Each of these stages produced x_ν ∈ (w_ν, w_{ν+1}) with r′ ≤ r ≤ p_{ν+1} ⊩ ċ(x_ν) = κ ∧ π_m(x_ν) = β_m. The x_ν
    are pairwise distinct.
  - lev(x_ν, α) = m + 1:
    - ρ(x_ν, α) ≥ ν + 1 > ω_m, by [COF] 6.5(d);
    - ρ(x_ν, α) ≤ max(ρ(x_ν, w_{ν+1}), ρ(w_{ν+1}, α)) < ω_{m+1}, by LIT-ρ (b), ρ(x_ν, w_{ν+1}) = 0, and [COF] 6.5(b)
      (ν + 1 < ω_{m+1}).

    So lev* = m + 1, and {x_ν, α} ∈ H by the edge bullet.
  - *Windows.* {π_m(x_ν), π_m(α)} = {β_m, θ*_m} ∈ G^{(m)}, so |J_{x_ν α}| ≤ ℵ_m by Lemma F.1(b) and "the case used".
- So r′ forces the conclusion of (a) at α for ċ. Such r′ exist below every condition, so (a) holds. ∎

### 5.6 Where cofinality > ω and the base change the argument

| step | at ℵ_ω ([G8]) | at ℵ_δ, base j_0, any cf δ | what changes |
|---|---|---|---|
| rows (Lemma 8.1 → F.1) | ω blocks; block m + 1 copies block m | blocks P_0 (size ℵ_{j_0}) and P_i (i ∈ J); limit blocks copy through π_i | the limit-block count \|A_{<i}\| ≤ \|i\|·ℵ_m needs **m ≥ j_0** ((β1)) |
| levels with a free coordinate | all m ≥ 1 | **J*** = successors in (j_0, δ) | base |
| the top's colour | level max(1, n_0) | n_0(κ) ∈ J is j_0 or a successor; stars at every m ∈ J* with m ≥ n_0 | none beyond the base |
| χ(G^{(m)}) > ℵ_m | [O2] O8.4 in L[K] | **Lemma F.2**, from block m − 1 of SCP_δ; needs m − 1 ∈ J | base (why J* and not J) |
| chain of length ω_{m+1} (Lemma 8.8 (A)–(B)) | F1_m ([F] 5.6) | [COF] 5.4 continuous limits, any m ∈ J | none |
| ladder closing the chain (Lemma 8.8 (C)) | type ω_{m+1} ≤ ℵ_ω; direct walk bound | type ω_{m+1} < ℵ_δ; the same walk bound | none |
| staircase | ω steps, no limits | δ steps; limit ladders {y*_n} ∪ {y_{λ′}} ([COF] 6.4); Lemma 8.8 also at limit levels; R-parts are unions of ≤ \|δ\| conditions | cofinality (already in [COF]); R needs only < λ-closure |
| chromatic choice | one θ*_m per m | one θ*_m per m ∈ J*, chosen independently; θ* ∈ ∏_{m∈J*} ω_{m+1} in W | **none**: no coherence across the cf δ blocks is needed, since the star at level m uses only θ*_m, V^m and block B_m |
| tasks, recurrence | (U3) | (U3), or the index ι < ω_{m+1} (Remark 5.2) | none |
| diagonal ladder | type ℵ_ω | type ℵ_δ; blocks B_pre and B_n ([COF] 6.5, 10.6); limits of uncountable cofinality | cofinality (already in [COF]); R-parts are unions |
| R-domains, top | α ∉ dom, π(α) = θ* | the same; the union of ℵ_δ R-parts has ≤ η vertices | none |
| game | μ = ℵ_n | cardinals μ < η; the win uses μ = ℵ_m with m ∈ J* | definitional (Definition 1.1) |

In words: among the steps this file changes, cofinality > ω enters only where [COF] already handled it, in the
staircase of length δ and the diagonal ladder of type ℵ_δ, and R adds only unions of R-parts there. (It also enters
the black boxes themselves: Raise, [COF] 10.3, with its length-δ ladder and (β3); and the construction of SCP_δ.
Both are handled in their sources; referee.) The chromatic choice is made per level, so the index
set of the blocks (of order type δ and cofinality cf η) plays no role in it. No colour has a limit least level (n_0
is j_0 or a successor), so a limit level never has to carry a star.

## 6. The models

**Corollary F.5 ([COF] §10's models) [PROVED modulo the hypotheses of Theorem F.4].** Let V ⊨ ZFC + GCH, let δ be a
non-fixed-point limit with base j_0, and let K be Q^J-generic over V. Then V[K] is a good ground, and Opponent has
no winning strategy in 𝔖^{0,T}_{ℵ_δ}, in V[K][G_P] or in V[K].

*Proof.* (G1) is [COF] Lemma 10.1(d), and (G2) is [COF] 10.6 (Lemma 6.2 with a base). Then apply Theorem F.4(c). ∎

**Corollary F.6 (one model for all non-fixed-point singulars) [PROVED modulo the same and [COF] Lemma 11.3 (under
(Sing)) or Lemma 11.5 (Easton support)].** Let V = L (or any GCH ground) and k* an ordinal. Let K be generic for
R_{k*} under (Sing), or for R^E_{k*}. For every non-fixed-point limit δ < j_{k*}, with η = ℵ_δ and P = P^η computed
in V[K]:
- V[K] ⊨ "⊩_P Opponent has no winning strategy in 𝔖^{0,T}_η";
- V[K] ⊨ "Opponent has no winning strategy in 𝔖^{0,T}_η".

*Proof.* As in [COF] Theorem 11.4, let k be least with δ < j_{k+1}.
- j_k is a base for δ inside S_k. Also V_{k+1} = V′[K^{[j_k,δ)}], with V′ = V_k[K^{[δ,j_{k+1})}] ⊨ GCH and
  K^{[j_k,δ)} Q^{[j_k,δ)}-generic over V′.
- By Corollary F.5 over V′, V_{k+1}[G_P] has no Opponent w.s., for every G_P that is P-generic over V_{k+1}.

*Transfer to V[K].*
- The tail T = R_{k*}/R_{k+1} (resp. R^E) adds no sequences of length ≤ ℵ_{j_{k+1}} over V_{k+1} (Lemma 11.3(iii) /
  11.5(iii)), and λ = ℵ_{δ+1} ≤ ℵ_{j_{k+1}}. So H(λ)^{V[K]} = H(λ)^{V_{k+1}}, P is the same poset, and V[K] has no
  new subsets of λ.
- Let G_P be P-generic over V[K]. It is P-generic over V_{k+1}, and V[K][G_P] = V_{k+1}[G_P][G_T] by the product
  lemma.
- Every subset of λ in V[K][G_P] has a nice P-name in V[K]. Such a name is coded by a subset of λ (P has size λ and
  is λ⁺-c.c.), so it lies in V_{k+1}. Hence V[K][G_P] and V_{k+1}[G_P] have the same subsets of λ and the same H(λ).
- An Opponent strategy in 𝔖^{0,T}_η is a function from positions (elements of H(λ)) to η, coded by a subset of λ.
  Being winning is a statement about positions of length < λ. So an Opponent w.s. in V[K][G_P] would also be one in
  V_{k+1}[G_P].
- The statement for V[K] follows by Lemma F.3(c), since P adds no sequences of length ≤ η. ∎

*Remark (all η at once).* The R^η, and the P^η, are side forcings. Each is used over its own V_{k+1}[G_{P^η}] and
none is ever forced in V[K], so they cannot interfere.
- Forcing all the P^η × R^η *inside* [COF]'s segment format would put, below a given η of segment k, factors of
  joint dense size η^{cf η} = η⁺ after K^{[j_k,δ)}. This is [TOWER] §6's transport problem.
- [TOWER]'s level-iteration format absorbs them (§7(c)).
- Neither is needed for Corollary F.6.

**Corollary F.7 (𝔻4) [PROVED modulo the hypotheses of Theorem F.4, [TOWER] Lemma 5.1 and Theorem 4.3].** Consider
the design 𝔻4 over L⁻ ([TOWER] Definition 2.3), or its set-forcing truncation 𝔻4↾φ_0 over L ([TOWER] Corollary
5.4). Let η = ℵ_δ be singular and not a fixed point. Then Opponent has no winning strategy in 𝔖^{0,T}_η in W_η, in
W_η[P^η], or in W_η⁺ = W_η[P^η][C(η⁺)][A(η⁺)].

*Proof.* W_η = V[G] for a level iteration over the model after the levels ≤ ℵ_{j_0} ([TOWER] Lemma 5.1). (G2) in
W_η is [TOWER] Theorem 4.3, and (G1) is LIT-LHR. So W_η is a good ground, and Theorem F.4(c) covers W_η and
W_η[P^η]. For W_η⁺, see Proposition F.8(b). In 𝔻4↾φ_0 the same holds by [TOWER] Cor 5.4's proof, which keeps
Lemma 5.1. ∎

## 7. The global design 𝔻4: where R^η goes

𝔻4 ([TOWER] Definition 2.3) runs as follows:
- first 𝒬, all the graph orders Q(σ);
- then the levels F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν) (σ = ν⁺), in increasing order, with X_{η⁺} = P^η for singular
  η;
- W_η is the model just before X_{η⁺} = P^η, and W_η⁺ = W_η[P^η][C(η⁺)][A(η⁺)] is the model just before P_Λ^η.

In particular Q(η⁺), and with it H_{η⁺}, is already in W_η. [G8] Theorem 1.1 (cf η = ω) needs "Opponent has no
w.s." in the model over which P_Λ^η is forced, which is W_η⁺.

**Proposition F.8 (R^η in 𝔻4) [PROVED: (a), (b) (modulo Theorem F.4); the "full game" bullet of (b) modulo [G8]
Theorem 1.1 and [G] Lemma 5.2; (c) PROVED modulo [TOWER] Lemma 2.4, Lemmas 3.1–3.2, Cor 3.3, Setting 4.0 with
Remark (4), Cor 5.2's play argument, [G] Lemmas 5.1–5.2 and [G] §3.1's profiles].** Let η be a non-fixed-point
singular and λ = η⁺.
- **(a) No placement is needed.** R^η is never forced.
  - Theorem F.4 is applied in the side extension W_η[G_P × G_R]. Its conclusion ("no Opponent w.s.") descends to
    W_η[P^η] and W_η by Lemma F.3(c), and it reaches W_η⁺ by (b).
  - So R^η adds nothing to the real iteration: no subset of any cardinal, and no new factor. "Small forcing first",
    (P-pos), (SC1)–(SC3) and (Label layer first) are unchanged.
  - It has no effect on the capture tower or the label layer at any other η′, which run in their own W_{η′}. It
    does not interact with R^{η′}.
  - The position of Q(η⁺) is irrelevant here: Q(η⁺) ∗ C(η⁺) ∗ A(η⁺) and P_Λ^η are exactly as in 𝔻4.
- **(b) The model of the builder.** Opponent has no winning strategy in 𝔖^{0,T}_η in W_η⁺.

  *Proof.*
  - Let S = C(η⁺) ∗ A(η⁺), computed in W_η[P^η]. S is λ-strategically closed ([TOWER] 2.3, "(Label layer first)";
    Cor 5.2), and W_η⁺ = W_η[P^η][G_S].
  - Let G_R be R-generic over W_η⁺. R is the same poset there and is < λ-closed: W_η[P^η] has no new < λ-sequences
    over W_η, and W_η⁺ has none over W_η[P^η].
  - By the product lemma, G_S is S-generic over W_η[P^η][G_R].
  - In W_η[P^η][G_R], S is still λ-strategically closed. Every partial play of length < λ lies in W_η[P^η], since R
    adds no < λ-sequences. II's strategy answers it there, and legality is absolute.
  - By Theorem F.4(b), the fixed moves win in W_η[P^η][G_R]. By Lemma F.3(d), they win in
    W_η[P^η][G_R][G_S] = W_η⁺[G_R].
  - By Lemma F.3(c), applied to W_η⁺ ⊆ W_η⁺[G_R] (no new sequences of length < λ), Opponent has no winning strategy
    in W_η⁺. ∎
  - *The same argument for the full game.* It carries a future "Row wins 𝔊^{T,W}_η in W_η[P^η × R^η]" to
    "Opponent has no w.s. in 𝔊^{T,W}_η in W_η⁺". Use [G] Lemma 5.2 in place of Lemma F.3(d), and [G8] Lemma 2.1 for
    𝔊^{T,W}_η.
    - For cf η = ω, this is exactly the hypothesis of [G8] Theorem 1.1 at W_η⁺.
    - For cf η > ω, the analogue of [G8] Theorem 1.1 over [COF] Theorem 2.1 is needed. [SKETCH: [G8] 1.1's proof
      uses [U] Lemmas 4.4 and 6.1, whose cofinality-θ forms are in [COF] §2; not checked.]
  - *Relation to LH^rep.* [TOWER]'s LH^rep(η) asks that [COF] Cor 6.8's fixed rows win 𝔊^{T,W}_η in W_η[P^η]. The
    free-coordinate rows Φ^π are not in W_η[P^η], since they depend on G_R. On this route, the open hypothesis at a
    non-fixed point becomes **LH^{free}(η): Row wins 𝔊^{T,W}_η in W_η[P^η × R^η]** (for example with the rows Φ^π).
    By the previous bullet, together with [G8] Theorem 1.1, it does the job of LH^rep(η) in [TOWER] Theorem 5.3 at
    cf η = ω. This is [G8]'s LH^{glob,R}(η), read in 𝔻4's W_η.
- **(c) The optional real placement is consistent.** Suppose one wants Row to *win* 𝔖^{0,T}_η outright, with fixed
  rows, in the real model. Set **X_{η⁺} := P^η × R^η** in 𝔻4's level F_{η⁺} = X_{η⁺} ∗ C(η⁺) ∗ A(η⁺) ∗ P_Λ^η.
  - *The order relative to Q(η⁺).* [G8] §8.10 puts R^η *before* Q(η⁺) ∗ A(η⁺). In 𝔻4, Q(η⁺) is in 𝒬, so it comes
    long before R^η, and only A(η⁺) comes after R^η.
    - [G8]'s reason for that order was that Q(η⁺) ∗ A(η⁺) should be computed over a GCH model. In 𝔻4 this is
      replaced by [TOWER] Lemmas 3.1–3.2. A(η⁺) needs (H1) χ(H_{η⁺}) = η⁺⁺ and (H2) small subgraphs countably
      chromatic, at the moment A(η⁺) is forced.
    - Lemma 3.2 derives both from a dense-size bound. Everything forced between Q(η⁺) and A(η⁺) must have dense size
      ≤ η⁺ (so T1 keeps χ). Lemma 3.2 item 3 asks this of X_{η⁺} ∗ C(η⁺).
    - P^η × R^η has size λ = η⁺. So X_{η⁺} ∗ C(η⁺) still has dense size ≤ η⁺, and Lemma 3.2, Lemma 3.1 and Cor 3.3
      at σ = η⁺ hold unchanged.
    - So R^η needs no position relative to Q(η⁺). It must only precede A(η⁺) and stay within the dense-size budget,
      and the X-slot does both.
  - *Profile.* P^η × R^η is (η + 1)-strategically closed, of size η⁺ (Lemma F.3(b)). This is the profile [TOWER]
    uses for X_σ (σ = η⁺): Lemma 2.4 (cardinals and GCH; "X_σ, C(σ) of size ≤ σ"), Lemma 3.2 (above), and
    F_σ (η+1)-strategically closed.
  - *Capture at other singulars.*
    - For η′ > η, the level η⁺ = ω_{i+1} (ω_i = η) is a level of the level iteration below η′. X_i = P^η × R^η
      satisfies (LI1): it is (ω_i + 1)-strategically closed, of dense size ≤ ℵ_{i+1} ([TOWER] Setting 4.0 and
      Remark (4): "any (ω_i+1)-strategically closed X_i of dense size ℵ_{i+1}" is allowed). So [TOWER] Theorem 4.3,
      Cor 4.4, Cor 5.2, and Theorem F.4 at η′ still hold.
    - For η′ < η, R^η comes after W_{η′}⁺ and is < η⁺-closed. It adds no subset of η′⁺, so nothing changes at η′.
  - *The label layer at η itself.* [TOWER] Cor 5.2 is stated in W_η[P^η]. In W_η[P^η × R^η] it is replaced by
    Theorem F.4(a), which gives χ(H) > η there. Lemma F.1(a) maps H into N_η by Φ^π, so χ(N_η) = η⁺ there too. It
    survives C(η⁺) ∗ A(η⁺) and P_Λ^η by Cor 5.2's play-decision argument.
  - *Scheduling.*
    - R^η adds subsets of λ and of no smaller cardinal.
    - (SC1): every builder before R^η builds a killer of a cardinal ≤ η, which survives ([G] Lemma 5.1).
    - (SC3): R^η precedes P_Λ^η.
    - (P-pos), builder half: P_Λ^η still comes directly after A(η⁺), over the same model. 𝔻4 replaces the first half
      by [TOWER] Lemmas 3.1–3.2 (see above).
    - (Label layer first): P^η × R^η precedes C(η⁺) ∗ A(η⁺) ∗ P_Λ^η.
  - *The win reaches the builder.* Theorem F.4(b) over W_η gives the fixed-row win in W_η[P^η × R^η]. C(η⁺) ∗ A(η⁺)
    is λ-strategically closed, so Lemma F.3(d) carries the win to W_η⁺.
  - *All singulars at once.* Put X_{η⁺} = P^η × R^η at every non-fixed-point η. At each such η, W_η is still V[G]
    for a level iteration over the model after the levels ≤ ℵ_{j_0}, whose X-slots now also contain the R^{η′} for
    η′ < η. So Corollary F.7 and the fixed-row win hold at every such η simultaneously.
  - *Caveat (referee).* With (c) in force, LH^rep(η), and LH^glob(η′) at fixed points η′ > η, become hypotheses
    about the modified models. A Row strategy from W_η[P^η] survives R^η by [G] Lemma 5.2, since R^η is
    < λ-closed. ∎

*Comparison with [G8] §8.10.*
- [G8] puts R^η into GLOBAL's stage S_{η⁺} as (P^η × R^η) ∗ Q(η⁺) ∗ A(η⁺) ∗ P_Λ^η, in 𝔻1 and 𝔻2, where the tower
  transport (T0) is still open ([G] §9.4). It obtains (T^χ) from the killers.
- In 𝔻4, (T0) is [TOWER] Theorem 4.3, and by Corollary F.2′ it gives (T^χ) by itself. So no open transport item
  remains for the free-coordinate layer at non-fixed points.
- [G8]'s order "R^η before Q(η⁺)" is not available in 𝔻4. It is not needed (part (c), first bullet), and by (a)
  the placement itself is optional.

## 8. What is not done

- The reply layer and υ ≠ 0 ([G8] (U4)); only 𝔖^{0,T}_η is treated. [G8] Lemma 8.9's interface statement should
  generalise with the same changes (commitments from [COF] Cor 6.8(b) with a base, [COF] 10.5). It is not written
  out here.
- Fixed points. There is no base, (β1) fails, and Lemma F.1's limit-block count breaks ([COF] §12 (F1)). [COF] §13's
  windowed rows at fixed points that are not limits of fixed points would need their own free-data version. This is
  not attempted.
- Remark 1.2: Theorem M / Cor M.1 at ℵ_δ.
- The cofinality-θ version of [G8] Theorem 1.1 (Proposition F.8(b), SKETCH there).

*Update (phase 2, FREE2.md, refereed F2).* The last three items are done there:
- fixed points of countable cofinality: Lemma D.3 and Theorem D.4;
- Remark 1.2: Theorem B.3 and Remark B.6;
- the cofinality-θ version of [G8] Theorem 1.1: Theorem T.1 and Corollary T.2(b).

## 9. Referee record

**Referee F1** (blind; Claude Opus 5.5; read-only, no web, no code; 1 Jan 2027, about 15:00–15:12 CET). It was
given FREE.md and all the sources, and was asked to find errors in every PROVED item. **No failing step.**
1. Lemma F.1: HOLDS. "m ≥ j_0" is correctly identified as the limit-block constraint.
2. Lemma F.2: HOLDS ("could not break it"). Nit: justify δ ⊆ M′^{(j_0)} from δ = sup dom g and elementarity.
   GCH is not used. Both applied.
3. Corollary F.2′: HOLDS. Nit: "(T0) + LIT-LHR". Applied.
4. Lemma F.3: HOLDS. Nit: preservation of cardinals uses the closure together with the size. Applied.
5. Theorem F.4, §§5.1–5.5: HOLDS WITH FIX. All fixes applied.
   - (i) [COF]'s colour tasks (0, n, k) are captures. They keep the witness's R-part and need the domain step.
   - (ii) ⟨C⃗^{(i)}⟩ and X go into x.
   - (iii) The bookkeeping citation is [F] 9.6's fusion "Tasks".
   - (iv) B_pre has no captures, so (a) suffices there.
   - (v) Typo "n + 1 ∉ J*" (rewritten).
   - (vi) §5.6 is qualified "among this file's new steps", since cf δ also enters Raise and SCP_δ's construction,
     both handled in the sources.
   - (vii) Remark 5.2: only the ι-route is used, because (U3) verbatim would need tuple-closure of the single
     M′_ν.
   - (viii) The modulo list is completed: [G8] 8.7–8.8, [R] Prop W, [F] 9.6.
6. Corollaries F.5, F.6, F.7: HOLD.
7. Proposition F.8: (a) and (b) HOLD. The "full game" bullet is labelled modulo [G8] Theorem 1.1. (c) HOLDS modulo
   its inputs, with the list enlarged to TOWER 3.1, 3.3, Cor 5.2's play argument and [G] 5.1–5.2, and a caveat
   added on LH^rep under (c). Applied.

**Verdict:** no downgrades. F.1, F.2, F.2′, F.3, F.5, F.6, F.7 and F.8(a), (b) are PROVED as labelled. F.4 is
PROVED modulo the listed inputs after the two textual fixes. F.8(c) is PROVED modulo the enlarged list.
