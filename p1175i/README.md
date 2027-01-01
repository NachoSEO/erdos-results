# Erdős #1175, seventh follow-up: Row wins the row game at ℵ_ω and at every singular of cofinality ω, so in a model of GCH (a class forcing over L⁻) the successors of these singulars have killers; and a set-forcing model over L with no witness for ℵ1 up to ℵ_{ω_1}

**Author:** Nacho Mascort (with Claude, Anthropic).

**Claim: partial. This does NOT settle #1175.** Everything here is about κ = ℵ1 and about singular cardinals of
cofinality ω; most of the text is about one of them, ℵ_ω. In the design 𝔻4 over L⁻ of our sixth follow-up
[[H]](../p1175h/) (Gödel's L cut at its least inaccessible, so Con(ZFC) suffices), we prove, modulo cited literature
**and our working notes (shipped in [`notes/`](notes/), §2.2)**:
- **Theorem 1.** In W_η[P^η × R^{η,τ}], η = ℵ_ω, **Row wins the row game 𝔊^{T,W}_{ℵ_ω}** of [G5] with fixed moves.
  This is the reply layer at ℵ_ω, which [H] left open (its O1).
- **Theorem 2.** Hence LH^0(ℵ_ω) holds in [H]'s unchanged 𝔻4, and by [H] Theorem 7.11 **ℵ_{ω+1} has a killer** in
  (L⁻)^{𝔻4}, a model of GCH: a triangle-free graph of chromatic number ℵ_{ω+1} with no subgraph of chromatic number
  exactly ℵ1.
- **Theorem 3** (the bounded theorem). In a set-forcing extension L^{𝔻^b} of L (𝔻^b is 𝔻4 cut at ℵ_{ω·2}, with one
  slot changed), GCH holds, every successor cardinal in [ℵ2, ℵ_{ω·2}) has a killer, and **no cardinal ≤ ℵ_{ω·2} is a
  witness for ℵ1**. This is PROVED modulo the same inputs (without class forcing). Its transfer of Theorem 1 to the
  truncation first rested on an input (Red), that the proof of Theorem 1 uses its ground only through seven listed
  facts. (Red) is now proved by a line-by-line audit (Proposition B.9 of our note BOUND.md), written while this
  package was being assembled and refereed once (BD-P6-1: HOLDS WITH FIXES; fixes applied, not re-refereed) (§12.4).
- **Theorem 4** (every singular of cofinality ω). In [H]'s 𝔻4, at **every singular η of cofinality ω**, Row wins
  𝔊^{T,W}_η with fixed moves, LH^0(η) holds, and **η⁺ has a killer** in (L⁻)^{𝔻4}. For η = ℵ_ω this is Theorems 1–2.
  The other cases (the non-fixed ℵ_δ with ω < δ, and the fixed points of the ℵ-function of cofinality ω) are ports
  of Theorem 1 in our notes, written and refereed (most steps once) while this package was assembled (§11A).
- **Theorem 5** (the bound ℵ_{ω_1}). In the set-forcing extension L^{𝔻^{ω_1}} of L (𝔻^{ω_1} is 𝔻4 cut at ℵ_{ω_1},
  with [H]'s slots), GCH holds, every successor cardinal in [ℵ2, ℵ_{ω_1}) has a killer, and **no cardinal ≤ ℵ_{ω_1}
  is a witness for ℵ1**. All singulars below ℵ_{ω_1} have cofinality ω and none is a fixed point, so this combines
  Theorem 4's non-fixed case, read inside the truncation by a second line-by-line audit, with the method of Theorem 3.
  It is PROVED modulo its listed inputs (without class forcing), and was written and refereed once (BD-P7-1 on the
  model side, RE-K on the chain side) while this package was assembled (§12.7).

As far as we found (§13), this is the first model with 2^ℵ0 < ℵ_ω (here GCH) in which a successor of a singular
cardinal is not a witness for ℵ1. With a large continuum this was known: Komjáth, "Subgraph chromatic number" (2002),
Theorem 3.

**What is not done.** [H]'s global hypothesis (RL) / LH^0 at every singular is still open at the singulars of
uncountable cofinality (non-fixed ℵ_δ with cf δ > ω, and fixed points of uncountable cofinality; §14). So we get no
model in which no cardinal at all is a witness for ℵ1, and #1175 at κ = ℵ1 is not decided in ZFC or in any model.

This note follows our submissions uepndq (shift graphs; DOI
[10.5281/zenodo.25843110](https://doi.org/10.5281/zenodo.25843110)), mqun6j (our first follow-up,
[p1175c](https://github.com/NachoSEO/erdos-results/tree/main/p1175c); see the correction in §13),
[[D]](https://github.com/NachoSEO/erdos-results/tree/main/p1175d) (EPAD zkbsha),
[[E]](https://github.com/NachoSEO/erdos-results/tree/main/p1175e) (EPAD 92uv72),
[[F]](https://github.com/NachoSEO/erdos-results/tree/main/p1175f) (EPAD dzzqeq),
[[G5]](https://github.com/NachoSEO/erdos-results/tree/main/p1175g) (EPAD rk3s8y) and the sixth follow-up
[[H]](../p1175h/) (published in this repository, not yet submitted; this package's submission covers both).
Results of [H] are cited by their numbers there, for example [H, Theorem 7.11], [H, Cor 9.3], [H, §3.3]; we do not
repeat them.

Every result is labelled **PROVED**, **PROVED modulo X** (X a cited result, named where it is used), **SKETCH**,
**HOPE** or **OPEN**, as in the working note it comes from. "Refereed" means checked by a blind AI referee (a Claude
agent, named as in §15). **No human has checked any of this.** The README was written from our working notes, shipped
in [`notes/`](notes/) (snapshot of 1 Jan 2027; see [`notes/README.md`](notes/README.md)). Each item gives its note
label in brackets, for example [GS 9.11] = GUESS.md Theorem 9.11 (legend in §2.2). GUESS.md §9 is a linear,
self-contained exposition of Theorem 1, written as the source of this package. §§3–10 below follow it step by step,
with full statements and the outlines of its proofs; the full proofs are in the cited note sections.

## 1. Summary

### 1.1 The problem

Formal Conjectures, `FormalConjectures/ErdosProblems/1175.lean`, main statement, tagged `research open` (quoted in
full in [H, §1.1]): for every uncountable κ, is there μ such that every graph of chromatic number μ has a
triangle-free subgraph of chromatic number κ? Such μ is a *witness* for κ. A *killer* of μ ([D, §3]) is a graph of
chromatic number μ with no triangle-free subgraph of chromatic number exactly ℵ1; μ is a witness for ℵ1 iff μ has no
killer. The killers built here are triangle-free with no subgraph at all of chromatic number exactly ℵ1, so they are
killers. A model in which every successor μ ≥ ℵ2 has a killer has no witness for ℵ1 [H, Lemma 9.0]. Its bounded form
[BD B.8]: if every successor μ with ℵ2 ≤ μ < κ has a killer (κ a limit cardinal), no μ ≤ κ is a witness.

### 1.2 The results

Let η = ℵ_ω and λ = η⁺ = ℵ_{ω+1}. W_η is the model of [H]'s 𝔻4 over L⁻ just before the slot X_{η⁺} [H, Def 3.3];
W_η⁺ is the model just before the builder P_Λ^η. R^{η,τ} is [H]'s free coordinate R^η with *anti-tag* entries
added (§3). Put V* := W_η[P^η × R^{η,τ}]. (In Theorem 4 only, η is any singular of cofinality ω.)

**Theorem 1 (Row wins 𝔊^{T,W}_{ℵ_ω}) [GS 9.11 = GS 8.26.1D]. PROVED modulo the items of §§3–9 and their inputs
(table in §10.2); refereed: GS-R15 on the composed statement (CORRECT WITH FIX, applied), GS-R16 on the exposition
(no step WRONG, no GAP), GS-R17 on the restructured fusion and transfer (Theorem 1 CORRECT); adversaries O-R15 and
O-R16 (one referee agent, §15) found no escape.** In V*, Row's fixed moves (z^fin, T^M, 𝒲) of §5 make no faulty move, and every assignment of
labels and replies has a targeted match. So Row wins 𝔊^{T,W}_η with these fixed moves.

**Theorem 2 (closing (A): LH^0(ℵ_ω) in [H]'s 𝔻4, and a killer of ℵ_{ω+1}) [GS 9.12B = OPP10 Prop 10.2]. PROVED modulo
Theorem 1, [H] Lemma 2.8, [GS] Lemma 2.1, the λ-strategic closure of C(λ) ∗ A(λ) [H, §3.3] and [H] Lemma 7.5(b); the
killer also modulo [H] Theorem 7.11 (itself modulo [G5] §§4–7; the [COF] 2.1, 2.3 of its label are not needed at
cofinality ω, [BD] B.6′), [H] Lemma 3.4, (SC1), [H] Lemma 2.7
and [LIT-CF]; refereed: O-R16 (Lemma 10.2A HOLDS; Proposition 10.2 HOLDS WITH FIX, applied), GS-R17.** In [H]'s own
W_η⁺ (with [H]'s slot X_λ = P^η × R^η), Opponent has no winning strategy in 𝔊^{T,W}_η. So LH^0(ℵ_ω) holds in [H]'s
unchanged 𝔻4, and after P_Λ^η there is a killer of ℵ_{ω+1}, which survives to (L⁻)^{𝔻4}.

**Theorem 3 (the bounded theorem) [BD Theorem B, final form §9.5]. PROVED modulo: Theorem 1 and the lemmas in its
dependency chain, with [OPP10] Prop 10.1, read over any ground with the hypotheses of Proposition B.9; the literature
list (L) of [H, §2.5] without [LIT-CF]; and the refereed working-note results behind [H] Theorem A (i)–(ii); refereed:
BD-P5-1 ("No failing mathematical step. Every PROVED item holds relative to its stated inputs, some only after
citation or list fixes") and its second pass BD-P5-2 ("Every fix holds, (Red) is now honest, and no mathematical step
fails"), then BD-P6-1 on Proposition B.9, which replaces (Red) ("B.9 HOLDS WITH FIXES. No (OTHER) use of the ground
was found"; fixes applied by BOUND's author, not re-refereed).** Let 𝔻^b be [H]'s 𝔻4 truncated at ℵ_{ω·2}, with the
slot at ℵ_{ω+1} changed to X_λ := P^η × R^{η,τ} (closing (B)). 𝔻^b is a set forcing in L. In V^b = L^{𝔻^b}:
- (i) V^b and every intermediate model satisfy ZFC + GCH and have the cardinals and cofinalities of L;
- (ii) Row wins 𝔊^{T,W}_{ℵ_ω} with fixed moves in W_η[X_λ] of 𝔻^b;
- (iii) every successor cardinal μ with ℵ2 ≤ μ < ℵ_{ω·2} has a killer; in particular ℵ_{ω+1} has one;
- (iv) no cardinal μ ≤ ℵ_{ω·2} is a witness for ℵ1.

With [H]'s own slot P^η × R^η in place of X_λ, (i), (iii) and (iv) hold, with LH^0(ℵ_ω) in W_η⁺ in place of (ii),
through closing (A) in the truncation [BD Remark B.6′], which reads
Theorem 1 through B.5 and so through B.9 (§12.5).

**Theorem 4 (every singular of cofinality ω) [RE Theorem 3I.1]. PROVED modulo the inputs of three chains of our notes
[RE 3I.6], one for each kind of singular of cofinality ω; the killer also modulo [H] Remark 9.2′ (F-R2), [H] Theorem 7.11 (modulo [G5] §§4–7),
[H] Lemma 3.4, and [H] Lemma 2.7 with (SC1) and [LIT-CF]; refereed: RE-J on the statement and the fit of the chains (CORRECT WITH FIX,
applied), and each chain's new steps at least once (§11A).** In [H]'s 𝔻4 over L⁻, let η be any singular cardinal of
cofinality ω. Then Row wins 𝔊^{T,W}_η with fixed moves in W_η[P^η × R^{η,τ}], LH^0(η) holds in [H]'s W_η⁺, and η⁺
has a killer in (L⁻)^{𝔻4}. The cases: η = ℵ_ω is Theorems 1–2; a non-fixed η = ℵ_δ with ω < δ < η is [PO] Theorem P.9
with Corollary P.9A; a fixed point of the ℵ-function is [RE] Theorem 3H.6 with Corollary 3H.7.

**Theorem 5 (the bound ℵ_{ω_1}) [BD Theorem B′, §10.5 with 10.7]. PROVED modulo its listed inputs: at the singulars
ℵ_δ, ω < δ < ω_1, [PO] Theorem P.9 with its refereed inputs ((T1)_δ), read over W_{ℵ_δ} of the truncation by [RE]
Theorem 3J.1 ((T2)_δ) with Proposition 3J.2 ((Red)_δ, a verification by three audit readers); at ℵ_ω, Theorem 1 with
its chain and [OPP10] 10.1, read through B.9 and B′.4; the closing, [RE] Lemma 3I.3 and Cor 3J.3, [H] Theorem 7.11
at cofinality ω (modulo [G5] §§4–7), [H] Lemmas 2.7–2.8 and [GS] Lemma 2.1; Lemmas B′.1–B′.4 with [TOWER] 4.3 and
[EH] 2F.1–2F.2; (P-X)_δ and (P-B) at ℵ_δ [BD 10.5]; the list (L) of [H, §2.5] without [LIT-CF] and without [COF 2.1];
and the notes behind [H] Theorem A (i)–(ii); refereed: BD-P7-1 on [BD] §10 as first written ("§10 HOLDS WITH FIXES. No
mathematical step fails"), then RE-K on [RE] §3J ("No use of the ground outside the hypotheses of 3J.2, no
mathematical error, and no gap that breaks the argument"); fixes applied, not re-refereed.** Let 𝔻^{ω_1} := 𝔻4↾ℵ_{ω_1},
with [H]'s slots [BD Def B′.0]. It is a set forcing in L. In V^{ω_1} = L^{𝔻^{ω_1}}:
- (i) ZFC + GCH hold, with the cardinals and cofinalities of L, and so in every intermediate model;
- (ii) every successor cardinal μ with ℵ2 ≤ μ < ℵ_{ω_1} has a killer;
- (iii) no cardinal μ ≤ ℵ_{ω_1} is a witness for ℵ1.

Theorem 3 is the step it came from: Theorem 5 keeps [H]'s own slots and uses closing (A) at every ℵ_{δ+1}, δ < ω_1
a limit.

**Side results** (refereed; used as inputs or as context):
- [OPP9 Prop 9.1] The "every live task" capture statement recorded earlier in our notes, (Cap^{joint}_{<m}), is
  **false** (PROVED; O-R15 HOLDS WITH FIX). Theorem 1 uses only a selected form (Cap^{sel}) (§9).
- [EH Cor 1.4] In 𝔻4, χ(EH(ω_m, ω)) = ℵ_{m+1} for every m ≥ 1 (PROVED modulo cited notes, §4.2; EH-R1 HOLDS). This is probably a routine
  extension of Komjáth's work [Ko92] (§4.2).
- [OPP10 Prop 10.1] The conclusion of Theorem 1 is verbatim the hypothesis of [G5] Theorem 8.1 in its fixed-row form
  [G5, Cor 8.2] (PROVED modulo the items of Theorem 1 as cited, a verification; O-R16 HOLDS).

### 1.3 What is new compared with [H]

- [H] reduced a model with no witness for ℵ1 to its hypothesis (RL) (or LH^0) at every singular, and proved the
  layers below the reply layer. Here the reply layer is proved at ℵ_ω (Theorem 1), so the reduction is discharged at
  ℵ_ω.
- The rows. [H]'s π-rows (its Theorem 7.8) met the π-coding barrier [H, §8.4]. Theorem 1 uses new rows Φ^fin: an
  E-datum read from the matrix rows of [Elc26]'s stage at ℵ_m, copy values tagged by a level coordinate κ̂ and by
  anti-tags τ (§5).
- The Opponent's data are folded into a *fold* and a *pattern* of size < ℵ_m (§6), and a match is recovered by a
  pull-back into the window of an H_m-edge (Lemma 6.4).
- Capture at the right level: a diagonal system of stable triples guided by □_{ℵ_m} (§7), and a fusion whose
  pattern tasks are answered at limit stages inside the <_m-cone (§8).
- The private kill (§9): the top's anti-tags, chosen last, make every critical point of the captured pair disagree.
- Closing (A) (Theorem 2): R^{η,τ} splits as R^η × T, which lets a Row win in V* rise and then descend to [H]'s own
  W_η⁺. No change of [H]'s design is needed.
- The bounded theorem (Theorem 3): the truncation at ℵ_{ω·2} written out (cardinal arithmetic, scheduling, the
  interface (W1)–(W7) of Theorem 1 with its ground), and the killers below the bound.
- Every singular of cofinality ω (Theorem 4): the non-fixed singulars need routing tags and a coarse level in place of
  the ω-valued level tag, and one new staircase bound; the fixed points need windowed rows with raised starts; one
  closing lemma serves all slots (Lemma 3I.3). These are the cofinality-ω parts of [H]'s open items O2 and O6.
- The bound ℵ_{ω_1} (Theorem 5): the truncation at ℵ_{ω_1} written out (the limit steps at the countable limits and at
  ω_1, the δ-interface at every W_{ℵ_δ}), a second line-by-line audit for the non-fixed chain, and closing (A) at
  every ℵ_{δ+1}, δ < ω_1.

### 1.4 Status of the items

| item | statement | label | referees |
|---|---|---|---|
| Lemma 3.1 | R^{η,τ} and P^η × R^{η,τ}: closure, size, what they add | PROVED [FR F.3 (b); RE 3E.11B (a); GS 8.8.0 in L[K]] | F-R1; RE-F; GS-R4 |
| (M1)–(M4), Lemma 4.1 | the inputs from [Elc26]'s stages at ℵ_m; set-valued choice | PROVED modulo [ELC] items [EH 1.3, 2.5, 2A.1, Cor 2.6, 2B.1; OPP7 7.2; RE 3E.11C, 3E.8E] | EH-R1, EH-R2; O-R12; RE-D, RE-F |
| Cor 4.2 | fullness: χ(EH(ω_m, ω)) = ℵ_{m+1} in 𝔻4 | PROVED modulo [TOWER] 3.2, 3.3, [ELC] 3.4, 6.4, Cor 6.5, 9.1, [LIT-IT], and [LIT-CF] for (L⁻)^{𝔻4} [EH 1.4] | EH-R1 |
| Def 5.1–5.4, Lemma 5.5 | rows Φ^fin, targets T^M, commitments 𝒲; legitimacy | PROVED [GS 8.1, 8.24A, 8.25E–F; RE 3E.8A, 3E.11A–C] | GS-R2, GS-R11, GS-R14; RE-D, RE-F |
| Lemma 5.6 | windows; every targeted pair dangerous; no faulty move | PROVED [GS 8.24B (iii), 8.25G (a), 8.9 (a); RE 3E.8B (i), 3E.11C] | GS-R4, GS-R11, GS-R14; RE-D, RE-F |
| Lemma 6.1 | counts and names of folds and patterns | PROVED [GS 8.25G (b), (e), 8.24F; RE 3E.8E] | GS-R11, GS-R14; RE-D |
| Lemmas 6.2–6.4 | coherence up to critical points; E-endpoints pull back; the pull-back | PROVED [RE 3E.8B (ii), 3E.8D, 3E.8E, 3E.11C; GS 8.24B, 8.24G] | RE-D, RE-F; GS-R11 |
| Lemma 7.1 | parametrised stabilisation | PROVED [GS 8.8; FR §5.1] | GS-R4; F-R1 |
| Lemma 7.2 | (In1): stabilisation one level down | PROVED [RE Cor 3F.3] | RE-G |
| Lemmas 7.3–7.4 | □_{ℵ_m}-guided limits; □_{ℵ_m} in W_η | PROVED [ADG 13.1; 13.2 modulo Jensen and [H] 3.4] | ADG-P3-1 |
| Constr. 7.6, Prop 7.7 | the diagonal system; the diagonal choice | PROVED [GS 8.26A, 8.26B] modulo 7.2–7.4, (M1), (M2′) | GS-R14 |
| Lemmas 8.1–8.5 | the staircase; bookkeeping; legality of the top; verification facts; the capture step | PROVED [RE 3F.1, 3F.2, 3E.11B (b); FR §§5.3–5.5; COF 6.4–6.6; GS 8.26D; OPP9 9.4] | RE-G; RE-F; F-R1; GS-R14; O-R15 |
| Prop 9.2 | (Cap^{sel}) holds | PROVED [GS 8.26.1B] modulo 7.7, 8.2, 8.4, 8.5 | GS-R14, GS-R15 |
| Prop 9.3 | the "every live task" form is false | PROVED [OPP9 9.1] | O-R15 |
| Thm 9.4 | the private kill | PROVED [RE 3E.11D with RE §3F's Consequence] | RE-F; RE-G; GS-R15 |
| **Theorem 1** | Row wins 𝔊^{T,W}_{ℵ_ω} in V* | PROVED modulo §§3–9 and §10.2 [GS 9.11] | GS-R15, GS-R16, GS-R17; O-R15, O-R16 |
| Prop 11.1, Cor 11.2 | the [G5] interface; descent to W_η[P^η] | PROVED [OPP10 10.1; FR F.3 (c), GS 2.1] | O-R16; GS-R1, GS-R15 |
| Lemma 11.3, **Theorem 2** | R^{η,τ} splits; closing (A); killer of ℵ_{ω+1} in (L⁻)^{𝔻4} | PROVED modulo the list above [OPP10 10.2A, 10.2] | O-R16; GS-R17 |
| Lemmas B.1–B.2, Prop B.3, Thm B.7, Lemma B.8 | truncation: GCH and cardinals; scheduling; killers at successors of regulars; killer of ℵ_{ω+1}; bounded Lemma 9.0 | PROVED [BD], each modulo the list given in §12 (B.7 also through B.5 and B.9 (b)) | BD-P5-1, BD-P5-2 |
| Lemma B.4, Cor B.5 | the interface (W1)–(W7) holds in 𝔻^b; Theorem 1 in 𝔻^b | B.4 PROVED; B.5 PROVED modulo Theorem 1, B.4 and B.9 [BD §9.4] (in Phase 5: modulo (Red)) | BD-P5-1, BD-P5-2, BD-P6-1 |
| Prop B.6, Remark B.6′ | closing (B); closing (A) in the truncation | PROVED modulo the lists in §12.5 (B.6′ also through B.5) [BD] | BD-P5-1, BD-P5-2 |
| **Theorem 3** | the bounded theorem at ℵ_{ω·2} | PROVED modulo Theorem 1 and its chain with [OPP10] 10.1 (read over B.9's grounds), (L) without [LIT-CF], [H] Theorem A (i)–(ii) notes [BD Thm B, §9.5] | BD-P5-1, BD-P5-2, BD-P6-1 |
| (Red) = Prop B.9 | the proof of Theorem 1 (with [OPP10] 10.1) uses its ground only through weakened forms of (W1)–(W5), (W7) | Phase 5: an input, checked three times at the level of citations. Phase 6: PROVED, a verification (a delegated line-by-line walk, integrated and spot-checked) [BD B.9] | BD-P5-1; O-R16 §3; BD-P6-1 (HOLDS WITH FIXES, applied) |
| [PO] Thm P.9 | Row wins 𝔊^{T,W}_η at every non-fixed singular η = ℵ_δ, ω < δ, of cofinality ω | PROVED modulo (i) 8.26.1D's inputs at the star levels (S1–S4: [EH] §2F, [PO] Q.1–Q.2, [GS] §10), (ii) [FR] F.4's inputs at ℵ_δ, (iii) P.1–P.8, (iv) GCH in V*_η and level-free items | PO-R1 (no item WRONG), PO-R2, PO-R3 (§Q: no failing step); GS-R18 (S3–S4); EH-R6 (S1); O-R18 (HOLDS modulo its list) |
| [PO] Cor P.9A | LH^0(η) and a killer of η⁺ there | PROVED modulo P.9 and [OPP10] 10.2's list read at η | PO-R2 (HOLDS); O-R18 (HOLDS WITH FIX, wording) |
| [RE] Thm 3H.6, Cor 3H.7 | Row wins, and LH^0(η), at the fixed points of cofinality ω | 3H.6 PROVED modulo the refereed inputs of 3H.8; 3H.7 PROVED modulo 3H.6 and the transfer lemmas | RE-I; O-R18; RE-H and O-R17 on [RE] §3G |
| [RE] Lemma 3I.3 | closing (A) for any two index sets | PROVED | RE-J |
| **Theorem 4** | Row wins, LH^0(η), and a killer of η⁺, at every singular η of cofinality ω | PROVED modulo the three chains' inputs [RE 3I.1, 3I.6]; killer also modulo [H] 9.2′, 7.11, 3.4, 2.7 with (SC1), [LIT-CF] | RE-J; the chains as above |
| Lemmas B′.1–B′.4, Cor B′.5, Prop B′.6 | truncation at ℵ_{ω_1}: GCH and cardinals with the limit steps; scheduling; killers at successors of regulars; the δ-interface; ℵ_ω inside; closing (A) at every ℵ_{δ+1} | PROVED, each modulo its list [BD §10] | BD-P7-1 |
| [RE] Thm 3J.1, Prop 3J.2, Cor 3J.3 | the non-fixed chain over W_{ℵ_δ} of 𝔻^{ω_1}; (Red)_δ; the closing | 3J.1 PROVED modulo [PO] P.9's refereed inputs, B′.4 and 3J.2; 3J.2 PROVED (a verification by three audit readers); 3J.3 PROVED modulo B′.6 | RE-K |
| **Theorem 5** | the bound ℵ_{ω_1}: in L^{𝔻4↾ℵ_{ω_1}}, GCH, killers at every successor in [ℵ2, ℵ_{ω_1}), no witness ≤ ℵ_{ω_1} | PROVED modulo its listed inputs [BD Thm B′] | BD-P7-1, RE-K |

### 1.5 What this does not do

- It proves the reply layer at the singulars of **cofinality ω only**: in full exposition at ℵ_ω (Theorem 1), and
  through notes written and refereed (most steps once) while this package was assembled at the others (Theorem 4).
  [H]'s Theorem A(v) needs (RL) or LH^0 at every singular, so it still gives no model without a witness for ℵ1; the
  singulars of uncountable cofinality are open. Theorems 3 and 5 give models with no witness up to ℵ_{ω·2} and up to
  ℵ_{ω_1}; ℵ_{ω_1} is the first singular of uncountable cofinality, so Theorem 5 stops exactly where the open part
  begins.
- It says nothing at κ ≠ ℵ1, and nothing about ZFC alone. Witnesses above ℵ_{ω_1} are not excluded in any model here.
  In (L⁻)^{𝔻4} no killer is proved for the successors of singulars of uncountable cofinality, the least being
  ℵ_{ω_1+1}.
- Theorem 3's transfer of Theorem 1 to the truncation rests on Proposition B.9, and Theorem 5's transfer of the
  non-fixed chain on Proposition 3J.2: line-by-line audits written while this package was assembled and refereed once
  (BD-P6-1, RE-K). Before B.9, (Red) had been checked only at the level of citations.
- Much of the load-bearing work is in the working notes, which are shipped but are working notes, not a paper.
  Nothing is formalised. No human has checked it.

## 2. Conventions, and what is taken from [H]

### 2.1 Notation

We use [H, §§2.1–2.4] throughout: N_η, CI_η (injections ψ_b: b → η from □_η), P^η (the □_η-forcing by initial
segments), Todorcevic's walks ρ, ρ̄ and LIT-ρ (a)–(c), the tree orders u <_i v ⟺ ρ(u, v) < ω_i, pred_i(v),
ht_i(v) = otp pred_i(v), h_v = ⟨ht_i(v)⟩_i, lev(u, v) (the least i with ρ(u, v) < ω_i), the C-adders C(σ), the LHR
graphs G^{(i)} and LIT-LHR (with [F] §2's graph; [H] §2.3 had a wrong formula for N^{LHR}_β, now corrected there, §15),
large-min-C cofinal sets, and H^{(J,η)}. agree(f, g) = {ζ : f(ζ) = g(ζ)}.

- **The game** 𝔊^{T,W}_η is [G5, Def 2.1] as restated in [H, §2.2]. At step a < λ, Row plays a row z_a: D_a → ω
  (D_a = a × η), targets T_a ⊆ a and commitments 𝒲_a ⊆ [D_a]^{<η} with |𝒲_a| ≤ η; Opponent plays a label k_a < η and
  a reply u_a: D_a → ω1. J_ba = {j ∈ D_b : z_b(j) = z_a(j)} is the window; (b, a) is *dangerous* if |J_ba| < η and a
  *match* if moreover k_b = k_a and u_b↾J_ba = u_a↾J_ba. A move is *faulty* if some targeted dangerous (b, a) has
  J_ba ⊄ W for every W ∈ 𝒲_b. Opponent wins at the first faulty move; Row wins at the first targeted match after
  non-faulty moves.
- **Fixed moves.** If Row's moves are names that do not depend on the play, a play is an assignment a ↦ (k_a, u_a).
  Row wins with fixed moves iff no move is faulty and every assignment has a targeted match ([U] Cor 8.3 = [G5] Cor
  8.2). Then Opponent has no winning strategy, since a strategy yields an assignment.
- **LH^0(η)** [H, §9.1]: in W_η⁺, Opponent has no winning strategy in 𝔊^{T,W}_η. **(RL)** [H, §9.1]: at every
  singular η, Row has a winning strategy in 𝔊^{T,W}_η in W_η[X_{η⁺}]. [H] Theorem 7.11 (I1): over a ZFC + GCH model in
  which Opponent has no winning strategy in 𝔊^{T,W}_η, the builder P_Λ^η adds a killer of η⁺.

### 2.2 Note labels

The notes of this package are in [`notes/`](notes/); those of [H] are in [`../p1175h/notes/`](../p1175h/notes/)
(byte-identical to the versions our notes cite).

| label | file | used for |
|---|---|---|
| [GS] | [notes/GUESS.md](notes/GUESS.md) | §9 (Theorem 9.11 and its exposition: the source of §§3–11); §10 (the items S3–S4 of [PO], §11A); §§1–8 are earlier working notes, superseded by §9 where they differ (list in [GS 9.0]) |
| [RE] | [notes/REPLY.md](notes/REPLY.md) | §§3E–3F: the κ̂-rows, R^{η,τ}, the private kill, the staircase, (In1), the capture inside ⊑_m; §§3G–3I: the fixed points and Theorem 4 (§11A); §3J: the chain side of Theorem 5 (§12.7) |
| [EH] | [notes/EHFULL.md](notes/EHFULL.md) | §§1–2B: (M1)–(M4), fullness; §2F: (M1)–(M4) at every singular (§11A); §2G only in §14 |
| [ADG] | [notes/ADG.md](notes/ADG.md) | §13: □_{ℵ_m}-guided limits and □_{ℵ_m} in 𝔻4; Theorem 12.3 (no lower bound) |
| [BD] | [notes/BOUND.md](notes/BOUND.md) | Theorem B (§12 here) and Theorem B′ (§12.7); §11 (Theorem C, conditional) only in §14 |
| [OPP7]–[OPP10] | [notes/OPP7.md](notes/OPP7.md) … [notes/OPP10.md](notes/OPP10.md) | adversarial checks: set-valued choice (7.2), the κ̂-rows (8.1), (Cap^{sel}) and the false "every live task" form (9.1–9.5), the composed theorem and closing (A) (10.1–10.3) |
| [OPP11] | [notes/OPP11.md](notes/OPP11.md) | adversarial check of [RE] §3G (fixed points); Lemma 11.2, one design (§11A) |
| [OPP12] | [notes/OPP12.md](notes/OPP12.md) | adversarial check of [PO] P.1–P.13 and Cor P.9A, and of [RE] §3H (§11A) |
| [OPP13] | [notes/OPP13.md](notes/OPP13.md) | adversarial check of [GS] §10 (S3–S4) and [PO] §Q (S2, O3) (§11A) |
| [PO] | [notes/PORT.md](notes/PORT.md) | Theorem P.9 and Corollary P.9A: the non-fixed singulars of cofinality ω; §Q (S2); §§4–5: cofinality > ω, open (§§11A, 14) |
| [LB] | [notes/LABEL.md](notes/LABEL.md) | the label layer in L[K]; cited by [RE] and [BD] §4 |
| [F15], [F16] | [notes/IDEAS-FABLE15.md](notes/IDEAS-FABLE15.md), [notes/IDEAS-FABLE16.md](notes/IDEAS-FABLE16.md) | idea notes (unrefereed ideas; §16) |
| [PR] | [notes/PRIORITY-OMEGA1.md](notes/PRIORITY-OMEGA1.md) | the priority search (§13) |
| [KC] | [notes/KOMJATH2002-CHECK.md](notes/KOMJATH2002-CHECK.md) | a blind check of [Ko02] Theorem 3 against our first follow-up (§13, correction) |
| [FR], [FR2], [COF], [TOWER], [GLOBAL], [U], [O2], [ELC] | [H]'s notes FREE.md, FREE2.md, COF.md, TOWER.md, GLOBAL.md, U.md, OPP2.md, ELC.md | as in [H] |

Inside GUESS.md, "[G]" is GUESS.md itself and "README" or "[H]" is [H]'s README; inside FREE.md, "[G]" is GLOBAL.md and
"[G8]" is GUESS.md §§1–8. Referee names are local to each note; §15 gives them a prefix per note.

### 2.3 Literature used as black boxes

The list (L) of [H, §2.5] ([LIT-IT], [LIT-CF], [LIT-ℵ1], LIT-ρ, LIT-LHR, [E, Lemma 8.2], [G5, Def 2.5, Lemma 4.3,
Theorem 8.1], [F, Lemmas 5.1–5.6, 6.1, Theorems 4.2, 9.6, Lemma 9.2]), together with Jensen's theorem that □_κ holds in
L for every uncountable κ. Theorem 1 and its inputs use [LIT-CF] only through W_η, which is computed after the class
forcing 𝒬 of 𝔻4: through [EH] 2.2 / [H] 4.11B (the rest of 𝒬) and [H] Lemma 3.4 ([BD] flag F9, correcting [GS]
9.14's "[EH] 2.5's L⁻ clause", which concerns (L⁻)^{𝔻4}). Theorem 3 does not use [LIT-CF]: there the ground is a
set-forcing extension of L [BD §7 I′].

## 3. Setting [GS 9.1]

**Setting 3.0.** η = ℵ_ω, λ = η⁺ = ℵ_{ω+1}, and GCH holds ([TOWER] 2.4).
- *Blocks.* The base is j_0 = 1, J = [1, ω), J* = [2, ω) and I_m = (m, ω). The blocks of a fusion of length ℵ_ω are
  B_pre = [0, ω_1) and B_n = [ω_n, ω_{n+1}) for n ≥ 1 [H, §2.4]. The coordinates η = ⋃_j P_j of a row are grouped into
  blocks P_j; block P_j (j ≥ 1) is indexed by ζ < ω_j (ω_0 = ω).
- *The ground W_η* is the model of 𝔻4 over L⁻ just before X_{η⁺} [H, §3]. It is a *good ground* for (ω, 1) ([FR] F.0,
  [TOWER] Lemma 5.1): ZFC + GCH with a fixed well-order ◁ of H(Θ); ⊑-coherent C-sequences C⃗^{(i)} on ω_{i+1} with
  C_{γ+1} = {γ} (i ≥ 1); (G1) every G^{(i)}↾β is countably chromatic (LIT-LHR), for the graphs G^{(i)} of [F] §2 /
  [FR] F.0, with N^{LHR}_β = {α ∈ C_β : min C_α > sup(C_β ∩ α) ≥ min C_β} (the form now also in [H] §2.3, corrected after publication; §15);
  (G2) SCP_ω with base 1, in the form (a)–(e) of [TOWER] Theorem 4.3.
- *Walks.* In W_η[G_P], P = P^η, we have ρ, ρ̄ with LIT-ρ (a)–(c), the tree orders, pred_i, ht_i, h_v and lev.
  Conditions q have a top γ_q. lev is used with two conventions, both correct where used: with i ≥ 1 (Theorem 1's
  block bounds, [U] 9.1) and with ω_0 = ω, so that lev can be 0 (the tags of Definitions 5.3 and 6.0) ([BD] flag F10).
- *The graph H* = H^{(J,ω)} ([COF] 10.6): u < v are adjacent iff {h_u(i), h_v(i)} ∈ G^{(i)} for every
  i ≥ max(1, lev(u, v)). The d^j_ζ are [COF] Theorem 10.2's proper ω-colourings, taken as the local pull-backs
  d^j_ζ(v) := c^{(j−1)}_ζ(h_v(j − 1)), with c^{(j−1)}_ζ the ◁-least proper ω-colouring of G^{(j−1)}↾ζ. This choice is
  what makes the rows locally decided (Lemma 5.5); an arbitrary choice is not ([BD] flag F3, [EH] 2B.1 fix F6).
- **R^{η,τ}** ([RE] 3E.11A; [FR] F.0 for R^η). A condition is a function s with dom s ∈ [λ]^{≤η}; its entry at v is
  s(v) = (⟨π_m(v)⟩_{m≥2}, τ′_v, τ_v) with π_m(v) < ω_{m+1}, τ′_v: v → ω and τ_v: ⋃_{j≥2} {j} × ω_j → ω (the
  *anti-tags*). The order is extension. In V*, π_m, τ′ and τ are total. Without the anti-tags this is [H]'s R^η
  [H, §3.3].

**Lemma 3.1 (the product) [GS 9.1; over W_η by FR F.3 (b) and RE 3E.11B (a), since GS 8.8.0 is stated in L[K] ([BD]
flag F6)]. PROVED; refereed (F-R1; RE-F; GS-R4 for 8.8.0).**
- R^{η,τ} is < λ-closed and |R^{η,τ}| = λ.
- P^η × R^{η,τ} is (η + 1)-strategically closed and λ⁺-c.c. So it adds no sequences of ordinals of length ≤ η, and it
  preserves cardinals and GCH. It is not claimed to be λ-strategically closed, and no step uses that.
- ρ, <_i, h_v, lev, H, the G^{(i)}, d^j_ζ and [FR]'s colourings c^{(m)}_ζ of G^{(m)} are the same in V* as in
  W_η[G_P].

V* := W_η[G_P × G_R], with G_R generic for R^{η,τ}.

## 4. The inputs (M1)–(M4): [Elc26]'s stages at ℵ_m [GS 9.3]

### 4.1 The four inputs

Fix m ≥ 1. Q(ℵ_m) ∗ A(ℵ_m) is [Elc26]'s stage at ℵ_m, re-proved in [H, §4]. It gives matrix rows
z^{(m)}_β: D_β = β × ω_m → E* ⊆ ω (β < ω_{m+1}) and a graph H_m on ω_{m+1}. For β < θ put
J_{βθ} := {j ∈ D_β : z^{(m)}_β(j) = z^{(m)}_θ(j)}; N_{H_m}(θ) is the set of H_m-neighbours of θ; for d ⊆ D_β put
Ω(d) := d^{<ω} (finite sequences from d).

All four inputs hold in W_η ([EH] 2A.1 (c): from the level F_{ℵ_m} on; more precisely (M1) from A(ℵ_m) on, (M3)
from Q(ℵ_m) on, and (M4) is not tied to a stage ([BD] flag F2)) and in V*. (M2) survives
ω_{m+1}-strategically closed forcing ([EH] 2.5, 2A.1 (b)); P^η × R^{η,τ} adds no sequences of length ≤ η (Lemma 3.1),
and (M2), (M2′) are used only in W_η, at the set-up (O-R16, fix F3).

- **(M1)** [EH Prop 1.3]. **PROVED modulo [ELC] 2.5 (b), 3.2, 3.4; refereed (EH-R1: HOLDS).** Every H_m-edge β < θ has
  |J_{βθ}| < ℵ_m. (In fact {β, θ} ∈ H_m ⟺ |J_{βθ}| < ℵ_m for 1 ≤ β < θ.)
- **(M2)** [EH Theorem 2A.1 with Theorem 2.5 and Cor 2.6]. **PROVED modulo [ELC] 1.1, 3.2–3.4, 6.2, 6.4, Cor 6.5, 9.1,
  [EH] Lemmas 2.1–2.4, [LIT-IT], and for models after the class forcing [LIT-CF]; refereed (EH-R1 on 2.5, 2.6: HOLDS
  WITH FIX; EH-R2 on 2A.1: HOLDS WITH FIX; fixes applied).** This is (M^{<ω})^{club}_{ℵ_m}: for every club
  D ⊆ ω_{m+1} and every θ ↦ (k_θ, p_θ) on D with k_θ < ω_m and p_θ: Ω(D_θ) → ω_m, there is an H_m-edge β < θ in D with
  k_β = k_θ and p_β = p_θ on Ω(J_{βθ}).
- **(M2′), Lemma 4.1 (set-valued choice)** [OPP7 Lemma 7.2]. **PROVED from (M2); refereed (O-R12).** Let D ⊆ ω_{m+1}
  be a club and 𝒜(β) (β ∈ D) sets of pairs (k, p) with k < ω_m and p: Ω(D_β) → ω_m. Then some θ* ∈ D has: every
  (k, p) ∈ 𝒜(θ*) has some β ∈ N_{H_m}(θ*) ∩ θ* ∩ D and (k, p′) ∈ 𝒜(β) with p′ = p on Ω(J_{βθ*}). (Otherwise choose
  an unanswered pair at each τ ∈ D; this is an assignment on D, and a match in D answers it.)
- **(M3)** [[ELC] 2.5 (b) = [H] Lemma 4.4 (b)]. Each H_m↾(ζ + 1) has a proper ω-colouring c^m_ζ in W_η.
- **(M4)** [EH Prop 2B.1, with fix F6; extended to τ by RE 3E.11C, to lev and κ̂ by RE 3E.8E and 3E.4 (c) (iv)].
  **PROVED from the definitions; refereed (EH-R2; RE-F; RE-D).** The pull-back maps of a vertex v (b_m, the slice, the
  copy injections, ψ_v, h_v and the block coding) have canonical names, decided by any condition p with γ_p ≥ v and
  v ∈ dom p^R. Row values, including d^j_ζ and τ, are not among them.

### 4.2 A side result: fullness of EH(ω_m, ω) in 𝔻4

EH(μ, ω), for regular μ, is the graph on ω^μ in which two functions are joined iff their agreement is bounded in μ
(Komjáth's G(μ) [Ko92, p. 439]; Todorcevic's EH [To11, §8]).

**Corollary 4.2 (fullness in 𝔻4) [EH Cor 1.4, with Props 1.2–1.3]. PROVED modulo [TOWER] 3.2, 3.3, [ELC] 3.4, 6.4,
Cor 6.5, 9.1 and [LIT-IT], and [LIT-CF] for (L⁻)^{𝔻4} ([TOWER] 3.2 = [H] 4.11B is modulo it); refereed (EH-R1:
HOLDS).** In 𝔻4, for m ≥ 1, χ(H_m) > ℵ_m and a ↦ z^{(m)}_a(0, ·) is a
homomorphism H_m↾[1, ω_{m+1}) → EH(ω_m, ω), in every model from F_{ℵ_m} on (W_η, W_η[P^η × R^η], W_η⁺ and (L⁻)^{𝔻4}).
So χ(EH(ω_m, ω)) = ℵ_{m+1} there.

*Outline.* (M)_{ℵ_m} holds after F_{ℵ_m}; apply it to a colouring with u ≡ 0 to get χ > ℵ_m for the match graph,
which is H_m by (M1); column 0 of the rows is the homomorphism; everything after F_{ℵ_m} is ω_{m+1}-strategically
closed, so the witness survives. ∎

*Novelty.* Our note records that whether this is in print is unchecked, and that it is **probably a routine extension
of Komjáth's work [Ko92]** (EHFULL Cor 1.4, Remarks). We make no novelty claim for it. It is not an answer to
Todorcevic's Problems 8.17, 8.20 [To11]; compare [H, §8.2].

## 5. Row's moves [GS 9.4–9.5]

**Definition 5.1 (base rows) [GS 8.1, from [F] Theorem B; GS-R2].** For v < λ the row Φ(v): η → ω is built block by
block; R_j(v) := Φ(v)↾P_j.
- *Upper range* (even values): for ζ > h_v(j − 1), R_j(v)(ζ) = 2·⟨d^j_ζ(v), E^{j−1}_v(ζ)⟩, with E^{j−1} from
  Definition 5.2.
- *Copy range* (odd values): for ζ ≤ h_v(j − 1), R_j(v)(ζ) = 2·R_{j−1}(v)(κ^j_v(ζ)) + 1, where
  κ^j_v(ζ) = ρ̄(ξ^v_ζ, v) ∈ P_{j−1} and ξ^v_ζ is the ζ-th element of pred_{j−1}(v) ∪ {v}, the node *read* at ζ (the
  self point is ζ = h_v(j − 1)). κ^j_v is injective ([COF] 5.1 (iii)).
- Blocks P_0, P_1 are as in [F] Theorem B.

**Definition 5.2 (the E-datum) [GS 8.24A; GS-R11, GS-R12, O-R12].** For m ≥ 1 fix a bijection
b_m: ω_{m+1} → ω_{m+1} × ω_m and let C_m = {β ≥ 1 : b_m[β] = β × ω_m}, a club. With β = π_m(v):
- F^m_v(ζ) = 2·z^{(m)}_β(b_m ζ) if b_m(ζ) ∈ D_β; otherwise 2·c^m_ζ(β) + 1 if β ≤ ζ, and 1 if β > ζ (this last case
  occurs only for β ∉ C_m);
- σ^m_v(ζ) = z^{(m)}_β(0, ζ) for ζ < ω_m (the slice), and 0 if β = 0;
- F^1 := 0, since π_1 is not free;
- E^j_v(ζ) := ⟨F^j_v(ζ), σ^{j+1}_v(ζ)⟩ is used in block j + 1.

So block m + 1 carries levels m and m + 1 of the free data.

**Definition 5.3 (the final rows Φ^fin) [GS 8.25F = RE 3E.8A + 3E.11A; RE-D, RE-F, GS-R14].**
- The κ̂-coordinate: κ̂_i(ξ) := the coordinate ht_i(ξ) of P_{i+1}, well defined by LIT-ρ (a) (at i = 0 by [F] 4.1
  (i), (ii)). It reads only ⟨C_γ : γ ≤ ξ⟩.
- *Copy values.* For j ≥ 2, ζ ≤ h_v(j − 1), ξ = ξ^v_ζ and i = lev(ξ, v) ≤ j − 1:

    R^fin_j(v)(ζ) = 2·⟨R^fin_{j−1}(v)(κ^j_v ζ), E^{j−1}_v(ζ), i, T^j_v(ζ), τ_v(j, ζ)⟩ + 1,

  with T^j_v(ζ) = Φ^fin(v)(κ̂_i(ξ)) if i ≤ j − 2 and 0 if i = j − 1. The recursion is well founded (κ̂_i(ξ) lies in
  block i + 1 ≤ j − 1), the 5-tuple code is injective, and the upper ranges are those of Definition 5.1.
- *First components.* For c < a with i = lev(c, a):
  F^fin_a(c) = ⟨Φ(a)(ψ_a c), Φ^fin(a)(ψ_a c), i, Φ^fin(a)(κ̂_i(c)), τ′_a(c)⟩, with ψ_a: a → η CI_η's injections.
- **Row's rows**: z^fin_a(c, ξ) = ⟨F^fin_a(c), Φ^fin(a)(ξ)⟩ for (c, ξ) ∈ D_a, and z^fin_0 = ∅. One row family serves
  every level m. For a pair x < α: A_{xα} := agree(Φ^fin x, Φ^fin α), J_{xα} := the window of z^fin, J¹_{xα} := its
  set of first coordinates.

**Definition 5.4 (targets and commitments) [GS 8.24A, 8.9 (a); U Prop 9.1].**
- *Targets*: T^M_a = {b < a : {b, a} ∈ H, lev(b, a) = m + 1 for some m ≥ 2, π_m(b), π_m(a) ∈ C_m,
  {π_m(b), π_m(a)} ∈ H_m}. T^M does not read labels.
- *Commitments*: 𝒲_b is the family of [GS] Lemma 8.9 (a), defined from ρ, ρ̄, pred_{j−1}(b), e^{j−1}_b and ψ_b, with
  no row value (GS-R4).

**Lemma 5.5 (legitimacy) [GS 9.4D: RE 3E.11C, GS 8.25E]. PROVED; refereed (RE-F).** The rows are ω-valued names in
W_η; with the choice of d^j_ζ in Setting 3.0, z^fin_a is decided by every condition p with γ_p ≥ a and
a ∈ dom p^R. So they are fixed moves. (The win itself needs only ⟨z^fin_a⟩ ∈ V* ([BD] flag F3).)

**Lemma 5.6 (windows; no faulty move) [GS 9.5: GS 8.24B (iii), 8.25G (a); RE 3E.8B (i), 3E.11C; GS 8.9 (a)]. PROVED;
refereed (GS-R11, GS-R14; RE-D, RE-F; GS-R4).**
- (a) With the base realisation rows z_a(c, ξ) := ⟨Φ(a)(ψ_a c), Φ(a)(ξ)⟩: A_{xα} ⊆ agree(Φx, Φα), and J_{xα} is
  contained in the window of the base realisation rows (recursive decoders strip the tags).
- (b) If (x, α) ∈ T^M has level m + 1, then |J_{xα}| ≤ ℵ_m < η. So every targeted pair is dangerous.
- (c) Every H-edge b < a has J_ba ⊆ W for some W ∈ 𝒲_b. So no move of Row is faulty, whatever Opponent plays.
  ([GS] 8.9 (a) is proved in L[K][G_P × G_R]; its reading in W_η is [GS] 8.15 (c) (GS-R5): the row lemmas use only □
  from P^η and hypothesis (A) for H, which is (A_J) from (G1) by [COF] 10.6 ([BD] flag F7 and 9.2); O-R16 fix F2.)

## 6. Opponent's data, cleanness and the pull-back [GS 9.6–9.7]

**Definition 6.0 (labels, star levels, addresses, folds, patterns) [GS 9.6; RE 3E.8C, 3E.8E; GS 8.24D, 8.24F].**
- A label is κ < η; n_0(κ) is the least n ≥ 1 with κ < ω_n; I_c := [3, ω); the *star level* is
  n(κ) := max(3, n_0(κ) + 1) ∈ I_c, so κ < ω_{n(κ)−1}.
- *Modified addresses* (m ≥ 2, v a vertex). For ζ in a block j ≥ m + 2 with ζ ≤ h_v(j − 1), let ξ = ξ^v_ζ and
  i = lev(ξ, v). If i ≤ m, *jump* to κ̂_i(ξ) ∈ P_{≤m+1} and stop; if i ≥ m + 1, take the *standard step* to
  κ^j_v(ζ) = ρ̄(ξ, v). The chain stops in P_{≤m+1} or above v's height in its block. addr*_v(ζ) is the endpoint with
  the finite record of blocks and step types; for ζ ∈ P_{≤m+1}, addr*_v(ζ) = (ζ, ∅). For first coordinates c < v with
  i = lev(c, v): addr*_v(c) = (i, κ̂, addr*_v(κ̂_i(c))) if i ≤ m and (i, ψ, addr*_v(ψ_v(c))) if i ≥ m + 1. Given v,
  addr* determines the point.
- *Endpoint types.* Z(v) = P_{<m} ∪ (P_m ∩ [0, h_v(m − 1)]), of size ≤ ℵ_{m−1}. An endpoint q is Z-type if q ∈ Z(v);
  E-type with pull-back (0, q) if q ∈ P_m and q > h_v(m − 1); E-type with pull-back b_m(q) if q ∈ P_{m+1} and
  b_m(q) ∈ D_{π_m(v)}; dead otherwise.
- *Fold and pattern.* fold_m(v) := ⟨h_v(m − 1), the map sending Z-type × Z-type address pairs to the value of u_v
  there⟩. With β = π_m(v) ∈ C_m, the pattern P^m_v: Ω(D_β) → ω_m codes u_v on the pairs (Z-type, E-type with pull-back
  t) and (E-type with pull-back t, Z-type) at P^m_v(t), and on pairs of E-types with pull-backs s, t at P^m_v(s, t);
  0 elsewhere. P^m_v := 0 if π_m(v) ∉ C_m. Pat(Ω(d)) is the set of patterns on Ω(d).

**Lemma 6.1 (counts and names) [GS 9.6: GS 8.25G (b), (e), 8.24F; RE 3E.8E's counts]. PROVED; refereed (GS-R14;
RE-D; GS-R11).** For m ≥ 2 and every v: (a) fold_m(v) takes ≤ ω_m·ℵ_1^{ℵ_{m−1}} = ℵ_m values (GCH), coded by ordinals
< ω_m; (b) each P^m_v(t) is < ω_m after coding, each P^m_v(s, t) codes countably many slots; (c) if |d| < ℵ_m then
|Ω(d)| < ℵ_m and |Pat(Ω(d))| = ℵ_m; (d) fold_m(v) and P^m_v are names built from v and u̇ alone, decided by every
condition that decides u̇_v and has γ_p ≥ v, v ∈ dom p^R; addresses read only ⟨C_γ : γ ≤ v⟩ and (M4)'s maps, never
row values.

Fix m ≥ 2 and (x, α) ∈ T^M of level m + 1; let β′ < θ′ be π_m(x), π_m(α) in increasing order and J := J_{β′θ′}.
A node ξ is *critical* if lev(ξ, x) = lev(ξ, α) = m + 1 and ρ̄(ξ, x) ≠ ρ̄(ξ, α); a first coordinate c is critical if
lev(c, x) = lev(c, α) = m + 1 and ψ_x(c) ≠ ψ_α(c). **Clean^κ(x, α)** [RE 3E.8C, 3E.11C] holds iff no c ∈ J¹_{xα} is
critical, and no x-chain of a point of A_{xα} in a block ≥ m + 2, and none of ψ_x(c) for c ∈ J¹_{xα} of level
≥ m + 1, reads a critical node by a standard step.

**Lemma 6.2 (coherence up to critical points) [RE 3E.8D, for Φ^fin by 3E.11C]. PROVED; refereed (RE-D, RE-F).** Assume
Clean^κ(x, α). (a) Every ζ ∈ A_{xα} in a block j ≥ m + 2 lies below both (j − 1)-heights, and the node read at ζ is
the same for x and α, with the same level. (b) Every node or first coordinate of level ≥ m + 2 for x or α is
coherent. (c) For (c, ξ) ∈ J_{xα}, addr*_x = addr*_α on c and on ξ, they name the same points, and every endpoint lies
in A_{xα} ∩ P_{≤m+1}.

**Lemma 6.3 (E-endpoints pull back into J) [RE 3E.8B (ii), for Φ^fin by 3E.11C; GS 8.24B]. PROVED; refereed (RE-D,
RE-F; GS-R11).** Every ζ ∈ A_{xα} ∩ P_{m+1} has ζ < β′ and b_m(ζ) ∈ J; every ζ ∈ A_{xα} ∩ P_m has (0, ζ) ∈ J. (The
proof uses (M3), the parity of F^m and the properness of c^m_ζ on the edge {β′, θ′}.)

**Lemma 6.4 (pull-back) [GS 8.24G in the form of RE 3E.8E and 3E.11C]. PROVED; refereed (GS-R11; RE-D, RE-F).** If
fold_m(x) = fold_m(α), Clean^κ(x, α), and P^m_x = P^m_α on J ∪ J² (read through D_{β′}), then
u_x↾J_{xα} = u_α↾J_{xα}.

*Outline.* For (c, ξ) ∈ J_{xα}, Lemma 6.2 (c) gives one address pair, with endpoints in A_{xα} ∩ P_{≤m+1}. Equal folds
give h_x(m − 1) = h_α(m − 1), so Z(x) = Z(α); by Lemma 6.3 every E-type endpoint pulls back into J and none is dead.
So u at (c, ξ) is read from the fold (both Z-type), from P(t) with t ∈ J (one of each), or from P(s, t) with
s, t ∈ J (both E-type), and these agree for x and α. ∎ Nothing here reads the label or a full pattern (GS-R15).

## 7. Stabilisation and the diagonal system [GS 9.8]

*Triples* ([GS] §8.8, GS-R4; [RE] §3F, RE-G). For m ≥ 1, a level-m triple is t = (q, y, g) with q ∈ P × R^{η,τ}, a
node y ≤ γ_q and g ∈ ∏_{i∈I_m} ω_{i+1}. (r, y′, g′) ≤_m (q, y, g) iff r ≤ q, y ≤_{m+1} y′ and g′ ≥ g;
(r, y′, g′) ⊑_m (q, y, g) iff r ≤ q, y ≤_m y′ and g′ ≥ g (used for m ≥ 2). Both orders are transitive (LIT-ρ (b)).
A map F is monotone if t′ below t implies F(t′) ⊆ F(t); t is *stable* for F if F(t′) = F(t) for every t′ below t;
stability is hereditary.

**Lemma 7.1 (parametrised stabilisation) [GS Lemma 8.8; over W_η by FR §5.1]. PROVED; refereed (GS-R4; F-R1).** Let
t_0 be a level-m triple with y_0 = γ_{q_0} and ⟨F_β : β < ω_{m+1}⟩ ≤_m-monotone maps into P(ω_m). Then some t* ≤_m t_0
with y* = γ_{q*} and ρ(y_0, y*) = 0 is stable for every F_β.

**Lemma 7.2 ((In1): one level down) [RE Cor 3F.3]. PROVED from Lemma 7.1 at level m − 1; refereed (RE-G; GS-R14 on
the attribution).** Let t_0 be a level-m triple with y_0 = γ_{q_0} and ⟨F_ε : ε < ω_m⟩ ⊑_m-monotone maps into
P(ω_{m−1}). Then some t* ⊑_m t_0 with y* = γ_{q*} and ρ(y_0, y*) = 0 is stable for every F_ε. (On nodes ⊑_m is
≤_{m−1}; lift with g(m) := 0, apply Lemma 7.1 at level m − 1, read stability back.)

**Lemma 7.3 (□-guided limits) [ADG Lemma 13.1]. PROVED from the walk formula, LIT-ρ (b), Claim 4.0 (ii) of our note SINGULAR.md (not shipped; cited as [S] in [ADG]), [F] Def
5.0 and the < λ-closure of R; refereed (ADG-P3-1: HOLDS WITH FIXES, applied).** Let ⟨S_θ : θ < ω_{m+1} limit⟩ be a □_{ω_m}-sequence with
0 ∈ S_θ, θ < ω_{m+1} a limit, and ⟨(q_ξ, b_ξ, g_ξ) : ξ < θ⟩ with (a) q_ξ decreasing, g_ξ increasing, b_ξ = γ_{q_ξ}
strictly increasing; (b) ρ(b_ξ, b_{ξ′}) < ω_m for ξ < ξ′; (c) at limits ζ < θ, b_ζ = sup_{ξ<ζ} b_ξ and the P-part of
q_ζ is ⋃_{ξ<ζ} q^P_ξ ∪ {(b_ζ, {b_ξ : ξ ∈ S_ζ})}. Define q_θ likewise. Then q_θ is a condition below every q_ξ,
ρ(b_ξ, b_θ) < ω_m for all ξ < θ, ρ(b_0, b_θ) = 0, and (q_θ, b_θ, g_θ) ⊑_m (q_ξ, b_ξ, g_ξ). (The □-ladders keep
tp(E_θ ∩ b_ξ) < ω_m; [F] 5.6 reaches only lengths < ω_m. An idea note's "ρ = otp(D_θ ∩ ξ)" is corrected to "≤".)

**Lemma 7.4 (□_{ℵ_m} in W_η) [ADG Lemma 13.2]. PROVED modulo Jensen's □ in L and [H] Lemma 3.4; refereed (ADG-P3-1:
HOLDS).** For every m ≥ 1, W_η (and every intermediate model of 𝔻4 over L⁻) has a □_{ω_m}-sequence on ω_{m+1}: L's
sequence, since the cardinals of L⁻ are preserved and the clauses are absolute.

**Definition 7.5 (the task maps) [GS §8.26; GS-R14].** Let m ∈ I_c, β ∈ C_m, J ∈ [D_β]^{<ℵ_m}, p̄ ∈ Pat(Ω(J)) and
f < ω_m. V_t(β, J, p̄, f) is the set of k < ω_{m−1} for which some r_w ≤ q and v satisfy y <_m v ≤ γ_{r_w},
min C^{(i)}_{h_v(i)} > g(i) for all i ∈ I_m, and r_w ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ^m_v↾Ω(J) = p̄.
V_t(β, p, f) is the same with a full pattern p. These maps are ⊑_m-monotone, V_t(β, p, f) ⊆ V_t(β, J, p↾Ω(J), f), and
for each β there are ℵ_m maps V(β, J, p̄, f) (|D_β| ≤ ℵ_m and Lemma 6.1 (c)).

**Construction 7.6 (the diagonal system) [GS 8.26A]. PROVED modulo Lemmas 7.2–7.4; refereed (GS-R14).** Let
s_0 = (q, b_0, g) be a level-m triple with b_0 = γ_q and fix a □_{ω_m}-sequence (Lemma 7.4). By recursion on
θ < ω_{m+1}, all choices ◁-least: t_θ ⊑_m s_θ is Lemma 7.2's triple for the ℵ_m maps V(θ, J, p̄, f),
J ∈ [D_θ]^{<ℵ_m} (t_θ := s_θ if θ ∉ C_m); s_{θ+1} is an attach above t_θ that keeps g, with ρ = 0; at limits s_θ is
Lemma 7.3's bound. Then ⟨t_θ⟩ is ⊑_m-decreasing, ρ(b_0, y_{t_θ}) = 0 for every θ, and (*heredity*) for β ∈ C_m with
β ≤ θ, t_θ is stable for every map V(β, J, p̄, f), with the value it has at t_β. No lower bound of the whole system
is needed, and none exists ([ADG] Theorem 12.3 and §13.3, ZFC).

**Proposition 7.7 (the diagonal choice) [GS 8.26B, from the idea [F15] L1]. PROVED modulo Construction 7.6, (M1) and
(M2′); refereed (GS-R14).** For θ ∈ C_m put 𝒜(θ) := {((k, f), p) : p ∈ Pat(Ω(D_θ)), f < ω_m, k ∈ V_{t_θ}(θ, p, f)},
with (k, f) coded below ω_m; 𝒜 ∈ W_η. Then some limit θ* ∈ C_m has: for every ((k, f), p) ∈ 𝒜(θ*) there is
β ∈ N_{H_m}(θ*) ∩ θ* ∩ C_m with k ∈ V_{t_{θ*}}(β, J_{βθ*}, p↾Ω(J_{βθ*}), f), and t_{θ*} is stable for this map.

*Proof.* (M2′) on the club C_m ∩ Lim gives β and p′ = p on Ω(J), J = J_{βθ*}. Then
k ∈ V_{t_β}(β, p′, f) ⊆ V_{t_β}(β, J, p↾Ω(J), f); J ⊆ D_β and |J| < ℵ_m by (M1), so this map was stabilised at step
β, and heredity carries it to t_{θ*}. ∎

This is how the capacity bound |pred_m(z)| ≤ ℵ_m is respected: each β's ℵ_m maps are stabilised at β's own step, and
only t_{θ*} is used.

## 8. The fusion [GS 9.9]

The fusion is [FR] §5.4 ([COF] 10.6 / Theorem 6.6 with [GS] (U2)'s changes; (U2) is stated in L[K], and its text is
re-run over the good ground W_η, as [FR] F.4 does ([BD] 9.2)), with four modifications: the staircase,
the pattern tasks, the bookkeeping and the top's anti-tags. Fix P × R^{η,τ}-names (k̇, u̇) in W_η for an assignment
and a condition p̂; everything is built below p̂.

**Lemma 8.1 (the staircase) [GS 9.9A: RE Lemma 3F.1 (a), (d); COF 6.4]. PROVED; refereed (RE-G).** Recursion on the
levels n ∈ J = [1, ω), as in [COF] Lemma 6.4 with base 1, starting below p̂: at level n take Lemma 7.1's triple for
[COF]'s colour map U_n; if n ∈ I_c, continue with Construction 7.6 below it and let θ*_n be given by Proposition 7.7;
put t*_n := t_{θ*_n}, and for n ∈ I_c write (q*_n, y*_n, g*_n) for t*_n; the next level starts with an attach above
it, with ρ = 0. The limit r_ω (top α_0) comes from [COF] 6.4's limit rule, and ĝ(i) := sup_{n<i} g*_n(i) < ω_{i+1}.
Then every consecutive ρ-value is 0, so y*_n <_{n+1} α_0 for every n; ρ(y*_m, α_0) < ω for m ∈ I_c; t*_m is still
stable for U_m; and r_ω ≤ q*_n for every n.

*Set-up* [GS 9.9B–C; FR 5.3; RE 3F.2 (4)]. Apply SCP_ω ((G2)) to the parameter 𝐱 (the forcing, k̇, u̇, p̂, the
staircase data, the systems ⟨t_θ⟩ and θ*, ⟨C⃗^{(i)}⟩, the task set X, r_ω, ◁ and the enumerations) and ĝ. This gives
models M′_ν (ν < ℵ_ω), points t^S_ζ ∈ ∏_{i∈I_n} ω_{i+1} (ζ ∈ B_n) and χ ∈ ∏_i ω_{i+1}; M′^{(n)} is the model
attached to block n (only these unions are elementary, and only they are used; [BD] flag F4). 𝐱 should also list b_m,
the fold coding, the z^{(m)} and the H_m, which the capture step reads, and ◁ should well-order some H(Θ′) with
Θ′ < Θ so that ◁ ∈ H(Θ) ([BD] flag F5). Clause (e) says: if A ∈ M′^{(m+1)} is large-min-C cofinal on I_m, then t^S_ζ ∈ A for some
ζ ∈ B_m. The task set X has [COF] 10.6's colour and function tasks and the **pattern tasks** (2, m, k, f, β, ȷ̄) for
m ∈ I_c, with β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m, ȷ̄ < ω_m indexing p̄ ∈ Pat(Ω(J_{βθ*_m})), f < ω_m and
k ∈ V_{t*_m}(β, J_{βθ*_m}, p̄, f). Each pattern task lies in M′^{(m+1)}.

**Lemma 8.2 (bookkeeping) [GS 9.9D = RE 3F.2's fix]. PROVED; refereed (RE-G).** Every task of X is given to a limit
stage of some block B_n (by ξ ↦ ω_n + ω·ξ and [F] Theorem 9.6's pairing); each pattern task (2, m, …) goes to a
limit stage of B_m. Successor stages get the null task.

*The stages* [GS 9.9E; FR 5.4; COF 6.5, 10.3]. The fusion ⟨p_ν : ν < ℵ_ω⟩ starts with an attach at α_0 below r_ω
(after the domain step), with top w_0 and ρ(α_0, w_0) = 0; p_ν ∈ M′^{(bl(ν)+1)} with tops w_ν; the invariant
dom p^R_ν ⊆ w_ν is kept by a *domain step* before each attach that follows a capture. *Pattern task at a limit stage
ν ∈ B_m (the capture step):* with J := J_{βθ*_m}, let A be the set of h_v↾I_m for which some r_w ≤ p_ν and v with
w_ν <_m v ≤ γ_{r_w} have r_w ⊩ k̇(v) = k ∧ π_m(v) = β ∧ fold_m(v) = f ∧ Ṗ^m_v↾Ω(J) = p̄. By Lemma 8.5, A is
large-min-C cofinal and in M′^{(m+1)}, so clause (e) gives the least ζ ∈ B_m with t^S_ζ ∈ A, and ◁-least witnesses
r_w and x_ν ∈ M′^{(m+1)} with h_{x_ν}↾I_m = t^S_ζ; then the domain step and an attach at x_ν with
ρ(x_ν, w_{ν+1}) = 0. Colour tasks are [COF] 10.6's captures, function tasks are Raise ([COF] 10.3), null tasks are
attaches; at limits λ′ the P-part follows [COF] 6.5 (ii) with C_{w_{λ′}} = {w_ξ : ξ < λ′}.

*The top and (IK^κ)* [GS 9.9F; FR 5.4; RE 3E.11A]. α := sup_ν w_ν, C_α := {w_ν : ν < ℵ_ω}, s := ⋃_ν p^R_ν, and Ar is
the set of stages ν at which an attach took place at some x_ν ∈ (w_ν, w_{ν+1}) ∩ dom p^R_{ν+1}. The top entry is
(θ*, τ′_α, τ_α): τ′_α(c) is the least n ≠ τ′_{x_ν}(c) if c ∈ [w_ν, x_ν) for some ν ∈ Ar, and 0 otherwise; τ_α(j, ζ)
(j ≥ 2, ζ < ω_j) is the least n ≠ τ_{x_ν}(j, ζ) if ζ ≤ h_α(j − 1) and ξ^α_ζ ∈ [w_ν, w_{ν+1}) for some ν ∈ Ar, and 0
otherwise. r := (⋃_ν p^P_ν ∪ {(α, C_α)}, s ∪ {(α, (θ*, τ′_α, τ_α))}).

**Lemma 8.3 (legality of the top) [GS 9.9F: RE 3E.11B (b); FR 5.4]. PROVED; refereed (RE-F).** r is a condition below
every p_ν: the intervals [w_ν, w_{ν+1}) are disjoint, so at most one value is forbidden at each point; p_{ν+1} decides
x_ν's entry; α ∉ dom s by the invariant.

**Lemma 8.4 (verification facts) [GS 9.9G: FR 5.5; COF 6.5 (d), 6.6; RE 3F.1 (b), (c)]. PROVED; refereed (F-R1;
RE-G).** Write u ⊴ w for C_u = C_w ∩ u.
- (a) At every limit stage ν, C_{w_ν} = {w_ξ : ξ < ν}, so ρ(w_0, w_ν) = 0, and ρ(y*_m, w_ν) < ω_m for m ∈ I_c; this
  is fixed at stage ν, before ν's task runs. (a′) w_ν ⊴ α for every limit ν.
- (b) ρ(y*_m, α) < ω_m for m ∈ I_c.
- (c) h_α(i) = χ(i); for every n, r ≤ q*_n, y*_n <_{n+1} α, and min C^{(i)}_{h_α(i)} > ĝ(i) ≥ g*_n(i) on I_n.
- (d) If x_ν was captured at ν ∈ B_m, then ω_m < ν + 1 ≤ ρ(x_ν, α) < ω_{m+1}; so lev(x_ν, α) = m + 1 and
  {x_ν, α} ∈ H.

**Lemma 8.5 (the capture step is possible) [GS 9.9H = GS 8.26D; RE Prop 3F.2; isolated as OPP9 Prop 9.4]. PROVED modulo
Construction 7.6's heredity, (M1), Lemma 8.4 (a), [COF] 10.3 and 5.1 (ii); refereed (GS-R14; RE-G; O-R15; the
threshold clause added by GS-R17).** In the capture step, A is large-min-C cofinal on I_m and A ∈ M′^{(m+1)}. So the
stage produces x_ν ∈ (w_ν, w_{ν+1}) ∩ dom p^R_{ν+1} with w_ν <_m x_ν and
p_{ν+1} ⊩ k̇(x_ν) = k ∧ π_m(x_ν) = β ∧ fold_m(x_ν) = f ∧ Ṗ^m_{x_ν}↾Ω(J) = p̄. In particular ν ∈ Ar.

*Proof.* A is definable from data in M′^{(m+1)}. *Stability:* J ⊆ D_β has size < ℵ_m by (M1), so V(β, J, p̄, f) was
stabilised at step β of Construction 7.6, and t*_m is stable for it by heredity. *Cofinality:* given a bound h, Raise
gives q ≤ p_ν with top z′, ρ(w_ν, z′) = 0 and heights above h; with g′ := max(g*_m, h),
(q, z′, g′) ⊑_m t*_m, since ρ(y*_m, z′) ≤ max(ρ(y*_m, w_ν), 0) < ω_m by Lemma 8.4 (a). By stability
k ∈ V_{(q,z′,g′)}(β, J, p̄, f); a witness v has z′ <_m v, hence w_ν <_m v, heights above h on I_m, and
min C^{(i)}_{h_v(i)} > g′(i) ≥ h(i). ∎

## 9. The selected form, and the private kill [GS 9.10]

**Definition 9.1 ((Cap^{sel})) [GS 9.10B].** For the run of §8 below p̂: whenever r′ ≤ r decides κ = k̇(α),
f* = fold_m(α) and p* = P^m_α with m = n(κ), there are β ∈ N_{H_m}(θ*_m) ∩ θ*_m ∩ C_m and an arm x = x_ν, at a limit
stage ν ∈ Ar ∩ B_m, with w_ν <_m x, r′ ⊩ k̇(x) = κ ∧ π_m(x) = β ∧ fold_m(x) = f* ∧
P^m_x↾Ω(J_{βθ*_m}) = p*↾Ω(J_{βθ*_m}), lev(x, α) = m + 1, {x, α} ∈ H and x ∈ T^M_α.

**Proposition 9.2 ((Cap^{sel}) holds) [GS 9.10C = GS 8.26.1B and 8.26D's verification]. PROVED modulo Proposition 7.7,
Lemma 8.2, the task set, Lemma 8.4 and Lemma 8.5; refereed (GS-R14, GS-R15).**

*Proof.* The top is a witness: (r′, α) witnesses κ ∈ V_{t*_m}(θ*_m, p*, f*), since r′ ≤ r ≤ q*_m and the thresholds
hold (Lemma 8.4 (c)), y*_m <_m α (Lemma 8.4 (b)), π_m(α) = θ*_m and κ < ω_{m−1}. So ((κ, f*), p*) ∈ 𝒜(θ*_m), and
Proposition 7.7 gives β with κ ∈ V_{t*_m}(β, J, p*↾Ω(J), f*), J = J_{βθ*_m}. So the pattern task (2, m, κ, f*, β, ȷ̄)
with p̄ = p*↾Ω(J) is in X; it ran at a limit stage ν ∈ B_m (Lemma 8.2), and Lemma 8.5 gives its arm x_ν, with
r′ ≤ r ≤ p_{ν+1}. Lemma 8.4 (d) gives the level and the H-edge; β, θ*_m ∈ C_m are H_m-adjacent, so x_ν ∈ T^M_α. ∎

**Why only the selected form.** The stronger form recorded earlier in our notes asks for an arm for *every* live task.

**Proposition 9.3 (the recorded (Cap^{joint}_{<m}) is false) [OPP9 Prop 9.1, confirming the idea note [F16] G3].
PROVED modulo the walk formula, LIT-ρ (b), (c), [F] Def 5.0 and Lemma 5.5 (b), and C_{γ+1} = {γ}; refereed (O-R15:
HOLDS WITH FIX — the domain step must come before Raise — applied).** The statement of [RE] 3E.11E (a) / [GS] 8.25.6
(for every type name and every p_0, some run below p_0 has a <_m-cone arm at a limit stage for every live task, with
"live" the <_{m+1}-cone notion) fails for every choice of I_c.

*Idea.* With ξ_0 := ω_m + 3 and the type name j̇(v) := ρ(ξ_0, v) (when v > ξ_0 and ρ(ξ_0, v) < ω_{m+1}), ρ(ξ_0, ·)
takes one value r_0 ≤ ξ_0 at all limit-stage nodes and at the top (Lemma 9.0 of [OPP9]: ρ(α, β) ≤ α), and the
<_m-cone of a limit stage freezes ρ(ξ_0, ·) at r_0 on values ≥ ω_m. But both values ω_m + 1 and ω_m + 2 are live at
every triple, by an explicit extension. So one live task has no cone arm. ∎

For the selected form the task value is the top's own, and [OPP9] Prop 9.4 (PROVED modulo [RE] 3E.5″ (c), Raise and
stability; O-R15) shows that ⊑_m-live tasks have witnesses above every limit-stage node. [OPP9] §2 lists the
Opponent's other options (labels of level ≤ m − 1, reply rules at the top, higher star levels, tree bounds, π- versus
ht-labels, split labels, invariants ρ(ξ, ·)) and why each fails against (Cap^{sel}); [OPP9] Props 9.2–9.3 (PROVED;
O-R15) show that the cheapest label that separates a cone arm from the top has level m + 1. [OPP9] Remark 9.5 is not
refereed and is not used.

**Theorem 9.4 (the private kill) [GS 9.10D = RE Theorem 3E.11D, transferred to this fusion by RE §3F's Consequence,
whose conditional inputs are discharged by Lemmas 7.2–7.7]. PROVED; refereed (RE-F; RE-G; GS-R15 on the transfer).**
Let m ≥ 2, ν ∈ Ar ∩ B_m a limit stage, and x = x_ν with (x, α) ∈ T^M of level m + 1 and w_ν <_m x. Then
r ⊩ Clean^κ(x, α).

*Outline.* w_ν ⊴ α (Lemma 8.4 (a′)), so [RE] 3E.8G (a) (RE-D) places every critical node and every critical first
coordinate of (x, α) in [w_ν, x). A critical first coordinate c has τ′_α(c) ≠ τ′_x(c) by (IK^κ), so
F^fin_x(c) ≠ F^fin_α(c) and c ∉ J¹_{xα}. If a chain from a point of A_{xα} reads a critical node ξ_k by a standard
step, take the first such step: up to it the positions are common and stay in A_{xα} (3E.8D (a), (b)); at it,
ξ_k ∈ [w_ν, w_{ν+1}), so (IK^κ) gives τ_α(j_k, ζ_k) ≠ τ_x(j_k, ζ_k), and the copy values at ζ_k differ, against
ζ_k ∈ A_{xα}. First coordinates of level ≥ m + 1 reduce to the chain case. The data are decided by r. ∎

## 10. Theorem 1 [GS 9.11]

### 10.1 The proof

**Theorem 1** is stated in §1.2. *Proof* [GS 9.11]. No move is faulty, by Lemma 5.6 (c). Fix names (k̇, u̇) for an
assignment and a condition p̂; it suffices to find r′ ≤ p̂ forcing a targeted match.
1. *Fusion.* Run §8 below p̂, for all m ∈ I_c at once (the staircase is built level by level at the set-up, so m need
   not be known in advance). Let r be the top condition, with top α.
2. *The top's data.* Take r′ ≤ r deciding κ = k̇(α), then m := n(κ) ≥ 3, f* := fold_m(α) and p* := P^m_α. These are
   ≤ ℵ_m-sequences of ordinals, which P × R^{η,τ} does not add (Lemma 3.1). The anti-tags of α are already fixed
   in r.
3. *The arm.* (Cap^{sel}) (Proposition 9.2) gives β and x = x_ν, ν ∈ Ar ∩ B_m a limit stage, w_ν <_m x, (x, α) ∈ T^M
   of level m + 1, and r′ forces k̇(x) = κ, π_m(x) = β, fold_m(x) = f*, P^m_x = p* on Ω(J_{βθ*_m}).
4. *Cleanness.* By Theorem 9.4, r ⊩ Clean^κ(x, α), so r′ forces it too.
5. *Pull-back.* β′ = β < θ′ = θ*_m and J ∪ J² ⊆ Ω(J), J = J_{βθ*_m}. So Lemma 6.4 applies under r′:
   r′ ⊩ u_x↾J_{xα} = u_α↾J_{xα}.
6. *The match.* The labels are equal (κ), x ∈ T^M_α, and |J_{xα}| ≤ ℵ_m < η (Lemma 5.6 (b)). So (x, α) is a targeted
   dangerous pair with equal labels and equal replies on the window: a targeted match, forced by r′.
7. *Density.* Such r′ exist below every p̂, so every assignment in V* has a targeted match. ∎

Steps 1–7 use one convention throughout: the label k̇ alone, n(κ) = max(3, n_0(κ) + 1), I_c = [3, ω), pattern tasks
with patterns restricted to Ω(J_{βθ*}), every task at a limit stage (GS-R15; O-R16 §3).

### 10.2 Inputs of Theorem 1, with referee records [GS 9.14]

| item | where | referee record |
|---|---|---|
| good ground, GCH, SCP_ω (e) | [FR] F.0; [TOWER] 2.4, 4.3, 5.1; [GS] 8.15 | F-R1; T-R1 (TOWER 4.3: HOLDS); GS-R5 |
| Lemma 3.1 (product) | [FR] F.3 (b); [RE] 3E.11B (a); [GS] 8.8.0 (in L[K]) | F-R1; RE-F; GS-R4 |
| (M1)–(M4) | [EH] 1.3, 2.5, 2A.1, Cor 2.6, 2B.1; [ELC] 2.5 (b); [RE] 3E.11C, 3E.8E | EH-R1 (1.3, 2.5, 2.6), EH-R2 (2A.1, 2B.1), fixes applied; E-R1 ([H] §4); RE-D, RE-F |
| (M2′) set-valued choice | [OPP7] Lemma 7.2 | O-R12 |
| base rows, windows | [GS] Lemma 8.1, 8.24A–B; [F] Theorem B; [RE] Prop W | GS-R2, GS-R11; O-R12 |
| commitments, no faults | [GS] Lemma 8.9 (a); [U] Prop 9.1; W_η reading [GS] 8.15 (c) | GS-R4; GS-R5; O-R16 (10.1 (H4): covers every H-edge) |
| κ̂-rows, 3E.8B–D, 3E.8G (a) | [RE] 3E.8A–D, G | RE-D; O-R14 ([OPP8]) |
| Φ^fin, R^{η,τ}, (IK^κ) legality, 3E.11C | [RE] 3E.11A–C; [GS] 8.25F–G | RE-F; GS-R14 |
| folds, patterns, counts | [GS] 8.24F, 8.25G; [RE] 3E.8E | GS-R11, GS-R14; RE-D |
| pull-back (Lemma 6.4) | [GS] 8.24G in [RE] 3E.8E / 3E.11C form | GS-R11; RE-D, RE-F |
| Lemma 7.1 | [GS] §8.8; [FR] §5.1 | GS-R4; F-R1 |
| Lemma 7.2 (In1) | [RE] Cor 3F.3 | RE-G |
| Lemmas 7.3–7.4 (In2) | [ADG] 13.1–13.2 | ADG-P3-1 (HOLDS; 13.1 with fixes, applied) |
| Construction 7.6, Prop 7.7 | [GS] 8.26A–B | GS-R14 |
| Lemma 8.1, Lemma 8.4 (a)–(b) | [RE] 3F.1; [COF] 6.4 | RE-G |
| Lemma 8.2 | [RE] 3F.2's fix | RE-G |
| stages, top, Lemmas 8.3–8.4 | [FR] §§5.3–5.5; [COF] 6.5, 6.6, 10.3, 10.6 | F-R1; RE-F (3E.11B) |
| Lemma 8.5 | [GS] 8.26D; [RE] 3F.2; [OPP9] 9.4 | GS-R14; RE-G; O-R15 |
| Prop 9.2 (Cap^{sel}) | [GS] 8.26.1B | GS-R14, GS-R15 |
| Theorem 9.4 (private kill) | [RE] 3E.11D; [RE] §3F Consequence | RE-F; RE-G; GS-R15 |
| Theorem 1 (assembly) | [GS] 8.26.1D = 9.11 | GS-R15, GS-R16, GS-R17; O-R15, O-R16 |

**No OPEN hypothesis and no SKETCH remain in Theorem 1** [GS 9.14]. What it is still modulo:
- *literature*: LIT-ρ, LIT-LHR, [E] Lemma 8.2, Jensen's □ in L, [LIT-IT], and [ELC]'s and [F]'s items as re-proved or
  cited in [H, §§2.5, 4];
- *W_η of 𝔻4 over L⁻*: W_η follows the class forcing 𝒬, so [TOWER] 2.4, [H] Lemma 3.4 (T-R1) and [EH] 2.2 / [H]
  4.11B are also modulo [LIT-CF] (GS-R16, with [BD] flag F9);
- *in the truncation* 𝔻^b of §12: [LIT-CF] is replaced by [BD] B.1 and B.4, and the transfer of Theorem 1 to the
  truncation goes through Proposition B.9 (§12.4), which replaced the Phase-5 input (Red).

## 11. Transfer: what Theorem 1 gives in [H]'s design [GS 9.12; OPP10]

**Proposition 11.1 (the [G5] interface) [GS 9.12 = OPP10 Prop 10.1]. PROVED modulo Theorem 1's items as cited (a
verification); refereed (O-R16: HOLDS, including (H4) and row 0).** Every hypothesis of [G5] Theorem 8.1, in the
fixed-row form of [G5] Cor 8.2, holds in V := V* with Row's moves (z^fin, T^M, 𝒲):
- (H0) V* ⊨ ZFC + GCH, cf η = ω, λ = η⁺ (Lemma 3.1);
- (H1)–(H3) the rows, targets and commitments have the right form (Definitions 5.3–5.4, Lemma 5.5);
- (H4) every targeted dangerous pair is covered by a commitment: [GS] 8.9 (a) covers every H-edge, dangerous or not,
  and J^fin_ba ⊆ J^base_ba (Lemma 5.6);
- (H5) every assignment has a targeted match (Theorem 1);
- (H6) the play rule holds (§2.1, fixed moves).

So [G5] Theorem 8.1 applies over V*, or over any λ-strategically closed extension of V* ([H] Lemma 2.8).

**Corollary 11.2 (descent to W_η[P^η]) [GS 9.12A: FR Lemma F.3 (c) with GS Lemma 2.1, and Lemma 3.1]. PROVED; refereed
(GS-R1 for GS 2.1; GS-R15).** In W_η[P^η], Opponent has no winning strategy in 𝔊^{T,W}_η: a strategy there is still
one in V*, and there it loses.

In [H]'s design the slot is X_λ = P^η × R^η, without anti-tags, so Row's rows are not in [H]'s W_η⁺. What is
delivered there is "Opponent has no winning strategy", in the right order: rise a Row win, then descend.

**Lemma 11.3 (R^{η,τ} splits) [OPP10 Lemma 10.2A]. PROVED; refereed (O-R16: HOLDS).** In W_η let T be the poset of
functions t with dom t ∈ [λ]^{≤η} and t(v) = (τ′_v, τ_v), ordered by extension, and e(s) := (s_π, s_τ) (the π- and
anti-tag components, on the same domain). Then e: R^{η,τ} → R^η × T is an order isomorphism onto a dense subset that
preserves incompatibility (pad with constant values for density), T is < λ-closed in W_η, and |T| = λ (GCH).

**Theorem 2** is stated in §1.2. *Proof* [OPP10 Prop 10.2]. Put M := W_η[G_P × G_R] (G_R generic for R^η) and
S := C(λ) ∗ A(λ), so [H]'s W_η⁺ = M[G_S].
1. *T in W_η⁺.* M adds no sequences of ordinals of length ≤ η over W_η ([H] Lemma 7.5 (b)), and W_η⁺ adds none of
   length < λ over M (S is λ-strategically closed in M). So T is still < λ-closed in W_η⁺, and forcing with it adds no
   sequences of ordinals of length < λ.
2. *Genericity.* Let G_T be T-generic over W_η⁺. By the product lemma G_T is T-generic over M and G_S is S-generic
   over M[G_T]; G_R × G_T is R^η × T-generic over W_η[G_P]; by Lemma 11.3, G′ := e⁻¹[G_R × G_T] is R^{η,τ}-generic, and
   V* := W_η[G_P × G′] = M[G_T] is a model of Theorem 1.
3. *Row wins in V*.* Theorem 1 is a forcing statement over W_η, valid for every generic.
4. *S in V*.* Partial plays of length < λ in M[G_T] lie in M (T is < λ-closed in M), so II's strategy still answers
   them, and S is λ-strategically closed in V*.
5. *Rise.* G_S is S-generic over V*, and by [H] Lemma 2.8 Row's fixed moves still win in
   V*[G_S] = M[G_T][G_S] = W_η⁺[G_T].
6. *Descend.* W_η⁺ ⊆ W_η⁺[G_T] adds no sequences of ordinals of length < λ. A winning Opponent strategy in W_η⁺ would
   still win in W_η⁺[G_T] ([GS] Lemma 2.1), against step 5.
7. *The killer.* W_η⁺ ⊨ ZFC + GCH ([H] Lemma 3.4), and [H] Theorem 7.11 in W_η⁺ gives a killer of λ after P_Λ^η. The
   later levels add no subset of λ ((SC1)), so it survives by [H] Lemma 2.7, with [LIT-CF] for the class tail. ∎

**Remark 11.4 (the order matters) [OPP10 Remark 10.3]. A citation point; refereed (O-R16: HOLDS, "invalid" weakened to
"not justified").** The order "descend, then rise by [GS] 8.19B", sketched first in our notes ([F16] G5 (A), [GS]
8.26.1F (A)), is not justified: 8.19B (c) says a strategy-dependent argument does not transfer upward. It does not
refute the conclusion, which Theorem 2 proves the other way round.

*Scope of Theorem 2* [OPP10 §2]. It settles LH^0 at ℵ_ω in [H]'s 𝔻4 with no design change. It does not give
[H] Theorem 9.2 or Remark 9.2′, which need LH^0 at every singular. Together with [H] Theorem A(ii) (killers at every
ν⁺ with ν regular uncountable) and the bounded killer lemma [BD B.8] (a ZFC lemma), it suggests that no cardinal
≤ ℵ_{ω·2} is a witness for ℵ1 in (L⁻)^{𝔻4} too. **That combination is not written in our notes and has not been
refereed; we do not claim it** (nor its extension to ℵ_{ω_1} with Theorem 4). The refereed bounded statements are
Theorems 3 and 5, in set-forcing models.

*Closing (B)* [GS 9.12, Other readings; BD Prop B.6]. Alternatively, change the slot to X_λ := P^η × R^{η,τ}. Then
Theorem 1 is literally [H]'s (RL) at ℵ_ω. For the full 𝔻4 over L⁻, the re-reading of [H] Theorem A for the new slot is
SKETCH [GS 8.26.1F]; for the truncation it is [BD] Prop B.6 (§12.5).

## 11A. Every singular of cofinality ω: Theorem 4 [RE §3I; PO; GS §10; RE §§3G–3H; OPP11]

Theorems 1–2 are written out above for η = ℵ_ω. In our notes the same reply layer has been ported to the other
singulars of cofinality ω, by two further chains of results, and [RE] §3I puts the three chains together in one
statement. We do not expose the ports here as §§3–11 expose ℵ_ω. We give the statement, the case split, what changes
in each port, and the referee record; the proofs are in the cited notes.

**Theorem 4 (Row wins, LH^0 holds, and η⁺ has a killer, at every singular η of cofinality ω) [RE Theorem 3I.1].
PROVED modulo the inputs of the three chains [RE 3I.6]; the killer also modulo [H] Remark 9.2′ (F-R2), [H] Theorem 7.11 (modulo [G5]
§§4–7; at cofinality ω, [COF] 2.1, 2.3 are not needed, [BD] B.6′), [H] Lemma 3.4, and [H] Lemma 2.7 with (SC1) and [LIT-CF]; refereed: RE-J on
§3I (3I.1 CORRECT WITH FIX, applied).** Work in [H]'s 𝔻4 over L⁻ with [TOWER] 2.2's slots: X_{η⁺} = P^η × R^η_{J_η}
at every non-fixed singular η, and X_{η⁺} = P^η (or P^η × R^η_{J_η}, the variant 𝔻4^R) at every fixed point, where
J_η is a set of successor levels of η. Let η be singular with cf η = ω, and λ = η⁺. Then:
- (a) Row wins 𝔊^{T,W}_η with fixed moves in V*_η = W_η[P^η × R^{η,τ}], where R^{η,τ} is the side forcing of the
  chain that handles η, with that chain's index set;
- (b) LH^0(η): Opponent has no winning strategy in 𝔊^{T,W}_η in [H]'s W_η⁺;
- (c) [H] Theorem 7.11 turns (b) into a killer of η⁺ after P_Λ^η, and it survives to (L⁻)^{𝔻4}.

*Proof* [RE 3I.1]. Write η = ℵ_δ. Then δ is a limit with cf δ = ω, and exactly one of three cases holds:

| case | (a) | (b) | new steps, and their referees |
|---|---|---|---|
| δ = ω | Theorem 1 [GS 9.11] | Theorem 2 [GS 9.12B = OPP10 10.2] | §§3–11 above |
| ω < δ < η (non-fixed: ℵ_{ω·2}, ℵ_{ω_1+ω}, ℵ_{ω_ω}, …) | [PO] Theorem P.9 | [PO] Corollary P.9A | PO-R1, PO-R2, PO-R3; GS-R18 ([GS] §10); EH-R6 ([EH] §2F); O-R18 ([OPP12]) |
| δ = η (a fixed point of the ℵ-function) | [RE] Theorem 3H.6 | [RE] Corollary 3H.7 | RE-H and O-R17 ([RE] §3G, [OPP11]); RE-I and O-R18 ([RE] §3H, [OPP12]) |

In general (b) is Lemma 3I.3 applied to (a), with J_1 = J_η (J_1 = ∅ for the slot P^η) and J_2 the chain's index
set; when they are equal it is the cited corollary. (c) is [H] Remark 9.2′ at η. ∎

**Lemma 3I.3 (closing (A) for any index sets) [RE 3I.3]. PROVED from the product lemma, [H] Lemma 2.8, [GS] Lemma
2.1, the (η + 1)-strategic closure of P^η × R^η_{J_1}, the λ-strategic closure of S over W_η[X_λ] [H, §3.3], and GCH;
refereed: RE-J (CORRECT WITH FIX, applied).** If Row wins with fixed moves in W_η[P^η × R^{η,τ}_{J_2}], then Opponent
has no winning strategy in W_η⁺ for the slot X_λ = P^η × R^η_{J_1}, for any J_1 and J_2. It is the argument of
Theorem 2 (Lemma 11.3 and [OPP10] 10.2) with the two index sets allowed to differ.

*The non-fixed singulars* [PO Theorem P.9, Corollary P.9A]. **P.9: PROVED modulo (i) the inputs of [GS] 8.26.1D
read at the levels m ∈ I_c of η, whose level-local re-readings at infinite levels are S1–S4; (ii) [FR] Theorem F.4's
inputs at ℵ_δ; (iii) P.1–P.8; (iv) V*_η ⊨ GCH and the level-free items of its label.** S1 ((M1)–(M4) at every
successor θ < η) is [EH] §2F (EH-R6); S2 ([ADG] 13.1–13.2 at every ordinal level) is [PO] Lemmas Q.1–Q.2 (PO-R3: "no
failing step; every PROVED core holds"); S3 (the diagonal system, the diagonal choice and the pattern tasks at
infinite levels) and S4 (the commitments) are [GS] §10, labelled there PROVED modulo S2 and PROVED (GS-R18: nothing
WRONG, no GAP). What changes from ℵ_ω:
- once δ ≥ ω_1 there are uncountably many levels, so the ω-valued level tag of the rows (§5) is not available
  ([F16] G2). Nodes are handled by routing tags, one bit or one ladder index per block ([PO] P.3–P.4), and first
  coordinates by a coarse level drawn from a countable set K = {j_0} ∪ I_c ([PO] P.5–P.6);
- the rows are [FR] F.1's rows with full blocks (no windows);
- there is one new computation, the staircase bound ρ(y*_m, α_0) < ω_{j_0+1} in place of < ω ([PO] P.2);
- the pull-back (Lemma 6.4) needs the counts at the star levels ([PO] P.1, §Q; [EH] §2G derives the same count by an
  independent route).

**P.9A: PROVED modulo Theorem P.9 and [OPP10] Prop 10.2's list read at η; refereed: PO-R2 (HOLDS).** Each step of
Theorem 2's proof is level-free, so closing (A) transfers: LH^0(η) in [H]'s unchanged 𝔻4, and a killer of η⁺.

*The fixed points of cofinality ω* [RE §§3G–3H]. At a fixed point two steps of Theorem 1 fail verbatim ([RE] §3G).
With windowed rows, raised window starts and an I-tag, the Row-side reduction transfers ([RE] Def 3G.2, Theorem
3G.4, Cor 3G.5; RE-H: no failing step; O-R17, the adversary note [OPP11]: HOLDS WITH FIXES, wording only). [RE] §3H
ports (Cap^{sel}) to these η: [GS] 8.26A, B, D level by level (Prop 3H.5), and the count of 8.24F (Lemma 3H.1).
**Theorem 3H.6 (Row wins) PROVED modulo the refereed inputs of 3H.8; Corollary 3H.7 (LH^0(η), for either fixed-point
slot) PROVED modulo 3H.6, [H] Lemma 2.8, [GS] Lemma 2.1, [H] §3.3, [TOWER] 2.2's profile of X_λ, and [OPP10] 10.2A
for the second slot; refereed: RE-I (nothing FALSE, no GAP; CORRECT WITH FIX, applied).**

*One design for all three chains* [RE 3I.2; OPP11 Lemma 11.2]. 𝔻4 contains none of the rows, tags, windows or star
sets. Each chain's fixed moves live in its own side model V*_η and are defined there from parameters of W_η, chosen
after 𝔻4; LH^0(η) mentions none of them. What 𝔻4 must fix uniformly is the slot at each singular, and all three
chains use [H]'s slots. The one imprecision found is the slot's index set J_η, which [H] §3.3 / [TOWER] 2.2 do not fix
canonically ("J* from ν's base"); Lemma 3I.3 makes the choice irrelevant. At fixed points, [OPP11] Lemma 11.2 (PROVED;
O-R17: HOLDS WITH FIX) shows that 𝔻4, W_η, H, R^η and the SCP proofs do not depend on the window design.

*Caveats.*
- RE-J refereed §3I before the referee reports on S2 and on S3–S4 were in. At our snapshot [RE] 3I.6 still lists S2
  as "referee running" and S3–S4 as unrefereed; PO-R3 and GS-R18 have since reported, as above.
- [PO] records S3–S4 as "not re-checked here". [PO] Theorem P.9 as a whole was refereed by PO-R1 (on [PO] §§0–5, at
  19:28: "the substitution list is essentially complete, and no missed use of ℵ_ω changes the argument") before S2–S4
  were written, and then by the adversary O-R18 ([OPP12], on [PO] as of 20:08, without §Q and S3–S4: "P.9 HOLDS modulo
  its list"; nothing FAILS). O-R18's wording fixes (P1, P2, P4; P4: the base j_0 is the one 𝔻4 uses at η) and
  O-R19's ([OPP13], on [PO] §Q and [GS] §10: all three HOLD) were applied in [PO] by its author at 20:32 and 20:42.
- Apart from these, each new step was refereed once. The ports were written and refereed on 1 Jan 2027, within a few
  hours. None of them has an exposition like §§3–10.

## 12. The bounded theorems at ℵ_{ω·2} and ℵ_{ω_1} [BD; RE §3J]

This section follows BOUND.md [BD], with its item numbers. BOUND's own arguments use no class forcing and no
[COF 2.1–2.3] item.

### 12.1 The design 𝔻^b [BD §1, Definition B.0]

Below ℵ_{ω·2} the successor cardinals ≥ ℵ1 are σ_k = ℵ_{k+1} and σ_{ω+n} = ℵ_{ω+n+1}; ℵ_ω is the only singular
cardinal below ℵ_{ω·2}; there are no fixed points of the ℵ-function and no inaccessibles. Work in L.
- 𝒬^b is the full-support iteration ⟨Q(σ_k) : k < ω·2⟩ of [H]'s graph orders; 𝕃^b is the full-support iteration over
  L[𝒬^b] of the levels F_σ = X_σ ∗ C(σ) ∗ A(σ) ∗ Build(ν) (σ = ν⁺ < ℵ_{ω·2}), each factor computed in the current model.
  X_σ is trivial for σ ≠ λ, and **X_λ := P^η × R^{η,τ}**. Build(ν) = B(ν) for ν regular uncountable, P_Λ^{ℵ_ω} at
  ν = ℵ_ω ([G5] Def 2.5, cf ω), trivial at ℵ_0.
- 𝔻^b := 𝒬^b ∗ 𝕃^b ∈ L is a set forcing. W_η is the model just before X_λ, V* := W_η[X_λ],
  W_η⁺ := V*[C(λ)][A(λ)], V^b := L^{𝔻^b}.
- 𝔻^b is [H] Cor 9.3's truncation with φ_0 replaced by ℵ_{ω·2}, and with [H]'s slot P^η × R^η replaced by
  P^η × R^{η,τ}. If L has an inaccessible κ_0, then 𝔻^b ∈ L_{κ_0}, so genericity over L and over L⁻ agree.

### 12.2 Arithmetic and scheduling [BD §2]

**Lemma B.1 (ZFC, GCH, cardinals) [BD B.1]. PROVED modulo the profiles (P-Q), (P-X), (P-C), (P-A), (P-B), [H] Lemma 3.2
and [LIT-IT]; refereed (BD-P5-1: HOLDS WITH FIX, applied).** Every model of 𝒬^b and 𝕃^b, and every model between two
factors of a level, satisfies ZFC + GCH and has the cardinals and cofinalities of L. (Induction on k ≤ ω·2: dense
sizes by [H] 3.2, tails add no short sequences, nice-name counts at successors, and at the limit stages ω and ω·2 the
regularity of μ_k⁺ and 2^{μ_k} = μ_k^{ℵ0} = μ_k⁺ computed in the ground. This is [H] Lemma 3.4 and Cor 9.3's
arithmetic, written out because ℵ_ω is now an interior limit stage.)

**Lemma B.2 (scheduling in 𝔻^b) [BD B.2]. PROVED from the profiles, B.1 and [LIT-IT]; refereed (BD-P5-1: HOLDS).** The
pieces between Q(σ) and A(σ) have the profiles [H] 4.11B needs; (SC1) holds (nothing after a builder adds a subset of
its cardinal); for λ_m := ℵ_{m+1}, every segment of 𝕃^b after F_{ℵ_m} is λ_m-strategically closed; C(λ) ∗ A(λ) is
λ-strategically closed in V*; each Build(ρ) comes directly after A(ρ⁺). The X-slot's closure is used only as
(η+1)-strategic closure and the < λ-closure of its R-factor (BD-P5-2 replaced an unproved sentence "X_λ is not
λ-strategically closed" by this statement).

### 12.3 Killers at successors of regulars [BD §3]

**Proposition B.3 [BD B.3]. PROVED modulo the list of [H] Cor 4.12 without [LIT-CF] and without [COF 2.1–2.3] ([H]
Lemmas 3.1, 4.4, 4.7, Theorems 4.8, 4.9, 4.11, Cor 4.11.1, Lemmas 4.10, 4.11A, [LIT-IT]), with B.1 and B.2 in place of
[H] 3.4 and 4.11B's list; refereed (BD-P5-1: HOLDS WITH FIX, applied).** For every regular uncountable ν < ℵ_{ω·2},
B(ν) adds a killer of ν⁺, and it survives to V^b. (The only singular predecessor is ℵ_ω, of cofinality ω, so the
[COF 2.1–2.3] cases of [H] Cor 4.12 do not occur.)

### 12.4 The interface of Theorem 1 with its ground, and (Red) [BD §4]

Theorem 1 is proved with W_η computed in 𝔻4 over L⁻. Its proof is a density argument over W_η. [BD] lists the facts
about W_η that its inputs use, read off Theorem 1's input list and a search of the design citations in [GS]
§§8.24–8.26, [RE] §§3E–3F and [FR] §5 (the search did not cover [EH], [ADG] §13, [GS] §§8.1–8.15, [COF], [LB] or
[OPP7]/[OPP8]; for those the facts used are the ones their own statements give):
- **(W1)** W_η ⊨ ZFC + GCH with the cardinals and cofinalities of L; likewise V* and W_η⁺.
- **(W2)** W_η = V_1[G] for a level iteration for (ω, 1) over the model after the levels ≤ ℵ1, so SCP_ω with base 1
  holds in the form (a)–(e) of [TOWER] Theorem 4.3, with the internals of its proof.
- **(W3)** W_η is a good ground for (ω, 1) ([FR] §1).
- **(W4)** □_{ℵ_m} holds in W_η, V*, W_η⁺ and V^b for every m ≥ 1.
- **(W5)** The [Elc26]-stage facts at ℵ_m: (M1), (M2) in its club forms, (M3), and (Club-χ)(H_m).
- **(W6)** The killer of ℵ_{m+1} built in F_{ℵ_{m+1}} survives to W_η.
- **(W7)** X_λ = P^η × R^{η,τ} over W_η has the profile (P-X) and adds no sequences of length ≤ η; C(λ) ∗ A(λ) is
  λ-strategically closed in V*.

Two inputs are stated in L[K] and carried to W_η by [GS] 8.15 (GS-R5): [GS] 8.9 (a), through (W3), and [LB] 4.2–4.4,
through (W1)–(W3).

**Lemma B.4 (the interface holds in 𝔻^b) [BD B.4]. PROVED modulo the cited lemmas' local parts and [LIT-IT]; refereed
(BD-P5-1: (W1), (W3), (W4), (W6), (W7) HOLD; (W2), (W5) HOLD WITH FIX, applied).** With W_η, V*, W_η⁺ and V^b as in
§12.1, (W1)–(W7) hold.

**Corollary B.5 (Theorem 1 in 𝔻^b) [BD B.5, with §9.4]. PROVED modulo Theorem 1 and its cited lemmas, Lemma B.4 and
Proposition B.9 (in Phase 5: modulo (Red)); refereed (BD-P5-1: "the mathematics HOLDS as a conditional"; BD-P6-1).**
In V* of 𝔻^b, Row wins 𝔊^{T,W}_η with the fixed moves (Φ^fin, T^M, 𝒲).

**(Red)** is the claim that the proof of Theorem 1, with its inputs, uses W_η only through (W1)–(W7). In BOUND's
Phase 5 it is an input, not a theorem, checked three times at the level of citations, not line by line: by BOUND's
author (through Theorem 1's input list and the search above), by the referee BD-P5-1 item by item (no uncovered
design dependence; the two unlisted inputs it found, (M4) and [EH] 2.1/2.3, are now listed), and by the adversary
O-R16 ([OPP10] §3: "no other use of the ground beyond BOUND.md's (W1)–(W7)").

**Proposition B.9 ((Red) as a theorem) [BD §9, Phase 6, written from 19:36]. Label in BOUND.md: "PROVED: a
verification. The line-by-line walk was delegated to three audit readers, then integrated and spot-checked by me
(9.0, 9.3)" ("me" is BOUND's author), "It is tabulated in 9.2 and refereed blind by P6-1 (9.7), with fixes
applied"; refereed: BD-P6-1 ("B.9
HOLDS WITH FIXES. No (OTHER) use of the ground was found").** Let W be a model, η = ℵ_ω^W, λ = η⁺, and
X := P^η × R^{η,τ} computed in W. Assume:
- (W1) W ⊨ ZFC + GCH (used: the GCH counts, the regularity of the ω_{i+1}, cf η = ω with η a strong limit; the
  clause "with L's cardinals and cofinalities" is not used);
- (W2°) SCP_ω with base 1 for the C⃗^{(i)}, in the statement clauses (a)–(e) of [TOWER] Theorem 4.3 only;
- (W3°) ⊑-coherent C⃗^{(i)} with C_{γ+1} = {γ}, (G1) for [F] §2's graphs G^{(i)}, and a well-order ◁ of some H(Θ′)
  with Θ′ < Θ (genericity is not used);
- (W4°) □_{ℵ_m} in W for every m ≥ 1;
- (W5°) the graphs H_m and rows z^{(m)} with (M3), (M1) and (M2) (club form) in W ((M2′) follows by AC; (M4) is
  definitional in W[X]);
- (W7°) X has the profile (P-X) over W (this follows from (W1)).

Then (a) the proof of Theorem 1 runs over W: in W[X], against Row's fixed moves, every assignment has a targeted
match and no move is faulty; and (b) [OPP10] Prop 10.1 holds with V := W[X], that is, the hypotheses of [G5]
Theorem 8.1 in its fixed-row form hold with these moves (Proposition 11.1 below).

*How it was checked* [BD 9.0–9.3]. Theorem 1's proof ([GS] §§9.1–9.11 as of about 19:50) was split into three parts.
Each part was walked line by line, through every cited lemma down to ZFC or (L), by a read-only audit reader (Claude
Opus 5.5, no web), which recorded every use of a property of the ground with its class: ZFC or a definition, one of
(W1)–(W7), or other. No entry is "other", so no further fact is needed, and several facts are used in weaker forms
((W6) and the second clause of (W7) are not used by Theorem 1). BOUND's author re-read the critical transfers.
Several items stated in L[K] lie on the path ([GS] 8.9 (a) = [U] 9.1, [LB] Lemma 1.1, [GS] 8.8.0, 8.7, Cor 8.8′ and
(U2), [LB] 4.2–4.3); [BD] 9.2 tabulates each, and each is used only for ZFC content or for content that B.9's
hypotheses supply (this table was corrected after the referee P6-1).

*Consequence* [BD 9.4–9.5]. Corollary B.5, Theorem B.7 and Remark B.6′ are then modulo B.4 and B.9 instead of
(Red), and BOUND states Theorem B "with no citation-level input": PROVED modulo (1) Theorem 1 and the lemmas in its
dependency chain, with [OPP10] Prop 10.1 (round 16: HOLDS), as proved, read over any W with B.9's hypotheses; (2) (L)
without [LIT-CF]; (3) the refereed notes behind [H] Theorem A (i)–(ii). This is Theorem 3 as stated in §1.2.

**The referee of B.9** [BD 9.7]. BD-P6-1 (blind; 1 Jan 2027, about 20:00–20:13 CET) walked [GS] §§9.1–9.11
independently of the tables and found no use of the ground outside the hypotheses ("No (OTHER) use of the ground was
found"). Its fixes, all applied in [BD]: the table of L[K]-stated items above (9.2 had said, wrongly, that all of them
but 8.9 (a) are off the path); SCP (d) is used at limit stages and in the ◁-least capture, not only SCP (a); B.9's
conclusion (b) for [OPP10] 10.1, which B.7 uses; the label names the method; gaps in the tables filled; stale
Phase-5 text removed. P6-1's own verdict is "B.9 HOLDS WITH FIXES. No (OTHER) use of the ground was found". BOUND's
verdict after applying the fixes (the author's, not re-refereed): "B.9 HOLDS, with fixes applied. (Red) is discharged, and Theorem B
(§9.5) has no citation-level input." B.9 has been refereed once; the fixes were not re-refereed.

### 12.5 Closing (B), and closing (A) in the truncation [BD §5]

**Proposition B.6 (closing (B)) [BD B.6]. PROVED modulo (P-X), [RE] 3E.11B and the [H] lemmas cited; refereed
(BD-P5-1: HOLDS).** With X_λ := P^η × R^{η,τ}: [H] Theorem A (i) for 𝔻^b is Lemma B.1, and (ii) is Proposition B.3
(the slot enters only through its profile); the scheduling holds; no other singular is affected; and in
W_η[X_λ] = V*, Row has a winning strategy in 𝔊^{T,W}_η (the fixed moves of Corollary B.5). This is [H]'s (RL) at ℵ_ω
for this slot.

**Theorem B.7 (the killer of ℵ_{ω+1}) [BD B.7]. PROVED modulo Corollary B.5, [G5] Theorem 8.1 (cf ω, in (L)), [OPP10]
Prop 10.1 (read over W_η of 𝔻^b by B.9 (b)) and [H] Lemmas 2.7–2.8; refereed (BD-P5-1: HOLDS; BD-P5-2 on the 10.1
citation: HOLDS WITH FIX, applied).** In V^b, ℵ_{ω+1} has a killer. (Row's fixed moves win in V*; they survive
C(λ) ∗ A(λ) to W_η⁺ ([H] 2.8); W_η⁺ ⊨ GCH; P_Λ^η adds a killer ([G5] 8.1); the rest adds no subset of λ ([H] 2.7).)

**Remark B.6′ (closing (A) in the truncation) [BD Remark B.6′]. PROVED modulo [OPP10] Lemma 10.2A and Prop 10.2 steps
(1)–(6) with their inputs, B.5 (so B.9), B.1–B.3 and B.8 for 𝔻^b_A, [H] 2.7, and [H] 7.11 at cf ω (modulo [G5]
§§4–7); refereed (BD-P5-2: HOLDS WITH FIX, label only, applied).** Let 𝔻^b_A be 𝔻4↾ℵ_{ω·2} with [H]'s own slot
P^η × R^η. In L^{𝔻^b_A}, Theorem 3 (i), (iii) and (iv) hold, and in place of (ii), LH^0(ℵ_ω) holds in W_η⁺. (𝔻^b_A
and 𝔻^b agree up to W_η; Theorem 2's steps (1)–(6) run over it; step (7) is redone with a set tail and [H] 7.11 at
cf ω, so neither [COF 2.1, 2.3] nor [LIT-CF] is needed.)

### 12.6 The bounded killer lemma and the theorem [BD §§6–7]

**Lemma B.8 (bounded Lemma 9.0) [BD B.8]. PROVED modulo [LIT-ℵ1]; refereed (BD-P5-1: HOLDS).** Let M ⊨ ZFC and κ a limit
cardinal such that every successor μ with ℵ2 ≤ μ < κ has a killer in M. Then no cardinal μ ≤ κ is a witness for ℵ1
in M. (Finite μ and ℵ0: complete graphs; ℵ1: [LIT-ℵ1]; successors: the killers; a limit μ ≤ κ: the disjoint union of
killers of cofinally many successors μ_i < μ is a killer of μ, since a triangle-free subgraph of chromatic number ℵ1
would meet some piece in a triangle-free subgraph of chromatic number ℵ1.) For Theorem 3 (κ = ℵ_{ω·2}) the limits up to the bound
are ℵ_ω and ℵ_{ω·2}; for Theorem 5 (κ = ℵ_{ω_1}) they are the ℵ_δ, δ ≤ ω_1 a limit (§12.7).

**Theorem 3** (= [BD] Theorem B) is stated in §1.2. *Proof.* (i) B.1; (ii) B.5 with B.6; (iii) B.3 for ν⁺ with ν
regular uncountable, B.7 for ℵ_{ω+1}; (iv) B.8 with κ = ℵ_{ω·2}. ∎

*Its inputs* [BD §7]: (I) Theorem 1 with its inputs, entering through B.4, B.5 and B.9 (with [OPP10] 10.1 through B.9 (b)); (I′) the
[LIT-CF]-dependent clauses of the cited notes ([TOWER] 2.4 / [H] 3.4, [ADG] 13.2's 𝔻4 clause, [EH] 2.5's L⁻ clause,
[EH] 2.2 via [TOWER] 3.2, [GS] 8.15's hypotheses) are replaced by their re-derivations in 𝔻^b (B.1, (W4), (W5), B.2 (a),
(W1)–(W3), (W6)); (II) (L) of [H, §2.5] without [LIT-CF]: [LIT-IT], [LIT-ℵ1], LIT-ρ, LIT-LHR, [E] Lemma 8.2, Jensen's
□ in L, [G5] Def 2.5, Lemma 4.3 and Theorem 8.1 (cf ω), [F] Lemmas 5.1–5.6, 6.1, Theorem 4.2, Lemma 9.2, Theorem 9.6;
(III) the working notes behind [H] Theorem A (i)–(ii): [H] Lemmas 3.1, 3.2, the [ELC] items of [H] §4, [H] 4.11A,
4.11B, 4.12, [H] Lemmas 2.7–2.8, [H] Lemma 7.5 (b) and [RE] 3E.11B. Not needed: [LIT-CF], [COF 2.1–2.3], [H] Remark
9.2′, and [H] Theorem A (iii)–(v) beyond ℵ_ω.

*Scope* [BD §7]. Theorem 3 says nothing about ℵ_{ω·2+1} or above; when [BD] §7 was written the next open case was the
reply layer at ℵ_{ω·2}. Theorem 4 (non-fixed case) and Theorem 5 now go past it, up to ℵ_{ω_1}.

### 12.7 The bound ℵ_{ω_1}: Theorem 5 [BD §10; RE §3J]

Theorem 3's method extends to the truncation 𝔻^{ω_1} := 𝔻4↾ℵ_{ω_1} [BD Def B′.0], now with [H]'s own slots. Below
ℵ_{ω_1} the successor cardinals ≥ ℵ1 are the ℵ_{α+1} (α < ω_1); the singulars are the ℵ_δ with δ < ω_1 a limit, all
of cofinality ω and none a fixed point; ℵ_{ω_1} itself is singular of cofinality ω_1 and is the bound, so ℵ_{ω_1+1}
needs no killer for a statement about cardinals ≤ ℵ_{ω_1}. The steps, all in [BD] §10 unless said otherwise:
- **Lemma B′.1** (ZFC, GCH, cardinals) [PROVED modulo the profiles, [H] Lemma 3.2 and [LIT-IT]]: every intermediate
  model, every side model V*_δ and every W⁺_δ satisfies ZFC + GCH with L's cardinals and cofinalities; this includes
  the limit steps at the countable limits and at ω_1.
- **Lemma B′.2** (scheduling) [PROVED from the profiles, B′.1 and [LIT-IT]] and **Proposition B′.3** (killers at the
  successors of regulars) [PROVED modulo B.3's list, with B′.1–B′.2].
- **Lemma B′.4** (the δ-interface) [PROVED modulo the cited lemmas' local parts, [TOWER] 4.3 with non-trivial slots,
  [EH] 2F.1–2F.2 and [LIT-IT]]: the analogues (W1)_δ–(W5)_δ, (W7)_δ of (W1)–(W7) hold at W_{ℵ_δ} of 𝔻^{ω_1}, for
  every limit δ < ω_1 and every base j_0.
- **Corollary B′.5** (ℵ_ω inside 𝔻^{ω_1}) [PROVED modulo Theorem 1 and its cited lemmas, [OPP10] 10.1, B′.4 and
  B.9]: B′.4 at δ = ω gives B.9's hypotheses.
- **Theorem 3J.1 with Proposition 3J.2** [RE §3J] ((T1)_δ + (T2)_δ, ω < δ < ω_1). Over W_{ℵ_δ} of 𝔻^{ω_1}, with J*
  the successors in (1, δ), P^η × R^{η,τ}_{J*} forces that Row wins 𝔊^{T,W}_{ℵ_δ} with [PO]'s fixed moves. 3J.1 is
  PROVED modulo [PO] P.9's inputs as proved and refereed, B′.4 and 3J.2. **3J.2 ((Red)_δ)** is the B.9-type check for
  [PO]'s chain (P.9 with [PO] §Q, [GS] §10, [FR] §§1–5 and [EH] §2F): it uses its ground only through weakenings of
  B′.4's items, with no other use and nothing to add to B′.4. Label: "PROVED: a verification by three audit readers,
  integrated and spot-checked" by [RE]'s author; the ℵ_ω items inherited from B.9 were classified by transfer, not
  re-walked (RE-K). The audit readers returned at about 20:27 (REPLY's status log), so they read [PO] before its
  O-R18 and O-R19 wording fixes (applied 20:32 and 20:42: Lemma P.4A, the base j_0, the explicit ψ); §3J cites neither
  P.4A nor [OPP13] 13.2. The [LIT-CF]-dependent inputs of [PO]'s chain are all replaced inside 𝔻^{ω_1} ([RE] 3J.5).
- **Proposition B′.6 and Corollary 3J.3** (closing (A) at every ℵ_{δ+1}, δ < ω_1 a limit) [PROVED modulo Lemma 3I.3,
  [H] Theorem 7.11 at cofinality ω (modulo [G5] §§4–7), [H] Lemmas 2.7–2.8, [GS] Lemma 2.1, B′.1, B′.2 and B′.4]: a
  Row win over W_{ℵ_δ} gives LH^0(ℵ_δ) and a killer of ℵ_{δ+1} that survives to V^{ω_1}. Its hypothesis is B′.5 at
  δ = ω and 3J.1 at δ > ω.
- **Assembly.** (i) is B′.1; (ii) is B′.3 at ν⁺ with ν regular and B′.6 at ℵ_{δ+1}; (iii) is Lemma B.8 with
  κ = ℵ_{ω_1}, with cofinal sequences of successors ℵ_{δ_n+2} (δ_n ↑ δ) below each ℵ_δ and ℵ_{i+2} (i < ω_1) below
  ℵ_{ω_1} (the earlier sentence with ℵ_{i+2}, i < ω, was false and was corrected after BD-P7-1).

Not needed [BD 10.5; RE Remark 3J.4]: [LIT-CF] and class forcing; [COF 2.1–2.3], since no singular of uncountable
cofinality has its successor below the bound; the fixed-point chain of Theorem 4, since there are no fixed points
below ℵ_{ω_1}; the V[K] grounds of [FR2] D.0; closing (B).

*Referee record.* BD-P7-1 (about 20:18–20:29) refereed [BD] §10 as first written, when (T2)_δ was still an open
input: "§10 HOLDS WITH FIXES. No mathematical step fails. One sentence was false, and the rest of the fixes were
scope, input list and attribution" (all applied). RE-K (about 20:33–20:44) refereed [RE] §3J: "No use of the ground
outside the hypotheses of 3J.2, no mathematical error, and no gap that breaks the argument"; 3J.1, 3J.2, 3J.4, 3J.5
CORRECT WITH FIX, 3J.3 CORRECT; all fixes applied. BOUND's Phase-8 update (§10.7), which records RE-K and states
"Theorem B′ is PROVED modulo its listed inputs, with no open input", is its author's and was not re-refereed.

## 13. Novelty and priority (as far as we found)

The search is recorded in [PR] (1 Jan 2027; web searches and fetches logged there).
- **As far as we found, this is the first model with 2^ℵ0 < ℵ_ω (here GCH) in which a successor of a singular cardinal
  is not a witness for ℵ1.** (The models are those of Theorems 2, 3 and 5; by Theorem 4, in (L⁻)^{𝔻4} this holds for the
  successor of every singular of cofinality ω.) We found no published, arXiv or EPAD/GitHub
  source with a model of 2^ℵ0 < ℵ_ω and a graph of chromatic number ℵ_{ω+1} (or of any successor of a singular) with
  no subgraph of chromatic number exactly ℵ1 [PR §0]. The new part is the successor of a singular: killers at
  successors of regular cardinals come from [Elc26]'s construction (re-proved in [H], in a model of GCH), and at ℵ2
  concurrent work by Ruth Wang gives one in a model of GCH (a Lean development; [PR §2.3]).
- **With a large continuum it is known.** Komjáth, "Subgraph chromatic number", DIMACS Ser. Discrete Math. Theoret.
  Comput. Sci. 58 (2002), 99–106 [Ko02], **Theorem 3**: for a closed set A of uncountable cardinals whose singular members
  are limit points of A, a ccc forcing adds a graph X with I(X) = A (and, in the proof, S(X) = A). With A = {ℵ_{ω+1}}
  this gives a graph of chromatic number ℵ_{ω+1} with no subgraph of chromatic number ℵ1. The forcing adds many Cohen
  reals, so 2^ℵ0 > ℵ_{ω+1} there [PR §2.1].
- **The constraints this must respect.** (a) Shelah [Sh:347, Thm 4.1], in L: as quoted in Komjáth's survey, a graph X
  with |X| < κ^{+κ} and χ(X) > κ has an induced κ-chromatic subgraph [PR §2.2]. For κ = ℵ1, κ^{+κ} = ℵ_{ω1} > ℵ_{ω+1},
  so in L no graph of size ℵ_{ω+1} with chromatic number > ℵ1 lacks a subgraph of chromatic number exactly ℵ1. Our
  killer of ℵ_{ω+1} lacks one, so our model must differ from L at ℵ_{ω+1}; it does, since the levels of 𝔻4 add it.
  (b) The Lopez/Yu lemma (ZFC; J. Lopez's Lemma 3(b), which credits Yi Yu's notes; reproduced as [D, Theorem 5.2]): at
  ℵ_ω whenever 2^ℵ0 < ℵ_ω (by Hausdorff, ℵ_n^{ℵ0} = ℵ_n · 2^{ℵ0} < ℵ_ω), every graph with chromatic number ℵ_{ω+1} has a subgraph with
  chromatic number ℵ_ω. With Komjáth 2002 Theorem 4 (a singular member of the set of subgraph chromatic numbers is a
  limit point of it), that set is cofinal in ℵ_ω for every such graph. So a GCH killer of ℵ_{ω+1} must have many
  subgraph chromatic numbers and still omit ℵ1, and Komjáth's method (only ℵ_{ω+1}) is impossible there [PR §3].
- The size-incompactness results at ℵ_{ω+1} (Rinot 2015; Lambie-Hanson–Rinot 2019; Shelah) give graphs all of whose
  subgraphs of size ≤ ℵ_ω are countably chromatic; they do not claim the absence of ℵ1-chromatic subgraphs
  [PR §§1–2].
- Fullness of EH(ω_m, ω) in 𝔻4 (Corollary 4.2) is probably a routine extension of [Ko92]; no claim.
- The rows, the diagonal system, the private kill and closing (A) are statements about our own constructions.

That is a reading, not a proof of priority. [PR] did not read Komjáth 1988 or Baumgartner 1984 in full, and did not
find any later Shelah paper on spectra at singular successors [PR §5]. **An expert check is advised.**

**Correction to an earlier package (our first follow-up, EPAD mqun6j, folder p1175c, Theorem F).** A blind check [KC] of
[Ko02] against that package (1 Jan 2027, by a Claude agent, from an OCR text of an author preprint; we assume its
theorem numbering is that of the published version) found that most of Theorem F's consequences for #1175 are not
new.
- [Ko02] Theorem 3 gives a graph X that is a disjoint union of graphs on the regular κ ∈ A, and every subgraph of the
  one on κ has chromatic number ≤ ℵ0 or exactly κ. The check verified the proof, including the step from I(X) to
  S(X), with routine omissions.
- **Corollary F2 is not new.** With A = {μ}, for μ regular ≥ ℵ2 (for example ℵ3, ℵ_{ω+1}, ℵ_{ω1+1}), there is
  consistently a μ-chromatic graph with no ℵ1-chromatic subgraph at all.
- **The #1175 parts of F1 and F4 are not new either.** Take A = the cardinals in [ℵ2, λ] and an iteration of length
  λ⁺ over 2^λ = λ⁺. (The paper says only "sufficiently large length", so λ⁺ is our reading.) Then 2^ℵ0 = λ⁺, and with
  Land for μ = ℵ1, no uncountable μ < 2^ℵ0 is a witness for ℵ1. Komjáth's hosts are stronger than ours.
- **What remains of Theorem F:** the graph itself for λ > ℵ1 (no uncountable independent set, every triangle-free
  subgraph countably chromatic), and Corollary F3 on the "≥" form of the problem. Komjáth's proof does not control
  triangle-free subgraphs, so it says nothing there.
- The survey [Ko11, §2] cites [Ko02]. We read the survey but missed this. No mathematical conflict was found.

An Update paragraph to this effect has been added to the p1175c README, and the credits in [D] now name [Ko02] first.
None of this touches Theorems 1–5, whose models satisfy GCH.

## 14. Outlook: what remains

Nothing in this section is claimed. It records work in progress in our notes, so that a reader knows where the
boundary is.
- **Cofinality > ω: the open part.** [H] Theorem A(v) needs LH^0(η) at every singular; after Theorem 4 what is
  missing is exactly the singulars of uncountable cofinality.
  - *Non-fixed ℵ_δ with cf δ > ω* ([PO] §§4–5). The chain of Theorem P.9 does not port as it stands, and [PO] states
    what fails. At cf δ = ω_1 the nodes port (routing, P.10), and the first coordinates leave one residue R^{fc}
    (P.11–P.12), which is small and localised. At cf δ ≥ ω_2 there is also a node residue R^{nd} at the limit blocks
    of uncountable cofinality (P.13 (b)). [PO] §Q (PO-R3) closes the count side (its O3), so what remains is exactly
    **[PO] O1 = (Clean^{fc})** (a device or capture giving u_x = u_α on R^{fc}(x, α)) and **[PO] O2 = (Clean^{nd})** (the same
    for R^{nd}), both OPEN; Corollary P.14 is conditional on them. Obstructions for the devices tried are PROVED
    (P.13 (a)–(c)): no ω-valued tag that is a function of the level can replace the level. These are limits of
    devices, not refutations of Row; nobody has shown that the Opponent can use R^{fc}.
    [PO] §S (written from 20:32; no referee record at our snapshot) restates this as one conditional at every non-fixed
    singular of uncountable cofinality, (Clean^{fc}) + (Clean^{nd}) ⇒ Row wins ⇒ LH^0(η) (Theorem S.6), checks the
    other inputs at cf δ > ω (S.4–S.5), and records that a sufficient condition offered earlier in [PO] (P.12, P.14:
    w_ν <_{m−1} x_ν) never holds at a selected arm (S.1–S.2).
  - *Fixed points of uncountable cofinality* ([RE] 3G.7). The node side transfers inside the intervals of the hybrid
    designs; Residues 1 and 2 (first coordinates, and nodes read in full blocks of uncountable cofinality) are OPEN.
  - [EH] §2G (written 19:40–20:20; EH-R7: nothing FALSE, one GAP in 2G.5 as first written, closed by its fixes) shows
    that 8.24F's slot count is safe on full blocks at cofinality > ω (2G.6). [EH] §2H (written from 20:25; EH-R8,
    about 20:28–20:37: nothing FALSE, fixes applied; 2H.6 (d) still SKETCH) shows that [H] Lemma 7.17's agreement count
    survives the modified full blocks considered. So the residues above are failures of the x/α clause, not of the
    counts.
- **The conditional full assembly.** [BD] §11 (Theorem C, written from 20:35; BD-P8-1, about 20:39–20:50: "No ERROR",
  fixes applied) writes out [H] Theorem A(v) with Theorem 4 in place at cofinality ω: if Row wins 𝔊^{T,W}_η with
  fixed moves at every singular η of uncountable cofinality, fixed or not, then in (L⁻)^{𝔻4} every successor μ ≥ ℵ2
  has a killer and no cardinal is a witness for ℵ1. Its hypothesis is open ([BD] 11.5 lists what remains; a
  proposed sufficient condition (Tw) was refuted by the referee of an unshipped idea note, REFEREE-FABLE18, cited in
  [BD] 11.0 and [PO] S.2 but not re-checked there), so this is a conditional, stated here as outlook only.
- **Beyond.** A model with no witness for ℵ1 at all needs (RL) or LH^0 at every singular of 𝔻4 ([H] Theorem A(v)). If
  that were proved, [H] Remark 9.5 would apply: with DotCSV's positive consistency result (EPAD rrzjvv, site verdict PARTIAL; from large
  cardinals, a model in which every λ ≥ ℵ2 is a witness for ℵ1), the statement at κ = ℵ1 would be independent of ZFC
  relative to those large cardinals. A conditional only.

## 15. INDEPENDENT REVIEW

All referees were Claude agents (Claude Opus 5.5), run blind, read-only, without web access and without running code.
The referees in the table refereed our working notes (shipped, with their referee records). Two further blind
referees then read this README, notes/README.md and the submission text: REFEREE-1 (mathematics and labels, against
the notes) and REFEREE-2 (presentation, honesty, priority and credits, privacy); both returned READY AFTER FIXES (their
rows below). Their fixes were applied by the writer of this README; the final wording was not re-refereed, and the text
on Theorem 5 (§§1.2, 12.7, and in the submission) was written after their reports. A third blind referee, REFEREE-3,
then fix-checked this round and gave Theorem 5 its first read: READY AFTER FIXES, no mathematical problem and no
overclaim found; its fixes were applied afterwards and were not re-refereed. These are AI
reviews; **no human has checked this package.** Rounds O-R12 to O-R18 were run by one and the same referee agent (its
identifier is in the OPP notes), so they are not independent of one another; O-R19's record names no agent; BD-P5-2
is BD-P5-1's second pass.

| referee | date and time (CET, 1 Jan 2027) | scope | verdict |
|---|---|---|---|
| GS-R14 | 18:35–18:52 | [GS] 8.25.6, 8.26 (Construction 7.6, Props 7.7, 9.2, Lemma 8.5) | no claim WRONG; 8.26E/F CORRECT WITH FIX (only the selected form); overclaims corrected |
| GS-R15 | 18:57–19:07 | the composed theorem 8.26.1D (Theorem 1) and 8.26.1A–G | CORRECT WITH FIX (citations and labels; no mathematical gap) |
| GS-R16 | 19:13–19:27 | [GS] §9 as first written (§§3–11 here) | no step WRONG, no GAP; citation, notation and label fixes, all applied; eleven earlier referee records spot-checked and borne out |
| GS-R17 | 19:30–19:36 | [GS] §§9.9–9.13 after restructuring (§8, Theorem 1, §11) | none WRONG, no GAP; Theorem 1 CORRECT; fusion, selected form, transfer, bounded corollary CORRECT WITH FIX, applied |
| GS-R18 | 19:58–20:08 | [GS] §10 (the port items S3–S4 at non-fixed singulars; Theorem 4) | nothing WRONG, no GAP; 10.5 CORRECT WITH FIX (labels only), the rest CORRECT; fixes applied |
| earlier GS referees | 1 Jan, before 18:35 | GS-R1 (I1, Lemma 2.1), GS-R2 (Lemma 8.1), GS-R4 (8.8, 8.8.0, 8.9), GS-R5 (8.15), GS-R11 (8.24), GS-R12 (8.25.1–3) | as recorded in [GS] §§7, 8.7, 8.12, 8.18, 8.24.5, 8.26.2; see also [H, §12] |
| RE-D | 18:00–18:10 | [RE] 3E.8 (κ̂-rows, cleanness, critical points) | no failing step; fixes applied |
| RE-F | 18:19–18:27 | [RE] 3E.11 (R^{η,τ}, legality, private kill) | no failing step; 3E.11C, D CORRECT WITH FIXES, applied |
| RE-G | 18:31–18:40 | [RE] §3F (staircase, capture in ⊑_m, (In1)) | no failing step; 3F.2 CORRECT WITH FIXES; the Consequence relabelled conditional |
| RE-H | 19:16–19:28 | [RE] §3G (fixed points; Theorem 4) | no failing step; fixes applied |
| RE-I | eighth session (time not recorded in [RE]) | [RE] §3H (fixed points of cofinality ω; Theorem 4) | nothing FALSE, no GAP; Lemmas 3H.1–3H.2, Construction 3H.4 (c), Prop 3H.5, Thm 3H.6, Cor 3H.7 CORRECT WITH FIX; fixes applied |
| RE-J | ninth session (time not recorded in [RE]) | [RE] §3I (Theorem 4 = 3I.1, Lemma 3I.3, the fit of the chains) | nothing FALSE at the level of theorems, no GAP breaking the argument; 3I.1–3I.3, 3I.5, 3I.6 CORRECT WITH FIX; 3I.4 stays SKETCH (a cross-check, not used by Theorem 4); fixes applied |
| EH-R1, EH-R2 | 17:16–17:27; 17:26–17:32 | [EH] §§1–2, 2A–2B ((M1)–(M4), fullness) | no GAP, nothing FALSE; fixes applied |
| EH-R6 | 19:20–19:33 | [EH] §2F ((M1)–(M4) at every singular; Theorem 4) | nothing FALSE; fixes applied |
| EH-R7 | about 20:07–20:18 | [EH] §2G (the count at every cofinality; outlook only) | nothing FALSE; one GAP in 2G.5 as first written, closed; 2G.2–2G.6 HOLD WITH FIX, applied |
| EH-R8 | about 20:28–20:37 | [EH] §2H ([H] Lemma 7.17 for modified full blocks; outlook only) | nothing FALSE; 2H.1, 2H.2, 2H.3 (c), 2H.4–2H.5, 2H.6 (c) HOLD WITH FIX, applied; 2H.6 (d) SKETCH |
| ADG-P3-1 | 18:28–18:36 | [ADG] §§12–13 (Lemmas 7.3–7.4) | 13.1 HOLDS WITH FIXES, 13.2 HOLDS |
| O-R12, O-R14 | phase 7 (from 17:55); phase 8 (from 18:10) | [OPP7] (Lemma 7.2, 8.24 rows); [OPP8] (3E.8, Prop 8.1) | no escape; fixes applied |
| O-R15 | 18:56–19:00 | [OPP9] (Props 9.1–9.4, the 8.26C fix) | nothing fails; 9.1 HOLDS WITH FIX |
| O-R16 | about 19:25 | [OPP10] (Prop 10.1, Lemma 10.2A, Prop 10.2, Remark 10.3, fixes F1–F5) | HOLDS WITH FIXES, none mathematical |
| O-R17 | about 19:52–20:02 | [OPP11] on [RE] §3G (Lemmas 11.1–11.4, Remark 11.5) | nothing FAILS; §3G HOLDS WITH FIXES (wording); Lemma 11.2 HOLDS WITH FIX |
| O-R18 | about 20:13–20:22 | [OPP12] on [PO] P.1–P.10, P.13, Cor P.9A (not §Q, not S3–S4) and [RE] §3H | nothing FAILS, no silent use of η = ℵ_ω; P.9, P.9A HOLD WITH FIXES (wording, P1, P2, P4), [RE] §3H HOLDS WITH FIX (R1) |
| O-R19 | report about 20:45 (on the draft of about 20:31) | [OPP13] on [GS] §10 (S3–S4) and [PO] §Q (S2, O3) | nothing WRONG, no GAP; the adversary found no failing step and no faulty Row move; wording fixes and a scope note applied |
| PO-R1 | about 19:29–19:41 | [PO] §§0–5 as of 19:28 (P.1–P.14; S2–S4 then SKETCH) | no item WRONG; fixes applied, overclaiming labels lowered |
| PO-R2 | about 19:44–19:50 | [PO] §3A (the I-tag, Corollary P.9A) and S1 | HOLDS WITH FIXES; nothing WRONG; P.9A HOLDS |
| PO-R3 | about 20:02–20:12 | [PO] §Q (S2: Q.1–Q.2; O3: Q.3–Q.9) | no failing step; every PROVED core holds; citation and wording fixes applied |
| BD-P5-1 | 19:12–19:26 | [BD] §§0–7 (Theorem 3) | no failing mathematical step; list and citation fixes; (Red) made explicit |
| BD-P5-2 | 19:29–19:40 (BD-P5-1, second pass) | [BD] fixes and additions (B.7's citation, Remark B.6′, the X-slot paragraph) | every fix holds, (Red) honest, no mathematical step fails; one false sentence replaced |
| BD-P6-1 | about 20:00–20:13 | [BD] §9 (Proposition B.9, the tables, Theorem B final form, flags F1–F10) | B.9 HOLDS WITH FIXES; no (OTHER) use of the ground; fixes applied; F1–F10 hold (F7 corrected) |
| BD-P7-1 | about 20:18–20:29 | [BD] §10 as first written (Theorem B′ = Theorem 5, model side; (T2)_δ then open) | §10 HOLDS WITH FIXES; no mathematical step fails; one false sentence (B.8's cofinal sequences) corrected; scope, input-list and attribution fixes applied |
| BD-P8-1 | about 20:39–20:50 | [BD] §11 (Theorem C, the conditional full assembly; §14 only) | No ERROR; C.1, C.3, 11.5 HOLD WITH FIX; C.2 and Theorem C HOLD; fixes applied |
| RE-K | about 20:33–20:44 | [RE] §3J (Theorem 3J.1, Prop 3J.2 = (Red)_δ, Cor 3J.3, Remark 3J.4; Theorem 5, chain side) | no use of the ground outside 3J.2's hypotheses, no mathematical error, no gap that breaks the argument; 14 table entries sampled, all consistent; 3J.3 CORRECT, the rest CORRECT WITH FIX, applied |
| KC-1 | written 19:42–19:44 | [Ko02] Theorem 3 and its proof, against our first follow-up's Theorem F ([KC]) | Ko02's proof correct (routine omissions), S(X) = A for all subgraphs; F2 and the #1175 parts of F1, F4 anticipated; F3 not |
| REFEREE-1 | report written 20:41 | this README and the submission, against the notes: statements, labels, referee records | READY AFTER FIXES; no mathematical error; two required fixes (one misattributed verdict, one incomplete modulo list) and optional ones, applied |
| REFEREE-2 | report written 20:36 | this README, notes/README.md and the submission: honesty, priority and credits, privacy, checksums | READY AFTER FIXES; nothing dishonest, no privacy leak; title, placeholder and wording fixes, applied |
| REFEREE-3 | report written 21:04 | fix-check of the REFEREE-1/2 fixes in this README, notes/README.md and the submission; first read of Theorem 5 against [BD] §10 and [RE] §3J | READY AFTER FIXES; all REFEREE-1/2 fixes applied correctly; Theorem 5 matches [BD] Theorem B′ in statement, model and label; no mathematical problem, no overclaim, no privacy leak; one garbled sentence (§12.6), the submission's Theorem 5 list, bookkeeping; fixes applied afterwards, not re-refereed |

*Inputs from [H]* keep their records there ([H, §12]: T-R1, E-R1, GL-R1, F-R1, C-R series, REFEREE-1 to REFEREE-3).

*Points a checker should know.*
- [GS] 9.3 had said that P^η × R^{η,τ} "is not λ-strategically closed" ([OPP10] F3). BD-P5-2 found that sentence
  unproved (and in W_η probably false); it is removed from [BD] and, in our snapshot, withdrawn in [GS] 9.3 (flag F2).
  No step uses it either way; this README does not assert it (Lemma 3.1).
- [GS] 9.13's label still mentions BD-P5-2 as pending; an update paragraph after it (about 20:20) records that P5-2
  is done and that (Red) is discharged by B.9.
- [RE] 3I.0 and 3I.6 describe S2 as under referee and S3–S4 as unrefereed, as first written; an update in 3I.6 (written
  with §3J) records PO-R3 and GS-R18, and O-R19 has since reported (§11A). [PO] cites S3–S4 from [GS] §10 and says
  it did not re-check them.
- **A correction to [H] §2.3 ([BD] flag F1).** [H] as first published defined t ∈ N^{LHR}_β iff t < β and
  sup(C_β ∩ t) < min C_t, "as in [F, §2]", dropping two clauses of [F] §2 / [FR] F.0. That larger graph is not the one
  LIT-LHR covers. [H] §2.3 now has the correct form, N^{LHR}_β = {t ∈ C_β : min C_t > sup(C_β ∩ t) ≥ min C_β}
  (corrected on 1 Jan 2027 in commit 8ee7d82, with a note "Correction after publication" in [H, §12]); no conclusion
  of [H] changes, since its proofs use [F]'s form. BD-P6-1 confirmed the flag and that it is off the path of
  Proposition B.9. [GS] 9.1 now cites [F] §2 for the G^{(i)} (flag F1 applied in [GS]), as do Setting 3.0 and
  B.9's (W3°).
- [BD] §9.6 lists nine further wording or citation points (F2–F10) in [GS] §9 and [H]; none affects a conclusion,
  and BD-P6-1 found that all of them hold (F7 in corrected form). They were applied in [GS] §9 by its author at
  about 20:26 (in our snapshot; wording and citations only). F2–F6, F9 and F10 are taken into account above (§4, Lemma 3.1, Setting 3.0,
  Lemma 5.5, §8's set-up, §2.3). F7: [GS] 8.15 (c) had cited "[F] 7.2 (a)" for hypothesis (A); for H^{(ω)} the right
  citation is [COF] 10.6 with (G1), since [F] Lemma 9.1 is stated in L[K] (this affects Lemma 5.6 (c)'s citation).
  F8: the ground coding of folds and patterns covers their values in V* only because X adds no ≤ ℵ_{m−1}-sequences
  (Lemma 3.1); this is used in Lemma 6.1.
- This README and the submission text were refereed by REFEREE-1 and REFEREE-2, before the fixes of that round and
  before Theorem 5 (§12.7) was added, and then by REFEREE-3 (a fix-check, and the first read of Theorem 5); REFEREE-3's
  fixes and the final wording were not re-refereed. The notes' summaries of one another were
  not refereed as such.

## 16. Authorship and AI disclosure (WHAT IS MINE)

The results and proofs labelled as ours were found and written by Claude agents (Anthropic: Claude Opus 5.5) in Claude
Code, working for Nacho Mascort, who directed the work. The referees were Claude agents (§15). Idea notes by Claude
agents on another Anthropic model (Claude Fable) proposed several mechanisms used here, all then checked, written and
refereed by Opus agents:
- **FABLE15 L1** ([F15]): the diagonal system of stable triples and the diagonal (M2)-choice (Construction 7.6,
  Proposition 7.7), with the □-guided limits (In2) and (In1) as its inputs;
- **FABLE16 G3–G5, N1** ([F16]): that the recorded "every live task" form is false (Proposition 9.3) and the selected
  form is what is proved; composing the chain directly; the two closings of the X-slot; stating the bounded theorem;
- **FABLE16 G2, G4, N2** ([F16]), as used in [PO]: the level problem once there are uncountably many levels, what the
  pull-back reads, and the capacity limit of the <_{m−1}-cone (the routing tags and the coarse level are [PO]'s);
- earlier rounds FABLE12–FABLE14 (not shipped; cited inside [EH], [RE] and [GS]): the (M)-rows and the club and
  higher-arity forms of (M) (FABLE13 I1–I4), the tests J5–J7 (FABLE14). Corollary 2.6 of [EH] is recorded there as
  "the proof is Fable's".

- **Ours:** Theorem 1 and §§3–10 as assembled (the rows Φ^fin and their tags, folds and patterns, cleanness and the
  pull-back, the diagonal system, the fusion with pattern tasks, (Cap^{sel}), the private kill); Proposition 9.3;
  Theorem 2 and Lemma 11.3; Theorem 4 with its ports ([PO] P.1–P.9A and §Q, [GS] §10, [RE] §§3G–3I, [OPP11]); the
  truncation 𝔻^b and Theorem 3 with Lemmas B.1–B.8 and the audit B.9; the truncation 𝔻^{ω_1} and Theorem 5 with
  B′.1–B′.6 and [RE] §3J (the audit 3J.2); Corollary 4.2 as stated for 𝔻4 (no
  novelty claimed, §13). The fixes of §15 are the referees'.
- **elcontemplador's [Elc26]:** the stages Q(θ), A(θ), B(θ), re-proved in [H, §4]; (M1)–(M3) are facts about them.
- **Not ours:** Todorcevic's ρ, ρ̄ [To87]; the Lambie-Hanson–Rinot graphs [LHR17]; Jensen's □ in L; S. Friedman's class
  forcing over L [LIT-CF]; [LIT-ℵ1] (credited in [D] to Land and Beltran); Komjáth's EH(μ, ω) [Ko92] and his
  Theorems 3–4 of [Ko02]; Shelah's [Sh:347]; the Lopez/Yu lemma; DotCSV's rrzjvv (cited only in §14); everything
  credited in [D]–[H] (Yu, Lopez, DotCSV, elcontemplador, Land, Beltran, Komjáth, Seijo, Wang, Rinot, Eskew–Hayut,
  Ben-David–Magidor, Shelah, Jensen); standard forcing facts (product lemma, nice names, strategic closure, Fodor).

**No human has verified any of it.**

## 17. How to check, and scope

**What to check first.**
- Lemma 6.4 and Lemma 6.3: the pull-back of E-type endpoints into J = J_{β′θ′} (parity of F^m, properness of c^m_ζ).
- Theorem 9.4: that every critical point of (x, α) lies in [w_ν, x) ([RE] 3E.8G (a)), and that (IK^κ) is legal
  (Lemma 8.3).
- Construction 7.6 and Proposition 7.7: heredity of stability, and why only t_{θ*} is used (no lower bound exists).
- Lemma 8.5: the cofinality step inside ⊑_m (ρ(y*_m, z′) < ω_m at limit stages; the threshold clause).
- Theorem 1 step 2: the top's data are decided after its anti-tags are fixed.
- Theorem 2 steps 2, 4–6: the product identity V*[G_S] = W_η⁺[G_T], and the order rise-then-descend.
- (Red) and Proposition B.9: whether any input of Theorem 1 uses W_η beyond (W1)–(W7); [BD] §9.2 tabulates every use.
- Theorem 5: B.8's cofinal sequences below ℵ_δ and ℵ_{ω_1} ([BD] 10.5), and [RE] 3J.2's tables against the δ-interface.
- Theorem 4: [PO] P.2 (the staircase bound at a non-fixed η), P.3–P.6 (routing tags and the coarse level), and
  Lemma 3I.3's two groupings of one poset; at fixed points, [RE] Theorem 3G.4 and Lemma 3H.1 (the count).
- Smallest case: m = 3 (the least star level), with labels κ < ω_2.

**Scope.**
- *Over L⁻ (from Con(ZFC)), modulo (L) including [LIT-CF] and the notes cited:* Theorem 1, Corollary 11.2, Theorem 2
  (at η = ℵ_ω), Theorem 4 (at every singular of cofinality ω), Corollary 4.2.
- *Over L by set forcing, modulo (L) without [LIT-CF] and the notes cited (with Proposition B.9 in place of (Red)):*
  Theorem 3 and Remark B.6′; Theorem 5 (also without [COF 2.1], and with Proposition 3J.2 for the non-fixed chain).
- *ZFC:* Lemma 11.3's splitting (in any GCH model), Lemma B.8, Proposition 9.3's counterexample (for the run below its
  p_0).
- No Lean formalisation. No human check. **Nothing here settles #1175.**

**Source map** (working note → README):

| working note | README |
|---|---|
| [GS] 9.0–9.1, 8.8.0; [RE] 3E.11A–B | §3 |
| [GS] 9.3; [EH] 1.2–1.4, 2.5, 2A.1, 2.6, 2B.1; [OPP7] 7.2 | §4 |
| [GS] 9.4–9.5 (8.1, 8.24A–B, 8.25E–G, 8.9 (a)); [RE] 3E.8A–B, 3E.11C | §5 |
| [GS] 9.6–9.7 (8.24D, F, G, 8.25G); [RE] 3E.8C–E | §6 |
| [GS] 9.8 (8.8, 8.26A–B); [RE] 3F.3; [ADG] 13.1–13.2, 12.3 | §7 |
| [GS] 9.9 (8.26D); [RE] 3F.1–3F.2, 3E.11B; [FR] §5; [COF] 6.4–6.6, 10.3, 10.6 | §8 |
| [GS] 9.10 (8.26.1B); [RE] 3E.11D, §3F; [OPP9] | §9 |
| [GS] 9.11, 9.14, 9.15, 8.26.2 | §10, §15 |
| [GS] 9.12; [OPP10] | §11 |
| [RE] §§3G–3I; [PO] §§0–3A, §Q; [GS] §10; [EH] §2F; [OPP11]–[OPP13] | §11A |
| [BD] §§1–9; [BD] §10 and [RE] §3J | §12; §12.7 |
| [PR]; [KC] | §13 |
| [PO] §§4–5; [RE] 3G.7; [EH] §§2G–2H; [BD] §11; [F16] G2 | §14 |

## 18. References

- [Bu99] Some of Paul's favorite problems, booklet, Budapest, July 1999, item 7.92.
- [D] Our second follow-up, EPAD zkbsha, https://github.com/NachoSEO/erdos-results/tree/main/p1175d.
- [E] Our third follow-up, EPAD 92uv72, https://github.com/NachoSEO/erdos-results/tree/main/p1175e.
- [F] Our fourth follow-up, EPAD dzzqeq, https://github.com/NachoSEO/erdos-results/tree/main/p1175f.
- [G5] Our fifth follow-up, EPAD rk3s8y, https://github.com/NachoSEO/erdos-results/tree/main/p1175g.
- [H] Our sixth follow-up, "Erdős #1175: a global assembly over L — the consistent refutation at ℵ1 reduced to a reply
  layer; the label layer at every singular", [`../p1175h/`](../p1175h/) (with its notes in
  [`../p1175h/notes/`](../p1175h/notes/)). Not submitted separately; covered by this package's submission.
- Our first follow-up, EPAD mqun6j (Theorem F), https://github.com/NachoSEO/erdos-results/tree/main/p1175c; and EPAD
  uepndq (DOI 10.5281/zenodo.25843110).
- [Elc26] elcontemplador (with OpenAI Codex), Chromatic gaps with a fixed countable bound, research draft, 31 Dec 2026,
  github.com/elcontemplador/erdos-1175-chromatic-gaps, commit 79693fd.
- [Ko92] P. Komjáth, The chromatic number of some uncountable graphs, in: Sets, Graphs and Numbers, Colloq. Math. Soc.
  J. Bolyai 60 (1992), 439–444.
- [Ko02] P. Komjáth, Subgraph chromatic number, in: DIMACS Ser. Discrete Math. Theoret. Comput. Sci. 58 (2002),
  99–106; Theorems 3, 4 (read in an author preprint).
- [Ko11] P. Komjáth, The chromatic number of infinite graphs — A survey, Discrete Math. 311 (2011), 1448–1450,
  doi:10.1016/j.disc.2010.11.004.
- [Sh:347] S. Shelah, Incompactness for chromatic numbers of graphs, in: A Tribute to Paul Erdős (1990), 361–371.
- [Ri15] A. Rinot, Chromatic numbers of graphs — large gaps, Combinatorica 35 (2015), 215–233.
- [LHR17] C. Lambie-Hanson, A. Rinot, Reflection on the coloring and chromatic numbers, arXiv:1708.06929;
  Combinatorica 39 (2019), 165–214.
- [To87] S. Todorcevic, Partitioning pairs of countable ordinals, Acta Math. 159 (1987), 261–294.
- [To11] S. Todorcevic, Combinatorial dichotomies in set theory, Bull. Symbolic Logic 17 (2011), 1–72.
- [LIT-CF] S. D. Friedman, Fine Structure and Class Forcing, de Gruyter, 2000.
- Jensen's □ in L: R. B. Jensen, The fine structure of the constructible hierarchy, Ann. Math. Logic 4 (1972),
  229–308.
- J. Lopez (with OpenAI Codex), Chromatic interpolation for infinite graphs, v2.2 (28 Dec 2026), Lemma 3(b); Yi Yu,
  Zenodo notes (10.5281/zenodo.24733752, 10.5281/zenodo.24803117): the lemma cited in §13, as recorded in [D, §5].
- DotCSV, EPAD submission rrzjvv (18 Dec 2026; site verdict PARTIAL), cited in §14 only.
- Formal Conjectures: `FormalConjectures/ErdosProblems/1175.lean`.
- Working notes: Claude agents, 1 Jan 2027, with their internal referee records; shipped in [`notes/`](notes/) (see
  [`notes/README.md`](notes/README.md)). Where a note and this README differ, the README supersedes the note.

## 19. License

- **Text** (this README): MIT License, Copyright (c) 2026 Nacho Mascort. See [`LICENSE`](LICENSE).
- **Code:** there is no code in this package.
- **Formal Conjectures:** the statement referred to in §1.1 is Copyright 2026 The Formal Conjectures Authors, Apache
  License 2.0.
