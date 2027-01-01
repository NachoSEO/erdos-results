# OPP13: adversary of GUESS §10 (S3, S4) and PORT §Q (S2, O3)

*Phase 13, 1 Jan 2027, from about 20:19 CET. Opponent's adversary.*

*Targets:*
- [G] = GUESS.md §10 (l. 4598–5003, as of 20:19): 10.1–10.8. S4 = 10.6A, 10.6B. S3 = 10.2B–10.5.
- [PT] = PORT.md §Q (l. 652–1009): S2 = Q.1–Q.2, O3 = Q.3–Q.9.

*Sources re-read:*
- [FR] = ../../p1175h/notes/FREE.md: Setting F.0, Lemma F.1, §5.1–5.2;
- [COF] = ../../p1175h/notes/COF.md: 5.1, Theorem 5.2, §10 setting, Theorem 10.2;
- [F] = ../../p1175f/README.md l. 206–207 (H_i, L^i_ζ);
- [ADG] = ADG.md §13 (13.1, 13.2);
- README = ../../p1175h/README.md §2.1–2.2 (CI_η, the game, faulty moves), Cor 8.9;
- [PT] §2, P.3–P.8, P.10–P.14;
- [G] 8.24A–B and the 8.25 correction;
- [OPP7] Lemma 7.2.

*Not done, as instructed:* [G] §11 (cf δ > ω). Indexing is [COF]'s: P_b has size ℵ_{b+1}.

## 0. Verdict

**All three HOLD.** I found no step that fails, no silent use of η = ℵ_ω, and no way for the Opponent to make a
Row move faulty. The fixes are wording or citation only (N1–N6, plus the choice of ψ in §1.4). Referee round 19 found nothing WRONG and no GAP (§R).

| Item | Verdict |
|---|---|
| S4: [G] Lemma 10.6A (a) (size) | HOLDS. It is insensitive to overlapping π-ranges (Lemma 13.1), which closes my own [OPP12] §3 concern |
| S4: [G] Lemma 10.6A (b) (covering) | HOLDS, with N1 (the self-point parity) and N2 (the two meanings of "H_i") |
| S4: [G] Corollary 10.6B (commitments) | HOLDS. CI_η is re-derived from README §2.1's explicit ψ (Lemma 13.2, once ψ is fixed to it), and P.7 (a)'s inclusion is checked |
| S4: the question "can the Opponent make a Row move faulty at non-fixed η, cf δ = ω, δ > ω?" | **No** (§1.4), modulo the inputs listed in 10.6A–B |
| S3: [G] 10.2B ((In1) at η) | HOLDS. N3: it needs only m − 1 ∈ J, not (I1) |
| S3: [G] 10.3 (task maps, count) | HOLDS. N3 applies again: (I1) is not needed for the count |
| S3: [G] 10.4A (diagonal system) | HOLDS modulo S2 |
| S3: [G] 10.4B (diagonal choice) | HOLDS. 𝒜(θ) can have ℵ_{m+1} elements, and [OPP7] 7.2 needs no bound (N4) |
| S3: [G] 10.5 (pattern tasks, zero links, P.2) | HOLDS modulo S2 |
| S2: [PT] Q.1, Q.2 | HOLD |
| O3: [PT] Q.3–Q.5 (rows Φ^{ρX}, addresses, counts) | HOLD |
| O3: [PT] Q.6–Q.9 (D_bad stops, first coordinates, pull-back) | HOLD, with N5 (a route of length 0 at a D_bad block) and N6 (the scope of Q.9 (c)) |

## 1. S4: [G] 10.6A–B

### 1.1 What the attack needs

A move of Row is faulty if some targeted dangerous (b, a) has J_ba ⊄ W for every W ∈ 𝒲_b (README §2.2, l. 202–203).
For the Opponent to win this way, one of the following must fail for some H-edge b < a:
- (i) 𝒲_b is a legal commitment at step b: 𝒲_b ⊆ [D_b]^{<η}, |𝒲_b| ≤ η, and 𝒲_b is fixed from the play up to b;
- (ii) agree(Φ^0 b, Φ^0 a) ⊆ W(b, ρ̄(b, a));
- (iii) ψ_a = ψ_b on b ∖ Δ′(b, ρ(b, a));
- (iv) J^ρ_{ba} ⊆ J^0_{ba}, for Row's actual rows z^{ρK};
- (v) every target is an H-edge (T^M_η ⊆ T^H).

I attacked each point. Each survives. The checks follow.

### 1.2 The size of W(b, r̄) (point (i))

[OPP12] §3 named S4 as the Opponent's best escape. The concrete worry behind it was README 8.8's size step ("on
W ∖ W_0 the copy map is injective into strictly earlier blocks, and [COF 12.3] gives |W| ≤ ℵ0·|W_0| < η", README
l. 1700–1701), which was written for window designs whose π-ranges are disjoint. In the full-block design they need
not be disjoint:
- [COF] 5.2 and 10.2 fix arbitrary injections π_i: ω_i → P_{<i};
- [PT] §1 (l. 111) takes π_b to be the identity into P_{b−1} at successors b;
- the π_k of the limit blocks may meet the earlier ranges.

10.6A (a) does not use README's step.

**Lemma 13.1 (the size step needs no disjointness) [PROVED from [COF] 5.1 (iii), LIT-ρ (a) for ρ̄, and (β1)].** Let
b < λ, r̄ < η and l = l(r̄). For every i ∈ J with i ≥ l, the third set of W_i injects into W_{<i}. Hence
|W_{<i}| ≤ ℵ_l for every i ∈ J ∪ {δ}, whatever the overlaps of the ranges π_i[ω_i] for different i.

*Proof.*
- *The injection.* The map ζ ↦ π_i(ρ̄(ξ^{b,i}_ζ, b)) on ζ < ht_i(b) is the composite of three injections:
  - ζ ↦ ξ^{b,i}_ζ, the enumeration of pred_i(b);
  - e^i_b = ρ̄(·, b) on pred_i(b), which is injective by [COF] 5.1 (iii). Its values are < ω_i, because ξ ∈ pred_i(b)
    gives lev(ξ, b) ≤ i, and ρ̄(ξ, b) < ω_{lev(ξ,b)};
  - π_i: ω_i → P_{<i}, a single injection.

  The third set is the preimage of W_{<i} under this map, so its size is ≤ |W_{<i}|. Only the injectivity of the
  one map π_i is used. Whether π_i's range meets π_k's range for some k ≠ i plays no role, because each block i is
  bounded by the whole of W_{<i}, not by a part of it.
- *The induction.*
  - |W_0| = |P_0| = ℵ_{j_0} ≤ ℵ_l.
  - For i ∈ J with i < l, |W_i| = ℵ_{i+1} ≤ ℵ_l.
  - For i ≥ l, |W_i| ≤ 1 + (|r̄| + ℵ0) + |W_{<i}| ≤ ℵ_l. This uses r̄ < ω_l and LIT-ρ (a) for ρ̄.
  - At a limit i, W_{<i} is a union of ≤ |i| + 1 ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_l sets, each of size ≤ ℵ_l ((β1)).
- Finally, l(r̄) < δ because r̄ < ω_δ = sup_{i<δ} ω_i. So ℵ_l < η. ∎

So the README bound ℵ0·|W_0| is replaced by the cruder ℵ_{l(r̄)}. That is enough, since commitments need only size
< η. This closes the concern of [OPP12] §3.

*Legality.* W*(b, r, r̄) ⊆ b × η = D_b. Its size is < η by Lemma 13.1 and LIT-ρ (a) for Δ′. There are |η × η| = η
pairs (r, r̄). Every ingredient is read from ⟨C_γ : γ ≤ b⟩ and ground data:
- ρ(·, b) and ρ̄(·, b);
- pred_i(b) and ht_i(b);
- ψ_b;
- the ground injections π_i.

None is a row value or an Opponent reply. So 𝒲_b is a fixed move at step b, as 10.6B (a) says.

### 1.3 The covering (point (ii))

I re-derived 10.6A (b2) line by line from [COF] Theorem 5.2's proof, with [FR] F.1's modified upper values. It
holds. Three points needed a source that 10.6 does not quote.

- **N1 (the self-point parity).** In the middle range (ht_i(b), ht_i(a)], 10.6A says "b's value is even and a's is
  odd (a copy value)". At ζ = ht_i(a) the value of a is its self-point value. [G] 10.1 says only that the self point
  "reads v". The value is odd, because the self point is a copy position (ζ ≤ ht_i(v), [COF] 5.2's copy clause).
  Its source depends on the convention, and the sources disagree:
  - [COF] 5.2 reads with e^i_v(v) = 0, so the source is π_i(0);
  - [PT] §1 (l. 111) and P.3 use π_b(ρ̄(ξ, v)) at every copy position, so the source is π_b(ρ̄(v, v)), and
    ρ̄(v, v) ≥ 1 ([F] l. 201).

  Only the parity is used, and Φ^0 and Φ^ρ share one convention, so nothing downstream changes (round 19). *Fix:
  cite the copy clause at this step, state only the parity, and fix one convention for the self point in [PT] §1.*
- **N2 ("H_i").** 10.6A (b2) writes {b, a} ∈ H_i, which means the set of edges of H with ρ < ω_i ([F] l. 206; [COF]
  §5). This is the graph that d^i_ζ colours on L^i_ζ = {v : ht_i(v) < ζ}. It is not 8.24A's H_m, the Q(ℵ_m)-graph on
  ω_{m+1}. T^M_η uses both. With the right reading, b, a ∈ L^i_ζ for ζ > ht_i(a), and d^i_ζ(b) ≠ d^i_ζ(a). *Fix: say
  which H_i is meant.*
- *The form of the upper values is uniform in v.* For i ∈ J*, every vertex has 2·⟨d^i_ζ(·), E^i_·(ζ)⟩. For i ∉ J*,
  every vertex has 2·d^i_ζ(·) ([FR] F.1, with I = J*). So two vertices never use different forms at one coordinate,
  and "equal values give equal d-components" is valid. The E-data ([G] 8.24A's ⟨F^i, σ^{i+1}⟩, set to 0 off I_c)
  are arbitrary functions for F.1, and they play no part in the covering.

The remaining steps check as written:
- the recursion is on the block index, and π_i maps into P_{<i};
- pred_i(b) = pred_i(a) ∩ b, since ρ(b, a) < ω_l ≤ ω_i ([COF] 5.1 (ii));
- the ultrametric step gives ρ̄(ξ, a) = ρ̄(ξ, b) when ρ̄(ξ, b) > ρ̄(b, a), so the two copies have the same source;
- the level identity l(ρ̄(b, a)) = lev*(b, a) follows from ρ ≤ ρ̄ < ω_{lev} ([COF] 5.1 (iii)).

### 1.4 The first coordinates, Row's actual rows, the targets (points (iii)–(v))

**Lemma 13.2 (CI_η from the explicit ψ) [PROVED from LIT-ρ (a)–(c)].** Let ψ_b(c) = ⟨ρ(c, b), otp{c′ < c : ρ(c′, b) =
ρ(c, b)}⟩ (README §2.1), and let Δ′(b, r) = {c < b : ρ(c, b) ≤ r}. Then:
- ψ_b: b → η is injective;
- |Δ′(b, r)| ≤ |r| + ℵ0;
- for b < a, ψ_a(c) = ψ_b(c) for every c ∈ b ∖ Δ′(b, ρ(b, a)).

*Proof.*
- *Injective.* Two c's with the same first entry s are ordered, and the later one has the earlier one in its set, so
  its second entry is larger.
- *Into η.* The second entry is < (|s| + ℵ0)⁺ ≤ η, by LIT-ρ (a).
- *The size of Δ′.* This is LIT-ρ (a).
- *Agreement.* Let c < b < a with s := ρ(c, b) > r := ρ(b, a).
  - By LIT-ρ (b), ρ(c, a) ≤ max(s, r) = s. By (c), s ≤ max(ρ(c, a), r). Hence ρ(c, a) = s.
  - Let c′ < c. If ρ(c′, b) = s, then ρ(c′, a) ≤ s by (b), and s ≤ max(ρ(c′, a), r) by (c), so ρ(c′, a) = s.
  - Conversely, if ρ(c′, a) = s, then ρ(c′, b) ≤ max(s, r) = s by (c), and s ≤ max(ρ(c′, b), r) by (b), so
    ρ(c′, b) = s.
  - So the two otp-sets are equal, and ψ_a(c) = ψ_b(c). ∎

This is the direction 10.6B (b) uses. If (c, ξ) ∈ J^0_{ba} and c ∉ Δ′, then Φ^0(b)(ψ_b c) = Φ^0(a)(ψ_a c) =
Φ^0(a)(ψ_b c). So ψ_b(c) ∈ agree ⊆ W(b, r̄).

*Scope (round 19).* README gives this ψ only "for example". [PT] P.5, [FR] F.1 and [G] 10.6B take ψ from [E] 8.2
without fixing it. Lemma 13.2 applies once ψ is fixed to the explicit one.
- That ψ is ρ-definable from ⟨C_γ : γ ≤ b⟩, so 𝒲_b's legality (§1.2) is unchanged.
- With ψ fixed this way, Lemma 13.2 replaces [E] 8.2 in 10.6B.

*Fix: fix ψ to the explicit one in [PT] §1.*

*Point (iv).* [PT] P.7 (a)'s decoder p: p(2n) = 2n and p(2·⟨a, …⟩ + 1) = 2·p(a) + 1.
- It is well defined, because the code is injective and ⟨a, …⟩ ≥ a.
- p(Φ^ρ(v)(ζ)) = Φ^0(v)(ζ) by induction on the block: the upper values coincide, and the copy sources coincide.
- The first component F^K_a(c) contains Φ^0(a)(ψ_a c).

So equal z^{ρK}-values give equal z^0-values, and J^ρ ⊆ J^0. The same holds for [PT] P.11's first components and
Q.3's six-entry code, by the same decoder. So S4 also covers the cf δ > ω rows. This is not needed here.

*Point (v).* T^M_η := {b < a : {b, a} ∈ H, …} ([PT] §2), with H = H^{(J,δ)}, the graph whose H_i the d^i_ζ colour
([FR] F.0, F.4).

**Answer to the brief.** At a non-fixed η = ℵ_δ with cf δ = ω and δ > ω, the Opponent cannot make a Row move
faulty against (z^{ρK}, T^M_η, 𝒲). Every targeted pair is an H-edge. Its window is covered by
W*(b, ρ(b, a), ρ̄(b, a)) ∈ 𝒲_b, whether or not it is dangerous. This holds modulo:
- LIT-ρ (a)–(c) for ρ and ρ̄ at ordinal levels;
- [COF] 5.1;
- ρ ≤ ρ̄ (README 8.7);
- (β1);
- (A_J) for H^{(J,δ)} (the d^i_ζ);
- the choice of ψ: [E] 8.2, or Lemma 13.2 once ψ is fixed to README's explicit ψ;
- [PT] P.7 (a).

No cofinality hypothesis enters. cf δ = ω is needed only to define z^{ρK} (P.5).

## 2. S3: [G] 10.2B–10.5

- **10.2B** [checked]. The node clause of ≤_{m−1} is y ≤_m y′, and I_{m−1} = (m − 1, δ) = [m, δ) = {m} ∪ I_m. So:
  - the lift F̃_ε is ≤_{m−1}-monotone;
  - the restriction of 10.2A's t̃* is ⊑_m t_0;
  - stability transfers, because the lift of t″ ⊑_m t* with g̃″(m) := g̃*(m) is ≤_{m−1} t̃*.

  10.2A at n = m − 1 handles ω_{n+1} = ω_m maps into P(ω_{m−1}), which is what 10.2B needs ([FR] §5.1 states Lemma 8.8
  for every n ∈ J, limit n and j_0 included).
  - **N3.** 10.2B cites (I1) for m − 1 ∈ J. But m ∈ I_c ⊆ J* already gives m − 1 ∈ J. 10.3 (c)'s "|δ| ≤ ℵ_{m−1}, which
    (I1) gives" also follows from m − 1 ≥ j_0. (I1) says m − 1 ∈ J*, that is, m − 1 is a successor > j_0. The strict
    part m − 1 > j_0 is used at P.2's ω_{j_0+1} ≤ ω_{m−1} (10.5 (a)). The successor part is what lets the σ^m-datum sit
    in a block of J* (P.7 (b)). *Optional wording fix.*
- **10.3** [checked].
  - (a) Witnesses transfer: r_w ≤ q′ ≤ q; y ≤_m y′ <_m v gives y <_m v; and g′ ≥ g on I_m keeps the threshold clause.
  - (c) The count holds:
    - |[D_β]^{<ℵ_m}| = ℵ_m^{<ℵ_m} = ℵ_m for successor m under GCH;
    - |Pat(Ω(J))| ≤ ℵ_m^{|Ω(J)|} = ℵ_m for |J| < ℵ_m, because ℵ_m is regular;
    - f < ω_m.

    So each θ ∈ C_m has ≤ ℵ_m maps, within 10.2B's ω_m.
- **10.4A** [checked modulo S2].
  - The successor link ρ(b_ξ, b_{ξ+1}) = 0 comes from 10.2B's ρ(b_ξ, y_{t_ξ}) = 0 and the attach.
  - [ADG] 13.1 (b) holds by induction: consecutive links are 0, and limits are < ω_m by 13.1 (ii).
  - 13.1 (iv)'s second clause gives s_θ ⊑_m t_ξ, because the attach keeps g.
  - Heredity gives (d).
- **10.4B** [checked].
  - **N4.** 𝒜(θ) ranges over p ∈ Pat(Ω(D_θ)), which has ℵ_m^{ℵ_m} = ℵ_{m+1} elements. So 𝒜(θ) can have ℵ_{m+1}
    elements. [OPP7] Lemma 7.2 picks one bad element per θ by AC and needs no bound on |𝒜(θ)|. It also returns β in
    the club (here C_m ∩ Lim), and 10.4A stabilised exactly those β.
  - The step k ∈ V_{t_β}(β, p′, f) ⊆ V_{t_β}(β, J, p↾Ω(J), f) is 10.3 (b) with p′↾Ω(J) = p↾Ω(J).
  - |J| < ℵ_m is (M1).
- **10.5** [checked modulo S2].
  - (a) The three link cases are correct. At m ∈ I_c, ρ(y*_k, y*_m) ≤ max(ρ(y*_k, b_0), ρ(b_0, y*_m)) = 0.
  - P.2's walk at (y*_m, α_0) has:
    - type term < ω_{j_0+1}, since otp(C_{α_0} ∩ y*_m) has cardinality ≤ |δ|;
    - step term ρ(y*_m, y*_m) = 0;
    - finitely many tail terms among y_μ, y*_μ, …, y*_{m−1} (μ the last limit level below m, or j_0), each 0 by the
      links and LIT-ρ (b).
  - (b) ⊑_m ⊆ ≤_m, because <_m ⊆ <_{m+1}. So t*_m ≤_m s^{(m)}_0 inherits 10.2A's stability for U_m and the V^m(β).
  - (c)–(e) are as stated.

## 3. [PT] §Q

### 3.1 S2 (Q.1, Q.2)

- **Q.1** [checked against [ADG] 13.1's proof]. The only cardinal-dependent points are the two that Q.1 lists:
  - otp(E_θ) = otp(D_θ) ≤ ω_m < η;
  - the R-union of < ω_{m+1} < λ conditions, on ≤ θ·η = η vertices.

  The ρ-bound (ii) reads otp(D_θ ∩ ξ) < otp(D_θ) ≤ ω_m, with finitely many tail terms < ω_m, at every ordinal m.
  Adding 0 to every D_θ keeps club, order type (1 + ω_m = ω_m) and coherence. (iii) uses [COF] 5.1 (i)–(ii) at
  ordinal levels. (iv) uses the regularity of ω_{i+1}.
- **Q.2** [checked]. Jensen's □ in L⁻ at every ordinal index, and README Lemma 3.4's cardinals. For V*_η: a forcing
  that adds no sequences of length ≤ η collapses no cardinal ≤ η, and ω_m, ω_{m+1} < η for m < δ.

### 3.2 O3 (Q.3–Q.9)

- **Q.3** [checked].
  - At b ∈ D_bad, L ≤ b is 1 or a successor and b is a limit, so L* < b. Also κ̂_{L*}(ξ) = ht_{L*}(ξ) < ht_{L*}(v)
    reads ξ.
  - The decoder extends to the 6-code, so P.7 (a) and S4 carry over (§1.4).
- **Q.4–Q.5** [checked].
  - The case list for first coordinates partitions all (c, ζ) by (lev(c, v), b(ζ)).
  - Inversion: virtual slots and Zc slots by heights in pred_{m−1}(v); X-endpoints by pred_m(v); routes by heights;
    standard steps by π_b⁻¹, then (e^b_v)⁻¹, then ht_b.
  - The counts hold:
    - ≤ ℵ_{j_0}·ℵ_{m−1} Z-type addresses of each kind;
    - ground sets of size ℵ_m;
    - ω_m·ℵ_m^{ℵ_{m−1}} = ℵ_m fold values;
    - ≤ ℵ_m contents for P^X_v(t) and for P^X_v(s, t).

    The ground codings are legitimate, because V*_η adds no ≤ η-sequences.
- **Q.6** [checked].
  - The node read at a point of A in a block ≥ m + 1 is common.
  - The self point and [w_ν, w_{ν+1}) are killed by (IK^κ) (τ).
  - (W1′) gives equal level classes.
  - P.4 applies off D_bad.
  - At a D_bad stop both tags are 0 and both next blocks ⊥, and the X-entries must agree. So the cases are:
    - both levels ≤ m − 1: a common virtual slot (ht_{m−1}(ξ) is intrinsic);
    - both levels = m: a common endpoint κ̂_m(ξ) ∈ A;
    - mixed {m, i}: R^{nd}_{pos}.
  - (b)–(c) are P.12's ultrametric argument. The count is ≤ ℵ_{j_0}·2·ℵ_{m−1}.
  - **N5.** A route can start at a D_bad block. A standard step from a block ≥ m + 1 can land at a position of
    d ∈ D_bad whose node has level ≤ m, and then t = 0, nb = ⊥ at once. Q.4's stop rule covers this case: every copy
    position of d that reads ξ is κ̂_d(ξ), by [F] 4.1 (ii). So does Q.6 (a)'s stop analysis. But the definition of
    R^{nd}_{pos} says "reaches, by a route". *Fix: say "by standard steps and route steps (a route of length 0
    included)".* Nothing changes.
- **Q.7** [checked].
  - c < w_ν by τ′.
  - If one level is ≥ m + 1, both are, and ψ(c) ∈ A.
  - If both levels are ≤ m, the t-entries agree, and the three t-cases give a common endpoint, a common Zc slot, or
    R^{fc}. A mixed pair of levels both ≤ m − 1 gets the same Zc slot, which is correct.
  - The case letters are functions of (lev, b), which agree off the residues.
- **Q.8** [checked].
  - Equal folds give Z(x) = Z(α).
  - P.7 (b) puts the E-pull-backs into J ⊆ D_{π_m(x)} ∩ D_{π_m(α)}, so the types agree and nothing is dead.
  - Each of the three value cases reads one common address pair. By Q.5 (a) for each side, that pair names the same
    point (c, ζ).
- **Q.9** [checked].
  - (a), (b) and (d) follow.
  - **N6.** (c) correctly leaves (Clean^{fc}) and (Clean^{nd}) as hypotheses. At cf δ > ω these two residues are the
    Opponent's only remaining room in §Q (both sit at lev(w_ν, x_ν) = m). They are [G] §11's subject, which I did not
    touch.

## 4. Where the Opponent stands after phase 13

- At cf δ = ω and δ > ω, the reviewed texts leave the Opponent no escape:
  - no faulty move (S4);
  - the diagonal system and choice go through (S3, given S2);
  - S2 holds.

  This is modulo [PT] Theorem P.9's inputs (i)–(iv) outside these texts (round 19). They include:
  - (W1)–(W2), 3E.8G (a), 3E.11B, 3F.2 and 8.26D / (In3);
  - (M1)–(M4) / (X5) and [OPP7] 7.2;
  - [FR] §5's fusion at ℵ_δ, LIT-ρ for ρ̄ at ordinal levels, LIT-LHR, SCP_δ and (A_J) for H^{(J,δ)};
  - GCH in V*_η, 8.25G and [EH] 2F.
- At cf δ > ω, the Opponent's room *within §Q* is (Clean^{fc}) and (Clean^{nd}) at arms with lev(w_ν, x_ν) = m, where
  [PT] P.13 (d) records a witness-clause obstacle. Two further items remain outside §Q:
  - Q.9 (c) leaves [G] 10.3 (c) to be re-read with fold^X and P^X;
  - P.14 has its own inputs.

  This is [G] §11's territory.

## R. Referee record

**Round 19.** Blind referee (Claude Opus 5.5; read-only, no web), on OPP13 as drafted at about 20:31 CET; report
received at about 20:45. **Nothing WRONG, no GAP.**
- CORRECT: Lemma 13.1 and its point that overlaps are irrelevant; the legality of 𝒲_b (§1.2); §2 (10.2B–10.5, N3,
  N4); §3.1 (Q.1–Q.2); §3.2 (Q.3–Q.9, N5, N6). The PROVED labels on Lemmas 13.1 and 13.2 are supported.
- Fixes, all applied:
  - §1.3 N1 (CORRECT WITH FIX): the parity is right, but the self-point source π_i(0) is [COF] 5.2's convention.
    [PT] §1 / P.3 give π_b(ρ̄(v, v)) with ρ̄(v, v) ≥ 1. N1 now states only the parity and asks [PT] to fix one
    convention.
  - Lemma 13.2 (CORRECT WITH FIX): README gives the explicit ψ only as an example. A scope note now says that ψ must
    be fixed to it (it is ρ-definable, so legality is unchanged).
  - §1.4's answer (CORRECT WITH FIX): the modulo list now has ρ ≤ ρ̄ (README 8.7), (β1) and the choice of ψ.
  - §4 was too strong: "no escape" is now modulo P.9's inputs (i)–(iv), and at cf δ > ω "exactly" now reads "within
    §Q", with Q.9 (c)'s re-reading of 10.3 (c) and P.14's inputs noted.
  - Nits: π-ranges "need not be" disjoint ([COF] fixes arbitrary π_i; the successor identity is [PT] §1's
    convention); the description of [OPP12] §3; (I1)'s successor part.

**Final verdict.** S4 ([G] 10.6A, 10.6B) HOLDS, with wording fixes N1 and N2 and the choice-of-ψ note: the Opponent
cannot make a Row move faulty at non-fixed η with cf δ = ω and δ > ω. S3 ([G] 10.2B–10.5) HOLDS modulo S2, with
optional wording fixes N3 and N4. [PT] §Q: S2 (Q.1–Q.2) HOLDS, and O3 (Q.3–Q.9) HOLDS, with wording fix N5.
