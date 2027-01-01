# PORT.md: the reply-layer chain (Row wins 𝔊^{T,W}_η) at non-fixed singulars other than ℵ_ω

*Started viernes 1 ene 2027, 18:48 CET; written from about 19:20 CET. Scope: non-fixed singular η = ℵ_δ, δ > ω. Fixed
points are [RE] §3G's and are not treated here. Labels: PROVED / PROVED modulo X / SKETCH / HOPE. The ℵ_ω proofs are
cited, not redone.*

*Sources.*
- [G] = GUESS.md: §8.24 (8.24A–G), §8.25 (8.25B, 8.25F–G), §8.26 (8.26A, B, D) and §8.26.1 (the
  conventions, 8.26.1A–F).
- [RE] = REPLY.md: 3E.8, 3E.11, 3F, and 3G (the fixed-point port, used as a template).
- [FR] = ../../p1175h/notes/FREE.md (F.1, §5) and [FR2] = ../../p1175h/notes/FREE2.md (T.1–T.2).
- [COF] = ../../p1175h/notes/COF.md (§5, §§6.3–6.5, §10).
- [ADG] = ADG.md §13; [EH] = EHFULL.md; [F16] = IDEAS-FABLE16.md (G1–G8, N2).
- README = ../../p1175h/README.md (§§6–8); [TOWER] = ../../p1175h/notes/TOWER.md §2.

## 0. Results

**(1) Countable cofinality: the chain ports (Theorem P.9).**
- Let η = ℵ_δ be non-fixed with cf δ = ω and δ > ω (ℵ_{ω·2}, ℵ_{δ+ω}, ℵ_{ω_1+ω}, ℵ_{ω_ω}, …). Then [G] Theorem 8.26.1D
  holds at η: Row wins 𝔊^{T,W}_η with fixed moves in W_η[P^η × R^{η,τ}]. This is PROVED modulo 8.26.1D's own inputs
  read at the star levels of η, and modulo [FR] F.4's inputs at ℵ_δ. Of the level-local re-readings of §5:
  - S1 is closed by [EH] §2F;
  - S2 is PROVED in §Q (Lemmas Q.1–Q.2);
  - S3–S4 are treated in [G] §10 (p1175guess), which labels them PROVED (S3 modulo S2).
- G2 is solved at these η, δ ≥ ω_1 included:
  - nodes need no level code: routing tags (P.3–P.4), one bit or one ladder index per block;
  - first coordinates need a *coarse* level, drawn from the countable set K = {j_0} ∪ I_c (P.5–P.6).
- There is exactly one genuinely new computation, the staircase bound: ρ(y*_m, α_0) < ω_{j_0+1} replaces "< ω" (P.2).
- **[RE] 3G.8 (ii)'s conjecture is confirmed at non-fixed η of cf ω** (§3A). The I-tag removes [F16] N2's
  first-coordinate residue, and so does the coarse level P.5, of which the I-tag is one instance.
  - What does *not* carry over from 3G with [FR] F.1's rows is the node side. These rows have no windows: every block
    copies all of pred_b(v). So nodes of level ≤ m are read in every block ≥ m + 1, and they need the routing tags P.3.
    (A windowed non-fixed design is not excluded; it is not pursued.)
- **Conclusion in closing-(A) form** (§3A, Corollary P.9A). [OPP10] Lemma 10.2A and Prop 10.2 transfer to η. So
  Opponent has no winning strategy in README's own W_η⁺ (slot P^η × R^η, unchanged 𝔻4), LH^0(η) holds, and README
  Theorem 7.11 gives the killer of η⁺.
- Nothing is critical any more at the arms of [G] 8.26.1 (P.8). Below w_ν, walk fact (W1′) makes every point of
  level ≥ m + 1 coherent, and the routing sends every point of level ≤ m to a common endpoint.

**(2) Uncountable cofinality: the chain does not port as it stands. What fails is stated exactly (§4).**
- *cf δ = ω_1.* Take the star set I_c of order type ω_1.
  - Nodes port: the routing works, because no limit block of uncountable cofinality is a limit of I_c (P.10).
  - First coordinates leave one residue, R^{fc} (P.11, P.12). It consists of pairs (c, ζ) with c < w_ν, levels
    {m, i} for x and α with i ≤ m − 1, and the second coordinate ζ in a block below i.
  - R^{fc} is small and localised:
    - it is nonempty only if lev(w_ν, x_ν) = m;
    - c ∈ pred_{m−1}(w_ν) ∪ pred_{m−1}(x_ν);
    - ζ lies in the Z-zone;
    - |R^{fc}| ≤ ℵ_{m−1}.
- *cf δ ≥ ω_2.* In addition there is a node residue R^{nd}. It sits at the limit blocks of uncountable cofinality
  that are limits of I_c, and every cofinal I_c has such blocks (P.13 (b)).
- *Obstructions for the devices tried* (P.13 (a)–(c), PROVED; (d) is a remark): no ω-valued tag that is a function of the level (with the
  target block determined by the tag) can replace the level, and no ω-valued routing step exists through a block in
  D_bad. This holds for hybrid-style level tags, telescoped tags (N2) and ladder indices alike. These are limits of
  the devices, not refutations of Row.
- *Corrected (§S).* The condition w_ν <_{m−1} x_ν that P.14 offered never holds at a selected arm: equal folds
  force lev(w_ν, x_ν) = m (S.1). Its repair (Tw) is refuted (REFEREE-FABLE18 §3, cited). **Final form (Theorem S.6,
  Cor S.7):** at every non-fixed singular of uncountable cofinality, (Clean^{fc}) + (Clean^{nd}) ⇒ Row wins ⇒
  LH^0(η), with every other input checked at cf δ > ω (S.4–S.5).
  - The X entry already separates the mixed pairs whose lower level is ≤ j_0 (S.3).
  - Against one Opponent reply, the two clauses are exactly "the window misses the residues" (S.8).
  - No separation by level-determined data exists (S.9).

**Table: ingredient × case → status.** "cf ω" means non-fixed η of countable cofinality other than ℵ_ω.

| # | Ingredient ([G]/[RE] source at ℵ_ω) | What is ℵ_ω-specific | cf ω | cf ω_1 | cf ≥ ω_2 |
|---|---|---|---|---|---|
| 1 | Level tag lev(·, v) in rows and first components (3E.8A, 3E.11A) | ω-valued; uncountably many levels once δ ≥ ω_1 (G2) | nodes: routing P.3–P.4; first coordinates: coarse level P.5–P.6. PROVED | nodes: routing (P.10) PROVED; first coordinates: P.11, residue R^{fc} OPEN | nodes: residue R^{nd} at D_bad OPEN; first coordinates: R^{fc} OPEN |
| 2 | Blocks P_m; block j copies block j − 1 (Lemma 8.1, 8.24A) | index set ω; successor copying only | [FR] F.1 / [COF] 10.2 rows with 8.24A's E-data; limit blocks copy through π_b; chains finite, records of size ≤ \|δ\|. PROVED modulo F.1 | same | same |
| 3 | Counts: Z(v), fold_m, P_v(t), P_v(s, t) (8.24F, 3E.8E, 8.25G) | countable records; \|Z(v)\| ≤ ℵ_{m−1} | P.1 PROVED | P.1 with the slots of Q.4: Q.5 PROVED | same (virtual slots included) |
| 4 | (M)_{ℵ_m}, (M1)–(M4), H_m, b_m, C_m ([EH] §§1–2B) | m an integer | ℵ_m a regular successor for m ∈ I_c ⊆ J*; [TOWER] 2.3 schedules A(ℵ_m); settled by [EH] §2F (2F.1 (M) at every successor θ < η in W_η, W_η[X_{η⁺}] for P^η × R^{η,τ}, W_η⁺; 2F.2 pull-back maps; 2F.3′ counts at |δ| ≤ ℵ_{m−1}). PROVED modulo [EH] 2F.1–2F.3′ (S1 closed) | same (2F.1 (d): uncountable J* covered) | same |
| 5 | ρ-trees <_m, pred_m, ht_m, T_m, LIT-ρ | integer levels | valid at every ordinal level ([COF] 12.8, README 8.7). PROVED (cited) | same | same |
| 6 | □_{ℵ_m}; (In2) = [ADG] 13.1–13.2 | m an integer | only P^η's order-type bound and R's closure mention ℵ_ω; 13.2 is Jensen's □ in L⁻ at every ω_m with README 3.4. PROVED (Q.1–Q.2, S2) | same | same |
| 7 | (In1) = Lemma 8.8 at level m − 1 ([RE] 3F.3) | levels < ω | [FR] §5.1: Lemma 8.8 at every level of J, limits included. PROVED modulo [FR] 5.1 | same | same |
| 8 | Staircase (St): ρ(y*_m, α_0) < ω ([RE] 3F.1 (a), 3E.5″ (c)) | staircase of length ω | P.2 (a): ρ(y*_m, α_0) ≤ otp([j_0, m))·2 < ω_{j_0+1} ≤ ω_{m−1}. PROVED modulo zero links | same | same |
| 9 | [FR] §5 fusion, SCP, Raise, diagonal ladder | SCP_ω; ladder of type ℵ_ω | [FR] F.4 is at ℵ_δ of any cofinality; SCP_δ (e) in W_η (README 6.1, [TOWER] 4.3). PROVED modulo F.4's list | same ([COF] 6.5 handles limits of uncountable cofinality) | same |
| 10 | Pattern tasks, version (E), diagonal choice, late θ* (8.25B, 8.26A–B) | ℵ_ω-sequences of names | η-sequences are not added by P × R; one θ*_m per m ∈ I_c ([FR] 5.6); level-local. S3: [G] §10.3–10.5 (p1175guess) labels it PROVED modulo S2 | same | same |
| 11 | Limit-stage bookkeeping ([RE] 3F's fix) | blocks B_n, n < ω | tasks at stages ω_n + ω·ξ of B_n, n ∈ J. PROVED (verbatim) | same | same |
| 12 | (In3) and (Cap^{sel}) ([RE] 3F.2, [G] 8.26D, 8.26.1B) | through (St) only | verbatim with P.2. PROVED modulo 3F.2's list at η and S1–S3 | same | same |
| 13 | R^{η,τ}, (IK^κ) (3E.11A–B) | τ_v on ⋃_{j≥2} {j} × ω_j | τ_v on ⋃_{b∈J} {b} × ω_{b+1}; legality verbatim. PROVED | same | same |
| 14 | 3E.8G (a), walk facts (W1)–(W2) | none | cofinality-free ([RE] 3G.1). PROVED | same | same |
| 15 | (Clean): Clean^κ, 3E.11D | κ̂ at the exact level | Theorem P.8 (Clean^ρ). PROVED modulo | nodes PROVED; first coordinates PROVED off R^{fc} | nodes PROVED off R^{nd} (Q.6, mixed case only); first coordinates off R^{fc} ∪ R^{nd} (Q.7) |
| 16 | Pull-back 8.24G (3E.8E form) | ℵ_ω counts | with P.1 and P.7. PROVED modulo 8.24G | with Z-slots: Theorem Q.8, Cor Q.9 (a), PROVED off R^{fc} | with Φ^{ρX} and the D_bad stops (Q.6): PROVED off R^{fc} ∪ R^{nd} |
| 17 | Targets T^M, commitments 𝒲 (8.24A, 8.9 (a)) | I = [2, ω); [U] Prop 9.1 | T^M with I_c; 𝒲 from README 8.8/8.9 with every block full (Z = J). S4: [G] §10.6 (p1175guess) labels it PROVED | same | same |
| 18 | Window bound \|J_{xα}\| ≤ ℵ_m (8.24B (iii)) | F.1 (b) at ℵ_ω | [FR] F.1 (b) at ℵ_δ (needs m ≥ j_0) with 8.24B (i)'s parity. PROVED modulo F.1 and (M1) | same | same |
| 19 | Star level, labels (8.26.1 conventions) | I_c = [3, ω), n(κ) = max(3, n_0 + 1) | n(κ) = min{m ∈ I_c : m ≥ n_0(κ) + 1}. PROVED (definitional) | same, with otp I_c = ω_1 | same |
| 20 | Transfer to W_η[P^η] and W_η⁺ ([FR] F.3 (c), F.8 (b); closing (A) = [OPP10] 10.2A, 10.2) | cf ω | [FR2] T.1–T.2 (b) at every cofinality; closing (A) at η by Cor P.9A. PROVED modulo [OPP10] 10.2's list read at η | Cor S.7 (conditional, as row 21) | same |
| 21 | The composed Row win (8.26.1D) | all of the above | **Theorem P.9: PROVED modulo the listed inputs** | Theorem S.6: PROVED modulo (Clean^{fc}) and S.5's list | Theorem S.6: PROVED modulo (Clean^{fc}), (Clean^{nd}) and S.5's list |

## 1. Setting

- *The cardinal.* η = ℵ_δ is singular and non-fixed (δ a limit, δ < η), with base j_0: j_0 is 1 or a successor,
  and |δ| ≤ ℵ_{j_0} ([COF] §10 (β1)).
  - (OPP12 fix P4.) j_0 is taken to be the base that README's 𝔻4 uses at η: README §3.3 computes R^ν with J* from
    ν's base, and that base also fixes J, lev*, H and SCP_δ in W_η. Cor P.9A's splitting R^η / R^{η,τ}
    ([OPP10] 10.2A) needs PORT's J* to coincide with README's, so j_0 is not a free choice there.
  - J = [j_0, δ), and J* is the set of successors in (j_0, δ).
  - I_m = (m, δ), and n_0(κ) is the least n ∈ J with κ < ω_n. It is j_0 or a successor.
- *Indexing.* I use [COF]'s indexing, as [FR] and [RE] 3G do. There is a base block P_0 of size ℵ_{j_0} with Φ ≡ 0,
  and blocks P_b (b ∈ J) of size ℵ_{b+1}, identified with ω_{b+1}.
  - [G] §8.24 and [RE] 3E.8 use [F]'s indexing, in which their block j is P_{j−1} here.
  - So for a star level m, the E-blocks are P_m (the datum F^m, with b_m, C_m and H_m on ω_{m+1}) and P_{m−1}
    (the slice σ^m). Blocks "≥ m + 2" in [G]/3E.8 are blocks ≥ m + 1 here.
- *Levels.* lev(u, v) is the least i ≥ 1 with ρ(u, v) < ω_i. It is 1 or a successor. pred_b(v) = {ξ < v :
  ρ(ξ, v) < ω_b} and ht_b(v) = otp pred_b(v) < ω_{b+1}.
  - ξ ∈ pred_b(v) iff lev(ξ, v) ≤ b.
  - For ξ ∈ pred_b(v): pred_b(ξ) = pred_b(v) ∩ ξ, so ξ is the ht_b(ξ)-th element of pred_b(v) ([F] 4.1 (ii),
    [COF] 5.1 (ii), valid at every ordinal level).
  - Write κ̂_b(ξ) for the coordinate ht_b(ξ) of P_b.
- *Base rows.* Φ^0 is [FR] F.1's map with I = J* and 8.24A's E-data: E^i_v = ⟨F^i_v, σ^{i+1}_v⟩, with F^i := 0
  unless i ∈ I_c and σ^{i+1} := 0 unless i + 1 ∈ I_c.
  - Upper positions carry 2·⟨d^b_ζ(v), E^b_v(ζ)⟩.
  - Copy positions of P_b are ζ ≤ ht_b(v) ([COF] 5.2, [FR] F.1). For ζ < ht_b(v) the position reads ξ^{v,b}_ζ, the
    ζ-th element of pred_b(v). The *self point* ζ = ht_b(v) reads v itself; put lev(v, v) := 0, as in 3E.8A.
    (OPP13 fix N1.) Only the self point's parity is used: its value is odd, since it is a copy position
    ([COF] 5.2's copy clause). Its source differs between the texts ([COF] 5.2 reads π_i(0); here the source is
    π_b(ρ̄(v, v)), with ρ̄(v, v) ≥ 1). PORT fixes the latter, for Φ^0 and Φ^ρ alike; nothing depends on the choice.
  - The base copy value is 2·Φ^0(v)(π_b(ρ̄(ξ, v))) + 1 ([COF] 5.2 / 10.2; π_b is an injection ω_b → P_{<b}, the
    identity into P_{b−1} when b is a successor). F.1 leaves the copy clause unchanged, so there is no E-datum on
    copy positions in Φ^0.
  - The E-tag on copy positions ([ADG] 11.2, read on all of ω_{i+1}) is a 3E.8A-style tag. It enters with Φ^ρ
    (Definition P.3).
  - (Referee fix, item 5.)
- *Star set.* I_c ⊆ J* is cofinal in δ and satisfies:
  - (I1) m − 1 ∈ J* for m ∈ I_c (so m ≥ j_0 + 2 and ℵ_{m−1} is regular);
  - (I2) otp(I_c) = cf δ.

  I_c is definable in L from δ and goes into x, as in [RE] 3G.2. The star level is n(κ) = min{m ∈ I_c :
  m ≥ n_0(κ) + 1}, so κ < ω_{n_0(κ)} ≤ ω_{m−1}.
- *First-coordinate injections* (OPP13 fix, choice of ψ). ψ is fixed to README §2.1's explicit
  ψ_b(c) := ⟨ρ(c, b), otp{c′ < c : ρ(c′, b) = ρ(c, b)}⟩ (coded into η). It is ρ-definable from ⟨C_γ : γ ≤ b⟩, and
  CI_η for it (ψ_b injective, |Δ′(b, r)| ≤ |r| + ℵ0, ψ_a = ψ_b off Δ′(b, ρ(b, a))) is [OPP13] Lemma 13.2, from
  LIT-ρ (a)–(c) only, and only for this ψ. It replaces [E] 8.2 wherever PORT cites CI_η.
- *Model and fusion.* V*_η = W_η[P^η × R^{η,τ}] in 𝔻4 over L⁻.
  - R^{η,τ} has entries (⟨π_m(v)⟩_{m∈J*}, τ′_v: v → ω, τ_v: ⋃_{b∈J} {b} × ω_{b+1} → ω) ([RE] 3E.11A at η).
  - The fusion is [FR] §5.4 at ℵ_δ, with the conventions of [G] 8.26.1:
    - pattern tasks (2, m, k, f, β, ȷ̄), version (E);
    - every task at a limit stage, with null attaches at successors ([RE] 3F's fix);
    - the staircase of [FR] 5.2 with 8.26A at the levels m ∈ I_c;
    - the top's tags chosen last by (IK^κ).
  - It gives the ladder ⟨w_ν : ν < η⟩ = C_α, and arms x = x_ν ∈ (w_ν, w_{ν+1}) at limit stages ν ∈ Ar ∩ B_m with
    w_ν <_m x and lev(x, α) = m + 1.
- *Walk facts* ([RE] 3G.1 (W1)–(W2), PROVED there, free of cofinality and design). For such ν, x and every c < w_ν:
  ρ(c, α) = ρ(c, w_ν) and ρ̄(c, α) = ρ̄(c, w_ν). If ρ(c, x) or ρ(c, w_ν) is ≥ ω_m, the two are equal.
- **(W1′)** [PROVED from (W1) and 3E.8G (a)]. For c < w_ν, lev(c, x) ≥ m + 1 iff lev(c, α) ≥ m + 1. In that case
  ρ(c, x) = ρ(c, α), ρ̄(c, x) = ρ̄(c, α), and (as a first coordinate) ψ_x(c) = ψ_α(c).
  - The node part is (W1) with ρ̄. The first-coordinate part is 3E.8G (a)'s ρ-form: an incoherent first coordinate
    below w_ν has ρ(c, α) ≤ ρ(w_ν, x) < ω_m.

## 2. What uses η = ℵ_ω, and the change (countable cofinality)

Each item names the ℵ_ω step, the place where ℵ_ω enters, and what replaces it at η.

- **Levels m < ω and ω-valued level tags** (3E.8A, 3E.11A, 8.25F). The copy value carries i = lev(ξ, v), and the
  first component carries lev(c, a), inside an ω-valued code. At δ ≥ ω_1 this fails ([F16] G2).
  - *Change:* the rows Φ^{ρK} of P.3 and P.5.
  - For countable δ one may instead keep 3E.8A verbatim, with an injection J → ω in the level slot. P.3/P.5 cover
    both cases.
- **Blocks P_m and copying from P_{m−1}** (Lemma 8.1, 8.24A, 3E.8C "standard step to P_{j−1}").
  - *Change:* [FR] F.1's blocks. Limit blocks copy through π_b into an arbitrary earlier block. The standard step is
    ζ ↦ π_b(ρ̄(ξ, v)), and chains still descend strictly in the block index, so they are finite.
  - A chain record (the finite sequence of blocks and step kinds) is one of ≤ |δ| + ℵ0 ≤ ℵ_{j_0} records, not
    countably many. P.1 absorbs this.
- **ℵ_m-counts** (8.24F, 3E.8E, 8.25G). They use ℵ_{m−1}-sized zones and countable records.
  - *Change:* P.1 (records ≤ ℵ_{j_0} < ℵ_{m−1}, and |P_{<m−1}| ≤ |δ|·ℵ_{m−1}).
- **(M)_{ℵ_m} rows** ([EH] (M1)–(M4), 8.24A–B). At η the star levels m ∈ I_c are successor ordinals ≥ j_0 + 2, so
  ℵ_m is a regular successor.
  - H_m is the graph of Q(ℵ_m) on ω_{m+1} = ℵ_m⁺, and A(ℵ_m) is scheduled in F_{ℵ_m} ([TOWER] 2.3, at every
    successor σ).
  - [EH] §0 states (M)^club_{ℵ_m} and (Club-χ)(H_m) "for every m ≥ 1, in every model from F_{ℵ_m} on. This includes
    W_η, W_η[P^η × R^η], W_η⁺". The argument uses only the profiles of the later pieces.
  - *Update 19:40 (coordinator's port note from p1175ehfull): S1 is closed by [EH] §2F, refereed.*
    - 2F.1 gives (M1) and (M2) (club, set-valued, (M^{<ω}), (M^Ω) with |F| < θ) at every successor θ < η; (M3) is
      2F.0 (fix 1), and (M4) is 2F.2. All of them hold
      in W_η, W_η[X_{η⁺}] (P^η × R^{η,τ} included) and W_η⁺.
    - 2F.2 shows that the pull-back maps read one level and s(v) only, so uncountably many levels are harmless on the
      (M)-side.
    - 2F.3 is the count. 2F.3′ is stated for 3E.8C's addresses. For P.7′'s addresses, 2F.3's (S1) and (S2) follow
      from two facts:
      - P.1 (a): there are ≤ |δ| + ℵ0 ≤ ℵ_{j_0} ≤ ℵ_{m−1} records;
      - P.7′'s injectivity: given v, an address determines the point, with at most one κ̂-branch per endpoint.

      The lowering rule at limit blocks that 2F.3′ asks for is P.3's route and [FR] F.1's π_b.
    - The equality of addresses for x and α that 2F.3″ flags is supplied by P.8.
    - (S0) of 2F.3 is P.1 (b): my Z(v) is [F]'s Z(v) translated to COF indexing, with |P_{<m−1}| ≤ ℵ_{m−1}.
    - [EH] also allows any successor star level m ≥ 2 with ℵ_{m−1} singular. My (I1) is a harmless restriction.
- **ρ-trees T_m, <_m, pred_m, ht_m.** These are valid at every ordinal level ([COF] 12.8; README Lemma 8.7's note on
  [F] 4.1). No change.
- **□_{ℵ_m} and (In2)** ([ADG] 13.1–13.2). 13.1 is level-local: the R-part is a union of < ℵ_{m+1} conditions, and
  the ladder has type ≤ ω_m < η. 13.2 is Jensen's □ in L at ℵ_m, preserved by 𝔻4's cardinal preservation
  ([TOWER] 2.4).
  - Scope item S2: PROVED in §Q (Lemma Q.1 = 13.1 at η for every ordinal 1 ≤ m < δ; Lemma Q.2 = 13.2 at η).
- **[FR] §5 fusion.** It is already written at ℵ_δ, for any cofinality ([FR] Theorem F.4, §5.6's table). So are:
  - the staircase of length δ with limit tops y_λ;
  - the diagonal ladder of type ℵ_δ;
  - Raise = [COF] 10.3;
  - SCP_δ (e) in W_η (README Lemma 6.1, Cor 6.2; [TOWER] 4.3).

  No change.
- **Late θ*, pattern tasks, the diagonal system** (8.25B, 8.26A, 8.26B, 8.26.1B). These are level-local at m.
  - "Decide ⟨Ṗ^m_α⟩, an ℵ_ω-sequence" becomes an η-sequence. P^η × R^{η,τ} adds none ([FR] F.3 (b), 3E.11B).
  - θ*_m is chosen per m ∈ I_c, independently ([FR] 5.6, "chromatic choice").
  - Scope item S3 (SKETCH): 8.26A–B re-read at infinite m.
- **The staircase bound (St)** ([RE] 3F.1 (a): ρ(y*_m, α_0) < ω). This is the one place where the length ω of the
  staircase is used. *Change:* P.2.
- **Limit-stage bookkeeping** ([RE] 3F, "Fix"). This is verbatim, with tasks at the stages ω_n + ω·ξ of B_n for
  n ∈ J ([RE] 3G.6 records the same).
- **(In3) / capture in the <_m-cone** ([RE] 3F.2, [G] 8.26D). Its steps (1)–(8) are level-local. Step (1) uses
  3F.1 (b), which follows from P.2. *Change:* none beyond P.2.
- **(Clean)** (3E.8D–E, 3E.11D). This is where the exact level is read. *Change:* Theorem P.8, with no critical
  points at all.
- **Targets and commitments** (8.24A's T^M, 8.9 (a)).
  - T^M_η := {b < a : {b, a} ∈ H, lev(b, a) = m + 1 for some m ∈ I_c, π_m(b), π_m(a) ∈ C_m,
    {π_m(b), π_m(a)} ∈ H_m}.
  - The commitments 𝒲 are README Prop 8.8 / Cor 8.9 (a), (b) for the design in which every block is full (Z = J,
    base P_0). Their proof uses only the block structure and the copy map.
  - Scope item S4 (SKETCH): 8.8's proof was written for fixed points; I checked its recursion for full blocks only.
- **Transfer.** [FR2] T.1–T.2 (b) give the passage to W_η⁺ at every cofinality. The X-slot question (README's
  P^η × R^η against R^{η,τ}) is 8.26.1F's closing (A) or (B), unchanged.

## 3. The new statements (countable cofinality, and the parts valid at all cofinalities)

**Lemma P.1 (counts at ℵ_δ) [PROVED; GCH in V*_η by [FR] F.3 (b) / Lemma 7.5 (b); m ∈ I_c].** Fix m ∈ I_c and a vertex v.
- (a) Chain records are finite sequences of (block, step kind). There are ≤ |δ| + ℵ0 ≤ ℵ_{j_0} of them.
- (b) Let Z(v) = P_0 ∪ P_{<m−1} ∪ (P_{m−1} ∩ [0, ht_{m−1}(v)]). Then |Z(v)| ≤ ℵ_{j_0} + |δ|·ℵ_{m−1} + ℵ_{m−1} = ℵ_{m−1}.
  There are ≤ ℵ_{m−1} Z-type addresses, and ≤ ℵ_{m−1} first-coordinate Z-slots (Zc, ht_{m−1}(c)), c ∈ pred_{m−1}(v)
  (used in §4 only).
- (c) fold_m(v) has ≤ ω_m · ℵ_m^{ℵ_{m−1}} = ℵ_m values. P_v(t) has ≤ ℵ_{m−1} slots with ω_1 values, hence ℵ_m
  possible values, coded into ω_m. P_v(s, t) has ≤ ℵ_{j_0} slots, hence ≤ ℵ_{j_0+1} ≤ ℵ_m values. Restricted patterns
  on Ω(J_{βθ*}) with |J| < ℵ_m number ℵ_m^{<ℵ_m} = ℵ_m.

*Proof.*
- (a) δ^{<ω} has size |δ| + ℵ0, and |δ| ≤ ℵ_{j_0}.
- (b) Blocks P_b with b < m − 1 have b + 1 ≤ m − 1. So |P_b| ≤ ℵ_{m−1}, and there are ≤ |δ| ≤ ℵ_{j_0} ≤ ℵ_{m−1} of them
  (m − 1 ≥ j_0 + 1). ht_{m−1}(v) < ω_m. |pred_{m−1}(v)| ≤ ℵ_{m−1} (LIT-ρ (a)). Addresses are (endpoint, record), so
  by (a) their number is ≤ ℵ_{m−1}·ℵ_{j_0}.
- (c) The slot names lie in a fixed set of size ℵ_m: endpoints in P_0 ∪ P_{≤m−1}, records, and heights < ω_m.
  - Partial functions with domain of size ≤ ℵ_{m−1} from a set of size ℵ_m into ω_1 number ℵ_m^{ℵ_{m−1}} = ℵ_m under
    GCH, since ℵ_m is regular (m is a successor) and ℵ_{m−1} < ℵ_m.
  - P_v(s, t): the slots are pairs of records attached to two fixed endpoints, so there are ≤ ℵ_{j_0} of them, and
    ω_1^{ℵ_{j_0}} = ℵ_{j_0+1} ≤ ℵ_{m−1}.
  - Patterns: ℵ_m^{<ℵ_m} = ℵ_m for ℵ_m regular under GCH. ∎

**Lemma P.2 (the staircase interface at ℵ_δ; replaces [RE] 3F.1 (a)) [PROVED modulo the zero links: ρ(y*_k, y*_{k+1}) = 0
for k, k + 1 ∈ J and ρ(y_λ, y*_λ) = 0 at limit levels λ].** The zero links are 3F.1 (d) for the levels in I_c and
[FR] 5.2's "Lemma 8.8 gives ρ(y_0, y*) = 0 at each level" for the others (limit levels are never in I_c). For every
m ∈ I_c:
- (a) ρ(y*_m, α_0) ≤ otp(C_{α_0} ∩ y*_m) ≤ otp([j_0, m))·2 < ω_{j_0+1} ≤ ω_{m−1};
- (b) ρ(y*_m, w_ν) < ω_{j_0+1} for every limit stage ν, and ρ(y*_m, α) < ω_{j_0+1}.

So 3F.1 (b), (c) hold: y*_m <_m w_ν and y*_m <_m α, with room to spare. Hence 3F.2 step (1) and step (7) hold at η.

*Proof.*
- (a) C_{α_0} = {y*_n : n < δ} ∪ {y_λ : λ < δ limit} ([COF] 6.4's limit rule), and y*_m ∈ C_{α_0}.
  - In the walk formula, min(C_{α_0} ∖ y*_m) = y*_m contributes ρ(y*_m, y*_m) = 0.
  - The staircase levels run over J = [j_0, δ) ([COF] §10, [FR] 5.2). Write m = μ + k with μ = j_0 or a limit
    > j_0, and k ≥ 1. The tail terms are ρ(ζ, y*_m) for ζ in {y_μ, y*_μ, …, y*_{m−1}} (or {y*_{j_0}, …, y*_{m−1}}
    if μ = j_0). By LIT-ρ (b) along the chain, each is ≤ the max of the links, which is 0.
  - C_{α_0} ∩ y*_m ⊆ {y*_n : j_0 ≤ n < m} ∪ {y_λ : λ ≤ μ limit}, of order type ≤ otp([j_0, m))·2. Its cardinality
    is ≤ |δ| + ℵ0 ≤ ℵ_{j_0}, so the order type is < ω_{j_0+1}. And ω_{j_0+1} ≤ ω_{m−1} by (I1).
  - This is [COF] 6.4's computation with the links 0 in place of < ω_{j+2}.
- (b) As in 3F.1 (b), (c): ρ(α_0, w_0) = 0 (the attach at p_0), and ρ(w_0, w_ν) = 0 = ρ(w_0, α), because w_0 =
  min C_{w_ν} = min C_α. Apply LIT-ρ (b) twice. ∎

**Definition P.3 (routing tags; replaces the level entry and the T-tag of 3E.8A / 3E.11A for nodes).**
- *Ground data.* For every limit b ∈ J, put:
  - s_b := sup{m + 1 : m ∈ I_c ∩ b}, or j_0 if I_c ∩ b = ∅, if I_c ∩ b is bounded in b;
  - a fixed increasing cofinal ladder ⟨b_n : n < ω⟩ ⊆ J ∩ b, if I_c ∩ b is cofinal in b and cf b = ω.

  Put D_bad := {b ∈ J limit : I_c ∩ b cofinal in b, cf b > ω}.
- *Tag, next block, T-value.* At a copy position ζ of v in P_b, with ξ = ξ^{v,b}_ζ and L = lev(ξ, v) ≤ b, define the
  tag t ∈ ω and the next block nb ∈ b ∪ {⊥}:
  - b a successor > j_0: t = [L = b]; nb = b − 1 if t = 0 (then L ≤ b − 1 and b − 1 ∈ J), and nb = ⊥ if t = 1;
  - b = j_0: t = 0, nb = ⊥;
  - the self point ζ = ht_b(v) (which reads v, with lev(v, v) = 0): t = 0, nb = ⊥, T = 0 (referee fix, item 3);
  - b a limit with I_c ∩ b bounded in b: t = [L ≤ s_b]; nb = s_b if t = 1, and ⊥ otherwise;
  - b a limit with a ladder: t = the least n with L ≤ b_n (it exists, since L < b); nb = b_n;
  - b ∈ D_bad: t = 0, nb = ⊥.

  Then T_v(b, ζ) := Φ^ρ(v)(κ̂_{nb}(ξ)) if nb ≠ ⊥, and 0 otherwise.
- *The rows Φ^ρ.* Upper positions are as in Φ^0. Copy positions carry

  R^ρ_b(v)(ζ) = 2·⟨Φ^ρ(v)(π_b(ρ̄(ξ, v))), E^b_v(ζ), t, T_v(b, ζ), τ_v(b, ζ)⟩ + 1.
- *Well-definedness.*
  - nb < b, so the recursion on the block index is well founded.
  - If nb ≠ ⊥ then L ≤ nb, so ξ ∈ pred_{nb}(v). Then κ̂_{nb}(ξ) = ht_{nb}(ξ) < ht_{nb}(v) is a copy position of v in
    P_{nb} that reads ξ again.
  - Every entry is ω-valued, and the 5-code is injective. The tags depend only on ⟨C_γ : γ ≤ v⟩ and ground
    parameters, so (M4) / [EH] 2B.1 apply.
- At cf δ = ω, D_bad = ∅ and no ladders are needed: I_c has order type ω, so I_c ∩ b is finite for b < δ.

**Lemma P.4 (routing) [PROVED].** Let m ∈ I_c, and let x < α be vertices with ρ(x, α) < ω_{m+1}. Let ζ be a copy
position of both in a block b ≥ m + 1, reading the same node ξ for both, with L_x = lev(ξ, x) ≤ m and
L_α = lev(ξ, α) ≤ m. Suppose Φ^ρ(x)(ζ) = Φ^ρ(α)(ζ), and that the route below does not reach a block of D_bad ∩ (m, δ).
Then there are blocks b = d_0 > d_1 > ⋯ > d_k with d_{k−1} ≥ m + 1 > m ≥ d_k, common to x and α, such that:
- every κ̂_{d_i}(ξ) is a copy position of both that reads ξ;
- Φ^ρ(x) and Φ^ρ(α) agree at all of them.

So κ̂_{d_k}(ξ) ∈ A^ρ ∩ P_{≤m} is a common endpoint, and ξ ∈ pred_{d_k}(x) ∩ pred_{d_k}(α).

*Proof.* Induction along the route.
- Suppose ζ_i = κ̂_{d_i}(ξ) (ζ_0 = ζ) is a copy position of both in P_{d_i}, d_i ≥ m + 1, with equal values.
- Both values are odd, and the 5-code is injective. So the tags agree, and by the definition of nb (a function of
  d_i and t) the next blocks agree. The T-values agree too.
- *No stop above m.*
  - At a successor d_i ≥ m + 1, t = 1 would mean L = d_i > m.
  - At a limit d_i with I_c ∩ d_i bounded: m ∈ I_c ∩ d_i, so s_{d_i} ≥ m + 1 > L_x, L_α, and t = 1 for both.
  - At a limit with a ladder there is no stop.
  - d_i ∉ D_bad by hypothesis. (d_i = j_0 ≤ m is excluded since d_i ≥ m + 1.)
- So nb = d_{i+1} ≠ ⊥, with L_x, L_α ≤ d_{i+1}. By Definition P.3, κ̂_{d_{i+1}}(ξ) is a copy position of both reading
  ξ, and equal T-values mean agreement there.
- The blocks decrease strictly, so the route reaches a first block d_k ≤ m after finitely many steps. ∎

*Remark.* Only the case "both levels ≤ m" is needed at the arms of §1, by (W1′). The same induction shows that if
one level is m + 1 (resp. ≥ m + 2), both are. The route stays ≥ that level and stops at a successor block (by
tag 1) or at a bounded-limit block (by tag 0, i.e. L > s_b). So the tag forces it on the other side. This is N2's separation, extended to limit blocks. It is
not used below.

**Lemma P.4A (route endpoints; [OPP12] Lemma 12.1) [PROVED from Definition P.3 and P.4's proof; cf δ = ω only].**
Let cf δ = ω (so no ladder block occurs, P.10 (c)) and m ∈ I_c. Every P.4 route from a block b ≥ m + 1, for a node
of levels ≤ m for x and for α, has its first block ≤ m equal to m. So node routes end in P_m (E-typed or dead, and
never dead at a point of A^ρ, by P.7 (b)), never in Z(v).

*Proof.* Let d ≥ m + 1 be a route block. If d is a successor, its tag is 0 (L ≤ m < d), so nb = d − 1 ≥ m. If d is a
limit, then I_c ∩ d is bounded in d (no ladder block at cf ω, and D_bad = ∅), m ∈ I_c ∩ d, so s_d ≥ m + 1 > L and
the tag is 1, with nb = s_d ≥ m + 1. So each step from a block ≥ m + 1 lands in a block ≥ m, and the first block ≤ m is m. ∎

*Remarks.* (i) Addresses stay injective through P.7′'s records (which contain the blocks), not through disjoint
π-ranges: [COF] 10.2's π_{b+1} is the identity onto P_b, so the π-ranges are not disjoint. (ii) At cf δ = ω_1 the
lemma fails, harmlessly: at a ladder block b (a limit point of I_c with cf b = ω), nb = b_n for the least n with
L ≤ b_n, which can be ≤ m − 2, so a route can end in Z(v). Clean^ρ's first clause and 8.24G's (Z, ·) cases allow
a Z-type endpoint in A^ρ, and the count goes through the records. (Used in §R.)

**Definition P.5 (first components with a coarse level; cf δ = ω).**
- Let K := {j_0} ∪ I_c. It is countable, because otp I_c = ω. Fix an injection e: K → ω in L.
- For c < a let ℓ(c, a) := min(K ∖ lev(c, a)). It exists because I_c is cofinal and lev(c, a) < δ. Then
  lev(c, a) ≤ ℓ(c, a), so c ∈ pred_ℓ(a).
- Put

  F^K_a(c) := ⟨Φ^0(a)(ψ_a c), Φ^ρ(a)(ψ_a c), e(ℓ(c, a)), Φ^ρ(a)(κ̂_{ℓ(c,a)}(c)), τ′_a(c)⟩,

  and z^{ρK}_a(c, ζ) := ⟨F^K_a(c), Φ^ρ(a)(ζ)⟩. The ψ_a are CI_η's injections (§1: README §2.1's explicit ψ, CI_η by [OPP13] Lemma 13.2).
- Write Φ^{ρK} for the pair (Φ^ρ, F^K). A^ρ and J^ρ denote its agreement sets and windows.

**Lemma P.6 (the coarse level separates) [PROVED].** For m ∈ I_c: lev(c, a) ≤ m iff ℓ(c, a) ≤ m. If
ℓ(c, x) = ℓ(c, α) = ℓ ≤ m, then κ̂_ℓ(c) is the same coordinate for x and α, it lies in P_ℓ ⊆ P_{≤m}, and c is
recovered from (ℓ, ht_ℓ(c)) inside pred_ℓ(x) and inside pred_ℓ(α).

*Proof.*
- m ∈ K, so lev ≤ m gives ℓ ≤ m. Conversely lev ≤ ℓ.
- κ̂_ℓ(c) = ht_ℓ(c) depends only on c and ℓ.
- c ∈ pred_ℓ(v) for both v, and c is the ht_ℓ(c)-th element of pred_ℓ(v) ([F] 4.1 (ii)). ∎

[RE] 3G.2's I-tag (n, ε) is an equivalent choice of coarse level, with K = {m_n, m_n + 1}. P.5 needs only m ∈ K.

**Lemma P.7 (nothing is lost) [PROVED from [FR] F.1 and the proof of [RE] 3E.8B].**
- (a) A^ρ ⊆ A^0 and J^ρ ⊆ J^0, where A^0, J^0 are the agreement sets and windows of Φ^0 with first components
  ⟨Φ^0(a)(ψ_a c)⟩. Hence:
  - [FR] F.1 (a), (b) hold for Φ^{ρK}, in particular |J^ρ_{xα}| ≤ ℵ_m for (x, α) ∈ T^M_η of level m + 1 (F.1 (b),
    using m ≥ j_0, with |S_{xα}| < ℵ_m by 8.24B (i)'s parity argument and (M1));
  - commitments containing J^0 contain J^ρ;
  - T^M_η, the pinning fold and 8.24C (at the levels m ∈ I_c, which are the only ones T^M_η uses; F^m = 0 off I_c)
    are unchanged.
- (b) For (x, α) ∈ T^M_η of level m + 1, with β′ < θ′ the values π_m(x), π_m(α) in increasing order:
  - every ζ ∈ A^ρ ∩ P_m has ζ < β′ and b_m(ζ) ∈ J_{β′θ′};
  - every ζ ∈ A^ρ ∩ P_{m−1} with ζ < ω_m has (0, ζ) ∈ J_{β′θ′}.

  Both hold below the heights included.

*Proof.*
- (a) Use a tuple code with ⟨a, …⟩ ≥ a (iterated Cantor pairing). Define a decoder p: ω → ω by recursion on the
  value: p(2n) = 2n and p(2·⟨a, e, t, T, n⟩ + 1) = 2·p(a) + 1, as in 3E.8B and 3E.11C. Since
  a ≤ ⟨a, …⟩ < 2·⟨a, …⟩ + 1, p is well defined.
  - p(Φ^ρ(v)(ζ)) = Φ^0(v)(ζ) for all v and ζ, by induction on the block. Upper values are identical, and copy values
    decode to Φ^0's copy values 2·Φ^0(v)(source) + 1. (Referee fix, item 5: F.1's copy clause carries no E.)
  - So equal Φ^ρ-values give equal Φ^0-values. F^K contains Φ^0(a)(ψ_a c).
  - p is a function on values, not on coordinates. So it does not need to know the source block, which at a limit
    block may be any earlier block.
- (b) This is [RE] 3E.8B (ii)'s proof, read on Φ^ρ's own values. The E-tag sits on every position of P_m and P_{m−1},
  on the upper ones through Φ^0 and on the copy ones through Φ^ρ's second component. 8.24B (i), (ii) are
  level-local. ∎

**Definition P.7′ (addresses and Clean^ρ at a star level m ∈ I_c).** Fix a vertex v.
- *Positions.* Take ζ in a block b ≥ m + 1, below v's height there, with ξ = ξ^{v,b}_ζ.
  - If lev(ξ, v) ≥ m + 1: a standard step to π_b(ρ̄(ξ, v)).
  - If lev(ξ, v) ≤ m: the route of P.3 from b; its endpoint is κ̂_{d}(ξ) in the first route block d ≤ m.
  - Continue while in a block ≥ m + 1 below the height. Stop in P_0 ∪ P_{≤m}, above a height, or at a route stop ⊥
    above m (which cannot happen off D_bad, by P.4's proof).
  - addr_v(ζ) = (endpoint, record). For ζ ∈ P_0 ∪ P_{≤m}, addr_v(ζ) = (ζ, ∅).
- *First coordinates.* If ℓ(c, v) ≤ m: addr_v(c) = (ℓ, κ̂, κ̂_ℓ(c)). If lev(c, v) ≥ m + 1: addr_v(c) = (ψ, addr_v(ψ_v c)).
- *Injectivity.* Given v, a standard step is inverted by π_b^{-1}, then ρ̄(·, v)^{-1}, then ht_b. A route step is
  inverted by the node: it is the element of pred_d(v) of height ht_d(ξ). The record contains the blocks. ψ_v is
  injective.
- *Types.* These are as in 3E.8E, in the present indexing:
  - an endpoint in Z(v) is Z-type;
  - an endpoint q ∈ P_{m−1} above ht_{m−1}(v) is E-type with pull-back (0, q);
  - an endpoint q ∈ P_m is E-type with pull-back b_m(q) if b_m(q) ∈ D_{π_m(v)}, and dead otherwise;
  - any other endpoint is dead.
- **Clean^ρ(x, α)** (the same as [RE] 3G.3′'s Clean^W) holds iff:
  - every ζ ∈ A^ρ in a block ≥ m + 1 has addr_x(ζ) = addr_α(ζ), with all chain points and the endpoint in A^ρ;
  - every c ∈ J¹(J^ρ_{xα}) has addr_x(c) = addr_α(c), with the intermediate points and the endpoint in A^ρ.

**Theorem P.8 (Clean^ρ at the arms; replaces 3E.8D–E and 3E.11D) [PROVED modulo (W1)–(W2) ([RE] 3G.1), 3E.8G (a),
3E.11B (b) at η, P.4, P.6, [FR] F.1 (the d-separation above the heights), and the 5-code injectivity].** Let
cf δ = ω. Work in V*_η with the fusion and (IK^κ) of §1 and the rows Φ^{ρK}. Let m ∈ I_c, let ν ∈ Ar ∩ B_m be a limit,
let x = x_ν with w_ν <_m x, and let (x, α) ∈ T^M_η. Then r ⊩ Clean^ρ(x, α).

*Proof.* r decides the walk data below α, the entries of x and α, and the τ-values. The argument holds in every
extension containing r, as in 3E.11D.
- *Positions.* Let ζ ∈ A^ρ lie in a block b ≥ m + 1.
  - Above both b-heights, d^b_ζ separates x and α. They are H_b-adjacent with lev* = m + 1 ≤ b ([FR] F.1's first
    bullet). Between the heights, parity separates. So ζ is below both heights.
  - ρ(x, α) < ω_{m+1} ≤ ω_b, so x <_b α and pred_b(x) = pred_b(α) ∩ x. The node ξ read at ζ is the same for both.
  - ξ ≤ x < w_{ν+1}, where ξ = x exactly at x's self point ζ = ht_b(x), at which α reads x. If ξ ∈ [w_ν, w_{ν+1})
    (the self point included), then τ_α(b, ζ) ≠ τ_x(b, ζ) by (IK^κ), so the copy values differ, contradicting
    ζ ∈ A^ρ. So ξ < w_ν. (Referee fix, item 6.)
  - By (W1′), either both levels are ≥ m + 1, or both are ≤ m.
    - Both ≥ m + 1: ρ̄(ξ, x) = ρ̄(ξ, α), so the standard step goes to the same coordinate q. The first components of
      the equal copy values are Φ^ρ(x)(q) = Φ^ρ(α)(q), so q ∈ A^ρ.
    - Both ≤ m: P.4 gives a common route into A^ρ ∩ P_{≤m}. D_bad = ∅ at cf ω.
  - Repeat. The blocks decrease, and a stop above a height in a block ≥ m + 1 is not in A^ρ (first sub-bullet). So the
    chain ends at a common endpoint in A^ρ ∩ (P_0 ∪ P_{≤m}). The two records coincide. This is the first clause.
- *First coordinates.* Let c ∈ J¹(J^ρ_{xα}). Then F^K_x(c) = F^K_α(c), and c < x.
  - c ∈ [w_ν, x) is impossible, since τ′_α(c) ≠ τ′_x(c) by (IK^κ). So c < w_ν.
  - ℓ(c, x) = ℓ(c, α) =: ℓ, from the e-component.
  - If ℓ ≤ m, the fourth components give κ̂_ℓ(c) ∈ A^ρ, a common endpoint in P_{≤m} (P.6).
  - If ℓ > m, both levels are ≥ m + 1 (P.6). So ψ_x(c) = ψ_α(c) by (W1′). The second components put ψ(c) ∈ A^ρ, and
    the first clause applies to it. ∎

So at cf ω the critical residue of 3E.8F is empty at the arms of 8.26.1. Its two sources are both gone: level ≥ m + 1
points below w_ν are coherent (W1′), and points in the arm's interval are killed by (IK^κ). This agrees with
[RE] 3G.4's remark at fixed points.

*Remark P.8A (τ′ is redundant; [OPP12] Remark 12.2) [PROVED there, round 18; not re-refereed here].* For
c ∈ [w_ν, x), c ∉ J¹(J^ρ_{xα}) or c falls under the ψ-case without τ′: if ρ(c, x) ≥ ω_{m+1} then ψ_x(c) = ψ_α(c)
(LIT-ρ (b), (c) and README §2.2's ρ-form of Δ′); if ρ(c, x) < ω_{m+1} and lev(c, x) ≤ m, then lev(c, α) = m + 1 by (W2)
and the e-components differ; if both levels are m + 1, (IK^κ) separates the τ-components at κ̂_ℓ(c), so the fourth
components of F^K differ. So τ′ can be dropped from F^K, as at fixed points.

**Theorem P.9 (Row wins 𝔊^{T,W}_η at every non-fixed singular η of countable cofinality)**
[PROVED modulo:
- (i) the inputs of [G] 8.26.1D, read at the levels m ∈ I_c of η. These are 8.26A, 8.26B, 8.26D, (In1)–(In3), (M1)–(M4),
  8.24A–G, 8.9 (a), [RE] 3E.11B and 3F.2. Their level-local re-readings at infinite successor levels are S1–S4 (§5),
  of which S1 is closed by [EH] §2F, S2 is PROVED in §Q (Q.1–Q.2), and S3–S4 are [G] §10's (p1175guess);
- (ii) [FR] Theorem F.4's inputs at ℵ_δ: good ground, LIT-ρ, LIT-LHR, SCP_δ, [COF] 5.4, 6.4–6.6, 10.3, 10.6;
- (iii) P.1–P.8;
- (iv) V*_η ⊨ GCH ([FR] F.3 (b) / README Lemma 7.5 (b), with 3E.11B (a) for R^{η,τ}). Also 8.25G (a)–(e) at η: the
  commitments enter through 8.25G (a), and fold_m and Ṗ are names by (M4) (8.25G (b)). Also 8.25E's legitimacy of the
  fixed moves (3E.11C's last bullet). All of these are level-free (referee, item 10);
- for the passage to W_η⁺, [FR2] T.1–T.2 and Corollary P.9A ([OPP10] 10.2 at η).]

Let η = ℵ_δ be a non-fixed singular cardinal with cf δ = ω and δ > ω, in 𝔻4 over L⁻. In V*_η = W_η[P^η × R^{η,τ}],
every assignment has a targeted match against the fixed moves (z^{ρK}, T^M_η, 𝒲). Hence Row wins 𝔊^{T,W}_η with
these fixed moves, and Opponent has no winning strategy in W_η[P^η] ([FR] F.3 (c)) or in W_η⁺ built over P^η
([FR2] T.2 (b), 8.19B).

*Proof.* [G] 8.26.1D's steps (1)–(7), with these substitutions:
- (1) *Fusion:* [FR] §5.4 at ℵ_δ with the conventions of §1, for all m ∈ I_c at once. The staircase is built level by
  level at the set-up.
- (2) *The top's data:* r′ ≤ r decides κ = k̇(α), f* = fold_m(α) and p* = P^m_α, where m = n(κ). This is possible
  because P^η × R^{η,τ} adds no new sequences of length ≤ η.
- (3) *The arm:* (Cap^{sel}) at η, that is, 8.26.1B read at level m: 8.26A–B (S3) and 8.26D = [RE] 3F.2.
  - 3F.2's step (1) and step (7) use 3F.1 (b), (c), which hold by P.2.
  - (In1) is [FR] 5.1's Lemma 8.8 at level m − 1 ∈ J*, lifted by [RE] 3F.3.
  - (In2) is [ADG] 13.1–13.2 at ℵ_m (S2), proved at η in §Q (Q.1–Q.2).
- (4) *Clean:* Theorem P.8.
- (5) *Pull-back:* 8.24G in the form of 3E.8E, with the addresses of P.7′, P.7 (b) in place of 3E.8B (ii), and the
  counts of P.1. 8.24G reads only the fold, the patterns, the types, and "same address ⇒ same point". These are
  P.1, P.7′ and P.8 ([F16] G4, re-checked in 8.26.1D (5)).
- (6) *The match:* k̇(x) = κ = k̇(α), u_x = u_α on J^ρ_{xα} ⊆ J^0_{xα}, and |J^0_{xα}| ≤ ℵ_m < η (P.7 (a)). The
  commitments come from P.7 (a) and S4.
- (7) *Density*, and the transfer, as in 8.26.1D. ∎

*What was actually checked for (i).* The ℵ_ω texts of 8.26A, B, D and 3F.2 use the level only through:
- the trees <_m and <_{m+1} and pred_m;
- the chromatic data H_m, C_m, b_m on ω_{m+1};
- label bounds < ω_{m−1};
- stage blocks B_m = [ω_m, ω_{m+1});
- the arithmetic ℵ_m^{<ℵ_m} = ℵ_m.

Each of these is available at every m ∈ I_c, under (I1). I did not re-read [EH] §§1–2B and [ADG] 13.1–13.2 for
infinite m. Hence S2–S4 were SKETCH at 19:28. Since then: S1 is closed by [EH] §2F (update 19:40), S2 by §Q (Q.1–Q.2), and S3–S4 are treated in [G] §10.

## 3A. The coordinator's two inputs (added about 19:35 CET, after the referee was launched)

**Test of [RE] 3G.8 (ii) at non-fixed η, cf δ = ω [PROVED: it is P.6 + P.8].** 3G.2's I-tag is defined as follows. Let
I = {m_0 < m_1 < ⋯} be the star set. Let n be least with lev(c, a) ≤ m_n + 1, put ε = [lev(c, a) = m_n + 1], and let
K_a(c) = κ̂_{m_n+ε}(c).
- Put ℓ^I(c, a) := m_n + ε. Then lev(c, a) ≤ ℓ^I(c, a), and for m = m_k ∈ I:
  - lev(c, a) ≤ m iff n < k, or n = k and ε = 0;
  - in that case ℓ^I ≤ m (if n < k, then m_n + ε ≤ m_{k−1} + 1 ≤ m). If ℓ^I = m (tag (k − 1, 1) with m = m_{k−1} + 1),
    the endpoint lies in P_m and is E-typed or dead, as for P.5's ℓ = m. No gap condition on I is needed (referee 2).
- So (n, ε) is a coarse level in the sense of P.5, with the countable target set {m_n, m_n + 1 : n < ω}.
- P.6's two properties hold for it:
  - the same (n, ε) gives the same coordinate κ̂_{ℓ^I}(c), in a block ≤ m, invertible inside pred_{ℓ^I}(·);
  - ℓ^I > m implies lev ≥ m + 1.
- Theorem P.8's first-coordinate paragraph then goes through verbatim, with (n, ε) in place of e(ℓ). So at every
  non-fixed ℵ_δ with cf δ = ω, δ ≥ ω_1 included, the I-tag (or P.5) removes N2's first-coordinate residue.

Two differences from 3G, both forced by the rows:
- *Nodes.* At non-fixed η, [FR] F.1's rows are not windowed. Block b copies all of pred_b(v), so nodes of every level
  ≤ b are read there. 3G's device (raised window starts, so that blocks above m + 1 read no nodes of level ≤ m) is
  not available with F.1's rows. A windowed design over J with raised starts along I_c is not excluded, and at cf ω
  it looks constructible as in [COF] 13.8 (c). It would require re-proving F.1 (a), (b) and S4 for it, and I do not
  pursue it (referee 2's rewording). The nodes are handled instead by the routing tags P.3–P.4, which telescope to a
  common endpoint in P_{≤m}.
- *The kill.* 3G.4 kills the whole tail of P_{m+1} with τ. Here (IK^κ) kills exactly the positions whose α-node lies
  in [w_ν, w_{ν+1}). Below w_ν, (W1′) makes the level-≥ m + 1 nodes coherent, and the routing takes care of the rest.
  So there is no critical point either way.

**Corollary P.9A (closing (A) at η: LH^0(η) in README's unchanged 𝔻4) [PROVED modulo Theorem P.9 and [OPP10]
Prop 10.2's list read at η: README Lemma 2.8, GUESS Lemma 2.1, README §3.3's λ-strategic closure of S = C(λ) ∗ A(λ)
over W_η[X_λ], Lemma 7.5 (b) at η; for the killer also README Theorem 7.11 (itself modulo [G5] §§4–7, [COF] 2.1, 2.3), Lemma 3.4, (SC1), Lemma 2.7;
referee 2: HOLDS].** Let η be
as in Theorem P.9, λ = η⁺, and let W_η⁺ = W_η[G_P × G_R][G_S] be README's model, with X_λ = P^η × R^η (README Def 3.3).
Then:
- Opponent has no winning strategy in 𝔊^{T,W}_η in W_η⁺, so LH^0(η) holds;
- README Theorem 7.11 (I1, any cofinality) gives a killer of η⁺ after P_Λ^η, and it survives (Lemma 2.7).

*Proof.* [OPP10] Lemma 10.2A and Prop 10.2, read at η. The only changes:
- *T's entries* are τ′_v: v → ω and τ_v: ⋃_{b∈J} {b} × ω_{b+1} → ω.
- *R^η has index set η's J*.* Lemma 10.2A's proof (equal domains; density by constant extension; < λ-closure;
  |T| = λ^η = λ under GCH) uses nothing about η beyond |dom| ≤ η and GCH.
- *Prop 10.2 (1)–(6)* use only the following:
  - (η+1)-strategic closure of P^η × R^η (Lemma 7.5 (b), stated at every non-fixed η);
  - λ-strategic closure of S (the design);
  - < λ-closure of T;
  - the product lemma;
  - "Row's fixed moves still win after a λ-strategically closed forcing" (README Lemma 2.8, game-level);
  - the descent for Opponent strategies (GUESS Lemma 2.1, game-level).

  None of these refers to ℵ_ω.
- Step (3) uses Theorem P.9 in place of Theorem 9.11 (= 8.26.1D). ∎

*At cf δ > ω* the same corollary holds conditionally, under Corollary P.14's hypotheses.

## 4. Uncountable cofinality

**Proposition P.10 (when the node routing works) [PROVED].**
- (a) If cf δ = ω_1 and otp(I_c) = ω_1, then D_bad = ∅. So P.4 holds without its hypothesis, and the node half of
  Theorem P.8 (the first clause of Clean^ρ) holds at these η.
- (b) If cf δ ≥ ω_2, then D_bad ≠ ∅ for every cofinal I_c ⊆ J.
- (c) If cf δ = ω, then D_bad = ∅ and no ladders occur (P.3's last line).

*Proof.*
- (a) For b < δ, I_c ∩ b is a proper initial segment of a set of type ω_1, so it is countable. If it is cofinal in b,
  then cf b = ω. So b ∉ D_bad.
- (b) Let d be the supremum of the first ω_1 elements of I_c. Then d < δ because cf δ > ω_1, cf d = ω_1, and I_c ∩ d is
  cofinal in d.
- (c) I_c ∩ b is finite. ∎

**Definition P.11 (first components at cf δ > ω, in [F16] N2's form).** Let b(ζ) be the block of the second
coordinate ζ (b(ζ) = −1 on P_0). Put

  F_a(c; b) := ⟨Φ^0(a)(ψ_a c), Φ^ρ(a)(ψ_a c), t, T, X, τ′_a(c)⟩, where
- t = [lev(c, a) ≤ b];
- T = Φ^ρ(a)(κ̂_b(c)) if t = 1, and 0 otherwise;
- X = Φ^ρ(a)(κ̂_{lev*(c,a)}(c)) with lev* = max(lev, j_0) (there is no block below j_0; referee fix, item 8). This
  is the read at the exact level, as a value, with no level code.

The rows are z_a(c, ζ) := ⟨F_a(c; b(ζ)), Φ^ρ(a)(ζ)⟩. P.7 (a) holds verbatim, since every added component is a
refinement.

At a star level m, the address of a point (c, ζ), in its c-part, is as follows:
- lev(c, v) ≥ m + 1: (ψ, addr_v(ψ_v c));
- lev(c, v) ≤ m and t = 1: if b(ζ) ≤ m, the endpoint κ̂_{b(ζ)}(c); if b(ζ) ≥ m + 1, the P.4-route of the node c from
  the position κ̂_{b(ζ)}(c);
- lev(c, v) ≤ m − 1 and t = 0: the Z-slot (Zc, ht_{m−1}(c)), which is injective on pred_{m−1}(v);
- lev(c, v) = m and t = 0: the endpoint κ̂_m(c) ∈ P_m, which is E-type.

**Lemma P.11 (first coordinates at cf δ > ω) [(a), (b) PROVED; (c) SKETCH as first written (relabelled by the referee), now PROVED in §Q: Corollary Q.9 (a), with the slot-indexed fold and patterns of Q.4].** Take the arms of
§1 and Theorem P.8's hypotheses, with the rows of P.3 and P.11. Let cf δ = ω_1 with otp I_c = ω_1 (or any cf δ,
provided the routes avoid D_bad). Let R^{fc}(x, α) be the set of (c, ζ) ∈ J_{xα} with:
- c < w_ν;
- {lev(c, x), lev(c, α)} = {m, i} for some i ≤ m − 1;
- b(ζ) < i.

Then:
- (a) For every (c, ζ) ∈ J_{xα} ∖ R^{fc}(x, α), the c-parts of the addresses for x and α coincide and name the same
  c. The endpoints, when they are not Z-slots, are in A.
- (b) The second clause of Clean^ρ, read pairwise (for the point (c, ζ), with the Z-slot exempt from "endpoint in
  A^ρ", since it is read through the fold and not through agreement), holds off R^{fc}. The first clause holds
  outright (P.10 (a)).
- (c) 8.24G's conclusion u_x = u_α holds on J_{xα} ∖ R^{fc}(x, α). The Z-slot is read through the fold (the (Z, Z)
  case) or through P_v(t) (the (Z, E) case), exactly like a Z-type address. This holds provided fold_m and P_v are
  extended to the first-coordinate Z-slots, with the counts of P.1 (b), (c).

*Proof.*
- (a) Let (c, ζ) ∈ J, and write b = b(ζ).
  - c ∈ [w_ν, x) is excluded by τ′, so c < w_ν.
  - If one level is ≥ m + 1, both are, and ψ_x(c) = ψ_α(c) (W1′).
  - Otherwise both levels are ≤ m, and F_x = F_α gives equal t.
    - t = 1 for both: T gives agreement at κ̂_b(c). If b ≤ m, it is a common endpoint. If b ≥ m + 1, it is a copy
      position of both reading c, and P.4 applies.
    - t = 0 for both: both levels are > b. If both are ≤ m − 1, the Z-slots coincide, because ht_{m−1}(c) is
      intrinsic. If both are m, X gives agreement at the common coordinate κ̂_m(c) ∈ P_m. The remaining case, {m, i}
      with b < i ≤ m − 1, is R^{fc}.
- (b) This follows from (a).
- (c) 8.24G's (Z, ·) cases use only two facts: the slot names the same point for x and α, and the fold or pattern
  values coincide. Both hold for the Z-slot. [This is [F16] N2's claim. I checked it against 8.24F's definition, not
  against a fresh copy of 8.24G's proof.] ∎

**Lemma P.12 (localisation of the residue) [PROVED from (W1), LIT-ρ (a)–(c)].** Let (c, ζ) ∈ R^{fc}(x, α). Then:
- (a) lev(w_ν, x) = m, that is, ω_{m−1} ≤ ρ(w_ν, x) < ω_m;
- (b) if lev(c, α) ≤ m − 1, then c ∈ pred_{m−1}(w_ν) and ω_{m−1} ≤ ρ(c, x) ≤ ρ(w_ν, x). If lev(c, x) ≤ m − 1, then
  c ∈ pred_{m−1}(x) and ω_{m−1} ≤ ρ(c, w_ν) ≤ ρ(w_ν, x);
- (c) ζ ∈ P_0 ∪ P_{<m−1} ⊆ Z(x) ∩ Z(α);
- (d) |R^{fc}(x, α)| ≤ ℵ_{m−1}.

Hence R^{fc}(x, α) = ∅ whenever w_ν <_{m−1} x. [Vacuous at selected arms: equal folds force lev(w_ν, x) = m
(S.1 (b)); the (Tw) repair is refuted too. Both routes are closed (S.2).]

*Proof.*
- ρ(c, α) = ρ(c, w_ν) by (W1). The levels differ, so ρ(c, x) ≠ ρ(c, w_ν).
- For c < w_ν < x, LIT-ρ (b), (c) give ρ(c, x) ≤ max(ρ(c, w_ν), ρ(w_ν, x)) and ρ(c, w_ν) ≤ max(ρ(c, x), ρ(w_ν, x)).
  If the two values differ, both are ≤ ρ(w_ν, x).
- The vertex of level m has ρ ≥ ω_{m−1}, since m is a successor. So ρ(w_ν, x) ≥ ω_{m−1}, and ρ(w_ν, x) < ω_m because
  w_ν <_m x. This is (a).
- (b) Level ≤ m − 1 means ρ < ω_{m−1}. So c lies in pred_{m−1}(w_ν) = pred_{m−1}(α) ∩ w_ν, or in pred_{m−1}(x).
- (c) b(ζ) < i ≤ m − 1.
- (d) |pred_{m−1}(·)| ≤ ℵ_{m−1} (LIT-ρ (a)), and |P_0 ∪ P_{<m−1}| ≤ ℵ_{m−1} (P.1 (b)).
- The last line follows from (a). ∎

*The node residue at cf δ ≥ ω_2 (Definition).* R^{nd}(x, α) is the set of ζ ∈ A in a block ≥ m + 1 whose common
route (P.4) reaches a block d ∈ D_bad with d > m, where the node ξ read there has two different levels ≤ m.
- Add X (the exact-level read) to the copy values at the blocks of D_bad. Use the virtual Z-slot (d, ht_{m−1}(ξ),
  record) when both levels are ≤ m − 1. Then the only leftover is the mixed case {m, i}, i ≤ m − 1.
- P.12's proof applies to these ξ word for word: lev(w_ν, x) = m, and ξ ∈ pred_{m−1}(w_ν) ∪ pred_{m−1}(x).
- [The reduction to the mixed case was SKETCH here; it is PROVED in §Q: rows Φ^{ρX} (Q.3), Lemma Q.6, Corollary Q.9 (b). There the mixed residue is called R^{nd}_{pos}, and R^{nd} is the pair residue of Q.7.]

**Proposition P.13 (what fails, for the devices tried) [PROVED].** Let cf δ > ω.
- (a) *No level-function tag.* Let g: {levels < δ} → ω, and let B: ω → J be such that B(g(i)) ≥ i for every level i
  (the target block chosen from the tag must bound the level). No such pair exists.
  - Some fibre g^{-1}(n) is cofinal in δ: the levels are cofinal, and cf δ > ω. Then B(n) ≥ sup g^{-1}(n) = δ, which
    is impossible.
  - The same holds for tags with values in any countable set.
  - This covers a coarse level for first coordinates (the map lev ↦ ℓ would need a countable K cofinal in δ) and
    [RE] 3G.7's I-tag. It is [RE] 3G.7's Remark, at non-fixed η.
- (b) *No routing step through D_bad.* Let d ∈ D_bad, and let the next block be a function nb(t) of an ω-valued
  tag, with nb(t) < d and nb(t) ≥ lev for every node of the fibre. This is impossible for some vertex, by (a) at d,
  because there is a vertex whose levels on pred_d(v) are cofinal in d. The top α is one:
  - for a limit ν ∈ B_n with n < d, ρ(w_ν, α) ≥ otp(C_α ∩ w_ν) = ν ≥ ω_n, and ρ(w_ν, α) < ω_{n+1} ([COF] 6.5 (b));
  - so lev(w_ν, α) = n + 1 ≤ d, and w_ν ∈ pred_d(α).

  As cf d > ω, some fibre of the tag is cofinal in d (referee fix, item 9 (b)).
  - By P.10 (b), such d exist for every cofinal I_c when cf δ ≥ ω_2.
- (c) *The first-coordinate residue is not reached by a start block read off the second coordinate.* Let (c, ζ) have
  levels {m, i} with b(ζ) < i. Any ω-valued c-tag that is a function of (b(ζ), lev(c, ·)), with a target block read
  off (b(ζ), tag), needs a target ≥ m for the
  vertex of level m, for every m ∈ I_c above b(ζ). By (a) applied to (b(ζ), δ), no such tag exists.
  - Nor does a level-function tag that merely *separates* level m from the levels i ∈ (b(ζ), m − 1] (so that mixed
    pairs leave the window). Taking i = m′ for the star levels b(ζ) < m′ < m, such a tag would be injective on
    I_c ∩ (b(ζ), δ), which is uncountable.
- (d) *A top-side kill needs a witness clause* [REMARK, not PROVED (referee, item 9 (d)); only the first sentence is
  proved]. The residue points c ∈ pred_{m−1}(w_ν) lie in pred_{m−1}(w_μ) for
  every later limit stage μ, because ρ(c, w_μ) = ρ(c, α) by (W1). So each such c can be residual for ℵ_{m+1} arms.
  - The top's single value τ′_α(c) avoids the arms' values only if these are restricted in advance. That is an
    (Old-τ)-type witness clause ([EH] 2E.4). [EH] 2E.4 records its first version as refuted by [ADG] 11.3's fold,
    and the restricted version is OPEN. ∎

**Corollary P.14 (uncountable cofinality: the conditional) [PROVED modulo the following (referee fix):
- Theorem P.9's inputs (i), (ii) and (iv), read at η;
- P.1–P.4, P.7 and P.10–P.12 (not P.5–P.6);
- P.11 (c), SKETCH as first written, now PROVED (Cor Q.9 (a));
- for (b), also the R^{nd} reduction, now PROVED (Q.6, Cor Q.9 (b)). The updated modulo list is Cor Q.9 (c).]**
- (a) Let cf δ = ω_1, with otp I_c = ω_1. Suppose (Clean^{fc}): for the selected arm of (Cap^{sel}) at η,
  u_x = u_α on R^{fc}(x, α). Then Row wins 𝔊^{T,W}_η with the fixed moves of P.3/P.11 in V*_η.
  - (Clean^{fc}) would hold if the selected arm satisfied w_ν <_{m−1} x_ν (P.12). That never happens (S.1 (b)), and
    (Tw) is refuted (S.2). The final form is Theorem S.6.
- (b) Let cf δ ≥ ω_2. The same holds if, in addition, u_x = u_α at the points of R^{nd}(x, α). It holds in particular
  if w_ν <_{m−1} x_ν [vacuous: S.1 (b), S.2].

*Proof.* Theorem P.9's proof.
- Step (4) is replaced by P.10 (a) (nodes) and P.11 (a), (b) (first coordinates off R^{fc}).
- Step (5) is P.11 (c) off R^{fc} (and off R^{nd}), and the hypothesis on R^{fc} (and R^{nd}).
- P.2, P.1, P.7 and (W1′) do not use the cofinality.
- The staircase of [FR] 5.2 has limit levels of uncountable cofinality. P.2's computation does not use their
  cofinality (as [RE] 3G.7 notes at fixed points). ∎

*Comparison with the templates.*
- COF §§13–14's hybrid rows (full blocks at a club of limits) do not help at non-fixed η. Here every block is already
  full, in the sense that it copies all of pred_b(v). So the hybrid device has nothing to add, and the obstruction is
  the ω-valued code, not the alignment.
- [F16] N2's telescoped tags are P.3's successor case. P.3 extends them to limit blocks. The extension succeeds
  exactly off D_bad.
- N2's first-coordinate residue is R^{fc}. P.12 adds the localisation: lev(w_ν, x_ν) = m, the size ≤ ℵ_{m−1}, and
  the Z-zone second coordinates.

## Q. Phase 2: S2 and O3 (from 20:00 CET)

*Brief (coordinator): make S2 ([ADG] 13.1–13.2 at infinite m) and O3 (8.24F–G extended to the first-coordinate
Z-slots, and to the virtual node slots at D_bad) PROVED. [ADG] is read-only and is cited, not edited. Extra sources:
[G] §9.6–9.8 (the ℵ_ω write-up of 8.26.1D) and §10.1–10.2 (p1175guess's S3/S4 phase, whose 10.2C–D state the form of
S2 that S3 uses); [RE] 3E.8E, 3E.11A–B; [COF] 5.3–5.4; README §2.3, Def 3.3, Lemma 3.4; [EH] 2F.3 (there is no
[EH] §2G yet, and none is needed: see Q.5 (c)).*

### Q.0 Results

- **S2 is PROVED** (Lemmas Q.1, Q.2). [ADG] 13.1 mentions ℵ_ω itself at exactly two points: the order-type bound
  of P's ladders, and R's closure. (Its other cardinal facts, the regularity of successors and small fibres, are
  level-free; referee fix 2.) Both hold at every non-fixed η, for every ordinal level m with
  1 ≤ m < δ. 13.2 is Jensen's □ in L⁻ at ω_m for every ordinal m, together with README Lemma 3.4. This is the form that
  [G] 10.2C–D takes as input.
- **O3 is PROVED** (Q.3–Q.9).
  - *Z-slots and the pull-back.* With slot-indexed addresses (Definition Q.4), the extended fold and patterns have
    8.24F's counts at every star level m ∈ I_c (Lemma Q.5). So [EH] 2F.3 holds there with no use of 2F.3″. 8.24G
    extends verbatim (Theorem Q.8): a slot needs only "same slot ⇒ same point", never agreement.
  - *The R^{nd} reduction.* At cf δ ≥ ω_2, add the exact-level read X to the copy values at the blocks of D_bad
    (rows Φ^{ρX}). Then a route stop at D_bad ends in a virtual Z-slot or at a common E-endpoint, except in the mixed
    case {m, i}, i ≤ m − 1 (Lemma Q.6). That leftover, R^{nd}_{pos}, has the same localisation as R^{fc}:
    - lev(w_ν, x_ν) = m;
    - the node read there lies in pred_{m−1}(w_ν) ∪ pred_{m−1}(x_ν);
    - |R^{nd}_{pos}| ≤ ℵ_{m−1}.
  - *Consequences.* P.11 (c) and the R^{nd} reduction are PROVED (Corollary Q.9). Corollary P.14 is now conditional
    only on its two residue hypotheses, (Clean^{fc}) and (Clean^{nd}), and on P.9's inputs. Of those inputs, S2 is now
    PROVED, and S3–S4 are p1175guess's.

### Q.1 S2: [ADG] 13.1–13.2 at η

Setting: η = ℵ_δ non-fixed, of any cofinality, and λ = η⁺. P = P^η is [COF] 5.3's forcing: ⊑-coherent
⟨C_γ : γ ≤ γ_p⟩ with γ_p < λ and otp(C_γ) ≤ η. R is R^{η,τ} ([RE] 3E.11A at η), or README's R^η. Triples and ⊑_m are
as in [G] 9.8 / 10.2, with I_n = (n, δ).

**Lemma Q.1 ([ADG] Lemma 13.1 at η) [PROVED from [ADG] 13.1's proof (referee P3-1: HOLDS WITH FIXES, applied), with
[COF] 5.3–5.4 for P at ℵ_δ, [RE] 3E.11B (a) at η for R, LIT-ρ (a), (b) at η, and [S] Claim 4.0 (ii) at ordinal levels
([COF] Lemma 5.1 (ii), from LIT-ρ (b), (c); referee fix 1)].** Let 1 ≤ m < δ be an ordinal, and let D⃗ = ⟨D_θ : θ < ω_{m+1} limit⟩ ∈ W_η be a □_{ω_m}-sequence with
0 ∈ D_θ. Then [ADG] 13.1's statement holds verbatim in P^η × R^{η,τ}: hypotheses (a)–(c) on ⟨(q_ξ, b_ξ, g_ξ) : ξ < θ⟩
give conclusions (i)–(iv) for q_θ = ⋃_ξ q_ξ ∪ {(b_θ, {b_ξ : ξ ∈ D_θ})}, b_θ = sup b_ξ and g_θ = sup g_ξ.
- In (iv), the triples are level-m triples (g ∈ ∏_{i∈I_m} ω_{i+1}), or, for successor m, level-(m − 1) triples
  (coordinates of g at i ∈ I_{m−1} = [m, δ)).
- The recursion therefore runs through every θ < ω_{m+1}. This is [G] 10.2C.

*Proof.* The proof of [ADG] 13.1 is followed line by line. Only the points where a cardinal or a closure property
enters are listed. Nothing else in the proof mentions ℵ_ω or the finiteness of m.
- (i) *Condition.*
  - The end-extension, closure and coherence arguments for E_θ mention no cardinal.
  - P^η's bound: otp(E_θ) = otp(D_θ) ≤ ω_m < η. This replaces "≤ ω_m ≤ ℵ_ω".
  - b_θ < λ, because θ < ω_{m+1} < λ and λ is regular.
  - The R-parts form a ≤-decreasing sequence of length θ < λ, so their union is a function on ≤ η vertices whose
    entries are complete values, hence a condition below each of them ([RE] 3E.11B (a) at η: "a union of fewer than
    λ conditions is a function on ≤ η vertices"; for R^η, README §3.3: R^ν is < ν⁺-closed). This replaces "[H]
    7.5 (b)".
- (ii) *ρ-bound.*
  - The walk formula is Todorcevic's for C-sequences of order type ≤ η (README §2.3). Its three terms are:
    - tp(E_θ ∩ b_ξ) = otp(D_θ ∩ ξ) < otp(D_θ) ≤ ω_m, valid for every ordinal m, since D_θ ∩ ξ is a proper initial
      segment;
    - ρ(b_ξ, b_ξ) = 0;
    - finitely many tail terms, each < ω_m by (b).
  - LIT-ρ (b) at η handles ξ ∉ D_θ.
  - ρ(b_0, b_θ) = 0 because 0 ∈ D_θ.
- (iii) b_ξ <_i b_θ for i ≥ m, by (ii). [S] Claim 4.0 (ii) holds at every ordinal level 1 ≤ i < δ ([COF] Lemma 5.1 (ii)), which
  gives pred_i(b_ξ) = pred_i(b_θ) ∩ b_ξ. |θ| ≤ ℵ_m, and |pred_m(b_ξ)| ≤ ℵ_m by LIT-ρ (a) (small fibres) at η.
- (iv) For i ≥ m, g_θ(i) = sup_ξ g_ξ(i) < ω_{i+1}. This holds because θ < ω_{m+1} ≤ ω_{i+1} and ω_{i+1} is a
  successor cardinal, hence regular (AC). It holds for every ordinal i. The clause for t is LIT-ρ (b). ∎

**Lemma Q.2 ([ADG] Lemma 13.2 at η) [PROVED modulo Jensen's theorem and README Lemma 3.4].** Let m ≥ 1 be an ordinal
with ℵ_{m+1} in L⁻. Then □_{ℵ_m} holds in every intermediate model of 𝔻4 over L⁻, in particular in W_η, W_η[X_{η⁺}]
and W_η⁺ (README Def 3.3). If m < δ, □_{ℵ_m} also holds in V*_η = W_η[P^η × R^{η,τ}]. This is [G] 10.2D.

*Proof.*
- L⁻ ⊨ ZFC + V = L, so Jensen's theorem gives a □_{ω_m}-sequence D⃗ ∈ L⁻ for every uncountable cardinal ω_m of L⁻,
  at every ordinal index m.
- README Lemma 3.4: every intermediate model M of 𝔻4 has the cardinals of L⁻. So ω^M_m = ω^{L⁻}_m and
  ω^M_{m+1} = ω^{L⁻}_{m+1}, and D⃗ ∈ M.
- The three clauses (club in θ, otp ≤ ω_m, coherence at accumulation points) are absolute between transitive models
  that contain D⃗ and agree on ω_m and ω_{m+1}.
- *V*_η.* It is not an intermediate model of 𝔻4, since R^{η,τ} replaces R^η. But P^η × R^{η,τ} adds no sequences of
  length ≤ η ([COF] 5.4, [RE] 3E.11B (a), [FR] F.3 (b)). So it collapses no cardinal ≤ η: a collapse of μ ≤ η would
  add a surjection from a smaller ordinal onto μ. Hence for m < δ, ω_m and ω_{m+1} < η are the cardinals of W_η, and
  the same D⃗ works. ∎

*Where S2 is used.* (In2) is used in the fusion, which is run in W_η, at the levels m ∈ I_c ([G] 10.4A). Q.1 with
Q.2's D⃗ ∈ W_η is exactly the form [G] 10.2C–D states. The "points that mention the ambient cardinal" listed there are Q.1 (i)
(the order-type bound and the R-union), Q.1 (iv) (regularity, which is level-free) and Q.2's preservation.

### Q.2 O3: slots, the stops at D_bad, and the pull-back

Fix m ∈ I_c throughout. A and J_{xα} denote the agreement sets and windows of the rows in use.

**Definition Q.3 (rows Φ^{ρX}; used at cf δ ≥ ω_2).** The copy values of P.3 get one more entry:

  R^{ρX}_b(v)(ζ) = 2·⟨Φ^{ρX}(v)(π_b(ρ̄(ξ, v))), E^b_v(ζ), t, T_v(b, ζ), X_v(b, ζ), τ_v(b, ζ)⟩ + 1,

with t, nb and T as in P.3, read from Φ^{ρX}. Write ξ = ξ^{v,b}_ζ, L = lev(ξ, v) and L* = max(L, j_0). Then
X_v(b, ζ) := Φ^{ρX}(v)(κ̂_{L*}(ξ)) if b ∈ D_bad and ζ is not the self point, and X_v(b, ζ) := 0 otherwise. Upper
positions are unchanged. First components are P.11's F_a(c; b), with Φ^{ρX} in place of Φ^ρ, and
z_a(c, ζ) = ⟨F_a(c; b(ζ)), Φ^{ρX}(a)(ζ)⟩.
- *Well-definedness.*
  - At b ∈ D_bad, b is a limit above j_0, and L ≤ b is 1 or a successor. So L* < b, and the recursion on the block
    index stays well founded.
  - ξ ∈ pred_L(v) ⊆ pred_{L*}(v), so κ̂_{L*}(ξ) = ht_{L*}(ξ) < ht_{L*}(v) is a copy position of v in P_{L*} that
    reads ξ.
  - The 6-code is injective.
- *What survives.*
  - P.4, P.7 (decoder p(2·⟨a, e, t, T, X, n⟩ + 1) = 2·p(a) + 1), P.7′, P.10–P.12 and P.11 (a), (b) hold verbatim
    for Φ^{ρX}. Their proofs read only the first two entries, the tags t and T, and the injectivity of the code.
  - X is a row value read at a walk-determined coordinate, as T is. So (M4) / [EH] 2B.1 apply as in P.3.
- At cf δ ≤ ω_1, D_bad = ∅ (P.10 (a), (c)). There X ≡ 0, and Φ^{ρ} is used.

**Definition Q.4 (slot-indexed addresses and types at m).** Fix a vertex v.
- *Positions.* addr_v(ζ) is P.7′'s, with one new stop rule. Suppose the P.3-route, in a block d ∈ D_bad with
  d ≥ m + 1, reaches the position κ̂_d(ξ) (so t = 0 and nb = ⊥ there), and let L = lev(ξ, v) ≤ m.
  - L ≤ m − 1: the address ends in the *virtual slot* (Zv, record, ht_{m−1}(ξ)).
  - L = m: one *X-step* to κ̂_m(ξ) ∈ P_m follows, which is the endpoint. The record ends with the letter X.

  Every other stop is as in P.7′. An address ends:
  - at an endpoint in P_0 ∪ P_{≤m};
  - at a virtual slot;
  - or at a stop in a block ≥ m + 1 at or above a height (dead).
- *First coordinates.* For (c, ζ) ∈ D_v, put b = b(ζ) (b = −1 on P_0). addr_v(c; b) is given by the following list.
  The cases partition all possibilities, and the letter records the case.
  - lev(c, v) ≥ m + 1: (ψ, addr_v(ψ_v c)).
  - lev(c, v) ≤ m and b ≥ m + 1 (so t = 1): (κ̂ρ, addr_v(κ̂_b(c))). Here κ̂_b(c) = ht_b(c) < ht_b(v) is a copy
    position of v in P_b that reads c.
  - lev(c, v) ≤ b ≤ m (t = 1): (κ̂, κ̂_b(c)), with endpoint κ̂_b(c) ∈ P_b.
  - b < lev(c, v) ≤ m − 1 (t = 0): the *first-coordinate slot* (Zc, ht_{m−1}(c)).
  - b < lev(c, v) = m (t = 0): (X, κ̂_m(c)), with endpoint κ̂_m(c) ∈ P_m.

  The address pair of (c, ζ) is (addr_v(c; b(ζ)), addr_v(ζ)), with addr_v(ζ) = (ζ, ∅) for ζ ∈ P_0 ∪ P_{≤m}.
- *Types.*
  - A slot (Zc or Zv) is Z-type.
  - An endpoint q ∈ Z(v) (P.1 (b)) is Z-type.
  - An endpoint q ∈ P_{m−1} above ht_{m−1}(v) is E-type with pull-back (0, q).
  - An endpoint q ∈ P_m is E-type with pull-back b_m(q) if b_m(q) ∈ D_{π_m(v)}, and dead otherwise.
  - Every other endpoint is dead.
- *Fold and patterns* ([G] 8.24F / 9.6 with these types):
  - fold^X_m(v) := ⟨ht_{m−1}(v), the map sending each Z-type × Z-type address pair of a point of D_v to u_v there⟩;
  - P^X_v(t) codes u_v on the pairs (Z-type, E-type with pull-back t) and (E-type with pull-back t, Z-type);
  - P^X_v(s, t) codes u_v on the pairs of E-types with pull-backs s and t;
  - P^X_v := 0 if π_m(v) ∉ C_m.

  Slots are indexed by addresses. For P^X_v(t) they are indexed relative to t's at most two endpoints, (0, q) and
  b_m(q′), which t determines ([RE] 3E.8E's count).

**Lemma Q.5 (injectivity, counts, names) [PROVED; GCH in V*_η; P.1 (a), (b); [RE] 3E.8E's endpoint count; [G] 9.6 (d)
/ 8.25G (b)].** Fix v.
- (a) Given v, the address pair determines (c, ζ).
- (b) Counts of addresses.
  - v has ≤ ℵ_{m−1} Z-type position addresses and ≤ ℵ_{m−1} Z-type first-coordinate addresses.
  - Each endpoint carries ≤ ℵ_{j_0} addresses.
  - The Z-type addresses lie in a ground set of size ℵ_m. Relative to a fixed t, so do the E-type addresses with
    pull-back t.
- (c) Counts of values.
  - fold^X_m(v) has ≤ ℵ_m values.
  - P^X_v(t) has ≤ ℵ_{m−1} entries, and P^X_v(s, t) has ≤ ℵ_{j_0} entries, with values < ω_1. Each has ≤ ℵ_m
    possible contents, so after fixed ground codings P^X_v: Ω(D_β) → ω_m.
  - |Pat(Ω(d))| = ℵ_m for |d| < ℵ_m, and |Pat(β)| ≤ ℵ_{m+1}.
  - So [EH] 2F.3's proof runs for these addresses at every m ∈ I_c. (S0) is P.1 (b), and (S2) holds with the bound
    ℵ_{j_0} < ℵ_{m−1}. Slot addresses have no endpoint and are counted directly by (b) (referee fix 3). 2F.3″ is not
    needed.
- (d) fold^X_m(v) and P^X_v are names built from v and u̇ alone. They are decided by every condition p that decides
  u̇_v and has γ_p ≥ v and v ∈ dom p^R.

*Proof.*
- (a) *Positions.* P.7′'s inversion handles standard and route steps.
  - A virtual slot (Zv, record, h) gives ξ as the h-th element of pred_{m−1}(v). Here ξ ∈ pred_{m−1}(v), and
    pred_{m−1}(ξ) = pred_{m−1}(v) ∩ ξ ([F] 4.1 (ii)), so h = ht_{m−1}(ξ) is ξ's position in pred_{m−1}(v).
  - An X-step endpoint κ̂_m(ξ) gives ξ as the element of pred_m(v) of height κ̂_m(ξ).
  - Then the record's blocks give the route positions κ̂_{d_i}(ξ), which all read ξ. The steps before the route
    invert as in P.7′.
- (a) *First coordinates.* ζ's address gives ζ, hence b = b(ζ). The letter gives the case.
  - ψ: ψ_v is injective.
  - κ̂ρ: the position κ̂_b(c) is recovered by the position case, and c is the element of pred_b(v) of that height.
  - κ̂ and X: c is the element of pred_b(v), respectively pred_m(v), of the given height.
  - Zc: c is the h-th element of pred_{m−1}(v).
- (b) Records are finite sequences over δ and a finite alphabet, so there are ≤ |δ| + ℵ0 ≤ ℵ_{j_0} of them
  (P.1 (a)). The new letters (X, Zv) keep the alphabet finite.
  - Z-type position addresses:
    - endpoints in Z(v) times records: ≤ ℵ_{m−1}·ℵ_{j_0};
    - virtual slots (h ranges over the heights of elements of pred_{m−1}(v)): ≤ ℵ_{m−1}·ℵ_{j_0}.
  - Z-type first-coordinate addresses:
    - ψ and κ̂ρ over Z-type position addresses: ≤ ℵ_{m−1};
    - κ̂ with b ≤ m − 1: the endpoint κ̂_b(c) lies in Z(v), since for b = m − 1, ht_{m−1}(c) < ht_{m−1}(v);
    - Zc slots, one per c ∈ pred_{m−1}(v): ≤ ℵ_{m−1}.
  - Per endpoint q, by (a):
    - position addresses: one per record;
    - first-coordinate addresses: ψ and κ̂ρ one per record, κ̂ and X one each.

    So ≤ ℵ_{j_0} in all.
  - Ground sets:
    - Z-type addresses: letters × records × (P_0 ∪ P_{≤m−1} ∪ ω_m). |P_{≤m−1}| = ℵ_m.
    - E-type addresses with pull-back t: letters × records × (t's ≤ 2 endpoints).
- (c) This is [EH] 2F.3's proof, with (S0) = P.1 (b) and (S1), (S2) = (b).
  - The fold has ω_m·ℵ_m^{ℵ_{m−1}} = ℵ_m values, since ℵ_m is regular.
  - P^X_v(t) has ≤ ℵ_{m−1}·2·ℵ_{j_0} entries, so ≤ ℵ_m^{ℵ_{m−1}} = ℵ_m contents.
  - P^X_v(s, t) has ≤ ℵ_{j_0} entries, so ≤ ℵ_m^{ℵ_{j_0}} = ℵ_m contents.
  - The pattern counts are P.1 (c). Also |D_β| ≤ ℵ_m, so |Pat(β)| ≤ ℵ_m^{ℵ_m} = ℵ_{m+1}.
- (d) The addresses read ⟨C_γ : γ ≤ v⟩ (ρ, ρ̄, lev, ht, κ̂, the P.3 routes), ψ_v as 8.24D does, and ground data
  (s_b, the ladders b_n, D_bad, I_c). The case split reads lev, never a row value: X is compared through agreement
  and is never an address entry. The types read ht_{m−1}(v), and π_m(v) through D_{π_m(v)}. So [G] 9.6 (d) / 8.25G (b)
  apply verbatim. ∎

**Lemma Q.6 (the stops at D_bad) [PROVED from P.4, P.8's proof, (W1), (W1′), P.12's proof and Q.5 (a)].** Let
cf δ ≥ ω_2, and use the rows Φ^{ρX} with P.11's first components. Assume the hypotheses of Theorem P.8, with
"cf δ = ω" dropped: m ∈ I_c, a limit ν ∈ Ar ∩ B_m, x = x_ν with w_ν <_m x, (x, α) ∈ T^M_η, and the top condition r.
Define R^{nd}_{pos}(x, α) as the set of ζ ∈ A in a block ≥ m + 1 whose common chain (below) reaches, by standard
steps and route steps (a route of length 0 included: OPP13 fix N5), a block d ∈ D_bad with d ≥ m + 1, where the node ξ read has {lev(ξ, x), lev(ξ, α)} = {m, i} for some i ≤ m − 1. Then
r forces:
- (a) For every ζ ∈ A in a block ≥ m + 1 with ζ ∉ R^{nd}_{pos}(x, α), addr_x(ζ) = addr_α(ζ). All chain points are in
  A, and the address ends at a common endpoint in A ∩ (P_0 ∪ P_{≤m}) or at a common virtual slot.
- (b) Let ζ ∈ R^{nd}_{pos}(x, α), with node ξ at the stop. Then:
  - ξ < w_ν;
  - lev(w_ν, x) = m;
  - ξ ∈ pred_{m−1}(w_ν) if lev(ξ, α) ≤ m − 1, and ξ ∈ pred_{m−1}(x) if lev(ξ, x) ≤ m − 1.
- (c) |R^{nd}_{pos}(x, α)| ≤ ℵ_{m−1}, and R^{nd}_{pos}(x, α) = ∅ whenever w_ν <_{m−1} x [vacuous at selected arms,
  by S.1 (b); (Tw) refuted; see S.2].

*Proof.* r decides the walk data below α, the entries of x and α, and the τ-values, as in P.8.
- (a) *The chain.* This is P.8's position argument, run by induction on the block.
  - A point of A in a block b ≥ m + 1 lies below both b-heights: d^b separates above, and parity in between.
  - The node read is common, and ξ < w_ν by (IK^κ). The self point is included.
  - By (W1′), the levels are both ≥ m + 1 or both ≤ m.
    - Both ≥ m + 1: the standard steps agree, as in P.8.
    - Both ≤ m: P.4's induction applies at every route block not in D_bad. Its hypotheses hold, since
      ρ(x, α) < ω_{m+1}. Equal tags give equal next blocks, and equal T-values give agreement at the next route
      position.
- (a) *The stop.* Suppose the route reaches, at a position κ̂_d(ξ) ∈ A, a block d ∈ D_bad with d ≥ m + 1. Both tags
  there are 0 and both next blocks are ⊥, by definition. The copy values agree, so the X-entries agree:
  Φ^{ρX}(x)(κ̂_{L_x*}(ξ)) = Φ^{ρX}(α)(κ̂_{L_α*}(ξ)).
  - L_x, L_α ≤ m − 1: both addresses end in the virtual slot (Zv, record, ht_{m−1}(ξ)). The record is common, and
    ht_{m−1}(ξ) is intrinsic.
  - L_x = L_α = m: L* = m for both (m > j_0). So κ̂_m(ξ) ∈ A, a common endpoint in P_m.
  - Otherwise the levels are {m, i} with i ≤ m − 1, and ζ ∈ R^{nd}_{pos}.
- (a) *The end.* A route that avoids D_bad above m ends in P_{≤m}, by P.4. A stop in a block ≥ m + 1 at or above a
  height is not in A (the first sub-bullet). So the chain ends as stated.
- (b) κ̂_d(ξ) ∈ A lies in the block d ≥ m + 1, so ξ < w_ν, by the (IK^κ) step of (a). By (W1),
  ρ(ξ, α) = ρ(ξ, w_ν). The levels differ, so ρ(ξ, x) ≠ ρ(ξ, w_ν). Then P.12's proof applies verbatim:
  - LIT-ρ (b), (c) bound both values by ρ(w_ν, x) < ω_m;
  - the value of level m is ≥ ω_{m−1}, so ω_{m−1} ≤ ρ(w_ν, x), and lev(w_ν, x) = m;
  - the level-≤ m − 1 side gives ξ ∈ pred_{m−1}(w_ν) (via ρ(ξ, α) = ρ(ξ, w_ν)), or ξ ∈ pred_{m−1}(x).
- (c) By Q.5 (a) for v = x, ζ is determined by addr_x(ζ), and addr_x(ζ) is determined by the record, the letter
  (Zv or X) and ξ. There are ≤ ℵ_{j_0} records and 2 letters. By (b), ξ ranges over
  pred_{m−1}(w_ν) ∪ pred_{m−1}(x), which has size ≤ ℵ_{m−1} (LIT-ρ (a)). The last clause holds because
  lev(w_ν, x) = m is incompatible with ρ(w_ν, x) < ω_{m−1}. ∎

**Lemma Q.7 (first coordinates at every cf δ > ω; P.11 (a) without the D_bad proviso) [PROVED from P.11 (a)'s proof
and Q.6].** Assume the hypotheses of Q.6; at cf δ = ω_1 with otp I_c = ω_1, assume them with Φ^ρ, where
R^{nd}_{pos} = ∅. Let R^{nd}(x, α) be the set of (c, ζ) ∈ J_{xα} such that at least one of the following holds:
- ζ ∈ R^{nd}_{pos}(x, α);
- lev(c, x) ≥ m + 1 and ψ(c) ∈ R^{nd}_{pos}(x, α);
- lev(c, x) ≤ m, b(ζ) ≥ m + 1 and κ̂_{b(ζ)}(c) ∈ R^{nd}_{pos}(x, α).

Then, for every (c, ζ) ∈ J_{xα} ∖ (R^{fc}(x, α) ∪ R^{nd}(x, α)):
- the address pair of (c, ζ) is the same for x and for α;
- every endpoint of it that is not a slot lies in A ∩ (P_0 ∪ P_{≤m}).

*Proof.* Write b = b(ζ).
- *The second coordinate.* If ζ ∈ P_0 ∪ P_{≤m}, its address is (ζ, ∅) and ζ ∈ A, since z_x(c, ζ) = z_α(c, ζ) has
  last entry Φ(·)(ζ). Otherwise Q.6 (a) applies.
- *The first coordinate.* This is P.11 (a)'s case analysis.
  - c < w_ν by τ′.
  - If one level is ≥ m + 1, both are, and ψ_x(c) = ψ_α(c) ∈ A (by (W1′) and the second entry of F). Q.6 (a)
    applies to ψ(c) when it lies in a block ≥ m + 1.
  - Otherwise both levels are ≤ m, and the t-entries agree. Three cases follow.
  - *t = 1 with b ≤ m.* T gives κ̂_b(c) ∈ A, the common (κ̂)-endpoint.
  - *t = 1 with b ≥ m + 1.* κ̂_b(c) ∈ A is a copy position of both that reads c (c ∈ pred_b(x) ∩ pred_b(α)), and
    Q.6 (a) applies to it.
  - *t = 0.* Both levels are > b.
    - Both ≤ m − 1: the same Zc slot.
    - Both = m: X gives κ̂_m(c) ∈ A, the common (X)-endpoint (lev* = m).
    - Mixed {m, i} with b < i ≤ m − 1: R^{fc}.
- The case letters are computed from lev and b, which agree for x and α in every non-residual case. So the two
  address pairs are equal. ∎

**Theorem Q.8 ([G] Lemma 8.24G with slots) [PROVED from Q.5 and P.7 (b)].** Let (x, α) ∈ T^M_η have level m + 1. Let
β′ < θ′ be π_m(x), π_m(α) in increasing order, and J = J_{β′θ′} ⊆ D_{β′} ⊆ D_{θ′}. Let S ⊆ J_{xα} be a set of pairs
such that, for every (c, ζ) ∈ S:
- (1) the address pair of (c, ζ) is the same for x and α;
- (2) every endpoint of it that is not a slot lies in A ∩ (P_0 ∪ P_{≤m}).

Suppose fold^X_m(x) = fold^X_m(α), and P^X_x = P^X_α on J ∪ J². Then u_x↾S = u_α↾S.

*Proof.*
- Equal folds give ht_{m−1}(x) = ht_{m−1}(α), hence Z(x) = Z(α) =: Z.
- *Types agree, and E-types pull back into J.*
  - A slot is Z-type for both.
  - Let q be a non-slot endpoint, so q ∈ A ∩ (P_0 ∪ P_{≤m}).
    - q ∈ Z: Z-type for both.
    - q ∈ P_{m−1} ∖ Z: q lies above the common height. It is E-type with pull-back (0, q) for both, and (0, q) ∈ J
      by P.7 (b) (q < ω_m).
    - q ∈ P_m: b_m(q) ∈ J by P.7 (b). Since J ⊆ D_{π_m(x)} ∩ D_{π_m(α)}, q is E-type with pull-back b_m(q) ∈ J for
      both, and never dead.
    - P_0 ∪ P_{<m−1} ⊆ Z, so no other case occurs.
  - So (c, ζ) has the same type pair for x and α. Its pull-backs lie in J, and within P^X_·(t) it has the same
    relative slot.
- *The three cases.* Each reads the same value for x and α.
  - (Z, Z): fold^X_m(x) = fold^X_m(α), the coding is injective, and the common address pair lies in both maps'
    domains. So u_x(c, ζ) = u_α(c, ζ).
  - (Z, E_t) or (E_t, Z): t ∈ J and P^X_x(t) = P^X_α(t).
  - (E_s, E_t): s, t ∈ J and P^X_x(s, t) = P^X_α(s, t).
- Neither (1), (2) nor the slots use agreement at a slot. A slot needs only that it names the same point for x and
  α, which follows from (1) and Q.5 (a). ∎

**Corollary Q.9 (O3 closed) [PROVED from Q.5–Q.8].**
- (a) *P.11 (c) holds.* Let cf δ > ω, with Φ^{ρX} (Φ^ρ at cf ω_1) and P.11's first components. Assume Theorem P.8's
  hypotheses without "cf δ = ω", and let the arm satisfy fold^X_m(x) = fold^X_m(α) and P^X_x = P^X_α on J ∪ J².
  Then u_x = u_α on J_{xα} ∖ (R^{fc}(x, α) ∪ R^{nd}(x, α)). (Q.7 gives Q.8's hypotheses on that set.)
- (b) *The R^{nd} reduction holds.* R^{nd} is the pair residue generated by the mixed case R^{nd}_{pos}. Its
  localisation is Q.6 (b), (c): it is nonempty only if lev(w_ν, x_ν) = m, and it is empty if w_ν <_{m−1} x_ν (vacuous at selected arms: S.2).
  - |R^{nd}_{pos}| ≤ ℵ_{m−1}.
  - Every pair in R^{nd} has its ζ, its ψ(c) or its κ̂_{b(ζ)}(c) in R^{nd}_{pos}. The other coordinate is free, so
    only |R^{nd}| ≤ |J_{xα}| ≤ ℵ_m is claimed. This is unlike R^{fc}, where P.12 bounds both coordinates (referee
    fix 5).
- (c) *Use in 8.26.1D.*
  - 8.26.1D reads fold_m and P^m only as decided names with ≤ ℵ_m values, coded below ω_m ([G] 9.6 (a)–(d); [G]
    10.1 (X6)), and through 9.7C. [G] 9.11's last line ("One convention") records this (Referee 15; referee fix 6): "9.7C reads only equal folds, equal
    patterns on J ∪ J², Clean^κ and (x, α) ∈ T^M".
  - By Q.5 (c), (d) the extended fold^X and P^X have these properties. So they replace fold and P throughout, and Q.8
    replaces 9.7C. p1175guess's S3 ([G] 10.1, 10.3 (c)) defines fold_m with P.7′'s addresses. At cf δ > ω it is to be
    re-read with fold^X and P^X, with Q.5 (c) in place of its (X6). The count enters there only at 10.3 (c)
    (referee fix 6).
  - Corollary P.14 then holds modulo:
    - Theorem P.9's inputs (i), (ii), (iv) read at η, with S1 closed, S2 = Q.1–Q.2, and S3–S4 as p1175guess
      supplies them;
    - P.1–P.4, P.7, P.10–P.12;
    - Q.5–Q.8;
    - its residue hypotheses: (Clean^{fc}), i.e. u_x = u_α on R^{fc}; and, at cf δ ≥ ω_2, (Clean^{nd}), i.e.
      u_x = u_α on R^{nd}.
  - Both residue hypotheses would hold if the selected arm had w_ν <_{m−1} x_ν (P.12, Q.6 (c)). This is vacuous
    (S.1 (b)), and (Tw) is refuted (S.2). The re-read of [G] 10.3 (c) above is done in Lemma S.4, and the final
    conditional is Theorem S.6.
- (d) *cf ω is unchanged.* At cf δ = ω the rows are P.3/P.5's, the addresses P.7′'s, and no slot occurs. So Theorem
  P.9 does not depend on §Q, except through S2. ∎

*Cross-check with [EH] 2G.4–2G.5* (p1175ehfull, relayed by the coordinator after §Q was written; its referee 7 was
still running then). [EH] 2G.4 ("letters suffice") and Proposition 2G.5 (PORT's O3) reach the same statement by the
same route:
- letters (block, kind), with alphabet size ≤ |δ| + ℵ0 ≤ ℵ_{j_0} ≤ ℵ_{m−1};
- the Zc slots;
- virtual slots (d, ht_{m−1}(ξ), word) at the first D_bad block d > m whose node has level ≤ m;
- the X-endpoint κ̂_m(ξ) at level m;
- the mixed residue.

Q.5 (a)–(c) is 2G.4 (a)–(c) for these letters, and Q.8 is 2G.4 (d).
- *The inversion that 2G.5 (a) asks PORT to confirm.* Given v, each step is inverted from (block, kind) and the
  next point:
  - a standard step at b, by π_b⁻¹, then ρ̄(·, v)⁻¹ (injective on pred_b(v), [COF] 5.1 (iii)), then ht_b;
  - a route step, X-step or slot, by heights.

  This is P.7′'s injectivity together with Q.5 (a). P.4 is only the forward x/α agreement.
- *Refinements in §Q.*
  - X is added to the copy values at the D_bad blocks (Q.3), not only to the first components.
  - "The first D_bad block with level ≤ m" is where PORT's route stops. Level-(≥ m + 1) nodes take standard steps.
  - The pair residue R^{nd} also catches c-parts whose ψ(c)- or κ̂_{b(ζ)}(c)-chain meets the mixed case (Q.7).
  - Q.6 (b), (c) give the localisation.

*What O3 does not do.* It does not touch O1 or O2. The residues R^{fc} and R^{nd} are exactly where the addresses of x
and α differ (one side a slot, the other an E-endpoint in P_m). On them, Q.8's proof has no common slot to read.

## S. Phase 3: uncountable cofinality, everything except the two residue clauses (from 20:32 CET)

*Brief (coordinator, re-split twice during the phase).*
- Final form: at every non-fixed singular η = ℵ_δ with cf δ > ω, state "(Clean^{fc}) + (Clean^{nd}) ⇒ Row wins ⇒
  LH^0(η)".
- Check every other input at cf δ > ω: [OPP13] N6's outside items; Q.9 (c)'s re-read of [G] 10.3 (c) with fold^X and
  P^X; P.14's own inputs; S2–S4 at cf δ > ω; closing (A).
- Record the A4 corrections: both the "w_ν <_{m−1} x" route and the (Tw) route are closed.
- (Tw) was p1175guess's item. REFEREE-FABLE18 §3 refutes it; that refutation is cited, not re-checked here.

### S.0 Results

- **Lemma S.1** [PROVED] is FABLE18's A4 in exact form.
  - Every selected arm has lev(w_ν, x_ν) = m.
  - The mixed points below w_ν are exactly the two tails T_α ∪ (T_x ∩ w_ν) of the (m − 1)-branches of x and α.
    These tails have equal order type.
  - So (Tw) ⟺ pred_{m−1}(x) = pred_{m−1}(α) ⟺ there is no mixed point.
- **S.2** records the corrections. The condition "w_ν <_{m−1} x_ν" (in P.12, Q.6 (c), P.14, Q.9 (c), §0 (2) and §5
  (O1a)) is vacuous at selected arms. (Tw) is refuted. So both routes are closed.
- **Lemma S.3** [PROVED]: the X entry already separates every mixed pair {m, i} with i ≤ j_0.
  - So both residues consist of mixed pairs with j_0 < i ≤ m − 1.
  - The mixed points that REFEREE-FABLE18 §3.2 forces (α-level ≤ j_0) lie in neither residue.
- **Lemma S.4** [PROVED]: [G] §10's four uses of the count (X6) hold for fold^X and P^X. This is Q.9 (c)'s re-read.
- **Lemma S.5** [PROVED, as a verification]: S1–S4, (Cap^{sel}), [FR] F.4's inputs and P.14's own inputs all hold at
  cf δ > ω.
- **Theorem S.6** [PROVED modulo (Clean^{fc}), (Clean^{nd}) and S.5's list] and **Corollary S.7**:
  - (Clean^{fc}) + (Clean^{nd}) ⇒ Row wins 𝔊^{T,W}_η ⇒ LH^0(η) in README's W_η⁺;
  - and the killer of η⁺.
- **Proposition S.8** [PROVED] fixes one Opponent reply u^{st}. Against it, the two clauses at a pair hold iff the
  window misses both residues. That is a condition on Row's data alone.
- **Proposition S.9** [PROVED] ([F18] A2 states the node half, with REFEREE-FABLE18's fix).
  - No design whose separating data are functions of the level separates the mixed pairs at cofinally many star
    levels. This holds at a D_bad block and for first coordinates alike.
  - A **REMARK** follows: what is left are non-level entries, and the τ/τ′ anti-tags need an (Old-τ)-type witness
    clause, which is OPEN.

### S.1 The arms' (m − 1)-branches (FABLE18's A4)

**Lemma S.1 [PROVED from the walk inequality ρ(u, α) ≥ otp(C_α ∩ u) used in [COF] 6.5 (d)'s proof, (W1), LIT-ρ (b),
(c) and [F] 4.1 (ii)].** Let m ∈ I_c, let ν ∈ Ar ∩ B_m be a limit, let x = x_ν with w_ν <_m x, and let α be the top
of §1. Then:
- (a) pred_m(α) ⊆ w_ν. Hence pred_{m−1}(α) = pred_{m−1}(w_ν) and ht_{m−1}(α) = ht_{m−1}(w_ν).
- (b) Suppose ht_{m−1}(x) = ht_{m−1}(α). This holds in particular if fold^X_m(x) = fold^X_m(α), or if
  fold_m(x) = fold_m(α) in the form of [G] §9.6 / §10. The first entry of either fold is ht_{m−1} (Q.4; [G] 8.24F;
  REFEREE-FABLE18 §2 notes that a fold that records only h′_v(m − 1), as at windowed fixed points, needs
  ht_{m−1} added). Then w_ν ≮_{m−1} x,
  that is, lev(w_ν, x) = m.
- (c) Put I := pred_{m−1}(x) ∩ pred_{m−1}(α), T_x := pred_{m−1}(x) ∖ I and T_α := pred_{m−1}(α) ∖ I. Then:
  - I is an initial segment of both sets, and T_α ⊆ w_ν;
  - the *mixed points*, i.e. the c < w_ν with {lev(c, x), lev(c, α)} = {m, i} for some i ≤ m − 1, are exactly the
    elements of T_α ∪ (T_x ∩ w_ν);
  - on T_α the α-level is ≤ m − 1 and the x-level is m; on T_x ∩ w_ν it is the other way round.
- (d) If ht_{m−1}(x) = ht_{m−1}(α), then otp T_x = otp T_α. So T_x = ∅ iff T_α = ∅, and the following are
  equivalent:
  - pred_{m−1}(α) ⊆ pred_{m−1}(x) (FABLE18's (Tw));
  - pred_{m−1}(x) = pred_{m−1}(α);
  - there is no mixed point below w_ν.
- (e) The first coordinate c of a pair in R^{fc}(x, α), and the stop node ξ of a point of R^{nd}_{pos}(x, α), are
  mixed points (P.11; Q.6 (b)). So both residues are empty if there is no mixed point.

*Proof.*
- (a) Let u ∈ [w_ν, α).
  - C_α ∩ u ⊇ C_α ∩ w_ν = {w_μ : μ < ν}, which has order type ν ≥ ω_m, because ν ∈ B_m = [ω_m, ω_{m+1}).
  - The first step of the walk from α to u gives ρ(u, α) ≥ otp(C_α ∩ u) ≥ ω_m. So u ∉ pred_m(α).
  - For c < w_ν, ρ(c, α) = ρ(c, w_ν) by (W1). So pred_{m−1}(α) = pred_{m−1}(α) ∩ w_ν = pred_{m−1}(w_ν).
- (b) Suppose w_ν <_{m−1} x.
  - Then w_ν ∈ pred_{m−1}(x), and pred_{m−1}(w_ν) = pred_{m−1}(x) ∩ w_ν ([F] 4.1 (ii)).
  - So pred_{m−1}(x) ⊇ pred_{m−1}(w_ν) ∪ {w_ν}, with w_ν above the rest. Hence
    ht_{m−1}(x) ≥ ht_{m−1}(w_ν) + 1 > ht_{m−1}(α) by (a), a contradiction.
- (c) *Initial segment.* Let c ∈ I and c′ < c with c′ ∈ pred_{m−1}(x). Then
  c′ ∈ pred_{m−1}(x) ∩ c = pred_{m−1}(c) = pred_{m−1}(α) ∩ c ([F] 4.1 (ii) twice), so c′ ∈ I. The case
  c′ ∈ pred_{m−1}(α) is the same. T_α ⊆ w_ν by (a).
- (c) *Mixed points.* Let c < w_ν.
  - ρ(w_ν, x) < ω_m, and ρ(c, α) = ρ(c, w_ν) by (W1).
  - LIT-ρ (b), (c) give ρ(c, x) ≤ max(ρ(c, w_ν), ρ(w_ν, x)) and ρ(c, w_ν) ≤ max(ρ(c, x), ρ(w_ν, x)), as in P.12.
  - If c ∈ T_α, then lev(c, α) ≤ m − 1, c ∉ pred_{m−1}(x), and ρ(c, x) < ω_m. So lev(c, x) = m.
  - If c ∈ T_x ∩ w_ν, then lev(c, x) ≤ m − 1, c ∉ pred_{m−1}(α), and ρ(c, α) = ρ(c, w_ν) < ω_m. So lev(c, α) = m.
  - Conversely, a mixed c < w_ν lies in pred_{m−1} of exactly one side, the side of level i. Hence it lies in T_α
    or in T_x ∩ w_ν.
- (d) For v = x and v = α, pred_{m−1}(v) = I ⊔ T_v with I an initial segment. So ht_{m−1}(v) = otp I + otp T_v, and
  left cancellation of ordinal addition gives otp T_x = otp T_α.
  - (Tw) says T_α = ∅, which forces T_x = ∅, that is, equality of the two sets.
  - "No mixed point" means T_α = ∅ = T_x ∩ w_ν. This follows from equality, and it implies T_α = ∅.
- (e) This is the definition of R^{fc} (c < w_ν with levels {m, i}) and Q.6 (b) (ξ < w_ν with levels {m, i}). ∎

*Status of (Tw).*
- REFEREE-FABLE18 (p1175ideas/review/REFEREE-FABLE18.md, §2) confirms A4 (a)–(d) in PORT's design and at ℵ_ω.
- Its §3.2 refutes (Tw) at every cf δ > ω, modulo porting [RE] 3D.2 (a)–(d) to ℵ_δ.
  - The Opponent folds a pred_{j_0} variant of 3D.2's early-split label into the label.
  - Then every arm with the top's label and fold has a mixed point of α-level ≤ j_0.
- This is cited, not re-checked here. By Lemma S.3 those points are in neither residue.

### S.2 Corrections (A4)

- The following places give "w_ν <_{m−1} x_ν" as a sufficient condition for empty residues: P.12's last line;
  Q.6 (c)'s last clause; Corollary P.14's "in particular if w_ν <_{m−1} x_ν"; Q.9 (c)'s last bullet; §0 (2)'s last
  bullet; and §5 (O1a). They stay true as implications.
- But the condition never holds at a selected arm. (Cap^{sel}) gives equal folds, hence lev(w_ν, x_ν) = m by
  S.1 (b).
- The natural repair is (Tw). By S.1 (d), (Tw) is exactly "no mixed point", and it is refuted by the citation above.
- **So both routes are closed.** The hypotheses are now (Clean^{fc}) and (Clean^{nd}) themselves (Theorem S.6).
- Each place listed above now points here.

### S.3 What the X entry already separates

**Lemma S.3 [PROVED from Definition P.3 (the tags at b = j_0 and at successor blocks), P.11, Q.3 and the injectivity
of the 5- and 6-codes].** Let m ∈ I_c. Let v, v′ be vertices and c a common node or first coordinate with
lev(c, v) = m and lev(c, v′) = i ≤ j_0. Then Φ^ρ(v)(κ̂_m(c)) ≠ Φ^ρ(v′)(κ̂_{j_0}(c)), and likewise for Φ^{ρX}. Hence:
- (a) F_v(c; b) ≠ F_{v′}(c; b) for every b < i. So no (c, ζ) with b(ζ) < i lies in J_{vv′}.
- (b) At a D_bad stop κ̂_d(c), the X-entries of v and v′ differ, so the stop is not in A.
- (c) Every pair of R^{fc}(x, α), and every stop node of R^{nd}_{pos}(x, α), has levels {m, i} with j_0 < i ≤ m − 1.
  In particular, the forced mixed points of REFEREE-FABLE18 §3.2 (α-level ≤ j_0) lie in neither residue.

*Proof.* lev*(c, v) = m and lev*(c, v′) = max(i, j_0) = j_0.
- κ̂_m(c) = ht_m(c) < ht_m(v) is a copy position of v in P_m that reads c. It is not the self point, since c < v.
  Its P.3 tag is t = [m = m] = 1, because m is a successor > j_0 ((I1)).
- κ̂_{j_0}(c) is a copy position of v′ in P_{j_0} that reads c, since c ∈ pred_{j_0}(v′). Its tag is 0, by P.3's rule
  at b = j_0.
- Both values are copy values 2·⟨…⟩ + 1, and the code is injective with t as an entry. So they differ.
- (a) For b < i ≤ j_0, the entry t = [lev ≤ b] of F is 0 on both sides. So P.11's X components are compared, and
  they are the two values above.
- (b) Q.3's X entry at a D_bad stop is X_v(d, κ̂_d(c)) = Φ^{ρX}(v)(κ̂_{L*}(c)), so it is the same pair of values.
- (c) R^{fc}'s pairs have b(ζ) < i, so (a) applies. R^{nd}_{pos}'s stops lie in A, so (b) applies. ∎

### S.4 [G] §10's count, re-read with fold^X and P^X (Q.9 (c))

**Lemma S.4 [PROVED from Q.5 (c), (d) and [G] 10.0's list of the places where the count is used].** Let cf δ > ω,
with Φ^{ρX} (Φ^ρ at cf δ = ω_1) and P.11's first components. [G] §10 uses the count (X6) in four places. Each holds
with fold^X_m and P^X in place of fold_m and P^m:
- *Definition 10.3 and 10.3 (c).*
  - Q.5 (c) gives P^X_v: Ω(D_β) → ω_m after fixed ground codings, and fold^X_m(v) < ω_m.
  - 10.3 (c)'s computation is then verbatim: |[D_β]^{<ℵ_m}| = ℵ_m; |Pat(Ω(J))| ≤ ℵ_m^{|Ω(J)|} = ℵ_m for
    |J| < ℵ_m; f < ω_m; and (k, f) codes below ω_m.
- *10.3 (d)* (the maps lie in W_η).
  - fold^X_m(v) and P^X_v are names built from v and u̇ (Q.5 (d)).
  - The extra ground data they read are D_bad, the s_b, the ladders and I_c. All are definable in L from δ (§1).
- *10.4B.* The patterns p_θ: Ω(D_θ) → ω_m that (M)^club_{ℵ_m} takes obey the same bound.
- *10.5 (e).* fold^X_m(α) < ω_m and p* ∈ Pat(Ω(D_{θ*_m})), and both are decided once u̇_α is (Q.5 (c), (d)).

By [G] 10.0 ("The levels used"), the count enters S3 nowhere else. Also, 8.26.1D's step (5) reads 9.7C only through
[G] 9.11's "One convention": equal folds, equal patterns on J ∪ J², Clean, and (x, α) ∈ T^M. Q.8 supplies these for
fold^X and P^X. So S3, and 8.26.1D's use of it, hold with fold^X and P^X. ∎

### S.5 The other inputs at cf δ > ω

**Lemma S.5 [PROVED as a verification; each input is cited at the generality stated in its source].** Let η = ℵ_δ be
non-fixed with cf δ > ω. Every input of Theorem P.9's list holds at η, except P.5, P.6 and P.8, which are
cf-ω devices:
- **S1** ([EH] §2F). It is stated in W_η, in W_η[X_{η⁺}] for P^η × R^{η,τ}, and in W_η⁺, at every successor θ < η.
  Uncountable J* is covered by 2F.1 (d) (row 4).
- **S2** (Q.1–Q.2). These are proved for every ordinal level 1 ≤ m < δ. Their two ambient points do not depend on the
  cofinality:
  - otp(E_θ) ≤ ω_m < η;
  - R-closure below λ ([RE] 3E.11B (a) at η).
- **S3** ([G] 10.2–10.5). [G] 10.0 says that S3 does not use cf δ = ω. I re-checked each step:
  - 10.2A is [FR] 5.1, which holds at every m ∈ J. Limits of any cofinality are handled by [COF] 5.4 ([FR] §5.6's
    table).
  - 10.2B uses only that m and m − 1 are successors ((I1)).
  - 10.3 holds by S.4.
  - 10.4A is a recursion of length ω_{m+1} with □_{ω_m} (10.2D = Q.2).
  - 10.4B uses (M)^club_{ℵ_m} (S1) and [OPP7] 7.2.
  - 10.5 uses:
    - [FR] 5.3's task membership (tasks are finite tuples);
    - [COF] 6.4 (the staircase, stated at ℵ_δ);
    - P.2, whose computation does not use the cofinality of the limit levels (P.14's proof).

  No step reads otp(I_c) or cf δ.
- **S4** ([G] 10.6A–B).
  - 10.6A is cofinality-free ([G] 10.0).
  - 10.6B uses CI_η, which for the ψ fixed in §1 is [OPP13] Lemma 13.2, from LIT-ρ only.
  - 10.6B also uses P.7 (a)'s inclusion J ⊆ J^0 for the rows in play. At cf δ > ω those rows are
    z_a(c, ζ) = ⟨F_a(c; b(ζ)), Φ^{ρX}(a)(ζ)⟩. The first entry of F_a is Φ^0(a)(ψ_a c), and Φ^{ρX}(a)(ζ) determines
    Φ^0(a)(ζ) through Q.3's decoder. So J ⊆ J^0, 10.6B holds verbatim, and Row's moves are never faulty.
- **(Cap^{sel}) and (In3)** ([RE] 3F.2, [G] 8.26D, 8.26.1B at level m). They use the level only through (St), which
  is P.2 (row 12). With S3 they hold at η.
- **[FR] F.4's inputs.** [FR] states F.4 at every non-fixed ℵ_δ of any cofinality ([FR] §5.6). This includes:
  - the staircase of length δ ([COF] 6.4);
  - the fusion's limits of any cofinality ([COF] 6.5);
  - SCP_δ (row 9).
- **(iv).**
  - GCH in V*_η holds by README Lemma 7.5 (b), at every non-fixed η.
  - 8.25E and 8.25G (a)–(e) are level-free (referee item 10).
  - P^η × R^{η,τ} adds no sequence of length ≤ η ([FR] F.3 (b)), so step (2)'s decision is available.
- **Legitimacy of the fixed moves** (8.25E). Φ^{ρX} and F_a read walk data and ground data definable in L from δ and
  I_c, exactly as P.3 does. X is a row value at a walk-determined coordinate ((M4), Q.3).
- **PORT's own items.** P.1–P.4, P.7, P.10–P.12 and Q.3–Q.8 are stated for cf δ > ω. P.4 is used with its proviso,
  and Q.6 handles the D_bad stops.

So, at cf δ > ω, the only inputs of the cf-ω chain still missing are the two residue clauses. ∎

### S.6 The conditional, in final form

**Theorem S.6 [PROVED modulo (Clean^{fc}) and (Clean^{nd}), as stated, and Lemma S.5's list].** Let η = ℵ_δ be a
non-fixed singular cardinal with cf δ > ω, in 𝔻4 over L⁻, with j_0 the base 𝔻4 uses at η. Row's fixed moves are:
- the rows Φ^{ρX} (at cf δ = ω_1: Φ^ρ, and then R^{nd} = ∅) with P.11's first components;
- T^M_η;
- 𝒲 of [G] 10.6B.

Suppose the following, for every assignment in V*_η, every top α and every star level m = n(k̇(α)). For the arm x
that (Cap^{sel}) selects:
- (Clean^{fc}): u_x = u_α on R^{fc}(x, α);
- (Clean^{nd}): u_x = u_α on R^{nd}(x, α).

Then every assignment has a targeted match against the fixed moves in V*_η = W_η[P^η × R^{η,τ}]. So Row wins
𝔊^{T,W}_η. Opponent has no winning strategy in W_η[P^η] ([FR] F.3 (c)), nor in W_η⁺ built over P^η ([FR2] T.2 (b)).

*Proof.* Theorem P.9's steps, with these changes.
- (1) The fusion is [FR] §5.4 at ℵ_δ (S.5).
- (2) r′ decides κ = k̇(α), fold^X_m(α) and P^X_α, where m = n(κ) (Q.5 (d), S.5 (iv)).
- (3) The arm comes from (Cap^{sel}) at η (S.5), with S3 read for fold^X and P^X (S.4). It satisfies:
  - k̇(x) = κ;
  - fold^X_m(x) = fold^X_m(α), and P^X_x = P^X_α on J ∪ J²;
  - (x, α) ∈ T^M_η.
- (4) Q.6 (a) and Q.7 give Clean off the residues.
- (5) Cor Q.9 (a) gives u_x = u_α on J_{xα} ∖ (R^{fc} ∪ R^{nd}). With the hypotheses, this holds on all of J_{xα}.
- (6) The match.
  - k̇(x) = k̇(α).
  - |J_{xα}| ≤ |J^0_{xα}| ≤ ℵ_m < η (P.7 (a), [FR] F.1 (b)). So (x, α) is a targeted dangerous pair, and it is a
    match.
  - No move is faulty, by 10.6B (S.5).
- (7) Density and the transfer, as in 8.26.1D, [FR] F.3 (c) and [FR2] T.2 (b). ∎

*Remark.* The hypotheses concern only the following:
- arms with lev(w_ν, x_ν) = m (S.1 (b));
- mixed points in T_α ∪ (T_x ∩ w_ν) (S.1 (c));
- lower level i with j_0 < i ≤ m − 1 (S.3).

[OPP13] N6 records that, inside §Q, these are the Opponent's only room.

**Corollary S.7 (closing (A) at cf η > ω) [PROVED modulo Theorem S.6 and Corollary P.9A's list read at η].** Assume
S.6's hypotheses in the model where [OPP10] Prop 10.2's step (3) applies the Row win. Then:
- LH^0(η) holds in README's W_η⁺ (unchanged 𝔻4, slot X_{η⁺} = P^η × R^η);
- README Theorem 7.11 (I1, any cofinality) gives a killer of η⁺, and it survives (Lemma 2.7).

*Proof.* Corollary P.9A's proof, verbatim, with Theorem S.6 in place of Theorem P.9 in step (3). Its inputs do not
depend on the cofinality:
- [OPP10] Lemma 10.2A's proof uses only |dom| ≤ η and GCH. T's τ-index ⋃_{b∈J} {b} × ω_{b+1} has size η.
- Prop 10.2's steps (1)–(6) use the following:
  - Lemma 7.5 (b), at every non-fixed η;
  - the λ-strategic closure of S = C(λ) ∗ A(λ) (README §3.3; Definition 3.3 is stated for every singular η);
  - the < λ-closure of T;
  - the product lemma;
  - README Lemma 2.8 and GUESS Lemma 2.1, which are game-level.
- j_0 is 𝔻4's base at η (§1, OPP12 fix P4). So PORT's J* is README's, as 10.2A's splitting R^η / R^{η,τ} needs. ∎

### S.8 One Opponent reply turns the clauses into window avoidance

**Proposition S.8 [PROVED from Q.4, Q.6, Q.7 and P.11's address cases].** Let cf δ > ω. For a vertex a with label
k_a, put m := n(k_a), and define the following from a's walk data and the fixed rows alone:
- e_pos(a, ζ) := 1 if the position address addr_a(ζ) of Q.4 (at level m) ends with an X-step at a D_bad stop, and 0
  otherwise;
- e_fc(a, c, b) := 1 if the c-part addr_a(c; b) either has the letter X, or has the letter ψ or κ̂ρ with an inner
  position address that ends with such an X-step; and 0 otherwise;
- u^{st}_a(c, ζ) := 2·e_fc(a, c, b(ζ)) + e_pos(a, ζ).

This is a legal reply: u_a may be any map D_a → ω_1, and it is played together with k_a. Let (x, α) satisfy k_x = k_α
and Q.6's arm hypotheses. Then:
- u^{st}_x(c, ζ) ≠ u^{st}_α(c, ζ) for every (c, ζ) ∈ R^{fc}(x, α) ∪ R^{nd}(x, α);
- so, when the Opponent replies with u^{st}, (Clean^{fc}) + (Clean^{nd}) at (x, α) holds iff
  J_{xα} ∩ (R^{fc}(x, α) ∪ R^{nd}(x, α)) = ∅.

The second condition is about the rows, the τ-entries and the walk data only. It does not involve u.

*Proof.*
- *ζ ∈ R^{nd}_{pos}.*
  - By Q.6's proof, the chains of ζ for x and for α coincide up to the stop. There the node has levels {m, i}, with
    i ≤ m − 1.
  - The side of level m takes the X-step. The other side ends in a virtual slot (Q.4). So e_pos differs.
- *lev(c, x) ≥ m + 1 and ψ(c) ∈ R^{nd}_{pos}.*
  - c < w_ν, by τ′ as in Q.7. So both levels are ≥ m + 1 (W1′), and ψ_x(c) = ψ_α(c).
  - Both c-parts have the letter ψ. By the first case, exactly one of the inner addresses ends with an X-step. So
    e_fc differs.
- *lev(c, ·) ≤ m, b(ζ) ≥ m + 1 and κ̂_{b(ζ)}(c) ∈ R^{nd}_{pos}.* Both c-parts have the letter κ̂ρ, and the same
  argument applies.
- *(c, ζ) ∈ R^{fc}.* Here c < w_ν, the levels are {m, i}, and b(ζ) < i. The level-m side has the letter X. The
  level-i side has the letter Zc, because b < i ≤ m − 1 (Q.4). So e_fc differs.
- *Conclusion.* The map (e_fc, e_pos) ↦ 2·e_fc + e_pos is injective. R^{fc}, R^{nd} and J_{xα} are defined from z,
  τ and the walk data (P.11, Q.6, Q.7). ∎

*Remark.*
- This is the two-residue form of [OPP13] N6.
- Its first-coordinate half is REFEREE-FABLE18 §3.3's reply [lev(c, v) ≤ n(k_v) − 1], up to the case letters.
- It does not show that the Opponent wins: Row may still find matches at arms whose windows miss the residues.

### S.9 Separation by level-determined data is impossible

**Proposition S.9 [PROVED; the node half is [F18] A2 with REFEREE-FABLE18 §4's fix, derived here independently].**

*(A) Nodes at a block d ∈ D_bad.* Consider any design in which the copy value at a non-self position κ̂_d(ξ) of v
is an injective code of:
- data of any kind;
- an ω-valued tag t_d(L) of L = lev(ξ, v);
- finitely many reads Φ(v)(κ̂_{g_k(L)}(ξ)), for k < n_d(t_d(L)), with L ≤ g_k(L) < d.

A read at a block j ≥ L is a copy value reading ξ, and its P.3 tag σ_k(L) is a function of (j, L) alone. Say that the
design *separates {m, i} at d by levels* if one of the following holds:
- t_d(m) ≠ t_d(i);
- σ_k(m) ≠ σ_k(i) for some k;
- g_k(m) = g_k(i) ≥ m for some k, i.e. a common ξ-reading read at a block ≥ m. From there P.4's route would reach
  block m, where the tags [L = m] differ. This alternative is counted as separating even when that route meets a
  ladder block or D_bad, which only strengthens the conclusion.

These are the ways in which the levels alone contradict equal copy values at κ̂_d(ξ). Then there are cofinally many
m ∈ I_c ∩ d with some m′ ∈ I_c, m′ < m, such that {m, m′} is not separated at d by levels.

*(B) First coordinates.* The same holds for P.11-type components F_a(c; b) built from:
- an ω-valued tag t_b(L) of L = lev(c, a), for b = b(ζ);
- finitely many reads Φ(a)(κ̂_{g_k(b,L)}(c)) with g_k(b, L) ≥ L.

For every b, there are cofinally many m ∈ I_c ∩ (b, δ) with some m′ ∈ I_c ∩ (b, m) such that {m, m′} is not
separated. This extends P.13 (c).

*Proof.*
- (A) Put t̃(L) := ⟨t_d(L), σ_0(L), …, σ_{n−1}(L)⟩, where n = n_d(t_d(L)). It is ω-valued.
  - I_c ∩ d is cofinal in d and cf d > ω. So some fibre M of t̃ on I_c ∩ d is cofinal in d.
  - Let m′ := min M and e := max_{k<n} g_k(m′) < d. Here n is constant on M.
  - Every m ∈ M with m > e has t̃(m) = t̃(m′), so the first two alternatives fail.
  - Also g_k(m′) ≤ e < m for every k, so the third fails too.
- (B) The same argument, with d replaced by δ (cf δ > ω) and I_c ∩ d by I_c ∩ (b, δ). ∎

*REMARK (what is left) [the implication PROVED as [EH] 2E.4 (a)'s proof; the clause OPEN].*
- The separating data must be non-level entries: ψ-reads, the standard-step value, or Row's generic τ/τ′.
- For τ′, the critical set of arm μ is C_μ := T_α ∪ (T_x ∩ w_μ). By S.1 (a), (c), (W1) it is computed from
  (w_μ, x_μ) alone.
- Consider the arm clause "τ′_{x_μ} = 0 on C_μ, and τ_{x_μ}(d, κ̂_d ξ) = 0 for ξ ∈ C_μ and d ∈ D_bad ∩ (m, δ)". Add a
  top rule forbidding 0 at every point that is critical for some arm. This forbids at most two values per coordinate,
  with (IK^κ).
- Together they empty both residues: F, or the copy value at the stop, then differs at every mixed point.
- But the clause is a node-dependent witness clause, of [EH] 2E.4's (Old-τ) kind, which is OPEN.
- A node c ∈ T_α is critical for every arm whose split lies below c. So a top-side anti-tag cannot work without some
  restriction on the arms.

## 5. What is still open (exact list)

*For cf δ = ω (Theorem P.9), scope items (all four now closed or treated elsewhere):*
- **S1.** CLOSED by [EH] §2F (2F.1–2F.3′), refereed: (M1)–(M4) at every successor θ < η in every model needed,
  and the count at |δ| ≤ ℵ_{m−1}.
- **S2.** CLOSED by §Q (Lemmas Q.1–Q.2): [ADG] 13.1–13.2 at η for every ordinal level 1 ≤ m < δ.
- **S3.** [G] 8.26A, 8.26B (the diagonal system and (M2)'s diagonal choice) and 8.25B's pattern tasks at infinite m. Treated in [G] §10.2–10.5 (p1175guess), labelled PROVED modulo S2 there; not re-checked here.
- **S4.** README Prop 8.8 / Cor 8.9 (a) (commitments) for [FR] F.1's rows, read as the design with all blocks full. Treated in [G] §10.6 (p1175guess), labelled PROVED there; not re-checked here.

*Inherited from ℵ_ω, unchanged:*
- closing (A) is settled by [OPP10] 10.2 and transfers to η (Cor P.9A). Closing (B) (BOUND.md B.6) is not needed;
- 8.26.1G's transfer to the truncation;
- every refereed input of 8.26.1D, whose status is as recorded there.

*For cf δ > ω (updated in §S; the conditional is now Theorem S.6 / Cor S.7):*
- **Everything except the two residue clauses is checked at cf δ > ω** (S.4, S.5): S1–S4, (Cap^{sel}), [FR] F.4's
  inputs, P.14's own inputs, the re-read of [G] 10.3 (c) with fold^X and P^X, and closing (A).
- **O1 = (Clean^{fc}) and O2 = (Clean^{nd}) (cf δ ≥ ω_2 for O2), OPEN.** For the arm x that (Cap^{sel}) selects,
  u_x = u_α on R^{fc}(x, α), resp. R^{nd}(x, α). What is known:
  - the arm always has lev(w_ν, x_ν) = m, and the mixed points are the two tails T_α ∪ (T_x ∩ w_ν) (S.1);
  - the capture routes are closed: "w_ν <_{m−1} x_ν" is vacuous (S.1 (b)), and (Tw) is refuted (REFEREE-FABLE18 §3,
    modulo porting [RE] 3D.2 to ℵ_δ);
  - the X entry separates the mixed pairs of lower level ≤ j_0, so only j_0 < i ≤ m − 1 is left (S.3);
  - against one Opponent reply, the clauses are equivalent to "J_{xα} misses both residues", a question about the
    rows, the τ-entries and the walk data (S.8);
  - level-determined data cannot separate (S.9). What remains are non-level entries (ψ-reads, standard-step values)
    and τ/τ′ anti-tags, which need an (Old-τ)-type witness clause (S.9's REMARK; [EH] 2E.4; OPEN).
  - Open sub-question: does a pred_i variant of 3D.2's label (i > j_0) force mixed points with j_0 < i ≤ m − 1 at
    selected arms?
- **O3.** CLOSED by §Q: P.11 (c) and the R^{nd} reduction, i.e. 8.24F–G extended by first-coordinate and virtual node slots (Q.4–Q.8, Cor Q.9). What remains at cf δ > ω is exactly O1 and O2, with R^{nd} now the pair residue generated by the mixed-case set R^{nd}_{pos} of Q.6. R^{nd}_{pos} is localised as R^{fc} is and has size ≤ ℵ_{m−1}; R^{nd} itself is only bounded by ℵ_m.

## 6. Referee record

**Blind referee (Claude Opus, read-only, no web), 1 Jan 2027, about 19:29–19:41 CET, on §§0–5 as written at 19:28.**
The launch was recorded at 19:28:43 CET. §3A and the 19:35 S1 update were added after the launch and were not in its
copy.

**Verdict: no item WRONG.** Item by item:
- P.1: HOLDS (nit: cite GCH in V*; applied).
- P.2: HOLDS modulo the zero links, which are correctly sourced (cosmetic: index from j_0; applied).
- P.3–P.4: HOLDS WITH FIX. The copy clause is ζ ≤ ht_b(v); the self point needs a tag convention. The Remark's stop
  tag at bounded limits is 0. Both applied.
- P.5–P.6: HOLDS. "m ∈ K" suffices.
- P.7 (a): HOLDS WITH FIX. The code must satisfy ⟨a, …⟩ ≥ a, and F.1's copy format has no E, so the decoder is
  p(…) = 2·p(a) + 1. Applied; P.7 (b) now reads E from Φ^ρ's own copy values. "8.24C unchanged" holds at m ∈ I_c
  only; applied.
- P.8: HOLDS WITH FIX. At the self point the node read is x itself, so "ξ ≤ x"; (IK^κ) still kills it. Applied.
- P.10: HOLDS.
- P.11 (a), (b) and P.12: HOLD. X must use max(lev, j_0), and the second clause must be read pairwise, with the
  Z-slot exempt from "endpoint in A". Both applied.
- P.13:
  - (a) HOLDS;
  - (b) HOLDS once made per vertex (the top α has cofinally many levels on pred_d(α)); applied;
  - (c) HOLDS for level-function tags only; wording applied;
  - (d) is not proved and is relabelled REMARK.
- P.9 / P.14: the substitution list is essentially complete, and no missed use of ℵ_ω changes the argument. Added to
  the modulo list:
  - V* ⊨ GCH;
  - 8.25G (a)–(e) and 8.25E's legitimacy of fixed moves;
  - closing (A), which is PROVED at ℵ_ω by [OPP10] (now Cor P.9A).
- Labels that overclaimed, now fixed:
  - P.11 (c) → SKETCH;
  - P.14 (b) now lists the R^{nd} reduction (SKETCH);
  - P.14's modulo list is now P.1–P.4, P.7, P.10–P.12;
  - P.13 (d) → REMARK.

**Referee 2 (blind, Claude Opus, read-only, no web), 1 Jan 2027, about 19:44–19:50 CET, on §3A and the S1 update.**
**Verdict: HOLDS WITH FIXES; nothing WRONG.**
- (1) The I-tag is a coarse level: HOLDS. The cosmetic "< m" becomes "≤ m"; no gap condition on I is needed.
  Applied.
- (2) The node-side remark overclaimed ("no analogue"): a windowed non-fixed design is not excluded. Reworded in §0
  and §3A.
- (3) Cor P.9A: HOLDS. Each step of [OPP10] 10.2 is available at non-fixed η: README 7.5 (b), §3.3 / 7.10 (b),
  Lemma 2.8, GUESS 2.1 and Theorem 7.11 are general. The label wording was restored.
- (4) S1: HOLDS WITH FIX. The citations are now (M3) = 2F.0, (M4) = 2F.2, and the (S1)/(S2) of 2F.3 come from
  P.1 (a) + P.7′ (not 2F.3′ bare). The x/α address equality is P.8. Applied.

**Referee 3 (blind, Claude Opus, read-only, no web), 1 Jan 2027, about 20:02–20:12 CET, on §Q as frozen at 20:02.**
**Verdict: no failing step; every PROVED core holds.** Item by item:
- Q.1: HOLDS.
  - Every point of [ADG] 13.1 that depends on the cardinal or on the finiteness of m is listed in Q.1. Limit m is
    also fine.
  - Citation fix: [S] 4.0 (ii) at ordinal levels is [COF] Lemma 5.1 (ii), not 12.8.
  - The "two/three points" wording was aligned. Both fixes applied.
- Q.2: HOLDS.
- Q.3: HOLDS. L* < b, and the 6-code and decoder leave P.4, P.7, P.7′, P.10–P.12 unchanged.
- Q.4, Q.5: HOLD.
  - The case split is a partition. Inversion works in every case, and the counts are right at every m ∈ I_c.
  - Wording fix in Q.5 (c): slots have no endpoint, so 2F.3's (S2) is not literal; slots are counted by (b).
    Applied.
- Q.6: HOLDS.
  - The X-comparison is needed only when L_x = L_α = m.
  - P.4's induction can be run block by block.
  - A stop after zero route steps is covered.
- Q.7: HOLDS. The residue list is complete, since mixed levels with t = 1 are harmless. Nit "lev(c, x)" applied.
- Q.8: HOLDS. A slot is only an index.
- Q.9:
  - (a) and (d) HOLD.
  - (b) HOLDS WITH FIX. Only R^{nd}_{pos} has size ≤ ℵ_{m−1}; the pair residue R^{nd} is only bounded by ℵ_m.
    Applied, in Q.9 (b) and §5.
  - (c) HOLDS WITH FIX. The quoted line is [G] 9.11's, not 9.7's. Also, S3 ([G] 10.1, 10.3 (c)) must be re-read with
    fold^X and P^X at cf δ > ω. Applied.
- No label changed.

**OPP12 (referee round 18, [OPP12] OPP12.md)** on P.1–P.9, Cor P.9A,
P.10, P.13: HOLD WITH FIXES, nothing fails. Applied (viernes,  1 de enero de 2027, 20:32:08 CET): P1 (table row 8 now P.2 (a)'s form); P2 (Lemma P.4A = OPP12
Lemma 12.1, cf ω only, with the injectivity-through-records and cf-ω_1 remarks); P4 (§1: j_0 is 𝔻4's base at η);
P3 (Remark P.8A, τ′ redundant, cited, not re-refereed).

**OPP13 (referee round 19)** on §Q: S2 (Q.1–Q.2) HOLDS, O3 (Q.3–Q.9) HOLDS, nothing wrong, no gap. Wording fixes
applied (viernes,  1 de enero de 2027, 20:42:02 CET): ψ fixed to README §2.1's explicit ψ in §1 (CI_η = [OPP13] Lemma 13.2); N1 (self point: only the
parity is used; one convention fixed in §1); N5 (R^{nd}_{pos}: a route of length 0 at a D_bad block included).
N6 (the Opponent's room in §Q at cf δ > ω is exactly (Clean^{fc}) and (Clean^{nd}), at arms with lev(w_ν, x_ν) = m)
is taken up in §R.
