# MAP: master dependency map for the refutation of Erdős #1175 at κ = ℵ1

p1175glob, 1 Jan 2027. Version 16:08 CET (times from `date`): it takes in the interface audit (p1175audit/AUDIT.md, whose assembly chain
all MATCHes) and its open list O1–O10. Labels as everywhere in the pipeline. "Refereed" means a blind Opus referee
found no failure, and its fixes are applied.

**Goal.** Con(ZFC) ⇒ Con(ZFC + GCH + "no cardinal is a witness for ℵ1").

**Route.** Force 𝔻4 over L⁻ = L cut at its least inaccessible (TOWER §2). First all Q(σ). Then the levels
F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν). At a non-fixed singular ν the X-slot is X_{ν⁺} = P^ν × R^ν; at a fixed point it
is P^ν.

By [G] Lemma 1.1 it suffices that every successor μ ≥ ℵ2 has a killer. TOWER Theorem 5.3 (refereed; hypothesis
restated 15:17 per the audit) reduces this to three things:
- (a) [ELC] at successors of regulars. This is PROVED (TOWER Cor 3.3).
- (b) a **Row winning strategy at every singular η**:
  - at non-fixed η, **LH^free(η)**: Row wins 𝔊^{T,W}_η in W_η[P^η × R^η], e.g. with the π-rows Φ^π;
  - at fixed points, LH^glob(η): Row wins in W_η[P^η].

  Either way the strategy survives to W_η⁺ ([G] Lemma 5.2), and P_Λ^η builds the killer at every cofinality
  ([U] 8.1, [COF] 2.1). Each LH splits into a label layer, the 𝔖^{0,T} layer (υ ≡ 0) and the reply layer (all υ).
- (c) the literature items (O10).

## Backbone already PROVED (modulo [LIT])

| layer | non-fixed singulars | fixed points, cf ω | fixed points, cf > ω |
|---|---|---|---|
| label layer (Theorem D, rows, (W)) | TOWER 4.3, 5.2 (refereed) | COF 13.4, 13.17 (refereed R5–R10); in 𝔻4: TOWER 10.3–10.8 (refereed R2, no FAILS); (W) and targets: TOWER §14 (refereed R4) | COF 14.2–14.4 (hybrid designs; refereed R11, no error); in 𝔻4: TOWER 12.1–12.7 (refereed R3, no FAILS); (W) and targets: TOWER §14 (refereed R4) |
| 𝔖^{0,T}, fixed π-rows (υ ≡ 0) | GUESS 8.6 (Referee 4); FREE F.4 + F.7 in 𝔻4 (Referee F1) | free phase 2 in progress (O6) | none yet (O6) |
| reply layer (all υ) | **open (O1, O2)** | none (O6) | none |
| design (cardinals, GCH, scheduling, [ELC] positions, R^η slot) | TOWER §§1–3, Lemma 9.3; FREE F.8 (Referee F1) | TOWER §10 | TOWER 12.1–12.2 (st and positions at any cofinality) |

Off the critical path:
- TOWER 9.1–9.2 (SCP_m⁺ and Theorem R_m in 𝔻4);
- GLOBAL §§3, 7, 9 (designs 𝔻1/𝔻2, superseded);
- the J3 / gamma / direct branch (a large-cardinal host or the C• route; not needed over L⁻).

## Open items (p1175audit §4, with status at 16:08)

| # | open item | where | status / what it closes |
|---|---|---|---|
| **O1** | reply layer at ℵ_ω in 𝔻4: (RL^π), every assignment (k, u) in W_η[P^η × R^η] has a targeted match against the fixed π-rows with commitments | **duel**: opp (adversary: accidental-point attack analysed, residue = ω_1/ω_2-valued data at shared old points; now testing FABLE11 §I3 "echo attack" vs "θ* after the fusion") vs reply (Row side: (W) self-contained in REPLY §3C.1; ladder-extension ⊴, interval killing, late free value + pinning, reduction to one liveness statement (LIVE) in progress; full-domain liveness refuted); guess §8.13–8.14 (obstruction 8.14(b)) | **OPEN, the main gap.** Closes LH^free(ℵ_ω) |
| O2 | O1 at every other non-fixed singular, any cofinality | free (phase 2, from 15:19): the **non-reply parts** — GUESS Thm 1.1 at cf η > ω with [COF] 2.1; Theorem M / Cor M.1 and OPP3 §F (P1, F1–F4) at ℵ_δ. Finding: Theorem M_δ's transversal step ("sparse ⇒ CT transversal") holds through successors and singulars but FAILS at a weakly inaccessible below η (Fodor), so M_δ holds in L⁻ / 𝔻4. The reply part itself: after O1 | the non-reply parts are in progress; with O1 at ℵ_δ this closes LH^free at all non-fixed η, hence TOWER Cor 5.4: no witness ≤ φ_0 |
| O3 | cf-ω fixed points in 𝔻4: the label layer | glob: TOWER 10.3, 10.7, Cor 10.4, 10.8 | **DONE**: refereed R2 (no FAILS, fixes applied, TOWER §11); the upper layers are O6 |
| O4 | [COF] 13.18 (one segment model) | cof | SKETCH; not needed for 𝔻4 |
| O5 | fixed points of uncountable cofinality (the first is φ_{ω1}) | **rows: cof §14 (COF.md 15:32: hybrid designs — windows inside the intervals of a club c ⊆ F of type cf η, full [F]-blocks at its limit points; Thm 14.2 rows, Lemma 14.3 existence for s_0 ≥ cf η, Thm 14.4 label layer; refereed R11 15:47, no error, 8 small fixes; COF Cor 14.9: in V_κ^{L[K]}, κ least inaccessible of L, the label layer at every singular).** Capture side and 𝔻4: glob TOWER §12 (Lemma 12.1 st at any cofinality, Thm 12.3 SCP, Thm 12.4 χ(H^{(J′,η)}) > η, Cor 12.5 plug-in, **Cor 12.7 label layer in 𝔻4**, Cor 12.8 label layer at every singular in 𝔻4; refereed R3, no FAILS) | **label layer CLOSED (in 𝔻4; COF §14 refereed R11, fixes checked in TOWER Remark 12.9).** The upper layers at these η are O6 |
| O6 | 𝔖^{0,T} and reply layers at all fixed points | free (phase 2): the **𝔖^{0,T} part** at the cf-ω fixed points — F.4 at [COF] §13's fixed points (13.4, 13.17), using TOWER 10.7 / 10.8. At cf > ω fixed points (hybrid rows, COF 14.4 / TOWER 12.7): **cof phase 5** (coordinator, 15:52). (W) and targets for the windowed and hybrid rows: **DONE, TOWER §14 (Prop 14.2, Cors 14.3–14.4; refereed R4, 2 small fixes)**: no faulty moves at any fixed point. Level-exactness (TOWER 14.5, scope amended 16:01; Remark 14.6): the gap affects only the rows of TOWER 14.0 (d^b on the aligned edges H′_b), levels ≤ s_0, and edges outside H^π. For FREE2 D.1–D.3's (A″)-rows (d^b on H″_b, E-data at J*), (SL^T) holds on the T^π-targets: PROVED at cf ω (FREE2, referee F2), at cf > ω written as COF §15 (Lemma 15.1, PROVED there, not yet refereed), so SKETCH in TOWER until a referee of COF 15.1. §14's commitments serve these rows too (TOWER 14.6, refereed R5; the commitments themselves stay non-level-exact, which (SL^T) does not need). The reply part: nobody (after O1) | 𝔖^{0,T} part in progress; with O1 there and O3 this gives no witness ≤ φ_{ω1} (TOWER Cor 10.9) |
| O7 | restate TOWER Def 2.3 / Thm 5.3 and GLOBAL Thm G, §3.1 | glob | **DONE 15:16–15:18**: TOWER 2.2 (X_{η⁺} = P^η × R^η), LH^free(η), Thm 5.3, Cor 5.2 addendum, Remark 4.3(5) (no B_pre captures); GLOBAL banner and §3.1 (P_Λ over any GCH model) |
| O8 | referees: GUESS 8.15; TOWER §§9–10, §12 | guess; glob | TOWER §§9–10 done (R2, 15:26); TOWER §12: done (R3, 15:42, no FAILS); FREE F.1–F.8 done (F1); GUESS 8.15 pending |
| O9 | optional: GUESS I1 at cf θ > ω | nobody | not needed now that R^η is placed (O7) |
| O10 | literature: [LIT-IT], [LIT-CF] (with T-Q3 for 𝒬 ∗ 𝕃ev), [LIT-ℵ1], LIT-ρ, LIT-LHR, [E, Lemma 8.2] / [COF] Cor 1.3, [U] 8.1, [COF] 2.1 | — | cited, not re-proved |

## What closes what

- **Label layer: done at every singular in 𝔻4 over L⁻** (TOWER Cor 12.8 = Cor 5.2 + 10.4 + 10.8 + 12.7), all refereed
  (COF §14: R11; TOWER §12: R3), modulo [LIT] only.
- O1 + O2 give a set model over L with no witness ≤ φ_0 (TOWER Cor 5.4).
- Adding O6 at the cf-ω fixed points gives no witness ≤ φ_{ω1} (TOWER Cor 10.9).
- Adding O6 at all fixed points, and [LIT-CF], gives the full refutation (TOWER 5.3).

**In one line: after the label layer, the refutation needs exactly the upper layers.** These are:
- O1/O2, the reply layer at non-fixed points;
- O6, the 𝔖^{0,T} and reply layers at fixed points of every cofinality.

O1 is the hard core. Everything else is PROVED, or awaits a referee (GUESS 8.15).
