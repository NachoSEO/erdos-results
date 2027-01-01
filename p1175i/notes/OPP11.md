# OPP11: adversary of REPLY §3G (fixed points of cofinality ω)

*Phase 11, 1 Jan 2027, from about 19:30 CET. Opponent's adversary. Target: REPLY.md §3G (l. 2984–3330),
refereed once (referee H, no failing step). Sources re-read: REPLY 3E.8G, 3E.11, 3F.1–3F.3, §3G in full; [FR2] =
../../p1175h/notes/FREE2.md §D (D.0–D.5), §F (X.0–X.1), §G (G.1); [COF] = ../../p1175h/notes/COF.md 12.7–12.10, 13.6–13.8, 13.16 (N5);
[TOWER] = ../../p1175h/notes/TOWER.md §§9–12 (grep for every use of st and of the design), §12.0; README (../../p1175h/README.md)
§2.2, Cor 6.5, Thm 7.11, Cor 7.16, Prop 8.8, Cor 8.9, Remark 8.10; [G] = GUESS.md 8.24A–G; [OPP8] 8.1;
[OPP10] Lemma 10.2A. Indexing is [COF]'s throughout (|P_j| = ℵ_{j+1}; GUESS's P_{j+1} is COF's P_j).*

## 0. Verdict

**§3G HOLDS WITH FIXES (wording only).** I found no failing step. All four fixes are wording or explicitness
fixes; none changes a label.

| Item | Verdict |
|---|---|
| (W1)–(W3), Prop 3G.1 (a)–(c) | HOLDS |
| Def 3G.2, Lemma 3G.3 (a)–(e) | HOLDS WITH FIX (F1: 12.9's allocation in (b)) |
| Def 3G.3′, Theorem 3G.4 | HOLDS; τ′ is redundant (Remark 11.5, optional economy) |
| Cor 3G.5 (a)–(c) | HOLDS WITH FIX (F2: state the new address pair in 8.24F–G; F4: cite the τ-profile) |
| 3G.6 table | HOLDS as labelled; F3 (existence recipe for I in designs (ii), (iii)) |
| Label layer and 𝔖^{0,T} at fixed points under raised starts | INTACT (Lemma 11.2) |
| I-tag against 8.24B/E/G and [OPP8] 8.1 | FITS (Lemma 11.4, Remark 11.5) |

New items below:
- Lemma 11.1: where the restricted π_b send their codes;
- Lemma 11.2: the capture side and the model do not see the raised starts;
- Lemma 11.3: [OPP10] 10.2A at cf-ω fixed points;
- Lemma 11.4: the I-tag inside 8.24F–G;
- Remark 11.5: τ′ is not needed at all (strengthened in round 17).

Each is PROVED and was sent to the blind referee (§R).

## 1. Prop 3G.1 and the walk facts

- *(W1).* C_α ∩ w_ν = C_{w_ν} and ξ < w_ν give min(C_α ∖ ξ) = min(C_{w_ν} ∖ ξ) < w_ν. So every term of the walk
  formula agrees, and ρ, ρ̄ agree.
  - The two LIT-ρ inequalities for ξ < w_ν < x are:
    - (b): ρ(ξ, x) ≤ max(ρ(ξ, w_ν), ρ(w_ν, x));
    - (c): ρ(ξ, w_ν) ≤ max(ρ(ξ, x), ρ(w_ν, x)).
  - With ρ(w_ν, x) < ω_m, they give equality as soon as one side is ≥ ω_m. HOLDS.
- *(W2)* and *(W3).* These are the first walk term (otp(C_α ∩ ξ) ≥ ν) and LIT-ρ (b). HOLDS.
- *(a).* ν ≤ ρ(w_ν, α) < ω_{m+1} and ρ(w_ν, x) < ω_m. So w_ν ∈ X_{m+1}(α) ∖ X_{m+1}(x), at position ζ_0 of α's
  window. HOLDS.
- *(b).* S = X_{m+1}(α) ∩ x is an initial segment of X_{m+1}(α) and contains T = X_{m+1}(x). So S's enumeration is
  pointwise ≤ T's, and S ∩ w_ν = T ∩ w_ν. HOLDS.
- *(c).* A limit block k with st(k) = s_n reads every successor level in (s_n, k). For k ≥ s_n + ω_1 there are
  uncountably many. So an injective level tag is not ω-valued there. HOLDS as stated.
  - The claim concerns 3E.8A's tag only. It does not claim that every ω-valued tag fails, and 3G.2's I-tag is in
    fact a non-injective, ω-valued replacement.

## 2. Def 3G.2 and Lemma 3G.3

**Lemma 11.1 (targets of the restricted π_b) [PROVED from [COF] 12.9 and 13.8(c)'s copy clause].** In [COF] 12.9
and 13.8(c), a code in [ω_j, ω_{j+1}) is sent to a block P_{j′} with j′ ≥ j:
- j′ = j for successors and for fixed points;
- j′ = max(j, t(k)) for a non-fixed limit k.

Hence, for every block b, the restriction π_b↾[ω_{st^I(b)}, ω_b) maps into blocks P_{j′} with st^I(b) ≤ j′ < b. In
particular, if m ∈ I and b ≥ m + 2, every π_b-target lies in a block in [m + 1, b).

*Proof.*
- *Successor b = c + 1.* The codes are [ω_c, ω_{c+1}), sent to P_c.
- *Non-fixed limit k.* The codes [ω_{st(k)}, ω_{t(k)+1}) go to P_{t(k)}, and for t(k) < j < k the codes [ω_j, ω_{j+1})
  go to P_j (12.9's demand list). So a code in [ω_j, ω_{j+1}) with j ≤ t(k) goes to P_{t(k)}, with t(k) ≥ j; for
  j > t(k) it goes to P_j.
- *Fixed point x.* 13.8(c) sends [ω_{st(x)}, ω_{st(x)+1}) to P_{st(x)} and [ω_j, ω_{j+1}) to P_j for st(x) < j < x.
- In every case j′ < b, by 12.9. A code ≥ ω_{st^I(b)} lies in some [ω_j, ω_{j+1}) with j ≥ st^I(b), so j′ ≥ st^I(b).
- For b ≥ m + 2, st^I(b) ≥ m + 1. Successors c + 1 ≥ m + 2 have c ≥ m + 1, and limits k > m + 1 have
  μ_I(k) ≥ m + 1. ∎

**F1 (wording, 3G.3 (b)).** The parenthetical "(codes in [ω_j, ω_{j+1}) go to P_j)" is not 12.9's allocation for
non-fixed limits with j < t(k); those codes go to P_{t(k)}. Replace it by "a code in [ω_j, ω_{j+1}) goes to P_{j′} with
j′ ≥ j (Lemma 11.1)". The conclusion of (b) is unchanged.

Verdicts on the rest of 3G.3:
- *(a).* All of the following hold, so (a) HOLDS:
  - s_0 ≤ st^I(k) < k, because I ∩ k is finite;
  - (D1) holds, because the domains only shrink;
  - (D2) holds, because {b : st^I(b) < l} ⊆ {b : st(b) < l};
  - every node still has a reading block (its level's successor block), and 13.7 needs no more;
  - D.1's (A″) holds for any st(b) < b. H″_b = {lev* ≤ b} is design-free, and ht_b ≤ ht_{st^I(b)} ⊕ h′ with
    ω_{st^I(b)+1} ≤ ω_b.
- *(b).* HOLDS, with F1.
- *(c).*
  - The decoder p is well defined by recursion on ω, since ⟨a, e, t⟩ ≥ a and p(0) = 0, and p∘Φ^W is 13.7's row for
    (st^I, π↾) with D.1's colourings.
  - The ℵ_m bound (corrected in round 17):
    - Below the heights, P_{m+1} has ≤ ℵ_m exceptional positions ([FR2] D.2 (c), plus the ξ with ρ̄(ξ, x) ≤
      ρ̄(x, α)). Every other position reduces coherently to P_m.
    - Above the heights, d^{m+1} separates (lev* = m + 1 ≤ m + 1).
    - P_m costs h′ < ω_{m+1} (|X_m(v)| ≤ ℵ_m) plus S_{xα}. 8.24B (i)'s parity part already gives
      S_{xα} ⊆ β′ < ω_{m+1}.
    - Mis^I(m + 1) = {m + 1}, so [COF] 12.3's closure gives ≤ ℵ_m.
  - (c) HOLDS. Its label "modulo (M1), (M3)" is safe. (M1) is needed only for 8.24B (iii)'s sharper count.
- *(d).* The E-datum E^b_v(ζ) sits on every position of P_m and P_{m−1}, so 8.24B (i), (ii) hold there below the
  heights too. The gap m_{n+1} ≥ m_n + 3 keeps F^{m−1}, σ^{m+1}, F^{m+1} and σ^{m+2} at 0 around a star level m.
  HOLDS.
- *(e).* agree(Φ^W) ⊆ agree(p∘Φ^W) ⊆ W(u, r̄), by README Prop 8.8 for the design (st^I, π↾). The first component
  gives J ⊆ W*. The I-tag, K and τ′ components only shrink J, so targeted pairs stay dangerous (|J| < η) and no move
  is faulty. HOLDS.

## 3. Theorem 3G.4

I re-derived every step:
- *Blocks b ≥ m + 2.* st^I(b) ≥ m + 1 = lev(x, α). So [COF] 12.8 gives X_b(x) = X_b(α) ∩ x with ρ̄ coherent, hence
  common reads and codes below h′_x(b) ≤ h′_α(b). Between the heights parity separates, and above both d^b separates.
  The target is common, and by Lemma 11.1 it lies in a block in [m + 1, b).
- *P_{m+1}.*
  - ζ < ζ_0: common read ξ < w_ν of level m + 1, coherent by (W1), with target in P_m.
  - ζ_0 ≤ ζ < h′_x: α's read lies in [w_ν, x) (3G.1 (b)), so the top rule separates the τ-components.
  - Otherwise parity or d^{m+1} separates (H″_{m+1} ∋ {x, α}).
  - So A^W ∩ P_{m+1} ⊆ ζ_0.
- *Chains.* Each point of A^W in a block ≥ m + 1 is below both heights. Its step goes to a common point of A^W in a
  strictly earlier block ≥ m + 1, or in P_m after P_{m+1}. The chain is finite, common to x and α, and ends in P_m.
- *First coordinates.* By (W1), c < w_ν has level ≥ m + 1 for x iff it does for α. The split by (n, ε) matches the
  split by level, because n < k or (n, ε) = (k, 0) iff i ≤ m.
  - Level ≥ m + 1: 3E.8G (a)'s ρ-form gives ψ_x(c) = ψ_α(c).
  - Level ≤ m: c ∈ pred_{m_n+ε}(x) ∩ pred_{m_n+ε}(α), and ht_{m_n+ε} is injective there ([F] 4.1 (ii)). So K(c) is a
    common endpoint, with m_n + ε ∈ {m} ∪ [0, m − 2].
  - c ∈ [w_ν, x) is killed by τ′. By Remark 11.5, the I-tag and K already kill it without τ′.
- *Lemma 11.1's role.* The Clean^W argument does not need 11.1: a common target in P_{≤m} would simply be an endpoint
  in A^W. 11.1 is used only for the endpoint description in 11.4 (b) (referee, round 17).
- *One forbidden value per entry.* The stages of all levels form one sequence ⟨w_ν⟩, so each α-read lies in at most
  one interval [w_ν, w_{ν+1}). Each c determines its ν in the same way.

Theorem 3G.4 HOLDS. As an adversary I tried the following attacks; each fails:
- a stop above a height in P_{m+1} (d^{m+1} colours H″_{m+1}, misaligned edges included, [FR2] D.1);
- a π_b-target below P_{m+1} (excluded by Lemma 11.1);
- a level-≤ m node in a block ≥ m + 2 (windows start at ω_{st^I(b)} ≥ ω_{m+1});
- a first coordinate whose two levels lie on different sides of m (excluded by (W1) and the (n, ε)-split);
- a K-endpoint in P_{m−1}, where the Z/E type depends on the height. It would need m_n + ε = m − 1, which the gap
  ≥ 3 excludes.

**Remark 11.5 (τ′ is not needed) [PROVED from (W2), LIT-ρ, the ρ-form of Δ′ (README §2.2's ψ, Lemma 8.5 (a)),
[F] 4.1 (ii) and 3G.4's block-(m + 1) step; strengthened in round 17 by the referee, re-checked by me].** Let
c ∈ [w_ν, x) and r = ρ(x, α) < ω_{m+1}. Then c ∉ J¹(J^W_{xα}) or c falls under 3G.4's ψ-case, without τ′. So 3G.4
holds with τ′ :≡ 0 at cf-ω fixed points. This parallels [OPP8] 8.1 (b), and it is an economy, not a fix.

*Proof.* There are three cases.
- *Case 1: ρ(c, x) ≥ ω_{m+1} > r.*
  - Then ρ(c, α) = ρ(c, x) (LIT-ρ (b), (c)).
  - c ∉ Δ′_x = {c < x : ρ(c, x) ≤ ρ(x, α)}, the ρ-form of Δ′ (README §2.2's explicit ψ; Lemma 8.5 (a) is its ℵ_ω
    instance; round 18). So ψ_x(c) = ψ_α(c).
  - The case split gives level ≥ m + 2 for both, and 3G.4's ψ-case applies unchanged.
- *Case 2: ρ(c, x) < ω_{m+1} and lev(c, x) ≤ m.* lev(c, α) = m + 1 by (W2), so α's I-tag is (k, 1). x's I-tag is not
  (k, 1). So F^W_x(c) ≠ F^W_α(c), and c ∉ J¹.
- *Case 3: lev(c, x) = lev(c, α) = m + 1.*
  - Both tags are (k, 1), so K_x(c) = K_α(c) = ht_{m+1}(c), a common coordinate of P_{m+1}.
  - pred_{m+1}(c) = pred_{m+1}(x) ∩ c ([F] 4.1 (ii)), and this set contains X_{m+1}(x) ∩ w_ν. Hence
    ht_{m+1}(c) ≥ ζ_0.
  - 3G.4's block-(m + 1) step gives A^W ∩ P_{m+1} ⊆ ζ_0. That step uses only τ, parity and d^{m+1}, not τ′, so the
    argument is not circular.
  - So the fourth components of F^W differ, and c ∉ J¹. ∎

It does not matter that ht_{m+1}(c) is not where c is read, because every position ≥ ζ_0 of P_{m+1} is killed. (My
first draft said the opposite. That was wrong; round 17.)

## 4. Raised starts against the label layer and the 𝔖^{0,T} results

**Lemma 11.2 (the capture side and the model do not see st^I) [PROVED from [TOWER] 12.0, 12.1–12.2, [COF] 13.16
(N5), [FR2] D.1–D.4].**
- (a) 𝔻4, W_η, the graph H = H^{(J,η)}, R^η and the SCP proofs do not depend on which window design Row's rows use.
  The design enters the model side only as a parameter st in M_0 for (N5) and in Raise's positions ([TOWER] 12.0).
  Their conclusions (SCP (a)–(e), χ(H) > η) do not mention it.
- (b) st^I has the counting property and Raise positions whenever st does:
  - N^I(j) := |{x ∈ F : st^I(x) ≤ j < x}| ≤ N(j), since st^I ≥ st;
  - {x : st^I(x) = a} ⊆ {x : st(x) ≤ a < x}, which has size ≤ |a| + ℵ0, so the injections e_a of [TOWER] 12.2 exist.
  So (N5) and 13.11 could also be run with st^I.
- (c) Hence:
  - README Cor 6.5 (the label layer) and Cor 7.16 ([FR2] D.4–D.5 with the original rows) are untouched;
  - [FR2] D.1–D.4 re-hold for the st^I rows, since Mis^I(l) ⊆ Mis(l), D.2 is design-free, and D.3's count only
    drops;
  - [TOWER] 14.2 / README 8.8 hold for (st^I, π↾), since the covering is defined from the design alone;
  - [FR2] X.1 (a), (b), (d) and (f) contain no design. X.1 (c) and (e) concern D.4's original rows, which st^I
    does not change (round 17).

*Proof.*
- (a) There are two cases.
  - Cases (ii) and (iii) with case (ii)'s design: [TOWER] 12.0 lists every use of the design in Theorem 10.7 /
    13.16–13.17: (N5), Raise, the rows, and (A′). The first two need only the counting property, and nothing else in
    the χ(H)-part mentions the design.
  - Case (i) and case (iii) with case (i)'s design: see [COF] 13.4's replacement list and [TOWER] 10.3–10.4. There
    12.7's design enters only through 13.2 and 12.10, the rows side. The s_n are model-side layers, and st^I does not
    change them (round 17). H^{(J,η)} is defined
  from J and the walks. [FR2] D.1 proves (A″) for every st(b) < b. The τ- and I-data are chosen in W_η. I is
  definable from J and the design's cofinal sequence, and it is put into x and M′_0 (3G.2).
- (b) and (c) are immediate from the inclusions stated. ∎

So the brief's worry does not materialise. Raising starts is a change of Row's strategy, not of the model, and the
only place where the two meet is (M4)-canonicity, which 3G.5 (a) already covers (I ∈ M′_0).

## 5. Cor 3G.5 and the I-tag in 8.24B/E/G

**Lemma 11.4 (the I-tag in 8.24F–G) [PROVED from 3G.3′, 3G.3 (d), [G] 8.24F–G, GCH].** Fix m = m_k ∈ I and v. In
8.24F, replace the address pair of (c, ξ) ∈ D_v by (addr_v(c), addr_v(ξ)), with 3G.3′'s addresses. Then:
- (a) The address pair determines (c, ξ), given v. The first-coordinate address (n, ε, K, q) determines c as the
  unique c ∈ pred_{m_n+ε}(v) with ht_{m_n+ε}(c) = q; (ψ, a) determines c through ψ_v⁻¹; the two tags are distinct.
- (b) Endpoint types.
  - A node chain from a block ≥ m + 1 ends in P_m, where it is E-type or dead, or stops above a height (dead).
  - A K-endpoint lies in P_m if (n, ε) = (k, 0), where it is E-type iff b_m(q) ∈ D_{π_m(v)} and dead otherwise.
    Otherwise it lies in P_{≤m−2} ⊆ Z(v).
  - ψ-endpoints are of any type, as at ℵ_ω.
  - What 8.24G uses: if q ∈ A^W, then q is Z-type or E-type with pull-back in J_{β′θ′} (3G.3 (d)), never dead
    (wording fixed in round 17).
- (c) Counts.
  - v has ≤ ℵ_{m−1} Z-type addresses: |Z(v)| ≤ ℵ_{m−1}, finite lengths, and tags in {K, ψ} × ω × 2.
  - Over all v they range over a set of size ℵ_m (endpoints in P_pre ∪ P_{≤m−1}).
  - So fold_m(v) has ≤ ω_m · ℵ_m^{ℵ_{m−1}} · ω_1^{ℵ_{m−1}} = ℵ_m values, since ℵ_m is a successor, hence regular
    and > ℵ_{m−1}.
  - Each pull-back t has countably many E-type addresses, so P_v(t) has ℵ_{m−1} slots and ≤ ℵ_m values.
- (d) 8.24G's proof runs with Clean^W. Its first bullet becomes: "c ∈ J¹, so addr_x(c) = addr_α(c) by Clean^W; the
  first or the fourth component of F^W puts the address's coordinate (ψ(c) or K(c)) into A^W". The rest is verbatim.
  Equal folds give h′_x(m − 1) = h′_α(m − 1), so Z(x) = Z(α).

*Proof.*
- (a) K_v is injective on pred_{m_n+ε}(v): for c < c′ in that set, pred(c) = pred(v) ∩ c ⊊ pred(c′).
- (b) The first part is 3G.3 (b) / Lemma 11.1. For K-endpoints with n < k, m_n + ε ≤ m_{k−1} + 1 ≤ m − 2. A point of
  A^W ∩ P_m has b_m(q) ∈ J_{β′θ′} ⊆ D_{β′} ∩ D_{θ′} (3G.3 (d)). A point of A^W ∩ P_{m−1} above the common height has
  (0, q) ∈ J. Everything else is in Z.
- (c) The bound is cardinal arithmetic under GCH.
- (d) The slot (addr_x(c), addr_x(ξ)) = (addr_α(c), addr_α(ξ)) holds u_x(c, ξ) for x and u_α(c, ξ) for α. The case
  analysis (Z, Z), (Z, E), (E, Z), (E, E) is 8.24G's. ∎

**F2 (explicitness, 3G.5 (a)).** State Lemma 11.4 (a) and (d) in 3G.5 (a). "Replace addr by 3G.3′" leaves the
reader to change 8.24F's "addr_v(ψ_v(c))" into "addr_v(c)" and 8.24G's first bullet. For level ≤ m, ψ_x(c) = ψ_α(c)
may fail, and the proof does not need it.

**[OPP8] 8.1 against 3G.4.** 8.1 (d), (e) reduce the ℵ_ω kill to ≤ ℵ_m block-(m + 2) positions, with one forbidden
value per position, disjoint over stages. 3G.4's analogue fits the same counts:
- it kills the positions [ζ_0, min h′) of P_{m+1}. No size bound is needed there, since each position has one
  forbidden value;
- it kills τ′ on [w_ν, x), which Remark 11.5 shows is redundant;
- each kill has one forbidden value, with stage-disjointness from the single sequence ⟨w_ν⟩.

8.1's K_{xα} (κ̂-coordinates of critical points) has no counterpart, because 3G.4 has no critical points outside the
tail. The I-tag's values (n, ε) ∈ ω × 2 and K's coordinate in P_{m_n+ε} stay inside the 5-code. So the rows stay
ω-valued and independent of m, as 8.24B (iii) and Cor 8.9 need.

**Lemma 11.3 ([OPP10] 10.2A at cf-ω fixed points) [PROVED, 10.2A's proof verbatim].** Let η ∈ F with cf η = ω, as
in D.0. Let R^{η,τ} have entries (⟨π_m(v)⟩_{m∈J*}, τ′_v, τ_v). Here τ′_v: v → ω and τ_v: ⋃_{b∈B} {b} × ω_{b+1} → ω
(positions not read are padded with 0). Let T be the poset of the (τ′, τ)-parts. Then:
- e(s) = (s_π, s_τ) is a dense embedding of R^{η,τ} into R^η × T;
- T is < λ-closed;
- |T| = λ.

So P^η × R^{η,τ} has [FR2] X.1 (a)'s profile: it is (η+1)-strategically closed, of dense size λ.

*Proof.* 10.2A used only three facts: domains in [λ]^{≤η}, entries from a set of size 2^η = λ (GCH), and padding by
0. The τ-index set has size |B|·η = η.

The profile step also uses [FR2] X.1 (a)'s proof (round 17): P^η adds no η-sequences, and the product strategy plays
unions on the R- and T-coordinates. ∎

**F4 (citation, 3G.5 (c) / 3G.6 "R^{η,τ} legality").** "𝔻4^R with the τ-entries" needs X.1 (a)'s profile for
P^η × R^{η,τ}. Lemma 11.3 supplies it. Closing (A) at fixed points ([OPP10] Prop 10.2's route) I did not re-check. Its
inputs are:
- README Thm 7.11, which holds at any cofinality;
- Lemma 7.5;
- S's λ-strategic closure.

All three look η-uniform [HOPE].

## 6. The 3G.6 table

- *(St).* C_{α_0} ∩ y*_m ⊆ {y*_n : n < m} ∪ {y_λ : λ < m} has order type ≤ m·2. Also m·2 < ω_m, since m ∈ J* is not a
  fixed point. (b) and (c) follow by LIT-ρ (b) through α_0 < w_0 ≤ w_ν, with 0-links. "PROVED modulo zero links at
  limit levels" is the right label.
- *(In1).* m − 1 ∈ J* makes m − 1 a successor, so Lemma 8.8 applies there. HOLDS.
- *R^{η,τ} legality.* HOLDS, with F4.
- *3E.8G (a).* Verbatim: its walk argument is ordinal-level. HOLDS.
- *(R0), 3E.10C: not needed.* Correct. Arms have level ≥ m_0 + 1 ≥ 4.
- *SKETCH rows ((M1)–(M4) at ℵ_m for m ≥ ω; 8.24C / 8.25A–B via [FR2] D.4).* I did not check them, and the
  labels are honest.
- **F3 (wording, Def 3G.2).** Give a recipe for designs (ii) and (iii) too:
  - m_0 = the least m ≥ max(3, j_0 + 2) with m, m − 1 ∈ J*;
  - m_{n+1} = the least m ≥ max(m_n + 3, e_{n+1}) with m, m − 1 ∈ J*.

  Here (e_n) is 13.8(c)'s cofinal sequence. This makes "definable from J and the design" literal. In design (i),
  m_n = s_n + 3 works for every n (m_0 = s_0 + 3 = j_0 + 2), because s_{n+1} = ω_{s_n+1}. (Round 17: the shortcut
  e_{n+1} + 3 is dropped, since 13.8(c) does not make e_{n+1} ≥ m_n.)

## §R Referee record

**Round 17** (blind referee a4b8d7fb9582b0387, Claude Opus 5.5, read-only, no web, no code; 1 Jan 2027, about
19:52–20:02 CET). Sources: REPLY §3G, COF 12.7–12.10 and 13.6–13.8, FREE2 D.0–D.5 and X.0–X.1, TOWER 12.0–12.2,
README §2.2, 8.5 (a), 8.8, 8.9, GUESS 8.24A–G, OPP10 10.2A, REPLY 3E.8G. **Nothing FAILS.**

- Lemma 11.1: HOLDS. Its role in 3G.4 is only the endpoint description (noted in §3).
- Lemma 11.2: HOLDS WITH FIX. Citations for case (i) (COF 13.4, TOWER 10.3–10.4) and the X.1 wording were added.
- Lemma 11.3: HOLDS. The nit (cite X.1 (a)'s proof) was applied.
- Lemma 11.4: HOLDS WITH FIX. (b) now lists the dead endpoints; the part 8.24G uses was already correct.
- Remark 11.5: HOLDS WITH FIX.
  - The ρ-form of Δ′ is now cited.
  - The last paragraph of my draft ("the K-trick does not replace τ′") was false. The referee's Case 3 shows
    ht_{m+1}(c) ≥ ζ_0, so K kills c. I re-checked it, and the remark now says that τ′ is not needed at all.
- §0 and F1–F4 are accurate descriptions of REPLY §3G. F3 was corrected: the shortcut e_{n+1} + 3 was dropped and
  m_0 is stated.
- The nit in §2 (c) was applied: P_m's window height is < ω_{m+1}, and P_{m+1} has ≤ ℵ_m exceptional positions
  (D.2 (c)). The ℵ_m conclusion is unchanged.
- Labels: none too strong after the fixes.

**Final verdict on REPLY §3G: HOLDS WITH FIXES (F1–F4, wording), plus the optional economy τ′ :≡ 0 (Remark 11.5).**
All fixes applied here by about 20:00 CET.
