# #1175 at κ = ℵ1, round 16: global gap hunt over the whole chain (IDEAS-FABLE16)

## STATUS
- Started: viernes, 1 de enero de 2027, 18:25:03 CET. Closed: viernes,  1 de enero de 2027, 18:47:13 CET.
- Role: independent auditor of the *interfaces* between the pieces. I did not re-referee the pieces.
- The files changed while I read. State used:
  - GUESS.md as of 18:38 (3512 lines: §8.25.6 and §8.26 present, Referee 14 running on them);
  - REPLY.md as of 18:31 (§3F present, referee G done; referee F done on 3E.11);
  - ADG.md as of 18:37 (§13 present, referee P3-1 done); OPP7 in full; OPP8 verdict table only.
- Read in full: IDEAS-FABLE15; GUESS 8.24, 8.25, 8.25.6, 8.26, 8.9, 8.15; REPLY 3E.1, 3E.3, 3E.5″, 3E.8–3E.11, 3E.9,
  3F.1–3F.2; FREE §1 and §5; ADG §13; OPP7; README §1, §2.1–2.3, §3.3, §9, §10, Props 7.21–7.22; U Def 1.1 and
  G5 Def 2.1.
- Not read: TOWER beyond the statements of 5.3 and the LH definitions; EHFULL beyond §0; OPP6; ADG §11–12;
  FABLE13/14; COF; FREE2. Where a claim depends on them, it says so.
- Web searches: 0 of 5. No code. Nothing here is refereed.
- Labels: PROVED-HERE (short complete argument modulo the cited statements as written), SKETCH, HOPE.

**Main findings.**
1. **Scope (real, the largest gap).** The whole reply chain (GUESS 8.24–8.26, REPLY 3E–3F, ADG 13) is written at
   η = ℵ_ω only. README Theorem A(v) needs (RL) or LH^0 at *every* singular η. No other non-fixed point and no
   fixed point is covered. What the chain gives, if its referees pass, is LH^free(ℵ_ω), and so "no cardinal
   ≤ ℵ_{ω·2} is a witness" in a truncated model. It does not give "no cardinal is a witness".
2. **The port has one new obstacle that I can name (SKETCH).** The final rows carry the level tag lev(·, v) as an
   entry of an ω-valued row. At η ≥ ℵ_{ω_1} there are uncountably many levels, so the tag does not fit. For nodes
   I give a fix (G2 / N2, "telescoped" κ̂-tags, one bit). For first coordinates a residue remains.
3. **The recorded residual hypothesis is false as literally stated, and the last composition step does not
   type-check (fixable).** (Cap^{joint}_{<m}) in REPLY 3E.11E (a) and GUESS 8.25.6 asks an arm in the <_m-cone for
   *every* live full-pattern task and every type name. A type name j̇(v) = ρ(ξ_0, v) refutes that (G3,
   PROVED-HERE at sketch level). GUESS 8.26E proves a different, correct statement (the selected task, restricted
   pattern, label k alone, star level n_0 + 1). Corollary 8.26F then feeds it to Theorem 8.25H, which is stated
   and proved for the other conventions (label ℓ = ⟨k, fold⟩, star level max(2, n_0)). The content is repairable
   in a paragraph, but as written the last line of the chain composes two theorems that speak about different
   objects.
4. At η = ℵ_ω I found no other gap. The model, the game, the fusion, the row family and the choice of version
   (E) fit, with the cosmetic items of §2.

---

## 1. The dependency chain, as it stands (η = ℵ_ω unless a step says otherwise)

| # | Step | Source | Label there | Referee record | Exact hypotheses |
|---|---|---|---|---|---|
| 0 | Killers at all successors ≥ ℵ2 ⇒ no witness for ℵ1 | README Lemma 9.0 | PROVED mod [LIT-ℵ1] | GL-R1 | ZFC |
| 1 | 𝔻4 over L⁻: ZFC, GCH, cardinals | README 3.3–3.4 = TOWER 2.3–2.4 | PROVED mod [LIT-CF], [LIT-IT], profiles | T-R1 | X_{η⁺} = P^η × R^η at non-fixed η, P^η at fixed η |
| 2 | Killers at ν⁺, ν regular | README 4.12 | PROVED mod [LIT-IT], [LIT-CF], [COF 2.1–2.3] | E-R1, T-R1 | every regular uncountable ν |
| 3 | (RL) ⇒ killer at η⁺ for every singular η ⇒ no witness | README Thm 9.2 / TOWER 5.3; LH^0 form: Remark 9.2′ via Thm 7.11 | PROVED mod (L), (RL) | T-R1, T-R2, F-R2 | **Row w.s. in 𝔊^{T,W}_η in W_η[X_{η⁺}] at every singular η** (LH^free at non-fixed, LH^glob in W_η[P^η] at fixed); or LH^0(η) in W_η⁺ at every singular η |
| 4 | SCP_ω (base 1) in W_η; (T0) | TOWER 4.3, 5.1; GUESS 8.15 | PROVED mod its list | R1; Referee 5 | η = ℵ_ω in 8.15; TOWER 4.3 for level iterations |
| 5 | (M)^{club}, (M^{<ω}), set-valued choice for H_m; (M1); (M4) | EHFULL 2.5, 2A.1, Cor 2.6, 1.3, 2B.1; OPP7 Lemma 7.2 | PROVED mod [ELC] items | two blind referees; round 12 | every m ≥ 1, in W_η and after P × R; patterns on D^{<ω} with values < ℵ_m; labels < ℵ_m |
| 6 | (M)-π-rows, T^M, windows and commitments | GUESS 8.24A–B, 8.9 (a), Lemma 8.1 | PROVED | Referees 4, 11; OPP7 | m ≥ 2; π_m free only for m ≥ 2 (F^1 = 0) |
| 7 | Fold, patterns, pull-back | GUESS 8.24D–G | PROVED | Referee 11; OPP7 round 12 | Clean(x, α); equal folds; equal patterns on J ∪ J² |
| 8 | Fusion with pattern tasks | FREE §5 (F.4); GUESS 8.25A–B | PROVED mod F.4's inputs | F1; Referee 12 | good ground; version (E) or (L); arms in the <_{m+1}-cone; ℵ_{m+1} tasks into P(ω_m) |
| 9 | Conditional win | GUESS 8.24H* | PROVED mod (Clean^{joint}) | Referees 11–12 | label ℓ = ⟨k, fold⟩, m(v) = min{m ∈ I_c : m ≥ max(2, n_0)} |
| 10 | κ̂-rows: Clean may be weakened to Clean^κ | REPLY 3E.8A–H | PROVED mod 8.24H*'s inputs | referee D; OPP8 | level tags in ω; critical points only at level exactly m + 1 |
| 11 | Private kill (IK^κ), rows Φ^{κτ}, forcing R^{η,τ} | REPLY 3E.11A–E | PROVED mod 3E.8D, 3E.8G (a), [COF] 6.5, [FR] 5.4 | referee F | **arm at a limit stage ν, w_ν <_m x_ν**, lev(x, α) = m + 1 |
| 12 | Final rows and counts; final conditional | GUESS 8.25F–H | (a)–(e) PROVED; 8.25H mod (Cap^{joint}_{<m}) | Referee 14 running | same conventions as step 9 |
| 13 | (In1), (In3), limit-stage bookkeeping | REPLY 3F.1–3F.3 | PROVED mod (St) and L1's stability | referee G | ⊑_m = ≤_{m−1}; labels < ω_{m−1} |
| 14 | (In2): □_{ℵ_m}-guided limits; □_{ℵ_m} in 𝔻4 | ADG 13.1–13.2 | PROVED mod Jensen, [H] 3.4 | P3-1 | m ≥ 1; chain of length < ω_{m+1} |
| 15 | Diagonal system, diagonal (M2) choice, capture | GUESS 8.26A, B, D | PROVED mod inputs; bookkeeping SKETCH | Referee 14 running | m ≥ 3; label k alone; n(κ) ≥ n_0 + 1; fold and restricted pattern as task indices; version (E) only |
| 16 | (Cap^{joint}_{<m}); Row wins at ℵ_ω | GUESS 8.26E–F | PROVED mod the above | Referee 14 running | see G3 and G4 below |

Steps 4–16 are at η = ℵ_ω. Step 3 consumes them at every singular η. That is gap G1.

---

## 2. Gaps and mismatches, ranked

### G1. Scope: the reply chain covers η = ℵ_ω only. [REAL for the headline; a programme, not a patch]

*Evidence.*
- GUESS header l. 7: "η is singular with cf η = ω". §8.25: "δ = ω, j_0 = 1, J = [1, ω), J* = [2, ω)".
- GUESS 8.24C: "At other ℵ_δ nothing is claimed".
- GUESS 8.16 (l. 1493–1517): §§8.9, 8.13, 8.14 "are written only at η = ℵ_ω"; at cf η > ω "the reply layer itself
  may behave differently ([COF] (Q-C2)). I have not examined that."
- REPLY 3E.3, 3E.11, ADG 13.2: all stated with η = ℵ_ω.
- README §9.1: (RL) is LH^free(η) at *every* non-fixed singular and LH^glob(η) at *every* fixed point. README §10
  lists O2 and O6 as open, separately from O1.

*Answer to the coordinator's question.* Fixed points are not covered by 8.24H at all, of either cofinality. Nor
is any non-fixed point other than ℵ_ω.

*What is missing, by class.*
- (a) **Non-fixed ℵ_δ, δ countable** (ℵ_{ω·2}, ℵ_{ω²}, …). I expect a port at SKETCH level.
  - FREE §5 already gives the fusion at ℵ_δ. ADG 13 and REPLY 3F are level-local.
  - (M) holds for H_m at every successor cardinal ℵ_m. Take star levels m ∈ J* with m − 1 ∈ J* too, so that
    ℵ_{m−1} is regular and the counts of 8.24F are the ℵ_ω ones.
  - New work: 8.24B/E/G and 3E.8C–D with limit blocks (FREE F.1: limit blocks copy through π_i), and a bijection
    δ → ω inside the level tag.
- (b) **Non-fixed ℵ_δ, δ ≥ ω_1** (first case ℵ_{ω_1}; also cf ω cases such as ℵ_{ω_1+ω}). Everything in (a), plus
  G2 below, plus the check that GUESS 8.16 left open at cf η > ω.
- (c) **Fixed points, cf ω and cf > ω.**
  - LH^glob is posed in W_η[P^η], with no free coordinate. The chain needs π_m, so it needs the variant 𝔻4^R
    (README Prop 7.21) with the anti-tags added.
  - The rows are the windowed rows (cf ω) and the hybrid rows (cf > ω), not Lemma 8.1's. Nothing of 8.24A–G,
    3E.8 or 3E.11 is written for them. README O6 notes that level-exact windows are proved there only on arms.
  - G2 applies.

*Fix.*
- State now what is proved, in the form of README Cor 9.3 with the bound ℵ_{ω·2}: in L^{𝔻4↾ℵ_{ω·2}} (with the
  design choice of G5), no cardinal ≤ ℵ_{ω·2} is a witness for ℵ1. The singular below the bound is ℵ_ω alone.
  TOWER l. 639 already mentions a "Corollary G′" of this shape.
- Then port in the order (a), (b), (c).

*Owner.* Coordinator for the statement. p1175free and p1175cof for the fusion side of the port; p1175guess and
p1175reply for the rows; p1175glob for the designs.

### G2. The level tag is not ω-valued once there are uncountably many levels. [REAL for the port; SKETCH]

*Where.* REPLY 3E.8A and GUESS 8.25F put i = lev(ξ, v) into the copy value and lev(c, a) into the first
component. REPLY says "the code ⟨·, ·, ·, ·⟩ is injective on ω⁴". Rows are ω-valued (README §2.2). At ℵ_ω the
levels are < ω. At ℵ_δ with δ ≥ ω_1, and at every fixed point, they are not.

*Why a coarser tag does not obviously do.* 3E.8D (a) uses "equal values ⇒ equal levels" for arbitrary pairs of
levels i ≠ i′ ≤ m + 1, and m ranges over all star levels. A fixed map δ → ω identifies two levels.

*Partial fix: see N2.* For nodes, one bit suffices after a change of the κ̂-tag. For first coordinates a residue
remains. I do not know whether the Opponent can use it.

*Owner.* p1175reply (it owns the κ̂-rows); p1175opp for the residue.

### G3. (Cap^{joint}_{<m}), as recorded, is false; what 8.26E proves is a different statement. [statement mismatch; fixable]

*The recorded statement* (REPLY 3E.11E (a); GUESS 8.25.6): for every type name τ̇ = (k̇, j̇) and every p_0, some
run has, for m = n(κ), an arm at a limit stage with w_ν <_m x_ν for *every* live task (2, m, κ, β, j),
β ∈ N(θ*_m) ∩ θ*_m ∩ C_m. Here j < ω_{m+1} is a full-pattern index and "live" is 8.25.3's κ ∈ V^m(β, j), a
<_{m+1}-cone notion.

*Counter-type [PROVED-HERE modulo the walk formula and LIT-ρ (b), (c); unrefereed].* Let k̇ ≡ 0 and m = n(0). Fix
ξ_0 = ω_m + 3 and let p_0 contain C_{ω_m} = Lim ∩ ω_m, C_{γ+1} = {γ}, and top ω_m + 4. Put j̇(v) = ρ(ξ_0, v) if
this is < ω_{m+1}, and 0 otherwise.
- *Every <_m-arm has one of ≤ ℵ_m values.* Let ν be a limit stage and w_ν <_m x. r_0 := ρ(ξ_0, w_ν) = ρ(ξ_0, w_0)
  is the same for all limit ν, because w_0 = min C_{w_ν} and C_{w_ν} ∩ ξ_0 = ∅. LIT-ρ (b) gives
  ρ(ξ_0, x) ≤ max(r_0, ρ(w_ν, x)), and LIT-ρ (c) gives r_0 ≤ max(ρ(ξ_0, x), ρ(w_ν, x)). So j̇(x) = r_0 if
  r_0 ≥ ω_m, and j̇(x) < ω_m otherwise.
- *Two values ≥ ω_m are live for every β.* Let t = (q, y, g) be any triple below t*_m. Raise y so that its
  heights exceed g. Add v = y + ω with C_v = Lim ∩ ω_m ∪ {ω_m, ω_m + 2, ω_m + 4} ∪ {y + n : n ≥ 1}. It is club in
  v, it coheres at its accumulation points (those of Lim ∩ ω_m, and ω_m), and it has order type ω_m + 3 + ω.
  - *ρ(ξ_0, v) = ω_m + 2, whatever y is.* The walk formula has three kinds of terms. tp(C_v ∩ ξ_0) = ω_m + 2.
    min(C_v ∖ ξ_0) = ω_m + 4, and ρ(ω_m + 3, ω_m + 4) = 0. The terms ρ(ξ′, ξ_0) for ξ′ ∈ C_v ∩ ξ_0 are
    ≤ ρ(ξ′, ω_m) < ω_m, through the successor steps.
  - *ρ(y, v) < ω_{m+1}.* Its terms are tp(C_v ∩ y) = ω_m + 3, ρ(y, y + 1) = 0, and ρ(ξ′, y) for ξ′ ∈ C_v ∩ y. The
    last are ≤ max(ω_m, ρ(ω_m + 4, y)) by LIT-ρ (b), and ρ(ω_m + 4, y) ≤ max(ρ(ω_m + 4, y*_m), ρ(y*_m, y)) < ω_{m+1}:
    the staircase steps from p_0's top have ρ = 0, and y*_m ≤_{m+1} y.
  - v + 1 has successor heights ht_i(y) + ω + 1 on I_m, so the min-C thresholds hold, and
    ρ(ξ_0, v + 1) = ρ(ξ_0, v). The vertex is new, so π_m(v + 1) = β is free.
  - Dropping ω_m + 2 from C_v gives the value ω_m + 1 in the same way.
  - So 0 ∈ V^m_t(β, ω_m + 1) ∩ V^m_t(β, ω_m + 2) for every t below t*_m: both tasks are live.
- At most one of the two values is r_0. So one live task has no arm in any <_m-cone, in every run. ∎

The same works for a "used" type name: let the Opponent write the bits of ρ(ξ_0, v) into u_v on the slots of
P_v. Then the full patterns differ.

*Why this does not hurt the win.* 8.24G needs the arm's pattern only on Ω(J_{βθ*}), |J| < ℵ_m, and only for the
task selected from the top. 8.26D's task format (2, m, k, f, β, ȷ̄) with a restricted pattern is exactly that,
and 8.26B–D prove the existence of the arm. GUESS 8.25.3 already says the clean form "asks for more than is
used".

*What to fix.*
- Replace the recorded hypothesis by the selected form, **(Cap^{sel})**: for every assignment and p_0 there is a
  run such that, if r′ ≤ r decides κ = k̇(α), f* = fold_m(α) and p* = P^m_α with m = n(κ), then for some
  β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m there is an arm x_ν at a limit stage with w_ν <_m x_ν, k̇(x_ν) = κ,
  π_m(x_ν) = β, fold_m(x_ν) = f* and P_{x_ν} = p* on Ω(J_{βθ*_m}).
- Theorem 8.26E should say that it proves (Cap^{sel}), not "(Cap^{joint}_{<m}) of 8.25.6".
- REPLY 3E.11E (a) stays true as an implication, but its hypothesis should be the selected form too.

*Owner.* p1175guess (8.25.6, 8.26E); p1175reply (3E.11E, status table).

### G4. Corollary 8.26F composes 8.26E with 8.25H across different conventions. [fixable; one paragraph]

| | 8.24H* / 8.25H (steps 9, 12) | 8.26 (step 15) |
|---|---|---|
| label in the fusion | ℓ = code⟨k, fold_m⟩ ∈ [ω_{m−1}, ω_m) | k alone, < ω_{m−1} |
| star level | min{m ∈ I_c : m ≥ max(2, n_0)} | min{m ∈ I_c : m ≥ max(3, n_0 + 1)} |
| I_c | ⊆ [2, ω) | [3, ω) |
| task | (2, m, κ, β, j, ι), full pattern, ℵ_{m+1} tasks | (2, m, k, f, β, ȷ̄), pattern on Ω(J_{βθ*}), ℵ_m tasks |
| stable maps | ≤_m, into P(ω_m) | ⊑_m = ≤_{m−1}, into P(ω_{m−1}) |
| version | (E) or (L) | (E) only |
| arm's cone | <_{m+1} | <_m, limit stage |

- 8.25H's proof ends "with τ̇ = (ℓ̇, j̇) as in 8.25.3's Reduction". If 8.26E is applied to that type name, then
  n_0(ℓ) = m, the star level becomes ≥ m + 1, and the fold inside ℓ is the fold of the wrong level.
- If 8.26E is applied to k̇, then 8.25H's hypothesis is not the statement that 8.26E proves (G3).
- *Fix.* Prove the win directly from 8.26D's verification: the arm has (κ, β, f*, p* on Ω(J)), a limit stage and
  w_ν <_m x_ν; 3E.11D gives r ⊩ Clean^κ(x_ν, α); 8.24G in 3E.8E's form gives u_x↾J_{xα} = u_α↾J_{xα}; 8.24B (iii)
  and 8.9 (a) give the window and no fault. I checked that 8.24G and 3E.8E use only: equal k, equal fold_m, equal
  patterns on J ∪ J², Clean^κ, and (x, α) ∈ T^M of level m + 1. Nothing there needs ℓ or the full pattern.
- Also restate the input list: version (L), 8.25C and the ≤_m-stability of V^m(β, j) are no longer used.

*Owner.* p1175guess.

### G5. The model in the conclusion is not literally README's W_η[X_{η⁺}]. [cosmetic, but choose]

- README Def 3.3 has X_{η⁺} = P^η × R^η. The chain works in W_η[P^η × R^{η,τ}] (REPLY 3E.11A).
- FREE F.8 (a) still describes R as "never forced"; README and GUESS 8.15 (d) place it. GUESS 8.25H says only
  "Hence Opponent has no winning strategy in W_η⁺".
- Two consistent closings. Say which one is meant.
  - (A) *Keep README's 𝔻4.* A Row win with fixed rows in W_η[P × R^{η,τ}] gives "no Opponent w.s." there. That
    descends to W_η[P × R^η], because the quotient adds no sequences of length ≤ η (FREE F.3 (c)'s argument), and
    rises to W_η⁺ by 8.19B. This is LH^0(ℵ_ω), and the killer comes from Theorem 7.11 (I1), whose modulo list is
    [G5 §§4–7], [COF 2.1, 2.3].
  - (B) *Change the X-slot to P^η × R^{η,τ}* (REPLY 3E.3 (b), 3E.11B: same profile). Then (RL) holds literally and
    Theorem 9.2 applies without I1. README Theorem A (i)–(iv) must be re-read for the new X-slot; they use only
    its profile, and Theorem 7.8's rows are not the rows of the win.
- *Owner.* p1175glob with the coordinator.

### G6. Limit stages: two different bookkeepings. [cosmetic]

- REPLY 3E.8G (a) and 3E.11D need the arm at a limit stage (w_ν ⊴ α). FREE Remark 5.2 and 8.25B give ℵ_{m+1}
  stages with no such guarantee. Both repairs exist and both are fine:
  - REPLY 3F: every task at a limit stage ω_n + ω·ξ, successors void;
  - GUESS 8.26D: pattern tasks at the first ω_m limit stages of B_m, FREE's tasks at successors (SKETCH there).
- With 8.26D's version, colour tasks at successor stages of B_m still capture in the <_{m+1}-cone. That is
  harmless: limit stage nodes always have ρ(w_0, w_ν) = 0 (REPLY 3F.2, last paragraph), and (IK^κ) treats those
  arms like any other, one per interval.
- Pick one and cite the proved one (3F, referee G). *Owner.* p1175guess.

### G7. Items that the chain no longer uses but still lists. [cosmetic]

- Version (L), Corollary 8.25C, Lemma 8.17/8.17A, (Club-χ): not used by 8.26.
- (Stat), (Sp), F4, (R0), the ◇-clause: not used (8.24H′ (b); 3E.9).
- EHFULL §2C (covering for (U2)-arms) and §2D: superseded here by 8.24B/E and 3E.8B; GUESS 8.25.5 checked the
  two agree. Only EHFULL §§1, 2, 2A, 2B are inputs.
- GUESS 8.9 (c) for the final rows is "not checked" (8.25.6) and not used.
- The natural ψ-coding is needed only for the (Low) remarks. 3E.11D does not use it.

### G8. Referee coverage of the last three links. [process]

- 8.25.6 and 8.26: Referee 14 running. 8.26F's header still says "referee F running" and "no referee record for
  [ADG] §13"; both are done (REPLY l. 3382; ADG 13.4).
- No referee has been given steps 10–16 *together*. G3 and G4 are the kind of thing that only such a pass finds.

---

## 3. Interface checks that came out clean

- **Game.** GUESS cites [U] Def 1.1, README cites [G5] Def 2.1 (c). I compared the two texts: the same game
  (|𝒲_a| ≤ η, 𝒲_a ⊆ [D_a]^{<η}, fault, first targeted match, replies into ω_1).
- **Targets and faults with shrunk windows.** T^M ⊆ T^H, commitments are defined without row values, and every
  tag only shrinks windows (3E.8B (i), 8.25G (a)). So no targeted pair loses its commitment.
- **One fusion.** Every piece now runs on FREE §5's fusion over W_η with SCP_ω from TOWER 4.3. The §8.8 / L[K]
  fusion and the (U2)-arm setting are not mixed in.
- **⊑_m.** FABLE15's, ADG 13's and GUESS 8.26's orders agree (thresholds on I_m ⊆ I_{m−1}; ADG 13.1 (iv) covers
  it). ⊑_m is ≤_{m−1} on nodes, so (In1) is Lemma 8.8 one level down (REPLY 3F.3).
- **Thresholds at the top.** ĝ is chosen after the staircase, so it dominates g of t_{θ*} (3F.2 (7)).
- **Joint over m.** Consecutive staircase nodes have ρ = 0 (8.26A (b), 13.1 (ii)), so level m's ⊑_m-stability
  survives the later levels and the stage nodes at limits. (M2) is applied once per level, in W_η. (IK^κ) is one
  rule for all levels, on disjoint intervals.
- **(M2)'s format.** Labels (k, f) < ω_m, pattern values < ω_m, patterns on Ω(D_θ): inside EHFULL 2A.1 and OPP7
  Lemma 7.2.
- **8.26C against 8.26B.** The labelling k_v = {n : π_n(v) ≥ ht_n(v)} is consistent with the diagonal: the chain
  has ht_m(b_θ) ≥ θ, so at step β only labels without m occur. No contradiction.
- **□_{ℵ_m}** in W_η: from L, by preservation of cardinals (ADG 13.2).
- **Level-1 exclusion.** T^M needs m ≥ 2, 8.26 takes m ≥ 3. Consistent with OPP6 6.10 and REPLY 3E.5″ (m = 1 is
  excluded by 3D.2).

---

## 4. Ideas

### N1. State the bounded theorem now. [PROVED modulo the chain at ℵ_ω and README Cor 9.3's proof]
With 𝔻4↾ℵ_{ω·2} (closing (A) or (B) of G5): GCH, killers at every successor in [ℵ2, ℵ_{ω·2}), and no cardinal
≤ ℵ_{ω·2} is a witness for ℵ1. It is a set forcing over L with no class-forcing input. It is the first model in
which ℵ_{ω+1} has a killer. It is the honest deliverable of rounds 13–15.

### N2. Telescoped κ̂-tags: one bit instead of the level, for nodes. [SKETCH; first coordinates only partly]
- *Change.* In block j, at a copy position ζ reading ξ = ξ^v_ζ:
  - T′^j_v(ζ) := Φ^fin(v)(κ̂_{j−2}(ξ)) if lev(ξ, v) ≤ j − 2, and 0 otherwise;
  - the level entry becomes the bit [lev(ξ, v) = j − 1].
  κ̂_{j−2}(ξ) is the coordinate ht_{j−2}(ξ) of P_{j−1}. It is a copy position of block j − 1 that reads ξ again.
  So the tag telescopes: block j → P_{j−1} → P_{j−2} → …, at absolute coordinates, down to the block lev + 1.
- *Why it suffices.* Let (x, α) have level m + 1 and let ζ ∈ A in a block j ≥ m + 2 read the common node ξ.
  - If both levels are ≤ j − 2, both vertices pass to the same coordinate ht_{j−2}(ξ) of P_{j−1}, whatever the two
    levels are.
  - If both are j − 1, it is the standard step: coherent when j − 1 ≥ m + 2 (3E.8D (b)), critical or equal when
    j − 1 = m + 1.
  - The mixed case needs j − 1 ≤ m + 1, so j = m + 2. The bit separates it.
  - So every node of level ≤ m for both vertices ends at the coordinate ht_m(ξ) of P_{m+1}, an E-type endpoint
    whose pull-back lies in J by 3E.8B (ii). No exact level is ever compared.
- The address is (endpoint, record of blocks and step kinds), as before. Counts do not change.
- At ℵ_ω this buys nothing. At δ ≥ ω_1 and at fixed points it removes G2 for nodes.
- *First coordinates.* For c with both levels ≤ m − 1, name c by ht_{m−1}(c), a Z-slot; the fold covers it, and no
  row support is needed. With a second-coordinate bit [lev(c, a) ≤ bl(ξ)] and the component
  Φ^fin(a)(κ̂_{bl(ξ)}(c)), pairs (c, ξ) with bl(ξ) ≥ both levels get a common coordinate.
  - *Residue:* old points c < w_ν with levels (i, m), i ≤ m − 1, read with ξ in a block below both levels.
  - A smaller cone does not remove it: the <_{m−1}-cone has capacity ℵ_{m−1} and 8.26 needs ℵ_m maps.
- *Owner.* p1175reply; p1175opp to attack the residue (a reply g(lev(c, v)) with g injective on ℵ_1 levels).

### N3. On a cheaper route to (Cap) or (Res^{joint}). [remarks]
- (In1) and (In3) cost nothing new (REPLY 3F). (In2) is elementary (ADG 13.1). I see no cheaper route than L1,
  and no need for one.
- The diagonal cannot be avoided by bounding θ*: (M)^club needs an unbounded set, since initial segments of H_m
  are countably chromatic. 8.26C shows that one triple cannot serve all β.
- (Res^{joint}) is moot if 8.26 passes its referee. If it fails, G3's counter-type shows what a refutation of a
  capture statement looks like: an invariant that is constant on <_m-cones and varies on <_{m+1}-cones. Any
  Opponent use of it must fit into < ℵ_m pattern entries on J, which is exactly what L1 exploits.

### N4. Ask one referee for the composed theorem. [process]
Give a blind referee a single statement, "Row wins 𝔊^{T,W}_{ℵ_ω} in W_η[P × R^{η,τ}] with (z^fin, T^M, 𝒲)", with
8.26's conventions only, and the input list of §1 rows 4–6, 8 (as FREE §5), 10, 11, 13–15. G3 and G4 should be
fixed first.

---

## Ranked list

1. **G1** (real): η = ℵ_ω only; fixed points and all other singulars uncovered. → coordinator, p1175free,
   p1175cof, p1175glob.
2. **G3 + G4** (fixable): the recorded (Cap^{joint}_{<m}) is false as stated (counter-type ρ(ξ_0, ·)); 8.26E proves
   the selected form; 8.26F composes it with 8.25H across different labels, star levels and task formats.
   → p1175guess, p1175reply.
3. **G2** (real for the port, SKETCH): level tags are not ω-valued at η ≥ ℵ_{ω_1} and at fixed points; N2 fixes
   nodes, not all first coordinates. → p1175reply, p1175opp.
4. **G5** (cosmetic): R^{η,τ} against README's X-slot; choose closing (A) or (B). → p1175glob.
5. **G6–G8** (cosmetic / process).

## Verdict

At η = ℵ_ω the pieces fit. I found no interface gap in the model, the game, the fusion, the rows or the joint
form, beyond a hypothesis that is recorded in a false form and a last corollary that mixes two sets of
conventions. Both are repaired by stating the selected form and proving the win directly from 8.26D, 3E.11D and
8.24G. The real gap is one level up: Theorem A(v) needs every singular, and the chain is at ℵ_ω. So the statement
"the refutation is reduced to one residual hypothesis" holds for the killer of ℵ_{ω+1}, not for #1175 at ℵ1.
Estimates: the ℵ_ω win survives Referee 14 and a composed referee pass, after the G3/G4 rewrite, 60%; the port
to countable δ goes through with routine changes, 65% given the ℵ_ω win; the port to ℵ_{ω_1} and to fixed points
needs at least one new idea (G2's residue or a substitute), 70%; my counter-type in G3 is correct as written,
80%.

Closed: viernes,  1 de enero de 2027, 18:47:13 CET
