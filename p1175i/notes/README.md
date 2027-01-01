# Working notes (snapshot)

These files are the working notes from which the [main README](../README.md) was written. Claude agents
(Anthropic: Claude Opus 5.5) wrote them on 1 Jan 2027, with idea notes by Claude agents on Claude Fable (IDEAS-FABLE15,
IDEAS-FABLE16). They are **working notes**, not a paper: they contain superseded attempts, withdrawn claims, process
records and corrections made in place. Each file contains its own internal referee records: blind Claude agents ran
read-only, with no web and no code. No human has checked them.

- **Snapshot.** The files were copied from their working versions on 1 Jan 2027 at 20:53 CET (PORT.md at 20:57;
  KOMJATH2002-CHECK.md at 19:55, unchanged since). Labels, theorem numbers and cross-references inside the files (PROVED, SKETCH, HOPE, OPEN,
  "refereed") are as of that time. Several files were still being extended when the snapshot was taken, and some
  records inside them lag behind others (for example GUESS 9.13's label on BOUND's second pass P5-2); the README
  says where this matters (§12.4 for BOUND.md §9; §12.7 for BOUND.md §10 and REPLY.md §3J; §11A for PORT.md, GUESS.md §10
  and REPLY.md §§3G–3I; §15).
- **Precedence.** Where a note and the main README differ, **the README supersedes the note**. The README gives each
  item the exact note section it rests on ("PROVED modulo [X n.m]").
- **Superseded parts.** GUESS.md §9 is the consolidated statement of the Row win at ℵ_ω; GUESS 9.0 lists which parts
  of §§1–8 it supersedes. In REPLY.md, the sections marked "withdrawn" or "superseded" (for example 3E.7, and
  Proposition 3E.5 (b)) are kept as a record. The "every live task" form (Cap^{joint}_{<m}) recorded in REPLY
  3E.11E (a) and GUESS 8.25.6 is false (OPP9 Prop 9.1); only the selected form is proved (README §9).
- **Local paths and internal names replaced.** In these copies, local file paths and the internal working-folder
  names by which the notes cite each other (such as `p1175guess/GUESS.md`) were replaced by repo-relative names.
  Notes of the previous package are cited as `../../p1175h/notes/…` (for example FREE.md, COF.md, TOWER.md), and
  its README as `../../p1175h/README.md`. In PRIORITY-OMEGA1.md and KOMJATH2002-CHECK.md, mentions of local copies of
  literature (OCR texts, a text extraction, a PDF) were replaced by phrases such as "a local OCR text of the preprint
  (not shipped)". Nothing else was edited.
- **Unshipped references.** Some notes still cite internal files that are not shipped: earlier idea notes
  (IDEAS-FABLE10 to IDEAS-FABLE14), later ones (IDEAS-FABLE17, whose "based arms" are not used; IDEAS-FABLE18 and its
  referee file REFEREE-FABLE18, cited in PORT.md §S and BOUND.md §11), earlier adversary
  notes (OPP4 to OPP6), the status logs of the working folders (for example "[PO] STATUS 19:49"), and other internal
  notes (LIT.md, SINGULAR.md, NOTK.md, ALIGN.md, UPWARD.md, QAD.md, PCF.md, AUDIT.md, GAME.md, a referee file of
  round FABLE13), as well as bare working-folder names (p1175c, p1175d, p1175port, and the like). The README does not
  rely on any of them beyond what the shipped notes state; where an unshipped idea note is credited, the README says
  so (§16).
- **Process records.** The notes record the process that produced them. Lines such as "Brief (coordinator, about
  17:55)" (OPP7, OPP8, PORT §Q), "at the coordinator's request", "The coordinator's two inputs" (PORT §3A), "Note
  for p1175port and p1175reply" (EHFULL) or "for the coordinator and the porting agent" (REPLY 3G.8) are instructions
  and hand-offs between the Claude agents of our pipeline, kept as a record. They are not addressed to the reader.
- **Referee names.** Inside the notes, referees have local names (Referee 14, referee D, Referee P5-1, round 16, …).
  README §15 gives them a prefix for each note: GS-R (GUESS), RE- (REPLY), EH-R (EHFULL), ADG-P (ADG), BD-P (BOUND),
  O-R (OPP7–OPP13), PO-R (PORT) and KC (KOMJATH2002-CHECK). The identifier a4b8d7fb9582b0387 in the OPP notes is the
  internal identifier of the single referee agent that ran OPP rounds 12 to 18; those rounds are therefore not
  independent of one another. The record of round 19 (OPP13) names no agent.
- **Third-party text.** The notes quote other authors only in short attributed phrases. PRIORITY-OMEGA1.md and
  KOMJATH2002-CHECK.md paraphrase and quote short statements from the literature (Komjáth, Shelah, Rinot,
  Lambie-Hanson–Rinot), with their sources.

## Files

| file | README label | content |
|---|---|---|
| GUESS.md | [GS] | The free coordinate and the reply layer at ℵ_ω; §8.24–8.26 (rows, patterns, the diagonal system, the selected form); **§9: the Row win at ℵ_ω (Theorem 9.11), its transfer (9.12) and its inputs (9.14)**; §10: the port items S3–S4 at non-fixed singulars (README §11A). BOUND's flags F1–F10 are applied in §9 (wording and citations). Referee records: §§7, 8.7, 8.12, 8.18, 8.20, 8.22, 8.24.5, 8.26.2, 9.15, 10.8. |
| REPLY.md | [RE] | The reply layer at ℵ_ω: κ̂-rows and cleanness (3E.8), R^{η,τ} and the private kill (3E.11), the staircase and capture in ⊑_m (§3F); fixed points (§3G), (Cap^{sel}) at fixed points of cofinality ω (§3H), one theorem for cofinality ω (§3I: Theorem 3I.1 = README Theorem 4); the non-fixed chain inside the truncation at ℵ_{ω_1} (§3J: Theorem 3J.1, Proposition 3J.2 = (Red)_δ; README §12.7). Referee record: §6 (referees A–K). |
| PORT.md | [PO] | The reply layer at the non-fixed singulars ℵ_δ, δ > ω: Theorem P.9 and Corollary P.9A at cofinality ω (§§0–3A), S2 and O3 (§Q), cofinality > ω and what fails there (§4), the open list (§5: O1, O2); §S: the conditional at cofinality > ω (Theorem S.6; no referee record at the snapshot). Referee record: §6 (three referees), then the records of the OPP12 and OPP13 fixes, applied at 20:32 and 20:42. |
| OPP11.md | [OPP11] | Adversary round 17 on REPLY §3G (fixed points of cofinality ω); Lemma 11.2 (the model does not see the window design). Referee record: §R. |
| OPP12.md | [OPP12] | Adversary round 18 on PORT P.1–P.13 and Cor P.9A (not §Q) and on REPLY §3H; Lemma 12.1 (route endpoints at cofinality ω). Its wording fixes for PORT are applied in PORT.md. Referee record: §R. |
| OPP13.md | [OPP13] | Adversary round 19 on GUESS §10 (S3–S4) and PORT §Q (S2, O3): all three HOLD; Lemmas 13.1 (the size step needs no disjointness) and 13.2 (CI_η from the explicit ψ). Referee record: §R. |
| EHFULL.md | [EH] | (M1)–(M4) for the [Elc26] stages, fullness of EH(ω_m, ω) in 𝔻4 (Cor 1.4), the club and set-valued forms (§§2–2B), the port of the (M)-side to every singular (§2F), the count at every cofinality (§2G, outlook), [H] Lemma 7.17 for modified full blocks (§2H, outlook; 2H.6 (d) SKETCH). Referee record: §10 (Referees 1–8). |
| ADG.md | [ADG] | The Opponent-side analysis of (AD^G_m); Theorem 12.3 (no chains of type ω_{m+2}; so the diagonal system has no lower bound, §13.3); §13: □-guided limits (13.1) and □_{ℵ_m} in W_η (13.2). Referee records: §§9, 11.9, 13.4, 14.3. |
| BOUND.md | [BD] | The truncation 𝔻^b and the bounded theorem at ℵ_{ω·2} (Theorem B), the interface (W1)–(W7), the input (Red), closing (B) and Remark B.6′; §9 (Phase 6): Proposition B.9, (Red) as a theorem, Theorem B in final form (§9.5), and flags F1–F10; §10 (Phase 7): Theorem B′ at ℵ_{ω_1} (README Theorem 5, §12.7), with the Phase 8 update 10.7 on REPLY §3J; §11 (Phase 8): Theorem C, the conditional full assembly (README §14, outlook). Referee records: §8 (P5-1, P5-2); §9.7 (P6-1); §10.6 (P7-1); §11.6 (P8-1). |
| OPP7.md | [OPP7] | Adversary round 12–13 on GUESS §8.24; set-valued choice (Lemma 7.2). Referee: §R. |
| OPP8.md | [OPP8] | Adversary round 14 on REPLY's κ̂-rows (3E.8, 3E.10). Referee: §R. |
| OPP9.md | [OPP9] | Adversary round 15: (Cap^{joint}_{<m}) is false (Prop 9.1), Props 9.2–9.4, the Opponent's options. Referee record: §R. |
| OPP10.md | [OPP10] | Adversary round 16 on the composed theorem: the [G5] interface (Prop 10.1), R^{η,τ} splits (Lemma 10.2A), closing (A) (Prop 10.2), Remark 10.3. Referee record: §R. |
| LABEL.md | [LB] | The label layer χ(N_{ℵ_ω}) = ℵ_{ω+1} in L[K]; cited by REPLY and BOUND §4. Referee record: §6. |
| IDEAS-FABLE15.md | [F15] | Idea note (unrefereed ideas), round 15: L1–L5 (L1: the diagonal system). |
| IDEAS-FABLE16.md | [F16] | Idea note (unrefereed ideas), round 16: G1–G8, N1–N4 (the selected form, the two closings, the bounded theorem). |
| PRIORITY-OMEGA1.md | [PR] | The priority search for "ℵ_{ω+1} has a killer in a model of GCH" (web searches logged). |
| KOMJATH2002-CHECK.md | [KC] | A blind check of Komjáth 2002, Theorem 3, against Theorem F of our first follow-up (README §13, correction). |
