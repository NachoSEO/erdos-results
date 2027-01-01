# OPP12: adversary of PORT Theorem P.9 / Cor P.9A / P.13 and REPLY §3H

*Phase 12, 1 Jan 2027, from about 20:02 CET. Opponent's adversary.*

*Targets:*
- [PT] = PORT.md:
  - §§0–3A and §4 as of 20:08. §Q (S2, O3) is being written by p1175port and is not reviewed here.
  - P.1–P.9, Cor P.9A, P.10, P.13.
- [RE] = REPLY.md §3H: 3H.1–3H.7.

*Sources re-read:*
- [G] = GUESS.md: 8.24A–G, 8.26A–D, 8.26.1A–F;
- [RE] 3F.1–3F.2, §3G;
- README: l. 243 (J*), §2.2, Lemma 2.8, Prop 7.10 (b′), Cor 8.9;
- [FR2] = FREE2 D.0, X.0–X.1;
- [COF] 6.4–6.5, 12.9;
- [OPP10] 10.2A, 10.2;
- [OPP11].

*Not done, as instructed:* S2–S4, and the coexistence of the two designs ([RE] §3I). Indexing is [COF]'s.

## 0. Verdict

**Both HOLD WITH FIXES (wording; PORT also has one optional economy).** I found no failing step, no
silent use of η = ℵ_ω, and no Opponent escape inside the reviewed texts.

| Item | Verdict |
|---|---|
| [PT] P.1 (counts), P.2 (staircase bound) | HOLDS; δ ≥ ω_1 checked on ℵ_{ω_1+ω}, ℵ_{ω_ω} (§1.1) |
| [PT] P.3–P.4 (routing) | HOLDS; sharpened at cf ω by Lemma 12.1 (routes end exactly in P_m) |
| [PT] P.5–P.6 (coarse level) | HOLDS |
| [PT] P.7, P.7′ | HOLDS |
| [PT] P.8 (Clean^ρ) | HOLDS; τ′ is redundant (Remark 12.2, optional) |
| [PT] P.9 | HOLDS modulo its list (S3–S4 not reviewed) |
| [PT] Cor P.9A | HOLDS WITH FIX (P4: j_0 must be 𝔻4's base at η, so that the index sets agree; §1.5) |
| [PT] P.10, P.13 (a)–(c) | HOLD as stated: obstructions for level-function devices only; (d) is a REMARK |
| [RE] Lemma 3H.1 | HOLDS WITH FIX (R1, wording: P_v(t) has ℵ_{m−1} entries) |
| [RE] 3H.2–3H.4 (incl. (St) at η) | HOLDS |
| [RE] Prop 3H.5, Thm 3H.6 | HOLDS |
| [RE] Cor 3H.7 (both slots) | HOLDS |

New items:
- Lemma 12.1 (route endpoints);
- Remark 12.2 (τ′ redundant in P.8);
- §4's list of the ℵ_ω-suspect steps checked.

All went to the blind referee (§R).

## 1. PORT

### 1.1 δ ≥ ω_1: the two test cases

- *ℵ_{ω_1+ω}.* Here δ = ω_1 + ω, |δ| = ℵ_1 and j_0 = 1. Take I_c = {ω_1 + n : n ≥ 2}; then (I1) holds, since ω_1 + n − 1
  is a successor.
  - Records: |δ|^{<ω} = ℵ_1 = ℵ_{j_0}.
  - Z(v): ℵ_1 blocks below m − 1, each of size ≤ ℵ_{m−1}, so |Z(v)| = ℵ_{m−1}.
  - P_v(s, t): ≤ ℵ_1 slots, so ω_1^{ℵ_1} = ℵ_2 ≤ ℵ_m values.
  - P.2: |C_{α_0} ∩ y*_m| ≤ ℵ_1, so ρ(y*_m, α_0) < ω_2 ≤ ω_m.
  - Every block above ω_1 is a successor, so routes step down by one and end in P_m.
  - The coarse level sends all uncountably many levels in (1, ω_1 + 2] to ℓ = ω_1 + 2.
- *ℵ_{ω_ω}.* Here |δ| = ℵ_ω, and j_0 = ω + 1 (the least successor with |δ| ≤ ℵ_{j_0}). Take I_c = {ω_n + 2 : n ≥ 2}.
  - Limit blocks between star levels, such as ω_2 + ω and ω_3, have I_c ∩ b finite. So s_b = max(I_c ∩ b) + 1 ≥ m + 1
    for every star level m < b.
  - Records: ℵ_ω ≤ ℵ_{j_0}.
  - P_v(s, t): ω_1^{ℵ_{ω+1}} = ℵ_{ω+2} ≤ ℵ_m, since m ≥ j_0 + 2.
  - P.2: ρ(y*_m, α_0) < ω_{ω+2} = ω_{j_0+1} ≤ ω_{m−1}.
- In both cases a limit block of uncountable cofinality below δ (ω_1, ω_3, ω_2 + ω_1, …) meets I_c in a finite
  set. So it routes through s_b, and D_bad = ∅ (P.10 (c)). Nothing in P.3–P.8 reads cf b.

### 1.2 Routing

**Lemma 12.1 (route endpoints) [PROVED from Definition P.3 and P.4's proof; cf δ = ω only (round 18)].** Let cf δ = ω
(so no ladder block occurs, P.10 (c)) and m ∈ I_c. Every P.4 route from a
block b ≥ m + 1 for a node of levels ≤ m (for x and for α) has its first block ≤ m equal to m. So node routes end in
P_m, which is E-typed or dead, and never in Z(v).

*Proof.* Take a route block d ≥ m + 1 that is not ⊥.
- If d is a successor, its tag is 0, because L ≤ m < d. So nb = d − 1 ≥ m.
- If d is a limit, then m ∈ I_c ∩ d, so s_d ≥ m + 1.

So each step from a block ≥ m + 1 lands in a block ≥ m. The first block ≤ m is reached from some block ≥ m + 1, so it
is m. ∎

*At cf δ = ω_1 the lemma fails, and the failure is harmless (round 18).* A limit point b of I_c with cf b = ω is a
ladder block. There nb = b_n for the least n with L ≤ b_n, and b_n can be ≤ m − 2. So a route endpoint can lie in
Z(v). This does not hurt anything: Clean^ρ's first clause and 8.24G's (Z, ·) cases allow a Z-type endpoint in A^ρ,
and the count goes through the records.

This is PORT's analogue of [RE] 3H.1 (d). At cf δ = ω, Z-type endpoints arise only from the following (at cf ω_1,
ladder-block routes are added to the list):
- positions of Z(v) itself;
- standard steps of level-≥ m + 1 nodes at limit blocks, whose π_b may map anywhere below b;
- K-endpoints with ℓ ≤ m − 1;
- ψ-addresses.

Routes from different blocks merge at the same coordinates. P.7′'s record, which contains the blocks, keeps addresses
injective, as P.7′ states. So the count needs no cross-block injectivity of π.
- This matters because [COF] 10.2's π_{b+1} is the identity onto P_b, so the π-ranges are not disjoint.
- I checked this because 3H.1 relies on (D1) and PORT cannot.

### 1.3 Theorem P.8

I re-derived each step at cf δ = ω.

*Positions.*
- ζ ∈ A^ρ in a block b ≥ m + 1 is below both heights, by d^b (lev* = m + 1 ≤ b) and by parity.
- The common read ξ ≤ x, where ξ = x only at x's self point.
- If ξ ∈ [w_ν, w_{ν+1}), then (IK^κ) gives one forbidden value per (b, ζ), because α's read determines ν.
- Otherwise ξ < w_ν, and (W1′) splits the node by level:
  - level ≥ m + 1: a coherent standard step;
  - level ≤ m: the P.4 route. The tags agree whatever the two levels are (successor d: tag 0; limit d: tag 1), so
    no level code is needed.
- Each chain is finite, because the block index strictly descends.

*First coordinates.* ℓ(c, ·) is read off e(ℓ), and P.6's split matches (W1′).

**Remark 12.2 (τ′ is not needed in P.8) [PROVED; the analogue of [OPP11] Remark 11.5].** Let c ∈ [w_ν, x) and
r = ρ(x, α) < ω_{m+1}. Then c ∉ J¹(J^ρ_{xα}), or c falls under P.8's ψ-case, without τ′. There are three cases.
- *Case 1: ρ(c, x) ≥ ω_{m+1}.*
  - Then ρ(c, α) = ρ(c, x) (LIT-ρ (b), (c)), and c ∉ Δ′_x = {c < x : ρ(c, x) ≤ r}. This is the ρ-form of Δ′ from
    README §2.2's explicit ψ_b(c) = ⟨ρ(c, b), otp{…}⟩, valid at every η. (Round 18: Lemma 8.5 (a) is written at ℵ_ω.)
  - So ψ_x(c) = ψ_α(c). Both ℓ are > m, and the ψ-case applies.
- *Case 2: ρ(c, x) < ω_{m+1} and lev(c, x) ≤ m.* Then lev(c, α) = m + 1 by (W2). So ℓ(c, x) ≤ m < ℓ(c, α), and the
  e-components differ.
- *Case 3: lev(c, x) = lev(c, α) = m + 1.*
  - Then ℓ := min(K ∖ (m + 1)) ≥ m + 1 is common, and c ∈ pred_ℓ(x) ∩ pred_ℓ(α).
  - Since ρ(x, α) < ω_{m+1} ≤ ω_ℓ, pred_ℓ(x) = pred_ℓ(α) ∩ x. So κ̂_ℓ(c) is a copy position of both that reads c.
  - Because c ∈ [w_ν, w_{ν+1}), (IK^κ) separates the τ-components there. So Φ^ρ(x)(κ̂_ℓ(c)) ≠ Φ^ρ(α)(κ̂_ℓ(c)), and
    the fourth components of F^K differ. ∎

### 1.4 P.13 and P.10

- (a) HOLDS. The levels < δ are cofinal in δ, countably many fibres cover them, and cf δ > ω. So one fibre is cofinal,
  and B(n) ≥ δ. At cf ω the fibres of ℓ are bounded, which is exactly why P.5 works.
- (b) HOLDS per vertex. For the top α, lev(w_ν, α) = n + 1 for limit ν ∈ B_n ([COF] 6.5 (b)). So α's levels on
  pred_d(α) are cofinal in d, and cf d > ω gives a tag fibre cofinal in d.
  - The requirement nb(t) ≥ lev is forced: κ̂_{nb}(ξ) reads ξ only if ξ ∈ pred_{nb}.
  - P.10 (b)'s d (the sup of the first ω_1 star levels) lies in D_bad.
- (c) HOLDS for tags that are functions of (b(ζ), lev). The second sub-bullet's injectivity on the uncountable final
  segment I_c ∩ (b(ζ), δ) is correct.
- (d) is a REMARK, correctly labelled.
- P.13 bounds devices, not Row. The text says so.

### 1.5 Cor P.9A

- README l. 243 defines J* as the successors in (j_0, δ), which has the same form as PORT's J*. The two coincide only
  for the same base, as [OPP10] 10.2A's splitting needs. (This is the point referee I raised at fixed points.)
  - **P4 (fix, round 18).** README §3.3 computes R^ν with J* from ν's base, while PORT's j_0 is a free choice. So
    PORT §1 should say that j_0 is the base 𝔻4 uses at η. That base also fixes J, lev*, H and SCP_δ in W_η.
- T's τ-index ⋃_{b∈J} {b} × ω_{b+1} has size η, so 10.2A's proof is verbatim ([OPP11] Lemma 11.3's argument).
- Prop 10.2's steps use Lemma 7.5 (b), S's λ-strategic closure, README Lemma 2.8 and GUESS Lemma 2.1. None of them is
  specific to ℵ_ω.

HOLDS.

### 1.6 Fixes for PORT (wording)

- **P1.** §0 table row 8 says "≤ m·2", while P.2 (a) says "≤ otp([j_0, m))·2". Both are < ω_{j_0+1}; use P.2's form.
- **P2.** After P.4, state Lemma 12.1. The route endpoint is always in P_m.
  - Add the hypothesis cf δ = ω (round 18).
  - This makes 8.24G's typing of route endpoints explicit: E-type or dead, and never dead at a point of A^ρ, by
    P.7 (b).
  - It also records that injectivity comes from the record, not from disjoint π-ranges.
- **P3 (optional).** Remark 12.2: τ′ can be dropped from F^K, as at fixed points.

## 2. REPLY §3H

- **3H.1.** (D1) makes the step map injective across blocks, so (endpoint, length) determines the position. The
  records are countable. Z(v) has size ℵ_{m−1}, and chains from blocks ≥ m + 1 end in P_m ([OPP11] Lemma 11.1).
  HOLDS.
  - **R1 (nit, round 18).** 3H.1's last bullet says each slot P_v(t), P_v(s, t) has countably many entries. That holds
    for P_v(s, t) only. P_v(t) pairs Z-type addresses with E-addresses of t, so it has ℵ_{m−1} entries. The
    conclusion stands, since ω_1^{ℵ_{m−1}} = ℵ_m is coded into ω_m.
- **3H.2.**
  - (a): 8.8 is used at every level by [FR2] D.4 (referee F2). I did not re-read 8.8's proof; I checked only that
    I_m ⊆ I_{m−1} and 3F.3's lifting are level-free.
  - (b): (iv)'s sup is < ω_{i+1} because θ < ω_{m+1} ≤ ω_{i+1} and ω_{i+1} is regular.
  - (c): □ is absolute, and the cardinals of V* are W_η's.
  - (e): ℵ_m^{<ℵ_m} = ℵ_m.
  - HOLDS.
- **3H.4 (c), (St) at η.** m ∈ I is a successor, not a fixed point, so |C_{α_0} ∩ y*_m| ≤ |m| < ℵ_m. The walk's tail
  is the finite segment [y_μ, y*_m) of the ladder (m = μ + k), and its links are 0 by 8.8 (E) and 8.26A (b). So
  ρ(y*_m, α_0) < ω_m, and ρ(y*_m, w_ν) < ω_m through α_0 → w_0 → w_ν. HOLDS.
- **3H.5.**
  - r′ exists, because P^η × R^{η,τ} adds no sequences of length ≤ η.
  - κ ∈ V_{t*_m}(θ*_m, p*, f*) is witnessed by (r′, α).
  - 8.26B gives β and the task, which ran at a limit stage ν ∈ B_m.
  - lev(x_ν, α) = m + 1, since ν + 1 ≤ ρ(x_ν, α) ≤ ρ(w_{ν+1}, α) < ω_{m+1}.
  - ν ∈ Ar by the domain step.
  - HOLDS.
- **3H.6.** Steps (1)–(7) are 8.26.1D's, with 3G.4 for Clean^W and 3G.5 (a) for 8.24G (with [OPP11] F2's explicit
  address pair). HOLDS.
- **3H.7.** HOLDS for both slots.
  - Slot P^η: the product lemma over W_η[G_P] gives W_η⁺[G_R] = V*[G_S]. S stays λ-strategically closed in V*,
    since R^{η,τ} adds no < λ-sequences. Lemma 2.8 lifts Row's win. Lemma 2.1 keeps a putative Opponent winning
    strategy σ ∈ W_η⁺ winning in W_η⁺[G_R], because every partial play of length < λ lies in W_η⁺.
  - Slot P^η × R^η: the index sets agree (FREE2 X.0's J*_x = D.0's J*), and 10.2A holds at η ([OPP11] 11.3).

## 3. The Opponent's best escape

Inside the reviewed texts there is none: every agreement point of the selected arm has a common address, typed Z or
E with pull-back in J. What is left to the Opponent lies outside them:
- **S4 (commitments).** If README 8.8 / 8.9 (a) failed for F.1's full-block design, some targeted dangerous pair
  would have J_ba ⊄ W for every W ∈ 𝒲_b. The first such move is faulty, and the Opponent wins at once, whatever the
  arms do. This is the one input where a failure would hand the Opponent the game rather than merely leave a gap. It
  is being closed elsewhere.
- **S3 ((Cap^{sel}) at infinite m).** If 8.26A–B failed at some m ∈ I_c, the Opponent would label every top into
  that star level.
- At cf δ > ω: R^{fc} (and R^{nd} at cf ≥ ω_2), as PORT states.

## 4. Steps that might silently use η = ℵ_ω (all checked, none found)

| Suspect step | Where | Why it survives at ℵ_δ (cf ω) / at cf-ω fixed points |
|---|---|---|
| finitely many blocks below m | Z(v), counts | \|m\| ≤ \|δ\| ≤ ℵ_{j_0} ≤ ℵ_{m−1} (P.1 (b)); at fixed points \|m\| < ℵ_m (3H.1 (c)) |
| chains finite | P.4, P.8, 3G.4 | the block index strictly descends (ordinals) |
| countable records | 8.24F | ≤ ℵ_{j_0} records (P.1 (a)), absorbed by ℵ_{m−1}; countable at fixed points (3H.1 (b)) |
| ρ(y*_m, α_0) < ω | 3F.1 (a) | P.2: < ω_{j_0+1}; 3H.4 (c): < ω_m; only < ω_m is used |
| finite walk tail | P.2, 3H.4 (c) | the tail is [y_μ, y*_m) with m = μ + k, finite |
| I_c ∩ b finite | P.3 | otp I_c = ω (cf δ = ω); fails at cf > ω, which is P.10 (b) |
| ω-valued level tag | 3E.8A | replaced by t, T (nodes) and e(ℓ) (first coordinates) |
| n_0(κ) a successor | star level | ρ < ω_λ at limit λ gives ρ < ω_n for some n < λ |
| stage blocks B_n | bookkeeping | ⋃_{n∈J} B_n covers [ω_{j_0}, η), limit stages ω_n + ω·ξ |
| sup of thresholds | 5.5's ĝ, 13.1 (iv) | ω_{i+1} is regular and > \|i\|, θ |
| ζ < β′ in P_m | 8.24B (i) | a parity argument on F^m, level-local |
| □_{ℵ_m}, (M1)–(M4) | 8.26A–B | [EH] §2F, 3H.2 (c), PORT §Q (not reviewed) |
| injectivity of addresses | P.7′ (PORT) | from the records (the blocks are recorded), not from disjoint π-ranges, which fail for [COF] 10.2 |
| route endpoints in P_m | Lemma 12.1 | a cf-ω fact; at cf ω_1 ladder blocks may route into Z, which is harmless |

## §R Referee record

**Round 18** (blind referee a4b8d7fb9582b0387, Claude Opus 5.5, read-only, no web, no code; 1 Jan 2027, about
20:13–20:22 CET). It checked PORT §§0–4, REPLY §3H, GUESS 8.24A–G and 8.26A–D, 8.26.1A–G, REPLY 3F, 3G and 3E.11A–B,
README l. 240–243, §3.3, 2.8, 7.5, 7.10 (b′) and §8.5, COF 6.4–6.5 and 10.2–10.3, FREE2 D.0 and X.0–X.1, OPP10 10.2A
and EHFULL 2F.3. **Nothing FAILS, and it found no silent use of η = ℵ_ω.**

- Lemma 12.1: HOLDS WITH FIX.
  - As first stated it failed at cf δ = ω_1: a ladder block's b_n can be ≤ m − 2.
  - The hypothesis cf δ = ω was added, with the harmless cf-ω_1 behaviour noted.
  - The label was too strong without that hypothesis.
- Remark 12.2: HOLDS. The citation was changed to README §2.2's explicit ψ.
- §1.1: HOLDS. Every figure was checked.
- §1.4: HOLDS.
- §1.5: HOLDS WITH FIX. P4 was added: the two J* coincide only for the same base j_0.
- §2: HOLDS. R1 was added: 3H.1's "countably many entries" is false for P_v(t), but the conclusion stands.
- §4: accurate. Two rows were added (records give injectivity; Lemma 12.1 is a cf-ω fact).
- Labels: no other label is too strong.

**Final verdict: PORT P.9 / P.9A HOLD WITH FIXES (P1, P2, P4; P3 optional); P.13 HOLDS; REPLY §3H HOLDS WITH FIX (R1).**
All fixes were applied by about 20:18 CET.
