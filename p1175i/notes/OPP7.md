# OPP7: phase 7, adversary of GUESS §8.24 (8.24B, 8.24E, 8.24G, 8.24H) (1 Jan 2027, from 17:55 CET)

*Brief (coordinator, about 17:55).* Be the adversary of GUESS Lemmas 8.24B, 8.24E and 8.24G and of Theorem 8.24H's
assembly. Look for a reply rule, a block, a copy chain or a label count that escapes. Check that the value counts stay
at ℵ_m, and that nothing beyond (Clean_m) and the listed inputs is used. Give a verdict per item.

*Sources.*
- [G] = GUESS.md §8.24 (lines 2608–2869), Lemma 8.1 (line 456), Definition 8.21A.
- [F] = ../../p1175f/README.md Theorem 4.2 (the three ranges, d^j).
- [EH] = EHFULL.md (ψ_v, about line 313).
- [R] = REPLY.md 3E.4 (level tags), 3E.5 (a), (b).
- [O6] = OPP6.md (6.10, 6.11).

Web fetches: 0 of 5. No code was run.

*Labels.* PROVED means a complete argument, self-checked, and refereed (§R). Other labels are SKETCH and HOPE.

## 0. Verdicts

| Item | Verdict |
|---|---|
| 8.24B (E-parts pull back into J) | HOLDS |
| 8.24E (coherent agreement is E-agreement) | HOLDS |
| 8.24G (pull-back) | HOLDS |
| 8.24H (assembly) | HOLDS as a conditional, WITH two small FIXES (7.1) |
| (Clean_m) as stated | stronger than needed: Row-side tags and pairings remove most of it (7.3, 7.4, 7.6 PROVED; 7.5 SKETCH) |

**No escape found.** I tried the following, and each one is absorbed:
- replies: every u, by fold plus address slots;
- blocks: every block, in every range;
- copy chains: coherent and incoherent;
- labels: the level-disjoint code, the fold domains, and the pattern counts.

The only parts of a window that 8.24G does not control are the ones Clean assumes away. 8.24's "contained in" is
accurate.

## 1. The checks

**8.24B.**
- (i)
  - For ζ < β′, b[β′] = β′ × ω_m ⊆ D_β ∩ D_θ, because β′ ∈ C_m. So both components are even.
  - For β′ ≤ ζ < θ′, b(ζ) ∈ b[θ′] ∖ b[β′], so one component is odd and the other even.
  - For ζ ≥ θ′, both are odd, and c^m_ζ is proper on {β, θ} ⊆ ζ + 1.
  - The heights play no role beyond "upper range".
- (ii) σ^m is paired with F^{m−1} (8.24A). This is OPP6 Remark 6.9's fix, built in. β′ ≥ 1 because C_m ⊆ [1, ω_{m+1}).
- (iii) S_{xα} ⊆ b⁻¹[J], which has size < ℵ_m by (M1). Lemma 8.1 (b) then applies.
- Block 1 is never modified (Lemma 8.1 takes I ⊆ ω ∖ {0}), and T^M requires m ≥ 2. This matches OPP6 6.10: star
  level 1 would be lost to the π-reading reply u_v(0, ζ) = z^{(1)}(0, ζ) on P_1 ⊆ A.

**8.24E.**
- Each copy step goes down exactly one block, since R_j copies R_{j−1}. So a chain from block j passes through
  j − 1, …, and stops either above the height in some block ≥ m + 1 or at P_m. Addresses are therefore (endpoint,
  start block).
- If the stop is in block j ≥ m + 2 above both heights, then x, α ∈ L^{j−1}_q, and the pair is an H_{j−1}-edge,
  since ρ(x, α) < ω_{m+1} ≤ ω_{j−1} and {x, α} ∈ H. [F] 4.2's first range and Lemma 8.1's "2·⟨d, E⟩" then give
  disagreement.
- A coherent chain has the same stop for both vertices. So a stop in P_{m+1} is above both m-heights. Points
  between the heights, in any block, are separated by parity.
- 8.24G uses only "ζ ∈ A ⇒ q ∈ A". The "if" direction is never used, which matters for 7.3–7.4.

**8.24G.**
- ψ_v(c) = ⟨ρ(c, v), otp{c′ < c : ρ(c′, v) = ρ(c, v)}⟩ ([EH]) is injective. Addresses determine points per vertex,
  since every κ^j_v is injective.
- Under Clean:
  - ξ′ = ψ(c) ∈ A, and A ∩ Inc* = ∅. So ξ′ and ξ are coherent, or lie in P_{≤m}. Their addresses are therefore
    common to x and α, and (c, ξ) has one slot for both.
  - E-pull-backs t = b(q) or (0, q) do not depend on v. Dead endpoints never lie in A: in blocks ≥ m + 2 by d^j, and
    in P_{m+1} because q ∈ A forces q < β′ (8.24B (i)).
- The same address can name different coordinates of x and α. Then the fold only equates u at the two different
  coordinates, which is harmless, because 8.24G reads only slots of points in J_{xα}, and those are coherent.
- The fold compares partial functions. So equal folds force equal slot domains. This is a constraint on the
  labelling, and 8.9 (c) / 8.24C supply stars for every labelling with ℵ_m values, so it is not an obstruction.
- Counts.
  - Z-type addresses per vertex: |Z(v)| · ℵ0 ≤ ℵ_{m−1}. Their universe, over all v, has size ℵ_m.
  - fold_m has ℵ_m · ℵ_m^{ℵ_{m−1}} = ℵ_m values.
  - P_v(t) has ≤ ℵ_{m−1} slots: (Z-type) × (countably many E-addresses with pull-back t, at most two endpoints q
    per t). With replies in ω1 (GCH), that is ℵ_m values.
  - P_v(s, t) has ℵ0 slots, so ℵ1 values.
  - Labels have ℵ_m values per level, in [ω_{m−1}, ω_m), and n_0(ℓ(v)) = m(v).
  - Tasks number ℵ_{m+1} per m, with V^m(β, p) ⊆ ω_m. That is exactly Lemma 8.8's capacity along <_{m+1}
    (ℵ_{m+1} maps into P(ω_m); compare [R] 3E.5″'s capacity remark one level down).
  - Every count stays at ℵ_m.

**8.24H (assembly).** Steps (1)–(5) use only the listed inputs, plus the two items of 7.1.
- The set-valued choice of step (3) is a one-line consequence of (M)^club (Lemma 7.2).
- The top's θ*_m is fixed for every m ∈ I_c before r′ decides κ. The set-valued form is what allows the pattern p*
  to be decided afterwards.
- The arms x ∈ T^M_α satisfy π_m(x) = β ∈ D_m ⊆ C_m, β ∈ N_{H_m}(θ*) and m = m(α) ≥ 2.

## 2. Results

**7.1 (two fixes to 8.24H's input list) [PROVED; bookkeeping].**
- (a) GCH in V* (at least ℵ_m^{ℵ_{m−1}} = ℵ_m and ℵ1^{ℵ_{m−1}} = ℵ_m for m ≥ 2) is used in 8.24F's counts. It holds
  in every model of 𝔻4 (TOWER Lemma 2.4, per round 12), and P^η × R^η adds no sequences of length ≤ η. List it with
  the inputs.
- (b) The set-valued choice should cite Lemma 7.2 (or [EH] Cor 2.6's proof). 8.24's text says "Cor 2.6's proof run
  over Theorem 2A.1", and 7.2 is that proof, written out.
- (c) *Quantifiers (wording only).* The fusion runs with the names ℓ̇, Ṗ, which come from the assignment (k, u). So
  (Clean_m) is a statement about each assignment, and I_c may depend on it. Row's moves (rows, T^M, commitments) do not
  depend on I_c or on the fusion, so the conclusion "Row wins with fixed moves" is unaffected. 8.24H should say "for
  every assignment (k, u) there are an infinite I_c and a fusion such that …".

**Lemma 7.2 (set-valued choice from single-valued (M)^club) [PROVED from (M2)'s single-valued club form].** Let
𝒜(β) (β ∈ D_m) be any sets of pairs (k, p), with k < ω_m and p: D_β^{<ω} → ω_m. Then some θ* ∈ D_m has the
following property: every (k, p) ∈ 𝒜(θ*) has β ∈ N_{H_m}(θ*) ∩ θ* ∩ D_m and (k, p′) ∈ 𝒜(β) with p′ = p on
J_{βθ*}^{<ω}.

*Proof.*
- Suppose not. Then every θ ∈ D_m has a bad (k_θ, p_θ) ∈ 𝒜(θ), meaning one answered by no such β. Choose one for
  each θ (AC).
- (M)^club, applied on the club D_m to θ ↦ (k_θ, p_θ), gives an H_m-edge β < θ in D_m with k_β = k_θ and
  p_β = p_θ on J^{<ω}_{βθ}.
- Then (k_β, p_β) ∈ 𝒜(β) answers (k_θ, p_θ), which contradicts badness. ∎

No bound on |𝒜(β)| is needed.

**Proposition 7.3 (level tags are compatible with 8.24) [PROVED modulo [R] 3E.4 (c) (i)'s covering and count].**
Replace the first-coordinate value by ⟨Φv(ψ_v c), lev(c, v)⟩, as in [R] 3E.4 (c).
- Then 8.24B, 8.24E and 8.24G hold verbatim. The rows Φ are unchanged, and J_{xα} only shrinks.
- The tag is computed from ρ, so (M4) is kept.
- Clean's condition J¹ ⊆ Coh¹ now concerns only c with lev(c, x) = lev(c, α). (Round 12: ψ's first entry is ρ(c, v),
  so Coh¹ already forces equal levels. The tags remove exactly the points of J¹ outside Coh¹ that have unequal
  levels. Use [R] 3E.4's convention lev with ω_0 = ω.)
- By [R] 3E.4 (a), the Opponent's label ⟨3D.2's ℓ, Φv(ξ_0), k⟩ and the reply ρ(c, v) + 1 force every match to have
  F_x(c) ≠ F_α(c) on the ℵ1 early-split nodes w_μ, where lev(c, α) ≤ 1 < lev(c, x). With the tags this holds
  automatically. Without them, (Clean_m) as stated must arrange it, and [R] 3E.4 (b) shows that F4 cannot.

*Proof.* Agreement of the new first coordinate implies agreement of the old one. The window covering and count are
[R] 3E.4 (c) (i) verbatim (subsets of old windows, GCH). 8.24G's first line reads ξ′ ∈ A from the old component. ∎

**Proposition 7.4 (pairing F^m into block m + 1's copy clause) [PROVED from 8.24B (i)'s argument; Lemma 8.1's proof
with a decoder].** Use R_{m+1}(v)(ζ) = 2·⟨R_m(v)(κ^{m+1}_v ζ), F^m_v(ζ)⟩ + 1 for ζ ≤ h_v(m). Keep every other clause.
- (a) For every (x, α) ∈ T^M of level m + 1, every ζ ∈ A ∩ P_{m+1}, copy range included, has ζ < β′ and
  b_m(ζ) ∈ J_{β′θ′}. So |A ∩ P_{m+1}| < ℵ_m, with no condition on the heights. This is [R] 3E.5 (a) for block m + 1,
  without its hypothesis β, θ* > h_α(m).
- (b) Lemma 8.1 (a), (b) and 8.24B still hold, and no agreement set grows.

*Proof.*
- (a) Equal copy values give equal F^m-components, since ⟨·,·⟩ is injective. Then 8.24B (i)'s three cases apply
  verbatim, because F^m_v(ζ) is defined for every ζ < ω_{m+1}. The upper range is 8.24B (i) itself.
- (b) New agreement implies old agreement, via the decoder of [R] 3E.4 (c) (i). So [F] 4.2's induction
  a_j ≤ ℵ_i + 1 + a_{j−1} and every window bound survive. The window covering is handled as in [R] 3E.4 (c) (i):
  let 𝒲_b contain the subsets of the old windows, which gives ℵ_{i+1} · 2^{ℵ_i} = ℵ_{i+1} per level (GCH).
  - *Decoder (round-12 fix).* [R] 3E.4 (c) (i)'s uniform decoder assumes triples in every block. Here only block
    m + 1 carries pairs. Use block-indexed decoders:
    - g_{m+1}(2⟨a, f⟩ + 1) = 2a + 1;
    - g_{j+1}(2n + 1) = 2·g_j(n) + 1 for j ≥ m + 1;
    - g_j(n) = n for even n.
  - Then new agreement implies old agreement. 8.24E's "iff" becomes "⇒" at block m + 1, and "⇒" is all that 8.24G
    uses. F^m_v is read off π_m(v) and fixed data, so (M4) is kept. ∎

**7.5 (what (Clean_m) then reduces to) [SKETCH].**
- With 7.4, let chains stop at the first point of P_{≤m+1}, and let every q ∈ P_{m+1} with b(q) ∈ D_{π_m v} be
  E-type with t_v(q) = b(q). 8.24E and 8.24G then go through with Inc* restricted to blocks ≥ m + 2: coherent
  stops in P_{m+1} that lie in A have t ∈ J by 7.4 (a). The counts are unchanged, still countably many E-addresses
  per t.
- With 7.3, Clean's first-coordinate part concerns only c of equal level.
- With 7.6, the points s_u leave A ∩ Inc*.
- With copy-clause level tags ([R] 3E.4 (c)), so do the Inc points ξ with lev(ξ, x) ≠ lev(ξ, α). This is compatible
  with 8.24E, because only its "⇒" direction is used.
- With [R] 3E.5 (b)'s κ-readings (slots indexed by κ(c) at equal level i ≤ m), what is left should be exactly the
  level-(m + 1) part. That is [R]'s Res^{m+1}, i.e. (Clean^{m+1}_m) or (Cap_{<m}) (3E.7).
- So 8.24H's (Clean_m) can be replaced by the weaker (Clean^{m+1}_m)-type hypothesis. The slot bookkeeping for
  κ-type slots is not written out, which is why this item is SKETCH.
- *Caveat (round 12).* 3E.5 (b)'s κ-readings need κ(c) ∈ D_β ∩ D_{θ*}, i.e. ht_i(c) < min(β, θ*). That brings back
  the free-value/height hypothesis β, θ* > χ(m), which 7.4 had removed, unless κ is given an odd F-type completion
  (2·z(κ c) inside D, and otherwise 2·c(·) + 1 from a proper colouring). So "exactly the level-(m + 1) part" is a HOPE.
  What is SKETCH is the reduction to blocks ≥ m + 2 at equal levels.

**Proposition 7.6 (a self-tag removes the points s_u) [PROVED; elementary].** In every block j ≥ 2 put
R_j(v)(ζ) = 2·⟨source value, [ζ = h_v(j − 1)]⟩ + 1 on the copy range, and combine it with the other tags through one
pairing.
- Let (x, α) have x <_{j−1} α. At ζ = s_x = h_x(j − 1), x's bit is 1. α's bit is 0, since h_α(j − 1) > s_x. So
  s_x ∉ A.
- Every agreement set only shrinks, by the decoder of [R] 3E.4 (c) (i). The bit is read off h_v, which is P-data
  ([EH] 2B.1's scope).
- So A ∩ Inc* loses the points s_u in blocks ≥ m + 2, at no cost. They stay in Inc* as coordinates. Combined with 7.4,
  use block-indexed decoders, or pad every block with a dummy entry. [F] 4.2's "one coordinate" at ζ = s_u
  disappears as well. ∎

## 3. Hidden hypotheses: none found beyond 7.1

I checked every step of 8.24B/E/G/H against the stated inputs.
- The inputs used are (M1)–(M4), (M5) or 8.24B/E, F.4, the W_η form of 8.17B, the pattern-indexed Lemma 8.8 and
  (Clean_m) jointly, plus GCH (7.1 (a)).
- Each of the following is shown or cited:
  - d^j's separation above both heights ([F] 4.2);
  - C_m ⊆ [1, ω_{m+1});
  - ψ_v's injectivity;
  - the one-block-down shape of the copy chains;
  - the regularity of ω_m;
  - the fact that P^η × R^η adds no sequences of length ≤ η (for r′ deciding P_α).

## §R. Referee

*Round 12* (agent a4b8d7fb9582b0387, blind, read-only, no web), on OPP7 §§0–3 (7.6 came later).
- The referee found no escape either. It agrees that 8.24B, 8.24E and 8.24G HOLD, and that 8.24H HOLDS as a
  conditional.
  - Extra check: 8.24A's odd F^m settles the one-point issue at ζ = β′.
  - Extra check: the self coordinate of block m+1 with h_x(m) = h_α(m) is coherent with endpoint 0 ∈ Z.
  - Extra check: the folded (m−1)-heights do not clash with H-adjacency (3D.2 (b) puts the constraints at
    coordinates ≥ lev).
- 7.1 HOLDS (cite TOWER Lemma 2.4 for GCH). 7.2 HOLDS. 7.3 HOLDS (note that Coh¹ already forces equal levels).
- 7.4 HOLDS WITH FIX. Block-indexed decoders are needed, and 8.24E's "iff" becomes "⇒" at block m+1. Applied.
- 7.5 is honestly SKETCH. Caveat added: the κ-readings bring back β, θ* > χ(m). Applied.

*Round 13* (same referee), on 7.6: HOLDS, with two wording fixes, both applied.
- The strict inequality s_x < h_α(j−1) is correct.
- The decoders work. Block-indexed decoders, or padding, are needed only in combination with 7.4.
- 8.24D's chains and counts are unchanged, and 8.24E's "iff" even survives. 8.24B, 8.24G, Lemma 8.1 and the
  covering of 8.9 (a) are unaffected.
- Wording: "A ∩ Inc* loses the points s_u", and state the decoder choice.
