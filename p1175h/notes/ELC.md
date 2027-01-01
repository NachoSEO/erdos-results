# ELC.md: the [Elc26] black boxes (E1)–(E4) of GLOBAL.md, re-proved

Written 1 Jan 2027 (p1175elc). Labels: **PROVED** (complete argument here, self-checked), **SKETCH**, **HOPE**.
Referee record: §10.

Sources.
- [G] = `p1175glob/GLOBAL.md` (§3.1, §4, Theorem G, Lemma 6.1). [U] = `p1175U/U.md` (refereed there). [D] =
  `p1175d/repo/README.md`. [COF] = `p1175cof/COF.md` §2.
- [Elc26] = elcontemplador, erdos-1175-chromatic-gaps, commit 79693fd, read as data. "§n" means its file 0n/1n.
  - §§0–5, 9, 10: the local copy `p1175sing/ext/elc/`. Its git blob hashes equal those of the tree of 79693fd.
  - §§6–8, 11: **not in the local copy.** I read them in a clean checkout of 79693fd in this session's scratchpad
    (`comp/repo`, HEAD 79693fd, no local changes). Nothing was copied.
- Nothing was run and nothing was fetched.

## 0. Summary

| item | form used by [G] | status here | where |
|---|---|---|---|
| (E4) profiles of Q(σ), A(σ), B(ν); GCH | [G] §3.1 table, Lemma 6.1 (S1)–(S4) | **PROVED**, slightly stronger than the table | §§2–4, §7 |
| (E2) Q(σ) ∗ A(σ) forces the width-σ preparation | over any ZFC + GCH model | **PROVED** (Theorem 3.4) | §§2–3 |
| (E3) the width-ν preparation survives B(ρ), Q(σ), A(σ) | [G] Thm G step 2 | **PROVED** in the positional form of Cor 6.5. For B(ρ) it is a re-proof of (M)_ν for A(ν) ∗ B(ρ), not a preservation theorem | §6 |
| (E1) B(ν) forces a killer of σ = ν⁺ | [G] Thm G step 2 | **PROVED** (Theorem 5.1). It needs only GCH, (M)_ν and ♦_ν in the model where B(ν) is forced | §5 |
| bonus: (E5)(i)–(iii) of [G] | [G] §4, marked SKETCH there | **PROVED** (Cor 9.1), modulo the profile of C(σ) from [G]'s table and [LIT-CF]; (iii) needs K^glob computed after S_{ℵ1} (D7) | §9 |

**Bottom line.** I found no error in [Elc26] §§1–7 as far as (E1)–(E4) use them; the blind referee (§10) found none
either. [G]'s use differs from what [Elc26] proves in seven places (§8, D1–D7), none fatal. The main ones:
- (D1) (E3) at B(ρ) holds only because B(ρ) comes immediately after A(ν). This is true in 𝔻1, 𝔻1′ and 𝔻2.
- (D2) The "width-ν preparation" should be (M)_ν together with ♦_ν. H_ν is needed only inside stage ν.

- (D7) In 𝔻1′, K^glob must be computed in L⁻[G_{S_{ℵ1}}], not in L⁻; [G] §3.3 should say so.

The general lemmas of §6 also close [G]'s (E5) (§9). So, modulo the profile table, Theorem G needs no [Elc26] input
beyond what is re-proved here.

## 1. Setting

- θ is a regular uncountable cardinal, λ = θ⁺, Λ = λ⁺. The ground satisfies ZFC + GCH, so:
  - (g1) θ^{<θ} = θ and 2^{<θ} = θ;
  - (g2) 2^θ = λ and λ^θ = λ^{<λ} = λ;
  - (g3) λ^λ = Λ^λ = Λ;
  - (g4) 2^ρ = ρ⁺ for every infinite ρ.
- E* = {4, 6, 8, …} and D_a = a × θ for a < λ, so D_b ⊆ D_a for b ≤ a.
- Games, "γ-strategically closed", [I1] and [I2] are as in [G] §2. I plays at 0 and at successors, II at limits,
  and II wins if the play reaches length γ.
- Stage notation of [G] and [Elc26] §6: σ = ν⁺; Q(σ) is the graph order at width σ; A(σ) is the matrix ×
  ♦-forcing on the graph H_σ of Q(σ); B(ν) is the column forcing at width ν, whose graph is G_ν on ν⁺ = σ.
- **Prep(θ)** (the width-θ preparation): rows z_a: D_a → E* (a < λ) satisfying (M)_θ, and a functional ♦_θ-sequence.
  - **(M)_θ.** For every assignment a ↦ (k_a < θ, u_a: D_a → θ) (a < λ) there are b < a with k_b = k_a,
    |J_ba| < θ and u_a↾J_ba = u_b↾J_ba. Here J_ba = {j ∈ D_b : z_b(j) = z_a(j)}. Such a pair (b, a) is a *match*.
  - **Functional ♦_θ.** A sequence (w_i : i < θ) with w_i: i → i such that {i : w_i = w↾i} is stationary for every
    w: θ → θ.

**Lemma 1.1 (Engelking–Karłowicz covering) [PROVED].** Let |X| ≤ 2^θ and 1 ≤ |Y| ≤ θ. Then there are Φ_c: X → Y
(c < θ) such that every partial function s: X ⇀ Y with |dom s| < θ is extended by some Φ_c.

*Proof.*
- Fix an injection x ↦ b_x ∈ ^θ2. For s as above, the least points of difference Δ(x, x′) < θ, for x ≠ x′ in
  dom s, are fewer than θ. So they are bounded by some β_s < θ (θ regular), and x ↦ b_x↾β_s is injective on dom s.
- Let t_s: ^{β_s}2 ⇀ Y be t_s(b_x↾β_s) = s(x).
- The pairs (β, t) with β < θ and t: ^β2 ⇀ Y of size < θ are at most θ·θ^{<θ} = θ many, because
  |^β2 × Y| ≤ θ by (g1). List them as (β_c, t_c), c < θ.
- Put Φ_c(x) = t_c(b_x↾β_c) where this is defined, and a fixed y_0 ∈ Y elsewhere. The pair (β_s, t_s) is some
  (β_c, t_c), and that Φ_c extends s. ∎

The *EK-index* of s is the least such c. If two partial functions have the same EK-index, they agree on their common
domain.

## 2. The graph order Q(θ) and the auxiliary graph H_θ

**Definition 2.1** ([Elc26] §1; the regular-width form of [U] Def 2.1). A condition q has a length ℓ_q < λ, which is 0
or a successor ordinal. Each y < ℓ_q has exactly one type:
- *top*: cf y = θ, with a label p(y) and a ladder L_y ⊆ y, strictly increasing and cofinal, of order type θ, with
  p(y) < min L_y;
- *record*: y a limit, with x_y ⊆ y strictly increasing and cofinal, of limit order type < θ (so cf y < θ);
- *mark*: y a limit of uncountable cofinality;
- *blank*: y not a limit of uncountable cofinality.

The *tests* are the sets L_y and x_y. q is legal if:
- (L1) t a top, U a test, t ∈ U and U ∩ t ≠ ∅ imply p(t) > sup(U ∩ t);
- (L2) every limit point β of a test U with 0 < β < sup U is a record with x_β = U ∩ β;
- (L3′) every mark carries a club below it containing no record and no top.

q′ ≤ q iff q′ end-extends q. G_q is the graph on ℓ_q with edges {t, y}, y a top and t ∈ L_y.

*Remark 2.1a (same poset as [Elc26]) [PROVED].*
- [Elc26]'s types are the same: at cofinality θ mark or top; at other nonzero limits a record, or else a mark
  (uncountable cofinality) or a blank (countable cofinality); blank elsewhere.
- [Elc26]'s (L3) asks only for a club with no record. At regular θ this implies (L3′). Shrink the club to a closed
  cofinal C_0 of order type cf y ≤ θ. Its set of limit points is still club (cf y > ω), and each of its points β has
  cf β ≤ otp(C_0 ∩ β) < cf y ≤ θ, so β is not a top.

**Fact 2.2 [PROVED].** [U] Fact 2.2 (a)–(c) holds verbatim with η replaced by θ.
- (a) Every test is independent, and G_q is triangle-free.
- (b) Uniqueness of tests.
- (c) Appending: a new top y′ with p(y′) ≥ max(δ, ℓ_q), so that L_{y′} ∩ ℓ_q = ∅.

*Check.* (a) and (b) use only (L1) and (L2). In (c):
- the new top b + θ has cofinality θ;
- the records b + i have limit type i < θ;
- points of cofinality θ in (ℓ_q, b] are made marks.

**Theorem 2.3 (local facts) [PROVED].** [U] Theorem U1 (a)–(c) and Lemma 3.1 hold verbatim at width θ:
- (a) LF1: proper colourings of intervals, with finite image on every test;
- (b) LF2: a good table extends properly, with one prescribed value at a point that has no old neighbour;
- (c) LF3′: persistence of goodness.

*Check* (the only cofinality-dependent steps, as in [COF] §2):
- In (a), case "β a limit, blank or mark": if cf β = ω, use an ω-sequence. If cf β > ω, β is a mark, and the
  (L3′)-club supplies limit points α_ν that are neither records nor tops.
- In the case "β a top or record", ϱ = θ or ϱ is a limit < θ. Each σ_ν (ν < ϱ a limit) is a limit point of T below
  sup T, hence a record by (L2).
- (b), (c) and Lemma 3.1 use no cofinality.

At regular θ, [Elc26]'s sentence "a ladder's colour set is witnessed on a proper prefix" is true: countably many first
occurrences in a ladder of type θ > ω are bounded. It is not needed, since every test is checked directly as in [U].

**Lemma 2.4 (profile of Q(θ)) [PROVED].**
- (a) **Fusion.** Let (q_i)_{i<δ}, δ < λ a limit, be descending with non-decreasing lengths, and let q_i be the
  fusion of (q_{i′})_{i′<i} for every limit i < δ. The *fusion* is defined as follows.
  - If the lengths are eventually constant, it is the eventual value. (End-extension with equal length is equality.)
  - Otherwise it is ⋃ q_i plus the point ℓ* = sup_i ℓ_{q_i}: a blank if cf δ = ω, a mark if cf δ > ω.

  It is a legal lower bound. Hence **Q(θ) is λ-strategically closed** (in particular < λ-strategically closed,
  which is [G]'s "< σ⁺" at σ = θ; it is *not* (λ+1)-strategically closed, since it adds a subset of λ), and it adds
  no new θ-sequences [I2]. (Referee fix 3.)
- (b) |Q(θ)| = λ.
- (c) Over a GCH model, Q(θ) preserves cardinals, cofinalities and GCH.

*Proof.* (a)
- ℓ* < λ, since λ is regular. cf ℓ* = cf δ ≤ θ, so a mark is a legal type when cf δ > ω (when cf δ = θ, ℓ* has
  cofinality θ and may be marked).
- (L1) and (L2) concern tops and tests. All of them lie below some ℓ_{q_i}, and ℓ* lies in no test and below the
  supremum of none.
- (L3′) at ℓ* (cf δ > ω). Let Inc = {ζ < δ : ℓ_{q_{ζ+1}} > ℓ_{q_ζ}}. It is unbounded in δ, and Z = acc(Inc) ∩ δ is
  club in δ. At each ζ ∈ Z the lengths below ζ are not eventually constant, so the fusion at ζ appended the point
  ℓ*_ζ = sup_{ζ′<ζ} ℓ_{q_{ζ′}}, a blank or a mark. The map ζ ↦ ℓ*_ζ is strictly increasing and continuous on Z. So
  {ℓ*_ζ : ζ ∈ Z} is club in ℓ* and contains no record and no top.
- Old marks keep their clubs.
- II's strategy in G_λ(Q(θ)): at each limit play the fusion. I's moves are arbitrary; this is why the lengths are
  only non-decreasing.

(b) A condition is a length ℓ < λ together with, at each point, a type, a label < λ and a subset of size ≤ θ. So there
are at most Σ_{ℓ<λ} (λ^θ)^{|ℓ|} = λ of them, by (g2).

(c)
- (a) gives no new θ-sequences. So cardinals ≤ λ, cofinalities ≤ θ and the regularity of λ are preserved, and so is
  2^κ for κ ≤ θ.
- (b) gives the λ⁺-c.c., so cardinals and cofinalities ≥ Λ are preserved.
- For ρ ≥ λ there are at most (λ^λ)^ρ = 2^ρ nice names for subsets of ρ. ∎

**Lemma 2.5 (the auxiliary graph) [PROVED].** Let K be Q(θ)-generic over V ⊨ GCH, and H = ⋃_{q∈K} G_q. In V[K]:
- (a) H is a triangle-free graph on λ;
- (b) for every X ⊆ λ with |X| < λ, H[X] has a proper ω-colouring that lies in V;
- (c) χ(H) = λ.

*Proof.* (a) Lengths are dense (Fact 2.2(c)); a triangle would lie in some G_q.

(b) λ is regular in V[K], so X ⊆ ℓ_q for some q ∈ K. H↾ℓ_q = G_q, because a later top y ≥ ℓ_q has its edges at y.
The LF1-colouring of G_q (Theorem 2.3(a), α = 0, β = ℓ_q) lies in V and stays proper.

(c) Suppose q_0 ⊩ "ḣ: λ → θ is a proper colouring of Ḣ". In V build a descending sequence of length θ, with strictly
increasing lengths and fusions at limits (Lemma 2.4(a)).
- **Classification.** At slot k < θ ask: is there s below the current condition and δ < λ with s ⊩ "every top t with
  ḣ(t) = k has p(t) < δ"?
  - If so, call k *bounded* with bound δ_k, and move to a strictly longer extension of s.
  - If not, call k *unbounded* and lengthen.
- Let r be the fusion at θ, let γ < λ exceed every δ_k (θ < λ regular), and let r′ ≤ r have length > γ.
- **Unbounded colours.** If k is unbounded and s ≤ r′, then s does not force "all tops of colour k have label
  < ℓ_s". So some s′ ≤ s and some top t with p(t) ≥ ℓ_s satisfy s′ ⊩ ḣ(t) = k and t < ℓ_{s′}. (Decide t, then
  lengthen.)
- **The ladder.** List the unbounded colours as (k_i : i < θ), each at least once (leave k_i undefined if there are
  none). Build (r_i)_{i≤θ}, starting from r′, and tops t_i.
  - *Step i.* If k_i is defined, use the unbounded-colour property to get r_{i+1} ⊩ ḣ(t_i) = k_i with
    p(t_i) ≥ ℓ_{r_i}. Otherwise take a fresh top by Fact 2.2(c).
  - *Limit i < θ.* r_i = ⋃_{i′<i} r_{i′} plus a record at β_i = sup_{i′<i} ℓ_{r_{i′}} = sup_{i′<i} t_{i′}, with
    x_{β_i} = {t_{i′} : i′ < i}. Its type i < θ is a limit and cf β_i < θ. (L1) holds because
    p(t_{i′}) ≥ ℓ_{r_{i′}} > sup_{i″<i′} t_{i″}. (L2) holds because the limit points of the record are the earlier
    β_{i″}, which carry the right records. Marks are old.
  - *i = θ.* A top y = β_θ with p(y) = γ and L_y = {t_i : i < θ}. Then cf y = θ, and γ < ℓ_{r′} ≤ p(t_0) < t_0.
    (L1) and (L2) hold as before.
- Some r* ≤ r_θ decides ḣ(y) = k.
  - If k were bounded, r* ≤ (slot-k condition) would force every k-coloured top to have label < δ_k < γ = p(y).
  - So k = k_i for some i, and r* forces ḣ(t_i) = ḣ(y) with t_i ∈ L_y, contradicting properness. ∎

## 3. The matrix forcing A(θ) and (E2)

Work in V_1 = V[K] (Lemma 2.5). V_1 ⊨ GCH by Lemma 2.4(c).

**Definition 3.1** ([Elc26] §2, in our notation).
- **R_θ.** A condition is p = (A_p, F_p, (z^p_v)_{v∈A_p}) with:
  - A_p ∈ [λ]^{<θ}, and F_p ⊆ H ∩ [A_p]² (the *activated* edges);
  - z^p_v: d^p_v → E* with d^p_v ∈ [D_v]^{<θ};
  - **(Sync)** for {v, w} ∈ F_p with v < w: d^p_v = d^p_w ∩ D_v.
- **The order.** p′ ≤ p iff:
  - A_{p′} ⊇ A_p, F_{p′} ⊇ F_p, and z^{p′}_v ⊇ z^p_v for v ∈ A_p;
  - **(Diff)** for {v, w} ∈ F_p with v < w and every j ∈ (d^{p′}_v ∩ d^{p′}_w) ∖ d^p_v: z^{p′}_v(j) ≠ z^{p′}_w(j).
- **𝔻_θ.** Sequences (w_i : i < ℓ) with ℓ < θ and w_i: i → i, ordered by end-extension.
- **A(θ)** = R_θ × 𝔻_θ.

*Transitivity of ≤.* Let p″ ≤ p′ ≤ p, {v, w} ∈ F_p with v < w, and j ∈ (d^{p″}_v ∩ d^{p″}_w) ∖ d^p_v.
- If j ∈ d^{p′}_v, then j ∈ d^{p′}_w by (Sync) in p′, so z^{p′} already differ at j.
- Otherwise apply (Diff) for p″ ≤ p′.

**Lemma 3.2 (operations) [PROVED].** Let p ∈ R_θ.
- (i) (*Vertex.*) For v < λ, adding v with empty table gives a condition ≤ p.
- (ii) (*Filling.*) Let j = (c, ζ) ∈ λ × θ and e ∈ E*.
  - Put A^j = {v ∈ A_p : c < v} (the v with j ∈ D_v), Φ = {v ∈ A^j : j ∈ d^p_v} and U = A^j ∖ Φ.
  - Let κ: U → E* ∖ {e} be a proper colouring of H[U]. It exists by Lemma 2.5(b), composed with an injection
    ω → E* ∖ {e}.
  - Then p^j := p with z_v(j) = κ(v) added for v ∈ U is a condition ≤ p, and the new values differ from e.
- (iii) (*Synchronise and activate.*) Let v < w in A_p with {v, w} ∈ H. Fill the coordinates of X = (d^p_v ∪ d^p_w)
  ∩ D_v in turn (a sequence of length < θ, with unions at limits, Lemma 3.3(a)):
  - at j ∈ d^p_w ∖ d^p_v use e = z^p_w(j);
  - at j ∈ d^p_v ∖ d^p_w use e = z^p_v(j);
  - skip the j in d^p_v ∩ d^p_w.

  Then add {v, w} to F. The result p″ ≤ p has:
  - {v, w} ∈ F_{p″};
  - d^{p″}_v = d^p_v ∪ (d^p_w ∩ D_v) and d^{p″}_w = d^p_w ∪ d^p_v;
  - z^{p″}_v(j) ≠ z^{p″}_w(j) for every j ∈ (d^p_v △ d^p_w) ∩ D_v.

*Proof.* (ii)
- No edge of F_p joins Φ to U. If {v, w} ∈ F_p, v < w and j ∈ D_v, then (Sync) gives j ∈ d^p_v ⇔ j ∈ d^p_w.
- (Sync) for p^j: if j ∉ D_v, nothing changes on D_v. If j ∈ D_v, both ends are in Φ (no change) or both are in U
  (j is added to both).
- (Diff): the only new common coordinate on an old edge is j, on an edge inside U, where κ is proper.
- Sizes stay < θ.

(iii)
- Filling never changes an existing value. Every filling of j ∈ D_v reaches both v and w, since D_v ⊆ D_w.
- The avoidance values give the differences on d^p_v △ d^p_w.
- (Sync) for the new edge: d^{p″}_w ∩ D_v = (d^p_w ∩ D_v) ∪ d^p_v = d^{p″}_v.
- (Diff) is vacuous for the new edge, which is not in F_p. ∎

**Lemma 3.3 (profile of A(θ)) [PROVED].**
- (a) R_θ, 𝔻_θ and A(θ) are < θ-closed: the union of a descending sequence of length < θ is a lower bound.
- (b) There is c: A(θ) → θ in V_1 such that any fewer than θ conditions with one value of c have a common lower
  bound, namely their union. So A(θ) is θ-centred, hence λ-Knaster.
- (c) |A(θ)| = λ.
- (d) Over V_1, A(θ) adds no sequences of length < θ and preserves cardinals, cofinalities and GCH.

*Proof.* (a) Let (p_i)_{i<δ}, δ < θ, be descending, and p = (⋃A_{p_i}, ⋃F_{p_i}, (⋃_i z^{p_i}_v)_v).
- Sizes are < θ by regularity.
- (Sync) for an edge holds in every p_i from its activation on, hence in the union.
- (Diff) for p ≤ p_i: a new common coordinate j on an edge of F_{p_i} is common at some p_k, k > i, and p_k ≤ p_i.
- In 𝔻_θ, unions of fewer than θ sequences of lengths < θ have length < θ.

(b)
- For v < λ fix t_v, an injection of the partial functions D_v ⇀ E* of size < θ into θ (θ^{<θ} = θ).
- Let s_p: A_p → θ be s_p(v) = t_v(z^p_v). Let c_R(p) be the EK-index of s_p (Lemma 1.1, X = λ, Y = θ), and
  c(p, d) = (c_R(p), d), with θ·|𝔻_θ| = θ values.
- If the (p_i, d_i) (i < δ < θ) have one value, then every d_i is the same d, and z^{p_i}_v = z^{p_k}_v for every
  v ∈ A_{p_i} ∩ A_{p_k}. So p = (⋃A, ⋃F, z) is well defined.
- (Sync) holds edge by edge, since the tables at the ends of an edge of F_{p_i} are those of p_i.
- p ≤ p_i, because no table at A_{p_i} changes, so (Diff) is vacuous.

(c) λ^{<θ} · 2^{<θ} · θ^{<θ} = λ for R_θ, and |𝔻_θ| = θ.

(d)
- By (a), there are no new sequences of length < θ. So cardinals ≤ θ, cofinalities < θ, the regularity of θ and
  2^κ for κ < θ are preserved.
- By (b), the λ-c.c. preserves the rest.
- For ρ ≥ θ there are at most (λ^θ)^ρ = 2^ρ nice names. ∎

**Theorem 3.4 ((E2)) [PROVED].** Let V ⊨ ZFC + GCH and θ be regular uncountable. Let G be A(θ)-generic over V_1 = V[K],
and put z_a = ⋃_{(p,d)∈G} z^p_a (a < λ) and w⃗ = ⋃_{(p,d)∈G} d. In V_1[G]:
- each z_a is a total function D_a → E*;
- (M)_θ holds for (z_a)_{a<λ};
- w⃗ is a functional ♦_θ-sequence;
- cardinals, cofinalities and GCH are those of V.

So Q(θ) ∗ A(θ) forces Prep(θ), and in V[K], χ(H_θ) = λ (Lemma 2.5).

*Proof.* *Totality:* Lemma 3.2(i), (ii). *Preservation:* Lemmas 2.4(c) and 3.3(d).

*(M)_θ.* Let (p^0, d^0) force that (k̇_a, u̇_a)_{a<λ} is an assignment. Fix (p′, d′) ≤ (p^0, d^0).
1. **Deciding at each a.** For each a < λ, in V_1, build a descending sequence (p^a_n, d^a_n)_{n≤ω} below (p′, d′).
   - (p^a_0, d^a_0) has a ∈ A_{p^a_0} (Lemma 3.2(i)) and decides k̇_a = k_a.
   - (p^a_{n+1}, d^a_{n+1}) decides u̇_a on d^{p^a_n}_a. This is a < θ-sequence, decided by one extension, by
     Lemma 3.3(d).
   - The ω-th term is the union (Lemma 3.3(a)).
   - Then d_a := d^{p^a_ω}_a = ⋃_n d^{p^a_n}_a, and u̇_a↾d_a is decided, say as ū_a.
2. **The colouring.** Colour a by (k_a, c(p^a_ω, d^a_ω), c_u(ū_a)). Here c_u(ū_a) is the EK-index of ū_a as a
   partial function on λ × θ into θ (Lemma 1.1; |λ × θ| = λ ≤ 2^θ). This is a colouring in V_1 with θ colours.
3. **A monochromatic edge.** By χ(H) = λ there is an H-edge {b, a}, b < a, in one class.
   - The union of the two conditions is a common extension, with unchanged rows at a and b (Lemma 3.3(b)).
   - Apply Lemma 3.2(iii) to the edge {b, a}. This gives (p**, d*) ≤ both.
4. **Why this is a match.** (p**, d*) forces:
   - k̇_b = k_b = k_a = k̇_a;
   - u̇_a↾d_a = ū_a and u̇_b↾d_b = ū_b, and these agree on d_a ∩ d_b, since both are extended by one Φ_c.
5. **J_ba ⊆ d_a ∩ d_b.** Let j ∈ D_b.
   - If j ∈ (d_a △ d_b) ∩ D_b, the values differ (Lemma 3.2(iii)).
   - If j ∉ d_a ∪ d_b, then j ∉ d^{p**}_b (the domain at b is d_b ∪ (d_a ∩ D_b)). Some p‴ ∈ G below p** has j at
     both a and b, and (Diff) for the activated edge {b, a} makes the values differ.

   So |J_ba| < θ, and (b, a) is a match. Since (p′, d′) was arbitrary, (M)_θ holds.

*♦_θ.* Let (p_0, d_0) force that ẇ: θ → θ and Ċ is club. For n < ω, let (p_{n+1}, d_{n+1}) ≤ (p_n, d_n) decide
x_n = ẇ↾ℓ(d_n) and some γ_n ∈ Ċ with γ_n > ℓ(d_n). Then lengthen d_{n+1} beyond γ_n and beyond sup ran x_n < θ.
- Put ℓ_ω = sup_n ℓ(d_n) < θ and x = ⋃_n x_n: ℓ_ω → ℓ_ω.
- The condition (⋃p_n, (⋃d_n)⌢⟨x⟩) forces ẇ↾ℓ_ω = x = w_{ℓ_ω} and ℓ_ω ∈ Ċ (a limit of the γ_n). ∎

## 4. The column forcing B(θ)

**Definition 4.1** ([Elc26] §3; [U] Def 4.1 at width θ). By recursion on α ≤ Λ, P_α consists of
r = (q_r, I_r, (f^r_ξ)_{ξ∈I_r}) with:
- q_r ∈ Q(θ) (a fresh copy, unrelated to any H);
- I_r ∈ [α]^{≤θ};
- f^r_ξ: ℓ_{q_r} → ω good (omitting infinitely many odd numbers on every test);
- r↾ξ ∈ P_ξ forcing (C_ξ) for every ξ ∈ I_r.

Here g_ξ is a P_ξ-name for a map λ → θ, chosen by the bookkeeping of Lemma 4.7. **B(θ)** := P_Λ, with graph
G = ⋃_{r∈F} G_{q_r}.

**Lemmas 4.2–4.8 at width θ [PROVED].** [U] Lemmas 4.2 (projections), 4.3 (density, ≤ θ new indices at once),
4.4 (fusion), 4.5 (size; Λ-Knaster), 4.6 (preservation), 4.7 (bookkeeping) and 4.8 (the graph) hold verbatim.
Replace η by θ and "maps into ω1" by "maps into θ".

*Check of the steps that use sizes or cofinalities.*
- 4.4: the fusion point ℓ* is a blank (cf δ = ω) or a mark (cf δ > ω, possibly cf δ = θ), never a top. Its support
  has size ≤ |δ|·θ = θ. For arbitrary moves of player I, use the non-decreasing-length form of Lemma 2.4(a):
  - if the lengths are eventually constant, the union (q, ⋃I, ⋃f) is a lower bound, by induction on ξ;
  - otherwise append ℓ*.

  So **B(θ) is λ-strategically closed.**
- 4.5:
  - |Q(θ)| = λ by Lemma 2.4(b);
  - supports satisfy λ^θ = λ, and tables satisfy (2^θ)^θ = λ;
  - Knaster: thin to one graph (λ < Λ choices), then to a Δ-system (κ^θ ≤ λ < Λ for κ < Λ), then to one assignment
    of root tables (λ^θ = λ < Λ choices). The union of two is a condition below both, by induction on ξ.

  So **B(θ) is Λ-Knaster**, and |B(θ)| ≤ Λ.
- 4.6: 2^λ ≤ (Λ^λ)^λ = Λ, and (Λ^λ)^ρ = 2^ρ for ρ ≥ Λ.
- 4.7: there are ((λ^λ)·θ)^λ = Λ nice P_α-names for maps λ → θ. Consequently every subgraph Y of G with χ(Y) ≤ θ is
  countably chromatic. Extend a proper θ-colouring of Y to some g = g_ξ ([D] Fact 3.1(a)); then f_ξ properly colours Y.

## 5. (E1): Theorem B at a regular width

**Theorem 5.1 ((E1), local form of [Elc26] Thm B) [PROVED].** Let V ⊨ ZFC + GCH, θ regular uncountable, and let Prep(θ)
hold in V with rows z⃗ and functional ♦ sequence w⃗. Let F be B(θ)-generic. Then in V[F]:
- cardinals, cofinalities and GCH are those of V;
- G is a triangle-free graph on λ with χ(G) = λ;
- every subgraph of G with χ ≤ θ, and every subgraph on < λ vertices, is countably chromatic.

In particular (θ ≥ ℵ1), G has no subgraph of chromatic number exactly ℵ1: **G is a killer of λ = θ⁺.**

*Proof.* Preservation, triangle-freeness, small subgraphs and the columns are §4. It remains to show χ(G) = λ. Suppose
r_0 ⊩ "h: λ → θ is a proper colouring of G". The proof is [U] §§5–7 with these changes.

**5.1 The classification at step a** ([U] §5; [Elc26] §4).
- The data are as in [U] §5: blocks S_c (c < a) with an injection j, j[S_c] ⊆ {c} × θ, and e_a↾S_{<a} = z_a∘j
  (values in E*). There is no τ: the rows already take values in E*.
- A *request at a* is R = (k, J, w) with k < θ, J ∈ [D_a]^{<θ} and w: J → θ. There are θ·θ^{<θ}·θ^{<θ} = θ of them
  (g1); this replaces [U] Lemma 5.2.
- Witnesses, the slot test (∗) with d: (≤ θ fresh indices) → {0, 2}, negative/positive, S_a, γ_a and r*_a are as in
  [U] §5, with η replaced by θ.
- [U] Lemmas 5.3(i), (ii) and 5.4 hold verbatim. They use only |S_{≤a} ∪ X| ≤ θ and the regularity of λ (so γ_a < λ
  exists above ≤ θ bounds).
- [U] 5.3(iii) is not needed: every J ∈ [D_a]^{<θ} is a request.
- (Inv_a): every request (k_a, J, u_a↾J), J ∈ [D_a]^{<θ}, is positive.

**5.2 The trial at step a, scheduled by ♦_θ** (replaces [U] Lemma 6.1's phases; [Elc26] §5).

*Data.*
- Let B = {b < a : |J_ba| < θ}. For b ∈ B, R_b = (k_b, J_ba, u_b↾J_ba) is a request at step b, positive by (Inv_b).
- Put T_b = {ξ ∈ S_{<b} : j(ξ) ∈ J_ba}; then |T_b| < θ.
- [U] Claim 6.2 holds: for ξ ∈ S_{≤b}, e_a(ξ) = e_b(ξ) iff ξ ∈ T_b. (On S_b, e_b takes values in {0, 2} and e_a in
  E*.)

*Scheduling.*
- |S_{<a}| ≤ θ. Fix injections l: S_{<a} → θ and ι: a → θ, and a bijection π: θ × θ → θ.
- Put V_i = l⁻¹[i] for i ≤ θ. The V_i are increasing and continuous, |V_i| < θ for i < θ, and V_θ = S_{<a}.
- *Histories at i:* H_i = the maps V_i → θ. |H_i| ≤ θ^{|i|} = θ.
- A step 0 < i < θ is *selected*, with (σ_i, b_i), if all of the following hold:
  - every w_i(γ) (γ < i) has the form π(ε_γ, β) with one common β ∈ ran ι;
  - b_i := ι⁻¹(β) ∈ B and T_{b_i} ⊆ V_i;
  - σ_i(ξ) := ε_{l(ξ)} (ξ ∈ V_i) satisfies σ_i(ξ) = u_{b_i}(j(ξ)) for every ξ ∈ T_{b_i}.

  Otherwise step i, and step 0, are *unused*.

**Claim 5.2 (scheduling) [PROVED].** Let v: S_{<a} → θ and b ∈ B with v(ξ) = u_b(j(ξ)) for all ξ ∈ T_b. Then some
selected step i < θ has (σ_i, b_i) = (v↾V_i, b).

*Proof.*
- Let w(γ) = π(v(l⁻¹(γ)), ι(b)) for γ ∈ ran l, and w(γ) = π(0, ι(b)) otherwise.
- Let γ_0 = sup{l(ξ) + 1 : ξ ∈ T_b}; then γ_0 < θ, since θ is regular.
- Pick i > γ_0 in the stationary set {i : w_i = w↾i}. Decoding w_i = w↾i gives b_i = b, T_b ⊆ V_i and
  σ_i = v↾V_i, which is eligible. ∎

*Construction.* For i ≤ θ build a common graph q^i, a support I^i (|I^i| ≤ θ), conditions r^i_σ (σ ∈ H_i, i < θ) and
tops t_i (i < θ), with:
- (T1) r^0_∅ = r*_a. For i′ < i and σ ∈ H_i, r^i_σ ≤ r^{i′}_{σ↾V_{i′}}. Each r^i_σ has graph q^i and support I^i.
- (T2) For ξ ∈ I^i, f^{r^i_σ}_ξ depends only on σ↾(V_i ∩ (ξ + 1)).
- (T3) ℓ(q^i) ≤ p(t_i) and t_i < ℓ(q^{i+1}).

*Successor step i → i + 1.*
- First build r̂_σ for σ ∈ H_i exactly as [U] Lemma 6.1 builds r^{i+1}_σ, with V_{n} replaced by V_i.
  - *Selected step.* Apply [U] Lemma 5.3(ii) at step b_i to R_{b_i}, with:
    - s = r^i_{σ_i} (≤ r*_a ≤ r*_{b_i});
    - X = I^i ∖ S_{≤b_i};
    - d′(ξ) ∈ {0, 2} ∖ {e_a(ξ)};
    - δ = ℓ(q^i).

    This gives s_i and t_i. For σ ≠ σ_i, copy s_i below ζ = min{ξ ∈ V_i : σ(ξ) ≠ σ_i(ξ)}, and from ζ on use the
    LF2-extension of its own tables with the value 1 at t_i.
  - *Unused step.* A fresh top and LF2-extensions with the value 1 at t_i.
- Then put r^{i+1}_τ := r̂_{τ↾V_i} for τ ∈ H_{i+1}.
- [U] Claims 6.3 and 6.6 hold with the same proofs.
- (T2) at i + 1: the table at ξ is f^{s_i}_ξ iff τ↾V_i and σ_i agree on V_i ∩ (ξ + 1). Otherwise it is a fixed
  function of f^{r^i_{τ↾V_i}}_ξ, which depends only on τ↾(V_i ∩ (ξ + 1)) ⊆ τ↾(V_{i+1} ∩ (ξ + 1)).
- (T1) holds, since r^{i+1}_τ = r̂_{τ↾V_i} ≤ r^i_{τ↾V_i}.

*Limit step i ≤ θ.*
- As [U] with V_{n(i)} replaced by V_i. Put β_i = sup_{i′<i} ℓ(q^{i′}) = sup_{i′<i} t_{i′} (T3).
- For σ ∈ H_i the sequence (r^{i′}_{σ↾V_{i′}})_{i′<i} is descending, by (T1).
  - If i < θ: add a record at β_i with x_{β_i} = X_i = {t_{i′} : i′ < i}. Its type i < θ is a limit and cf β_i < θ.
    Tables get 0 at β_i.
  - If i = θ: add a top y = β_θ with p(y) = γ_a and L_y = X_θ (cf y = θ, γ_a < ℓ(q^0) ≤ p(t_0) < min L_y). Put
    F^v_ξ = ⋃_{i<θ} f^{r^i_{v↾V_i}}_ξ for v: S_{<a} → θ.
- (T2) at limits uses the continuity of the V_i: ⋃_{i′<i} σ↾(V_{i′} ∩ (ξ+1)) = σ↾(V_i ∩ (ξ+1)).
- [U] Claims 6.4 (legality) and 6.5 (omission on X_i, m = δ + k) hold with the same proofs. So does the fact that the
  limit conditions lie in P_Λ.

*Coincidences ([U] Claim 6.7).* If F^v_ξ(t_i) = e_a(ξ) for some ξ ∈ S_{≤a}, then:
- i is selected, and ξ ∈ T_{b_i} ⊆ V_i;
- v(ξ) = u_{b_i}(j(ξ));
- r^{i+1}_{v↾V_{i+1}}↾ξ = s_i↾ξ ⊩ g_ξ(t_i) = u_{b_i}(j(ξ)).

The proof is [U]'s. The step "ξ ∈ V_{n(i)}" becomes "ξ ∈ T_{b_i} ⊆ V_i", which is part of the selection rule.

*Realising the answers, (Inv_a).* As [U] (R_κ) and Claim 6.8, with V_i in place of V_{n(i)} and v(ξ) ∈ θ.
- At stage κ, v is defined only on S_{<a} ∩ ξ_κ. So "σ = v↾V_i" in Claim 6.8 means any σ ∈ H_i that agrees with v
  on V_i ∩ (ξ_κ + 1). By (T2) all such σ give the same table at ξ_κ (wording inherited from [U]; referee fix 6).
- The order type of I^θ is < λ, because |I^θ| ≤ θ.
- The outcome: p** ≤ r*_a, k_a, and u_a = v∘j⁻¹ on j[S_{<a}], 0 elsewhere. [U] Lemma 5.4 gives (Inv_a).

*No match at a.* Suppose b ∈ B, k_b = k_a and u_b↾J_ba = u_a↾J_ba.
- Then v(ξ) = u_a(j(ξ)) = u_b(j(ξ)) for ξ ∈ T_b, so by Claim 5.2 some i has (σ_i, b_i) = (v↾V_i, b).
- p** extends r^{i+1}_{v↾V_{i+1}} = r̂_{σ_i} = s_i ⊩ ḣ(t_i) = k_b.
- So p** ⊩ h(t_i) = k_a = h(y), on the edge {t_i, y}. Contradiction.

**5.3 The recursion** ([U] Theorem 7.1, with (M)_θ in place of Row's strategy).
- By recursion on a < λ in V, build the descending chain with strictly increasing lengths and fusions at every limit
  ([U] Thm 7.1, referee fix C there), the blocks S_a, and (k_a, u_a) by 5.1–5.2.
- The resulting assignment (k_a, u_a)_{a<λ} ∈ V has no b < a with k_b = k_a, |J_ba| < θ and u_a↾J_ba = u_b↾J_ba:
  such a b would lie in B at step a.
- This contradicts (M)_θ in V. So χ(G) ≥ λ = |G|. ∎

*Remark.* The trial uses nothing about (z⃗, w⃗) beyond (M)_θ and functional ♦_θ in the model where B(θ) is forced.
In particular it does not use H_θ, or the fact that the rows came from A(θ).

## 6. (E3): the preparation through the rest of the stage

**Lemma 6.1 (♦ survives) [PROVED].** Let ν be regular uncountable and P ν-strategically closed (II wins G_ν(P)). A
functional ♦_ν-sequence w⃗ of V remains one in V^P.

*Proof.* Let p_0 force that ẇ: ν → ν and Ċ is club. Play G_ν(P) below p_0.
- I, at step ξ + 1, plays p_{ξ+1} deciding ẇ(ξ) = w*(ξ) and c_ξ = min(Ċ ∖ (ξ + 1)). II plays at limits by its
  strategy. The play has length ν.
- D = {δ < ν limit : ∀ξ < δ, c_ξ < δ} is club in V. Pick δ ∈ D with w_δ = w*↾δ.
- p_δ forces ẇ↾δ = w_δ, and δ ∈ Ċ (δ is a limit of the c_ξ). ∎

**Lemma 6.2 ((M) survives) [PROVED].** Let ν be regular uncountable, σ = ν⁺, and P σ-strategically closed. If (M)_ν
holds in V for rows z⃗, it holds in V^P for the same rows.

*Proof.* P is (ν+1)-strategically closed, so it adds no ν-sequences [I2]. Let p_0 force that (k̇_a, u̇_a)_{a<σ} is an
assignment.
- Play G_σ(P) below p_0. I's move p_{a+1} decides (k̇_a, u̇_a), a ν-sequence, hence a ground object. II plays at
  limits < σ.
- The decided assignment lies in V. Let (b, a) be a match for it in V.
- p_{a+1} ≤ p_{b+1} forces both decisions, hence the match: the rows and J_ba are ground objects. So the conditions
  forcing a match are dense. ∎

**Definition 6.3.** Let V_1 ⊨ GCH, ν regular uncountable, and let Ḃ be an A(ν)-name (A(ν) as in §3, over H_ν ∈ V_1).
Ḃ is *ν-small of column type* if V_1 contains:
- a set 𝔅 ("candidates");
- functions len, code: 𝔅 → ν;
- an operation ⊕: 𝔅 × 𝔅 → 𝔅;
- an operation fus on sequences from 𝔅 of limit length < ν;

such that A(ν) forces:
- (B0) Ḃ is ν-strategically closed;
- (B1) Ḃ ⊆ 𝔅, and every p ∈ Ḃ has, for every γ < ν, an extension p′ ∈ Ḃ with len(p′) > γ;
- (B2) if p, p′ ∈ Ḃ and code(p) = code(p′), then p ⊕ p′ ∈ Ḃ and p ⊕ p′ ≤ p, p′;
- (B3) let δ < ν be a limit and (p_i)_{i<δ} ∈ V_1 a descending sequence in Ḃ with strictly increasing len and
  p_i = fus((p_{i′})_{i′<i}) at limits i < δ. Then fus((p_i)_{i<δ}) ∈ Ḃ, and it lies below every p_i.

**Theorem 6.4 (the composite A(ν) ∗ Ḃ) [PROVED].** Let V ⊨ GCH, ν regular uncountable, K Q(ν)-generic, V_1 = V[K],
and let Ḃ be ν-small of column type. Then A(ν) ∗ Ḃ forces Prep(ν) (the rows and the ♦-sequence of A(ν)).

*Proof.* **♦_ν** holds in V_1^{A(ν)} (Theorem 3.4) and survives Ḃ by (B0) and Lemma 6.1.

**(M)_ν.** A *determined pair* is (α, p) with α ∈ A(ν), p ∈ 𝔅 and α ⊩ p̌ ∈ Ḃ.
- (i) *Density.* Below any (α, ṗ), and for any γ < ν, there is a determined pair (α′, p′) with len(p′) > γ. Decide ṗ
  (by (B1) it is forced to be a ground candidate); extend in Ḃ by (B1); decide the extension.
- (ii) *Plays.* Let ((α_i, p_i))_{i<δ}, δ < ν a limit, be descending determined pairs with strictly increasing len.
  Suppose α_i = ⋃_{i′<i} α_{i′} (componentwise union, Lemma 3.3(a)) and p_i = fus(…) at limits i.
  - Then α_δ := ⋃_i α_i forces that (p_i) is descending and follows the rule: (α_i, p_i) ≤ (α_{i′}, p_{i′}) means
    α_i ⊩ p_i ≤ p_{i′}.
  - So (α_δ, fus((p_i)_{i<δ})) is a determined pair below all of them, by (B3). No extra A(ν)-step is taken at the
    limit.
- (iii) *Codes.* If (α, p) and (α′, p′) are determined, α* ≤ α, α′ and code(p) = code(p′), then (α*, p ⊕ p′) is a
  determined pair below both, by (B2).

Now let (α^0, ṗ^0) force that (k̇_c, u̇_c)_{c<ν⁺} is an assignment, and fix a determined (α′, p′) ≤ (α^0, ṗ^0).
1. **Deciding at each c.** For each c < ν⁺ build in V_1 a play as in (ii) below (α′, p′), of length δ_c < ν. Each
   successor move uses (i) and strictly raises len.
   - *First move:* add c to the R-part (Lemma 3.2(i)) and decide k̇_c = k_c.
   - *Round n < ω:* with X_n the row domain at c at the start of the round (|X_n| < ν), decide u̇_c(j) for the j ∈ X_n
     one at a time, in < ν moves, plus at least one more move. Limits are as in (ii).
   - ν is regular uncountable, so δ_c := sup of the round ends is < ν. (α^c, p^c) is the pair at δ_c, by (ii).
   - Its row domain at c is d_c = ⋃_n X_n, exactly, because the A(ν)-part at δ_c is a union. Every j ∈ d_c was
     decided, so (α^c, p^c) ⊩ k̇_c = k_c ∧ u̇_c↾d_c = ū_c.
2. **The colouring.** Colour c by (k_c, c(α^c), c_u(ū_c), code(p^c)): ν colours in V_1. By Lemma 2.5(c) at width ν,
   χ(H_ν) = ν⁺, so some H-edge {b, c}, b < c, is monochromatic.
3. **The common extension.** As in Theorem 3.4:
   - unite α^b and α^c (the rows at b and c are unchanged);
   - synchronise and activate {b, c} (Lemma 3.2(iii)), getting α**;
   - by (iii), (α**, p^b ⊕ p^c) is a determined pair below (α^b, p^b) and (α^c, p^c).
4. **Why this is a match.** The pair forces:
   - k_b = k_c;
   - u̇_b↾d_b = ū_b and u̇_c↾d_c = ū_c, agreeing on d_b ∩ d_c (one EK function extends both);
   - J_bc ⊆ d_b ∩ d_c, which has size < ν. This is forced by α** alone, as in step 5 of Theorem 3.4.

   So (b, c) is a match. ∎

**Corollary 6.5 (B(ρ) is ν-small of column type; (E3)) [PROVED].** Let ρ be regular uncountable and ν = ρ⁺.
- (a) B(ρ), defined in V_1^{A(ν)}, is ν-small of column type, with:
  - 𝔅 the triples (q, I, f) of V_1 of the shape of Definition 4.1 at width ρ;
  - len(q, I, f) = ℓ_q;
  - code(q, I, f) = (q, EK-index of ξ ↦ t(f_ξ) on I), for an injection t of the maps ℓ → ω (ℓ < ν) into ν;
  - (q, I, f) ⊕ (q, I′, f′) = (q, I ∪ I′, f ∪ f′);
  - fus the fusion of [U] Lemma 4.4 at width ρ.

  Hence **Q(ν) ∗ A(ν) ∗ B(ρ) forces Prep(ν).**
- (b) Q(ℵ1) ∗ A(ℵ1) forces Prep(ℵ1) (Theorem 3.4).
- (c) If W ⊨ GCH + Prep(ν) and σ = ν⁺, then W^{Q(σ) ∗ A(σ)} ⊨ Prep(ν).

  Q(σ) is σ⁺-strategically closed (Lemma 2.4(a)) and A(σ) is < σ-closed. So Q(σ) ∗ A(σ) is σ-strategically closed
  [I1], and Lemmas 6.1 and 6.2 apply.

*Proof of (a).*
- (B1): A(ν) is < ν-closed, so it adds no sequences of length < ν. A B(ρ)-condition is a graph of length < ν with
  ρ-sized data, a support in [ν⁺]^{≤ρ} and ρ tables ℓ → ω. All of these are the same in V_1 and V_1^{A(ν)}.
  Lengthening is [U] Lemma 4.3.
- (B2): there are |Q(ρ)| = ρ⁺ = ν graphs (Lemma 2.4(b)) and Σ_{ℓ<ν} 2^{|ℓ|} = ν tables, and Lemma 1.1 applies with
  θ = ν, X = ν⁺, Y = ν and partial functions of size ≤ ρ < ν. So there are ν codes. Equal codes mean the same graph
  and equal tables on the common support. In V_1^{A(ν)} the union is a condition below both, by the induction of
  Lemma 4.5.
- (B3) and (B0): [U] Lemma 4.4 at width ρ (plays of length < ρ⁺ = ν), in the form of §4 for arbitrary I-moves. ∎

**(E3) as [G] uses it.** In Theorem G step 2 (ν regular uncountable, σ = ν⁺):
- after stage ν, Prep(ν) holds, by (a) if ν = ρ⁺ with ρ regular, or (b) if ν = ℵ1;
- it survives Q(σ) ∗ A(σ) by (c);
- Theorem 5.1 then applies to B(ν).

Both (a) and Theorem 6.4 need **B(ρ) immediately after A(ν)**; see (D1) in §8. The case "ρ singular, P_Λ^ρ in place of
B(ρ)" is §9.

*Remark 6.6 (H_ν survives, but is not needed) [PROVED].* The properties "χ(H_ν) = ν⁺ and H_ν[X] countably colourable
for |X| < ν⁺" also survive A(ν) ∗ B(ρ) ∗ Q(σ) ∗ A(σ).
- The last two factors are σ-strategically closed, and a colouring ν⁺ → ν is a σ-sequence. Decide it along a play, as
  in Lemma 6.2.
- A(ν) ∗ B(ρ) has a dense set of determined pairs with ν codes in which like-coded pairs are compatible (Theorem 6.4
  (iii)). A proper colouring into ν would give a ground colouring by (c(α), code(p), value) for the deciding
  determined pair (α, p); like-coded pairs then have a common extension (referee fix 7).

Nothing uses this: H_ν is consumed inside stage ν.

## 7. (E4) collected

**Proposition 7.1 ((E4)) [PROVED].** Over any ZFC + GCH model in which each forcing is defined (ν regular uncountable,
σ = ν⁺):

| forcing | closure | chain condition | size | GCH, cardinals |
|---|---|---|---|---|
| Q(σ) | σ⁺-strategically closed (Lemma 2.4(a)) | σ⁺⁺-c.c. (by size) | σ⁺ | preserved (2.4(c)) |
| A(σ) (over V^{Q(σ)}) | < σ-closed (3.3(a)) | σ-centred, so σ⁺-Knaster (3.3(b)) | σ⁺ | preserved (3.3(d)) |
| B(ν) | σ-strategically closed (§4, Lemma 4.4) | σ⁺-Knaster (§4, Lemma 4.5) | σ⁺ | preserved (Lemma 4.6) |

Moreover, the stage T = Q(σ) ∗ Ȧ(σ) ∗ Ḃ(ν):
- is σ-strategically closed [I1], hence (ν+1)-strategically closed ([G] Lemma 6.1 (S2));
- Ȧ(σ) ∗ Ḃ(ν) is σ⁺-c.c. over V^{Q(σ)} ([G] (S3));
- T preserves GCH ([G] (S4));
- T has a dense subset of size σ⁺ ([G] (S1), read as a dense presentation, as in [Elc26] §6).

*Proof of the last clause.*
- Consider the triples (q, ǎ, p̌) with a an A(σ)-candidate (coded by a < σ-sequence of ordinals < σ⁺) and p a
  B(ν)-candidate (coded by a ν-sequence of ordinals < σ⁺), such that q ⊩ ǎ ∈ Ȧ(σ) and (q, ǎ) ⊩ p̌ ∈ Ḃ(ν).
- They are dense. Q(σ) adds no σ-sequences, and Q(σ) ∗ A(σ) adds no ν-sequences, so ȧ and ṗ can be decided as
  ground objects.
- There are at most σ⁺·(σ⁺)^{<σ}·(σ⁺)^ν = σ⁺ of them. ∎

## 8. Where [G]'s use differs from what [Elc26] proves

- **(D1) (E3) at B(ρ) is positional, not a preservation theorem.** [Elc26] §6 does not show "(M)_ν holds in W ⇒
  (M)_ν holds in W^{B(ρ)}". It re-proves (M)_ν for the two-factor order A(ν) ∗ B(ρ) over V^{Q(ν)}, using χ(H_ν) = ν⁺
  there (Theorem 6.4 here).
  - We do not know whether (M)_ν survives every ν-strategically closed, ν⁺-Knaster forcing (nothing is claimed
    either way). The naive argument fails: a match needs u_c on an agreement set that is not known in advance, and
    B(ρ) adds ν-sequences, so u_c cannot be decided whole. This is why [Elc26] decides u_c only on the row domain
    d_c, which it controls through H_ν.
  - So (E3) must be read as Corollary 6.5 (a) + (c). A sufficient condition (referee fix 5) is that nothing sits between Q(ν) and A(ν), and that B(ρ) (or P_Λ^ρ) is
    forced directly after
    A(ν), over the same V^{Q(ν)}. This holds in 𝔻1, 𝔻1′ and 𝔻2: each stage at ν = ρ⁺ is [C(ν) ∗] Q(ν) ∗ A(ν) ∗ B(ρ),
    or P^ρ ∗ Q(ν) ∗ A(ν) ∗ P_Λ^ρ.
  - Any redesign that puts a forcing X between A(ν) and B(ρ) must re-check this: Theorem 6.4 applies if X ∗ B(ρ)
    satisfies (B0)–(B3) of Definition 6.3; otherwise a new argument is needed.
- **(D2) The preparation.** [G] §4 includes H_ν in "the width-ν preparation". Only (M)_ν and ♦_ν are used after
  stage ν: Theorem 5.1 needs nothing else (Remark after 5.3). H_ν is used only by the re-proof inside stage ν.
  - [G] §4's plan "for H_ν, use the strategic form of [D] Lemma 5.6" is therefore unnecessary (and Remark 6.6 gives it
    anyway).
  - Suggested reading: Prep(ν) := (M)_ν for the A(ν)-rows + functional ♦_ν.
- **(D3) (E1)'s hypothesis.** "… and Q(σ) ∗ A(σ) has been forced over it" is not a hypothesis of Theorem B. The local
  form needs only GCH + Prep(ν) in the model where B(ν) is forced (Theorem 5.1). The clause only records where B(ν)
  sits. The conclusion is stronger than a killer: every ≤ ν-chromatic subgraph is countably chromatic ((S) of [Elc26]).
- **(D4) Profiles.** All entries of [G] §3.1 hold, some in stronger form:
  - Q(σ) is σ⁺-strategically closed ([G]: "< σ⁺-strategically closed"; [Elc26] says "< λ-distributive").
  - A(σ) is σ-centred ([Elc26] says "λ-cc").
  - B(ν) is σ-strategically closed and σ⁺-Knaster ([G] and its referee R1: "c.c., not Knaster"; [Elc26] claims only
    the c.c.). The Δ-system proof gives Knaster ([U] Lemma 4.5).
  - [G] (S1) "|T_σ| ≤ σ⁺" holds for a dense subset (Prop 7.1), which is all that nice-name counting needs.
  - [G] Lemma 6.1's bound |R_{<σ}| ≤ σ for the full-support iteration of the stages is also a statement about dense
    presentations: iterand names must be coded as in [Elc26] §7 (presentations on ordinals < σ′⁺ with a largest
    element, names as labelled antichains). The dense form of (S1) alone does not give it. This belongs to
    [LIT-IT]/[Elc26] §7, not to (E4); it is not re-proved here (referee fix 4).
- **(D5) Strategic closure with arbitrary moves.** [Elc26] §1 and [U] Lemma 4.4 state the fusion for plays whose
  lengths strictly increase. [G] uses genuine strategic closure, in which I's moves are arbitrary. The
  non-decreasing-length fusion of Lemma 2.4(a) closes this cosmetic gap.
- **(D6) Source file.** The pinned local copy `p1175sing/ext/elc/` lacks §§6–8 and §11, which contain the argument
  behind (E3) and the class-forcing model. If [G] cites "[Elc26 §§6–7]", the local copy should include 06–07
  (commit 79693fd).
- **(D7) K^glob in 𝔻1′ (found by the referee).** [G] §3.3 defines K^glob "computed in L⁻" for 𝔻1 and then moves
  S_{ℵ1} in front of it for 𝔻1′, without saying where K^glob is then computed. It must be computed in
  L⁻[G_{S_{ℵ1}}], as [G] Lemma 6.1 and Prop 9.3 already read it. C(ℵ2)^{L⁻} need not stay ℵ2-strategically closed
  after A(ℵ1) adds ω1-sequences (player I can code a new subset of ω1 into a play, and then no lower bound lies
  in L⁻). [G] §3.3 should say so.

Not a difference:
- [Elc26]'s A(σ), B(ν) and stage order Q(σ) ∗ A(σ) ∗ B(ν) are [G]'s.
- ♦_θ is forced; for θ the successor of an uncountable cardinal it also follows from GCH (Shelah), but nothing
  here uses that.
- (M)_θ, J_ba and the E*-valued rows are the same.

## 9. Bonus: (E5) of [G]

**Corollary 9.1 [PROVED, modulo the profile of C(σ) in [G] §3.1 and, for the class product K^glob, [LIT-CF]].**
- (i) Let ρ be singular and ν = ρ⁺. P_Λ^ρ of [U] §4 (cf ρ = ω) or of [COF] Thm 2.1 (any cofinality), defined over
  V_1^{A(ν)}, is ν-small of column type. So P^ρ ∗ Q(ν) ∗ A(ν) ∗ P_Λ^ρ forces Prep(ν). This is **(E5)(i)**.
- (ii) In 𝔻2, C(σ) (σ = ν⁺) is σ-strategically closed, so it preserves Prep(ν) (Lemmas 6.1, 6.2). This is
  **(E5)(ii)**.
- (iii) In 𝔻1′, with K^glob computed in L⁻[G_{S_{ℵ1}}] (see (D7)), K^glob is ω2-strategically closed there (a
  full-support product of σ-strategically closed factors, σ ≥ ℵ2 [I1]; the factor profile from [G]'s table, over
  that GCH ground), so it preserves Prep(ℵ1). This is **(E5)(iii)**. For the class product, [LIT-CF] is needed to
  place each assignment of length ℵ2 in a set-sized sub-product.

*Proof.* (i) The proof of Corollary 6.5(a), with [U]'s P_Λ at width ρ in place of B(ρ):
- conditions are (q, I, f) with q ∈ Q_ρ of length < ρ⁺ = ν, I ∈ [ν⁺]^{≤ρ} and tables ℓ → ω, all < ν-sized;
- |Q_ρ| = ρ⁺ = ν ([U] Lemma 4.5, (G1)), and 2^ρ = ν tables;
- EK applies with partial functions of size ≤ ρ < ν on ν⁺;
- like-coded unions are conditions ([U] Lemma 4.5's union argument, verbatim in [COF] §2);
- (B0), (B3): the fusion for plays < ν in the arbitrary-move (non-decreasing-length) form of §4, which transfers
  verbatim because the fusion point is a blank or a mark at every cofinality ([COF] §2). (Referee fix 2.)

So (B0)–(B3) hold and Theorem 6.4 applies over V_1 = W[P^ρ][Q(ν)]. [G] puts P_Λ^ρ immediately after A(ν).

(ii), (iii) are Lemmas 6.1 and 6.2. ∎

So [G] §4's (E5) can be upgraded from SKETCH to PROVED, and Theorem G needs no unproved [Elc26]-type input. What
remains is in its other hypotheses (LH^glob(η), [LIT-*]).

## 10. Referee record

**R1 (1 Jan 2027, finished about 14:05 CET; blind referee, Claude Opus 5.5, read-only, no web, nothing run).** It
read ELC.md, [U], [COF] §2, [G] and [Elc26] §§0–8, 11 directly, and re-derived every PROVED item.

*Verdict.* No error found that affects (E1)–(E5). Every PROVED item holds, some after small fixes. It checked that the
cited lemmas of [U] (Fact 2.2, Lemma 3.1, Theorem U1, Lemmas 4.2–4.8, 5.3, 5.4, 6.1 with Claims 6.2–6.8) and of
[COF] §2 state what ELC.md uses.

Item by item:
- Lemma 1.1, Remark 2.1a, Fact 2.2, Theorem 2.3, Lemma 2.5: HOLDS.
- Lemma 2.4: HOLDS WITH FIX (the parenthetical "< λ⁺-strategically closed" was off by one).
- Definition 3.1 (the right reading of [Elc26] §2), Lemmas 3.2, 3.3, Theorem 3.4: HOLDS.
- §4 (Lemmas 4.2–4.8 at width θ, λ-strategic closure with arbitrary moves, Λ-Knaster): HOLDS.
- Theorem 5.1: HOLDS. Checked: Claim 5.2; (T1), (T2) with growing V_i; the selection rule T_{b_i} ⊆ V_i in the
  coincidence claim; realising the answers; the contradiction with (M)_θ. Cosmetic wording in (R_κ) inherited from [U].
- Lemmas 6.1, 6.2, Theorem 6.4, Corollary 6.5: HOLDS. Remark 6.6: HOLDS WITH FIX (the code).
- Prop 7.1: HOLDS.
- §8: HOLDS WITH FIX. Confirmed against [G] §§3.2–3.3: in 𝔻1, 𝔻1′, 𝔻2 every stage at ν = ρ⁺ has its builder right
  after A(ν), nothing sits between Q(ν) and A(ν), and between stage ν and B(ν) come only C(σ), K^glob (𝔻1′, ν = ℵ1) and
  Q(σ) ∗ A(σ). So 6.5 / 9.1 and Theorem 5.1 cover Theorem G step 2 as [G] uses it.
- Corollary 9.1: HOLDS WITH FIX ((i) cite the arbitrary-move fusion; (iii) K^glob computed in L⁻[G_{S_{ℵ1}}]).

*Fixes, all applied in this version:*
1. Cor 9.1(iii) and new (D7): K^glob in 𝔻1′ is computed after S_{ℵ1}.
2. Cor 9.1(i): (B0) for P_Λ^ρ cites the arbitrary-move fusion of §4.
3. Lemma 2.4(a): λ-strategically closed, not "< λ⁺".
4. (D4): [G] Lemma 6.1's iteration-size bound needs [Elc26] §7's dense presentations (flagged, not re-proved).
5. (D1): the position condition is sufficient, not "exactly"; nothing may sit between Q(ν) and A(ν).
6. Theorem 5.1: the (R_κ) wording for partially defined v.
7. Cosmetic: (D3) "countably chromatic"; Remark 6.6's code; the r_0 clash in Lemma 2.5; the ♦-from-GCH remark.
