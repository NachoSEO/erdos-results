# Working notes (snapshot)

These files are the working notes from which the [main README](../README.md) was written. Claude agents
(Anthropic: Claude Opus 5.5) wrote them on 1 Jan 2027. Each file contains its own internal referee records: blind
Claude agents ran read-only, with no web and no code. No human has checked them.

- **Snapshot.** The files were copied at 16:33 CET on 1 Jan 2027 and have not been edited since. Labels, theorem
  numbers and cross-references inside them (PROVED, SKETCH, HOPE, "refereed") are as of that time.
- **Precedence.** Where a note and the main README differ, **the README supersedes the note**. The README gives each
  item the exact note section it rests on ("PROVED modulo [X n.m]"). Its §2.6 lists which proofs it reproduces in full
  and which it only outlines.
- **Superseded designs.** GLOBAL.md's global designs 𝔻1 and 𝔻2 are superseded by TOWER.md's 𝔻4, the design of the
  README. GLOBAL.md is still cited for its survival lemmas (5.1–5.2), its iteration argument (6.1) and its profile
  table (§3.1).
- **X-slot at fixed points.** TOWER.md 2.2's design rule and FREE2.md §F put R^x into the X-slot at fixed points x.
  The README keeps X_{x⁺} = P^x there in 𝔻4 and treats R^x at fixed points as the variant 𝔻4^R (README
  Proposition 7.21).
- **Internal references.** The notes cite each other by relative working-folder names, such as `p1175free/FREE2.md`
  or `p1175glob/TOWER.md`. Those folders belong to our internal pipeline and are not shipped. Every shipped file is
  listed below under its file name. Some notes also cite internal files that are not shipped, such as idea notes
  (IDEAS-FABLE9/10/11), LABEL.md, REPLY.md and AUDIT.md. The README does not rely on them.
- **Referee names.** Inside the notes, referees have local names (R1, R2, …, Referee 4, F2, F3, R12). README §12 gives
  them a prefix for each note: T-R (TOWER), C-R (COF), E-R (ELC), F-R (FREE, FREE2), GS (GUESS), O-R (OPP*) and GL-R
  (GLOBAL).
- **Third-party text.** The notes quote [Elc26], the research draft by elcontemplador, only in short attributed
  phrases (in ELC.md). Their proofs are re-derivations, not copies. A phrase-overlap check of the notes against the
  draft found no long verbatim passage.

## Files

| file | README label | content |
|---|---|---|
| TOWER.md | [T] | The design 𝔻4, the capture tower after a level iteration, fixed points, targets and commitments (§14). Referee records: §§8, 11, 13, 15 (T-R1–T-R5). |
| GLOBAL.md | [GL] | The first global assembly over L (designs 𝔻1, 𝔻2, superseded by 𝔻4), the profile table, the survival lemmas and the iteration argument. Referee record: §12. |
| MAP.md | MAP.md | Dependency map (version 16:08). Its title names the project's goal, not a result; for the status, see the README. |
| ELC.md | [ELC] | Re-proof of the [Elc26] stages at a regular width (README §4). Referee record: §10. |
| COF.md | [COF] | The cofinality-θ machinery: the builder at any cofinality (§2), window designs and fixed-point capture (§§12–13), hybrid designs (§14), and the 𝔖^{0,T} layer at fixed points of uncountable cofinality (§15). Referee record: §9 (C-R1–C-R12). |
| GUESS.md | [GS] | I1 at cofinality ω (Thm 1.1), the free coordinate at ℵ_ω and the reply-layer analysis. **Cut at the end of §8.20.** Referee records: §§7, 8.7, 8.12, 8.18, 8.20. |
| FREE.md | [FR] | The free coordinate at every non-fixed singular (F.0–F.8). Referee record: §9 (F-R1). |
| FREE2.md | [FR2] | I1 and Theorem M at every singular, F.4 at fixed points of cofinality ω (§D), R^x in the X-slot at fixed points (§F), and the (SL^T) cross-check (§G). Referee records: §E (F-R2), §H (F-R3). |
| OPP.md | [OP] | The Opponent side of the row game at ℵ_ω. Referee record: §7. |
| OPP2.md | [OP] | Phase 2 of the Opponent side (the sparse label game). Referee record: §O9. |
| OPP3.md | [OP] | Phase 3 of the Opponent side; its §0 defines the games 𝔖^{0,T}, 𝔖^{υ,T} and 𝔖^{υ,T,W}. Referee record: §P9. |
| U.md | [U] | The inputs U1–U5 of [G5]'s game reduction at ℵ_ω. Referee record: §11. |
